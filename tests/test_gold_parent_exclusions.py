"""Source-context exclusions must never erase independent hierarchy evidence."""

from __future__ import annotations

import csv
from dataclasses import asdict, replace

import pytest

from habitatmech import seed
from habitatmech.curate.gold_parent_exclusions import (
    GoldParentExclusion,
    GoldParentExclusionError,
    load_gold_parent_exclusions,
)

PATH = "Environmental > Aquatic > Freshwater"
EXCLUSION = GoldParentExclusion(
    seed.mint("GOLD", PATH), PATH, "ENVO:00002030", "test", "2026-10-03",
    "Source context is not a strictly broader material class.",
)


def test_hydroponic_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.7e1e8d505b"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: {
        key: row for key, row in exclusions.items() if key != identifier
    })
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["habitatmech:GOLD.86cf49cefb"]
    assert not new.get("parent_habitats")
    assert new["curation_history"][:-1] == old["curation_history"]
    assert new["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["mapping_status"] == "SEEDED"
    assert new["grounding_status"] == "UNGROUNDED"
    attestation = new["source_attestations"][0]
    assert attestation["source_id"] == "gold.ecosystem:5551"
    assert attestation["source_path"] == exclusions[identifier].source_path
    assert attestation["assertion_count"] == 1
    assert attestation["assertion_unit"] == "ORGANISM"
    row = next(row for row in seed.read_tsv("gold_ecosystem_paths.tsv")
               if row["canonical_path"] == attestation["source_path"])
    assert set(row["gold_node_ids"].split("|")) == {"gold.ecosystem:5551", "gold.ecosystem:6284"}


def test_bituminous_sand_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    source = "habitatmech:GOLD.6a5b013cc9"
    identifier = "ENVO:03600013"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key != source
    }
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:00000076", "ENVO:00010483"]
    assert new["parent_habitats"] == ["ENVO:00010483"]
    additions = [e for e in new["curation_history"] if e not in old["curation_history"]]
    assert len(additions) == 1
    event = additions[0]
    assert [e for e in new["curation_history"] if e != event] == old["curation_history"]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-07T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    assert source in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "CLOSE"
    assert new["mapping_status"] == "REVIEWED"
    assert len(new["source_attestations"]) == 1
    attestation = new["source_attestations"][0]
    assert attestation["source_id"] == "gold.ecosystem:5840"
    assert attestation["source_path"] == "Engineered > Built environment > Mine > Oil sands"
    assert attestation["mapping_predicate"] == "skos:closeMatch"
    assert "assertion_count" not in attestation
    assert "assertion_unit" not in attestation
    assert "2 GOLD ecosystem node ids" in attestation["notes"]
    assert seed.mint("GOLD", attestation["source_path"]) == source
    row = next(row for row in seed.read_tsv(seed.RAW_DIR / "gold_ecosystem_paths.tsv")
               if row["canonical_path"] == attestation["source_path"])
    assert set(row["gold_node_ids"].split("|")) == {
        "gold.ecosystem:5840", "gold.ecosystem:5841",
    }


def write_table(path, rows):
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(asdict(EXCLUSION)), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def test_aquarium_sediment_exclusion_preserves_material_and_provenance(monkeypatch):
    identifier = "habitatmech:GOLD.44534a15ca"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key != identifier},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:00002007", "ENVO:00002198"]
    assert new["parent_habitats"] == ["ENVO:00002007"]
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["curator"] == "codex-gpt-5"
    assert "ENVO:00002198" in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["source_attestations"][0]["source_id"] == "gold.ecosystem:8037"
    assert new["source_attestations"][0]["source_path"] == exclusions[identifier].source_path
    assert new["source_attestations"][0]["mapping_predicate"] == "skos:narrowMatch"


def test_loader_round_trip_and_required_file(tmp_path):
    path = tmp_path / "exclusions.tsv"
    with pytest.raises(FileNotFoundError):
        load_gold_parent_exclusions(path)
    write_table(path, [asdict(EXCLUSION)])
    assert load_gold_parent_exclusions(path) == {EXCLUSION.identifier: EXCLUSION}


@pytest.mark.parametrize("field,value", [
    ("identifier", "ENVO:00002011"), ("parent_id", "not a curie"),
    ("source_path", ""), ("curator", ""), ("notes", "too short"),
    ("date", "20261003"), ("date", "2026-02-30"),
])
def test_loader_rejects_invalid_values(tmp_path, field, value):
    row = asdict(EXCLUSION)
    row[field] = value
    path = tmp_path / "exclusions.tsv"
    write_table(path, [row])
    with pytest.raises(GoldParentExclusionError):
        load_gold_parent_exclusions(path)


@pytest.mark.parametrize("contents", [
    "identifier\tnotes\n", "\t".join(asdict(EXCLUSION)) + "\n\t\n",
    "\t".join(asdict(EXCLUSION)) + "\n" + "\t".join(asdict(EXCLUSION).values()) + "\textra\n",
])
def test_loader_rejects_malformed_shape(tmp_path, contents):
    path = tmp_path / "exclusions.tsv"
    path.write_text(contents, encoding="utf-8")
    with pytest.raises(GoldParentExclusionError):
        load_gold_parent_exclusions(path)


def test_loader_rejects_duplicates(tmp_path):
    path = tmp_path / "exclusions.tsv"
    write_table(path, [asdict(EXCLUSION), asdict(EXCLUSION)])
    with pytest.raises(GoldParentExclusionError, match="duplicate"):
        load_gold_parent_exclusions(path)


def gold_rows():
    rows = []
    for path in ["Environmental", "Environmental > Aquatic", PATH, PATH + " > Sediment"]:
        levels = path.split(" > ")
        row = {key: levels[i] if i < len(levels) else "" for i, key in enumerate(seed.GOLD_LEVELS)}
        row.update(canonical_path=path, leaf_label=levels[-1], depth=str(len(levels)),
                   gold_node_ids="gold.ecosystem:1", organism_count="2")
        rows.append(row)
    return rows


def ontology(edges=(), freshwater_synonyms=""):
    terms = [{"term_id": term, "ontology": "ENVO", "label": label, "synonyms": ""}
             for term, label in [("ENVO:00002011", "Freshwater"),
                                 ("ENVO:00002030", "Aquatic")]]
    terms[0]["synonyms"] = freshwater_synonyms
    return seed.OntologyIndex(terms, list(edges))


@pytest.mark.parametrize("independent_parent", [False, True])
def test_only_source_contribution_is_excluded(independent_parent):
    edges = ([{"subject": "ENVO:00002011", "predicate": "rdfs:subClassOf",
               "object": EXCLUSION.parent_id}] if independent_parent else [])
    store = seed.ConceptStore(ontology(edges))
    resolved = seed.ingest_gold(store, gold_rows(), {}, seed.Counter(),
                                parent_exclusions={EXCLUSION.identifier: EXCLUSION})
    child = store.concepts[resolved[PATH]]
    assert (EXCLUSION.parent_id in child.parents) is independent_parent
    assert child.attestations[0]["source_path"] == PATH
    assert child.attestations[0]["assertion_count"] == 2
    assert child.identifier in store.concepts[resolved[PATH + " > Sediment"]].parents
    doc = seed.build_document(child)
    assert doc["mapping_status"] == "SEEDED"
    assert doc["grounding_status"] == "EXACT"
    assert doc["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"
    assert doc == seed.build_document(child)


def test_independent_curator_parent_is_preserved():
    decision = seed.Decision(
        EXCLUSION.identifier, "GROUND_AS_PARENT", EXCLUSION.parent_id, "Aquatic",
        "NARROW", "test", "2026-10-03", "Independent curator parent contribution.",
    )
    store = seed.ConceptStore(ontology())
    resolved = seed.ingest_gold(
        store, gold_rows(), {}, seed.Counter(),
        decisions={decision.identifier: decision},
        parent_exclusions={EXCLUSION.identifier: EXCLUSION},
    )
    child = store.concepts[resolved[PATH]]
    assert child.parents == {EXCLUSION.parent_id}
    assert child.gold_parent_exclusions_applied == [EXCLUSION]
    assert seed.build_document(child)["mapping_status"] == "REVIEWED"


@pytest.mark.parametrize("reverse_rows", [False, True])
def test_independent_gold_source_parent_is_preserved(reverse_rows):
    rows = gold_rows()
    other_path = "Environmental > Aquatic > Springwater"
    rows.append({
        **rows[2], "canonical_path": other_path, "leaf_label": "Springwater",
        "ecosystem_type": "Springwater", "gold_node_ids": "gold.ecosystem:2",
    })
    if reverse_rows:
        rows.reverse()
    store = seed.ConceptStore(ontology(freshwater_synonyms="Springwater"))
    resolved = seed.ingest_gold(
        store, rows, {}, seed.Counter(),
        parent_exclusions={EXCLUSION.identifier: EXCLUSION},
    )
    assert resolved[PATH] == resolved[other_path]
    child = store.concepts[resolved[PATH]]
    assert child.parents == {EXCLUSION.parent_id}
    assert {a["source_path"] for a in child.attestations} == {PATH, other_path}
    assert child.gold_parent_exclusions_applied == [EXCLUSION]


def test_identity_merge_makes_existing_exclusion_stale():
    decision = seed.Decision(
        EXCLUSION.identifier, "GROUND", EXCLUSION.parent_id, "Aquatic", "EXACT",
        "test", "2026-10-03", "Synthetic identity change invalidates the old exclusion.",
    )
    with pytest.raises(GoldParentExclusionError, match="stale"):
        seed.ingest_gold(
            seed.ConceptStore(ontology()), gold_rows(), {}, seed.Counter(),
            decisions={decision.identifier: decision},
            parent_exclusions={EXCLUSION.identifier: EXCLUSION},
        )


@pytest.mark.parametrize("exclusion", [
    replace(EXCLUSION, parent_id="ENVO:99999999"),
    replace(EXCLUSION, source_path="Environmental > Other"),
    replace(EXCLUSION, identifier="habitatmech:GOLD.0000000000"),
    replace(EXCLUSION, identifier=seed.mint("GOLD", "Environmental"), source_path="Environmental"),
])
def test_stale_or_unmatched_exclusion_stops_ingest(exclusion):
    with pytest.raises(GoldParentExclusionError, match="stale|unmatched"):
        seed.ingest_gold(seed.ConceptStore(ontology()), gold_rows(), {}, seed.Counter(),
                         parent_exclusions={exclusion.identifier: exclusion})


def test_real_corpus_changes_only_subterranean_estuary_parent_and_audit(tmp_path, monkeypatch):
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    identifier = "habitatmech:GOLD.58415258eb"
    empty = tmp_path / "empty.tsv"
    write_table(empty, [
        asdict(row) for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key != identifier
    ])
    monkeypatch.setattr(seed, "GOLD_PARENT_EXCLUSIONS_PATH", empty)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert after.keys() == before.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["habitatmech:GOLD.115edc36f8"]
    assert not new.get("parent_habitats")
    assert new["curation_history"][:-1] == old["curation_history"]
    assert new["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "UNGROUNDED"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD",
        "source_id": "gold.ecosystem:8255",
        "source_label": "Subterranean estuary",
        "source_path": (
            "Environmental > Aquatic > Marine > Intertidal zone > Subterranean estuary"
        ),
    }]


def test_lake_and_subtidal_curation_has_exact_corpus_scope(monkeypatch):
    freshwater = "habitatmech:GOLD.51eb0120ab"
    deep = "habitatmech:GOLD.937bf682c4"
    coastal = "habitatmech:GOLD.059724892c"
    targets = {freshwater, deep, coastal}
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    decisions = seed.load_decisions(seed.DECISIONS_PATH)
    for identifier in (freshwater, deep):
        decisions[identifier] = replace(
            decisions[identifier], object_id="", object_label="", category="",
            relation="parent", curator="claude-opus-5", date="2026-08-12",
            review_depth="CLASS", notes=(
                "Class-level sweep (see docs/HARMONIZATION.md#class-level-sweep): "
                "no term in the vendored slice matched this label by any search route. "
                "Whether the concept is a habitat at all was NOT assessed, so this "
                "is not yet a term-request candidate."
            ),
        )
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key not in targets
    }
    monkeypatch.setattr(seed, "load_decisions", lambda path: decisions)
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets
    assert after[freshwater]["parent_habitats"] == ["ENVO:00000058"]
    assert after[deep]["parent_habitats"] == [
        "ENVO:00000058", "habitatmech:GOLD.21222434e2",
    ]
    assert not after[coastal].get("parent_habitats")
    assert after[coastal]["curation_history"][:-1] == before[coastal]["curation_history"]
    for identifier in targets:
        old, new = before[identifier], after[identifier]
        allowed = {"parent_habitats", "mapping_status", "curation_history"}
        for field in (old.keys() | new.keys()) - allowed:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == "UNGROUNDED"
        assert new["mapping_status"] == ("SEEDED" if identifier == coastal else "REVIEWED")
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert "mapping_predicate" not in attestation
        assert "assertion_count" not in attestation
        assert "assertion_unit" not in attestation
        old_seed = [e for e in old["curation_history"] if e["action"] == "SEEDED_FROM_SOURCES"]
        new_seed = [e for e in new["curation_history"] if e["action"] == "SEEDED_FROM_SOURCES"]
        assert new_seed == old_seed
    for identifier in (freshwater, deep):
        decision_events = [
            event for event in after[identifier]["curation_history"]
            if event["action"] == "CONFIRM_UNGROUNDED"
        ]
        assert len(decision_events) == 1
        assert decision_events[0]["timestamp"] == "2026-10-06T00:00:00Z"
        assert "[CLASS-level]" not in decision_events[0]["changes"]


def test_subtidal_supratidal_swamp_curation_has_exact_scope(monkeypatch):
    zone = "habitatmech:GOLD.313e2bf386"
    sediment = "habitatmech:GOLD.785879d721"
    supra = "habitatmech:GOLD.2ef6207bd1"
    swamp_source = "habitatmech:GOLD.0f3918255c"
    swamp = "ENVO:00000233"
    targets = {zone, sediment, supra, swamp}
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    decisions = seed.load_decisions(seed.DECISIONS_PATH)
    decisions[sediment] = replace(
        decisions[sediment], object_id="", object_label="", category="",
        relation="parent", curator="claude-opus-5", date="2026-08-12",
        review_depth="CLASS", notes=(
            "Class-level sweep (see docs/HARMONIZATION.md#class-level-sweep): "
            "no term in the vendored slice matched this label by any search route. "
            "Whether the concept is a habitat at all was NOT assessed, so this "
            "is not yet a term-request candidate."
        ),
    )
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key not in {zone, sediment, supra, swamp_source}
    }
    monkeypatch.setattr(seed, "load_decisions", lambda path: decisions)
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets
    expected_parents = {
        zone: [], sediment: ["ENVO:03000033"], supra: ["ENVO:01000124"],
        swamp: ["ENVO:01001209"],
    }
    for identifier in targets:
        old, new = before[identifier], after[identifier]
        assert new.get("parent_habitats", []) == expected_parents[identifier]
        allowed = {"parent_habitats", "curation_history"}
        if identifier == sediment:
            allowed.add("mapping_status")
        for field in (old.keys() | new.keys()) - allowed:
            assert new.get(field) == old.get(field), (identifier, field)
        exclusions = [e for e in new["curation_history"]
                      if e["action"] == "SOURCE_PARENT_EXCLUDED"]
        assert len(exclusions) == 1
        exclusion = exclusions[0]
        assert exclusion not in old["curation_history"]
        assert (swamp_source if identifier == swamp else identifier) in exclusion["changes"]
        if identifier != sediment:
            assert [e for e in new["curation_history"] if e != exclusion] == old["curation_history"]
        assert [e for e in new["curation_history"] if e["action"] == "SEEDED_FROM_SOURCES"] == [
            e for e in old["curation_history"] if e["action"] == "SEEDED_FROM_SOURCES"
        ]
    assert after[sediment]["grounding_status"] == "UNGROUNDED"
    assert after[sediment]["mapping_status"] == "REVIEWED"
    events = [e for e in after[sediment]["curation_history"]
              if e["action"] == "CONFIRM_UNGROUNDED"]
    assert len(events) == 1
    event = events[0]
    assert event["timestamp"] == "2026-10-06T00:00:00Z"
    assert "[CLASS-level]" not in event["changes"]
    for identifier in (zone, sediment, supra):
        assert "assertion_count" not in after[identifier]["source_attestations"][0]
    assert "mapping_predicate" not in after[sediment]["source_attestations"][0]
    assert after[supra]["source_attestations"][0]["mapping_predicate"] == "skos:narrowMatch"
    assert len(after[swamp]["source_attestations"]) == 3
    assert len(after[swamp]["characteristic_taxa"]) == 26


def test_intertidal_pool_and_bush_exclusions_have_exact_scope(monkeypatch):
    zone = "habitatmech:GOLD.115edc36f8"
    pool = "habitatmech:GOLD.d39a2ed099"
    bush = "habitatmech:GOLD.b36274f0b9"
    removed = {
        zone: "ENVO:00001999", pool: "ENVO:00002011", bush: "ENVO:00000215",
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key not in removed
    }
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == set(removed)
    for identifier, parent in removed.items():
        old, new = before[identifier], after[identifier]
        assert parent in old["parent_habitats"]
        assert new.get("parent_habitats", []) == [
            value for value in old["parent_habitats"] if value != parent
        ]
        assert new["curation_history"][:-1] == old["curation_history"]
        assert new["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["mapping_status"] == "SEEDED"
    assert after[zone]["parent_habitats"] == ["ENVO:00000316"]
    assert after[zone]["grounding_status"] == "NARROW"
    assert after[zone]["source_attestations"][0]["assertion_count"] == 77
    assert after[zone]["source_attestations"][0]["assertion_unit"] == "ORGANISM"
    assert after[zone]["source_attestations"][0]["source_id"] == "gold.ecosystem:3770"
    assert "2 GOLD ecosystem node ids" in after[zone]["source_attestations"][0]["notes"]
    for identifier, node in ((pool, "gold.ecosystem:8268"), (bush, "gold.ecosystem:5751")):
        assert after[identifier]["grounding_status"] == "UNGROUNDED"
        attestation = after[identifier]["source_attestations"][0]
        assert attestation["source_id"] == node
        assert "assertion_count" not in attestation
        assert "assertion_unit" not in attestation
        assert "mapping_predicate" not in attestation
    assert "2 GOLD ecosystem node ids" in after[pool]["source_attestations"][0]["notes"]
    assert zone in after["ENVO:00000241"]["parent_habitats"]
    assert "ENVO:00000192" in after["ENVO:00000241"]["parent_habitats"]
    # Parent exclusions do not alter children; their own curation remains independent.
    assert after["habitatmech:GOLD.943a41f487"] == before["habitatmech:GOLD.943a41f487"]
    assert after["habitatmech:GOLD.d29a0aa94b"] == before["habitatmech:GOLD.d29a0aa94b"]


def test_volcanic_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.72de01aaaa"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key != identifier
    }
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:00000094", "ENVO:00001999"]
    assert new["parent_habitats"] == ["ENVO:00000094"]
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-06T00:00:00Z"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "NARROW"
    assert new["mapping_status"] == "SEEDED"
    assert len(new["source_attestations"]) == 1
    attestation = new["source_attestations"][0]
    assert attestation["source_id"] == "gold.ecosystem:3772"
    assert attestation["source_path"] == "Environmental > Aquatic > Marine > Volcanic"
    assert attestation["mapping_predicate"] == "skos:narrowMatch"
    assert attestation["assertion_count"] == 107
    assert attestation["assertion_unit"] == "ORGANISM"
    assert "2 GOLD ecosystem node ids" in attestation["notes"]
    row = next(row for row in seed.read_tsv(seed.RAW_DIR / "gold_ecosystem_paths.tsv")
               if row["canonical_path"] == attestation["source_path"])
    assert set(row["gold_node_ids"].split("|")) == {
        "gold.ecosystem:3772", "gold.ecosystem:4022",
    }


def test_water_ice_core_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    source = "habitatmech:GOLD.d023ed65ca"
    identifier = "ENVO:01001530"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key != source
    }
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:00000019", "ENVO:01000293"]
    assert new["parent_habitats"] == ["ENVO:01000293"]
    additions = [e for e in new["curation_history"] if e not in old["curation_history"]]
    assert len(additions) == 1
    event = additions[0]
    assert [e for e in new["curation_history"] if e != event] == old["curation_history"]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-06T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    assert source in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "CLOSE"
    assert new["mapping_status"] == "REVIEWED"
    assert new["source_attestations"] == [{
        "source": "GOLD",
        "source_id": "gold.ecosystem:7982",
        "source_label": "Ice core",
        "source_path": (
            "Environmental > Aquatic > Non-marine Saline and Alkaline > Saline lake > Ice core"
        ),
        "mapping_predicate": "skos:closeMatch",
    }]
    assert seed.mint("GOLD", new["source_attestations"][0]["source_path"]) == source


@pytest.mark.parametrize("source,identifier,source_path,parent,genus", [
    (
        "habitatmech:GOLD.2082ed6ba7", "habitatmech:GOLD.2082ed6ba7",
        "Engineered > Built environment > City > Subway > Metal surface",
        "habitatmech:GOLD.961229841c", None,
    ),
    (
        "habitatmech:GOLD.76a710ae9c", "ENVO:01001069",
        "Engineered > Bioremediation > Metal", "habitatmech:GOLD.5f0e9e816a",
        "ENVO:00010483",
    ),
])
def test_metal_exclusions_change_only_target_context_parent_and_audit(
    monkeypatch, source, identifier, source_path, parent, genus,
):
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(source)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    assert seed.mint("GOLD", source_path) == source
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ([genus, parent] if genus else [parent])
    if genus:
        assert new["parent_habitats"] == [genus]
    else:
        assert "parent_habitats" not in new
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-09T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    for value in (source, source_path, parent):
        assert value in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    if genus:
        assert new["grounding_status"] == "CLOSE"
        assert new["mapping_status"] == "REVIEWED"
        assert new["synonyms"] == [
            {"synonym_text": "Metal", "synonym_type": "RELATED_SYNONYM", "source": "GOLD"},
            {"synonym_text": "metal", "synonym_type": "EXACT_SYNONYM", "source": "ENVO"},
        ]
        assert new["source_attestations"] == [{
            "source": "GOLD", "source_id": "gold.ecosystem:3529", "source_label": "Metal",
            "source_path": source_path, "mapping_predicate": "skos:closeMatch",
            "assertion_count": 13, "assertion_unit": "ORGANISM",
            "notes": ("3 GOLD ecosystem node ids share this path; first shown. "
                      "See data/raw/gold_ecosystem_paths.tsv."),
        }]
    else:
        assert new["grounding_status"] == "UNGROUNDED"
        assert new["mapping_status"] == "SEEDED"
        assert new["source_attestations"] == [{
            "source": "GOLD", "source_id": "gold.ecosystem:5462",
            "source_label": "Metal surface", "source_path": source_path,
        }]


@pytest.mark.parametrize("source", [
    "habitatmech:GOLD.2082ed6ba7", "habitatmech:GOLD.76a710ae9c",
])
@pytest.mark.parametrize("field,value", [
    ("source_path", "Engineered > Stale source path"),
    ("parent_id", "ENVO:00002007"),
])
def test_metal_exclusions_reject_stale_source_guards(monkeypatch, source, field, value):
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusions[source] = replace(exclusions[source], **{field: value})
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    with pytest.raises(GoldParentExclusionError, match="stale"):
        seed.build_corpus()


def test_concrete_surface_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.d4694eed69"
    parent = "habitatmech:GOLD.961229841c"
    source_path = "Engineered > Built environment > City > Subway > Concrete surface"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(identifier)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == [parent]
    assert "parent_habitats" not in new
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-08T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "UNGROUNDED"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:5465",
        "source_label": "Concrete surface", "source_path": source_path,
    }]
    assert seed.mint("GOLD", source_path) == identifier


def test_bagasse_and_bench_exclusions_change_only_context_parents_and_audit(monkeypatch):
    bagasse = "ENVO:00002872"
    bench = "habitatmech:GOLD.4f9191d466"
    sources = {"habitatmech:GOLD.feb21b0386", bench}
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key not in sources
    }
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {bagasse, bench}
    assert before[bagasse]["parent_habitats"] == ["ENVO:00002264", "mesh:D062611"]
    assert after[bagasse]["parent_habitats"] == ["ENVO:00002264"]
    assert before[bench]["parent_habitats"] == ["habitatmech:GOLD.961229841c"]
    assert "parent_habitats" not in after[bench]
    for identifier in (bagasse, bench):
        old, new = before[identifier], after[identifier]
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-07T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["mapping_status"] == "SEEDED"
    attestation = after[bagasse]["source_attestations"][0]
    assert attestation["source_path"] == "Engineered > Solid waste > Bagasse"
    assert attestation["source_id"] == "gold.ecosystem:4925"
    assert attestation["assertion_count"] == 23
    assert attestation["assertion_unit"] == "ORGANISM"
    assert "3 GOLD ecosystem node ids" in attestation["notes"]
    assert after[bench]["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:5464", "source_label": "Bench surface",
        "source_path": "Engineered > Built environment > City > Subway > Bench surface",
    }]


def test_benzene_exclusion_changes_only_chemical_context_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.d6979edc0e"
    parent = "habitatmech:GOLD.e77998b825"
    source_path = "Engineered > Bioremediation > Hydrocarbon > Benzene"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(identifier)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == [parent]
    assert "parent_habitats" not in new
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-07T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "UNGROUNDED"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:3863", "source_label": "Benzene",
        "source_path": source_path,
    }]
    assert seed.mint("GOLD", source_path) == identifier
    assert after[parent]["grounding_status"] == "NOT_APPLICABLE"
    assert after[parent]["xrefs"] == ["CHEBI:24632"]


def test_hydrocarbon_exclusion_changes_only_bioremediation_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.e77998b825"
    parent = "habitatmech:GOLD.5f0e9e816a"
    source_path = "Engineered > Bioremediation > Hydrocarbon"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(identifier)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    assert seed.mint("GOLD", source_path) == identifier
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == [parent]
    assert "parent_habitats" not in new
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-08T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    assert identifier in event["changes"]
    assert source_path in event["changes"]
    assert parent in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "NOT_APPLICABLE"
    assert new["mapping_status"] == "REVIEWED"
    assert new["xrefs"] == ["CHEBI:24632"]
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:3525",
        "source_label": "Hydrocarbon", "source_path": source_path,
        "assertion_count": 1, "assertion_unit": "ORGANISM",
        "notes": ("3 GOLD ecosystem node ids share this path; first shown. "
                  "See data/raw/gold_ecosystem_paths.tsv."),
    }]
    row = next(row for row in seed.read_tsv(seed.RAW_DIR / "gold_ecosystem_paths.tsv")
               if row["canonical_path"] == source_path)
    assert set(row["gold_node_ids"].split("|")) == {
        "gold.ecosystem:3525", "gold.ecosystem:3864", "gold.ecosystem:4300",
    }
    assert "parent_habitats" not in after["habitatmech:GOLD.d6979edc0e"]


def test_biochar_exclusion_changes_only_production_context_parent_and_audit(monkeypatch):
    identifier = "ENVO:2000007"
    source = "habitatmech:GOLD.442a77e51e"
    parent = "habitatmech:GOLD.a744ade0d8"
    source_path = "Engineered > Industrial production > Biochar"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(source)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:01000560", parent]
    assert new["parent_habitats"] == ["ENVO:01000560"]
    additions = [e for e in new["curation_history"] if e not in old["curation_history"]]
    assert len(additions) == 1
    event = additions[0]
    assert [e for e in new["curation_history"] if e != event] == old["curation_history"]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-07T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    assert source in event["changes"]
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "EXACT"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:4616", "source_label": "Biochar",
        "source_path": source_path, "mapping_predicate": "skos:exactMatch",
        "notes": ("3 GOLD ecosystem node ids share this path; first shown. "
                  "See data/raw/gold_ecosystem_paths.tsv."),
    }]
    assert seed.mint("GOLD", source_path) == source
    waste_biochar = "habitatmech:GOLD.3b36f6b3d2"
    assert after[waste_biochar] == before[waste_biochar]
    assert after[waste_biochar]["parent_habitats"] == [identifier]


def test_qualified_biochar_excludes_only_waste_context_and_appends_audit(monkeypatch):
    identifier = "habitatmech:GOLD.3b36f6b3d2"
    parent = "ENVO:00002873"
    source_path = "Engineered > Solid waste > Organic waste > Biochar"
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(identifier)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == [parent, "ENVO:2000007"]
    assert new["parent_habitats"] == ["ENVO:2000007"]
    assert new["curation_history"][:-1] == old["curation_history"]
    assert new["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"
    assert new["curation_history"][-1]["timestamp"] == "2026-10-11T00:00:00Z"
    assert new["curation_history"][-1]["curator"] == "codex-gpt-5"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "NARROW"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:8414", "source_label": "Biochar",
        "source_path": source_path, "mapping_predicate": "skos:narrowMatch",
        "notes": ("2 GOLD ecosystem node ids share this path; first shown. "
                  "See data/raw/gold_ecosystem_paths.tsv."),
    }]
    assert seed.mint("GOLD", source_path) == identifier
    row = next(row for row in seed.read_tsv(seed.RAW_DIR / "gold_ecosystem_paths.tsv")
               if row["canonical_path"] == source_path)
    assert set(row["gold_node_ids"].split("|")) == {
        "gold.ecosystem:8414", "gold.ecosystem:8415",
    }


def test_engineered_biofilm_exclusions_change_only_context_parents_and_audit(monkeypatch):
    targets = {
        "habitatmech:GOLD.6b1f16702e": (
            "Engineered > Bioreactor > Aerobic > Biofilm", "ENVO:00002126",
        ),
        "habitatmech:GOLD.b77f846671": (
            "Engineered > Bioreactor > Microbial fuel cells/MFC > Cathode > Biofilm",
            "habitatmech:GOLD.5d36b86f15",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    for identifier, (source_path, parent) in targets.items():
        exclusion = exclusions.pop(identifier)
        assert exclusion.source_path == source_path
        assert exclusion.parent_id == parent
        assert seed.mint("GOLD", source_path) == identifier
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (source_path, parent) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == ["ENVO:00002034", parent]
        assert new["parent_habitats"] == ["ENVO:00002034"]
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-07T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == "NARROW"
        assert new["mapping_status"] == "SEEDED"
        assert new["source_attestations"][0]["source_path"] == source_path
        assert new["source_attestations"][0]["mapping_predicate"] == "skos:narrowMatch"
    aerobic = after["habitatmech:GOLD.6b1f16702e"]["source_attestations"][0]
    assert aerobic["source_id"] == "gold.ecosystem:5472"
    assert aerobic["assertion_count"] == 1
    assert aerobic["assertion_unit"] == "ORGANISM"
    assert "2 GOLD ecosystem node ids" in aerobic["notes"]
    cathode = after["habitatmech:GOLD.b77f846671"]["source_attestations"][0]
    assert cathode["source_id"] == "gold.ecosystem:7659"
    assert {"assertion_count", "assertion_unit", "notes"}.isdisjoint(cathode)


def test_biocathode_biofilm_exclusion_changes_only_context_parent_and_audit(monkeypatch):
    identifier = "habitatmech:GOLD.5eaebd18a7"
    parent = "habitatmech:GOLD.a06aa6619e"
    source_path = (
        "Engineered > Industrial production > Engineered product > Biocathode > Biofilm"
    )
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    exclusion = exclusions.pop(identifier)
    assert exclusion.source_path == source_path
    assert exclusion.parent_id == parent
    assert seed.mint("GOLD", source_path) == identifier
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == {identifier}
    old, new = before[identifier], after[identifier]
    assert old["parent_habitats"] == ["ENVO:00002034", parent]
    assert new["parent_habitats"] == ["ENVO:00002034"]
    assert new["curation_history"][:-1] == old["curation_history"]
    event = new["curation_history"][-1]
    assert event["action"] == "SOURCE_PARENT_EXCLUDED"
    assert event["timestamp"] == "2026-10-07T00:00:00Z"
    assert event["curator"] == "codex-gpt-5"
    for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
        assert new.get(field) == old.get(field), field
    assert new["grounding_status"] == "NARROW"
    assert new["mapping_status"] == "SEEDED"
    assert new["source_attestations"] == [{
        "source": "GOLD", "source_id": "gold.ecosystem:5682", "source_label": "Biofilm",
        "source_path": source_path, "mapping_predicate": "skos:narrowMatch",
    }]


def test_reviewed_engineered_context_exclusions_have_exact_corpus_scope(monkeypatch):
    targets = {
        "habitatmech:GOLD.080ba885f8": (
            "Engineered > Bioreactor > Microbial fuel cells/MFC > Anode > Biofilm",
            "habitatmech:GOLD.9b7ba22de1", "ENVO:00002034", "gold.ecosystem:7658",
            1, False, "SEEDED",
        ),
        "habitatmech:GOLD.6940086ae0": (
            "Engineered > Bioreactor > Photobioreactor (PBR) > Biofilm",
            "ENVO:03600077", "ENVO:00002034", "gold.ecosystem:5845",
            None, True, "SEEDED",
        ),
        "habitatmech:GOLD.6e59960397": (
            "Engineered > Industrial production > Engineered product > Bioanode > Biofilm",
            "habitatmech:GOLD.bfec1d2ae2", "ENVO:00002034", "gold.ecosystem:5648",
            None, False, "SEEDED",
        ),
        "habitatmech:GOLD.262a789a98": (
            "Engineered > Bioreactor > SSF (Solid state fermentation) > Aerobic > Biomass",
            "ENVO:00002126", "ENVO:01000155", "gold.ecosystem:7775",
            None, False, "SEEDED",
        ),
        "habitatmech:GOLD.82a6b2e83f": (
            "Engineered > Bioreactor > SSF (Solid state fermentation) > Unclassified > Biomass",
            "habitatmech:GOLD.3af6ca6cc3", "ENVO:01000155", "gold.ecosystem:7766",
            9, False, "SEEDED",
        ),
        "habitatmech:GOLD.6dd85a8177": (
            "Engineered > Bioreactor > Anaerobic > Biomass",
            "ENVO:00002124", "ENVO:01000155", "gold.ecosystem:8164",
            3, True, "REVIEWED",
        ),
        "habitatmech:GOLD.555431c596": (
            "Engineered > Bioreactor > Partial-Nitrification/Anammox (PNA) > Aerobic zone > Biomass",
            "habitatmech:GOLD.b0f6a1ef74", "ENVO:01000155", "gold.ecosystem:8550",
            None, False, "SEEDED",
        ),
        "habitatmech:GOLD.c4bf3d0c83": (
            "Engineered > Bioremediation > Terephthalate > Wastewater > Bioreactor",
            "habitatmech:GOLD.9ab362de60", "ENVO:00002123", "gold.ecosystem:4302",
            None, False, "SEEDED",
        ),
        "habitatmech:GOLD.15c94449af": (
            "Engineered > Solid waste > Wood > Composting > Bioreactor",
            "habitatmech:GOLD.861074d2dd", "ENVO:00002123", "gold.ecosystem:4856",
            None, False, "SEEDED",
        ),
        "habitatmech:GOLD.cb827f4a50": (
            "Engineered > Solid waste > Unknown material > Composting > Bioreactor",
            "habitatmech:GOLD.52f7aa2371", "ENVO:00002123", "gold.ecosystem:4966",
            1, False, "SEEDED",
        ),
        "habitatmech:GOLD.00fe86978b": (
            "Engineered > Solid waste > Grass > Composting > Bioreactor",
            "habitatmech:GOLD.143ceb8669", "ENVO:00002123", "gold.ecosystem:4873",
            None, False, "SEEDED",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    for identifier, (source_path, parent, *_) in targets.items():
        exclusion = exclusions.pop(identifier)
        assert exclusion.source_path == source_path
        assert exclusion.parent_id == parent
        assert seed.mint("GOLD", source_path) == identifier
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, values in targets.items():
        source_path, parent, genus, source_id, count, collapsed, status = values
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([genus, parent])
        assert new["parent_habitats"] == [genus]
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-07T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert parent in event["changes"]
        assert source_path in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == "NARROW"
        assert new["mapping_status"] == status
        expected = {
            "source": "GOLD", "source_id": source_id,
            "source_label": new["label"], "source_path": source_path,
            "mapping_predicate": "skos:narrowMatch",
        }
        if count is not None:
            expected.update(assertion_count=count, assertion_unit="ORGANISM")
        if collapsed:
            expected["notes"] = (
                "2 GOLD ecosystem node ids share this path; first shown. "
                "See data/raw/gold_ecosystem_paths.tsv."
            )
        assert new["source_attestations"] == [expected]


def test_thalassic_and_thrombolite_curation_has_exact_scope(monkeypatch):
    thalassic = "habitatmech:GOLD.3fece6dbf7"
    quality = "ENVO:01001667"
    marine = "habitatmech:GOLD.7937011195"
    microbialite = "habitatmech:GOLD.e53e2c6e8e"
    freshwater = "habitatmech:GOLD.b8b289be4a"
    targets = {thalassic, marine, microbialite}
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    decisions = seed.load_decisions(seed.DECISIONS_PATH)
    decision = decisions.pop(thalassic)
    assert decision.review_depth == "ITEM"
    assert decision.decision == "CONFIRM_UNGROUNDED"
    assert decision.object_id == quality
    assert decision.relation == "xref"
    exclusions = {
        key: row for key, row in load_gold_parent_exclusions(
            seed.GOLD_PARENT_EXCLUSIONS_PATH
        ).items() if key not in targets
    }
    monkeypatch.setattr(seed, "load_decisions", lambda path: decisions)
    monkeypatch.setattr(seed, "load_gold_parent_exclusions", lambda path: exclusions)
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() - after.keys() == {quality}
    assert after.keys() - before.keys() == {thalassic}
    assert {key for key in before.keys() & after.keys()
            if before[key] != after[key]} == {marine, microbialite}
    assert after[freshwater] == before[freshwater]
    assert after[freshwater]["parent_habitats"] == [microbialite]
    assert before[microbialite]["parent_habitats"] == ["ENVO:00002011", "ENVO:03600064"]
    assert after[microbialite]["parent_habitats"] == ["ENVO:03600064"]
    assert before[marine]["parent_habitats"] == ["habitatmech:GOLD.115edc36f8"]
    assert not after[marine].get("parent_habitats")
    for identifier in (marine, microbialite):
        old, new = before[identifier], after[identifier]
        assert new["curation_history"][:-1] == old["curation_history"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert "assertion_count" not in new["source_attestations"][0]
        assert "assertion_unit" not in new["source_attestations"][0]
    assert after[marine]["mapping_status"] == "SEEDED"
    assert after[microbialite]["mapping_status"] == "REVIEWED"
    assert "2 GOLD ecosystem node ids" in after[microbialite]["source_attestations"][0]["notes"]

    old, new = before[quality], after[thalassic]
    assert old["grounding_status"] == "EXACT"
    assert new["grounding_status"] == "UNGROUNDED"
    assert new["mapping_status"] == "REVIEWED"
    assert new["label"] == "Thalassic"
    assert new["habitat_category"] == old["habitat_category"] == "AQUATIC"
    assert new["xrefs"] == [quality]
    for field in ("parent_habitats", "definition", "definition_source"):
        assert field not in new
    attestation = new["source_attestations"][0]
    assert old["source_attestations"][0]["mapping_predicate"] == "skos:exactMatch"
    assert "mapping_predicate" not in attestation
    assert new["source_attestations"] == [
        {key: value for key, value in old["source_attestations"][0].items()
         if key != "mapping_predicate"}
    ]
    assert attestation["source_id"] == "gold.ecosystem:3976"
    assert attestation["assertion_count"] == 1
    assert attestation["assertion_unit"] == "ORGANISM"
    assert seed.mint("GOLD", attestation["source_path"]) == thalassic
    assert [e["action"] for e in new["curation_history"]] == [
        "SEEDED_FROM_SOURCES", "CONFIRM_UNGROUNDED", "SOURCE_PARENT_EXCLUDED",
    ]
    # Seed events summarize the current reproducible build, not append-only history.
    for field in ("timestamp", "curator", "action"):
        assert new["curation_history"][0][field] == old["curation_history"][0][field]
    for identifier in targets:
        assert after[identifier]["curation_history"][-1]["action"] == "SOURCE_PARENT_EXCLUDED"


def test_dust_effluent_and_surface_exclusions_preserve_every_other_claim(monkeypatch):
    dust = "habitatmech:GOLD.b1230bf984"
    targets = {
        dust: ("ENVO:01000417", ["ENVO:00002008"], "gold.ecosystem:5533", 7),
        "habitatmech:GOLD.1ece8c580a": (
            "ENVO:00002124", [], "gold.ecosystem:8166", 1,
        ),
        "habitatmech:GOLD.827b5dbbef": (
            "ENVO:00002043", [], "gold.ecosystem:7771", None,
        ),
        "habitatmech:GOLD.3dfa6559a3": (
            "habitatmech:GOLD.d64c9575e7", [], "gold.ecosystem:8229", None,
        ),
        "habitatmech:GOLD.24c703f190": (
            "ENVO:01003000", [], "gold.ecosystem:8287", None,
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in targets},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (removed, retained, source_id, count) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-08T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert removed in event["changes"]
        assert identifier in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["mapping_status"] == "SEEDED"
        assert new["grounding_status"] == ("NARROW" if identifier == dust else "UNGROUNDED")
        assert new["habitat_category"] == "ENGINEERED"
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == source_id
        assert seed.mint("GOLD", attestation["source_path"]) == identifier
        assert attestation["source_path"] == exclusions[identifier].source_path
        assert exclusions[identifier].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"


def test_composting_context_exclusions_change_only_parent_and_audit(monkeypatch):
    targets = {
        "habitatmech:GOLD.aab5671566": (
            "habitatmech:GOLD.23dcd93012",
            "Engineered > Solid waste > Latrine chamber > Composting",
            "gold.ecosystem:4953", None,
        ),
        "habitatmech:GOLD.cfe3ac7130": (
            "FOODON:00003816",
            "Engineered > Solid waste > Vegetable > Composting",
            "gold.ecosystem:4933", 8,
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in targets},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (removed, path, source_id, count) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, "ENVO:00002170"])
        assert new["parent_habitats"] == ["ENVO:00002170"]
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert identifier in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == "NARROW"
        assert new["mapping_status"] == "SEEDED"
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_path"] == path
        assert attestation["source_id"] == source_id
        assert attestation["mapping_predicate"] == "skos:narrowMatch"
        assert seed.mint("GOLD", path) == identifier
        assert exclusions[identifier].source_path == path
        assert exclusions[identifier].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"


def test_cooling_water_and_dairy_farm_exclusions_preserve_identity_and_source(monkeypatch):
    targets = {
        "ENVO:03600002": (
            "habitatmech:GOLD.01305045f6", "ENVO:02000136", "ENVO:00002006",
            "Engineered > Built environment > Nuclear test reactor > Cooling water",
            "gold.ecosystem:5709", None,
        ),
        "ENVO:03501120": (
            "habitatmech:GOLD.2a19ce80e2", "ENVO:01000964", "ENVO:00000078",
            "Engineered > Wastewater > Industrial wastewater > Dairy farm",
            "gold.ecosystem:5513", 5,
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    source_ids = {values[0] for values in targets.values()}
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in source_ids},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (source, removed, retained, path, node, count) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, retained])
        assert new["parent_habitats"] == [retained]
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert source in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == "EXACT"
        assert new["mapping_status"] == "SEEDED"
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_path"] == path
        assert attestation["source_id"] == node
        assert attestation["mapping_predicate"] == "skos:exactMatch"
        assert seed.mint("GOLD", path) == source
        assert exclusions[source].source_path == path
        assert exclusions[source].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"


def test_digestate_water_and_filter_exclusions_change_only_context_and_audit(monkeypatch):
    targets = {
        "habitatmech:GOLD.43db7aa909": (
            "ENVO:00002124", [], "UNGROUNDED", "gold.ecosystem:5582", None,
            "Engineered > Bioreactor > Anaerobic > Digestate",
        ),
        "habitatmech:GOLD.cfa077b4b9": (
            "ENVO:03600004", ["ENVO:00003064"], "NARROW", "gold.ecosystem:5499", 68,
            "Engineered > Built environment > Drinking water treatment plant > Drinking water",
        ),
        "habitatmech:GOLD.697d4c6359": (
            "ENVO:03600004", [], "UNGROUNDED", "gold.ecosystem:5492", 1,
            "Engineered > Built environment > Drinking water treatment plant > Drinking water filter",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in targets},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (removed, retained, grounding, node, count, path) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert identifier in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == grounding
        assert new["mapping_status"] == "SEEDED"
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == node
        assert attestation["source_path"] == path
        assert seed.mint("GOLD", path) == identifier
        assert exclusions[identifier].source_path == path
        assert exclusions[identifier].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"
        if grounding == "NARROW":
            assert attestation["mapping_predicate"] == "skos:narrowMatch"
        else:
            assert "mapping_predicate" not in attestation


def test_industrial_inoculum_icu_leachate_manure_context_exclusions_are_bounded(monkeypatch):
    targets = {
        "ENVO:00002267": (
            "habitatmech:GOLD.8faa599672", "mesh:D062611", ["ENVO:00002264"],
            "CLOSE", "REVIEWED", "gold.ecosystem:4937", 9,
            "Engineered > Solid waste > Industrial waste",
        ),
        "habitatmech:GOLD.94e1475c5e": (
            "habitatmech:GOLD.94e1475c5e", "ENVO:00002124", [],
            "UNGROUNDED", "SEEDED", "gold.ecosystem:7096", None,
            "Engineered > Bioreactor > Anaerobic > Inoculum",
        ),
        "ENVO:03501152": (
            "habitatmech:GOLD.570ad87007", "ENVO:00002173", ["ENVO:03501137"],
            "CLOSE", "REVIEWED", "gold.ecosystem:5573", None,
            "Engineered > Built environment > Hospital > ICU",
        ),
        "habitatmech:GOLD.f6f3c87964": (
            "habitatmech:GOLD.f6f3c87964", "ENVO:00002124", ["ENVO:00002141"],
            "NARROW", "SEEDED", "gold.ecosystem:5668", None,
            "Engineered > Bioreactor > Anaerobic > Leachate",
        ),
        "ENVO:03501300": (
            "habitatmech:GOLD.21f78f18dd", "habitatmech:GOLD.18ee4196a9", ["ENVO:00010483"],
            "CLOSE", "REVIEWED", "gold.ecosystem:8076", None,
            "Engineered > Solid waste > Animal waste > Manure slurry > Liquid manure",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    source_ids = {row[0] for row in targets.values()}
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in source_ids},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (source, removed, retained, grounding, status, node, count, path) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert source in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == grounding
        assert new["mapping_status"] == status
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == node
        assert attestation["source_path"] == path
        assert seed.mint("GOLD", path) == source
        assert exclusions[source].source_path == path
        assert exclusions[source].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"
        if grounding == "UNGROUNDED":
            assert "mapping_predicate" not in attestation
        else:
            predicate = "skos:narrowMatch" if grounding == "NARROW" else "skos:closeMatch"
            assert attestation["mapping_predicate"] == predicate


def test_sludge_and_hydrocarbon_exclusions_preserve_material_and_source_scope(monkeypatch):
    targets = {
        "habitatmech:GOLD.84c231bfef": (
            "habitatmech:GOLD.0d77d00b06", ["ENVO:00002044"], "NARROW", "SEEDED",
            "gold.ecosystem:8148",
            "Engineered > Bioreactor > UASB (Upflow anaerobic sludge blanket) > Sludge",
        ),
        "habitatmech:GOLD.3c68e33a11": (
            "ENVO:00002116", [], "NOT_APPLICABLE", "REVIEWED", "gold.ecosystem:6045",
            "Engineered > Artificial ecosystem > Soil microcosm > Contaminated soil > Hydrocarbon",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in targets},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (removed, retained, grounding, status, node, path) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert identifier in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == grounding
        assert new["mapping_status"] == status
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == node
        assert attestation["source_path"] == path
        assert seed.mint("GOLD", path) == identifier
        assert exclusions[identifier].source_path == path
        assert exclusions[identifier].parent_id == removed
        assert "assertion_count" not in attestation
        assert "assertion_unit" not in attestation
        if grounding == "NARROW":
            assert attestation["mapping_predicate"] == "skos:narrowMatch"
        else:
            assert "mapping_predicate" not in attestation
            assert new["xrefs"] == ["CHEBI:24632"]

    # Repair the false ancestor at its owner without removing the valid material edge.
    granular = "habitatmech:GOLD.c79068da29"
    sludge = "habitatmech:GOLD.84c231bfef"
    assert before[granular] == after[granular]
    assert after[granular]["parent_habitats"] == [sludge]
    assert "habitatmech:GOLD.0d77d00b06" in before[sludge]["parent_habitats"]
    assert after[sludge]["parent_habitats"] == ["ENVO:00002044"]


def test_floor_and_experimental_water_exclusions_change_only_context_and_audit(monkeypatch):
    targets = {
        "habitatmech:GOLD.29dae65d3c": (
            "ENVO:03501152", [], "UNGROUNDED", "gold.ecosystem:5574", 1,
            "Engineered > Built environment > Hospital > ICU > Floor",
        ),
        "habitatmech:GOLD.2b2e32d265": (
            "habitatmech:GOLD.ec294980eb", [], "UNGROUNDED", "gold.ecosystem:5486", None,
            "Engineered > Built environment > Spacecraft Assembly Cleanrooms > Gowning room > Floor",
        ),
        "habitatmech:GOLD.5cc4f65599": (
            "habitatmech:GOLD.013b99db03", [], "UNGROUNDED", "gold.ecosystem:5487", 64,
            "Engineered > Built environment > Spacecraft Assembly Cleanrooms > Floor",
        ),
        "habitatmech:GOLD.d482ddbf80": (
            "ENVO:01000621", ["ENVO:00002011"], "NARROW", "gold.ecosystem:8263", None,
            "Engineered > Artificial ecosystem > Microcosm > Freshwater",
        ),
        "habitatmech:GOLD.faf9f777e1": (
            "ENVO:01000620", ["ENVO:00002011"], "NARROW", "gold.ecosystem:7931", None,
            "Engineered > Artificial ecosystem > Mesocosm > Freshwater",
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in targets},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, (removed, retained, grounding, node, count, path) in targets.items():
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-11T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert identifier in event["changes"] and removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == grounding
        assert new["mapping_status"] == "SEEDED"
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == node
        assert attestation["source_path"] == path
        assert seed.mint("GOLD", path) == identifier
        assert exclusions[identifier].source_path == path
        assert exclusions[identifier].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"
        if grounding == "NARROW":
            assert attestation["mapping_predicate"] == "skos:narrowMatch"
        else:
            assert "mapping_predicate" not in attestation


def test_feedlot_and_fermentation_exclusions_change_only_parent_and_audit(monkeypatch):
    targets = {
        "ENVO:01000627": (
            "habitatmech:GOLD.e33270ee3e", "ENVO:01000964", ["ENVO:00000077"],
            "EXACT", "SEEDED", "gold.ecosystem:5515", None,
        ),
        "habitatmech:GOLD.79e523eace": (
            "habitatmech:GOLD.79e523eace", "habitatmech:GOLD.68f7051d62", [],
            "NOT_APPLICABLE", "REVIEWED", "gold.ecosystem:6479", 3,
        ),
    }
    after = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}
    exclusions = load_gold_parent_exclusions(seed.GOLD_PARENT_EXCLUSIONS_PATH)
    sources = {values[0] for values in targets.values()}
    monkeypatch.setattr(
        seed, "load_gold_parent_exclusions",
        lambda path: {key: row for key, row in exclusions.items() if key not in sources},
    )
    before = {c.identifier: seed.build_document(c) for c in seed.build_corpus().concepts}

    assert before.keys() == after.keys()
    assert {key for key in before if before[key] != after[key]} == targets.keys()
    for identifier, values in targets.items():
        source, removed, retained, grounding, status, source_id, count = values
        old, new = before[identifier], after[identifier]
        assert old["parent_habitats"] == sorted([removed, *retained])
        assert new.get("parent_habitats", []) == retained
        assert new["curation_history"][:-1] == old["curation_history"]
        event = new["curation_history"][-1]
        assert event["action"] == "SOURCE_PARENT_EXCLUDED"
        assert event["timestamp"] == "2026-10-08T00:00:00Z"
        assert event["curator"] == "codex-gpt-5"
        assert source in event["changes"]
        assert removed in event["changes"]
        for field in (old.keys() | new.keys()) - {"parent_habitats", "curation_history"}:
            assert new.get(field) == old.get(field), (identifier, field)
        assert new["grounding_status"] == grounding
        assert new["mapping_status"] == status
        assert len(new["source_attestations"]) == 1
        attestation = new["source_attestations"][0]
        assert attestation["source_id"] == source_id
        assert seed.mint("GOLD", attestation["source_path"]) == source
        assert attestation["source_path"] == exclusions[source].source_path
        assert exclusions[source].parent_id == removed
        if count is None:
            assert "assertion_count" not in attestation
            assert "assertion_unit" not in attestation
            assert attestation["mapping_predicate"] == "skos:exactMatch"
        else:
            assert attestation["assertion_count"] == count
            assert attestation["assertion_unit"] == "ORGANISM"
            assert "mapping_predicate" not in attestation
