"""Chrome acceptance check for the HabitatMech shared map pilot, CLAW #426, 2026-12-12.

Inputs: a site URL ending in /pages/, and a baseline HabitatMech git commit.
Output: parity and interaction results, and optional desktop/mobile screenshots.
Run: uv run --no-project --with playwright python scripts/adhoc/check_shared_map_pilot.py URL
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BASELINE = "b90814a97d97d8af3400946348e5fba1d577c9a4"
LAKE = "ENVO:00000020"


def baseline_file(revision, filename):
    return subprocess.check_output(["git", "show", f"{revision}:pages/text-map-source/{filename}"], cwd=ROOT)


def download(client, url):
    response = client.get(url)
    assert response.ok, f"{url}: HTTP {response.status}"
    return response.body()


def verify_assets(client, site, revision):
    # The old public downloads are contract surfaces in their own right.
    baseline = {}
    for filename in ("points.json", "manifest.json", "index.html"):
        baseline[filename] = baseline_file(revision, filename)
        actual = download(client, urljoin(site, f"text-map-source/{filename}"))
        assert actual == baseline[filename], f"Standalone download changed: {filename}"
    old_manifest = json.loads(baseline["manifest.json"])
    old_points = json.loads(baseline["points.json"])
    index_url = urljoin(site, "text-map/index.json")
    index = json.loads(download(client, index_url))
    assert index["default_set"] == "habitat-text"
    selected = next(item for item in index["sets"] if item["id"] == index["default_set"])
    points_url = urljoin(index_url, selected["path"])
    points_bytes = download(client, points_url)
    digest = hashlib.sha256(points_bytes).hexdigest()
    assert digest == selected["sha256"] == old_manifest["files"]["points.json"]
    points = json.loads(points_bytes)
    # Equality includes ordered IDs, original XY, labels, record routes and data provenance.
    assert points == old_points
    assert len({record["identifier"] for record in points}) == len(points)
    assert selected["point_format"] == "governed-text-v1"
    for key, original in (("shown", "displayed"), ("eligible", "eligible"), ("total", "total")):
        assert selected["coverage"][key] == old_manifest["coverage"][original]
    assert selected["coverage"]["shown"] == len(points)
    assert selected["coverage"]["embedded"] == old_manifest["source_vectors"]["shape"][0]
    assert selected["encoder"] == old_manifest["encoder"]
    assert selected["projection"] == old_manifest["projection"]
    print(f"Verified {len(points):,} unique IDs, coordinate pairs and record routes; SHA-256 {digest}")
    return points, selected["coverage"]["total"], points_url


def keyboard_open(page, search, link, target):
    search.focus()
    for _ in range(20):
        page.keyboard.press("Tab")
        if link.evaluate("el => el === document.activeElement"):
            break
    expect(link).to_be_focused()
    with page.expect_response(lambda response: response.url == target) as navigation:
        page.keyboard.press("Enter")
    assert navigation.value.status == 200
    expect(page).to_have_url(target)
    expect(page.locator("main").get_by_text(LAKE, exact=True).first).to_be_visible()


def lake_position(canvas, points, lake):
    bounds = canvas.evaluate("el => ({width: el.clientWidth, height: el.clientHeight})")
    result = {}
    for axis, dimension in (("x", "width"), ("y", "height")):
        values = [point[axis] for point in points]
        fraction = (lake[axis] - min(values)) / (max(values) - min(values))
        # The published Habitat projection increases downwards on the screen.
        result[axis] = 18 + fraction * (bounds[dimension] - 36)
    return result


def check_browser(page, site, points, total, screenshot_dir):
    lake = next(record for record in points if record["identifier"] == LAKE)
    target = urljoin(site, lake["page"])
    coverage = f"{len(points):,} of {total:,} habitat records"
    page.goto(urljoin(site, "index.html"))
    expect(page.locator("[data-map-coverage]").first).to_contain_text(coverage)
    for filename in ("points.json", "manifest.json"):
        expect(page.locator(f'a[href="text-map-source/{filename}"]')).to_be_visible()
    navigation = page.get_by_role("navigation", name="Main navigation")
    navigation.get_by_role("link", name="Semantic text map").click()
    mount = page.locator("[data-claw-map]")
    expect(page.locator("[data-map-coverage]").first).to_contain_text(coverage)
    status = mount.locator("[data-map-status]")
    results = mount.locator("[data-map-results]")
    search = mount.get_by_role("searchbox")
    expect(status).to_contain_text(f"{len(points):,}")
    expect(results.get_by_role("link").first).to_be_visible()
    expect(navigation.get_by_role("link", name="Browse")).to_be_visible()
    expect(page.locator("footer").get_by_role("link", name="CC BY 4.0")).to_be_visible()
    expect(page.locator('a[href="../text-map-source/index.html"]')).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    first_link = results.get_by_role("link").first
    original = first_link.get_attribute("href")
    mount.get_by_role("button", name="Next", exact=True).click()
    expect(first_link).not_to_have_attribute("href", original)
    mount.get_by_role("button", name="Previous", exact=True).click()
    expect(first_link).to_have_attribute("href", original)
    prefix_count = sum(
        "envo:" in (record["label"] + " " + record["identifier"]).lower() for record in points
    )
    prefix = page.locator('#prefix-pills [data-prefix="ENVO:"]')
    prefix.click()
    expect(search).to_have_value("ENVO:")
    expect(status).to_contain_text(f"{prefix_count:,}")
    expect(prefix).to_have_attribute("aria-pressed", "true")
    assert parse_qs(urlsplit(page.url).query).get("q") == ["ENVO:"]
    page.reload()
    expect(search).to_have_value("ENVO:")
    expect(status).to_contain_text(f"{prefix_count:,}")
    expect(prefix).to_have_attribute("aria-pressed", "true")
    page.get_by_role("button", name="Reset search", exact=True).click()
    expect(search).to_have_value("")
    expect(search).to_be_focused()
    expect(status).to_contain_text(f"{len(points):,}")
    assert "q" not in parse_qs(urlsplit(page.url).query)
    canvas = mount.locator("[data-map-canvas]")
    if screenshot_dir:
        width = page.viewport_size["width"]
        top = page.get_by_role("heading", name="Semantic text map", exact=True) if width >= 800 else mount
        top.evaluate("el => el.scrollIntoView({block: 'start'})")
        page.screenshot(path=screenshot_dir / f"habitat-map-{width}.png")
    search.fill("impossible-id-with-no-match")
    expect(status).to_contain_text("0 matching")
    expect(results.get_by_role("link")).to_have_count(0)
    search.fill(LAKE)
    link = results.get_by_role("link", name=re.compile(LAKE))
    expect(results.get_by_role("link")).to_have_count(1)
    canvas.click(position=lake_position(canvas, points, lake))
    selected = mount.locator("[data-map-selected]").get_by_role("link", name=re.compile(LAKE))
    expect(selected).to_be_visible()
    assert selected.evaluate("el => el.href") == target
    selected.click()
    expect(page).to_have_url(target)
    expect(page.locator("main").get_by_text(LAKE, exact=True).first).to_be_visible()
    page.go_back()
    expect(search).to_have_value(LAKE)
    keyboard_open(page, search, link, target)
    print(f"{page.viewport_size['width']} px: filter, bookmark, reset, pointer and keyboard route verified")


def check_bad_asset(page, site, points_url, count):
    # One bad HTTP 200 response must present a recoverable error, never an empty scientific cohort.
    page.route(
        points_url,
        lambda route: route.fulfill(status=200, content_type="application/json", body="[]"),
        times=1,
    )
    page.goto(urljoin(site, "text-map/"))
    mount = page.locator("[data-claw-map]")
    status = mount.locator("[data-map-status]")
    expect(status).to_contain_text("Checksum mismatch")
    expect(mount.locator("[data-map-canvas]")).to_be_hidden()
    expect(mount.locator("[data-map-results] a")).to_have_count(0)
    mount.get_by_role("button", name="Retry").click()
    expect(status).to_contain_text(f"{count:,} matching")
    expect(mount.locator("[data-map-canvas]")).to_be_visible()
    print("Corrupt bytes rejected; Retry loaded the verified map.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", help="Published or locally served /pages/ URL")
    parser.add_argument("--baseline-ref", default=BASELINE)
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--channel", default="chrome")
    args = parser.parse_args()
    site = args.site.rstrip("/") + "/"
    if args.screenshots:
        args.screenshots.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        metadata = browser.new_context()
        points, total, points_url = verify_assets(metadata.request, site, args.baseline_ref)
        metadata.close()
        for width in (1280, 390):
            context = browser.new_context(viewport={"width": width, "height": 850})
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error, errors=errors: errors.append(str(error)))
            check_browser(page, site, points, total, args.screenshots)
            if width == 1280:
                check_bad_asset(page, site, points_url, len(points))
            assert not errors, errors
            context.close()
        browser.close()


if __name__ == "__main__":
    main()
