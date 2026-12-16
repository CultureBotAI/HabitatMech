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
    assert len({row["url"] for row in rows}) == len(rows)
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
        page = (site / row["url"]).read_text(encoding="utf-8")
        assert f'<code class="curie">{identifier}</code>' in page
        assert [(edge["predicate"], edge["target"]) for edge in row["relations"]] == [
            ("parent_habitats", target) for target in (record.get("parent_habitats") or [])
        ]
        for edge in row["relations"]:
            parent = edge["target"]
            if parent in indexed:
                assert edge["label"] == indexed[parent]["label"]
                assert edge["url"] is None
            else:
                assert edge["label"] == slice_labels.get(parent, parent)
                prefix, _, local = parent.partition(":")
                if prefix.lower() == "mesh":
                    assert edge["url"] == f"https://id.nlm.nih.gov/mesh/{local}.html"
                elif prefix == "UniProtKB":
                    assert edge["url"] == f"https://www.uniprot.org/uniprotkb/{local}/entry"
                else:
                    assert edge["url"] == f"http://purl.obolibrary.org/obo/{prefix}_{local}"
    assert sources == indexed.keys()
