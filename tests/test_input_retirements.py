"""Retirement preserves original evidence without bypassing active input guards."""

from __future__ import annotations

import csv
from collections import Counter
from dataclasses import asdict, replace

import pytest

from habitatmech import seed
from habitatmech.curate.decisions import Decision
from habitatmech.curate.definition_source_label_exclusions import (
    load_definition_source_label_exclusions,
    validate_definition_source_label_exclusions,
)
from habitatmech.curate.definitions import load_curated_definitions, validate_curated_definitions
from habitatmech.curate.gold_parent_exclusions import (
    GoldParentExclusionError,
    load_gold_parent_exclusions,
)
from habitatmech.curate.input_retirements import (
    InputRetirement,
    InputRetirementError,
    InputRetirements,
    load_input_retirements,
    row_sha256,
)


def write_rows(path, rows, columns=None):
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns or list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def retirement(table, row, replacement, parent=""):
    return InputRetirement(
        table.replace(".tsv", ""), table, row["identifier"], row_sha256(row),
        replacement, parent, "test-curator", "2026-12-11",
        "https://github.com/CultureBotAI/HabitatMech/issues/2460",
        "Reviewed replacement of an obsolete input; retain the original row as provenance.",
    )


def gold_row(path):
    parts = path.split(" > ")
    row = dict(zip(seed.GOLD_LEVELS, parts + [""] * (5 - len(parts)), strict=True))
    row.update(canonical_path=path, leaf_label=parts[-1], depth=str(len(parts)),
               gold_node_ids="gold.ecosystem:1", gold_node_count="1", organism_count="2")
    return row


def test_retired_context_guard_restores_material_parent_and_preserves_independent_parent(tmp_path):
    rows = [gold_row(p) for p in [
        "Environmental > Terrestrial > Soil",
        "Environmental > Terrestrial > Soil > Forest",
        "Environmental > Terrestrial > Soil > Bulk soil",
        "Environmental > Terrestrial > Soil > Forest > Bulk soil",
    ]]
    source = seed.mint("GOLD", rows[-1]["canonical_path"])
    original = dict(identifier=source, source_path=rows[-1]["canonical_path"],
                    parent_id="ENVO:00000111", curator="earlier-curator", date="2026-12-10",
                    notes="The forested-area context is not a broader soil material.")
    path = tmp_path / "gold_parent_exclusions.tsv"
    write_rows(path, [original])
    terms = [dict(term_id=i, ontology="ENVO", label=label, definition="", synonyms="")
             for i, label in [
        ("ENVO:00001998", "soil"), ("ENVO:00002261", "forest soil"),
        ("ENVO:00005802", "bulk soil"),
    ]]
    ontology = seed.OntologyIndex(terms, [])
    forest_source = seed.mint("GOLD", rows[1]["canonical_path"])
    decisions = {forest_source: Decision(
        forest_source, "GROUND", "ENVO:00002261", "forest soil", "EXACT",
        "test-curator", "2026-12-11", "The full path denotes forest soil material.",
    )}
    # An old active guard still fails after the parent identity changes.
    with pytest.raises(GoldParentExclusionError, match="stale GOLD parent exclusion"):
        seed.ingest_gold(seed.ConceptStore(ontology), rows, {}, Counter(), decisions,
                         Counter(), load_gold_parent_exclusions(path))
    item = retirement(path.name, original, source, "ENVO:00002261")
    registry = InputRetirements([item])
    active = registry.filter_loaded(path.name, path, load_gold_parent_exclusions(path))
    store = seed.ConceptStore(ontology)
    paths = seed.ingest_gold(store, rows, {}, Counter(), decisions, Counter(), active)
    args = dict(gold_sources={seed.mint("GOLD", x["canonical_path"]): x for x in rows},
                gold_parent_paths={seed.mint("GOLD", x["canonical_path"]): " > ".join(
                    [x[level] for level in seed.GOLD_LEVELS if x[level]][:-1]) for x in rows},
                path_to_identifier=paths, concepts=store.concepts,
                ontology_labels={x["term_id"]: x["label"] for x in terms}, decisions=decisions)
    registry.validate_resolutions(**args)
    assert store.concepts[source].parents == {"ENVO:00002261", "ENVO:00005802"}
    # The normalized hierarchy, not textual splitting of a verbatim path,
    # supplies the parent when an interior Unclassified level was removed.
    unclassified_path = "Environmental > Terrestrial > Soil > Unclassified > Forest"
    unclassified_source = seed.mint("GOLD", unclassified_path)
    item2 = replace(item, identifier=unclassified_source, replacement_identifier="ENVO:00002261",
                    expected_parent_id="ENVO:00001998")
    original2 = dict(original, identifier=unclassified_source, source_path=unclassified_path)
    item2 = replace(item2, row_sha256=row_sha256(original2))
    normalized_registry = InputRetirements([item2])
    normalized_registry.skips(path.name, original2)
    normalized_registry.validate_resolutions(
        gold_sources={unclassified_source: dict(canonical_path=unclassified_path)},
        gold_parent_paths={unclassified_source: "Environmental > Terrestrial > Soil"},
        path_to_identifier={unclassified_path: "ENVO:00002261",
                            "Environmental > Terrestrial > Soil": "ENVO:00001998"},
        concepts=store.concepts, ontology_labels=args["ontology_labels"], decisions=decisions,
    )
    assert path.read_text().count(source) == 1  # Original evidence was retained.
    store.concepts[source].input_retirements_applied.append(item)
    doc = seed.build_document(store.concepts[source])
    event = next(x for x in doc["curation_history"] if x["action"] == "CURATION_INPUT_RETIRED")
    assert item.row_sha256 in event["changes"] and event["curator"] == "test-curator"
    assert doc["source_attestations"][0]["assertion_count"] == 2
    # A later upstream resolution cannot silently reuse this disposition.
    paths[rows[1]["canonical_path"]] = "ENVO:00000111"
    with pytest.raises(InputRetirementError, match="restored parent contribution changed"):
        registry.validate_resolutions(**args)


@pytest.fixture
def definition_case(tmp_path):
    source = "habitatmech:GOLD.5470920883"
    target = "ENVO:00005800"
    definition = dict(identifier=source, requested_label="sandy desert soil",
                      parent_class="ENVO:00001998", parent_label="soil",
                      definition="A soil with a sandy texture in a desert.", exact_synonym="",
                      curator="earlier-curator", date="2026-12-10",
                      notes="Original reviewed source-qualified native definition.", parent_mode="REPLACE")
    alias = dict(identifier=source, source_label="Desert", requested_label="sandy desert soil",
                 curator="earlier-curator", date="2026-12-10",
                 notes="The bare source label does not identify this entire soil habitat.")
    files = {"term_requests.tsv": definition, "definition_source_label_exclusions.tsv": alias}
    entries = []
    for table, row in files.items():
        write_rows(tmp_path / table, [row])
        entries.append(retirement(table, row, target))
    registry = InputRetirements(entries)
    source_path = "Environmental > Terrestrial > Soil > Sand > Desert"
    args = dict(gold_sources={source: dict(canonical_path=source_path, leaf_label="Desert")},
                gold_parent_paths={},
                path_to_identifier={source_path: target},
                concepts={target: seed.Concept(target, "desert sand", "EXACT")},
                ontology_labels={target: "desert sand", "ENVO:00001998": "soil"},
                decisions={source: Decision(
                    source, "GROUND", target, "desert sand", "EXACT",
                    "test-curator", "2026-12-11", "Reviewed exact material identity.",
                )})
    return tmp_path, files, registry, args


def test_native_definition_and_alias_retire_together_with_exact_grounding(definition_case):
    root, _, registry, args = definition_case
    definitions = registry.filter_loaded("term_requests.tsv", root / "term_requests.tsv",
                                        load_curated_definitions(root / "term_requests.tsv"))
    aliases = registry.filter_loaded(
        "definition_source_label_exclusions.tsv", root / "definition_source_label_exclusions.tsv",
        load_definition_source_label_exclusions(root / "definition_source_label_exclusions.tsv"),
    )
    validate_curated_definitions(definitions, args["concepts"], args["ontology_labels"],
                                path=root / "term_requests.tsv")
    validate_definition_source_label_exclusions(aliases, definitions, args["concepts"])
    registry.validate_resolutions(**args)
    assert definitions == aliases == {}
    source = registry.entries[0].identifier
    args["decisions"][source] = replace(args["decisions"][source], review_depth="CLASS")
    with pytest.raises(InputRetirementError, match="reviewed exact canonical grounding"):
        registry.validate_resolutions(**args)


def test_original_hash_missing_row_duplicate_and_replacement_are_guarded(definition_case):
    _, files, registry, args = definition_case
    with pytest.raises(InputRetirementError, match="unmatched retirement"):
        registry.validate_resolutions(**args)
    row = files["term_requests.tsv"]
    with pytest.raises(InputRetirementError, match="original row hash changed"):
        registry.skips("term_requests.tsv", dict(row, notes=row["notes"] + " changed"))
    for table, original in files.items():
        assert registry.skips(table, original)
    with pytest.raises(InputRetirementError, match="original row occurs twice"):
        registry.skips("term_requests.tsv", row)
    args["path_to_identifier"] = {k: "ENVO:00001998" for k in args["path_to_identifier"]}
    with pytest.raises(InputRetirementError, match="current replacement changed"):
        registry.validate_resolutions(**args)
    with pytest.raises(InputRetirementError, match="duplicate retired input row"):
        InputRetirements([registry.entries[0], registry.entries[0]])


def test_alias_retirement_requires_matching_definition(definition_case):
    _, files, registry, args = definition_case
    alias_only = InputRetirements([registry.entries[1]])
    alias_only.skips("definition_source_label_exclusions.tsv",
                     files["definition_source_label_exclusions.tsv"])
    with pytest.raises(InputRetirementError, match="inconsistent retired definition"):
        alias_only.validate_resolutions(**args)


def test_alias_retirement_cannot_hide_a_different_source_label(definition_case):
    _, files, registry, args = definition_case
    for table, original in files.items():
        registry.skips(table, original)
    source = registry.entries[0].identifier
    args["gold_sources"][source]["leaf_label"] = "Different source"
    with pytest.raises(InputRetirementError, match="inconsistent retired definition"):
        registry.validate_resolutions(**args)


@pytest.mark.parametrize("change", [
    {"input_table": "decisions.tsv"}, {"row_sha256": "unknown"},
    {"identifier": "ENVO:00005800"}, {"date": "2026-13-01"},
    {"expected_parent_id": "ENVO:00001998"}, {"evidence": ""}, {"notes": "short"},
])
def test_invalid_retirement_metadata_fails(definition_case, change):
    root, _, registry, _ = definition_case
    path = root / "input_retirements.tsv"
    write_rows(path, [dict(asdict(registry.entries[0]), **change)])
    with pytest.raises(InputRetirementError):
        load_input_retirements(path)


def test_term_export_omits_retired_definition_but_keeps_original(definition_case, monkeypatch):
    from scripts import build_term_requests

    root, files, registry, _ = definition_case
    path = root / "input_retirements.tsv"
    write_rows(path, [asdict(x) for x in registry.entries])
    monkeypatch.setattr(build_term_requests, "REQUESTS_TSV", root / "term_requests.tsv")
    monkeypatch.setattr(build_term_requests, "INPUT_RETIREMENTS_TSV", path)
    assert build_term_requests.load_requests() == []
    assert load_curated_definitions(root / "term_requests.tsv")[registry.entries[0].identifier]
    assert row_sha256(files["term_requests.tsv"]) == registry.entries[0].row_sha256
    # Removing historical evidence must stop export, even before corpus validation.
    write_rows(root / "term_requests.tsv", [], list(files["term_requests.tsv"]))
    with pytest.raises(InputRetirementError, match="unmatched retirement rows"):
        build_term_requests.load_requests()
