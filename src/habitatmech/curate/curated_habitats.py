"""Curator-authored habitat records and pedological soil classifications.

Records in ``curation/curated_habitats.tsv`` let curators introduce or enrich
authoritative habitat records (such as WRB Reference Soil Groups, USDA Soil
Taxonomy Orders, and USDA Soil Texture Classes) that are missing from the
GOLD/BacDive/PREGO/Madin inventories, without hand-editing generated YAML.

Every row must carry a verified literature or authoritative standard citation
(DOI, PMID, or URL) and valid schema enum values. Records from distinct soil
classification systems stay separate and are linked via typed SKOS
``cross_mappings``.
"""

from __future__ import annotations

import csv
import datetime
import hashlib
import re
from collections.abc import Mapping, Set
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from habitatmech.labels import norm_label

__all__ = [
    "CuratedHabitat",
    "CuratedHabitatError",
    "SoilCrossMapping",
    "load_curated_habitats",
    "mint_curated_id",
    "validate_curated_habitats",
]

REQUIRED_COLUMNS = {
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
}

CURIE_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9._-]*:[A-Za-z0-9._-]+$")
MINTED_CURATOR_PATTERN = re.compile(r"^habitatmech:CURATOR\.[0-9a-f]{10}$")
REFERENCE_PATTERN = re.compile(r"^(DOI:10\.\S+|PMID:[0-9]+|https?://\S+)$")

VALID_CATEGORIES = frozenset({
    "TERRESTRIAL",
    "AQUATIC",
    "AIR",
    "HOST_ASSOCIATED",
    "ENGINEERED",
    "FOOD",
    "CLINICAL",
    "OTHER",
})

VALID_GROUNDING_STATUSES = frozenset({"EXACT", "UNGROUNDED"})

VALID_SYSTEM_RANKS: dict[str, frozenset[str]] = {
    "WRB_2022": frozenset({"REFERENCE_SOIL_GROUP"}),
    "USDA_SOIL_TAXONOMY_13TH": frozenset({"ORDER"}),
    "USDA_TEXTURE": frozenset({"TEXTURE_CLASS"}),
}

VALID_MAPPING_PREDICATES = frozenset({
    "skos:exactMatch",
    "skos:closeMatch",
    "skos:broadMatch",
    "skos:narrowMatch",
    "skos:relatedMatch",
})

VALID_EVIDENCE_SOURCES = frozenset({
    "FIELD_STUDY",
    "MESOCOSM",
    "LABORATORY",
    "IN_VITRO",
    "IN_VIVO",
    "COMPUTATIONAL",
    "META_ANALYSIS",
    "REVIEW",
    "REMOTE_SENSING",
    "LONG_TERM_MONITORING",
    "EXPERT_OPINION",
    "DATABASE",
    "OTHER",
})


class CuratedHabitatError(SystemExit):
    """A malformed or unverifiable row in curation/curated_habitats.tsv."""


def mint_curated_id(classification_system: str, classification_code: str) -> str:
    """Deterministic minted identifier for a curated habitat lacking an ontology term.

    Matches ``habitatmech.seed.mint("CURATOR", f"{classification_system}:{classification_code}")``.
    """
    key = f"{classification_system}:{classification_code}"
    digest = hashlib.sha1(f"CURATOR:{key}".encode()).hexdigest()[:10]
    return f"habitatmech:CURATOR.{digest}"


@dataclass(frozen=True)
class SoilCrossMapping:
    predicate: str
    target_id: str
    target_label: str
    target_system: str
    reference: str
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "target_id": self.target_id,
            "target_label": self.target_label,
            "target_system": self.target_system,
            "predicate": self.predicate,
            "reference": self.reference,
        }
        if self.notes:
            out["notes"] = self.notes
        return out


@dataclass(frozen=True)
class CuratedHabitat:
    identifier: str
    label: str
    habitat_category: str
    grounding_status: str
    parent_habitats: tuple[str, ...]
    exact_synonyms: tuple[str, ...]
    definition: str
    definition_source: str
    classification_system: str
    classification_code: str
    taxonomic_rank: str
    diagnostic_features: tuple[str, ...]
    cross_mappings: tuple[SoilCrossMapping, ...]
    reference: str
    evidence_source: str
    evidence_notes: str
    secondary_reference: str
    secondary_evidence_source: str
    secondary_evidence_notes: str
    curator: str
    date: str
    notes: str

    def to_soil_classification_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "classification_system": self.classification_system,
            "classification_code": self.classification_code,
            "taxonomic_rank": self.taxonomic_rank,
        }
        if self.diagnostic_features:
            out["diagnostic_features"] = list(self.diagnostic_features)
        if self.cross_mappings:
            out["cross_mappings"] = [
                mapping.to_dict()
                for mapping in sorted(
                    self.cross_mappings,
                    key=lambda m: (m.target_system, m.predicate, m.target_id),
                )
            ]
        return out

    def to_evidence_items(self) -> list[dict[str, Any]]:
        items: list[dict[str, Any]] = [
            {
                "supports": "SUPPORT",
                "evidence_source": self.evidence_source,
                "reference": self.reference,
                "notes": self.evidence_notes,
            }
        ]
        if self.secondary_reference:
            items.append(
                {
                    "supports": "SUPPORT",
                    "evidence_source": self.secondary_evidence_source,
                    "reference": self.secondary_reference,
                    "notes": self.secondary_evidence_notes,
                }
            )
        return items


def _split_pipe(raw: str) -> tuple[str, ...]:
    return tuple(item.strip() for item in (raw or "").split("|") if item.strip())


def _parse_cross_mappings(raw: str, prefix: str) -> tuple[SoilCrossMapping, ...]:
    text = (raw or "").strip()
    if not text:
        return ()
    out: list[SoilCrossMapping] = []
    seen_targets: set[tuple[str, str]] = set()
    for idx, entry in enumerate(text.split(";;"), start=1):
        entry = entry.strip()
        if not entry:
            continue
        parts = [p.strip() for p in entry.split("|")]
        if len(parts) != 6:
            raise CuratedHabitatError(
                f"{prefix}: cross_mappings entry #{idx} must have 6 '|'-separated fields "
                "(predicate|target_id|target_label|target_system|reference|notes), "
                f"got {len(parts)}: {entry!r}"
            )
        predicate, target_id, target_label, target_system, reference, notes = parts
        problems = []
        if predicate not in VALID_MAPPING_PREDICATES:
            problems.append(
                f"predicate {predicate!r} not in {sorted(VALID_MAPPING_PREDICATES)}"
            )
        if not CURIE_PATTERN.match(target_id):
            problems.append(f"target_id {target_id!r} is not a valid CURIE")
        if not target_label:
            problems.append("target_label is required")
        if not target_system:
            problems.append("target_system is required")
        if not REFERENCE_PATTERN.match(reference):
            problems.append(
                f"reference {reference!r} must be a DOI:, PMID:, or http(s):// URL"
            )
        pair = (predicate, target_id)
        if pair in seen_targets:
            problems.append(f"duplicate cross-mapping ({predicate}, {target_id})")
        seen_targets.add(pair)
        if problems:
            raise CuratedHabitatError(
                f"{prefix}: cross_mappings entry #{idx}: " + "; ".join(problems)
            )
        out.append(
            SoilCrossMapping(
                predicate=predicate,
                target_id=target_id,
                target_label=target_label,
                target_system=target_system,
                reference=reference,
                notes=notes,
            )
        )
    return tuple(out)


def load_curated_habitats(path: Path) -> dict[str, CuratedHabitat]:
    """Load curation/curated_habitats.tsv, rejecting incomplete or malformed rows."""
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise CuratedHabitatError(f"{path}: missing columns {sorted(missing)}")

        rows: dict[str, CuratedHabitat] = {}
        seen_codes: dict[tuple[str, str], tuple[str, int]] = {}
        seen_labels: dict[str, tuple[str, int]] = {}

        for line_no, raw in enumerate(reader, start=2):
            identifier = (raw.get("identifier") or "").strip()
            if not identifier or identifier.startswith("#"):
                continue
            prefix = f"{path}:{line_no} ({identifier})"
            if identifier in rows:
                raise CuratedHabitatError(f"{prefix}: duplicate identifier")

            label = (raw.get("label") or "").strip()
            habitat_category = (raw.get("habitat_category") or "").strip().upper()
            grounding_status = (raw.get("grounding_status") or "").strip().upper()
            parent_habitats = _split_pipe(raw.get("parent_habitats") or "")
            exact_synonyms = _split_pipe(raw.get("exact_synonyms") or "")
            definition = (raw.get("definition") or "").strip()
            definition_source = (raw.get("definition_source") or "").strip()
            classification_system = (raw.get("classification_system") or "").strip().upper()
            classification_code = (raw.get("classification_code") or "").strip()
            taxonomic_rank = (raw.get("taxonomic_rank") or "").strip().upper()
            diagnostic_features = _split_pipe(raw.get("diagnostic_features") or "")
            cross_mappings = _parse_cross_mappings(raw.get("cross_mappings") or "", prefix)
            reference = (raw.get("reference") or "").strip()
            evidence_source = (raw.get("evidence_source") or "").strip().upper()
            evidence_notes = (raw.get("evidence_notes") or "").strip()
            secondary_reference = (raw.get("secondary_reference") or "").strip()
            secondary_evidence_source = (
                raw.get("secondary_evidence_source") or ""
            ).strip().upper()
            secondary_evidence_notes = (raw.get("secondary_evidence_notes") or "").strip()
            curator = (raw.get("curator") or "").strip()
            date = (raw.get("date") or "").strip()
            notes = (raw.get("notes") or "").strip()

            problems: list[str] = []
            if not CURIE_PATTERN.match(identifier):
                problems.append(f"identifier {identifier!r} is not a valid CURIE")
            if not label:
                problems.append("label is required")
            if habitat_category not in VALID_CATEGORIES:
                problems.append(
                    f"habitat_category {habitat_category!r} not in {sorted(VALID_CATEGORIES)}"
                )
            if grounding_status not in VALID_GROUNDING_STATUSES:
                problems.append(
                    f"grounding_status {grounding_status!r} not in "
                    f"{sorted(VALID_GROUNDING_STATUSES)}"
                )
            if classification_system not in VALID_SYSTEM_RANKS:
                problems.append(
                    f"classification_system {classification_system!r} not in "
                    f"{sorted(VALID_SYSTEM_RANKS)}"
                )
            elif taxonomic_rank not in VALID_SYSTEM_RANKS[classification_system]:
                problems.append(
                    f"taxonomic_rank {taxonomic_rank!r} is invalid for "
                    f"{classification_system} (expected {sorted(VALID_SYSTEM_RANKS[classification_system])})"
                )
            if not classification_code:
                problems.append("classification_code is required")
            if not diagnostic_features:
                problems.append("diagnostic_features must list at least one feature")

            if identifier.startswith("habitatmech:"):
                if not MINTED_CURATOR_PATTERN.match(identifier):
                    problems.append(
                        f"minted identifier {identifier!r} must match {MINTED_CURATOR_PATTERN.pattern}"
                    )
                elif classification_system and classification_code:
                    expected_id = mint_curated_id(classification_system, classification_code)
                    if identifier != expected_id:
                        problems.append(
                            f"minted identifier {identifier!r} does not match deterministic "
                            f"hash {expected_id!r} for {classification_system}:{classification_code}"
                        )
                if grounding_status != "UNGROUNDED":
                    problems.append("minted curated habitats must have grounding_status UNGROUNDED")
                if not definition or not definition.endswith("."):
                    problems.append("minted curated habitats require a definition ending in '.'")
                if not parent_habitats:
                    problems.append("minted curated habitats require at least one parent_habitats entry")
            else:
                if grounding_status != "EXACT":
                    problems.append("ontology-grounded curated habitats must have grounding_status EXACT")
                if definition and not definition.endswith("."):
                    problems.append("definition must end in '.' when supplied")

            for parent in parent_habitats:
                if not CURIE_PATTERN.match(parent):
                    problems.append(f"parent {parent!r} is not a valid CURIE")
                elif parent == identifier:
                    problems.append("record cannot list itself in parent_habitats")

            for mapping in cross_mappings:
                if mapping.target_id == identifier:
                    problems.append(f"cross_mapping cannot point to self ({identifier})")

            if not reference or not REFERENCE_PATTERN.match(reference):
                problems.append(
                    f"reference {reference!r} is required and must be DOI:, PMID:, or http(s):// URL"
                )
            if evidence_source not in VALID_EVIDENCE_SOURCES:
                problems.append(
                    f"evidence_source {evidence_source!r} not in {sorted(VALID_EVIDENCE_SOURCES)}"
                )
            if not evidence_notes:
                problems.append("evidence_notes is required")

            if secondary_reference:
                if not REFERENCE_PATTERN.match(secondary_reference):
                    problems.append(
                        f"secondary_reference {secondary_reference!r} must be DOI:, PMID:, or http(s):// URL"
                    )
                if secondary_evidence_source not in VALID_EVIDENCE_SOURCES:
                    problems.append(
                        f"secondary_evidence_source {secondary_evidence_source!r} is required when "
                        "secondary_reference is set"
                    )
                if not secondary_evidence_notes:
                    problems.append(
                        "secondary_evidence_notes is required when secondary_reference is set"
                    )
            elif secondary_evidence_source or secondary_evidence_notes:
                problems.append(
                    "secondary_evidence_source/notes supplied without secondary_reference"
                )

            if not curator:
                problems.append("curator is required")
            try:
                datetime.date.fromisoformat(date)
            except ValueError:
                problems.append(f"date {date!r} is not YYYY-MM-DD")
            if not notes:
                problems.append("notes are required")

            code_key = (classification_system, classification_code)
            if classification_system and classification_code:
                if code_key in seen_codes:
                    prev_id, prev_line = seen_codes[code_key]
                    problems.append(
                        f"duplicate classification code {code_key!r} "
                        f"(already on line {prev_line} for {prev_id})"
                    )
                else:
                    seen_codes[code_key] = (identifier, line_no)

            norm = norm_label(label)
            if norm:
                if norm in seen_labels:
                    prev_id, prev_line = seen_labels[norm]
                    problems.append(
                        f"duplicate label {label!r} (already on line {prev_line} for {prev_id})"
                    )
                else:
                    seen_labels[norm] = (identifier, line_no)

            if problems:
                raise CuratedHabitatError(f"{prefix}: " + "; ".join(problems))

            rows[identifier] = CuratedHabitat(
                identifier=identifier,
                label=label,
                habitat_category=habitat_category,
                grounding_status=grounding_status,
                parent_habitats=parent_habitats,
                exact_synonyms=exact_synonyms,
                definition=definition,
                definition_source=definition_source,
                classification_system=classification_system,
                classification_code=classification_code,
                taxonomic_rank=taxonomic_rank,
                diagnostic_features=diagnostic_features,
                cross_mappings=cross_mappings,
                reference=reference,
                evidence_source=evidence_source,
                evidence_notes=evidence_notes,
                secondary_reference=secondary_reference,
                secondary_evidence_source=secondary_evidence_source,
                secondary_evidence_notes=secondary_evidence_notes,
                curator=curator,
                date=date,
                notes=notes,
            )

    return rows


def validate_curated_habitats(
    curated: Mapping[str, CuratedHabitat],
    ontology_labels: Mapping[str, str],
    *,
    path: Path,
    label_only: Set[str] = frozenset(),
    ontology_synonyms: Mapping[str, Set[str]] | None = None,
    schema_prefixes: Set[str] | None = None,
) -> None:
    """Verify every curated habitat against the vendored ontology slice and cross-references."""
    problems: list[str] = []
    ontology_synonyms = ontology_synonyms or {}

    for identifier, row in curated.items():
        prefix = f"{path.name}: {identifier}"
        if not identifier.startswith("habitatmech:"):
            actual = ontology_labels.get(identifier)
            if actual is None:
                problems.append(f"{prefix}: term is absent from the vendored ontology slice")
            elif identifier in label_only:
                problems.append(
                    f"{prefix}: term is marked label_only in the vendored slice "
                    "and cannot be a record identity"
                )
            elif actual.casefold() != row.label.casefold():
                problems.append(
                    f"{prefix}: label says {row.label!r} but ontology label is {actual!r}"
                )

        for parent in row.parent_habitats:
            if parent.startswith("habitatmech:"):
                if parent not in curated:
                    problems.append(f"{prefix}: minted parent {parent} is not in {path.name}")
            elif parent not in ontology_labels:
                problems.append(f"{prefix}: parent {parent} is absent from the vendored ontology slice")

        for mapping in row.cross_mappings:
            target_prefix = mapping.target_id.split(":", 1)[0]
            if schema_prefixes is not None and target_prefix not in schema_prefixes:
                problems.append(
                    f"{prefix}: cross_mapping target prefix {target_prefix!r} is undeclared in schema"
                )
            if mapping.target_id.startswith("habitatmech:CURATOR."):
                target_row = curated.get(mapping.target_id)
                if target_row is None:
                    problems.append(
                        f"{prefix}: cross_mapping target {mapping.target_id} does not exist in {path.name}"
                    )
                elif target_row.label.casefold() != mapping.target_label.casefold():
                    problems.append(
                        f"{prefix}: cross_mapping target_label {mapping.target_label!r} disagrees "
                        f"with {mapping.target_id} label {target_row.label!r}"
                    )
            elif mapping.target_id in ontology_labels:
                actual_target = ontology_labels[mapping.target_id]
                accepted = {actual_target.casefold()} | {
                    s.casefold() for s in ontology_synonyms.get(mapping.target_id, ())
                }
                if mapping.target_label.casefold() not in accepted:
                    problems.append(
                        f"{prefix}: cross_mapping target_label {mapping.target_label!r} disagrees "
                        f"with ontology label {actual_target!r} for {mapping.target_id}"
                    )

    if problems:
        raise CuratedHabitatError(
            "curated habitats cannot be applied:\n  " + "\n  ".join(problems)
        )
