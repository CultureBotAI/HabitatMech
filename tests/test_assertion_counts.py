"""Assertion counts stay per source and unit in term products and worklists (#2013).

GOLD counts organisms, BacDive strains, PREGO and Madin distinct taxa. The
term-request product used to add them and print "158 upstream assertions" for
121 GOLD organisms and 37 BacDive strains, and ranked its worklists by that sum.
"""

from __future__ import annotations

import pytest

from habitatmech.assertion_counts import (
    GROUP_PRECEDENCE,
    NO_COUNT_TEXT,
    AssertionTotals,
    UnitlessCountError,
    assertion_totals,
    pool,
    sort_worklist,
    worklist_sort_key,
)


def _att(source, count=None, unit=None, path="p"):
    a = {"source": source, "source_label": path}
    if count is not None:
        a["assertion_count"] = count
    if unit is not None:
        a["assertion_unit"] = unit
    return a


def test_mixed_source_and_unit_counts_are_kept_apart():
    totals = assertion_totals([
        _att("BACDIVE", 37, "STRAIN"),
        _att("GOLD", 121, "ORGANISM"),
    ])
    assert totals.counts == (("GOLD", "ORGANISM", 121), ("BACDIVE", "STRAIN", 37))
    assert totals.text() == "GOLD 121 ORGANISM, BACDIVE 37 STRAIN"
    assert "158" not in totals.text()


def test_same_source_same_unit_counts_are_added():
    """The control: within one group the numbers are the same kind of thing."""
    totals = assertion_totals([
        _att("GOLD", 16, "ORGANISM", "Host-associated > Protists > Dinoflagellates"),
        _att("GOLD", 3, "ORGANISM", "Host-associated > Algae > Dinoflagellates"),
    ])
    assert totals.counts == (("GOLD", "ORGANISM", 19),)
    assert totals.text() == "GOLD 19 ORGANISM"


def test_prego_and_madin_taxa_are_not_pooled_despite_sharing_a_unit():
    """The schema keeps one TAXON unit but records different granularity."""
    totals = assertion_totals([_att("PREGO", 50, "TAXON"), _att("MADIN", 88, "TAXON")])
    assert totals.counts == (("MADIN", "TAXON", 88), ("PREGO", "TAXON", 50))
    assert "138" not in totals.text()


def test_a_gold_attestation_without_a_count_is_a_recorded_zero_tally():
    """seed.py stores GOLD's organism tally only when it is non-zero, and every
    row of the committed inventory has one, so a GOLD attestation with no
    count is a recorded zero, not an unknown (#2358). It reads as prose, not
    as "no count recorded" and not as a bare 0, and it adds no counted group,
    so it cannot be ranked as a GOLD organism count."""
    totals = assertion_totals([_att("GOLD", path="Host-associated > Fish > Embryo")])
    assert totals.counts == ()
    assert totals.uncounted == ()
    assert totals.zero_tallies == ("GOLD",)
    assert totals.text() == "no organisms in GOLD's organism tally"
    assert "no count recorded" not in totals.text()
    assert "0" not in totals.text()


def test_a_source_that_carries_no_count_is_reported_as_missing_not_zero():
    """The #2013 guard: a source with no count at all, such as the
    environment-table attestations, is not called zero."""
    totals = assertion_totals([_att("ENVIRONMENTS_TABLE", path="freshwater")])
    assert totals.uncounted == ("ENVIRONMENTS_TABLE",)
    assert totals.zero_tallies == ()
    assert totals.text() == "ENVIRONMENTS_TABLE no count recorded"
    assert "0" not in totals.text()


def test_a_gold_zero_tally_is_named_beside_counted_groups():
    totals = assertion_totals([
        _att("BACDIVE", 37, "STRAIN"), _att("GOLD"), _att("ENVIRONMENTS_TABLE"),
    ])
    assert totals.text() == (
        "BACDIVE 37 STRAIN, no organisms in GOLD's organism tally, "
        "ENVIRONMENTS_TABLE no count recorded"
    )


def test_a_source_without_counts_is_named_beside_counted_ones():
    totals = assertion_totals([_att("GOLD", 7, "ORGANISM"), _att("BACDIVE")])
    assert totals.text() == "GOLD 7 ORGANISM, BACDIVE no count recorded"


def test_a_source_counted_on_one_attestation_is_not_also_uncounted():
    totals = assertion_totals([_att("GOLD"), _att("GOLD", 3, "ORGANISM")])
    assert totals.uncounted == ()
    assert totals.zero_tallies == ()
    assert totals.text() == "GOLD 3 ORGANISM"


def test_no_attestations_at_all_says_so():
    assert assertion_totals([]).text() == NO_COUNT_TEXT
    assert assertion_totals(None).text() == NO_COUNT_TEXT


def test_an_explicit_zero_is_a_recorded_count():
    """Recorded zero and absent count are different claims; keep them apart."""
    totals = assertion_totals([_att("GOLD", 0, "ORGANISM")])
    assert totals.counts == (("GOLD", "ORGANISM", 0),)
    assert totals.uncounted == ()


def test_a_count_without_a_unit_is_refused():
    with pytest.raises(UnitlessCountError, match="no assertion_unit"):
        assertion_totals([_att("GOLD", 5)])


def test_pool_adds_only_within_a_group_and_keeps_uncounted_honest():
    pooled = pool([
        assertion_totals([_att("GOLD", 2, "ORGANISM"), _att("BACDIVE")]),
        assertion_totals([_att("GOLD", 3, "ORGANISM"), _att("MADIN", 9, "TAXON")]),
        assertion_totals([_att("PREGO")]),
    ])
    assert pooled.counts == (("GOLD", "ORGANISM", 5), ("MADIN", "TAXON", 9))
    assert pooled.uncounted == ("BACDIVE", "PREGO")
    # Counted elsewhere in the pool, so not reported as uncounted.
    assert pool([
        assertion_totals([_att("BACDIVE")]),
        assertion_totals([_att("BACDIVE", 4, "STRAIN")]),
    ]).uncounted == ()
    # The same for GOLD's recorded zero: a pool with organisms has no zero tally.
    assert pool([assertion_totals([_att("GOLD")])]).zero_tallies == ("GOLD",)
    assert pool([
        assertion_totals([_att("GOLD")]),
        assertion_totals([_att("GOLD", 4, "ORGANISM")]),
    ]).zero_tallies == ()


def test_worklist_order_never_lets_a_larger_number_in_another_unit_win():
    """A GOLD-only record with 1 organism precedes a Madin-only record with
    5,000 taxa: the sections are not comparable, so neither outranks the other
    by size, and the declared section order decides."""
    rows = [
        (assertion_totals([_att("MADIN", 5000, "TAXON")]), "madin big", "id:4"),
        (assertion_totals([_att("GOLD", 1, "ORGANISM")]), "gold small", "id:1"),
        (assertion_totals([_att("BACDIVE", 37, "STRAIN")]), "bacdive", "id:3"),
        (assertion_totals([_att("GOLD", 121, "ORGANISM"), _att("BACDIVE", 37, "STRAIN")]),
         "mixed", "id:2"),
        (assertion_totals([_att("GOLD")]), "no count", "id:6"),
        (assertion_totals([_att("PREGO", 2, "TAXON")]), "prego", "id:5"),
    ]
    ordered = [label for _t, label, _i in sort_worklist(rows)]
    assert ordered == ["mixed", "gold small", "bacdive", "madin big", "prego", "no count"]


def test_worklist_ties_fall_through_to_the_next_group_then_label_and_identifier():
    a = (assertion_totals([_att("GOLD", 5, "ORGANISM"), _att("BACDIVE", 1, "STRAIN")]), "b", "id:2")
    b = (assertion_totals([_att("GOLD", 5, "ORGANISM"), _att("BACDIVE", 9, "STRAIN")]), "c", "id:3")
    c = (assertion_totals([_att("GOLD", 5, "ORGANISM")]), "a", "id:1")
    d = (assertion_totals([_att("GOLD", 5, "ORGANISM")]), "a", "id:0")
    assert [i for _t, _l, i in sort_worklist([a, b, c, d])] == ["id:3", "id:2", "id:0", "id:1"]


def test_an_undeclared_group_sorts_after_declared_ones_but_before_no_count():
    rows = [
        (assertion_totals([]), "none", "id:3"),
        (assertion_totals([_att("NEWSRC", 99, "SAMPLE")]), "new", "id:2"),
        (assertion_totals([_att("PREGO", 1, "TAXON")]), "prego", "id:1"),
    ]
    assert [i for _t, _l, i in sort_worklist(rows)] == ["id:1", "id:2", "id:3"]
    assert assertion_totals([_att("NEWSRC", 99, "SAMPLE")]).text() == "NEWSRC 99 SAMPLE"


def test_research_runner_lists_counts_per_source_and_unit(monkeypatch, capsys, repo_root):
    """The runner's dry-run listing formatted the worklist count as an int
    (`{assertions:7d}`); it now prints the per-group text. Free: no provider."""
    import sys

    monkeypatch.syspath_prepend(str(repo_root / "scripts"))
    import run_habitat_research

    worklist = sort_worklist([
        (assertion_totals([_att("GOLD", 121, "ORGANISM"), _att("BACDIVE", 37, "STRAIN")]),
         "inland saline", "habitatmech:TEST.1"),
        (assertion_totals([_att("MADIN", 97, "TAXON")]), "rodent", "habitatmech:TEST.2"),
    ])
    monkeypatch.setattr(run_habitat_research, "undefined_novel_terms", lambda: worklist)
    monkeypatch.setattr(run_habitat_research, "already_done", lambda *_a: None)
    monkeypatch.setattr(sys, "argv", ["run_habitat_research.py"])

    assert run_habitat_research.main(["--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "habitatmech:TEST.1  GOLD 121 ORGANISM, BACDIVE 37 STRAIN" in out
    assert "habitatmech:TEST.2  MADIN 97 TAXON" in out
    assert "158" not in out


def test_coverage_text_names_records_without_counts(  # #2351
):
    """`pool` keeps a source quiet once any record counts it; coverage over
    many records must still say how many records have no count."""
    from habitatmech.assertion_counts import coverage_text

    items = [
        assertion_totals([_att("GOLD", 5, "ORGANISM")]),
        assertion_totals([_att("GOLD", 7, "ORGANISM"), _att("BACDIVE", 3, "STRAIN")]),
        assertion_totals([_att("GOLD")]),
        assertion_totals([_att("GOLD")]),
        assertion_totals([_att("ENVIRONMENTS_TABLE")]),
        assertion_totals([]),
    ]
    assert pool(items).zero_tallies == ()  # the behaviour #2351 is about
    # GOLD's zero organism tally is a recorded zero (#2358); a source with no
    # count at all is still "no count recorded" (#2013).
    assert coverage_text(items) == (
        "GOLD 12 ORGANISM (2 records), BACDIVE 3 STRAIN (1 record), "
        "no organisms in GOLD's organism tally (2 records), "
        "ENVIRONMENTS_TABLE no count recorded (1 record), no attestation (1 record)"
    )
    assert coverage_text([]) == NO_COUNT_TEXT


def test_coverage_text_can_count_product_terms():  # #2357
    """The term-request `covered` line totals product rows, one per requested
    term, so it must say "terms"; the default noun for worklists of records is
    unchanged."""
    from habitatmech.assertion_counts import coverage_text

    items = [
        assertion_totals([_att("GOLD", 5, "ORGANISM")]),
        assertion_totals([_att("GOLD", 2, "ORGANISM")]),
        assertion_totals([_att("GOLD")]),
        assertion_totals([]),
    ]
    assert coverage_text(items, noun="term") == (
        "GOLD 7 ORGANISM (2 terms), no organisms in GOLD's organism tally (1 term), "
        "no attestation (1 term)"
    )
    assert coverage_text(items) == (
        "GOLD 7 ORGANISM (2 records), no organisms in GOLD's organism tally (1 record), "
        "no attestation (1 record)"
    )


def _declared_order_caps() -> str:
    """`GROUP_PRECEDENCE` written the way the docs write it: `GOLD ORGANISM, …`."""
    return ", ".join(f"{source} {unit}" for source, unit in GROUP_PRECEDENCE)


def _squash_whitespace(text: str) -> str:
    import re

    return re.sub(r"\s+", " ", text)


def test_module_docstring_numbered_steps_state_the_whole_declared_order():  # #2357, #2370
    """The docstring's "Worklist order" section listed four groups after
    #2355 had declared six, so it described an order the code did not use.

    The precedence is now written once, in the numbered steps. The previous
    test looked for a six-group list anywhere in the section, so the steps
    could regress beside a correct list without failing it (#2370). Every
    declared group must appear in the numbered steps, in the declared order."""
    import re

    import habitatmech.assertion_counts as module

    section = module.__doc__.split("Worklist order", 1)[1]
    steps = _squash_whitespace(re.search(r"\n1\. .*?(?=\n\n)", section, re.S).group(0))
    positions = []
    for source, unit in GROUP_PRECEDENCE:
        phrase = f"{source} {unit}"
        assert phrase in steps, f"{phrase!r} missing from the numbered steps: {steps!r}"
        positions.append(steps.index(phrase))
    assert positions == sorted(positions), steps


def test_curation_doc_states_the_whole_declared_order(repo_root):  # #2357
    text = (repo_root / "docs" / "CURATION.md").read_text(encoding="utf-8")
    section = text.split("### Assertion counts in term products and worklists", 1)[1]
    section = section.split("\n### ", 1)[0]
    assert _declared_order_caps() in _squash_whitespace(section)


def test_term_request_page_note_lists_every_declared_group_in_order(repo_root):  # #2357
    """The site note names groups in prose ("GOLD organisms, then BacDive
    strains, …"); every declared group must appear, in the declared order."""
    source_names = {"GOLD": "GOLD", "BACDIVE": "BacDive", "MADIN": "Madin", "PREGO": "PREGO"}
    unit_plurals = {
        "ORGANISM": "organisms", "STRAIN": "strains", "TAXON": "taxa",
        "STUDY": "studies", "BIOSAMPLE": "biosamples",
    }
    template = (
        repo_root / "src" / "habitatmech" / "templates" / "term_requests.html"
    ).read_text(encoding="utf-8")
    note = _squash_whitespace(template.split('<div class="note">', 1)[1].split("</div>", 1)[0])
    order_sentence = note.split("Rows are grouped", 1)[1].split(" and ranked by count", 1)[0]
    positions = []
    for source, unit in GROUP_PRECEDENCE:
        phrase = f"{source_names[source]} {unit_plurals[unit]}"
        assert phrase in order_sentence, f"{phrase!r} missing from: {order_sentence!r}"
        positions.append(order_sentence.index(phrase))
    assert positions == sorted(positions), order_sentence


def test_every_group_in_the_corpus_is_declared(repo_root):  # #2355
    from scripts import build_term_requests

    groups = {
        (a.get("source"), a.get("assertion_unit"))
        for doc in build_term_requests.load_corpus().values()
        for a in doc.get("source_attestations") or []
        if a.get("assertion_count") is not None
    }
    assert groups, "no counted attestations found"
    assert groups <= set(GROUP_PRECEDENCE), groups - set(GROUP_PRECEDENCE)
    assert ("GOLD", "STUDY") in GROUP_PRECEDENCE and ("GOLD", "BIOSAMPLE") in GROUP_PRECEDENCE


def test_research_worklist_recipe_runs(repo_root):  # #2350
    """The justfile recipe formatted rows with `{v:7d}` and crashed once the
    worklist carried per-unit totals. Run its body exactly as `just` would."""
    import re
    import subprocess
    import sys

    recipe = (repo_root / "justfile").read_text(encoding="utf-8")
    body = re.search(r"^research-worklist:\n((?:    .*\n)+)", recipe, re.M).group(1)
    code = re.search(r'-c "(.*)"', body.replace("\\\n", ""), re.S).group(1)
    result = subprocess.run(
        [sys.executable, "-c", code], cwd=repo_root, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    assert "novel terms need a definition" in result.stdout


def test_the_sort_key_never_holds_a_cross_group_sum():
    totals = AssertionTotals(counts=(("GOLD", "ORGANISM", 121), ("BACDIVE", "STRAIN", 37)))
    flat = repr(worklist_sort_key(totals))
    assert "-158" not in flat and "158" not in flat
    assert len(GROUP_PRECEDENCE) == len({g for g in GROUP_PRECEDENCE})
