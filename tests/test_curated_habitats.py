"""Tests for curation/curated_habitats.tsv, SoilClassification, and cross-mappings."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest

from habitatmech.curate.curated_habitats import (
    CuratedHabitatError,
    load_curated_habitats,
    mint_curated_id,
    validate_curated_habitats,
)
from habitatmech.validation.write_validated import validate_habitat

HEADER = [
    "identifier",
    "label",
    "habitat_category",
    "grounding_status",
    "parent_habitats",
    "exact_synonyms",
    "definition",
    "definition_source",
    "classification_system",
    "classification_code",
    "taxonomic_rank",
    "diagnostic_features",
    "cross_mappings",
    "reference",
    "evidence_source",
    "evidence_notes",
    "secondary_reference",
    "secondary_evidence_source",
    "secondary_evidence_notes",
    "curator",
    "date",
    "notes",
]

INVERSE_PREDICATE = {
    "skos:exactMatch": "skos:exactMatch",
    "skos:closeMatch": "skos:closeMatch",
    "skos:relatedMatch": "skos:relatedMatch",
    "skos:broadMatch": "skos:narrowMatch",
    "skos:narrowMatch": "skos:broadMatch",
}


def _write_tsv(path: Path, rows: list[dict[str, str]]) -> Path:
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    return path


def _valid_row(**overrides: str) -> dict[str, str]:
    base = {
        "identifier": "ENVO:00002237",
        "label": "chernozem",
        "habitat_category": "TERRESTRIAL",
        "grounding_status": "EXACT",
        "parent_habitats": "",
        "exact_synonyms": "WRB Chernozem",
        "definition": "",
        "definition_source": "",
        "classification_system": "WRB_2022",
        "classification_code": "CH",
        "taxonomic_rank": "REFERENCE_SOIL_GROUP",
        "diagnostic_features": "chernic horizon|secondary carbonates",
        "cross_mappings": (
            "skos:exactMatch|WRB:CH|Chernozem (CH)|WRB_2022|"
            "DOI:10.1002/jpln.202200417|WRB 2022 code CH"
        ),
        "reference": "DOI:10.1002/jpln.202200417",
        "evidence_source": "REVIEW",
        "evidence_notes": "WRB 2022 Reference Soil Group CH.",
        "secondary_reference": "",
        "secondary_evidence_source": "",
        "secondary_evidence_notes": "",
        "curator": "test-curator",
        "date": "2026-12-11",
        "notes": "Test row.",
    }
    base.update(overrides)
    return base


def test_loader_rejects_missing_reference(tmp_path):
    tsv = _write_tsv(tmp_path / "curated.tsv", [_valid_row(reference="")])
    with pytest.raises(CuratedHabitatError, match="reference"):
        load_curated_habitats(tsv)


def test_loader_rejects_non_deterministic_minted_id(tmp_path):
    tsv = _write_tsv(
        tmp_path / "curated.tsv",
        [
            _valid_row(
                identifier="habitatmech:CURATOR.0000000000",
                label="mollisol",
                grounding_status="UNGROUNDED",
                parent_habitats="ENVO:00001998",
                definition="A soil of the USDA Soil Taxonomy order Mollisols.",
                classification_system="USDA_SOIL_TAXONOMY_13TH",
                classification_code="MOLLISOLS",
                taxonomic_rank="ORDER",
            )
        ],
    )
    with pytest.raises(CuratedHabitatError, match="deterministic hash"):
        load_curated_habitats(tsv)


def test_loader_rejects_invalid_cross_mapping_predicate(tmp_path):
    tsv = _write_tsv(
        tmp_path / "curated.tsv",
        [
            _valid_row(
                cross_mappings=(
                    "skos:invalidMatch|WRB:CH|Chernozem|WRB_2022|"
                    "DOI:10.1002/jpln.202200417|bad predicate"
                )
            )
        ],
    )
    with pytest.raises(CuratedHabitatError, match="predicate"):
        load_curated_habitats(tsv)


def test_loader_rejects_mismatched_rank_for_system(tmp_path):
    tsv = _write_tsv(tmp_path / "curated.tsv", [_valid_row(taxonomic_rank="ORDER")])
    with pytest.raises(CuratedHabitatError, match="taxonomic_rank"):
        load_curated_habitats(tsv)


def test_validator_rejects_ontology_label_mismatch(tmp_path):
    tsv = _write_tsv(tmp_path / "curated.tsv", [_valid_row(label="wrong label")])
    loaded = load_curated_habitats(tsv)
    with pytest.raises(CuratedHabitatError, match="ontology label is 'chernozem'"):
        validate_curated_habitats(
            loaded,
            {"ENVO:00002237": "chernozem", "ENVO:00001998": "soil"},
            path=tsv,
        )


def test_validator_rejects_dangling_curated_cross_mapping(tmp_path):
    missing_id = mint_curated_id("USDA_SOIL_TAXONOMY_13TH", "MOLLISOLS")
    tsv = _write_tsv(
        tmp_path / "curated.tsv",
        [
            _valid_row(
                cross_mappings=(
                    f"skos:broadMatch|{missing_id}|mollisol|USDA_SOIL_TAXONOMY_13TH|"
                    "DOI:10.1002/jpln.202200417|missing target"
                )
            )
        ],
    )
    loaded = load_curated_habitats(tsv)
    with pytest.raises(CuratedHabitatError, match="does not exist"):
        validate_curated_habitats(
            loaded,
            {"ENVO:00002237": "chernozem"},
            path=tsv,
            schema_prefixes={"ENVO", "habitatmech", "WRB"},
        )


def test_schema_validates_soil_classification_and_rejects_unknown_fields():
    doc = {
        "identifier": "ENVO:00002237",
        "label": "chernozem",
        "habitat_category": "TERRESTRIAL",
        "grounding_status": "EXACT",
        "mapping_status": "REVIEWED",
        "source_attestations": [
            {"source": "CURATOR", "source_id": "WRB_2022:CH", "source_label": "chernozem"}
        ],
        "soil_classification": {
            "classification_system": "WRB_2022",
            "classification_code": "CH",
            "taxonomic_rank": "REFERENCE_SOIL_GROUP",
            "diagnostic_features": ["chernic horizon"],
            "cross_mappings": [
                {
                    "target_id": "USDA_ST:MOLLISOLS",
                    "target_label": "Mollisols",
                    "target_system": "USDA_SOIL_TAXONOMY_13TH",
                    "predicate": "skos:broadMatch",
                    "reference": "DOI:10.1002/jpln.202200417",
                }
            ],
        },
    }
    assert validate_habitat(doc) == []

    bad = dict(doc, soil_classification={**doc["soil_classification"], "depth_cm": 30})
    assert validate_habitat(bad), "closed schema must reject undeclared measurement fields"


def test_phase1_curated_habitats_cover_wrb_usda_and_texture_separately(repo_root):
    curated_path = repo_root / "curation" / "curated_habitats.tsv"
    curated = load_curated_habitats(curated_path)

    by_system: dict[str, list[str]] = {}
    for identifier, row in curated.items():
        by_system.setdefault(row.classification_system, []).append(identifier)

    assert len(by_system["WRB_2022"]) == 32
    assert len(by_system["USDA_SOIL_TAXONOMY_13TH"]) == 12
    assert len(by_system["USDA_TEXTURE"]) == 12
    assert len(curated) == 56

    # WRB and USDA Soil Taxonomy records must remain completely disjoint identifiers.
    wrb_ids = set(by_system["WRB_2022"])
    usda_ids = set(by_system["USDA_SOIL_TAXONOMY_13TH"])
    assert wrb_ids.isdisjoint(usda_ids)

    # Every WRB RSG and every USDA Order must link to at least one counterpart in the other system.
    for identifier in wrb_ids:
        targets = {m.target_id for m in curated[identifier].cross_mappings}
        assert targets & usda_ids, f"WRB {identifier} lacks typed cross-mapping to USDA"
    for identifier in usda_ids:
        targets = {m.target_id for m in curated[identifier].cross_mappings}
        assert targets & wrb_ids, f"USDA {identifier} lacks typed cross-mapping to WRB"

    # Never assert skos:exactMatch between a WRB RSG and a USDA Order.
    for identifier, row in curated.items():
        for mapping in row.cross_mappings:
            if identifier in wrb_ids and mapping.target_id in usda_ids:
                assert mapping.predicate != "skos:exactMatch"
            if identifier in usda_ids and mapping.target_id in wrb_ids:
                assert mapping.predicate != "skos:exactMatch"

    # Every internal HabitatRecord <-> HabitatRecord cross-mapping must be bidirectionally consistent.
    for identifier, row in curated.items():
        for mapping in row.cross_mappings:
            if mapping.target_id not in curated:
                continue
            target_row = curated[mapping.target_id]
            expected = INVERSE_PREDICATE[mapping.predicate]
            assert any(
                rev.target_id == identifier and rev.predicate == expected
                for rev in target_row.cross_mappings
            ), (
                f"{identifier} --{mapping.predicate}--> {mapping.target_id} "
                f"lacks inverse {expected} on {mapping.target_id}"
            )


def test_seeded_corpus_carries_all_56_phase1_soil_classifications(repo_root, records):
    curated = load_curated_habitats(repo_root / "curation" / "curated_habitats.tsv")
    by_id = {doc["identifier"]: doc for _, doc in records}

    missing = set(curated) - set(by_id)
    assert not missing, f"curated habitats missing from corpus: {sorted(missing)}"

    for identifier, row in curated.items():
        doc = by_id[identifier]
        assert doc.get("mapping_status") == "REVIEWED"
        assert doc.get("evidence"), f"{identifier} missing record-level evidence"
        assert any(ev.get("reference") == row.reference for ev in doc["evidence"])
        sc = doc.get("soil_classification")
        assert sc is not None, f"{identifier} missing soil_classification"
        assert sc["classification_system"] == row.classification_system
        assert sc["classification_code"] == row.classification_code
        assert sc["taxonomic_rank"] == row.taxonomic_rank
        assert sc.get("cross_mappings"), f"{identifier} missing cross_mappings"


def test_soil_classification_pages_render_without_broken_links(repo_root):
    expected_pages = {
        "chernozem-envo-00002237.html": ("WRB_2022", "Soil classification", "DOI:10.1002/jpln.202200417"),
        "mollisol-habitatmech-curator-e23cd99321.html": (
            "USDA_SOIL_TAXONOMY_13TH",
            "skos:narrowMatch",
            "chernozem-envo-00002237.html",
        ),
        "cambisol-envo-00002235.html": ("WRB_2022", "inceptisol", "Soil classification"),
        "sand-textured-soil-habitatmech-curator-4a7b5d56cb.html": (
            "USDA_TEXTURE",
            "MIXS:SoilTextureClassEnum",
            "Soil classification",
        ),
    }
    for filename, needles in expected_pages.items():
        html = (repo_root / "pages" / "habitats" / filename).read_text(encoding="utf-8")
        assert 'href="None"' not in html
        for needle in needles:
            assert needle in html, f"{filename} missing expected content {needle!r}"
