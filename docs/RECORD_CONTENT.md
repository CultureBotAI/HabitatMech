# Content on habitat records

The catalogue and category browsers filter records by documentation readers can open on the detail page. The strip beside each habitat name reports the same fields in the same order. Multiple selections must all match. Counts in the catalogue cover every category. Counts on a category page cover its entire index, including later pages.

| Card label | Detail section | Source field | Recorded | Not recorded |
|---|---|---|---:|---:|
| Parent | Broader habitats | `parent_habitats` | 2,791 | 429 |
| Term | Related terms | `xrefs` | 84 | 3,136 |
| Alias (Alternative names filter) | Also called | `synonyms` | 1,583 | 1,637 |

These counts describe the 3,220 habitat records in source tree `de3ebe62e926ed8043980fe3f49a86dd47d226b4`. A field is recorded if its list has an entry in the detail view. The generator inspects the whole source record, so an empty or omitted list means no entry was recorded. All three fields could be assessed in this release. A failed category download offers a retry before reporting matches. A bookmarked unassessed or inapplicable state retains its constraint and can be cleared.

`scripts/render_pages.py` builds the profile and writes each vector as the seventh field in its category index. CLAW provides the pinned display and matching code in `src/habitatmech/record_content`. Static category rows include text versions of all three states for readers browsing without JavaScript. To verify source, detail and index agreement after generating the site, run `uv run python scripts/adhoc/check_record_content.py --pages pages`. Add `--site` with the served `browse.html` URL to exercise the Chrome checks in an environment with Playwright and Chrome installed.
