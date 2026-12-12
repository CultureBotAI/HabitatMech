#!/usr/bin/env python3
"""Seed data/habitats/<category>/<slug>.yaml from the inventories in data/raw/.

This is the harmonization step. Three source vocabularies describe where
microbes live, in three incompatible idioms:

    GOLD     "Environmental > Aquatic > Marine > Sediment"   (5-level path)
    BacDive  "Marine-sediment"                               (flat label)
    PREGO    ENVO:00002113                                   (ontology CURIE)

Each becomes a *source concept*. Every source concept is resolved to an
identifier — an ontology CURIE where one is defensible, otherwise a minted,
content-hashed ``habitatmech:`` CURIE — and source concepts that resolve to the
same identifier are merged into one HabitatRecord carrying all of their
attestations. That merge is the product: a record with GOLD, BacDive, and PREGO
attestations is corroborated three ways, and the per-source assertion counts
say how much data sits behind each.

Grounding routes, in the order tried
------------------------------------
PREGO concepts are already ENVO/BTO CURIEs, so they ground to themselves.

BacDive concepts go through kg-microbe's curated
``isolation_source_to_ontology.tsv`` — every one of the 162 sources has a row.
A row with an empty ``object_id`` is an upstream curator's deliberate refusal
to ground (the notes say why), and is honoured as UNGROUNDED rather than
re-guessed here. A row pointing at a non-habitat ontology (PATO qualities,
CHEBI chemicals, NCBITaxon organisms) is recorded as an xref and marked
NOT_APPLICABLE — "Acidic" is a property of a habitat, not a habitat.

GOLD has no upstream mapping table, so its concepts are matched lexically
against the vendored ontology labels and synonyms:

  1. the composed label from the last two path levels ("marine sediment") —
     an exact hit here is EXACT, because the path context is included;
  2. the leaf label alone ("sediment"), when no other GOLD path shares that
     leaf — also EXACT;
  3. the leaf label alone when other GOLD paths share that leaf. Here the
     *shallowest* path claims the term and the rest do not. Ten GOLD paths end
     in "Soil"; "Environmental > Terrestrial > Soil" (depth 3) is what ENVO
     means by soil, while "Environmental > Terrestrial > Cave > Soil" is
     narrower, so the shallowest one grounds to ENVO:00001998 and the others
     get a minted identifier, grounding status NARROW, and ENVO:00001998 as a
     `parent_habitats` entry — which is what the relationship actually is.
     When several paths tie at the shallowest depth there is no principled
     winner ("...Human > ...> Fecal" and "...Birds > ...> Fecal" are both
     depth 5 and neither is *the* feces), so none of them claims the term and
     all become NARROW children of it;
  4. the isolation-source mapping table, keyed on the leaf label;
  5. nothing — minted identifier, UNGROUNDED. These are the ENVO term-request
     backlog, and `just report` counts them.

Lexical matches are unreviewed by construction; that is what
``mapping_status: SEEDED`` means. Nothing here mints a REVIEWED record.

Usage
-----
    python3 scripts/seed_from_sources.py                     # dry-run report
    python3 scripts/seed_from_sources.py --apply --only ENVO:00000019
    python3 scripts/seed_from_sources.py --apply             # write everything
    python3 scripts/seed_from_sources.py --apply --force     # also overwrite
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import csv
import hashlib
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]

from habitatmech.curate.causal_graphs import (  # noqa: E402
    CURATED_CAUSAL_GRAPHS_DIR,
    apply_causal_graph_curations,
    load_causal_graph_curations,
    validate_causal_graph_curations,
)
from habitatmech.curate.curated_habitats import (  # noqa: E402
    CuratedHabitat,
    load_curated_habitats,
    validate_curated_habitats,
)
from habitatmech.curate.curation_event import record_curation_event  # noqa: E402
from habitatmech.curate.decisions import (  # noqa: E402
    Decision,
    load_decisions,
    resolve_same_as,
    validate_decisions,
)
from habitatmech.curate.definition_source_label_exclusions import (  # noqa: E402
    DefinitionSourceLabelExclusion,
    load_definition_source_label_exclusions,
    validate_definition_source_label_exclusions,
)
from habitatmech.curate.definitions import (  # noqa: E402
    CuratedDefinition,
    load_curated_definitions,
    validate_curated_definitions,
)
from habitatmech.curate.external_xrefs import load_external_xrefs  # noqa: E402
from habitatmech.curate.gold_parent_exclusions import (  # noqa: E402
    GoldParentExclusion,
    GoldParentExclusionError,
    load_gold_parent_exclusions,
)
from habitatmech.curate.record_annotation_corrections import (  # noqa: E402
    RecordAnnotationCorrection,
    apply_record_annotation_corrections,
    load_record_annotation_corrections,
)
from habitatmech.labels import norm_label  # noqa: E402
from habitatmech.validation.write_validated import (  # noqa: E402
    DEFAULT_SCHEMA_PATH,
    ValidationFailedError,
    write_validated_habitat,
)

RAW_DIR = REPO_ROOT / "data" / "raw"
HABITATS_DIR = REPO_ROOT / "data" / "habitats"
DECISIONS_PATH = REPO_ROOT / "curation" / "decisions.tsv"
CURATED_HABITATS_PATH = REPO_ROOT / "curation" / "curated_habitats.tsv"
CURATED_DEFINITIONS_PATH = REPO_ROOT / "curation" / "term_requests.tsv"
EXTERNAL_XREFS_PATH = REPO_ROOT / "curation" / "external_xrefs.tsv"
GOLD_PARENT_EXCLUSIONS_PATH = REPO_ROOT / "curation" / "gold_parent_exclusions.tsv"
RECORD_ANNOTATION_CORRECTIONS_PATH = REPO_ROOT / "curation" / "record_annotation_corrections.tsv"
DEFINITION_SOURCE_LABEL_EXCLUSIONS_PATH = (
    REPO_ROOT / "curation" / "definition_source_label_exclusions.tsv"
)

GOLD_LEVELS = ["ecosystem", "ecosystem_category", "ecosystem_type", "ecosystem_subtype", "specific_ecosystem"]

# Ontologies whose terms can legitimately BE a habitat. Anything else in the
# upstream mapping table describes a habitat rather than being one.
HABITAT_PREFIXES = {"ENVO", "UBERON", "FOODON", "BTO", "PO", "PCO", "FAO", "NCIT", "mesh", "SNOMED"}
# Search order for lexical grounding: the environment ontology first, then
# anatomy, then food, then the tissue vocabulary. A GOLD leaf "blood" should
# reach UBERON before BTO, and "cheese" should reach FOODON.
LEXICAL_PRIORITY = ["ENVO", "UBERON", "FOODON", "BTO"]
RELATED_SOURCE_MAPPING_STATUSES = frozenset({"CLOSE", "BROAD"})

# GOLD ecosystem (level 1) + ecosystem category (level 2) -> HabitatCategoryEnum.
# GOLD's own top-two levels are the most reliable category signal available —
# they are curated, complete, and cover 2562 of the source concepts — so they
# take precedence over ontology-ancestry inference when a record merges.
GOLD_CATEGORY_BY_ECOSYSTEM = {
    "Host-associated": "HOST_ASSOCIATED",
    "Engineered": "ENGINEERED",
}
GOLD_CATEGORY_BY_CATEGORY = {
    ("Environmental", "Terrestrial"): "TERRESTRIAL",
    ("Environmental", "Aquatic"): "AQUATIC",
    ("Environmental", "Air"): "AIR",
    ("Engineered", "Food production"): "FOOD",
}

# ENVO anchors for categorising terms that arrive without a GOLD path (PREGO
# habitats, BacDive groundings). Checked against a term's full subclass
# ancestry, first match wins, so the list is ordered most-specific-first.
# ENVO's upper levels are not biome-based (a saline lake's ancestors are
# `water body` / `astronomical body part`, never `aquatic biome`), so these
# anchor on the mid-level classes that actually appear in ancestry chains.
ENVO_CATEGORY_ANCHORS: list[tuple[str, str]] = [
    ("ENVO:01001201", "AQUATIC"),   # marine environmental zone
    ("ENVO:03000033", "AQUATIC"),   # marine sediment
    ("ENVO:01000685", "AQUATIC"),   # water mass
    ("ENVO:00000063", "AQUATIC"),   # water body
    ("ENVO:00002006", "AQUATIC"),   # liquid water
    ("ENVO:00002030", "AQUATIC"),   # aquatic biome
    ("ENVO:00002005", "AIR"),       # air
    ("ENVO:01000267", "AIR"),       # atmosphere
    ("ENVO:00001998", "TERRESTRIAL"),  # soil
    ("ENVO:00000446", "TERRESTRIAL"),  # terrestrial biome
    ("ENVO:00001995", "TERRESTRIAL"),  # rock
    ("ENVO:00002007", "TERRESTRIAL"),  # sediment (aquatic anchors are tried first)
    ("ENVO:00003074", "ENGINEERED"),   # manufactured product
    ("ENVO:01001813", "ENGINEERED"),   # construction
    # Added from the observed ancestry of the terms that were falling through to
    # OTHER, rather than guessed (#11). Aquatic anchors stay above the
    # terrestrial ones, so a hydrographic feature is not caught by `landform`.
    ("ENVO:00000012", "AQUATIC"),      # hydrographic feature
    ("ENVO:01001199", "TERRESTRIAL"),  # terrestrial environmental zone
    ("ENVO:01001886", "TERRESTRIAL"),  # landform
    ("ENVO:00000191", "TERRESTRIAL"),  # solid astronomical body part
]

# Ontology prefix -> category, for terms with no GOLD path and no ENVO anchor.
PREFIX_CATEGORY = {
    "UBERON": "HOST_ASSOCIATED",
    "BTO": "HOST_ASSOCIATED",
    "PO": "HOST_ASSOCIATED",
    "FOODON": "FOOD",
    "NCIT": "CLINICAL",
    "mesh": "CLINICAL",
    "SNOMED": "CLINICAL",
}

PREDICATE_TO_GROUNDING = {
    "skos:exactMatch": "EXACT",
    "skos:broadMatch": "BROAD",
    "skos:narrowMatch": "NARROW",
    "skos:closeMatch": "CLOSE",
}

SEED_CURATOR = "seed_from_sources"


def verified_mapping_target(
    match: dict[str, str], ontology: OntologyIndex, stats: Counter
) -> str | None:
    """The mapping row's target CURIE, but only if it denotes what the row says.

    kg-microbe's isolation-source table names both a target id and the label it
    believes that id has. Those disagree for 11 of its 283 grounded rows, and six
    of the disagreements are a different concept entirely:

        Indoor-Air  -> ENVO:01000855, which the table calls "indoor air"
                       and ENVO calls "area of mixed forest"
        Meat        -> FOODON:00001027 = "cheddar cheese food product"
        Mushroom    -> FOODON:03411260 = "ginkgo tree"

    Curation decisions have been label-verified since the decisions layer
    existed, precisely so a plausible-looking wrong CURIE cannot reach a record.
    The upstream table was trusted without the same check, so exactly that got
    through — and then propagated, because five more records inherited the
    mis-grounded "Indoor Air" as their parent.

    Returns None when the label disagrees, which drops the concept to ungrounded
    rather than grounding it to whatever the id happens to name.
    """
    target = (match.get("object_id") or "").strip()
    if not target:
        return None
    claimed = (match.get("object_label") or "").strip()
    actual = ontology.label(target)
    if not actual:
        # Outside the vendored slice: nothing to check it against, and the
        # prefix gate has already decided whether it is habitat-shaped.
        stats["mapping_targets_unverifiable"] += 1
        return target
    if not claimed:
        return target
    # A synonym counts, as MediaIngredientMech's Rule B4 does. Ontology labels
    # get reworded between releases while the concept stays put, and rejecting
    # on wording alone would drop good mappings for no gain. It changes nothing
    # for the current data — none of the four benign variants here
    # ("Waste"/"waste material", "tundra"/"area of tundra") are recorded
    # synonyms — but it is what keeps a label refresh from looking like
    # corruption.
    accepted = {actual.strip().lower()} | {
        syn.strip().lower() for syn in ontology.synonyms(target) if syn.strip()
    }
    if claimed.strip().lower() not in accepted:
        stats["mapping_targets_rejected_label_mismatch"] += 1
        return None
    return target


def slugify(text: str, maxlen: int = 72) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", (text or "").lower()).strip("_")
    return (slug[:maxlen].rstrip("_")) or "unnamed"


def mint(kind: str, key: str) -> str:
    """Deterministic minted identifier for a source concept with no defensible
    ontology term. Content-hashed rather than sequential so that adding a
    concept never renumbers its neighbours — a re-seed after an upstream
    refresh should produce a diff only where the data changed."""
    digest = hashlib.sha1(f"{kind}:{key}".encode()).hexdigest()[:10]
    return f"habitatmech:{kind}.{digest}"


def read_tsv(name: str) -> list[dict[str, str]]:
    path = RAW_DIR / name
    if not path.exists():
        raise SystemExit(
            f"missing inventory {path}.\n"
            "Run `just extract-inventory` against a kg-microbe checkout first."
        )
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


# ---------------------------------------------------------------------------
# Ontology index
# ---------------------------------------------------------------------------

class OntologyIndex:
    """Labels, definitions, synonyms, and subclass ancestry for the vendored slice."""

    def __init__(self, terms: list[dict[str, str]], edges: list[dict[str, str]]):
        self.terms = {t["term_id"]: t for t in terms}
        self.parents: dict[str, set[str]] = defaultdict(set)
        for edge in edges:
            self.parents[edge["subject"]].add(edge["object"])

        self.by_label: dict[str, str] = {}
        self.by_synonym: dict[str, str] = {}
        # Index in priority order so a label present in several ontologies
        # resolves to the preferred one deterministically.
        for prefix in LEXICAL_PRIORITY:
            for term_id, term in terms_in(terms, prefix):
                key = norm_label(term["label"])
                if key and key not in self.by_label:
                    self.by_label[key] = term_id
                for syn in (term.get("synonyms") or "").split("|"):
                    skey = norm_label(syn)
                    if skey and skey not in self.by_synonym:
                        self.by_synonym[skey] = term_id

    def label(self, term_id: str) -> str:
        return (self.terms.get(term_id) or {}).get("label", "")

    def definition(self, term_id: str) -> str:
        return (self.terms.get(term_id) or {}).get("definition", "")

    def synonyms(self, term_id: str) -> list[str]:
        raw = (self.terms.get(term_id) or {}).get("synonyms", "")
        return [s.strip() for s in raw.split("|") if s.strip()]

    def direct_parents(self, term_id: str) -> list[str]:
        return sorted(self.parents.get(term_id, ()))

    def ancestors(self, term_id: str) -> set[str]:
        seen: set[str] = set()
        frontier = [term_id]
        while frontier:
            node = frontier.pop()
            for parent in self.parents.get(node, ()):
                if parent not in seen:
                    seen.add(parent)
                    frontier.append(parent)
        return seen


def terms_in(terms: list[dict[str, str]], prefix: str):
    for term in terms:
        if term["ontology"] == prefix:
            yield term["term_id"], term


# ---------------------------------------------------------------------------
# Concept accumulator
# ---------------------------------------------------------------------------

@dataclass
class Concept:
    identifier: str
    label: str
    grounding_status: str
    category: str | None = None
    # Category confidence: a GOLD-derived category beats an inferred one when
    # concepts merge, because GOLD's is curated and the inference is not.
    category_is_authoritative: bool = False
    definition: str = ""
    definition_source: str = ""
    synonyms: dict[tuple[str, str], str] = field(default_factory=dict)
    parents: set[str] = field(default_factory=set)
    xrefs: set[str] = field(default_factory=set)
    attestations: list[dict[str, Any]] = field(default_factory=list)
    attestation_corrections: set[str] = field(default_factory=set)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    taxa: dict[str, dict[str, Any]] = field(default_factory=dict)
    # Best (most specific) grounding status seen, so a merge cannot silently
    # downgrade an EXACT record to a NARROW one or vice versa.
    # How many source concepts feed this record, and how many a curator has
    # signed off on. A merged record is REVIEWED only when the two agree —
    # a record aggregating GOLD, BacDive and PREGO is not checked until all
    # three have been looked at.
    source_concepts: int = 0
    reviewed_sources: int = 0
    # Decisions that shaped this record, one per source concept a curator
    # decided. A merged record can carry several, and each is a separate event
    # in the history: they were made independently, sometimes by different
    # curators on different days (#94).
    decisions_applied: list[Decision] = field(default_factory=list)
    definitions_applied: list[CuratedDefinition] = field(default_factory=list)
    gold_parent_exclusions_applied: list[GoldParentExclusion] = field(default_factory=list)
    annotation_corrections_applied: list[RecordAnnotationCorrection] = field(default_factory=list)
    gold_broader_synonyms: set[tuple[str, str]] = field(default_factory=set)
    close_source_synonyms: set[tuple[str, str]] = field(default_factory=set)
    broad_source_synonyms: set[tuple[str, str]] = field(default_factory=set)
    definition_broader_synonyms: set[tuple[str, str]] = field(default_factory=set)
    definition_source_label_exclusions_applied: list[DefinitionSourceLabelExclusion] = field(
        default_factory=list
    )
    causal_graphs: list[dict[str, Any]] = field(default_factory=list)
    causal_graph_events: list[dict[str, Any]] = field(default_factory=list)
    soil_classification: dict[str, Any] | None = None
    evidence: list[dict[str, Any]] = field(default_factory=list)
    curated_habitats_applied: list[CuratedHabitat] = field(default_factory=list)
    _grounding_rank_seen: int = 0

    def add_synonym(self, text: str, syn_type: str, source: str) -> None:
        if not text or norm_label(text) == norm_label(self.label):
            return
        self.synonyms.setdefault((text, syn_type), source)


GROUNDING_RANK = {
    "EXACT": 5,
    "CLOSE": 4,
    "NARROW": 3,
    "BROAD": 2,
    "UNGROUNDED": 1,
    "NOT_APPLICABLE": 0,
}


class ConceptStore:
    def __init__(self, ontology: OntologyIndex):
        self.ontology = ontology
        self.concepts: dict[str, Concept] = {}

    def get(
        self,
        identifier: str,
        label: str,
        grounding_status: str,
        *,
        contributes_grounding: bool = True,
    ) -> Concept:
        concept = self.concepts.get(identifier)
        if concept is None:
            concept = Concept(identifier=identifier, label=label, grounding_status=grounding_status)
            concept._grounding_rank_seen = (
                GROUNDING_RANK.get(grounding_status, 0) if contributes_grounding else -1
            )
            # An ontology-grounded record takes its label, definition, and
            # parents from the ontology, so the record and the term agree.
            if identifier in self.ontology.terms:
                concept.label = self.ontology.label(identifier) or label
                concept.definition = self.ontology.definition(identifier)
                if concept.definition:
                    concept.definition_source = identifier.split(":", 1)[0]
                for syn in self.ontology.synonyms(identifier):
                    concept.add_synonym(syn, "EXACT_SYNONYM", identifier.split(":", 1)[0])
                concept.parents.update(self.ontology.direct_parents(identifier))
            self.concepts[identifier] = concept
        elif contributes_grounding:
            rank = GROUNDING_RANK.get(grounding_status, 0)
            if rank > concept._grounding_rank_seen:
                concept.grounding_status = grounding_status
                concept._grounding_rank_seen = rank
        return concept

    def set_category(self, concept: Concept, category: str, authoritative: bool) -> None:
        if concept.category is None or (authoritative and not concept.category_is_authoritative):
            concept.category = category
            concept.category_is_authoritative = authoritative


def apply_curated_definitions(
    store: ConceptStore,
    definitions: dict[str, CuratedDefinition],
    source_label_exclusions: dict[str, DefinitionSourceLabelExclusion] | None = None,
) -> None:
    """Apply validated HabitatMech-native labels and definitions to concepts."""
    validate_curated_definitions(
        definitions,
        store.concepts,
        {term_id: term["label"] for term_id, term in store.ontology.terms.items()},
        path=CURATED_DEFINITIONS_PATH,
    )
    source_label_exclusions = source_label_exclusions or {}
    validate_definition_source_label_exclusions(
        source_label_exclusions, definitions, store.concepts,
    )
    for identifier, definition in definitions.items():
        concept = store.concepts[identifier]
        source_label = concept.label
        concept.label = definition.label
        concept.definition = definition.definition
        concept.definition_source = "HabitatMech"
        concept.synonyms = {
            key: source for key, source in concept.synonyms.items()
            if norm_label(key[0]) != norm_label(concept.label)
        }
        if definition.parent_mode == "REPLACE":
            concept.parents = {definition.parent_class}
        else:
            concept.parents.add(definition.parent_class)
        concept.definitions_applied.append(definition)
        source_label_is_retained_xref = any(
            decision.relation == "xref"
            and norm_label(decision.object_label) == norm_label(source_label)
            for decision in concept.decisions_applied
        )
        if exclusion := source_label_exclusions.get(identifier):
            concept.definition_source_label_exclusions_applied.append(exclusion)
        elif {a.get("source") for a in concept.attestations} == {"PREGO"}:
            # PREGO lexical variants include stems and plurals, so keep the
            # fallback source label at PREGO's weaker synonym strength.
            concept.add_synonym(source_label, "RELATED_SYNONYM", "PREGO")
        elif not source_label_is_retained_xref:
            if (norm_label(source_label) != norm_label(concept.label)
                    and norm_label(source_label) == norm_label(definition.parent_label)):
                concept.add_synonym(source_label, "RELATED_SYNONYM", "HabitatMech curation")
                concept.definition_broader_synonyms.add((source_label, definition.parent_class))
            else:
                concept.add_synonym(source_label, "EXACT_SYNONYM", "HabitatMech curation")
        for synonym in definition.exact_synonyms:
            concept.add_synonym(synonym, "EXACT_SYNONYM", "HabitatMech curation")


# ---------------------------------------------------------------------------
# Grounding resolution
# ---------------------------------------------------------------------------

@dataclass
class Resolution:
    identifier: str
    grounding_status: str
    mapping_predicate: str | None = None
    # False when a source is being redirected with SAME_AS: its rejected
    # automatic grounding must not participate in choosing the survivor's
    # status, even when the target's status has the lowest ordinary rank.
    contributes_grounding: bool = True
    # Terms to attach as parents rather than as the identifier — the ambiguous
    # GOLD-leaf case, where the matched term is broader than the concept.
    extra_parents: list[str] = field(default_factory=list)
    extra_xrefs: list[str] = field(default_factory=list)
    route: str = ""
    # Curator-set category for the record this concept lands in; overrides the
    # seeder's GOLD-path inference.
    category: str | None = None
    # True when a curator signed off on this source concept. A merged record is
    # only REVIEWED when every source concept feeding it is.
    reviewed: bool = False
    # The decision this resolution came from, when a curator made one. Carried
    # so the record can record who decided it and why, rather than attributing
    # a curated grounding to the seeder (#94). None for automatic routes.
    decision: Decision | None = None


def apply_decision(default: Resolution, minted: str, decisions: dict[str, Decision]) -> Resolution:
    """Let a curator override the seeder's automatic resolution.

    Keyed on the *minted* identifier rather than the resolved one, because that
    names exactly one source concept and is stable across re-seeds (it is a hash
    of the GOLD path or BacDive id). The resolved identifier is shared by every
    concept that merged onto it, so keying there would move all of them at once.

    Returns the automatic resolution untouched when no decision applies, so an
    uncurated corpus behaves exactly as before.

    The decision is attached to whatever `_decided` returns, in one place rather
    than on each branch — a branch that forgot would silently drop the record's
    only trace of who made the call (#94).
    """
    decision = decisions.get(minted)
    if decision is None:
        return default
    return replace(_decided(default, minted, decision), decision=decision)


# Filled in by load_curation_decisions() before any resolution runs. A module
# global because apply_decision is called from five ingest sites that would
# otherwise all have to thread it through.
_SAME_AS_TARGETS: dict[str, str] = {}


def _placement(decision: Decision) -> dict[str, list[str]]:
    """Where a decision's object_id attaches: as a parent, or only as an xref.

    `parent_habitats` is defined as "broader habitats", so attaching a term
    there asserts an is-a. That is wrong for a term which is related to the
    concept but neither its identity nor broader than it — and until #99 there
    was no way to say so, which cost the ENVO link on BacDive's 474-strain
    "Contamination" category entirely.
    """
    if not decision.object_id:
        return {"extra_parents": [], "extra_xrefs": []}
    if decision.relation == "xref":
        return {"extra_parents": [], "extra_xrefs": [decision.object_id]}
    return {"extra_parents": [decision.object_id], "extra_xrefs": []}


def _decided(default: Resolution, minted: str, decision: Decision) -> Resolution:
    """The resolution a decision produces, per decision kind."""
    category_override = decision.category or None

    if decision.decision == "GROUND":
        return Resolution(
            decision.object_id,
            decision.grounding_status,
            mapping_predicate=_GROUNDING_TO_PREDICATE.get(decision.grounding_status),
            route=f"curated_ground_from_{default.route}",
            category=category_override,
            # Uniform with the other branches. validate_decisions() forbids a
            # CLASS-depth grounding, so today this is always True — but the
            # invariant belongs in the validator as policy, not here as an
            # assumption a future change could silently invalidate (#23).
            reviewed=decision.counts_as_reviewed,
        )
    if decision.decision == "GROUND_AS_PARENT":
        # Narrower than the named term: the term becomes a parent, never the
        # identity. Adopting it would merge every sibling that is also a kind
        # of it — the same conflation the seeder's ambiguous-leaf rule avoids.
        return Resolution(
            minted,
            decision.grounding_status,
            mapping_predicate=_GROUNDING_TO_PREDICATE.get(decision.grounding_status),
            **_placement(decision),
            route=f"curated_ground_as_parent_from_{default.route}",
            category=category_override,
            reviewed=decision.counts_as_reviewed,
        )
    if decision.decision == "SAME_AS":
        # Resolving to ANOTHER minted identifier is the whole mechanism: the
        # ConceptStore keys on the resolved identifier, so two source concepts
        # that land on one id merge exactly as two concepts sharing an ontology
        # term already do. Nothing else has to change.
        #
        # The target is the chain's end, not this row's object_id, so a curator
        # can write A->B and B->C without the second decision depending on the
        # first having been written first.
        #
        # The source's automatic grounding is discarded along with its proposed
        # identity. Carrying that status into the target lets, for example, a
        # lexical CLOSE match outrank the target's curated UNGROUNDED status,
        # making a merge change meaning based on ingest order (#180). Start from
        # a harmless placeholder and let the target's own resolution replace it.
        return Resolution(
            _SAME_AS_TARGETS.get(minted, decision.object_id),
            "UNGROUNDED",
            contributes_grounding=False,
            route=f"curated_same_as_from_{default.route}",
            category=category_override,
            reviewed=decision.counts_as_reviewed,
        )
    if decision.decision == "NOT_APPLICABLE":
        return Resolution(
            minted,
            "NOT_APPLICABLE",
            extra_xrefs=[decision.object_id] if decision.object_id else [],
            route=f"curated_not_applicable_from_{default.route}",
            category=category_override,
            reviewed=decision.counts_as_reviewed,
        )
    if decision.decision == "CONFIRM_UNGROUNDED":
        # The related term is placement or context, never the identity: a
        # nearest-broader term becomes a parent, while a non-is-a relationship
        # stays an xref. Adopting either as identity would merge distinct
        # concepts (every host clade onto "animal-associated environment",
        # say) under a false equivalence.
        return Resolution(
            minted,
            "UNGROUNDED",
            **_placement(decision),
            route=f"curated_confirm_ungrounded_from_{default.route}",
            category=category_override,
            reviewed=decision.counts_as_reviewed,
        )
    # REVIEW: the curator checked the seeder's own answer and endorsed it.
    return replace(default, route=f"curated_review_of_{default.route}",
                   category=category_override, reviewed=decision.counts_as_reviewed)


_GROUNDING_TO_PREDICATE = {
    "EXACT": "skos:exactMatch",
    "BROAD": "skos:broadMatch",
    "NARROW": "skos:narrowMatch",
    "CLOSE": "skos:closeMatch",
}


def resolve_bacdive(
    row: dict[str, str],
    mapping: dict[str, dict[str, str]],
    ontology: OntologyIndex,
    stats: Counter,
) -> Resolution:
    key = norm_label(row["label"])
    match = mapping.get(key) or mapping.get(norm_label(row["source_slug"]))
    minted = mint("BACDIVE", row["bacdive_id"])
    if match is None:
        return Resolution(minted, "UNGROUNDED", route="bacdive_unmapped")
    if not (match.get("object_id") or "").strip():
        # Upstream curator looked at this and declined to ground it. Honour
        # that rather than re-guessing with a weaker method.
        return Resolution(minted, "UNGROUNDED", route="bacdive_declined_upstream")
    object_id = verified_mapping_target(match, ontology, stats)
    if object_id is None:
        return Resolution(minted, "UNGROUNDED", route="bacdive_mapping_label_mismatch")
    prefix = object_id.split(":", 1)[0]
    if prefix not in HABITAT_PREFIXES:
        # Grounded upstream, but to a quality/chemical/organism. Keep the link
        # as an xref so the information survives, but do not pretend the
        # concept is that thing.
        return Resolution(
            minted, "NOT_APPLICABLE", extra_xrefs=[object_id], route="bacdive_non_habitat_target"
        )
    status = PREDICATE_TO_GROUNDING.get((match.get("predicate_id") or "").strip(), "CLOSE")
    return Resolution(object_id, status, mapping_predicate=match.get("predicate_id") or None,
                      route="bacdive_mapping_table")


def leaf_claimants(rows: list[dict[str, str]]) -> dict[str, str | None]:
    """For each normalised GOLD leaf label, which canonical path (if any) may
    claim a matching ontology term as its own identity.

    The shallowest path wins, because depth in GOLD's ecosystem tree is
    specificity: the depth-3 "Environmental > Terrestrial > Soil" is the
    generic soil an ontology term denotes, and everything below it is a kind of
    soil. Ties at the shallowest depth return None — no path claims the term,
    and they all become NARROW children of it instead.
    """
    by_leaf: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_leaf[norm_label(row["leaf_label"])].append(row)

    claimants: dict[str, str | None] = {}
    for leaf, group in by_leaf.items():
        shallowest = min(int(r["depth"]) for r in group)
        tied = [r for r in group if int(r["depth"]) == shallowest]
        claimants[leaf] = tied[0]["canonical_path"] if len(tied) == 1 else None
    return claimants


def composed_claimants(rows: list[dict[str, str]]) -> dict[str, str | None]:
    """Which GOLD path may take a term matched on its *composed* two-level label.

    The composed route used to skip this check entirely, on the reasoning that
    the composed label already carries its context (#15). That holds when the
    paths sharing it differ only by HOST — UBERON:0001977 *is* blood serum
    whether the host is human or a bird, and the host belongs to the taxon — but
    not when they differ by SETTING. Three GOLD paths compose to "anaerobic
    sludge" under plain Bioreactor, DHS reactor and MBR; those are different
    engineered environments, and merging them is the same conflation the leaf
    rule exists to prevent.

    GOLD's own top level separates the two cases: under Host-associated the
    differing prefix is a clade, everywhere else it is a setting. So paths that
    are all Host-associated still merge, and the rest fall back to
    shallowest-claims-it with ties left unclaimed.
    """
    by_composed: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        levels = [row[lvl] for lvl in GOLD_LEVELS if row[lvl]]
        if len(levels) < 2:
            continue
        by_composed[norm_label(" ".join(levels[-2:]))].append(row)

    claimants: dict[str, str | None] = {}
    for composed, group in by_composed.items():
        if len(group) == 1:
            claimants[composed] = group[0]["canonical_path"]
            continue
        if all(r["canonical_path"].startswith("Host-associated") for r in group):
            # Host clade differences are immaterial to the habitat term; every
            # path may take it and they merge, as feces and blood serum do.
            claimants[composed] = ANY_PATH_MAY_CLAIM
            continue
        shallowest = min(int(r["depth"]) for r in group)
        tied = [r for r in group if int(r["depth"]) == shallowest]
        claimants[composed] = tied[0]["canonical_path"] if len(tied) == 1 else None
    return claimants


# Sentinel: every path sharing this composed label may claim the term, because
# they differ only by host clade and so denote the same habitat.
ANY_PATH_MAY_CLAIM = "*"


def resolve_gold(
    row: dict[str, str],
    ontology: OntologyIndex,
    mapping: dict[str, dict[str, str]],
    claimants: dict[str, str | None],
    composed_claim: dict[str, str | None] | None = None,
    stats: Counter | None = None,
) -> Resolution:
    levels = [row[lvl] for lvl in GOLD_LEVELS if row[lvl]]
    leaf = norm_label(row["leaf_label"])
    composed = norm_label(" ".join(levels[-2:])) if len(levels) >= 2 else leaf
    minted = mint("GOLD", row["canonical_path"])
    may_claim = claimants.get(leaf) == row["canonical_path"]

    # NOTE: the composed routes deliberately do NOT consult `may_claim`, unlike
    # the leaf routes below. The composed label already carries the path
    # context, so the matched term is not broader than this path the way
    # "sediment" is broader than "marine sediment" — UBERON:0001977 *is* blood
    # serum whether the host is human or bird, and the host distinction belongs
    # to the taxon, not the habitat term. Forcing the guard here would mint
    # three near-identical serum records.
    #
    # The cost: 6 terms are each claimed by 2-3 GOLD paths and merged
    # (blood serum, blood plasma, milk, eye lens, lake sediment, anaerobic
    # sludge). Every path survives in `source_attestations` with its full
    # `source_path`, so nothing is lost — but `anaerobic sludge` across three
    # bioreactor types is a weaker case than the anatomical ones, and nothing
    # here distinguishes "prefix context immaterial" from "prefix context
    # material". Tracked in issue #15.
    composed_claim = composed_claim or {}
    stats = stats if stats is not None else Counter()
    may_claim_composed = composed_claim.get(composed) in (
        ANY_PATH_MAY_CLAIM,
        row["canonical_path"],
    )
    for index, status, predicate, route in (
        (ontology.by_label, "EXACT", "skos:exactMatch", "gold_composed_label"),
        (ontology.by_synonym, "CLOSE", "skos:closeMatch", "gold_composed_synonym"),
    ):
        if not composed or composed not in index:
            continue
        if may_claim_composed:
            return Resolution(index[composed], status, predicate, route=route)
        return Resolution(
            minted, "NARROW", "skos:narrowMatch", extra_parents=[index[composed]],
            route=f"gold_narrower_than_{route}",
        )

    matched = ontology.by_label.get(leaf) or ontology.by_synonym.get(leaf)
    if matched:
        if may_claim:
            exact = leaf in ontology.by_label
            return Resolution(
                matched,
                "EXACT" if exact else "CLOSE",
                "skos:exactMatch" if exact else "skos:closeMatch",
                route="gold_leaf_label" if exact else "gold_leaf_synonym",
            )
        # This path is narrower than the matched term (or tied with a sibling
        # for shallowest). The term becomes a parent, not the identity —
        # merging every GOLD "Sediment" onto ENVO:00002007 would conflate
        # marine, freshwater, and hot-spring sediments into one record.
        return Resolution(
            minted,
            "NARROW",
            "skos:narrowMatch",
            extra_parents=[matched],
            route="gold_narrower_than_leaf_match",
        )

    match = mapping.get(leaf)
    if match and (match.get("object_id") or "").strip():
        object_id = verified_mapping_target(match, ontology, stats)
        if object_id is None:
            return Resolution(minted, "UNGROUNDED", route="gold_mapping_label_mismatch")
        if object_id.split(":", 1)[0] in HABITAT_PREFIXES:
            if may_claim:
                status = PREDICATE_TO_GROUNDING.get((match.get("predicate_id") or "").strip(), "CLOSE")
                return Resolution(object_id, status, match.get("predicate_id") or None,
                                  route="gold_mapping_table")
            return Resolution(minted, "NARROW", "skos:narrowMatch", extra_parents=[object_id],
                              route="gold_narrower_than_mapping_match")

    return Resolution(minted, "UNGROUNDED", route="gold_unmatched")


def infer_category(identifier: str, ontology: OntologyIndex) -> str:
    prefix = identifier.split(":", 1)[0]
    if prefix == "ENVO":
        ancestry = ontology.ancestors(identifier) | {identifier}
        for anchor, category in ENVO_CATEGORY_ANCHORS:
            if anchor in ancestry:
                return category
        return "OTHER"
    return PREFIX_CATEGORY.get(prefix, "OTHER")


# ---------------------------------------------------------------------------
# Ingest per source
# ---------------------------------------------------------------------------

def ingest_gold(
    store: ConceptStore,
    rows: list[dict[str, str]],
    mapping,
    routes: Counter,
    decisions: dict[str, Decision] | None = None,
    stats: Counter | None = None,
    parent_exclusions: dict[str, GoldParentExclusion] | None = None,
) -> dict[str, str]:
    claimants = leaf_claimants(rows)
    composed_claim = composed_claimants(rows)
    path_to_identifier: dict[str, str] = {}

    decisions = decisions or {}
    for row in rows:
        res = apply_decision(
            resolve_gold(row, store.ontology, mapping, claimants, composed_claim, stats),
            mint("GOLD", row["canonical_path"]),
            decisions,
        )
        routes[res.route] += 1
        concept = store.get(
            res.identifier,
            row["leaf_label"],
            res.grounding_status,
            contributes_grounding=res.contributes_grounding,
        )
        concept.source_concepts += 1
        concept.reviewed_sources += 1 if res.reviewed else 0
        if res.decision is not None:
            concept.decisions_applied.append(res.decision)
        path_to_identifier[row["canonical_path"]] = res.identifier

        levels = [row[lvl] for lvl in GOLD_LEVELS if row[lvl]]
        # Authoritative only when GOLD actually resolved a category. Falling
        # through to OTHER is the *absence* of an answer, not a curated one, and
        # treating it as authoritative let three detached GOLD root nodes with 0
        # assertions ("Sediment", "Mid stream", "Low land river systems") pin
        # real records to OTHER — ENVO:00002007 sediment sat in other/ despite
        # being an explicit TERRESTRIAL anchor (#11).
        category = GOLD_CATEGORY_BY_CATEGORY.get(
            (levels[0], levels[1]) if len(levels) >= 2 else ("", "")
        ) or GOLD_CATEGORY_BY_ECOSYSTEM.get(levels[0] if levels else "")
        if category:
            store.set_category(concept, res.category or category, authoritative=True)

        leaf_id = store.ontology.by_label.get(norm_label(row["leaf_label"]))
        # A composed path can match exactly while its bare leaf names a genus.
        # Keep that source spelling without asserting lexical equivalence.
        if (leaf_id and leaf_id != res.identifier
                and leaf_id in store.ontology.ancestors(res.identifier)
                and res.identifier not in store.ontology.ancestors(leaf_id)):
            concept.add_synonym(row["leaf_label"], "RELATED_SYNONYM", "GOLD")
            concept.gold_broader_synonyms.add((row["leaf_label"], leaf_id))
        elif res.grounding_status in RELATED_SOURCE_MAPPING_STATUSES:
            concept.add_synonym(row["leaf_label"], "RELATED_SYNONYM", "GOLD")
            if norm_label(row["leaf_label"]) != norm_label(concept.label):
                scoped = (concept.close_source_synonyms if res.grounding_status == "CLOSE"
                          else concept.broad_source_synonyms)
                scoped.add(("GOLD", row["leaf_label"]))
        else:
            concept.add_synonym(row["leaf_label"], "EXACT_SYNONYM", "GOLD")
        concept.parents.update(res.extra_parents)
        concept.xrefs.update(res.extra_xrefs)

        attestation: dict[str, Any] = {
            "source": "GOLD",
            "source_label": row["leaf_label"],
            "source_path": row["canonical_path"],
        }
        node_ids = [n for n in (row["gold_node_ids"] or "").split("|") if n]
        if node_ids:
            # A canonical path collapses several GOLD node ids; name the first
            # and let gold_node_count carry the rest rather than emitting a
            # multi-kilobyte id list onto the record.
            attestation["source_id"] = node_ids[0]
            if len(node_ids) > 1:
                attestation["notes"] = (
                    f"{len(node_ids)} GOLD ecosystem node ids share this path; "
                    f"first shown. See data/raw/gold_ecosystem_paths.tsv."
                )
        if res.mapping_predicate:
            attestation["mapping_predicate"] = res.mapping_predicate
        organisms = int(row.get("organism_count") or 0)
        if organisms:
            attestation["assertion_count"] = organisms
            attestation["assertion_unit"] = "ORGANISM"
        concept.attestations.append(attestation)

    # Exclude only the source-path contribution. Removing a parent from the
    # accumulated set would also erase independent ontology/curator evidence.
    parent_exclusions = parent_exclusions or {}
    applied_exclusions = set()
    for row in rows:
        levels = [row[lvl] for lvl in GOLD_LEVELS if row[lvl]]
        if len(levels) < 2:
            continue
        parent_path = " > ".join(levels[:-1])
        parent_id = path_to_identifier.get(parent_path)
        child_id = path_to_identifier[row["canonical_path"]]
        source_id = mint("GOLD", row["canonical_path"])
        exclusion = parent_exclusions.get(source_id)
        if exclusion is not None:
            if (exclusion.source_path != row["canonical_path"]
                    or exclusion.parent_id != parent_id or parent_id == child_id):
                raise GoldParentExclusionError(
                    f"stale GOLD parent exclusion {source_id}: path or resolved parent changed"
                )
            store.concepts[child_id].gold_parent_exclusions_applied.append(exclusion)
            applied_exclusions.add(source_id)
            continue
        if parent_id and parent_id != child_id:
            store.concepts[child_id].parents.add(parent_id)
    unmatched = set(parent_exclusions) - applied_exclusions
    if unmatched:
        raise GoldParentExclusionError(f"unmatched GOLD parent exclusions: {sorted(unmatched)}")
    return path_to_identifier


def ingest_bacdive(
    store: ConceptStore,
    rows: list[dict[str, str]],
    mapping,
    routes: Counter,
    decisions: dict[str, Decision] | None = None,
    taxa_rows: list[dict[str, str]] | None = None,
    stats: Counter | None = None,
) -> None:
    decisions = decisions or {}
    taxa_by_source: dict[str, list[dict[str, str]]] = defaultdict(list)
    for taxon_row in taxa_rows or []:
        taxa_by_source[taxon_row["bacdive_id"]].append(taxon_row)
    for row in rows:
        automatic = resolve_bacdive(
            row, mapping, store.ontology, stats if stats is not None else Counter()
        )
        res = apply_decision(
            automatic,
            mint("BACDIVE", row["bacdive_id"]),
            decisions,
        )
        routes[res.route] += 1
        concept = store.get(
            res.identifier,
            row["label"],
            res.grounding_status,
            contributes_grounding=res.contributes_grounding,
        )
        concept.source_concepts += 1
        concept.reviewed_sources += 1 if res.reviewed else 0
        if res.decision is not None:
            concept.decisions_applied.append(res.decision)
        if res.category:
            store.set_category(concept, res.category, authoritative=True)
        elif concept.category is None:
            store.set_category(concept, infer_category(res.identifier, store.ontology), authoritative=False)
        scope = ("RELATED_SYNONYM" if res.grounding_status in RELATED_SOURCE_MAPPING_STATUSES
                 else "EXACT_SYNONYM")
        concept.add_synonym(row["label"], scope, "BacDive")
        if scope == "RELATED_SYNONYM" and norm_label(row["label"]) != norm_label(concept.label):
            scoped = (concept.close_source_synonyms if res.grounding_status == "CLOSE"
                      else concept.broad_source_synonyms)
            scoped.add(("BacDive", row["label"]))
        concept.parents.update(res.extra_parents)
        concept.xrefs.update(res.extra_xrefs)

        attestation: dict[str, Any] = {
            "source": "BACDIVE",
            "source_id": row["bacdive_id"],
            "source_label": row["label"],
        }
        if res.mapping_predicate:
            attestation["mapping_predicate"] = res.mapping_predicate
        strains = int(row.get("strain_count") or 0)
        if strains:
            attestation["assertion_count"] = strains
            attestation["assertion_unit"] = "STRAIN"
        # Explain the automatic source mapping even when a curator overrides
        # it, but describe the result accurately. SAME_AS intentionally drops
        # the discarded source concept's automatic xrefs, so saying a partial
        # quality mapping was "kept" on the survivor would be false (#186).
        if automatic.route == "bacdive_declined_upstream":
            attestation["notes"] = (
                "kg-microbe's isolation-source mapping table has a row for this "
                "source with no ontology target; treated as ungrounded rather "
                "than re-grounded by lexical match."
            )
            if res.decision is not None and (
                res.identifier != automatic.identifier
                or res.grounding_status != automatic.grounding_status
            ):
                attestation["notes"] = (
                    "kg-microbe's isolation-source mapping table has no ontology "
                    "target for this source; the automatic route leaves it ungrounded. "
                    f"The explicit curator decision {res.decision.decision} overrides "
                    f"that route; this source is emitted on {res.identifier}."
                )
                concept.attestation_corrections.add(
                    f"Corrected {row['bacdive_id']} provenance wording to distinguish "
                    "the declined automatic mapping from the final curator override (#1889)."
                )
        elif automatic.route == "bacdive_non_habitat_target":
            targets = ", ".join(automatic.extra_xrefs)
            if set(automatic.extra_xrefs) <= set(res.extra_xrefs):
                attestation["notes"] = (
                    f"Upstream mapping targets a non-habitat ontology ({targets}); "
                    "kept as an xref."
                )
            else:
                attestation["notes"] = (
                    f"Upstream mapping targets a non-habitat ontology ({targets}); "
                    "the curated decision deliberately does not carry that partial "
                    "mapping onto the generated record."
                )
        concept.attestations.append(attestation)

        # Taxa reached by the isolation-source -> strain -> taxon join. Counted
        # by distinct strain, so unlike PREGO's near-tied scores (#8) the
        # ranking discriminates: 400 strains beats 1.
        for taxon_row in taxa_by_source.get(row["bacdive_id"], []):
            taxon_id = taxon_row["taxon_id"]
            if not taxon_id.startswith("NCBITaxon:"):
                continue
            if taxon_id in concept.taxa:
                add_corroboration(concept.taxa[taxon_id], "BACDIVE")
                continue
            entry: dict[str, Any] = {"taxon_id": taxon_id, "source": "BACDIVE"}
            if taxon_row.get("taxon_label"):
                entry["taxon_label"] = taxon_row["taxon_label"]
            with contextlib.suppress(KeyError, ValueError):
                entry["association_count"] = int(taxon_row["strain_count"])
            with contextlib.suppress(KeyError, ValueError):
                entry["rank"] = int(taxon_row["rank"])
            with contextlib.suppress(KeyError, ValueError):
                entry["candidate_pool"] = int(row["taxon_count"])
            if taxon_row.get("corroborated_by"):
                add_corroboration(entry, taxon_row["corroborated_by"])
            concept.taxa[taxon_id] = entry


def ingest_prego(
    store: ConceptStore,
    rows: list[dict[str, str]],
    taxa_rows: list[dict[str, str]],
    routes: Counter,
    decisions: dict[str, Decision] | None = None,
) -> None:
    decisions = decisions or {}
    taxa_by_habitat: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in taxa_rows:
        taxa_by_habitat[row["prego_id"]].append(row)

    for row in rows:
        # PREGO concepts ground to themselves, but they still get a minted key
        # so a curator can address one — to endorse it, or to rule it out as a
        # non-habitat — the same way as any other source concept.
        res = apply_decision(
            Resolution(row["prego_id"], "EXACT", route="prego_self_grounded"),
            mint("PREGO", row["prego_id"]),
            decisions,
        )
        identifier = res.identifier
        routes[res.route] += 1
        concept = store.get(
            identifier,
            identifier,
            res.grounding_status,
            contributes_grounding=res.contributes_grounding,
        )
        concept.source_concepts += 1
        concept.reviewed_sources += 1 if res.reviewed else 0
        if res.decision is not None:
            concept.decisions_applied.append(res.decision)
        # Preserve both relation modes: a CONFIRM_UNGROUNDED decision may
        # record a nearest-broader parent or retain a related term as an xref.
        # Dropping either here would silently lose the curator's placement.
        concept.parents.update(res.extra_parents)
        concept.xrefs.update(res.extra_xrefs)
        # The attestation and the taxa describe the PREGO *term*, so they keep
        # using prego_id even when a curator redirected the concept elsewhere —
        # otherwise a redirect would silently reattribute PREGO's assertions to
        # whatever the concept was pointed at, and drop its taxa on the floor.
        prego_id = row["prego_id"]
        if not concept.label or concept.label == identifier:
            # PREGO nodes carry no label of their own; fall back to the first
            # synonym so a record without an ontology label is still readable.
            synonyms = [s for s in (row.get("prego_synonyms") or "").split("|") if s]
            concept.label = store.ontology.label(identifier) or (synonyms[0] if synonyms else identifier)
        if res.category:
            store.set_category(concept, res.category, authoritative=True)
        elif concept.category is None:
            store.set_category(concept, infer_category(identifier, store.ontology), authoritative=False)
        for syn in (row.get("prego_synonyms") or "").split("|"):
            concept.add_synonym(syn.strip(), "RELATED_SYNONYM", "PREGO")

        attestation: dict[str, Any] = {
            "source": "PREGO",
            "source_id": prego_id,
            "source_label": store.ontology.label(prego_id) or prego_id,
        }
        # Only GROUND maps the source to this emitted identity. A parent
        # placement has different endpoints and remains outside this fix (#1398).
        if (res.decision is not None and res.decision.decision == "GROUND"
                and res.mapping_predicate):
            attestation["mapping_predicate"] = res.mapping_predicate
            concept.attestation_corrections.add(
                f"Preserved curated PREGO source-to-record mapping {prego_id} "
                f"{res.mapping_predicate} {identifier}; source counts and taxa are unchanged (#1888)."
            )
        taxon_count = int(row.get("taxon_count") or 0)
        if taxon_count:
            attestation["assertion_count"] = taxon_count
            attestation["assertion_unit"] = "TAXON"
        score = float(row.get("max_prego_score") or 0)
        if score:
            attestation["score"] = score
        if row.get("channels"):
            attestation["evidence_channels"] = row["channels"]
        concept.attestations.append(attestation)

        for taxon_row in taxa_by_habitat.get(prego_id, []):
            taxon_id = taxon_row["taxon_id"]
            if not taxon_id.startswith("NCBITaxon:"):
                continue
            if taxon_id in concept.taxa:
                # Already asserted by another source for this record. That
                # agreement is the strongest evidence here; dropping the second
                # assertion on the floor threw it away (#8).
                add_corroboration(concept.taxa[taxon_id], "PREGO")
                continue
            entry: dict[str, Any] = {"taxon_id": taxon_id, "source": "PREGO"}
            if taxon_row.get("taxon_label"):
                entry["taxon_label"] = taxon_row["taxon_label"]
            with contextlib.suppress(KeyError, ValueError):
                entry["score"] = float(taxon_row["prego_score"])
            with contextlib.suppress(KeyError, ValueError):
                entry["rank"] = int(taxon_row["rank"])
            with contextlib.suppress(KeyError, ValueError):
                entry["candidate_pool"] = int(row["taxon_count"])
            if taxon_row.get("corroborated_by"):
                add_corroboration(entry, taxon_row["corroborated_by"])
            concept.taxa[taxon_id] = entry


def _madin_key(madin_id: str) -> str:
    """The minted identifier a Madin habitat is addressed by.

    Habitats Madin names in the BacDive isolation-source vocabulary are keyed
    under BACDIVE, not MADIN: the id belongs to that vocabulary whichever
    dataset cites it, so keying there is what would let the two merge. Today
    none of them do — Madin uses the compound paths
    (``host_animal_endotherm``) and kg-microbe's BacDive transform emits the
    single tokens (``host``, ``animal``), with zero overlap between the two
    sets. They are still keyed this way rather than under MADIN so that a
    BacDive extraction which later reaches the compound level merges instead of
    creating a duplicate.
    """
    if madin_id.startswith("bacdive.isolation_source:"):
        return mint("BACDIVE", madin_id)
    return mint("MADIN", madin_id)


def ingest_madin(
    store: ConceptStore,
    rows: list[dict[str, str]],
    taxa_rows: list[dict[str, str]],
    routes: Counter,
    decisions: dict[str, Decision] | None = None,
    stats: Counter | None = None,
) -> None:
    """Attach Madin et al.'s habitat-taxon associations (#40).

    Madin's habitats arrive already identified: mostly ENVO CURIEs, which ground
    to themselves as PREGO's do, plus five ``bacdive.isolation_source:`` ids that
    resolve onto the very same minted identifier ``ingest_bacdive`` uses — so
    those taxa land on the existing BacDive record instead of creating a
    parallel one. Habitats in a non-habitat vocabulary (CHEBI ``food``,
    ``NCBITaxon:1``) fall through to the same NOT_APPLICABLE rule every other
    source's non-habitat targets do, keeping the link as an xref.
    """
    decisions = decisions or {}
    stats = stats if stats is not None else Counter()
    taxa_by_habitat: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in taxa_rows:
        taxa_by_habitat[row["madin_id"]].append(row)

    for row in rows:
        madin_id = row["madin_id"]
        minted = _madin_key(madin_id)
        if madin_id.startswith("bacdive.isolation_source:"):
            default = Resolution(minted, "UNGROUNDED", route="madin_bacdive_vocabulary")
        elif madin_id.split(":", 1)[0] not in HABITAT_PREFIXES:
            default = Resolution(
                minted, "NOT_APPLICABLE", extra_xrefs=[madin_id],
                route="madin_non_habitat_vocabulary",
            )
        elif madin_id not in store.ontology.terms:
            # Habitat-shaped, but the repo cannot confirm the term exists — it
            # is obsolete, or newer than kg-microbe's ontology build. Every
            # other route already refuses this (verified_mapping_target returns
            # None, ingest_parameters counts a skip, validate_decisions fails
            # the seed), and EXACT is the strongest claim the schema can make.
            # Mint and keep the term as an xref: Madin's taxa survive, the
            # unverifiable identity is not asserted (#58).
            stats["madin_targets_outside_the_slice"] += 1
            default = Resolution(
                minted, "UNGROUNDED", extra_xrefs=[madin_id],
                route="madin_target_not_in_slice",
            )
        else:
            default = Resolution(madin_id, "EXACT", route="madin_self_grounded")
        res = apply_decision(default, minted, decisions)
        routes[res.route] += 1

        identifier = res.identifier
        concept = store.get(
            identifier,
            identifier,
            res.grounding_status,
            contributes_grounding=res.contributes_grounding,
        )
        concept.source_concepts += 1
        concept.reviewed_sources += 1 if res.reviewed else 0
        if res.decision is not None:
            concept.decisions_applied.append(res.decision)
        concept.parents.update(res.extra_parents)
        concept.xrefs.update(res.extra_xrefs)
        if not concept.label or concept.label == identifier:
            concept.label = store.ontology.label(identifier) or row.get("label") or identifier
        # A curator's category override has to win here as it does on the other
        # routes; ignoring res.category silently dropped it, and a minted Madin
        # identifier gives infer_category nothing to read, so OTHER was the only
        # thing it could ever produce (#57).
        if res.category:
            store.set_category(concept, res.category, authoritative=True)
        elif concept.category is None:
            store.set_category(concept, infer_category(identifier, store.ontology), authoritative=False)

        attestation: dict[str, Any] = {
            "source": "MADIN",
            "source_id": madin_id,
            "source_label": row.get("label") or store.ontology.label(madin_id) or madin_id,
        }
        taxon_count = int(row.get("taxon_count") or 0)
        if taxon_count:
            attestation["assertion_count"] = taxon_count
            attestation["assertion_unit"] = "TAXON"
        concept.attestations.append(attestation)

        for taxon_row in taxa_by_habitat.get(madin_id, []):
            taxon_id = taxon_row["taxon_id"]
            if not taxon_id.startswith("NCBITaxon:"):
                continue
            if taxon_id in concept.taxa:
                add_corroboration(concept.taxa[taxon_id], "MADIN")
                continue
            # No rank and no score: Madin supplies neither, and the extractor
            # deliberately does not manufacture one. `candidate_pool` still
            # says how many were available, so a reader can see this is a
            # selection rather than the whole set.
            entry: dict[str, Any] = {"taxon_id": taxon_id, "source": "MADIN"}
            if taxon_row.get("taxon_label"):
                entry["taxon_label"] = taxon_row["taxon_label"]
            if taxon_count:
                entry["candidate_pool"] = taxon_count
            for other in (taxon_row.get("corroborated_by") or "").split("|"):
                if other.strip():
                    add_corroboration(entry, other.strip())
            concept.taxa[taxon_id] = entry


def ingest_parameters(
    store: ConceptStore,
    rows: list[dict[str, str]],
    stats: Counter,
    decisions: dict[str, Decision] | None = None,
) -> None:
    """Attach physicochemical parameters, but only for rows that name exactly
    one term.

    A row like ``soil_mineral`` lists ``ENVO:00001998|ENVO:01000256`` — the
    conjunction "soil AND mineral material", which neither term denotes on its
    own. ``sediment_marine_cold`` is worse: it composes an ENVO habitat with a
    PATO temperature quality. Attaching either row's parameters to its first
    term would put compound-environment values on the general habitat, so
    multi-term rows are skipped and counted rather than guessed at.
    """
    parameter_names = {
        "Water": "WATER_AVAILABILITY",
        "water variability": "WATER_VARIABILITY",
        "Nutrients": "NUTRIENTS",
        "Gradients": "GRADIENTS",
        "Organic": "ORGANIC_MATTER",
        "Structural": "STRUCTURAL_COMPLEXITY",
        "Pressure": "PRESSURE",
        "Temperature": "TEMPERATURE",
        "temp variability": "TEMPERATURE_VARIABILITY",
        "Salinity": "SALINITY",
        "salinity variability": "SALINITY_VARIABILITY",
        "pH": "PH",
    }
    attested: set[tuple[str, str]] = set()
    for row in rows:
        term_ids = [t for t in (row.get("term_ids") or "").split("|") if t]
        if len(term_ids) != 1:
            stats["parameter_rows_skipped_multi_term"] += 1
            continue
        term = term_ids[0]
        # The decision is consulted unconditionally, BEFORE looking the concept
        # up. Doing it only when no concept existed meant a curator's ruling
        # held exactly until some other source happened to attest the same term,
        # and then silently stopped: Madin self-grounding UBERON:0000468 deleted
        # the record a curator had ruled NOT_APPLICABLE and replaced it with the
        # EXACT-grounded one they had refused, with nothing failing (#56).
        # Minted like every other source so a curator can address it at all
        # (#27); with no decision on file the resolution is the term itself, so
        # the ordinary case — parameters landing on the existing `soil` record —
        # is unchanged.
        res = apply_decision(
            Resolution(term, "EXACT", route="environments_table_self_grounded"),
            mint("ENVIRONMENTS_TABLE", row["env_type"]),
            decisions or {},
        )
        identifier = res.identifier
        concept = store.concepts.get(identifier)
        if concept is None:
            # The term is real and habitat-shaped but no source vocabulary
            # attested it, so no concept exists yet. Create one rather than
            # dropping the parameters: the environment table is itself a source
            # of habitats, not merely an annotation layer on other sources, and
            # treating it as the latter is why only 29 records carried
            # parameters (#13). The shape guards test the *term*: a decision has
            # already been validated and may legitimately name a minted id.
            if res.route == "environments_table_self_grounded":
                if term.split(":", 1)[0] not in HABITAT_PREFIXES:
                    stats["parameter_rows_skipped_non_habitat_term"] += 1
                    continue
                if term not in store.ontology.terms:
                    stats["parameter_rows_skipped_unknown_term"] += 1
                    continue
            concept = store.get(
                identifier, store.ontology.label(identifier) or row["env_type"],
                res.grounding_status,
                contributes_grounding=res.contributes_grounding,
            )
            stats["concepts_created_from_parameter_table"] += 1
        parameter = parameter_names.get(row["parameter"])
        if parameter is None:
            stats["parameter_rows_skipped_unknown_axis"] += 1
            continue
        concept.parameters.append(
            {
                "parameter": parameter,
                "qualitative_value": row["value"],
                "source": f"kg-microbe environments.csv ({row['env_type']})",
            }
        )
        stats["parameter_assertions_attached"] += 1
        # Bands are observations of a source concept, not separate sources.
        # Distinct env_type sources can resolve to the same habitat.
        source_key = (identifier, mint("ENVIRONMENTS_TABLE", row["env_type"]))
        if source_key not in attested:
            attested.add(source_key)
            concept.source_concepts += 1
            concept.reviewed_sources += 1 if res.reviewed else 0
            if res.decision is not None:
                concept.decisions_applied.append(res.decision)
            concept.parents.update(res.extra_parents)
            concept.xrefs.update(res.extra_xrefs)
            if res.category:
                store.set_category(concept, res.category, authoritative=True)
            elif concept.category is None:
                store.set_category(
                    concept, infer_category(identifier, store.ontology), authoritative=False
                )
            concept.attestations.append(
                {
                    "source": "ENVIRONMENTS_TABLE",
                    "source_id": row["env_type"],
                    "source_label": row["env_type"],
                    "notes": "Physicochemical parameter bands from kg-microbe's environment table.",
                }
            )


def ingest_curated_habitats(
    store: ConceptStore,
    curated_habitats: dict[str, CuratedHabitat],
    routes: Counter,
    stats: Counter,
) -> None:
    """Introduce or enrich curator-authored habitats (such as soil types).

    Records not already present from upstream inventories are introduced as
    curator-reviewed habitats with a ``CURATOR`` attestation. Records already
    attested upstream keep their existing attestations and review counts intact
    while gaining their curated ``soil_classification`` and ``evidence``.
    """
    for identifier in sorted(curated_habitats):
        row = curated_habitats[identifier]
        existed = identifier in store.concepts
        concept = store.get(identifier, row.label, row.grounding_status)
        if not existed:
            store.set_category(concept, row.habitat_category, authoritative=True)
            attestation: dict[str, Any] = {
                "source": "CURATOR",
                "source_id": f"{row.classification_system}:{row.classification_code}",
                "source_label": row.label,
                "notes": (
                    f"Curated from {row.classification_system} "
                    f"({row.taxonomic_rank}, code {row.classification_code}); "
                    f"reference {row.reference}."
                ),
            }
            if row.grounding_status == "EXACT":
                attestation["mapping_predicate"] = "skos:exactMatch"
            concept.attestations.append(attestation)
            concept.source_concepts += 1
            concept.reviewed_sources += 1
            routes[f"curated_habitat_{row.classification_system.lower()}"] += 1
            stats["curated_habitats_created"] += 1
        else:
            if concept.category is None:
                store.set_category(concept, row.habitat_category, authoritative=False)
            routes[f"curated_habitat_enriched_{row.classification_system.lower()}"] += 1
            stats["curated_habitats_enriched"] += 1

        if row.definition and not concept.definition:
            concept.definition = row.definition
            concept.definition_source = row.definition_source or row.reference
        for parent in row.parent_habitats:
            concept.parents.add(parent)
        for synonym in row.exact_synonyms:
            concept.add_synonym(synonym, "EXACT_SYNONYM", row.classification_system)

        concept.soil_classification = row.to_soil_classification_dict()
        seen_evidence = {
            (item.get("reference"), item.get("notes")) for item in concept.evidence
        }
        for item in row.to_evidence_items():
            key = (item.get("reference"), item.get("notes"))
            if key not in seen_evidence:
                concept.evidence.append(item)
                seen_evidence.add(key)
        concept.curated_habitats_applied.append(row)


# ---------------------------------------------------------------------------
# Record emission
# ---------------------------------------------------------------------------

# Field order for an emitted attestation. Fixed so every record reads the same
# way regardless of which ingest built it — YAML is emitted with sort_keys=False
# to keep the schema's field order, which otherwise leaks each ingest's
# construction order into the corpus.
ATTESTATION_FIELD_ORDER = [
    "source",
    "source_id",
    "source_label",
    "source_path",
    "mapping_predicate",
    "assertion_count",
    "assertion_unit",
    "score",
    "evidence_channels",
    "notes",
]


def add_corroboration(entry: dict[str, Any], source: str) -> None:
    """Record that another source independently asserts this taxon here."""
    if entry.get("source") == source:
        return
    others = entry.setdefault("corroborated_by", [])
    if source not in others:
        others.append(source)
        others.sort()


def order_attestation(attestation: dict[str, Any]) -> dict[str, Any]:
    ordered = {k: attestation[k] for k in ATTESTATION_FIELD_ORDER if k in attestation}
    # Anything not in the list would otherwise be silently dropped.
    ordered.update({k: v for k, v in attestation.items() if k not in ordered})
    return ordered


def build_document(concept: Concept) -> dict[str, Any]:
    doc: dict[str, Any] = {
        "identifier": concept.identifier,
        "label": concept.label,
    }
    if concept.definition:
        doc["definition"] = concept.definition
    if concept.definition_source:
        doc["definition_source"] = concept.definition_source
    doc["habitat_category"] = concept.category or "OTHER"
    doc["grounding_status"] = concept.grounding_status
    doc["mapping_status"] = (
        "REVIEWED"
        if concept.source_concepts and concept.reviewed_sources == concept.source_concepts
        else "SEEDED"
    )

    if concept.synonyms:
        doc["synonyms"] = [
            {"synonym_text": text, "synonym_type": syn_type, "source": source}
            for (text, syn_type), source in sorted(concept.synonyms.items())
        ]
    parents = sorted(p for p in concept.parents if p != concept.identifier)
    if parents:
        doc["parent_habitats"] = parents
    if concept.xrefs:
        doc["xrefs"] = sorted(concept.xrefs)

    doc["source_attestations"] = [
        order_attestation(a)
        for a in sorted(
            concept.attestations,
            key=lambda a: (a["source"], a.get("source_id") or "", a["source_label"]),
        )
    ]
    if concept.parameters:
        doc["environmental_parameters"] = sorted(
            concept.parameters, key=lambda p: (p["parameter"], p["qualitative_value"])
        )
    if concept.taxa:
        # Corroborated taxa first: agreement between two independent methods
        # outranks any single source's position, and PREGO's own ordering is
        # weak enough (#8) that surfacing the cross-checked ones matters.
        doc["characteristic_taxa"] = sorted(
            concept.taxa.values(),
            key=lambda t: (
                -len(t.get("corroborated_by") or []),
                t.get("rank") or 10**6,
                -(t.get("score") or 0),
                t["taxon_id"],
            ),
        )
    if concept.soil_classification:
        doc["soil_classification"] = copy.deepcopy(concept.soil_classification)
    if concept.evidence:
        doc["evidence"] = copy.deepcopy(concept.evidence)
    if concept.causal_graphs:
        doc["causal_graphs"] = copy.deepcopy(concept.causal_graphs)

    sources = sorted({a["source"] for a in concept.attestations})
    seed_origin = (
        "curation/curated_habitats.tsv"
        if sources == ["CURATOR"]
        else "data/raw/ inventories"
    )
    record_curation_event(
        doc,
        curator=SEED_CURATOR,
        action="SEEDED_FROM_SOURCES",
        changes=(
            f"Seeded from {seed_origin}; attested by {', '.join(sources)}. "
            f"Grounding: {concept.grounding_status}."
        ),
        timestamp=SEED_TIMESTAMP,
    )
    # One event per curated source concept. Without these the record is the
    # only published artifact and says a curated grounding came from the
    # seeder — the decisions TSV is not served, so a reader had no way to see
    # that a human decided this, who, or why (#94).
    #
    # Timestamped from the decision's own date rather than the clock, so a
    # re-seed reproduces byte-identically. Sorted so the order is a property of
    # the decisions, not of which source happened to be ingested first.
    for decision in sorted(
        concept.decisions_applied, key=lambda d: (d.date, d.identifier)
    ):
        record_curation_event(
            doc,
            curator=decision.curator,
            action=decision.decision,
            changes=_decision_summary(decision),
            timestamp=f"{decision.date}T00:00:00Z",
        )
    for curated in sorted(
        concept.curated_habitats_applied, key=lambda c: (c.date, c.identifier)
    ):
        record_curation_event(
            doc,
            curator=curated.curator,
            action="CURATED_HABITAT",
            changes=(
                f"Curated soil classification {curated.classification_system}:"
                f"{curated.classification_code} ({curated.taxonomic_rank}); "
                f"reference {curated.reference}. {curated.notes}"
            ),
            timestamp=f"{curated.date}T00:00:00Z",
        )
    for definition in sorted(
        concept.definitions_applied, key=lambda d: (d.date, d.identifier)
    ):
        record_curation_event(
            doc,
            curator=definition.curator,
            action="DEFINED",
            changes=(
                f"Defined as {definition.label!r} under {definition.parent_class} "
                f"{definition.parent_label!r}. {definition.notes}"
            ),
            timestamp=f"{definition.date}T00:00:00Z",
        )
    for exclusion in sorted(
        concept.gold_parent_exclusions_applied, key=lambda e: (e.date, e.identifier)
    ):
        record_curation_event(
            doc,
            curator=exclusion.curator,
            action="SOURCE_PARENT_EXCLUDED",
            changes=(
                f"Excluded GOLD source-path parent contribution {exclusion.parent_id} "
                f"for {exclusion.identifier} ({exclusion.source_path}). {exclusion.notes}"
            ),
            timestamp=f"{exclusion.date}T00:00:00Z",
        )
    for correction in sorted(
        concept.annotation_corrections_applied, key=lambda item: (item.date, item.correction_id)
    ):
        record_curation_event(
            doc,
            curator=correction.curator,
            action="ANNOTATION_CORRECTED",
            changes=(
                f"Corrected {correction.field} for {correction.item!r} ({correction.source}) "
                f"from {correction.expected!r} to {correction.replacement!r}. "
                f"Evidence: {correction.evidence}. {correction.notes}"
            ),
            timestamp=f"{correction.date}T00:00:00Z",
        )
    for text, ancestor in sorted(concept.gold_broader_synonyms):
        record_curation_event(
            doc,
            curator=SEED_CURATOR,
            action="SOURCE_SYNONYM_SCOPED",
            changes=(
                f"Retained GOLD label {text!r} as RELATED_SYNONYM, not exact: "
                f"its canonical ontology identity {ancestor} is a strict ancestor "
                f"of {concept.identifier}. Source attestation remains verbatim (#1459)."
            ),
            timestamp="2026-10-07T00:00:00Z",
        )
    for source, text in sorted(concept.close_source_synonyms):
        record_curation_event(
            doc,
            curator=SEED_CURATOR,
            action="SOURCE_SYNONYM_SCOPED",
            changes=(
                f"Retained {source} label {text!r} as RELATED_SYNONYM: "
                "a CLOSE source mapping does not establish exact lexical equivalence. "
                "Independent ontology synonyms and verbatim attestations are preserved (#1459)."
            ),
            timestamp="2026-10-07T00:00:00Z",
        )
    for source, text in sorted(concept.broad_source_synonyms):
        record_curation_event(
            doc,
            curator=SEED_CURATOR,
            action="SOURCE_SYNONYM_SCOPED",
            changes=(
                f"Retained {source} label {text!r} as RELATED_SYNONYM: "
                "a BROAD source mapping does not establish exact lexical equivalence. "
                "Independent ontology synonyms and verbatim attestations are preserved (#1769)."
            ),
            timestamp="2026-10-09T00:00:00Z",
        )
    for text, genus in sorted(concept.definition_broader_synonyms):
        record_curation_event(
            doc,
            curator=SEED_CURATOR,
            action="SOURCE_SYNONYM_SCOPED",
            changes=(
                f"Retained displaced source label {text!r} as RELATED_SYNONYM: "
                f"it names the authored strict genus {genus}, not the defined habitat. "
                "Source attestation and independently authored exact aliases remain intact (#1717)."
            ),
            timestamp="2026-10-08T00:00:00Z",
        )
    for exclusion in sorted(
        concept.definition_source_label_exclusions_applied, key=lambda e: (e.date, e.identifier)
    ):
        record_curation_event(
            doc,
            curator=exclusion.curator,
            action="SOURCE_SYNONYM_EXCLUDED",
            changes=(
                f"Omitted automatic retention of displaced source label {exclusion.source_label!r} "
                f"when defining {exclusion.identifier} as {exclusion.requested_label!r}. "
                f"Verbatim source attestations are preserved. {exclusion.notes}"
            ),
            timestamp=f"{exclusion.date}T00:00:00Z",
        )
    if concept.causal_graph_events:
        doc.setdefault("curation_history", []).extend(
            copy.deepcopy(concept.causal_graph_events)
        )
    for correction in sorted(concept.attestation_corrections):
        record_curation_event(
            doc,
            curator=SEED_CURATOR,
            action="SOURCE_ATTESTATION_CORRECTED",
            changes=correction,
            timestamp="2026-10-10T00:00:00Z",
        )
    # Chronological, so the history reads as one. The seed event is stamped
    # from the extraction time, which is usually *later* than the decisions
    # applied on top of it — appending in construction order would show the
    # record being seeded after it was curated.
    doc["curation_history"].sort(key=lambda e: e["timestamp"])
    return doc


def _decision_summary(decision: Decision) -> str:
    """What the decision did, then why, in the record itself.

    The notes are the curator's reasoning and the reason this is worth
    publishing at all, so they are carried verbatim rather than summarised.
    """
    if decision.decision == "GROUND":
        what = (
            f"Grounded to {decision.object_id} '{decision.object_label}' "
            f"({decision.grounding_status})."
        )
    elif decision.decision == "GROUND_AS_PARENT":
        what = (
            f"{decision.object_id} '{decision.object_label}' attached as a parent, "
            f"not adopted as the identity ({decision.grounding_status})."
        )
    elif decision.decision == "NOT_APPLICABLE":
        what = "Marked NOT_APPLICABLE: the source concept does not denote a habitat."
        if decision.object_id:
            what += f" {decision.object_id} kept as an xref."
    elif decision.decision == "CONFIRM_UNGROUNDED":
        what = "Confirmed UNGROUNDED: no ontology term fits this concept."
        if decision.object_id:
            if decision.relation == "xref":
                what += f" {decision.object_id} '{decision.object_label}' kept as an xref."
            else:
                what += (
                    f" Nearest broader term {decision.object_id} "
                    f"'{decision.object_label}' attached as a parent."
                )
    elif decision.decision == "SAME_AS":
        what = (
            f"Merged into {decision.object_id} '{decision.object_label}': the same concept "
            "under another source's name."
        )
    elif decision.decision == "REVIEW":
        what = "Reviewed and endorsed the seeder's own resolution."
    else:
        # Not a fallback. A decision kind added without a summary here would
        # otherwise be published as whichever branch happened to be last,
        # describing the record as something it is not.
        raise SystemExit(
            f"{decision.identifier}: no curation-event summary for decision kind "
            f"{decision.decision!r}. Add one to _decision_summary()."
        )
    scope = "" if decision.review_depth == "ITEM" else f" [{decision.review_depth}-level]"
    # Names the source concept decided, not the record. A merged record can be
    # fed by several, and two class-level sweeps share their rationale verbatim
    # — without this, 110 records showed the same paragraph twice with nothing
    # to say they were about different concepts. It is also the key
    # decisions.tsv is keyed on and `just worklist` prints, so it is the
    # pointer that lets a reader find the decision itself.
    return f"{what}{scope} {decision.notes} (source concept {decision.identifier})"


# Committed identifier -> slug lockfile. See assign_paths() for why it exists.
PATHS_LOCKFILE = HABITATS_DIR / "PATHS.tsv"
# A slug becomes a filename, so it must not be able to escape the corpus
# directory. The lockfile is hand-editable (that is the rename mechanism), so
# this is validated on load rather than assumed.
SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_]*$")


def load_lockfile(path: Path = PATHS_LOCKFILE) -> dict[str, str]:
    """Read the committed identifier -> slug assignments.

    Missing file is not an error: the first seed of a fresh corpus mints every
    slug. Malformed or unsafe slugs ARE an error — the file is hand-editable,
    and a slug containing a path separator would write outside the corpus.
    """
    if not path.exists():
        return {}
    lock: dict[str, str] = {}
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for line_no, row in enumerate(reader, start=2):
            identifier = (row.get("identifier") or "").strip()
            slug = (row.get("slug") or "").strip()
            if not identifier or not slug:
                raise SystemExit(f"{path}:{line_no}: blank identifier or slug")
            if not SLUG_PATTERN.match(slug):
                raise SystemExit(
                    f"{path}:{line_no}: unsafe slug {slug!r} — slugs must match "
                    f"{SLUG_PATTERN.pattern} so they cannot escape {HABITATS_DIR.name}/"
                )
            if identifier in lock:
                raise SystemExit(f"{path}:{line_no}: duplicate identifier {identifier}")
            lock[identifier] = slug
    taken: dict[str, str] = {}
    for identifier, slug in lock.items():
        if slug in taken:
            raise SystemExit(
                f"{path}: slug {slug!r} claimed by both {taken[slug]} and {identifier}"
            )
        taken[slug] = identifier
    return lock


def write_lockfile(assignments: dict[str, str], path: Path = PATHS_LOCKFILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["identifier", "slug"], delimiter="\t",
                                lineterminator="\n")
        writer.writeheader()
        for identifier in sorted(assignments):
            writer.writerow({"identifier": identifier, "slug": assignments[identifier]})


def assign_paths(
    concepts: list[Concept], lockfile: dict[str, str] | None = None
) -> tuple[dict[str, Path], dict[str, str]]:
    """Map each concept to its output file. Returns (paths, slug assignments).

    Filenames are pinned by ``data/habitats/PATHS.tsv`` rather than recomputed
    from scratch, because recomputing them is not stable. Two habitats can share
    a label ("Sediment" under several GOLD paths, once minted separately), and
    the previous scheme gave the bare slug to whichever of them sorted first by
    identifier — so an upstream refresh that added a lower-sorting concept
    renamed the incumbent, a delete+add in the diff for a record whose content
    identity never changed. Many corpus files rely on that mechanism.

    With the lockfile:

    * a concept already in the lockfile keeps its slug, always. Nothing about
      the rest of the corpus can move it.
    * a new concept takes ``slugify(label)``, or ``<base>__<id hash>`` if that
      is taken by anything else. If both are taken this raises rather than
      silently colliding.
    * slugs are unique **corpus-wide**, not per-directory. The directory comes
      from ``habitat_category``, which is heuristic and expected to improve
      (issue #11) — corpus-wide uniqueness means a record moving between
      categories can never collide at its destination.
    * the lockfile is rebuilt from the current concept set each run, so an
      entry whose concept disappeared upstream is dropped; it cannot rot.

    Renaming a record is therefore a deliberate edit to PATHS.tsv followed by a
    re-seed — an explicit, reviewable one-line diff instead of an invisible
    consequence of sort order.
    """
    lockfile = lockfile or {}
    assignments: dict[str, str] = {}
    taken: set[str] = set()

    ordered = sorted(concepts, key=lambda c: c.identifier)
    # Honour existing assignments first, so a pinned slug is never stolen by a
    # new concept that happens to sort earlier.
    for concept in ordered:
        slug = lockfile.get(concept.identifier)
        if slug is not None:
            assignments[concept.identifier] = slug
            taken.add(slug)

    for concept in ordered:
        if concept.identifier in assignments:
            continue
        base = slugify(concept.label)
        if base not in taken:
            slug = base
        else:
            suffix = hashlib.sha1(concept.identifier.encode()).hexdigest()[:8]
            slug = f"{base}__{suffix}"
            if slug in taken:
                raise SystemExit(
                    f"slug collision for {concept.identifier}: both {base!r} and "
                    f"{slug!r} are taken. Resolve by hand in {PATHS_LOCKFILE}."
                )
        assignments[concept.identifier] = slug
        taken.add(slug)

    paths = {
        concept.identifier: HABITATS_DIR
        / (concept.category or "OTHER").lower()
        / f"{assignments[concept.identifier]}.yaml"
        for concept in ordered
    }
    return paths, assignments


def find_stale_files(expected: set[Path]) -> list[Path]:
    """Record files on disk that the current assignment does not account for.

    A record whose `habitat_category` changed moves to a different directory,
    and the old file is left behind — two files claiming one identifier, which
    `tests/test_corpus_integrity.py::test_identifiers_are_unique` would fail on.
    Reported always, deleted only with --prune.
    """
    return sorted(p for p in HABITATS_DIR.rglob("*.yaml") if p not in expected)


def _seed_timestamp() -> str:
    """When the data this corpus is built from was extracted.

    Taken from data/raw/MANIFEST.yaml rather than now(): the corpus must be
    byte-reproducible, so a wall-clock stamp would make every re-seed a
    3187-file diff. A frozen literal achieved that too, but lied — a re-seed in
    six months would assert the corpus was seeded on a date it was not (#3).
    The manifest's extracted_at is the honest answer to "when is this data
    from", and it changes only when the data does.
    """
    manifest = RAW_DIR / "MANIFEST.yaml"
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if line.startswith("extracted_at:"):
                return line.split(":", 1)[1].strip().strip("'\"")
    return "1970-01-01T00:00:00Z"


SEED_TIMESTAMP = _seed_timestamp()


def break_parent_cycles(concepts: list[Concept], ontology: OntologyIndex) -> int:
    """Remove the minimum of non-ontology parent edges needed to make
    `parent_habitats` acyclic. Returns how many were dropped.

    `parent_habitats` is fed from three places that cannot see each other: the
    grounding ontology's own subclass edges, the GOLD parent-path link, and a
    curator's nearest-broader term. The first is a subsumption hierarchy and is
    acyclic by construction. The GOLD link is not — it expresses *containment
    in a classification*, which does not always run the same direction as
    subsumption, and once enough concepts are grounded the two orderings meet
    and close a loop:

        fresh water -> liquid water   (ENVO subclass)
        liquid water -> canal         (GOLD path link, unsound as subsumption)
        canal -> watercourse          (ENVO subclass)
        watercourse -> lotic water body (ENVO subclass)
        lotic water body -> fresh water (GOLD path link)

    A cycle hangs any consumer that walks the hierarchy, so one edge has to go.
    The ontology's edges are authoritative and are never dropped; the GOLD and
    curated ones are heuristics, so a cycle is broken by removing the first
    non-ontology edge on it. Iteration order is sorted, so the choice is
    deterministic and a re-seed drops the same edge.
    """
    known = {c.identifier: c for c in concepts}
    dropped = 0

    def find_cycle() -> list[str] | None:
        """Iterative DFS returning one cycle as a node path, or None.

        Iterative rather than recursive on purpose: raising the interpreter's
        recursion limit to cover a hypothetical deep graph would also disarm it
        for everything else in the process, turning a genuine runaway into a C
        stack overflow instead of a catchable RecursionError. The observed
        parent-chain depth is 12, so there is nothing to cover anyway (#24).
        """
        WHITE, GREY, BLACK = 0, 1, 2
        color = dict.fromkeys(known, WHITE)

        for root in sorted(known):
            if color[root] != WHITE:
                continue
            # Each frame is (node, iterator over its parents); `path` mirrors
            # the frames so a discovered cycle can be reported in full.
            stack: list[tuple[str, object]] = [(root, iter(sorted(known[root].parents)))]
            color[root] = GREY
            path = [root]
            while stack:
                node, parents = stack[-1]
                advanced = False
                for parent in parents:  # type: ignore[union-attr]
                    if parent not in known:
                        continue
                    if color[parent] == GREY:
                        return path[path.index(parent):] + [parent]
                    if color[parent] == WHITE:
                        color[parent] = GREY
                        stack.append((parent, iter(sorted(known[parent].parents))))
                        path.append(parent)
                        advanced = True
                        break
                if not advanced:
                    color[node] = BLACK
                    stack.pop()
                    path.pop()
        return None

    while (cycle := find_cycle()) is not None:
        # The cycle is path + [node, parent] where parent reappears earlier;
        # every consecutive pair in it is a real edge.
        # Consecutive pairs along the cycle; cycle[1:] is deliberately one
        # shorter, so this is not a strict zip.
        edges = [(cycle[i], cycle[i + 1]) for i in range(len(cycle) - 1)]
        target = next(
            (
                (child, parent)
                for child, parent in edges
                if parent not in ontology.direct_parents(child)
            ),
            None,
        )
        if target is None:
            # Would mean the ontology's own hierarchy is cyclic. Refuse rather
            # than silently mangling it.
            raise SystemExit(f"cycle consists only of ontology edges: {' -> '.join(cycle)}")
        known[target[0]].parents.discard(target[1])
        dropped += 1
    return dropped


@dataclass
class Corpus:
    """The harmonized concept set plus the counters describing how it was built.

    Split out of ``main`` so ``scripts/verify_corpus.py`` can run exactly the
    same pipeline and compare its output to what is committed. A verifier that
    reimplemented any of this would drift from the seeder and stop testing what
    it claims to.
    """

    ontology: OntologyIndex
    concepts: list[Concept]
    routes: Counter
    stats: Counter
    source_concept_total: int
    source_counts: dict[str, int]


def build_corpus(
    causal_graphs_root: Path = CURATED_CAUSAL_GRAPHS_DIR,
    curated_habitats_path: Path = CURATED_HABITATS_PATH,
) -> Corpus:
    """Read data/raw/ and harmonize it into the full concept set."""
    ontology = OntologyIndex(read_tsv("ontology_terms.tsv"), read_tsv("ontology_subclass_edges.tsv"))
    mapping: dict[str, dict[str, str]] = {}
    for row in read_tsv("isolation_source_groundings.tsv"):
        for key in (norm_label(row["subject_label"]), norm_label(row["subject_label_normalized"])):
            if key:
                mapping.setdefault(key, row)

    store = ConceptStore(ontology)
    routes: Counter = Counter()
    stats: Counter = Counter()

    gold_rows = read_tsv("gold_ecosystem_paths.tsv")
    bacdive_rows = read_tsv("bacdive_isolation_sources.tsv")
    prego_rows = read_tsv("prego_habitats.tsv")
    prego_taxa = read_tsv("prego_habitat_taxa.tsv")
    madin_rows = read_tsv("madin_habitats.tsv")
    madin_taxa = read_tsv("madin_habitat_taxa.tsv")
    parameter_rows = read_tsv("environment_parameters.tsv")

    # Curator decisions are validated before any of them is applied, so a
    # single unverifiable target fails the whole seed rather than silently
    # grounding 3298 records correctly and one to a term that does not exist.
    decisions = load_decisions(DECISIONS_PATH)
    external_xrefs = load_external_xrefs(EXTERNAL_XREFS_PATH)
    validate_decisions(
        decisions,
        {term_id: term["label"] for term_id, term in ontology.terms.items()},
        path=DECISIONS_PATH,
        label_only={
            term_id for term_id, term in ontology.terms.items()
            if str(term.get("label_only", "")).upper() == "TRUE"
        },
        external_xref_labels={
            term_id: xref.label for term_id, xref in external_xrefs.items()
        },
    )
    stats["curation_decisions_loaded"] = len(decisions)
    stats["curation_external_xrefs_loaded"] = len(external_xrefs)
    # Resolved once, before any ingest runs, so every SAME_AS row sees the same
    # end-of-chain target regardless of which source is ingested first.
    _SAME_AS_TARGETS.clear()
    _SAME_AS_TARGETS.update(resolve_same_as(decisions))
    stats["curation_same_as_merges"] = len(_SAME_AS_TARGETS)

    parent_exclusions = load_gold_parent_exclusions(GOLD_PARENT_EXCLUSIONS_PATH)
    ingest_gold(store, gold_rows, mapping, routes, decisions, stats, parent_exclusions)
    stats["curation_gold_parent_exclusions_loaded"] = len(parent_exclusions)
    ingest_bacdive(store, bacdive_rows, mapping, routes, decisions,
                   taxa_rows=read_tsv("bacdive_source_taxa.tsv"), stats=stats)
    ingest_prego(store, prego_rows, prego_taxa, routes, decisions)
    ingest_madin(store, madin_rows, madin_taxa, routes, decisions, stats=stats)
    ingest_parameters(store, parameter_rows, stats, decisions)

    curated_habitats = load_curated_habitats(curated_habitats_path)
    schema_prefixes = set(
        yaml.safe_load(DEFAULT_SCHEMA_PATH.read_text(encoding="utf-8")).get("prefixes") or {}
    )
    validate_curated_habitats(
        curated_habitats,
        {term_id: term["label"] for term_id, term in ontology.terms.items()},
        path=curated_habitats_path,
        label_only={
            term_id for term_id, term in ontology.terms.items()
            if str(term.get("label_only", "")).upper() == "TRUE"
        },
        ontology_synonyms={
            term_id: set(ontology.synonyms(term_id)) for term_id in ontology.terms
        },
        schema_prefixes=schema_prefixes,
    )
    ingest_curated_habitats(store, curated_habitats, routes, stats)
    stats["curated_habitats_loaded"] = len(curated_habitats)

    definitions = load_curated_definitions(CURATED_DEFINITIONS_PATH)
    source_label_exclusions = load_definition_source_label_exclusions(
        DEFINITION_SOURCE_LABEL_EXCLUSIONS_PATH
    )
    apply_curated_definitions(store, definitions, source_label_exclusions)
    stats["curated_definitions_loaded"] = len(definitions)
    stats["curated_definition_source_label_exclusions_loaded"] = len(source_label_exclusions)

    annotation_corrections = load_record_annotation_corrections(RECORD_ANNOTATION_CORRECTIONS_PATH)
    apply_record_annotation_corrections(store.concepts, annotation_corrections)
    stats["record_annotation_corrections_loaded"] = len(annotation_corrections)

    causal_graph_curations = load_causal_graph_curations(causal_graphs_root)
    validate_causal_graph_curations(
        causal_graph_curations,
        store.concepts,
        path=causal_graphs_root,
    )
    apply_causal_graph_curations(store.concepts, causal_graph_curations)
    stats["curated_causal_graphs_loaded"] = sum(
        len(curation.causal_graphs) for curation in causal_graph_curations.values()
    )

    addressable = (
        {mint("GOLD", row["canonical_path"]) for row in gold_rows}
        | {mint("BACDIVE", row["bacdive_id"]) for row in bacdive_rows}
        | {mint("PREGO", row["prego_id"]) for row in prego_rows}
        | {_madin_key(row["madin_id"]) for row in madin_rows}
        | {mint("ENVIRONMENTS_TABLE", row["env_type"]) for row in parameter_rows}
    )
    unused = sorted(set(decisions) - addressable)
    if unused:
        # A decision that matches no source concept is dead weight: the concept
        # it names vanished upstream, or its identifier was mistyped. Either way
        # the curator's intent is not being honoured and they should know.
        print(
            f"WARNING: {len(unused)} curation decision(s) matched no source concept "
            f"(upstream change, or a typo'd identifier): {unused[:5]}",
            file=sys.stderr,
        )
    stats["curation_decisions_unmatched"] = len(unused)

    concepts = list(store.concepts.values())
    for concept in concepts:
        if concept.category is None:
            concept.category = infer_category(concept.identifier, ontology)

    stats["parent_edges_dropped_to_break_cycles"] = break_parent_cycles(concepts, ontology)

    counts = {"GOLD": len(gold_rows), "BacDive": len(bacdive_rows), "PREGO": len(prego_rows)}
    return Corpus(
        ontology=ontology,
        concepts=concepts,
        routes=routes,
        stats=stats,
        source_concept_total=sum(counts.values()),
        source_counts=counts,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--apply", action="store_true", help="Write files (default is a dry-run report).")
    parser.add_argument("--force", action="store_true", help="Overwrite records that already exist.")
    parser.add_argument(
        "--prune",
        action="store_true",
        help="Delete record files the current assignment does not account for "
        "(a record whose category changed leaves its old file behind). Ignored "
        "on --only/--limit runs, whose path set is not authoritative.",
    )
    parser.add_argument(
        "--only",
        nargs="*",
        metavar="IDENTIFIER",
        help="Seed only these identifiers. Use for the one-record canary before a bulk run.",
    )
    parser.add_argument("--limit", type=int, help="Seed at most N records (after sorting by identifier).")
    args = parser.parse_args(argv)

    corpus = build_corpus()
    concepts = corpus.concepts
    routes, stats = corpus.routes, corpus.stats

    source_concept_total = corpus.source_concept_total
    print("=== harmonization ===")
    breakdown = ", ".join(f"{name} {count}" for name, count in corpus.source_counts.items())
    print(f"  source concepts in:    {source_concept_total} ({breakdown})")
    print(f"  habitat records out:   {len(concepts)}")
    print(f"  merged away:           {source_concept_total - len(concepts)}")

    print("\n=== grounding route ===")
    for route, count in routes.most_common():
        print(f"  {route:34s} {count:6d}")

    print("\n=== grounding status ===")
    for status, count in Counter(c.grounding_status for c in concepts).most_common():
        print(f"  {status:16s} {count:6d}")

    print("\n=== category ===")
    for category, count in Counter(c.category for c in concepts).most_common():
        print(f"  {category:18s} {count:6d}")

    corroboration = Counter(len({a["source"] for a in c.attestations}) for c in concepts)
    print("\n=== sources per record ===")
    for n, count in sorted(corroboration.items()):
        print(f"  {n} source(s)        {count:6d}")

    if stats:
        print("\n=== parameter attachment ===")
        for key, value in sorted(stats.items()):
            print(f"  {key:42s} {value:6d}")

    selected = concepts
    if args.only:
        wanted = set(args.only)
        selected = [c for c in concepts if c.identifier in wanted]
        missing = wanted - {c.identifier for c in selected}
        if missing:
            print(f"\nERROR: --only identifiers not found: {', '.join(sorted(missing))}", file=sys.stderr)
            return 2
    if args.limit:
        selected = sorted(selected, key=lambda c: c.identifier)[: args.limit]

    lockfile = load_lockfile()
    paths, assignments = assign_paths(concepts, lockfile)

    # A full run covers every concept, so its path set is authoritative; a
    # --only/--limit run's is not, and must never drive a prune.
    full_run = not args.only and not args.limit
    inherited = sum(1 for i in assignments if i in lockfile)
    minted = len(assignments) - inherited
    dropped = sorted(set(lockfile) - set(assignments))
    stale = find_stale_files(set(paths.values())) if HABITATS_DIR.exists() else []

    print("\n=== filename assignment ===")
    print(f"  pinned by {PATHS_LOCKFILE.relative_to(REPO_ROOT)}: {inherited}")
    print(f"  newly minted:                    {minted}")
    if dropped:
        print(f"  lockfile entries dropped (concept gone upstream): {len(dropped)}")
        for identifier in dropped[:5]:
            print(f"    {identifier} ({lockfile[identifier]})")
    if stale:
        label = "stale files (record moved category, or concept gone)"
        print(f"  {label}: {len(stale)}")
        for path in stale[:5]:
            print(f"    {path.relative_to(REPO_ROOT)}")
        if not full_run:
            print("    (partial run — not pruning; re-run a full seed to reconcile)")
        elif not args.prune:
            print("    (pass --prune to delete them)")

    if not args.apply:
        print(f"\n--dry-run: would write {len(selected)} record(s) under {HABITATS_DIR}")
        for concept in sorted(selected, key=lambda c: c.identifier)[:5]:
            print(f"  {concept.identifier:32s} -> {paths[concept.identifier].relative_to(REPO_ROOT)}")
        if len(selected) > 5:
            print(f"  ... and {len(selected) - 5} more")
        print("\nRun with --apply to write. Seed one record first: --apply --only <IDENTIFIER>")
        return 0

    written = skipped = failed = 0
    for concept in sorted(selected, key=lambda c: c.identifier):
        path = paths[concept.identifier]
        if path.exists() and not args.force:
            skipped += 1
            continue
        doc = build_document(concept)
        try:
            write_validated_habitat(doc, path)
        except ValidationFailedError as exc:
            failed += 1
            print(f"\nFAILED {concept.identifier} -> {path}", file=sys.stderr)
            print(exc.summary(), file=sys.stderr)
            if failed >= 5:
                print("\naborting after 5 validation failures", file=sys.stderr)
                return 1
            continue
        written += 1

    # Written after the records, so a run that aborts on validation failures
    # does not leave a lockfile promising files that were never created.
    #
    # Only on a full run. assign_paths() covers every concept regardless of
    # --only/--limit (that is what keeps assignments selection-independent), so
    # a partial run would persist thousands of entries beside a handful of files and
    # strand the rest as orphans. A partial run needs no persistence anyway:
    # the same concept set recomputes the same assignments.
    if full_run:
        write_lockfile(assignments)
        print(f"wrote {PATHS_LOCKFILE.relative_to(REPO_ROOT)} ({len(assignments)} assignments)")
    else:
        print(f"partial run — {PATHS_LOCKFILE.relative_to(REPO_ROOT)} left unchanged")

    pruned = 0
    if stale and full_run and args.prune:
        for path in stale:
            path.unlink()
            pruned += 1
        for directory in sorted(HABITATS_DIR.rglob("*"), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
        print(f"pruned {pruned} stale record file(s)")

    print(
        f"\nwrote {written}, skipped {skipped} "
        f"(already present; --force to overwrite), failed {failed}"
    )
    if stale and not pruned:
        print(
            f"WARNING: {len(stale)} stale file(s) remain on disk. Until they are "
            "removed, more than one file may claim the same identifier.",
            file=sys.stderr,
        )
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
