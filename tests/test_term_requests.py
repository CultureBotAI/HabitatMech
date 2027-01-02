"""The ENVO term-request batch: a public ask of volunteer editors.

Everything here exists because the request leaves the repo. A wrong parent, a
404 citation or a term we could have found ourselves costs someone else's time,
and unlike a record it cannot be quietly re-seeded afterwards.
"""

from __future__ import annotations

import csv
import re

import pytest


@pytest.fixture(scope="module")
def requests_module(repo_root):
    from scripts import build_term_requests

    return build_term_requests


def test_the_committed_table_is_what_the_generator_emits(requests_module, repo_root):
    """Same gate as pages/ and RETIRED.tsv: a generated artifact that is
    committed goes stale exactly as records can."""
    assert requests_module.main(["--check"]) == 0


def test_every_request_names_a_real_ungrounded_record_and_a_real_parent(
    requests_module, repo_root
):
    """`validate` raises on a malformed request. Running it over the committed
    file is what makes that gate real rather than available."""
    with (repo_root / "data" / "raw" / "ontology_terms.tsv").open(
        newline="", encoding="utf-8"
    ) as fh:
        labels = {r["term_id"]: r["label"] for r in csv.DictReader(fh, delimiter="\t")}
    corpus = requests_module.load_corpus()
    rows = requests_module.load_requests()
    assert rows, "no term requests on file"
    requests_module.validate(rows, corpus, labels)


def test_no_requested_term_already_exists_in_the_ontologies(requests_module, repo_root):
    """The failure this is here to prevent actually happened: two records were
    filed as "ENVO has no shared parent for plant- and animal-associated
    environment" when ENVO:01001000 had been in the vendored slice all along,
    and 28,888 upstream assertions sat ungrounded behind a false premise.

    Asking for a term that exists is the one mistake that makes an editor
    distrust the whole batch.
    """
    from habitatmech.seed import norm_label

    with (repo_root / "data" / "raw" / "ontology_terms.tsv").open(
        newline="", encoding="utf-8"
    ) as fh:
        known = {}
        for row in csv.DictReader(fh, delimiter="\t"):
            for name in [row["label"], *(row.get("synonyms") or "").split("|")]:
                key = norm_label(name)
                if key:
                    known.setdefault(key, (row["term_id"], row["label"]))

    clashes = [
        (r["requested_label"], known[norm_label(r["requested_label"])])
        for r in requests_module.load_requests()
        if norm_label(r["requested_label"]) in known
    ]
    assert not clashes, f"requesting terms that already exist: {clashes}"


def test_every_citation_url_resolves_to_a_rendered_page(requests_module, repo_root):
    """ENVO requires citable definition sources and they go in the issue, so a
    broken one is visible to everyone. The first version of this generator built
    the slug itself instead of using the renderer's and emitted 404s."""
    table = repo_root / "curation" / "term_requests" / "envo_robot_template.tsv"
    with table.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert rows, "the term-request table is empty"

    checked, missing = 0, []
    for row in rows:
        for url in row["definition cross reference"].split("|"):
            checked += 1
            page = repo_root / "pages" / "habitats" / url.rsplit("/", 1)[-1]
            if not page.exists():
                missing.append(url)
    assert checked, "no citation URLs to check"
    assert not missing, f"citation URLs with no page behind them: {missing[:5]}"


def test_created_by_is_left_empty_rather_than_guessed(requests_module, repo_root):
    """ENVO wants full ORCID IRIs. The generator cannot know them, and a guessed
    attribution on a public submission is worse than a blank one — so the column
    stays empty until a human fills it, and this records that as intent rather
    than an oversight."""
    table = repo_root / "curation" / "term_requests" / "envo_robot_template.tsv"
    with table.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    invented = [r["label"] for r in rows if (r.get("created by") or "").strip()]
    assert not invented, (
        f"created by is filled for {invented[:3]} — if a human set it, delete this "
        "test; if the generator did, it invented an attribution"
    )


def test_editor_note_drops_zero_count_merge_paths(requests_module):
    row = {
        "identifier": "habitatmech:GOLD.94019ddb33",
        "requested_label": "dinoflagellate-associated environment",
        "parent_class": "ENVO:01001000",
        "definition": "An environmental system determined by a dinoflagellate.",
        "exact_synonym": "",
        "notes": "Test note.",
    }
    corpus = {
        row["identifier"]: {
            "identifier": row["identifier"],
            "label": row["requested_label"],
            "source_attestations": [
                {
                    "source": "GOLD",
                    "source_path": "Host-associated > Microbial > Dinoflagellates",
                },
                {
                    "source": "GOLD",
                    "source_path": "Host-associated > Protists > Dinoflagellates",
                    "assertion_count": 16,
                    "assertion_unit": "ORGANISM",
                },
                {
                    "source": "GOLD",
                    "source_path": "Host-associated > Algae > Dinoflagellates",
                    "assertion_count": 3,
                    "assertion_unit": "ORGANISM",
                },
            ],
        }
    }

    built = requests_module.build([row], corpus)

    assert len(built) == 1
    note = built[0]["editors note"]
    # Same source, same unit: adding is meaningful here (the #2013 control).
    assert "across 2 source concept(s)" in note
    assert "not summable across sources or units: GOLD 19 ORGANISM." in note
    assert "Host-associated > Protists > Dinoflagellates" in note
    assert "Host-associated > Algae > Dinoflagellates" in note
    assert "Host-associated > Microbial > Dinoflagellates" not in note


def test_editor_note_keeps_paths_from_a_source_without_counts(requests_module):
    row = _request_row("habitatmech:GOLD.example", "fish habitat")
    doc = {"identifier": row["identifier"], "label": row["requested_label"], "source_attestations": [
        {"source": "GOLD", "source_path": "Host-associated > Fish",
         "assertion_count": 5, "assertion_unit": "ORGANISM"},
        {"source": "BACDIVE", "source_label": "fish scale"},
    ]}
    result, = requests_module.build([row], {doc["identifier"]: doc})
    note = result["editors note"]
    assert "BACDIVE, GOLD across 2 source concept(s)" in note
    assert "Host-associated > Fish" in note and "fish scale" in note
    assert "BACDIVE no count recorded" in note


def test_editor_note_keeps_zero_count_paths_when_no_assertions_exist(
    requests_module,
):
    row = {
        "identifier": "habitatmech:GOLD.9f162205a6",
        "requested_label": "fish embryo-associated environment",
        "parent_class": "ENVO:01001002",
        "definition": "An animal-associated environment which is determined by a fish embryo.",
        "exact_synonym": "",
        "notes": "Test note.",
    }
    corpus = {
        row["identifier"]: {
            "identifier": row["identifier"],
            "label": row["requested_label"],
            "source_attestations": [
                {
                    "source": "GOLD",
                    "source_path": "Host-associated > Fish > Embryo",
                },
            ],
        }
    }

    built = requests_module.build([row], corpus)

    assert len(built) == 1
    note = built[0]["editors note"]
    assert "across 1 source concept(s)" in note
    assert "Host-associated > Fish > Embryo" in note
    # seed.py omits GOLD's organism tally only when it is zero, so this is a
    # recorded zero, said in prose rather than as unknown or a bare 0 (#2358).
    assert "not summable across sources or units: no organisms in GOLD's organism tally." in note
    assert "no count recorded" not in note
    assert "0 upstream assertions" not in note
    assert "GOLD 0" not in note


def test_editor_note_counts_duplicate_display_paths_separately(
    requests_module,
):
    row = {
        "identifier": "habitatmech:BACDIVE.0f1e92a02c",
        "requested_label": "free-living environment",
        "parent_class": "ENVO:01000254",
        "definition": "An environmental system which is sampled in place.",
        "exact_synonym": "",
        "notes": "Test note.",
    }
    corpus = {
        row["identifier"]: {
            "identifier": row["identifier"],
            "label": row["requested_label"],
            "source_attestations": [
                {
                    "source": "BACDIVE",
                    "source_label": "Environmental",
                    "assertion_count": 5,
                    "assertion_unit": "STRAIN",
                },
                {
                    "source": "GOLD",
                    "source_path": "Environmental",
                    "assertion_count": 7,
                    "assertion_unit": "ORGANISM",
                },
            ],
        }
    }

    built = requests_module.build([row], corpus)

    assert len(built) == 1
    note = built[0]["editors note"]
    assert "across 2 source concept(s)" in note
    assert note.count("Environmental") == 1
    # Strains and organisms are not added (#2013).
    assert "GOLD 7 ORGANISM, BACDIVE 5 STRAIN" in note
    assert "12" not in note


def _request_row(identifier, label):
    return {
        "identifier": identifier,
        "requested_label": label,
        "parent_class": "ENVO:01001000",
        "definition": f"An environmental system determined by {label}.",
        "exact_synonym": "",
        "notes": "Test note.",
    }


def test_build_orders_rows_without_comparing_counts_across_units(requests_module):
    """The ROBOT product's row order used to be the cross-unit sum (#2013)."""
    specs = {
        "habitatmech:TEST.madin": ("madin term", [("MADIN", 5000, "TAXON")]),
        "habitatmech:TEST.gold": ("gold term", [("GOLD", 1, "ORGANISM")]),
        "habitatmech:TEST.bacdive": ("bacdive term", [("BACDIVE", 37, "STRAIN")]),
        "habitatmech:TEST.none": ("uncounted term", [("GOLD", None, None)]),
    }
    corpus, rows = {}, []
    for identifier, (label, atts) in specs.items():
        attestations = []
        for source, count, unit in atts:
            a = {"source": source, "source_label": label}
            if count is not None:
                a.update(assertion_count=count, assertion_unit=unit)
            attestations.append(a)
        corpus[identifier] = {
            "identifier": identifier, "label": label,
            "source_attestations": attestations,
        }
        rows.append(_request_row(identifier, label))

    built = requests_module.build(rows, corpus)

    assert [r["label"] for r in built] == [
        "gold term", "bacdive term", "madin term", "uncounted term",
    ]


def _fixture_record(identifier, attestations):
    """An examined, ungrounded record as `unrequested()` and `build()` read it."""
    atts = []
    for source, count, unit in attestations:
        att = {"source": source, "source_label": identifier.rsplit(".", 1)[1]}
        if count is not None:
            att.update(assertion_count=count, assertion_unit=unit)
        atts.append(att)
    return {
        "identifier": identifier, "label": identifier.rsplit(".", 1)[1],
        "grounding_status": "UNGROUNDED", "mapping_status": "REVIEWED",
        "source_attestations": atts,
    }


@pytest.mark.parametrize(
    "requested, pending, expected_lines",
    [
        pytest.param(
            # Three pending records against two requested terms, so a summary
            # that printed the product size instead of the pending count fails.
            {"habitatmech:TEST.req1": [("GOLD", 5, "ORGANISM")],
             "habitatmech:TEST.req2": [("GOLD", 2, "ORGANISM"), ("BACDIVE", 3, "STRAIN")]},
            {"habitatmech:TEST.pend1": [("GOLD", 4, "ORGANISM")],
             "habitatmech:TEST.pend2": [("BACDIVE", 7, "STRAIN")],
             "habitatmech:TEST.pend3": [("GOLD", None, None)]},
            [
                "3 examined-ungrounded record(s) still have no request written. "
                "First in worklist order (counts compared only within one source and unit):",
                "covered upstream assertions by source and unit: "
                "GOLD 7 ORGANISM (2 terms), BACDIVE 3 STRAIN (1 term)",
                "still unrequested across 3 record(s): "
                "GOLD 4 ORGANISM (1 record), BACDIVE 7 STRAIN (1 record), "
                "no organisms in GOLD's organism tally (1 record)",
            ],
            id="plural",
        ),
        pytest.param(
            {"habitatmech:TEST.req1": [("GOLD", 5, "ORGANISM")]},
            {"habitatmech:TEST.pend1": [("GOLD", None, None)]},
            [
                "1 examined-ungrounded record(s) still have no request written. "
                "First in worklist order (counts compared only within one source and unit):",
                "covered upstream assertions by source and unit: GOLD 5 ORGANISM (1 term)",
                "still unrequested across 1 record(s): "
                "no organisms in GOLD's organism tally (1 record)",
            ],
            id="singular",
        ),
    ],
)
def test_coverage_summary_on_a_controlled_fixture(
    requests_module, tmp_path, capsys, monkeypatch, requested, pending, expected_lines
):  # #2372
    """The nonempty branch of the summary, on known covered and pending
    records, with the expected lines written out rather than recomputed, so a
    wrong noun or a wrong nonempty summary fails whatever state the live
    corpus is in. `validate` is skipped: it checks real ontology parents,
    which is not what this test is about."""
    corpus = {
        identifier: _fixture_record(identifier, atts)
        for identifier, atts in {**requested, **pending}.items()
    }
    rows = [_request_row(identifier, f"{corpus[identifier]['label']} term") for identifier in requested]
    monkeypatch.setattr(requests_module, "load_corpus", lambda: corpus)
    monkeypatch.setattr(requests_module, "load_requests", lambda: rows)
    monkeypatch.setattr(requests_module, "validate", lambda *_args, **_kwargs: None)

    assert requests_module.main(["--out", str(tmp_path)]) == 0
    lines = capsys.readouterr().out.splitlines()
    for expected in expected_lines:
        assert expected in lines, (expected, lines)


def test_coverage_lines_are_per_source_and_unit(requests_module, tmp_path, capsys, repo_root):
    """`main` totals covered and pending work; `--check` returns before that
    block, so this runs the writing path into a scratch directory.

    Integration check on the live corpus, in whatever state it is in: some
    records pending or none, one product term or many (#2372). The exact
    wording of each branch is pinned by the controlled fixture above."""
    assert requests_module.main(["--out", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert (tmp_path / "envo_robot_template.tsv").stat().st_size > 0
    from habitatmech.assertion_counts import coverage_text

    corpus = requests_module.load_corpus()
    requests = requests_module.load_requests()
    rows = requests_module.build(requests, corpus)
    with (repo_root / "curation" / "decisions.tsv").open(newline="", encoding="utf-8") as fh:
        decisions = {r["identifier"]: r for r in csv.DictReader(fh, delimiter="\t")}
    pending = requests_module.unrequested(
        corpus, {r["identifier"] for r in requests}, decisions
    )
    lines = out.splitlines()
    # The printed lines are exactly the unit-aware coverage text (#2353),
    # which names records with no count rather than absorbing them (#2351).
    # The covered line totals product rows, one per requested term, so it
    # counts terms; the pending line totals records (#2357).
    covered_line = (
        f"covered upstream assertions by source and unit: "
        f"{coverage_text((r['_totals'] for r in rows), noun='term')}"
    )
    assert covered_line in lines
    assert not re.search(r"\(\d+ records?\)", covered_line)
    if pending:
        assert (
            f"still unrequested across {len(pending)} record(s): "
            f"{coverage_text(t for t, _l, _i in pending)}"
        ) in lines
    else:
        assert "still unrequested: nothing pending" in lines
    assert not re.search(r"covered \d", out)


@pytest.mark.parametrize("no_product_rows", [False, True], ids=["live-product", "no-product-rows"])
def test_empty_pending_list_says_nothing_is_pending(
    requests_module, tmp_path, capsys, monkeypatch, no_product_rows
):  # #2357, #2373
    """With nothing left to request, the summary used to print a worklist
    header with no rows and "still unrequested across 0 record(s): no upstream
    assertion count recorded", which reads as a count problem rather than as
    an empty worklist.

    Only the pending summary is checked for that wording. The covered line is
    separate: with zero product rows it legitimately reads "no upstream
    assertion count recorded" (`coverage_text([])`), and that stays (#2373)."""
    monkeypatch.setattr(requests_module, "unrequested", lambda *_args, **_kwargs: [])
    if no_product_rows:
        monkeypatch.setattr(requests_module, "load_requests", lambda: [])
    assert requests_module.main(["--out", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    lines = out.splitlines()
    assert (
        "No examined-ungrounded record is pending: each one has a request "
        "written or a recorded exclusion." in lines
    )
    pending_lines = [line for line in lines if line.startswith("still unrequested")]
    assert pending_lines == ["still unrequested: nothing pending"]
    assert "First in worklist order" not in out
    assert not any(line.startswith("0 examined-ungrounded") for line in lines)
    if no_product_rows:
        assert (
            "covered upstream assertions by source and unit: "
            "no upstream assertion count recorded" in lines
        )


def test_saline_alkaline_product_row_keeps_organisms_and_strains_apart(repo_root):
    """The concrete defect in #2013: 121 GOLD organisms and 37 BacDive strains
    were published as "158 upstream assertions" in the committed product."""
    table = repo_root / "curation" / "term_requests" / "envo_robot_template.tsv"
    with table.open(newline="", encoding="utf-8") as fh:
        rows = {r["label"]: r for r in csv.DictReader(fh, delimiter="\t")}
    note = rows["inland saline or alkaline aquatic environment"]["editors note"]
    assert "GOLD 121 ORGANISM, BACDIVE 37 STRAIN" in note
    assert "158" not in note


def test_formatter_preserves_leading_blank_cells_without_trailing_tabs(
    requests_module,
):
    row = {
        "Ontology ID": "",
        "label": "test term",
        "parent class": "ENVO:00000000",
    }

    line = requests_module._format_tsv_row(
        row,
        ["Ontology ID", "label", "parent class", "created by"],
    )

    assert line == "\ttest term\tENVO:00000000"
    assert not line.endswith("\t")


@pytest.mark.parametrize(
    "synonym, why",
    [
        ("indoor-air", "a URL slug"),
        ("Indoor Air", "the label with different case"),
        ("indoor.air!", "the label with punctuation added"),
        ("---", "no letters or digits at all"),
    ],
)
def test_an_exact_synonym_must_be_a_distinct_name(requests_module, synonym, why):
    """An EXACT synonym asserts that people call the thing by that name.

    Both offenders this catches were committed and shipped through `just qc`
    before anyone read them (#213): `indoor-air`, a URL slug that reached the
    column by accident, and a label coined at authoring time to mirror the
    request. The mechanical half is testable, so it is tested; a coined name
    that reads like English still needs a human.
    """
    row = {
        "identifier": "habitatmech:GOLD.0000000000",
        "requested_label": "indoor air",
        "exact_synonym": synonym,
    }
    problems = requests_module._synonym_problems("prefix", row)
    assert problems, f"{synonym!r} ({why}) was accepted as an exact synonym"


def test_a_genuine_alternative_name_is_still_accepted(requests_module):
    """The guard must not swallow the column's actual purpose: `ambient air`
    and `room air` are real alternative names and are why the column exists."""
    row = {
        "identifier": "habitatmech:GOLD.0000000000",
        "requested_label": "outdoor air",
        "exact_synonym": "ambient air|room air",
    }
    problems = requests_module._synonym_problems("prefix", row)
    assert problems == [], problems


def test_no_request_adopts_a_genus_that_drags_in_a_false_ancestor(requests_module):
    """ENVO:01001176 is true of every aquatic-invertebrate host here and is
    still the wrong genus, which is why this needs a test rather than a rule.

    ENVO asserts it under two parents: ENVO:01001002 'animal-associated
    environment' and ENVO:01001055 'environment associated with an animal part
    or small animal'. Adopting it makes every descendant inherit a
    size-and-partonomy restriction that is false of a whole adult sponge,
    ascidian, oyster, giant clam or sea urchin -- so the record would publish a
    claim its own curation note rejects.

    ENVO's own modelling is the evidence: ENVO:01001179 'cnidarian-associated
    environment', the closest analogue and a taxon-scoped class over aquatic
    invertebrates, is asserted under ENVO:01001002 alone, and ENVO:01001176 has
    no children in the vendored slice at all.

    Two independently authored reports read that same fact in opposite
    directions and the corpus ended up encoding both answers over five records
    (#210). A rule stated only in a note does not survive the next report.
    """
    rows = requests_module.load_requests()
    offenders = [
        (row["identifier"], row["requested_label"])
        for row in rows
        if (row.get("parent_class") or "").strip() == "ENVO:01001176"
    ]
    assert not offenders, (
        "ENVO:01001176 adopted as a genus; use ENVO:01001002 and record why "
        f"in the note (#210): {offenders}"
    )


def test_the_aquatic_invertebrate_hosts_share_one_genus(requests_module):
    """The defect in #210 was not a wrong genus, it was two answers.

    Sea urchin refused ENVO:01001176 on an argument that applies just as well
    to oyster, bivalve, sponge and ascidian, which adopted it. Whichever genus
    is chosen, these have to agree, and a record joining the family later must
    not quietly pick the other one.

    Two joined immediately (#222), and the echinoderm report is the fourth on
    this family to recommend ENVO:01001176 -- rejecting ENVO:01001055 for
    asserting "part-hood or small size" in the same near-miss table, without
    noticing that the genus it recommends is a subclass of it. So "later" was
    the next slice, and the guard is load-bearing rather than theoretical.
    """
    family = {
        "habitatmech:GOLD.fd2443a2c3",  # oyster
        "habitatmech:GOLD.59e8d1205d",  # bivalve
        "habitatmech:GOLD.64acf9132c",  # sponge
        "habitatmech:GOLD.34c28836da",  # ascidian
        "habitatmech:GOLD.b19422ad27",  # sea urchin
        "habitatmech:GOLD.e1f435d44b",  # echinoderm  (joined in #222)
        "habitatmech:GOLD.67b0fd9ee7",  # sea cucumber (joined in #222)
    }
    genera = {
        row["identifier"]: (row.get("parent_class") or "").strip()
        for row in requests_module.load_requests()
        if row["identifier"] in family
    }
    assert set(genera) == family, f"family member lost its request: {family - set(genera)}"
    assert len(set(genera.values())) == 1, f"aquatic-invertebrate hosts disagree: {genera}"
