"""The published tree preserves native record identity, categories and links."""

import csv
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_tree_agrees_with_the_catalogue():
    site = ROOT / "pages"
    html = (site / "tree.html").read_text(encoding="utf-8")
    match = re.search(r'<script id="tree-records" type="application/json">(.*?)</script>', html, re.S)
    assert match
    rows = json.loads(match[1])
    indexed = {row["id"]: row for row in rows}
    assert len(indexed) == len(rows)
    with (ROOT / "data/raw/ontology_terms.tsv").open(encoding="utf-8") as labels:
        slice_labels = {row["term_id"]: row["label"] for row in csv.DictReader(labels, delimiter="\t")}
    sources = set()
    for source in (ROOT / "data/habitats").rglob("*.yaml"):
        record = yaml.load(source.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        identifier = record["identifier"]
        assert identifier not in sources
        sources.add(identifier)
        row = indexed[identifier]
        assert row["label"] == record["label"]
        assert row["categories"] == [record.get("habitat_category") or "Unassigned category"]
        assert (site / row["url"]).is_file()
        assert [(edge["predicate"], edge["target"]) for edge in row["relations"]] == [
            ("parent_habitats", target) for target in (record.get("parent_habitats") or [])
        ]
        for edge in row["relations"]:
            parent = edge["target"]
            if parent in indexed:
                assert edge["url"] == indexed[parent]["url"]
            elif parent in slice_labels:
                assert edge["label"] == slice_labels[parent]
    assert sources == indexed.keys()
