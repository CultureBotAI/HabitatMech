"""A large strain count cannot outrank or augment an organism count."""
import json

from habitatmech.assertion_counts import coverage_text
from habitatmech.report import _coverage_over_ontologies
from scripts import render_pages, research_habitat


def records(root):
    return [
        (root / "mixed.yaml", {"identifier": "ENVO:1", "label": "Mixed",
         "source_attestations": [
             {"source": "GOLD", "assertion_unit": "ORGANISM", "assertion_count": 1},
             {"source": "BACDIVE", "assertion_unit": "STRAIN", "assertion_count": 2}]}),
        (root / "strains.yaml", {"identifier": "ENVO:2", "label": "Strains",
         "source_attestations": [
             {"source": "BACDIVE", "assertion_unit": "STRAIN", "assertion_count": 1000}]}),
    ]


def test_report_and_prompt_display_source_qualified_units():
    inputs = records(render_pages.REPO_ROOT)
    assert research_habitat.template_vars(inputs[0][1])["assertions"] == "GOLD 1 ORGANISM, BACDIVE 2 STRAIN"
    _, buckets = _coverage_over_ontologies(inputs)
    assert coverage_text(buckets["named_by_envo"]) == (
        "GOLD 1 ORGANISM (1 record), BACDIVE 1002 STRAIN (2 records)"
    )


def test_category_order_index_and_landing_table(monkeypatch, tmp_path):
    monkeypatch.setattr(render_pages, "load_records", lambda: records(render_pages.REPO_ROOT))
    out = tmp_path / "site"
    render_pages._build(out, None)
    rows = json.loads((out / "category/other.json").read_bytes())
    assert [r[0] for r in rows] == ["Mixed", "Strains"]
    assert rows[0][4] == "GOLD 1 ORGANISM, BACDIVE 2 STRAIN"
    assert rows[0][7] < rows[1][7]
    assert rows[0][4] in (out / "category/other.html").read_text()
    assert "GOLD 1 ORGANISM (1 record), BACDIVE 1002 STRAIN (2 records)" in (out / "index.html").read_text()


def test_best_source_rank_is_local_to_the_category(monkeypatch, tmp_path):
    def record(label, gold=None, bacdive=None, category="OTHER"):
        attestations = [
            {"source": source, "assertion_unit": unit, "assertion_count": count}
            for source, unit, count in (("GOLD", "ORGANISM", gold), ("BACDIVE", "STRAIN", bacdive))
            if count is not None
        ]
        return render_pages.REPO_ROOT / (label + ".yaml"), {
            "identifier": "test:" + label, "label": label, "habitat_category": category,
            "source_attestations": attestations,
        }

    rows = [record("B", 9), record("A", 9), record("D", 7), record("C", 1, 20),
            record("E", bacdive=19), record("F", bacdive=18), record("Unknown"),
            record("Zero", 0), record("Air", 100, category="AIR")]
    monkeypatch.setattr(render_pages, "load_records", lambda: rows)
    out = tmp_path / "site"
    render_pages._build(out, None)
    other = json.loads((out / "category/other.json").read_bytes())
    air = json.loads((out / "category/air.json").read_bytes())
    assert [r[0] for r in other] == ["A", "B", "C", "E", "D", "F", "Unknown", "Zero"]
    assert [r[0] for r in sorted(air + other, key=lambda r: r[7])][:4] == ["A", "Air", "B", "C"]
