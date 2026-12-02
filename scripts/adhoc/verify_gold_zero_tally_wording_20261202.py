"""Count how the term products word GOLD's recorded-zero organism tally.

Purpose: verify the option (a) fix for issue #2358 on PR #2349. A GOLD
attestation with no assertion_count is a recorded zero organism tally,
because seed.py stores GOLD's organism_count only when it is non-zero; it
must read "no organisms in GOLD's organism tally". A source that carries no
count at all, such as ENVIRONMENTS_TABLE, must still read "no count recorded".
Inputs: data/habitats/**/*.yaml, data/raw/gold_ecosystem_paths.tsv,
curation/term_requests/envo_robot_template.tsv, pages/term-requests.html.
With --against REV it also compares both products with their bytes at REV:
same rows in the same order, and which rows changed in which cells.
Outputs: counts on stdout; writes nothing.
Date: 2026-12-02.
Run from the checkout root:
  uv run python scripts/adhoc/verify_gold_zero_tally_wording_20261202.py [--against REV]
"""

from __future__ import annotations

import argparse
import csv
import html
import io
import re
import subprocess
from collections import Counter
from pathlib import Path

import yaml

from habitatmech.assertion_counts import assertion_totals

ROOT = Path(__file__).resolve().parents[2]
ZERO = "no organisms in GOLD's organism tally"
MISSING = re.compile(r"\b([A-Z_]+) no count recorded")


def corpus_records() -> list[dict]:
    out = []
    for path in sorted((ROOT / "data" / "habitats").rglob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict) and doc.get("identifier"):
            out.append(doc)
    return out


TEMPLATE = "curation/term_requests/envo_robot_template.tsv"
PAGE = "pages/term-requests.html"


def template_rows(text: str) -> list[dict]:
    return list(csv.DictReader(io.StringIO(text), delimiter="\t"))


def page_rows(text: str) -> list[list[str]]:
    """Each table row of the term-request page as its unescaped cells."""
    body = text[text.index('<table id="tr-tbl">'):]
    body = body[: body.index("</table>")]
    return [
        [html.unescape(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", chunk, re.S)]
        for chunk in body.split("<tr data-sources")[1:]
    ]


def compare(rev: str) -> None:
    def old(path: str) -> str:
        return subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, check=True,
                              capture_output=True, text=True).stdout

    before = template_rows(old(TEMPLATE))
    after = template_rows((ROOT / TEMPLATE).read_text(encoding="utf-8"))
    changed = Counter()
    # Row counts are printed below, so a length mismatch is reported, not raised.
    for b, a in zip(before, after, strict=False):
        changed[tuple(k for k in a if a[k] != b.get(k))] += 1
    print(f"ROBOT template vs {rev}: rows {len(before)} -> {len(after)}; "
          f"same label order: {[r['label'] for r in before] == [r['label'] for r in after]}; "
          f"rows by changed columns: {dict(changed)}")

    before = page_rows(old(PAGE))
    after = page_rows((ROOT / PAGE).read_text(encoding="utf-8"))
    changed = Counter()
    for b, a in zip(before, after, strict=False):
        changed[tuple(i for i, (x, y) in enumerate(zip(b, a, strict=False)) if x != y)] += 1
    print(f"site rows vs {rev}: rows {len(before)} -> {len(after)}; "
          f"same habitat-cell order: {[r[0] for r in before] == [r[0] for r in after]}; "
          f"rows by changed cell index (1 = counts): {dict(changed)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--against", metavar="REV",
                        help="also compare both products with their bytes at REV")
    args = parser.parse_args()
    records = corpus_records()
    attestations = [a for doc in records for a in doc.get("source_attestations") or []]
    with_count, without = Counter(), Counter()
    for a in attestations:
        (with_count if a.get("assertion_count") is not None else without)[a.get("source")] += 1
    print("corpus attestations by source (with count / without count):")
    for source in sorted(set(with_count) | set(without)):
        print(f"  {source}: {with_count[source]} / {without[source]}")

    with (ROOT / "data" / "raw" / "gold_ecosystem_paths.tsv").open(
        newline="", encoding="utf-8"
    ) as fh:
        inventory = {r["canonical_path"]: r for r in csv.DictReader(fh, delimiter="\t")}
    tallies = Counter()
    for a in attestations:
        if a.get("source") != "GOLD" or a.get("assertion_count") is not None:
            continue
        row = inventory.get(a.get("source_path"))
        if row is None:
            tallies["no inventory row"] += 1
        elif row["organism_count"] == "":
            tallies["blank organism_count"] += 1
        elif row["organism_count"] == "0":
            tallies["explicit organism_count 0"] += 1
        else:
            tallies[f"non-zero organism_count {row['organism_count']}"] += 1
    print("uncounted GOLD attestations against gold_ecosystem_paths.tsv:", dict(tallies))
    blanks = sum(1 for r in inventory.values() if r["organism_count"] == "")
    print(f"  inventory rows: {len(inventory)}; blank organism_count: {blanks}")

    def report(name: str, texts: list[str]) -> None:
        missing = Counter(m for t in texts for m in set(MISSING.findall(t)))
        print(f"{name}: {len(texts)} rows; {ZERO!r}: {sum(ZERO in t for t in texts)}; "
              f"'no count recorded' by source: {dict(sorted(missing.items()))}")

    template = ROOT / "curation" / "term_requests" / "envo_robot_template.tsv"
    with template.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    report("ROBOT editor notes", [r["editors note"] for r in rows])

    page = (ROOT / "pages" / "term-requests.html").read_text(encoding="utf-8")
    body = page[page.index('<table id="tr-tbl">'):]
    body = body[: body.index("</table>")]
    # Every corpus record through the shared formatter, not only the products.
    report("corpus records via assertion_totals().text()",
           [assertion_totals(doc.get("source_attestations")).text() for doc in records])

    report("site term-request rows",
           [html.unescape(chunk) for chunk in body.split("<tr data-sources")[1:]])
    if args.against:
        compare(args.against)


if __name__ == "__main__":
    main()
