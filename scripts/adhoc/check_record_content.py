"""Verify HabitatMech browser metadata against each authoritative YAML (card pilot, 2026-12-12).

Inputs: data/habitats and, with --pages, the generated site. Outputs: present/missing
counts, individual lookup-table parity and detail-section comparisons. Does not edit inputs.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import yaml

ROOT = Path(__file__).resolve().parents[2]
FIELDS = (("parent_habitats", "Broader habitats"), ("xrefs", "Related terms"), ("synonyms", "Also called"))


def check_browser(site, pages, states, screenshots=None):
    from playwright.sync_api import expect, sync_playwright

    def get_ids(rows):
        return rows.locator("td:first-child a").evaluate_all(
            "links => links.map(a => a.pathname.split('/').pop().slice(0,-5))"
        )

    mixed = {slug for slug, v in states.items() if v[0] == "+" and v[2] == "-"}
    category_ids = {
        p.stem: {r[1] for r in json.loads(p.read_bytes())} for p in (pages / "category").glob("*.json")
    }
    category = max(category_ids, key=lambda c: len(category_ids[c]))
    selected = mixed & category_ids[category]
    assert len(mixed) > 200 and len(selected) > 300

    def check_counts(form, slugs):
        for i, key in enumerate(("broader", "related", "aliases")):
            field = form.locator(f'[data-content-filter="{key}"]')
            for state, code, label in (("present", "+", "Recorded"), ("missing", "-", "Not recorded")):
                count = sum(states[slug][i] == code for slug in slugs)
                if count:
                    expect(field.locator(f'option[value="{state}"]')).to_have_text(f"{label} ({count})")

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for width in (1280, 390, 320):
            page = browser.new_page(viewport={"width": width, "height": 844})
            errors = []
            page.on("pageerror", lambda err, errors=errors: errors.append(str(err)))
            page.goto(site)
            form = page.get_by_role("group", name="Record content")
            check_counts(form, states)
            form.get_by_label("Broader habitats").select_option("present")
            form.get_by_label("Alternative names").select_option("missing")
            rows = page.locator("#global-hits tbody tr")
            expect(page.locator("#browse-count")).to_have_text(
                f"Showing 200 of {len(mixed)} matching habitats"
            )
            assert set(get_ids(rows)) <= mixed
            for i, slug in enumerate(get_ids(rows)[:8]):
                vector = (
                    rows.nth(i)
                    .locator("[data-feature]")
                    .evaluate_all(
                        "cells => cells.map(c => ({present:'+', missing:'-', unassessed:'?', "
                        "inapplicable:'/'}[c.dataset.state])).join('')"
                    )
                )
                assert vector == states[slug]
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            if screenshots:
                screenshots.mkdir(parents=True, exist_ok=True)
                rows.first.scroll_into_view_if_needed()
                page.screenshot(path=screenshots / f"habitat-results-{width}.png")
            page.get_by_role("button", name="Show more matching habitats").click()
            expect(rows).to_have_count(min(400, len(mixed)))
            page.select_option("#browse-sort", "name-desc")
            expect(rows).to_have_count(200)
            labels = rows.locator("td:first-child a")
            assert labels.evaluate_all(
                "rows => rows.every((a,i) => !i || rows[i-1].textContent.localeCompare(a.textContent) >= 0)"
            )
            needle = get_ids(rows)[0]
            page.locator("#browse-q").fill(needle)
            expect(rows).to_have_count(1)
            rows.first.locator("a").first.click()
            page.go_back()
            expect(form.get_by_label("Alternative names")).to_have_value("missing")
            expect(rows).to_have_count(1)
            page.reload()
            expect(rows).to_have_count(1)
            page.goto(site + "?content-related=unassessed")
            expect(page.locator("#browse-count")).to_have_text("Showing 0 of 0 matching habitats")
            expect(form.get_by_label("Related terms")).to_have_value("unassessed")
            page.get_by_role("button", name="Reset filters").press("Enter")
            expect(page.locator("#browse-q")).to_be_focused()
            assert "content-" not in page.url
            category_url = urljoin(site, "category/" + category + "-2.html")
            page.goto(category_url + "?content-broader=present&content-aliases=missing")
            table = page.locator("#tbl tbody tr")
            check_counts(form, category_ids[category])
            expect(page.locator("#count")).to_contain_text(f"of {len(selected)} matching records")
            page.get_by_role("button", name="Show more matches").click()
            while page.get_by_role("button", name="Show more matches").is_visible():
                page.get_by_role("button", name="Show more matches").click()
            assert set(get_ids(table)) == selected
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert not errors, errors
            page.close()
            print(f"{width}px: {len(mixed)} global mixed matches, {len(selected)} scoped matches reachable.")
        failed = browser.new_page()
        failed.route("**/category/" + category + ".json", lambda r: r.fulfill(status=503), times=1)
        failed.goto(site + "?content-broader=present")
        retry = failed.get_by_role("button", name="Retry")
        expect(retry).to_be_visible()
        expect(failed.locator("#global-hits-wrap")).to_be_hidden()
        retry.click()
        expect(failed.locator("#browse-count")).to_contain_text(
            f"of {sum(v[0] == '+' for v in states.values())} matching habitats"
        )
        failed.route("**/record-facets.js", lambda r: r.abort())
        failed.goto(site + "?content-broader=present")
        failed.reload()
        expect(failed.locator("#habitat-content-unavailable")).to_be_visible()
        expect(failed.locator("#global-hits-wrap")).to_be_hidden()
        failed.get_by_role("button", name="Reset filters").click()
        assert "content-" not in failed.url
        category_rows = json.loads((pages / "category" / (category + ".json")).read_bytes())
        native_row = category_rows[0]
        interrupted = browser.new_page()
        old_rows = [category_rows[0][:6], *category_rows[1:]]
        interrupted.route(
            "**/category/" + category + ".json", lambda route: route.fulfill(json=old_rows), times=1
        )
        delayed = []
        other = next(c for c in sorted(category_ids) if c != category)

        def delay_first(route):
            if delayed:
                route.continue_()
            else:
                delayed.append(route)

        interrupted.route("**/category/" + other + ".json", delay_first)
        interrupted.goto(site + "?content-broader=present")
        interrupted.wait_for_function(
            "suffix => performance.getEntriesByType('resource')"
            ".some(e => e.name.endsWith(suffix) && e.responseEnd)",
            arg="/category/" + category + ".json",
        )
        assert len(delayed) == 1
        delayed[0].fulfill(status=503)
        interrupted.get_by_role("button", name="Retry").click()
        global_present = sum(code[0] == "+" for code in states.values())
        expect(interrupted.locator("#browse-count")).to_contain_text(f"of {global_present} matching habitats")
        expect(interrupted.locator("#habitat-content-unavailable")).to_be_hidden()
        interrupted.close()
        records_url = urljoin(site, "category/" + category + ".html")
        for target, search, reset, result, status in [
            (site, "#browse-q", "#browse-reset", "#global-hits tbody tr", "#browse-count"),
            (records_url, "#q", "#clear-filter", "#tbl tbody tr", "#count"),
        ]:
            scope = states if target == site else category_ids[category]
            present = sum(states[slug][0] == "+" for slug in scope)
            shard = "**/category/" + category + ".json"
            stale = browser.new_page()
            stale.route(shard, lambda route: route.fulfill(json=category_rows[:-1]), times=1)
            stale.goto(target + "?content-broader=present")
            reload_page = stale.get_by_role("button", name="Reload page")
            expect(reload_page).to_be_visible()
            expect(stale.locator(result)).to_have_count(0)
            reload_page.click()
            expect(stale.locator(status)).to_contain_text(f"of {present} matching")
            assert "content-broader=present" in stale.url
            stale.close()

            slow = browser.new_page()
            held = []
            slow.route(shard, held.append)
            slow.goto(target)
            broader = slow.locator('[data-content-filter="broader"]')
            broader.select_option("present")
            expect(slow.locator(status)).to_contain_text("Loading category")
            slow.locator(reset).click()
            broader.select_option("present")
            expect(slow.locator(status)).to_contain_text("Loading category")
            assert len(held) == 1
            held[0].continue_()
            expect(slow.locator(status)).to_contain_text(f"of {present} matching")
            slow.close()

            for fault in ("unsupported-profile", "six-column-index", "invalid-vector"):
                sample = browser.new_page()
                if fault == "unsupported-profile":

                    def broken_profile(route):
                        original = route.fetch()
                        html, replacements = re.subn(
                            r'(<script[^>]+id="habitat-content-profile"[^>]*>).*?(</script>)',
                            r'\g<1>{"version":99}\g<2>',
                            original.text(),
                            count=1,
                            flags=re.S,
                        )
                        assert replacements == 1
                        route.fulfill(response=original, body=html)

                    sample.route("**/" + target.split("/")[-1] + "*", broken_profile)
                else:

                    def broken_vector(route, fault=fault):
                        original = route.fetch()
                        data = original.json()
                        data[0] = data[0][:6] if fault == "six-column-index" else [*data[0][:6], "!"]
                        route.fulfill(response=original, json=data)

                    sample.route("**/category/" + category + ".json", broken_vector)
                sample.goto(target + "?content-broader=present")
                expect(sample.locator(status)).to_contain_text("Content-filtered results unavailable")
                expect(sample.get_by_role("status").locator("#habitat-content-unavailable")).to_be_visible()
                assert "content-broader=present" in sample.url
                sample.locator(reset).press("Enter")
                sample.locator(search).fill(native_row[1])
                expect(sample.locator(result)).to_have_count(1)
                expect(sample.locator(result + " a").first).to_have_text(native_row[0])
                sample.close()
        small = min(category_ids, key=lambda c: len(category_ids[c]))
        inline = browser.new_page()
        inline.route("**/category/*.json", lambda route: route.abort())
        inline.goto(urljoin(site, "category/" + small + ".html"))
        check_counts(inline.get_by_role("group", name="Record content"), category_ids[small])
        state = "present" if any(states[slug][0] == "+" for slug in category_ids[small]) else "missing"
        inline.locator('[data-content-filter="broader"]').select_option(state)
        expected = {slug for slug in category_ids[small] if (states[slug][0] == "+") == (state == "present")}
        expect(inline.locator("#count")).to_contain_text(f"of {len(expected)} matching records")
        assert set(get_ids(inline.locator("#tbl tbody tr"))) == expected
        inline.close()
        fallback = browser.new_page()
        fallback.route("**/record-facets.js", lambda route: route.abort())
        fallback.goto(records_url)
        expect(fallback.locator("#tbl .vector-text").first).to_be_visible()
        fallback.goto(records_url + "?content-broader=present")
        expect(fallback.locator("#count")).to_contain_text("Content-filtered results unavailable")
        fallback.locator("#clear-filter").click()
        fallback.locator("#q").fill(native_row[1])
        expect(fallback.locator("#count")).to_contain_text("of 1 matching records")
        expect(fallback.locator("#tbl tbody tr")).to_have_count(1)
        expect(fallback.locator("#tbl .vector-text")).to_be_visible()
        fallback.close()
        offline = browser.new_page(java_script_enabled=False)
        for suffix in (".html", "-2.html"):
            offline.goto(urljoin(site, "category/" + category + suffix))
            expect(offline.get_by_text("Filtering requires JavaScript.", exact=False)).to_be_visible()
            rows = offline.locator("tr[data-vector]")
            slugs = get_ids(rows)
            assert slugs
            assert rows.evaluate_all("rs => rs.map(r => r.dataset.vector)") == [states[s] for s in slugs]
            assert rows.locator(".vector-text").all_text_contents() == [
                " ".join(
                    code.replace("-", "−") + label
                    for code, label in zip(states[s], ("Parent", "Term", "Alias"), strict=True)
                )
                for s in slugs
            ]
        browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=Path)
    parser.add_argument("--site", help="URL of the generated browse.html to verify in Chrome")
    parser.add_argument("--screenshots", type=Path, help="Directory for desktop/mobile snapshots")
    args = parser.parse_args()
    pages = args.pages
    states = {}
    for path in sorted((ROOT / "data/habitats").rglob("*.yaml")):
        doc = yaml.load(path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        slug = re.sub(r"[^a-z0-9]+", "-", (doc["label"] + "-" + doc["identifier"]).lower()).strip("-")
        assert slug not in states
        states[slug] = "".join("+" if doc.get(field) else "-" for field, _ in FIELDS)
    for index, (field, _) in enumerate(FIELDS):
        print(field, dict(Counter(vector[index] for vector in states.values())))
    print("Source records", len(states))
    if pages:
        listed = {}
        for path in sorted((pages / "category").glob("*.json")):
            for row in json.loads(path.read_bytes()):
                assert row[1] not in listed
                listed[row[1]] = row[6]
        assert listed == states
        for slug, vector in states.items():
            detail = (pages / "habitats" / (slug + ".html")).read_text()
            assert "".join("+" if f"<h2>{title}</h2>" in detail else "-" for _, title in FIELDS) == vector, (
                slug
            )
        print(f"All {len(states):,} source records matched the listing and their published detail sections.")
        if args.site:
            check_browser(args.site, pages, states, args.screenshots)


if __name__ == "__main__":
    main()
