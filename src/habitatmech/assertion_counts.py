"""Upstream assertion counts, kept per source and unit (#2013).

`SourceAttestation.assertion_count` counts different things in different
sources: GOLD counts organisms, BacDive counts strains, and PREGO and Madin
count distinct taxa at different granularity. A record attested by 121 GOLD
organisms and 37 BacDive strains has not got "158 upstream assertions"; it has
two numbers that cannot be added. The term-request product, its coverage line
and the undefined-definition worklist used to sum them anyway.

This module is the one place those consumers get counts from, so they cannot
disagree about what a count means:

* **Grouped by (source, unit), never summed across groups.** The group is
  source-qualified, not just unit-qualified: PREGO and Madin share the TAXON
  unit, but the schema records that their taxa differ in granularity.
* **A missing count is not zero.** An attesting source with no recorded count
  is reported as having none recorded rather than as "0 assertions", because a
  zero would read as an observation that nothing was found.
* **A count without a unit is refused.** It is uninterpretable, and the corpus
  integrity tests already forbid it; failing here keeps a malformed record from
  reaching a public product as a number.

Worklist order
--------------
Ranking by volume needs a comparison, and counts in different units have none.
`worklist_sort_key` therefore compares counts **only within one group at a
time**, in the declared precedence `GROUP_PRECEDENCE`:

1. records with a GOLD organism count first, by that count, descending;
2. then records with no GOLD count but a BacDive strain count, by that count;
3. then Madin taxa, then PREGO taxa, then any undeclared group by name;
4. records with no recorded count at all last.

Ties within a group fall through to the next declared group, then the label
and identifier, so the order is total and the generated files are
byte-stable. The precedence is a declared order of *sections*, not a
magnitude: a GOLD-only record with one organism precedes a Madin-only record
with thousands of taxa because the two numbers are not comparable, not
because one is larger.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass

# The declared section order for worklists. GOLD is first because it supplies
# most records and the concept hierarchy; the rest follow the corpus's own
# source order. Changing this changes the committed term-request product and
# site order, which the byte checks will show.
GROUP_PRECEDENCE: tuple[tuple[str, str], ...] = (
    ("GOLD", "ORGANISM"),
    ("BACDIVE", "STRAIN"),
    ("MADIN", "TAXON"),
    ("PREGO", "TAXON"),
    # In AssertionUnitEnum but absent from the current corpus; declared so a
    # record carrying one sorts by the same rule rather than the fallback
    # (#2355). Placed last so declaring them changes no current order.
    ("GOLD", "STUDY"),
    ("GOLD", "BIOSAMPLE"),
)

NO_COUNT_TEXT = "no upstream assertion count recorded"


class UnitlessCountError(ValueError):
    """An assertion count with no unit: a number nobody can interpret."""


@dataclass(frozen=True)
class AssertionTotals:
    """Per-(source, unit) totals for one record or a pooled set of records.

    `counts` holds `(source, unit, count)` in precedence order. `uncounted`
    holds attesting sources for which no attestation recorded a count; they
    are kept so a missing count is said to be missing, not shown as zero.
    """

    counts: tuple[tuple[str, str, int], ...] = ()
    uncounted: tuple[str, ...] = ()

    def get(self, source: str, unit: str) -> int | None:
        for s, u, n in self.counts:
            if (s, u) == (source, unit):
                return n
        return None

    @property
    def has_counts(self) -> bool:
        return bool(self.counts)

    def text(self) -> str:
        """`GOLD 121 ORGANISM, BACDIVE 37 STRAIN` — never one summed number."""
        parts = [f"{s} {n} {u}" for s, u, n in self.counts]
        parts += [f"{s} no count recorded" for s in self.uncounted]
        return ", ".join(parts) or NO_COUNT_TEXT

    def __str__(self) -> str:
        return self.text()


def _ordered(groups: Mapping[tuple[str, str], int]) -> tuple[tuple[str, str, int], ...]:
    declared = [g for g in GROUP_PRECEDENCE if g in groups]
    extra = sorted(g for g in groups if g not in GROUP_PRECEDENCE)
    return tuple((s, u, groups[(s, u)]) for s, u in [*declared, *extra])


def assertion_totals(attestations: Iterable[Mapping] | None) -> AssertionTotals:
    """Totals for one record's `source_attestations`, per (source, unit)."""
    groups: dict[tuple[str, str], int] = {}
    attesting: list[str] = []
    for attestation in attestations or []:
        source = attestation.get("source") or ""
        if source and source not in attesting:
            attesting.append(source)
        count = attestation.get("assertion_count")
        if count is None:
            continue
        unit = attestation.get("assertion_unit")
        if not unit:
            raise UnitlessCountError(
                f"{source or '?'} attestation "
                f"{attestation.get('source_path') or attestation.get('source_label')!r} "
                f"has assertion_count {count} but no assertion_unit"
            )
        groups[(source, unit)] = groups.get((source, unit), 0) + int(count)
    counted = {s for s, _u in groups}
    return AssertionTotals(
        counts=_ordered(groups),
        uncounted=tuple(sorted(s for s in attesting if s not in counted)),
    )


def coverage_text(totals: Iterable[AssertionTotals]) -> str:
    """Coverage over many records, without hiding the ones with no count.

    Each (source, unit) total says how many records contribute to it, and
    each source says how many records attest it with no count recorded, so
    a missing count is never absorbed into another record's number (#2351):
    `GOLD 12 ORGANISM (5 records), BACDIVE 701 STRAIN (3 records),
    GOLD no count recorded (17 records)`.
    """
    items = list(totals)
    pooled = pool(items)

    def records(k: int) -> str:
        return f"{k} record{'' if k == 1 else 's'}"

    parts = [
        f"{s} {n} {u} ({records(sum(1 for t in items if t.get(s, u) is not None))})"
        for s, u, n in pooled.counts
    ]
    uncounted: dict[str, int] = {}
    for t in items:
        for s in t.uncounted:
            uncounted[s] = uncounted.get(s, 0) + 1
    parts += [f"{s} no count recorded ({records(k)})" for s, k in sorted(uncounted.items())]
    unattested = sum(1 for t in items if not t.counts and not t.uncounted)
    if unattested:
        parts.append(f"no attestation ({records(unattested)})")
    return ", ".join(parts) or NO_COUNT_TEXT


def pool(totals: Iterable[AssertionTotals]) -> AssertionTotals:
    """Combine several records' totals, adding only within the same group.

    For one concept's pooled evidence (an editor-note row). A source is
    reported as uncounted only if none of the pooled records recorded a count
    for it, so use `coverage_text` for coverage over many records (#2351).
    """
    groups: dict[tuple[str, str], int] = {}
    uncounted: set[str] = set()
    for t in totals:
        for s, u, n in t.counts:
            groups[(s, u)] = groups.get((s, u), 0) + n
        uncounted.update(t.uncounted)
    counted = {s for s, _u in groups}
    return AssertionTotals(
        counts=_ordered(groups),
        uncounted=tuple(sorted(uncounted - counted)),
    )


def worklist_sort_key(totals: AssertionTotals) -> tuple:
    """Sort key that never compares counts in different units.

    See the module docstring for the order. Present counts sort before absent
    ones within each declared group, larger first.
    """
    declared = tuple(
        (0, -n) if (n := totals.get(s, u)) is not None else (1, 0)
        for s, u in GROUP_PRECEDENCE
    )
    extra = tuple(
        (s, u, -n) for s, u, n in totals.counts if (s, u) not in GROUP_PRECEDENCE
    )
    # Records with no declared count but an undeclared one still come before
    # records with no count at all.
    return (*declared, (0, extra) if extra else (1, ()))


def sort_worklist(
    items: Iterable[tuple[AssertionTotals, str, str]],
) -> list[tuple[AssertionTotals, str, str]]:
    """Order `(totals, label, identifier)` worklist rows; see module docstring.

    Shared by the term-request coverage list, the research worklist and the
    site, which must agree element for element.
    """
    return sorted(items, key=lambda item: (worklist_sort_key(item[0]), item[1], item[2]))
