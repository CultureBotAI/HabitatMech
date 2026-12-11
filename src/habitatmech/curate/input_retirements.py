"""Explicit, hash-bound retirement of superseded GOLD curation inputs.

The original row stays in its authoritative table. A retirement does not turn
off validation generally: it pins that exact row and must match the current
GOLD resolution before the generated corpus can be accepted.
"""

from __future__ import annotations

import csv
import datetime
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path


class InputRetirementError(SystemExit):
    """A retirement is stale, incomplete, unmatched, or inconsistent."""


TABLES = {
    "gold_parent_exclusions.tsv",
    "term_requests.tsv",
    "definition_source_label_exclusions.tsv",
}
CURIE = re.compile(r"[A-Za-z][A-Za-z0-9._-]*:[A-Za-z0-9._-]+")


def row_sha256(row: dict[str, str]) -> str:
    """Hash exact parsed column names and values, independent of column order."""
    if any(not isinstance(k, str) or not isinstance(v, str) for k, v in row.items()):
        raise InputRetirementError("retired row has incomplete or extra fields")
    raw = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class InputRetirement:
    retirement_id: str
    input_table: str
    identifier: str
    row_sha256: str
    replacement_identifier: str
    expected_parent_id: str
    curator: str
    date: str
    evidence: str
    notes: str


class InputRetirements:
    """One explicit projection's retirement inputs and matched original rows."""

    def __init__(self, entries: list[InputRetirement]):
        self.entries = entries
        self.by_key = {(x.input_table, x.identifier): x for x in entries}
        if len(self.by_key) != len(entries):
            raise InputRetirementError("duplicate retired input row")
        if len({x.retirement_id for x in entries}) != len(entries):
            raise InputRetirementError("duplicate retirement_id")
        self.matched: dict[tuple[str, str], dict[str, str]] = {}

    def skips(self, table: str, row: dict[str, str]) -> bool:
        key = (table, row.get("identifier", ""))
        item = self.by_key.get(key)
        if item is None:
            return False
        if key in self.matched:
            raise InputRetirementError(f"{item.retirement_id}: original row occurs twice")
        if row_sha256(row) != item.row_sha256:
            raise InputRetirementError(f"{item.retirement_id}: original row hash changed")
        self.matched[key] = dict(row)
        return True

    def filter_loaded(self, table: str, path: Path, loaded: dict) -> dict:
        """Retire application only after the native loader validates original rows.

        Original rows must remain structurally valid, including uniqueness.
        Callers retain the loaders' established one-path interface and can
        explicitly supply different retirement inputs for a private projection.
        """
        if not any(x.input_table == table for x in self.entries):
            return loaded
        result = dict(loaded)
        with path.open(newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                if self.skips(table, row):
                    identifier = row["identifier"]
                    if identifier not in result:
                        raise InputRetirementError(f"{identifier}: retired row absent from loader")
                    del result[identifier]
        missing = {key for key in self.by_key if key[0] == table} - set(self.matched)
        if missing:
            raise InputRetirementError(f"unmatched retirement rows: {sorted(missing)}")
        return result

    def validate_resolutions(self, *, gold_sources, gold_parent_paths, path_to_identifier, concepts,
                             ontology_labels, decisions) -> None:
        missing = set(self.by_key) - set(self.matched)
        if missing:
            raise InputRetirementError(f"unmatched retirement rows: {sorted(missing)}")
        for item in self.entries:
            prefix = item.retirement_id
            source = gold_sources.get(item.identifier)
            if source is None:
                raise InputRetirementError(f"{prefix}: missing GOLD source")
            child = path_to_identifier.get(source["canonical_path"])
            if child != item.replacement_identifier or child not in concepts:
                raise InputRetirementError(f"{prefix}: current replacement changed")
            original = self.matched[(item.input_table, item.identifier)]
            if item.input_table == "gold_parent_exclusions.tsv":
                # GOLD's populated hierarchy fields omit interior Unclassified
                # values that remain in the verbatim canonical source path.
                parent_path = gold_parent_paths.get(item.identifier)
                parent = path_to_identifier.get(parent_path)
                if (original.get("source_path") != source["canonical_path"]
                        or parent != item.expected_parent_id or parent == child
                        or parent not in concepts[child].parents):
                    raise InputRetirementError(f"{prefix}: restored parent contribution changed")
            else:
                decision = decisions.get(item.identifier)
                if (child not in ontology_labels or decision is None
                        or decision.decision != "GROUND"
                        or decision.grounding_status != "EXACT"
                        or decision.object_id != child or not decision.counts_as_reviewed):
                    raise InputRetirementError(f"{prefix}: requires reviewed exact canonical grounding")
                if item.input_table == "definition_source_label_exclusions.tsv":
                    paired = self.by_key.get(("term_requests.tsv", item.identifier))
                    definition = self.matched.get(("term_requests.tsv", item.identifier))
                    if (paired is None or definition is None
                            or paired.replacement_identifier != child
                            or original.get("source_label") != source["leaf_label"]
                            or original.get("requested_label") != definition.get("requested_label")):
                        raise InputRetirementError(f"{prefix}: missing or inconsistent retired definition")


def load_input_retirements(path: Path) -> InputRetirements:
    columns = list(InputRetirement.__dataclass_fields__)
    entries = []
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        if reader.fieldnames != columns:
            raise InputRetirementError(f"{path}: expected columns {columns}")
        for line_no, row in enumerate(reader, 2):
            prefix = f"{path}:{line_no}"
            required = set(columns) - {"expected_parent_id"}
            if None in row or any(not (row.get(k) or "").strip() for k in required):
                raise InputRetirementError(f"{prefix}: incomplete or extra fields")
            item = InputRetirement(**{k: (row[k] or "").strip() for k in columns})
            if (not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", item.retirement_id)
                    or item.input_table not in TABLES
                    or not re.fullmatch(r"habitatmech:GOLD\.[0-9a-f]{10}", item.identifier)
                    or not re.fullmatch(r"[0-9a-f]{64}", item.row_sha256)
                    or not CURIE.fullmatch(item.replacement_identifier)):
                raise InputRetirementError(f"{prefix}: invalid retirement identity or hash")
            if item.input_table == "gold_parent_exclusions.tsv":
                if not CURIE.fullmatch(item.expected_parent_id):
                    raise InputRetirementError(f"{prefix}: expected_parent_id is required")
            elif item.expected_parent_id:
                raise InputRetirementError(f"{prefix}: definition retirement cannot pin a parent")
            try:
                if datetime.date.fromisoformat(item.date).isoformat() != item.date:
                    raise ValueError
            except ValueError:
                raise InputRetirementError(f"{prefix}: date must be YYYY-MM-DD") from None
            if not item.evidence.startswith("https://") or len(item.notes) < 20:
                raise InputRetirementError(f"{prefix}: evidence URL and explanatory notes required")
            entries.append(item)
    return InputRetirements(entries)
