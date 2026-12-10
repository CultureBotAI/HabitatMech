# Riverside soil: applied denitrification assay graph and citation repairs

- Review: 20261210T202154Z-riverside-soil-applied-assay-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:17:23Z
- Finished UTC: 2026-12-10T20:21:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The two-edge graph preserves the experimentally supported stream-water assay comparison. Both maintained notes now cite inspected riparian-soil sources, resolving the local unrelated-reference finding. Source and identity fields are preserved. The broader definition clauses and full publication QC remain incomplete.

## Scope And Provenance

Whole actual riverside-soil record, both applied edges, exact note repairs and the sole affected target of predecessor F1.

Selection: Application from the preceding scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 9eeccb526aa43418f27491b1fab8f3a3a588b02b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.c520027f8e | Actual forced canary, strict target, exact 3210-record reproduction, 171 overlays/186 graphs, 1062 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site checks passed. Initial overlay/history inputs remain byte-identical; those gates were not unnecessarily repeated. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.c520027f8e | The retained-base publication prerequisite remains blocked. No full-QC or whole-corpus scientific pass is claimed. |
| overlays | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 26840e72514b2805ed6323972927776846de062ce8498c6a6e34b06abe0e9145. |
| history | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 f0bebb4dd3a0080b4792fdb8598ea7f47079cd0fd1b49ea4edd24526afdb04e3. |
| affected-tests | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 d5e67e765e4c350266863e0856f20202c36d67470a81cc1a9b1695ec3cde8a3f. 37 passed in 39.71s |
| lint | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 6716d545748142997397adad64bab57d5edc892ec3408b054cc733ae2af68dce. |
| evidence | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 1c49e811a48178a075c14b2c050615b7b07c4decbc91639d329786ea0d06c795. |
| generated-site | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 34cb53262c8eed8f49cb9d790892cba37f951004c6496d3711e84eee5b7379e3. |
| term-requests | passed | True | habitatmech:GOLD.c520027f8e | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard diff whitespace diagnostics | failed | True | habitatmech:GOLD.c520027f8e | Current diff flags decisions.tsv row 1117; trusted-base diff also flags prior rows 889, 1339 and 1371. Original empty terminal fields are preserved and exact table-cell comparisons show notes-only repairs. Default checks outside the table pass; table-only checking with end-of-line blank detection disabled also passes. No clean default result is claimed. |

## Scientific And Domain Assessments

### Soil at a river margin

identity: supported. Targets: habitatmech:GOLD.c520027f8e.

Retain the minted soil-material identity and soil parent. The inspected sources distinguish lateral floodplain or riparian soil from the stream channel. The existing definition also mentions alluvial deposition, water-table fluctuations and vegetation; these experiments do not independently establish every clause for the whole habitat class.

### Irrelevant reference pair

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

Both maintained notes now identify the replacement sources explicitly as riparian-soil context. The exact unrelated pair is removed from this target and its generated page. Every other source-table cell is retained. Issue #2409 remains open.

### Within-date stream-water assay response

graph: supported. Targets: habitatmech:GOLD.c520027f8e.

The applied context edge and measured increase retain the constructed-floodplain, pooled-site and redox-optimized assay boundaries. Moisture, nitrate, other nutrients and water-borne organisms are not isolated. Manis provides a separate null pairwise flooding comparison and does not overturn the narrower Roley assay result.

## Findings

### F1: Riverside-soil curation notes cite unrelated surgery and chemistry papers

major / resolved / confirmed; issue key: gold-c520027f8e-riverside-unrelated-citations.

The decision and term-request notes pair PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370. These resolve to two different, irrelevant publications. The unrelated pair is propagated into generated curation history.

Disposition: Both exact maintained note occurrences now cite inspected riparian-soil evidence. Native regeneration and site/term-request outputs preserve the replacement. This resolves the local unrelated-reference finding only; issue #2409 stays open, full definition support remains partial and publication prerequisites remain unmet.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riverside.yaml; Complete actual canary, maintained overlay and notes, three append-only histories and regenerated site/term-request products | supports | Only causal_graphs and curation_history change in the record. Each maintained table changes exactly one notes cell. All other cells, nine ORGANISM assertions, two source nodes, separate biosample context, definition, synonym, soil parent and UNGROUNDED/REVIEWED lifecycle are preserved. |
| E2 | https://doi.org/10.1029/2012JG001950; Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9; Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure 4a | supports | Five site composites of pooled shallow floodplain cores were tested in laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates. This is an experimental water-addition response in constructed streamside soil, not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen flux. The source disagrees on the post-flood date; no exact elapsed interval is inferred. |
| E3 | https://doi.org/10.1371/journal.pone.0105149; Manis et al. 2014, PMID 25171209; original publisher XML Study Site and Experimental Design and Flood Experiment; publisher Methods also inspected through Tavily | supports | The study distinguishes riparian-bench soil outside the channel from channel sediments. Its three-day flooding intervention did not yield significant flooded-versus-control pairwise denitrification or nosZ/16S responses. It supports material context and limits generalization; no positive causal edge is derived from its abstract wording. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/; Exact CBORG Valency PMID/DOI lookups and returned titles | supports | PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668. The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2409; New issue body and OPEN-state readback | supports | Issue #2409 records the exact unrelated citation pair. Both complete note fields require replacement of that pair; changing only the PMID would retain an irrelevant source. |
| E6 | reviews/structured/20261210T201559Z-riverside-soil-causal-and-citation-audit/review.yaml; Preceding finding F1 and its exact target | supports | The prior unrelated-reference finding is reassessed against the applied source and generated bytes; no broader definition completion is inferred. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- A one-stream laboratory contrast does not establish a universal effect of river flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results and Figure 4a identify July. This unresolved inconsistency does not alter the within-date contrast; no exact post-flood duration is asserted.
- The text reports P &lt; 0.02 for the selected pairwise comparisons; Figure 4 caption states a letter threshold P &lt; 0.01. The graph uses the text threshold and does not infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with Drive publication pending. Its original query-bearing download URL is retained privately; the library field uses the canonical DOI because query URLs are refused. Three public Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload was attempted; no shared-source status is claimed. Selected pages and figure were inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion is unavailable.
- Default whitespace diagnostics flag preserved empty terminal TSV columns in four changed decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base 9eeccb526aa43418f27491b1fab8f3a3a588b02b before this follow-up commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T202154Z-riverside-soil-applied-assay-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Riverside soil: applied denitrification assay graph and citation repairs'
started_at: '2026-12-10T20:17:23Z'
finished_at: '2026-12-10T20:21:54Z'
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
summary: The two-edge graph preserves the experimentally supported stream-water assay
  comparison. Both maintained notes now cite inspected riparian-soil sources, resolving
  the local unrelated-reference finding. Source and identity fields are preserved.
  The broader definition clauses and full publication QC remain incomplete.
source:
  git_revision: 9eeccb526aa43418f27491b1fab8f3a3a588b02b
  state: working_tree
  inputs:
  - path: curation/causal_graphs/riverside.yaml
    sha256: fd210dfbaacfc797d437594fed8c0a41d1e003b4d887e7596ed53a3d351edfcb
    role: context
  - path: curation/decisions.tsv
    sha256: baf15bb06d5db4e68348a6c04caf2d12395aaf53394491c2571bb0fd7315ec3f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: 1a0b651ff61e8f044f7f7f495e6e04ec1123286c651c37c32b4228eb7f930465
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 38523dd84ad72c809fc17b20596e5637f57c11ec9ba26ab79e54fb0b9d691130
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
  - path: reviews/structured/20261210T201559Z-riverside-soil-causal-and-citation-audit/review.yaml
    sha256: bbb4f16e54ed7242c20939f1287c9fed80b5a7511aa87a1a16d34a4e215df51b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.c520027f8e
  path: data/habitats/terrestrial/riverside.yaml
  label: riverside soil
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
    path: curation/causal_graphs/riverside.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole actual riverside-soil record, both applied edges, exact note
    repairs and the sole affected target of predecessor F1.
  selection: Application from the preceding scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
  exclusions:
  - target: Universal riparian responses, channel/hyporheic sediment mechanisms, field
      nitrogen flux and complete proof of every definition process clause
    reason: The selected experiments establish a bounded soil context and assay response,
      not these broader claims.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Actual forced canary, strict target, exact 3210-record reproduction, 171
    overlays/186 graphs, 1062 histories, 37 affected tests, ontology, evidence with
    unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site
    checks passed. Initial overlay/history inputs remain byte-identical; those gates
    were not unnecessarily repeated.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The retained-base publication prerequisite remains blocked. No full-QC
    or whole-corpus scientific pass is claimed.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 26840e72514b2805ed6323972927776846de062ce8498c6a6e34b06abe0e9145.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 f0bebb4dd3a0080b4792fdb8598ea7f47079cd0fd1b49ea4edd24526afdb04e3.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 d5e67e765e4c350266863e0856f20202c36d67470a81cc1a9b1695ec3cde8a3f.
    37 passed in 39.71s
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 6716d545748142997397adad64bab57d5edc892ec3408b054cc733ae2af68dce.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/riverside-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 1c49e811a48178a075c14b2c050615b7b07c4decbc91639d329786ea0d06c795.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 34cb53262c8eed8f49cb9d790892cba37f951004c6496d3711e84eee5b7379e3.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard diff whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: Current diff flags decisions.tsv row 1117; trusted-base diff also flags
    prior rows 889, 1339 and 1371. Original empty terminal fields are preserved and
    exact table-cell comparisons show notes-only repairs. Default checks outside the
    table pass; table-only checking with end-of-line blank detection disabled also
    passes. No clean default result is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riverside.yaml
  locator: Complete actual canary, maintained overlay and notes, three append-only
    histories and regenerated site/term-request products
  summary: Only causal_graphs and curation_history change in the record. Each maintained
    table changes exactly one notes cell. All other cells, nine ORGANISM assertions,
    two source nodes, separate biosample context, definition, synonym, soil parent
    and UNGROUNDED/REVIEWED lifecycle are preserved.
  accessed_at: '2026-12-10T20:21:54Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9;
    Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure
    4a
  summary: Five site composites of pooled shallow floodplain cores were tested in
    laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates.
    This is an experimental water-addition response in constructed streamside soil,
    not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen
    flux. The source disagrees on the post-flood date; no exact elapsed interval is
    inferred.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0105149
  locator: Manis et al. 2014, PMID 25171209; original publisher XML Study Site and
    Experimental Design and Flood Experiment; publisher Methods also inspected through
    Tavily
  summary: The study distinguishes riparian-bench soil outside the channel from channel
    sediments. Its three-day flooding intervention did not yield significant flooded-versus-control
    pairwise denitrification or nosZ/16S responses. It supports material context and
    limits generalization; no positive causal edge is derived from its abstract wording.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: a1bfd81b8f01078c82ccba153d4b29a5124a7ab7f25b2142e101fd494eddd9da
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/
  locator: Exact CBORG Valency PMID/DOI lookups and returned titles
  summary: PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668.
    The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper
    chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 2b595836b360b979f05050902847228d2c3d970455cf77e33b541d7efa0017e7
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2409
  locator: New issue body and OPEN-state readback
  summary: 'Issue #2409 records the exact unrelated citation pair. Both complete note
    fields require replacement of that pair; changing only the PMID would retain an
    irrelevant source.'
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T201559Z-riverside-soil-causal-and-citation-audit/review.yaml
  locator: Preceding finding F1 and its exact target
  summary: The prior unrelated-reference finding is reassessed against the applied
    source and generated bytes; no broader definition completion is inferred.
  accessed_at: '2026-12-10T20:21:54Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil at a river margin
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain the minted soil-material identity and soil parent. The inspected
    sources distinguish lateral floodplain or riparian soil from the stream channel.
    The existing definition also mentions alluvial deposition, water-table fluctuations
    and vegetation; these experiments do not independently establish every clause
    for the whole habitat class.
- assessment_id: A2
  area: evidence
  topic: Irrelevant reference pair
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: 'Both maintained notes now identify the replacement sources explicitly
    as riparian-soil context. The exact unrelated pair is removed from this target
    and its generated page. Every other source-table cell is retained. Issue #2409
    remains open.'
- assessment_id: A3
  area: graph
  topic: Within-date stream-water assay response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E2
  - E3
  summary: The applied context edge and measured increase retain the constructed-floodplain,
    pooled-site and redox-optimized assay boundaries. Moisture, nitrate, other nutrients
    and water-borne organisms are not isolated. Manis provides a separate null pairwise
    flooding comparison and does not overturn the narrower Roley assay result.
findings:
- finding_id: F1
  issue_key: gold-c520027f8e-riverside-unrelated-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Riverside-soil curation notes cite unrelated surgery and chemistry papers
  description: The decision and term-request notes pair PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370.
    These resolve to two different, irrelevant publications. The unrelated pair is
    propagated into generated curation history.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  field_paths:
  - curation_history.changes
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source citation note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source citation note
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: Neither cited identifier supports the native habitat context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2409
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T201559Z-riverside-soil-causal-and-citation-audit
    finding_id: F1
  disposition_reason: 'Both exact maintained note occurrences now cite inspected riparian-soil
    evidence. Native regeneration and site/term-request outputs preserve the replacement.
    This resolves the local unrelated-reference finding only; issue #2409 stays open,
    full definition support remains partial and publication prerequisites remain unmet.'
actions: []
limitations:
- Same-agent review, not independent peer review.
- A one-stream laboratory contrast does not establish a universal effect of river
  flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not
  additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide
  emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results
  and Figure 4a identify July. This unresolved inconsistency does not alter the within-date
  contrast; no exact post-flood duration is asserted.
- The text reports P < 0.02 for the selected pairwise comparisons; Figure 4 caption
  states a letter threshold P < 0.01. The graph uses the text threshold and does not
  infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported
  by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with
  Drive publication pending. Its original query-bearing download URL is retained privately;
  the library field uses the canonical DOI because query URLs are refused. Three public
  Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload
  was attempted; no shared-source status is claimed. Selected pages and figure were
  inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and
  biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion
  is unavailable.
- Default whitespace diagnostics flag preserved empty terminal TSV columns in four
  changed decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base 9eeccb526aa43418f27491b1fab8f3a3a588b02b
  before this follow-up commit.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2409
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T201559Z-riverside-soil-causal-and-citation-audit
  relationship: Applies the assay graph and resolves unrelated-citation finding F1
    locally
```
