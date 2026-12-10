# Chaparral soil: applied nitrogen tracers and repaired evidence notes

- Review: 20261210T211259Z-chaparral-soil-applied-tracers-and-note-repairs
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T21:06:08Z
- Finished UTC: 2026-12-10T21:12:59Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The four-edge graph preserves nitrate and ammonium tracer-nitrogen transfer into emitted nitric oxide in the selected chaparral-soil experiment. Both maintained notes now cite inspected soil evidence and use the canonical contextual label chaparral area. All other record fields and source-table cells are retained. Biological versus chemical mediation, definition-wide applicability and full publication QC remain incomplete.

## Scope And Provenance

Whole actual chaparral-soil record, every applied graph edge, both repaired note cells and predecessor findings F1-F2.

Selection: Application of the preceding scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f770fcdee8ac6dc72a9035ef1e7667a2a2136842.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Actual forced canary, strict target, exact 3210-record reproduction, 176 overlays/191 graphs, 1079 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site checks passed. Initial overlay/history input hashes remain unchanged. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.0d8c6b3ef1 | The retained-base publication prerequisite remains blocked. No full-QC or whole-corpus scientific pass is claimed. |
| overlays | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 ee4371e5a0e0a9cd393aad50d4a99f9117397436fcc6ced2c0b971de64f54f2e. |
| history | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 8d0a6bfe0427e7a94156fce08356c952dbbbaf9c09018b2506c17f80205b4b3e. |
| affected-tests | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 b2b9f77be8772ff44386d3c23160dabfd76a1c2cc8bf89001fee188d28a5375b. 37 passed in 40.83s |
| lint | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 3bec6b2c1abcf2dbdf7aec8ef2784aa974290f4f261ee5fee19ce7e85eca9a41. |
| evidence | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 75c5cf318f89340a5b71ea2481254bf6d585c4361dded75b152d9045e2ae3e81. |
| generated-site | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 0630edd5c792e3903174dc436c8f56b255b0a0a5172e8c2f7c176ab865696957. |
| term-requests | passed | True | habitatmech:GOLD.0d8c6b3ef1 | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard diff whitespace diagnostics | failed | True | habitatmech:GOLD.0d8c6b3ef1 | Current diff flags decisions.tsv row 192; trusted-base diff additionally flags prior rows 171, 596, 889, 1117, 1255, 1304, 1339 and 1371. Original empty terminal fields are preserved; exact table comparisons show notes-only repairs. Default checks outside the table and table-only checks with end-of-line blank detection disabled pass. No clean default result is claimed. |

## Scientific And Domain Assessments

### Chaparral soil material

identity: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Retain the minted soil-material identity, independent soil parent, definition and synonym. The source studies chamise-understory soil at a chaparral transition site. Seasonal dryness is supported locally; specific litter and fire-regime clauses are not comprehensively established for all members.

### Unrelated reference pair

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Both exact unrelated citation pairs are replaced by the inspected Krichels DOI explicitly as chaparral-soil context. All other table cells are preserved; no broader definition completeness is inferred.

### Nitrogen-source conversion to NO

graph: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Two context edges identify the separate nitrate and ammonium amendments; two result edges represent labeled nitrogen reaching emitted NO. Four passive-sampler shrubs are not the eight shrubs of the dose-gradient experiment or the desert site. Collection windows, isotope-index limitations and unresolved biological versus chemical steps remain explicit.

### Contextual ENVO area

nomenclature: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Both maintained notes now say chaparral area for ENVO:00000301, matching OAK and committed ontology labels. This remains contextual prose; the minted soil identity and soil parent are unchanged.

## Findings

### F1: Chaparral soil notes cite unrelated studies

major / resolved / confirmed; issue key: gold-0d8c6b3ef1-chaparral-unrelated-citations.

Decision and term-request notes pair a podocyte PMID with a different manure-study DOI. Neither establishes chaparral soil; both propagate into generated history.

Disposition: Both maintained note occurrences now cite inspected chaparral-soil evidence; generated history, target page and term-request outputs preserve the repair. Issue #2416 remains open. Local resolution does not satisfy pending publication prerequisites.

### F2: Contextual area identifier is called a biome

minor / resolved / confirmed; issue key: gold-0d8c6b3ef1-chaparral-context-area-label.

The same notes describe ENVO:00000301 as the chaparral biome; its canonical label is chaparral area. The actual minted soil identity and parent are already distinct and need no change.

Disposition: Both maintained note occurrences now use the verified canonical contextual name chaparral area for ENVO:00000301. Identity, parent and all other table cells remain unchanged. Issue #2416 remains open. Local resolution does not satisfy pending publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chaparral.yaml; Complete actual canary, maintained overlay and two note cells, three append-only histories and regenerated products | supports | Only causal_graphs and curation_history change in the target. Each maintained table changes exactly one notes cell. The zero-count omission, both source nodes, separate 47-biosample context, absent exact-path triad context, soil parent, mint, definition, synonym and UNGROUNDED/REVIEWED lifecycle are preserved. |
| E2 | https://doi.org/10.1007/s10533-022-00896-x; Krichels et al. 2022; original PDF full Methods, Results and Discussion, Tables 1-2; original pages 4, 8 and 11 visually inspected | supports | At a chamise-dominated coastal-sage-scrub/chaparral transition site, a passive-sampler experiment under four shrubs supplied isotope-labeled nitrate or ammonium with water and detected tracer nitrogen in NO. Source identity is verified by original title, authors and DOI; no PMID was inferred from near-match searches. |
| E3 | https://doi.org/10.1007/s10533-022-00896-x; Figure 4b and 4d, original PDF page 11, plus Results on page 8 and Methods on page 4 | supports | Nitrate-derived tracer nitrogen appears in chaparral NO during the first 0-15-minute collection window; ammonium-derived tracer nitrogen appears during the 15-minute to 12-hour window. The isotope measurements are indices, not absolute emitted-gas isotope values or source fractions. No exclusive microbial mechanism, exact onset time or microbial taxon is established. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/; Exact CBORG Valency lookups reused from the preceding green-roof investigation | supports | PMID 27528551 concerns podocyte B7-1 receptors and DOI 10.1038/ismej.2016.103 concerns swine-manure/housefly-larvae antibiotic resistance, PMID 27458785. Neither supports chaparral-soil context. |
| E5 | http://purl.obolibrary.org/obo/ENVO_00000301; Exact OAK labels through sqlite:obo:envo, and committed ontology_terms.tsv | supports | ENVO:00000301 is chaparral area; ENVO:00001998 is soil. The area is contextual and is not adopted as the minted soil identity or a new parent. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2416; Issue #2416, complete body and OPEN-state readback | supports | Records the unrelated pair and inaccurate contextual ontology name in the same two maintained note cells, with notes-only acceptance criteria. |
| E7 | reviews/structured/20261210T210515Z-chaparral-soil-tracer-and-citation-audit/review.yaml; Predecessor findings F1 and F2, exact affected notes and target | supports | Applied maintained and generated bytes support local resolution of both note findings; unresolved mechanistic and definition limits are retained. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- Four shrubs within one transition-site experiment do not establish replication across independent chaparral ecosystems. Interspace soils were excluded.
- Water and nitrogen were supplied together. Tracer conversion is not an isolated effect of moisture on a specific microbial process. No random allocation is asserted.
- Nitrate and ammonium automated flux measurements occurred on successive days. The passive isotope experiment is described separately; a simultaneous chemical-form-only effect is not inferred from detection windows.
- The isotope values are indices because of collection and analytical fractionation. They are not absolute emitted-gas isotopic composition, source fractions or conversion rates.
- The ex-situ Pseudomonas aureofaciens denitrifier assay is an analytical reagent, not evidence of that organism in soil. No species, gene or protein instance is assigned.
- Nitrate-derived NO can involve microbial and chemical steps. The source does not isolate their relative contributions, and the graph does not assert an exclusive denitrification or nitrification mechanism.
- The source states 500 mL in 20-cm-diameter collars as seven mm rainfall; that equivalence is not used. The Methods final-10-second N2O averaging description differs from the Figure 2 final-30-second caption. Table 1 ambient NO units/error values also differ from Results wording. None of these affected quantities supports a graph claim.
- Dose-gradient levels lack within-level replication in the described eight-shrub design; two chaparral nitrate collars were omitted because of a sample-loop block. These data are not pooled with the four-shrub tracer experiment.
- The full original Methods, Results and Discussion, Tables 1-2 and selected original pages 4, 8 and 11 were inspected. References, supplementary tables and underlying Dryad data were not comprehensively reviewed.
- The original publisher PDF explicitly grants CC BY 4.0. Its verified local library object and the exact OAK label artifact are durable with Drive publication pending, exit 2; no shared status is claimed. Earlier reused Valency metadata objects are also durable and pending.
- The literature catalog returned no selected PDF and get failed; the native fulltext ladder retrieved the publisher PDF through OpenAlex OA. Exact-title Valency discovery returned only semantic near matches, so none was assigned to this DOI.
- Full underlying GOLD organism and biosample records were not reanalyzed. The separate 47-biosample context is not added to the omitted zero-count assertion; no exact-path triad row was present in the inspected committed inventory.
- Existing sclerophyllous-litter and periodic-fire definition clauses remain incompletely assessed across the habitat; scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry; full native QC is unavailable.
- Default whitespace diagnostics flag original empty terminal TSV fields in nine changed decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base f770fcdee8ac6dc72a9035ef1e7667a2a2136842 before the follow-up commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T211259Z-chaparral-soil-applied-tracers-and-note-repairs
kind: record
repository: CultureBotAI/HabitatMech
title: 'Chaparral soil: applied nitrogen tracers and repaired evidence notes'
started_at: '2026-12-10T21:06:08Z'
finished_at: '2026-12-10T21:12:59Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial assessment by the curation agent; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The four-edge graph preserves nitrate and ammonium tracer-nitrogen transfer
  into emitted nitric oxide in the selected chaparral-soil experiment. Both maintained
  notes now cite inspected soil evidence and use the canonical contextual label chaparral
  area. All other record fields and source-table cells are retained. Biological versus
  chemical mediation, definition-wide applicability and full publication QC remain
  incomplete.
source:
  git_revision: f770fcdee8ac6dc72a9035ef1e7667a2a2136842
  state: working_tree
  inputs:
  - path: curation/causal_graphs/chaparral.yaml
    sha256: 40cf501b30efdde92e370da13169f15af45e36357965096a48c88c3cfb35e09b
    role: context
  - path: curation/decisions.tsv
    sha256: 1d6977fd6d9ecc0a6dbe341b6c9fc6db6a5e80110d345716a37b035458b5806a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: cace29dd3a3d8d95b17090f325332444dd3bdf5d582a36fb93cba08c431cec3a
    role: context
  - path: curation/term_requests.tsv
    sha256: bcc54eb61ecbbf475e115540a1a4291ea0121226679464faef0fdc7407b476a6
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 1333e418252121d6d9283a4454d78123b984ae9e94e31bfa4da371bb67022b83
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T210515Z-chaparral-soil-tracer-and-citation-audit/review.yaml
    sha256: 9be6e172f723fb8eceec0aa92464a86faae031c79d855b89ac0901356f3fd417
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.0d8c6b3ef1
  path: data/habitats/terrestrial/chaparral.yaml
  label: chaparral soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole actual chaparral-soil record, every applied graph edge, both
    repaired note cells and predecessor findings F1-F2.
  selection: Application of the preceding scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  exclusions:
  - target: Exclusive enzymatic pathways, microbial abundance or identity, protein
      instances, universal fire/drought effects and nitrogen budgets
    reason: Selected original evidence establishes bounded tracer conversion, with
      unresolved biological and chemical contributions.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Actual forced canary, strict target, exact 3210-record reproduction, 176
    overlays/191 graphs, 1079 histories, 37 affected tests, ontology, evidence with
    unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site
    checks passed. Initial overlay/history input hashes remain unchanged.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The retained-base publication prerequisite remains blocked. No full-QC
    or whole-corpus scientific pass is claimed.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 ee4371e5a0e0a9cd393aad50d4a99f9117397436fcc6ced2c0b971de64f54f2e.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 8d0a6bfe0427e7a94156fce08356c952dbbbaf9c09018b2506c17f80205b4b3e.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 b2b9f77be8772ff44386d3c23160dabfd76a1c2cc8bf89001fee188d28a5375b.
    37 passed in 40.83s
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 3bec6b2c1abcf2dbdf7aec8ef2784aa974290f4f261ee5fee19ce7e85eca9a41.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/chaparral-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 75c5cf318f89340a5b71ea2481254bf6d585c4361dded75b152d9045e2ae3e81.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 0630edd5c792e3903174dc436c8f56b255b0a0a5172e8c2f7c176ab865696957.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard diff whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: Current diff flags decisions.tsv row 192; trusted-base diff additionally
    flags prior rows 171, 596, 889, 1117, 1255, 1304, 1339 and 1371. Original empty
    terminal fields are preserved; exact table comparisons show notes-only repairs.
    Default checks outside the table and table-only checks with end-of-line blank
    detection disabled pass. No clean default result is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chaparral.yaml
  locator: Complete actual canary, maintained overlay and two note cells, three append-only
    histories and regenerated products
  summary: Only causal_graphs and curation_history change in the target. Each maintained
    table changes exactly one notes cell. The zero-count omission, both source nodes,
    separate 47-biosample context, absent exact-path triad context, soil parent, mint,
    definition, synonym and UNGROUNDED/REVIEWED lifecycle are preserved.
  accessed_at: '2026-12-10T21:12:59Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-022-00896-x
  locator: Krichels et al. 2022; original PDF full Methods, Results and Discussion,
    Tables 1-2; original pages 4, 8 and 11 visually inspected
  summary: At a chamise-dominated coastal-sage-scrub/chaparral transition site, a
    passive-sampler experiment under four shrubs supplied isotope-labeled nitrate
    or ammonium with water and detected tracer nitrogen in NO. Source identity is
    verified by original title, authors and DOI; no PMID was inferred from near-match
    searches.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 30320a46d1a9cf592a837da15a04bc3468a1218340b13e5d02ef5c39a7a2b960
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-022-00896-x
  locator: Figure 4b and 4d, original PDF page 11, plus Results on page 8 and Methods
    on page 4
  summary: Nitrate-derived tracer nitrogen appears in chaparral NO during the first
    0-15-minute collection window; ammonium-derived tracer nitrogen appears during
    the 15-minute to 12-hour window. The isotope measurements are indices, not absolute
    emitted-gas isotope values or source fractions. No exclusive microbial mechanism,
    exact onset time or microbial taxon is established.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 1823a42d1d8ada1bb6f0e06444539beb9542a4be81be67e3b1064b5526c757b2
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27528551/; https://pubmed.ncbi.nlm.nih.gov/27458785/
  locator: Exact CBORG Valency lookups reused from the preceding green-roof investigation
  summary: PMID 27528551 concerns podocyte B7-1 receptors and DOI 10.1038/ismej.2016.103
    concerns swine-manure/housefly-larvae antibiotic resistance, PMID 27458785. Neither
    supports chaparral-soil context.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 1e640dbf3697f1966344c64fcf23803a0fccf349b6efe1d087f161d5c5b96af2
- evidence_id: E5
  kind: database
  reference: http://purl.obolibrary.org/obo/ENVO_00000301
  locator: Exact OAK labels through sqlite:obo:envo, and committed ontology_terms.tsv
  summary: ENVO:00000301 is chaparral area; ENVO:00001998 is soil. The area is contextual
    and is not adopted as the minted soil identity or a new parent.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
  snapshot_sha256: 9d0584fdb83b819e54471a2b9cee63c07002d864bbfdd7b3d38e02dd06886333
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2416
  locator: 'Issue #2416, complete body and OPEN-state readback'
  summary: Records the unrelated pair and inaccurate contextual ontology name in the
    same two maintained note cells, with notes-only acceptance criteria.
  accessed_at: '2026-12-10T21:05:15Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T210515Z-chaparral-soil-tracer-and-citation-audit/review.yaml
  locator: Predecessor findings F1 and F2, exact affected notes and target
  summary: Applied maintained and generated bytes support local resolution of both
    note findings; unresolved mechanistic and definition limits are retained.
  accessed_at: '2026-12-10T21:12:59Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Chaparral soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the minted soil-material identity, independent soil parent, definition
    and synonym. The source studies chamise-understory soil at a chaparral transition
    site. Seasonal dryness is supported locally; specific litter and fire-regime clauses
    are not comprehensively established for all members.
- assessment_id: A2
  area: evidence
  topic: Unrelated reference pair
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Both exact unrelated citation pairs are replaced by the inspected Krichels
    DOI explicitly as chaparral-soil context. All other table cells are preserved;
    no broader definition completeness is inferred.
- assessment_id: A3
  area: graph
  topic: Nitrogen-source conversion to NO
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E2
  - E3
  summary: Two context edges identify the separate nitrate and ammonium amendments;
    two result edges represent labeled nitrogen reaching emitted NO. Four passive-sampler
    shrubs are not the eight shrubs of the dose-gradient experiment or the desert
    site. Collection windows, isotope-index limitations and unresolved biological
    versus chemical steps remain explicit.
- assessment_id: A4
  area: nomenclature
  topic: Contextual ENVO area
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E5
  - E6
  summary: Both maintained notes now say chaparral area for ENVO:00000301, matching
    OAK and committed ontology labels. This remains contextual prose; the minted soil
    identity and soil parent are unchanged.
findings:
- finding_id: F1
  issue_key: gold-0d8c6b3ef1-chaparral-unrelated-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Chaparral soil notes cite unrelated studies
  description: Decision and term-request notes pair a podocyte PMID with a different
    manure-study DOI. Neither establishes chaparral soil; both propagate into generated
    history.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Unrelated identifiers cannot support the target habitat context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2416
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T210515Z-chaparral-soil-tracer-and-citation-audit
    finding_id: F1
  disposition_reason: 'Both maintained note occurrences now cite inspected chaparral-soil
    evidence; generated history, target page and term-request outputs preserve the
    repair. Issue #2416 remains open. Local resolution does not satisfy pending publication
    prerequisites.'
- finding_id: F2
  issue_key: gold-0d8c6b3ef1-chaparral-context-area-label
  category: nomenclature
  severity: minor
  status: resolved
  certainty: confirmed
  title: Contextual area identifier is called a biome
  description: The same notes describe ENVO:00000301 as the chaparral biome; its canonical
    label is chaparral area. The actual minted soil identity and parent are already
    distinct and need no change.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  field_paths:
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained contextual ontology name
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained contextual ontology name
  rule_id: 'AGENTS.md: grounding target and label correspondence'
  native_severity: minor
  normalization_reason: Correct the contextual ontology name without changing the
    identifier or soil identity.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2416
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T210515Z-chaparral-soil-tracer-and-citation-audit
    finding_id: F2
  disposition_reason: 'Both maintained note occurrences now use the verified canonical
    contextual name chaparral area for ENVO:00000301. Identity, parent and all other
    table cells remain unchanged. Issue #2416 remains open. Local resolution does
    not satisfy pending publication prerequisites.'
actions: []
limitations:
- Same-agent review, not independent peer review.
- Four shrubs within one transition-site experiment do not establish replication across
  independent chaparral ecosystems. Interspace soils were excluded.
- Water and nitrogen were supplied together. Tracer conversion is not an isolated
  effect of moisture on a specific microbial process. No random allocation is asserted.
- Nitrate and ammonium automated flux measurements occurred on successive days. The
  passive isotope experiment is described separately; a simultaneous chemical-form-only
  effect is not inferred from detection windows.
- The isotope values are indices because of collection and analytical fractionation.
  They are not absolute emitted-gas isotopic composition, source fractions or conversion
  rates.
- The ex-situ Pseudomonas aureofaciens denitrifier assay is an analytical reagent,
  not evidence of that organism in soil. No species, gene or protein instance is assigned.
- Nitrate-derived NO can involve microbial and chemical steps. The source does not
  isolate their relative contributions, and the graph does not assert an exclusive
  denitrification or nitrification mechanism.
- The source states 500 mL in 20-cm-diameter collars as seven mm rainfall; that equivalence
  is not used. The Methods final-10-second N2O averaging description differs from
  the Figure 2 final-30-second caption. Table 1 ambient NO units/error values also
  differ from Results wording. None of these affected quantities supports a graph
  claim.
- Dose-gradient levels lack within-level replication in the described eight-shrub
  design; two chaparral nitrate collars were omitted because of a sample-loop block.
  These data are not pooled with the four-shrub tracer experiment.
- The full original Methods, Results and Discussion, Tables 1-2 and selected original
  pages 4, 8 and 11 were inspected. References, supplementary tables and underlying
  Dryad data were not comprehensively reviewed.
- The original publisher PDF explicitly grants CC BY 4.0. Its verified local library
  object and the exact OAK label artifact are durable with Drive publication pending,
  exit 2; no shared status is claimed. Earlier reused Valency metadata objects are
  also durable and pending.
- The literature catalog returned no selected PDF and get failed; the native fulltext
  ladder retrieved the publisher PDF through OpenAlex OA. Exact-title Valency discovery
  returned only semantic near matches, so none was assigned to this DOI.
- Full underlying GOLD organism and biosample records were not reanalyzed. The separate
  47-biosample context is not added to the omitted zero-count assertion; no exact-path
  triad row was present in the inspected committed inventory.
- Existing sclerophyllous-litter and periodic-fire definition clauses remain incompletely
  assessed across the habitat; scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry; full native QC is
  unavailable.
- Default whitespace diagnostics flag original empty terminal TSV fields in nine changed
  decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base f770fcdee8ac6dc72a9035ef1e7667a2a2136842
  before the follow-up commit.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2416
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T210515Z-chaparral-soil-tracer-and-citation-audit
  relationship: Applies the scoped tracer graph and resolves note findings F1-F2 locally
```
