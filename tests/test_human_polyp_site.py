"""GOLD assigns these sites under human benign tumor; BTO describes a cnidarian."""
from habitatmech import seed

SITE = "habitatmech:GOLD.bb1e8cd107"
OLD = "BTO:0006350"
PATH = "Host-associated > Mammals: Human > Benign tumor > Polyps"
CHILDREN = {
    "6650": ("Aural", "habitatmech:GOLD.b3344a5da2"),
    "6651": ("Endometrial/Uterine", "habitatmech:GOLD.1488865daa"),
    "6652": ("Cervical", "habitatmech:GOLD.e30a9eb98c"),
    "6653": ("Bladder", "habitatmech:GOLD.2c26547de4"),
    "6243": ("Nasal", "habitatmech:GOLD.6d74b810fe"),
}


def test_gold_human_polyp_site_and_child_assignments():
    corpus = seed.build_corpus()
    records = {c.identifier: seed.build_document(c) for c in corpus.concepts}
    assert SITE in records
    site = records[SITE]
    assert site["mapping_status"] == "REVIEWED" and site["grounding_status"] == "UNGROUNDED"
    assert "NCIT:C3824" in site["parent_habitats"]
    assert "habitatmech:GOLD.333c18201f" not in site["parent_habitats"]
    assert site["source_attestations"] == [{"source": "GOLD", "source_id": "gold.ecosystem:6242",
                                            "source_label": "Polyps", "source_path": PATH}]
    assert all(s["synonym_text"] != "Polyps" or s["synonym_type"] != "EXACT_SYNONYM"
               for s in site.get("synonyms", []))
    assert OLD not in site["parent_habitats"]
    children = set()
    for identifier, doc in records.items():
        for att in doc.get("source_attestations", []):
            if att.get("source_id") == "gold.ecosystem:6242":
                assert identifier == SITE
            if att["source"] == "GOLD" and att.get("source_path", "").startswith(PATH + " > "):
                node = att["source_id"].removeprefix("gold.ecosystem:")
                label, expected_id = CHILDREN[node]
                assert (identifier, att["source_path"]) == (expected_id, PATH + " > " + label)
                assert "assertion_count" not in att
                assert SITE in doc["parent_habitats"] and OLD not in doc["parent_habitats"]
                assert OLD not in doc.get("xrefs", [])
                children.add(node)
    assert children == CHILDREN.keys()
    assert records[CHILDREN["6653"][1]]["xrefs"] == ["UBERON:0001255"]
    for node in ("6651", "6243"):
        assert "NCIT:C3824" in records[CHILDREN[node][1]]["parent_habitats"]


def test_retired_polyp_url_points_to_the_source_site(repo_root):
    import csv

    with (repo_root / "data/habitats/RETIRED.tsv").open() as fh:
        redirects = {row["retired_slug"]: row for row in csv.DictReader(fh, delimiter="\t")}
    old_slug = "polyp-bto-0006350"
    assert redirects[old_slug]["retired_identifier"] == OLD
    assert redirects[old_slug]["current_identifiers"] == SITE
    page = (repo_root / "pages/habitats" / (old_slug + ".html")).read_text()
    assert "human-benign-tumor-polyp-site-habitatmech-gold-bb1e8cd107.html" in page
