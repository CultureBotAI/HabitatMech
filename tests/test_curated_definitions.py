from __future__ import annotations

import csv

import pytest

from habitatmech.curate.definitions import (
    DefinitionError,
    load_curated_definitions,
)
from habitatmech.curate.input_retirements import load_input_retirements


def test_authored_definitions_are_applied_to_generated_concepts(repo_root):
    from habitatmech.seed import build_corpus, build_document

    corpus = build_corpus()
    concepts = {concept.identifier: concept for concept in corpus.concepts}
    authored = load_curated_definitions(repo_root / "curation" / "term_requests.tsv")
    assert authored
    retired = {
        item.identifier: item
        for item in load_input_retirements(repo_root / "curation" / "input_retirements.tsv").entries
        if item.input_table == "term_requests.tsv"
    }
    assert retired.keys() <= authored.keys()  # Historical definitions stay inspectable.

    for identifier, definition in authored.items():
        if identifier in retired:
            retirement = retired[identifier]
            assert identifier not in concepts  # Do not recreate a duplicate native owner.
            successor = concepts[retirement.replacement_identifier]
            assert successor.grounding_status == "EXACT"
            doc = build_document(successor)
            assert any(
                event["action"] == "CURATION_INPUT_RETIRED"
                and retirement.row_sha256 in event["changes"]
                and "term_requests.tsv" in event["changes"]
                for event in doc["curation_history"]
            )
            continue
        concept = concepts[identifier]
        assert concept.label == definition.label
        assert concept.definition == definition.definition
        assert concept.definition_source == "HabitatMech"
        assert definition.parent_class in concept.parents
        if definition.parent_mode == "REPLACE":
            assert concept.parents == {definition.parent_class}

    example = concepts["habitatmech:GOLD.cd0b0940e5"]
    doc = build_document(example)
    assert any(
        event["action"] == "DEFINED"
        and event["curator"] == authored[example.identifier].curator
        for event in doc["curation_history"]
    )
    assert {synonym["synonym_text"] for synonym in doc["synonyms"]} >= {
        "Mammals: Human",
        "Human",
        "human host",
    }

    methane = build_document(concepts["habitatmech:GOLD.d510166905"])
    assert methane["xrefs"] == ["CHEBI:16183"]
    assert methane["parent_habitats"] == ["ENVO:00010483"]
    assert methane["grounding_status"] == "UNGROUNDED"
    assert methane["mapping_status"] == "REVIEWED"
    assert methane["source_attestations"] == [{
        "source": "GOLD",
        "source_id": "gold.ecosystem:4451",
        "source_label": "Methane",
        "source_path": "Engineered > Bioremediation > Hydrocarbon > Methane",
        "assertion_count": 2,
        "assertion_unit": "ORGANISM",
        "notes": "2 GOLD ecosystem node ids share this path; first shown. "
        "See data/raw/gold_ecosystem_paths.tsv.",
    }]
    definition_event = next(
        event for event in methane["curation_history"] if event["action"] == "DEFINED"
    )
    assert authored[methane["identifier"]].notes in definition_event["changes"]
    assert "Methane" not in {
        synonym["synonym_text"] for synonym in methane.get("synonyms", [])
    }


def test_methane_rationale_distinguishes_device_from_material(repo_root):
    definition = load_curated_definitions(repo_root / "curation" / "term_requests.tsv")[
        "habitatmech:GOLD.d510166905"
    ]
    assert definition.definition == (
        "An environmental material which is part of an engineered bioremediation "
        "system, is exposed to methane-containing gas, and supports microbially "
        "mediated methane oxidation."
    )
    assert definition.parent_mode == "REPLACE"
    assert "devices rather than matrices" in definition.notes
    assert "nonoxygenated contents, not methane production" in definition.notes
    assert "10.1007/s00253-020-10748-z" in definition.notes
    assert "Original source-member matrix and gas-exposure scope remain unverified" in definition.notes
    assert "over-specifies anaerobic methane production" not in definition.notes


def test_pending_definition_worklist_excludes_authored_and_rejected(repo_root):
    from scripts import build_term_requests, research_habitat

    pending = research_habitat.undefined_novel_terms()
    pending_ids = {identifier for _volume, _label, identifier in pending}
    authored = {
        row["identifier"] for row in build_term_requests.load_requests()
    }
    excluded = set(build_term_requests.excluded())

    assert not pending_ids & authored
    assert not pending_ids & excluded

    with (repo_root / "curation" / "decisions.tsv").open(
        newline="", encoding="utf-8"
    ) as fh:
        decisions = {row["identifier"]: row for row in csv.DictReader(fh, delimiter="\t")}
    expected = build_term_requests.unrequested(
        build_term_requests.load_corpus(), authored, decisions
    )
    assert pending == expected


def test_host_definition_batch_preserves_habitat_and_xref_semantics(repo_root):
    from habitatmech.seed import build_corpus, build_document

    expected = {
        "habitatmech:GOLD.44a2cbbd60": (
            "chelicerate-associated environment",
            "ENVO:01001002",
            {"NCBITaxon:6656"},
        ),
        "habitatmech:GOLD.184cc9e802": (
            "green-alga-associated environment",
            "ENVO:01001001",
            {"FOODON:03412502"},
        ),
        "habitatmech:GOLD.1cbfc76870": (
            "insect larva-associated environment",
            "ENVO:01001002",
            {"UBERON:0002548"},
        ),
        # Genus moved to ENVO:01001002 with the rest of the aquatic-invertebrate
        # host family (#210). ENVO:01001176 is true of an ascidian but is
        # asserted under ENVO:01001055 "animal part or small animal", so it
        # imports a size claim that is false of a whole adult sea squirt --
        # and ENVO routes its own cnidarian-associated environment under
        # ENVO:01001002 alone rather than through it.
        "habitatmech:GOLD.34c28836da": (
            "ascidian-associated environment",
            "ENVO:01001002",
            set(),
        ),
        "habitatmech:GOLD.e789c273d0": (
            "red-alga-associated environment",
            "ENVO:01001000",
            {"FOODON:03411743"},
        ),
        "habitatmech:GOLD.5e1a5d695c": (
            "lichen-associated environment",
            "ENVO:01001041",
            {"FOODON:03412345"},
        ),
        "habitatmech:GOLD.1276bea544": (
            "diatom-associated environment",
            "ENVO:01001000",
            {"NCBITaxon:2836"},
        ),
        "habitatmech:GOLD.6a7bcba80d": (
            "amoebozoan-associated environment",
            "ENVO:01001000",
            set(),
        ),
        "habitatmech:GOLD.769955119f": (
            "platyhelminth-associated environment",
            "ENVO:01001002",
            set(),
        ),
    }

    concepts = {concept.identifier: concept for concept in build_corpus().concepts}
    definitions = load_curated_definitions(repo_root / "curation" / "term_requests.tsv")
    for identifier, (label, parent, xrefs) in expected.items():
        concept = concepts[identifier]
        doc = build_document(concept)
        authored = definitions[identifier]
        assert concept.label == label
        assert parent in concept.parents
        assert xrefs <= set(doc.get("xrefs", []))
        assert set(authored.exact_synonyms) <= {
            synonym["synonym_text"] for synonym in doc.get("synonyms", [])
        }
        assert doc["definition_source"] == "HabitatMech"

    # ADD is deliberately backward-compatible: the authored ontology genus
    # supplements a true GOLD hierarchy edge rather than erasing it (#191).
    assert concepts["habitatmech:GOLD.1276bea544"].parents >= {
        "ENVO:01001000",
        "habitatmech:GOLD.02383c20a7",
    }


def test_curated_definition_loader_rejects_duplicate_identifiers(tmp_path):
    path = tmp_path / "definitions.tsv"
    header = (
        "identifier\trequested_label\tparent_class\tparent_label\tdefinition\t"
        "exact_synonym\tcurator\tdate\tnotes\n"
    )
    row = (
        "habitatmech:x\tx environment\tENVO:1\tenvironment\t"
        "An environment.\tX\ttest\t2026-08-21\tA considered definition.\n"
    )
    path.write_text(header + row + row, encoding="utf-8")

    with pytest.raises(DefinitionError, match="duplicate definition"):
        load_curated_definitions(path)


def test_curated_definition_loader_rejects_duplicate_labels(tmp_path):
    path = tmp_path / "definitions.tsv"
    header = (
        "identifier\trequested_label\tparent_class\tparent_label\tdefinition\t"
        "exact_synonym\tcurator\tdate\tnotes\n"
    )
    first = (
        "habitatmech:x\tshared environment\tENVO:1\tenvironment\t"
        "An environment.\tX\ttest\t2026-08-21\tA considered definition.\n"
    )
    second = (
        "habitatmech:y\t Shared   Environment \tENVO:2\thabitat\t"
        "A habitat.\tY\ttest\t2026-08-21\tAnother considered definition.\n"
    )
    path.write_text(header + first + second, encoding="utf-8")

    with pytest.raises(DefinitionError) as raised:
        load_curated_definitions(path)

    # The message has to name BOTH exits. Its first wording said only "merge
    # duplicate concepts before defining them", which is the wrong instruction
    # for the majority of real collisions: human-skin Lesion and fish-skin
    # Lesion share a source label and are different concepts, and merging them
    # would destroy the host distinction (#161).
    message = str(raised.value)
    assert "SAME_AS" in message, message
    assert "its own label" in message, message


def test_curated_definition_loader_rejects_unknown_parent_mode(tmp_path):
    path = tmp_path / "definitions.tsv"
    path.write_text(
        "identifier\trequested_label\tparent_class\tparent_label\tdefinition\t"
        "exact_synonym\tcurator\tdate\tnotes\tparent_mode\n"
        "habitatmech:x\tx environment\tENVO:1\tenvironment\t"
        "An environment.\tX\ttest\t2026-08-21\tA considered definition.\tRESET\n",
        encoding="utf-8",
    )

    with pytest.raises(DefinitionError, match="parent_mode 'RESET'"):
        load_curated_definitions(path)


@pytest.mark.parametrize("source_label", ["Dust", " dust "])
def test_renamed_genus_label_is_related_not_exact(source_label):
    from habitatmech import seed
    from habitatmech.curate.definitions import CuratedDefinition

    ontology = seed.OntologyIndex([
        {"term_id": "ENVO:00002008", "label": "dust", "ontology": "ENVO"},
    ], [])
    store = seed.ConceptStore(ontology)
    concept = store.get("habitatmech:test", source_label, "UNGROUNDED")
    concept.attestations = [{"source": "GOLD", "source_label": source_label}]
    definition = CuratedDefinition(
        identifier=concept.identifier, label="indoor dust",
        parent_class="ENVO:00002008", parent_label="dust",
        definition="A dust in an indoor setting.", exact_synonyms=("indoor particulate dust",),
        curator="test", date="2026-10-08", notes="Test scoped source-label retention.",
    )
    seed.apply_curated_definitions(store, {concept.identifier: definition})
    assert (source_label, "EXACT_SYNONYM") not in concept.synonyms
    assert concept.synonyms[(source_label, "RELATED_SYNONYM")] == "HabitatMech curation"
    assert ("indoor particulate dust", "EXACT_SYNONYM") in concept.synonyms
    doc = seed.build_document(concept)
    assert doc["source_attestations"] == concept.attestations
    event = next(e for e in doc["curation_history"] if e["action"] == "SOURCE_SYNONYM_SCOPED")
    assert "ENVO:00002008" in event["changes"]


@pytest.mark.parametrize(("parent_label", "synonym"), [
    ("dust", " DUST "),
    ("fresh water", "Fresh-water"),
    ("fresh water", "FRESH/WATER"),
    ("fresh water", "fresh (water)"),
])
def test_authored_exact_synonym_cannot_be_the_strict_genus(parent_label, synonym):
    from habitatmech import seed
    from habitatmech.curate.definitions import CuratedDefinition

    store = seed.ConceptStore(seed.OntologyIndex([
        {"term_id": "ENVO:test", "label": parent_label, "ontology": "ENVO"},
    ], []))
    concept = store.get("habitatmech:test", synonym, "UNGROUNDED")
    definition = CuratedDefinition(
        identifier=concept.identifier, label=f"indoor {parent_label}",
        parent_class="ENVO:test", parent_label=parent_label,
        definition=f"A {parent_label} in an indoor setting.", exact_synonyms=(synonym,),
        curator="test", date="2026-10-08", notes="An inconsistent exact synonym.",
    )
    with pytest.raises(DefinitionError, match="exact synonym.*strict genus"):
        seed.apply_curated_definitions(store, {concept.identifier: definition})
