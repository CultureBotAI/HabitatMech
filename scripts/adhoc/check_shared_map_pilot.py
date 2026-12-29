"""Chrome acceptance check for the HabitatMech shared map pilot, CLAW #426, 2026-12-12.

Inputs: a site URL ending in /pages/, the local pages/ build, and a baseline HabitatMech git commit.
Output: parity and interaction results, and optional desktop/mobile screenshots.
Run: uv run --no-project --with playwright python scripts/adhoc/check_shared_map_pilot.py URL
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.async_api import Error as RequestError
from playwright.async_api import async_playwright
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
    lock = json.loads((ROOT / "scripts/map_viewer/lock.json").read_text())
    assert set(lock["files"]) == {"viewer.css", "viewer.js"}
    for name, expected in lock["files"].items():
        content = download(client, urljoin(site, f"text-map/{name}"))
        assert hashlib.sha256(content).hexdigest() == expected, f"Served release differs for {name}"
    print(f"Verified served JS and CSS for CLAW release {lock['revision']}.")
    # The old public downloads are contract surfaces in their own right.
    baseline, served = {}, {}
    for filename in ("points.json", "manifest.json", "index.html"):
        baseline[filename] = baseline_file(revision, filename)
        actual = download(client, urljoin(site, f"text-map-source/{filename}"))
        assert actual == (ROOT / "pages/text-map-source" / filename).read_bytes()
        served[filename] = actual
    assert served["points.json"] == baseline["points.json"]
    old_manifest = json.loads(baseline["manifest.json"])
    expected = json.loads(baseline["manifest.json"])
    expected["files"]["index.html"] = hashlib.sha256(served["index.html"]).hexdigest()
    assert json.loads(served["manifest.json"]) == expected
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
    assert len({record["page"] for record in points}) == len(points)
    pages = (ROOT / "pages").resolve()
    for record in points:
        destination = (pages / record["page"]).resolve()
        assert destination.is_relative_to(pages), f"Record route outside local build: {record['page']}"
        assert destination.is_file() and destination.stat().st_size > 0, (
            f"Missing or empty record page: {record['page']}"
        )
    assert selected["point_format"] == "governed-text-v1"
    for key, original in (("shown", "displayed"), ("eligible", "eligible"), ("total", "total")):
        assert selected["coverage"][key] == old_manifest["coverage"][original]
    assert selected["coverage"]["shown"] == len(points)
    assert selected["coverage"]["embedded"] == old_manifest["coverage"]["eligible"]
    assert selected["coverage"]["shown"] == old_manifest["source_vectors"]["shape"][0]
    assert selected["encoder"] == old_manifest["encoder"]
    assert selected["projection"] == old_manifest["projection"]
    print(f"Verified {len(points):,} unique IDs, coordinate pairs and record routes; SHA-256 {digest}")
    print(f"Verified nonempty local HTML destinations for all {len(points):,} plotted records.")
    return points, selected["coverage"]["total"], points_url


async def verify_published_records(site, points):
    """Compare served HTML to the same local record used in the release, four requests at a time."""
    async with async_playwright() as playwright:
        client = await playwright.request.new_context(timeout=30000)

        async def check(record):
            route = record["page"]
            url = urljoin(site, route)
            if not url.startswith(site) or not route.startswith("habitats/"):
                raise ValueError(f"Unexpected record destination: {route}")
            expected = (ROOT / "pages" / route).read_bytes()
            for attempt in range(3):
                delay = 2 ** attempt
                try:
                    response = await client.get(url, max_redirects=0)
                except RequestError:
                    if attempt == 2:
                        raise
                else:
                    try:
                        if response.status == 200:
                            assert response.headers.get("content-type", "").startswith("text/html"), route
                            assert await response.body() == expected, f"Served record differs: {route}"
                            return
                        if response.status not in (429, 502, 503, 504) or attempt == 2:
                            raise ValueError(f"HTTP {response.status}: {route}")
                        retry_after = response.headers.get("retry-after")
                        if retry_after:
                            if not retry_after.isdecimal() or int(retry_after) > 60:
                                raise ValueError(f"Server requested retry after {retry_after}: {route}")
                            delay = max(delay, int(retry_after))
                    finally:
                        await response.dispose()
                await asyncio.sleep(delay)

        pending = iter(points)

        async def worker():
            for record in pending:
                await check(record)

        try:
            await check(next(pending))
            print("First served record matched its release HTML.", flush=True)
            await asyncio.gather(*(worker() for _ in range(4)))
        finally:
            await client.dispose()
    print(f"Verified HTTP 200, HTML content type and exact release bytes for all {len(points):,} records.")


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
    xs = [point["x"] for point in points]
    ys = [point["y"] for point in points]
    width, height = bounds["width"], bounds["height"]
    span_x, span_y = max(xs) - min(xs), max(ys) - min(ys)
    scale = min((width - 36) / span_x, (height - 36) / span_y)
    # Habitat's saved frame increases downward. Equal axis units preserve its shape on a phone.
    return {
        "x": width / 2 + (lake["x"] - (min(xs) + max(xs)) / 2) * scale,
        "y": height / 2 + (lake["y"] - (min(ys) + max(ys)) / 2) * scale,
    }


def count_matches(points, query):
    return sum(query.lower() in (point["identifier"] + " " + point["label"]).lower() for point in points)


def check_standalone(page, site, points, screenshot_dir):
    page.goto(urljoin(site, "text-map-source/index.html"))
    # #2535. A central point can reflow after placement and mask a stale width.
    edge = max(points, key=lambda row: row["x"])
    page.locator("#search").fill(edge["identifier"])
    # Escape on a focused native search input would clear the filter.
    page.locator("#search").blur()
    canvas = page.locator("#map")
    canvas.scroll_into_view_if_needed()
    x, y = canvas.evaluate("""(el, id) => {
        const b = el.getBoundingClientRect(), [px, py] = displayed.find(p => p[2].identifier === id);
        return [b.x + el.clientLeft + px * el.clientWidth / el.width,
                b.y + el.clientTop + py * el.clientHeight / el.height];
    }""", edge["identifier"])
    page.locator("[role=tooltip]").evaluate("el => { el.style.left = (innerWidth-1)+'px'; }")
    page.mouse.move(x, y)
    tip = page.get_by_role("tooltip")
    expect(tip).to_be_visible()
    expect(tip).to_have_text(f"{edge['label']} ({edge['identifier']})")
    assert tip.evaluate("""(el, x) => {const box = el.getBoundingClientRect();
        return box.width > 100 && box.left < x && box.left >= 0 &&
            box.right <= document.documentElement.clientWidth && box.top >= 0 && box.bottom <= innerHeight;
    }""", x), tip.bounding_box()
    selection = page.locator("#detail a")
    expect(selection).to_have_count(0)
    if screenshot_dir:
        page.screenshot(path=screenshot_dir / f"standalone-{page.viewport_size['width']}.png")
    page.keyboard.press("Escape")
    expect(tip).to_be_hidden()
    expect(page.locator("#search")).to_have_value(edge["identifier"])
    page.mouse.click(x, y)
    expect(selection).to_have_attribute("href", "../" + edge["page"])
    page.mouse.move(x + 1, y)
    expect(tip).to_be_visible()
    page.mouse.move(1, 1)
    expect(tip).to_be_hidden()
    expect(selection).to_have_attribute("href", "../" + edge["page"])
    print("Standalone preview, dismissal and selected record verified.")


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
    shortcut = page.get_by_role("link", name="Search this map")
    expect(shortcut).to_be_in_viewport(ratio=1)
    filters = page.locator("#map-filters")
    mobile = page.viewport_size["width"] == 390
    expect(filters).to_have_js_property("open", not mobile)
    if mobile:
        expect(search).to_be_in_viewport(ratio=1)
        expect(mount.locator("[data-map-canvas]")).to_be_in_viewport(ratio=.1)
        if screenshot_dir:
            page.screenshot(path=screenshot_dir / "habitat-map-entry-390.png")
    page.get_by_role("search").get_by_role("button", name="Search", exact=True).focus()
    page.keyboard.press("Tab")
    expect(shortcut).to_be_focused()
    page.keyboard.press("Enter")
    expect(search).to_be_focused()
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
    prefix_count = count_matches(points, "ENVO:")
    prefix = page.locator('#prefix-pills [data-prefix="ENVO:"]')
    if mobile:
        filters.locator("summary").click()
    expect(filters.get_by_role("link", name=re.compile("HOST_ASSOCIATED"))).to_be_visible()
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
    expect(page.locator('#prefix-pills [data-prefix=""]')).to_have_attribute("aria-pressed", "false")
    search.fill(" envo: ")
    expect(prefix).to_have_attribute("aria-pressed", "true")
    search.fill(LAKE)
    expect(prefix).to_have_attribute("aria-pressed", "true")
    link = results.get_by_role("link", name=re.compile(LAKE))
    expect(results.get_by_role("link")).to_have_count(1)
    viewport = page.viewport_size
    page.set_viewport_size({"width": viewport["width"], "height": 360})
    search.blur()
    position = lake_position(canvas, points, lake)
    canvas.evaluate("(el, y) => window.scrollBy(0, el.getBoundingClientRect().top + y - 120)", position["y"])
    before = page.evaluate("window.scrollY")
    expect(search).not_to_be_in_viewport()
    box = canvas.bounding_box()
    # #2528. Preview the actual governed record without selecting or navigating.
    hover = mount.locator("[data-map-hover]")
    selection = mount.locator("[data-map-selected]")
    initial_url, initial_selection = page.url, selection.inner_html()
    page.mouse.move(box["x"] + position["x"], box["y"] + position["y"])
    expect(hover).to_contain_text(LAKE)
    expect(hover).to_be_visible()
    assert lake["label"] in hover.text_content()
    assert (page.url, selection.inner_html()) == (initial_url, initial_selection)
    page.mouse.move(1, 1)
    expect(hover).to_be_empty()
    assert (page.url, selection.inner_html()) == (initial_url, initial_selection)
    page.mouse.click(box["x"] + position["x"], box["y"] + position["y"])
    expect(search).not_to_be_focused()
    assert abs(page.evaluate("window.scrollY") - before) <= 1, "Canvas click scrolled toward search"
    selected = mount.locator("[data-map-selected]").get_by_role("link", name=re.compile(LAKE))
    expect(selected).to_be_visible()
    page.set_viewport_size(viewport)
    assert selected.evaluate("el => el.href") == target
    selected.click()
    expect(page).to_have_url(target)
    expect(page.locator("main").get_by_text(LAKE, exact=True).first).to_be_visible()
    page.go_back()
    expect(search).to_have_value(LAKE)
    keyboard_open(page, search, link, target)
    print(f"{page.viewport_size['width']} px: filter, bookmark, reset, pointer and keyboard route verified")


def check_slow_module(page, site, points):
    # Model a cold load where the HTML is usable before the viewer module has arrived.
    map_url = urljoin(site, "text-map/")
    held = []
    page.route(urljoin(map_url, "viewer.js"), lambda route: held.append(route), times=1)
    page.goto(map_url + "?ref=canary", wait_until="commit")
    page.locator("#map-filters summary").click()
    prefix = page.get_by_role("button", name="ENVO", exact=True)
    expect(prefix).to_be_visible()
    search = page.locator("[data-claw-map]").get_by_role("searchbox")
    assert held and search.count() == 0
    prefix.click()
    assert parse_qs(urlsplit(page.url).query) == {"ref": ["canary"], "q": ["ENVO:"]}
    expect(prefix).to_have_attribute("aria-pressed", "true")
    page.get_by_role("button", name="All prefixes").click()
    assert parse_qs(urlsplit(page.url).query) == {"ref": ["canary"]}
    prefix.click()
    page.get_by_role("link", name="Search this map").click()
    expect(page.locator("#map-search")).to_be_focused()
    held[0].continue_()
    expect(search).to_be_focused()
    expect(search).to_have_value("ENVO:")
    expected_matches = count_matches(points, "ENVO:")
    expect(page.locator("[data-map-status]")).to_contain_text(f"{expected_matches:,} matching")
    expect(prefix).to_have_attribute("aria-pressed", "true")
    print("Prefix, URL state and keyboard focus survived a delayed reader module.")


def check_without_javascript(browser, site):
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    page.goto(urljoin(site, "text-map/"))
    page.locator("#map-filters summary").click()
    expect(page.get_by_role("link", name=re.compile("HOST_ASSOCIATED"))).to_be_visible()
    page.get_by_role("link", name="Search this map").click()
    expect(page.locator("#map-search")).to_be_focused()
    expect(page.get_by_role("link", name="Browse habitat records")).to_be_in_viewport()
    expect(page.get_by_role("link", name="download all plotted points")).to_be_visible()
    expect(page.get_by_role("button", name="ENVO", exact=True)).to_have_count(0)
    context.close()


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


def check_missing_reader(page, site):
    map_url = urljoin(site, "text-map/")
    page.route(urljoin(map_url, "viewer.js"), lambda route: route.fulfill(status=503), times=1)
    page.goto(map_url)
    expect(page.locator("#map-alternatives")).to_contain_text("could not load")
    expect(page.get_by_role("link", name="Browse habitat records")).to_be_visible()
    expect(page.get_by_role("link", name="download all plotted points")).to_be_visible()
    expect(page.locator("#map-prefix-filter")).to_be_hidden()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", help="Published or locally served /pages/ URL")
    parser.add_argument("--baseline-ref", default=BASELINE)
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--standalone-only", action="store_true",
                        help="Check the standalone download in isolation against its own points")
    parser.add_argument("--check-live-routes", action="store_true",
                        help="Check the served HTML for every plotted record")
    parser.add_argument("--channel", default="chrome")
    args = parser.parse_args()
    if args.standalone_only and args.check_live_routes:
        parser.error("Select either standalone inspection or live record route verification")
    site = args.site.rstrip("/") + "/"
    if args.screenshots:
        args.screenshots.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        metadata = browser.new_context()
        if args.standalone_only:
            points = json.loads(download(metadata.request, urljoin(site, "text-map-source/points.json")))
        else:
            points, total, points_url = verify_assets(metadata.request, site, args.baseline_ref)
        metadata.close()
        for width in (1280, 390):
            context = browser.new_context(viewport={"width": width, "height": 850})
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error, errors=errors: errors.append(str(error)))
            if args.standalone_only:
                check_standalone(page, site, points, args.screenshots)
                assert not errors, errors
                context.close()
                continue
            check_browser(page, site, points, total, args.screenshots)
            check_standalone(page, site, points, args.screenshots)
            if width == 1280:
                check_bad_asset(page, site, points_url, len(points))
                check_missing_reader(page, site)
            else:
                check_slow_module(page, site, points)
            assert not errors, errors
            context.close()
        if args.standalone_only:
            browser.close()
            return
        check_without_javascript(browser, site)
        browser.close()
    if args.check_live_routes:
        asyncio.run(verify_published_records(site, points))


if __name__ == "__main__":
    main()
