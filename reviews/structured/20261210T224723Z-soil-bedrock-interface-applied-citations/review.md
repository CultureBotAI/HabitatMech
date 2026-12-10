# Soil-bedrock interface: applied citation repairs with causal gap retained

- Review: 20261210T224723Z-soil-bedrock-interface-applied-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:34:38Z
- Finished UTC: 2026-12-10T22:47:23Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Both soil-bedrock citation notes now reference the inspected Arizona field study. All scientific record fields are unchanged; only projected citation history changes. No causal graph was added because the inspected evidence does not discriminate an interface-specific microbial mechanism. The saprolite neighbor and complete publication QC remain pending.

## Scope And Provenance

Whole actual forced canary, two exact citation-note repairs, two append-only histories and generated products.

Selection: Application of the preceding soil-bedrock scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 679adff13c23fae000e8e85a67ad3fcf9eb2b736.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.1d9982b7bf | Forced canary, strict target, exact 3209-record reproduction, 181 overlays/196 graphs, 1098 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, unchanged semantic inputs, term-request and generated-site checks passed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.1d9982b7bf | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |
| overlays | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 f1b6498694431410cf49e5cb909824c6cf3ec057ba66350e2ee4aa70b522bb34. |
| history | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 5c34e4fe856d5b5074b9ecb086f257cc7b8794c3837b5528e1e2fb9f83f79285. |
| affected-tests | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 01bce2aa32390b409e5dc8f2c870ac8c31ae7cb42ed208b9492370483a673ff4. 37 passed in 122.75s (0:02:02) |
| lint | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 ad22c50b65b6d6e2aa3a725bfd482e71d565b833178e2efbbfe7fdf899b13dbd. |
| evidence | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 dfc9d3ed580ecf1fb8dd77d731b4c20f45e2180c286229e8350d710531972532. |
| generated-site | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 8a8ead1f8b464f9dd9803723c1f3ec3915abaf260197a1647cfcbbd44569d65f. |
| term-requests | passed | True | habitatmech:GOLD.1d9982b7bf | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard whitespace diagnostics | failed | True | habitatmech:GOLD.1d9982b7bf | Current default check flags original empty terminal fields in decisions.tsv row 282; trusted-base check flags thirteen such rows. Exact cell checks preserve those columns. Diagnostics outside the table and a table-only diagnostic with end-of-line blank detection disabled pass; no clean default check claimed. |

## Scientific And Domain Assessments

### Soil-bedrock contact

identity: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Retain the source mint, critical-zone contact definition, exact synonym and broader environmental-system parent. The source biome is contextual; no whole host or triad value is promoted to habitat identity.

### Citation repair

evidence: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Both soil notes now identify DOI10.1029/2019JG005216 as an Arizona forest soil-bedrock field study. All other cells and the distinct saprolite neighbor are preserved.

### Causality and habitat transfer

graph: unknown. Targets: habitatmech:GOLD.1d9982b7bf.

No graph is selected. Seasonal gas/weathering covariation and model assumptions do not isolate microbial causation. Qualitative BART responses do not establish an in situ weathering rate or exclusive mechanism. The demonstrated iron-reducer cultures come from upper toeslope soils and cannot be assigned to the interface.

### Remaining evidence

completeness: unknown. Targets: habitatmech:GOLD.1d9982b7bf.

An interface-matched manipulation, tracer or otherwise discriminating mechanistic study remains needed. This bounded search does not prove that no suitable study exists. Taxon/protein examples and broader interface mechanisms are uncurated.

## Findings

### F1: Both soil-bedrock notes cite unrelated publications

major / resolved / confirmed; issue key: gold-1d9982b7bf-unrelated-interface-citations.

The PMID identifies a kidney paper and the DOI a manure/larval-gut paper. Neither supports the critical-zone habitat definition.

Disposition: The two soil citation notes and their generated projections are locally repaired. Issue2439 remains open for the separate saprolite notes, definition claim and publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Whole actual canary, two exact notes cells and two append-only histories | supports | Only projected curation_history changes. Each maintained table changes one soil-bedrock notes cell. Identity, definition, exact synonym, environmental-system parent, REPLACE mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle are preserved. The saprolite neighbor is byte-identical to the application base. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/27528551/; Exact Valency PMID lookup | supports | The stored PMID is a podocyte costimulatory-receptor paper with DOI 10.1016/j.kint.2016.06.022, unrelated to the habitat. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/27458785/; Exact Valency metadata and DOI match | supports | The stored DOI 10.1038/ismej.2016.103 is a swine-manure and housefly-larva resistome paper, unrelated to the interface. |
| E4 | https://doi.org/10.1029/2019JG005216; Original institutional PDF pages 1–17: cover and complete main text; figures not visually inspected | supports | Four Arizona forest pedons were instrumented through soil-bedrock interfaces at 60–115 cm. Natural seasonal observations support the habitat context. Gas-derived pH/DIC, assumed apparent respiratory quotients and weathering partition estimates do not experimentally identify a microbial causal pathway. |
| E5 | https://czo-archive.criticalzone.org/images/national/associated-files/Shale%20Hills/Yesavage_final.pdf; 2014 dissertation chapter 2: full Methods/Results, selected Discussion and full Conclusions; Figure C-3 PDF page 199 visually inspected | supports | BART responses document iron-related organisms near the Shale Hills interface. Confirmed iron-reducer cultures are from upper toeslope soils, not the interface. Two competing isotope-fractionation mechanisms remain. The dissertation is cited as its own version, not silently equated with the unavailable final 2012 article. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2439; Complete body and OPEN-state readback | supports | Four mismatched citation notes span soil-bedrock and saprolite-bedrock records. Only the two soil notes are selected for correction. |
| E7 | reviews/structured/20261210T223210Z-soil-bedrock-interface-evidence-audit/review.yaml; Predecessor F1 and exact maintained note repairs | supports | Both soil citation pairs are replaced in maintained inputs and generated products. The predecessor is immutable; the saprolite neighbor and causal graph evidence gap remain pending. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The requested causal graph remains evidence-limited. No optional graph, taxon or protein is fabricated to fill coverage.
- Olshansky2019 is observational; the displayed 60-cm gas series is not automatically an interface measurement. pH/DIC and CO2-sink partition estimates depend on stated calculations and assumptions. Figures were not visually reviewed and supplementary data were not acquired.
- The dissertation was inspected in selected relevant sections, not all 223 pages. It is not asserted byte-equivalent to the final 2012 paper. Chapter 2 Methods mispoints the culture result to Table C-3, which actually reports Fe/Cr; the relevant culture results are in Figure C-3. The BART panel dates and Methods differ, and no quantitative BART result is curated.
- The final Yesavage2012 article was not acquired: library retrieval failed generically and the native ladder reported unavailable access in the invoked process. A local author-request draft was not sent.
- The CCBY4 original Olshansky PDF and two public metadata responses are verified durable library imports with Drive publication pending, exit 2; they are not called shared. The copyrighted dissertation stays private; no upload attempted.
- Before saving the first audit, ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy review roots found no existing direct target overlay or review there. That bounded pre-application result is not a present-day or repository-wide absence claim.
- The saprolite neighbor remains unchanged and has two citation mismatches plus an unverified iron/sulfur chemolithoautotroph definition clause under issue 2439.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- Default whitespace diagnostics flag original terminal empty TSV fields in thirteen changed decision rows across the branch; those columns were preserved.
- All3209 semantic input bytes are unchanged; the existing verified map bundle was retained.
- Working-tree hashes were captured at base 679adff13c23fae000e8e85a67ad3fcf9eb2b736 before the follow-up commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T224723Z-soil-bedrock-interface-applied-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil-bedrock interface: applied citation repairs with causal gap retained'
started_at: '2026-12-10T22:34:38Z'
finished_at: '2026-12-10T22:47:23Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Both soil-bedrock citation notes now reference the inspected Arizona field
  study. All scientific record fields are unchanged; only projected citation history
  changes. No causal graph was added because the inspected evidence does not discriminate
  an interface-specific microbial mechanism. The saprolite neighbor and complete publication
  QC remain pending.
source:
  git_revision: 679adff13c23fae000e8e85a67ad3fcf9eb2b736
  state: working_tree
  inputs:
  - path: curation/decisions.tsv
    sha256: 3d331c99eb7c16f6c6de106930b9e317085ed32e62bc524d140571ab67969cf2
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: 66a9b6fe338355f836b7abb64ecf845227f5adf938dd7775767c9cd9e390fa9b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: ba754892a82ff1c40f209987f1466c3a1bf8ac2def5c25dd4067da55052ccdd4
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
  - path: history/other/soil_bedrock_interface/2026-12-10T223454Z-codex-gpt-6-f55273.yaml
    sha256: c747211da7397abf38e0bfac706d0b7e996bb2a13b3a04bdca74bb402d00d376
    role: context
  - path: history/other/soil_bedrock_interface/2026-12-10T223456Z-codex-gpt-6-0b6f43.yaml
    sha256: 8030b0a5e887814d9ca627eb30e991a4de197ca68c02cea16e9f79a9d42a2962
    role: context
  - path: reviews/structured/20261210T223210Z-soil-bedrock-interface-evidence-audit/review.yaml
    sha256: c9ceb383b91f005e4ad8ce44b18d4338e72f405457dc64d80edc8a70ae24ff59
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.1d9982b7bf
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  label: soil-bedrock interface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, curation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Inspected source, curation or generator input
scope:
  description: Whole actual forced canary, two exact citation-note repairs, two append-only
    histories and generated products.
  selection: Application of the preceding soil-bedrock scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1d9982b7bf
  exclusions:
  - target: habitatmech:GOLD.e69b79f3ef saprolite-bedrock interface
    reason: Whole neighboring record and native source context inspected to identify
      shared wrong citations. Its distinct deep weathering-front habitat, chemolithoautotroph
      definition claim and graph require separate assessment; no neighbor mutation
      selected.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Forced canary, strict target, exact 3209-record reproduction, 181 overlays/196
    graphs, 1098 histories, 37 affected tests, ontology, evidence with unchanged exceptions,
    lint, floor, unchanged semantic inputs, term-request and generated-site checks
    passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 f1b6498694431410cf49e5cb909824c6cf3ec057ba66350e2ee4aa70b522bb34.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 5c34e4fe856d5b5074b9ecb086f257cc7b8794c3837b5528e1e2fb9f83f79285.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 01bce2aa32390b409e5dc8f2c870ac8c31ae7cb42ed208b9492370483a673ff4.
    37 passed in 122.75s (0:02:02)
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 ad22c50b65b6d6e2aa3a725bfd482e71d565b833178e2efbbfe7fdf899b13dbd.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/soilbedrock-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 dfc9d3ed580ecf1fb8dd77d731b4c20f45e2180c286229e8350d710531972532.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 8a8ead1f8b464f9dd9803723c1f3ec3915abaf260197a1647cfcbbd44569d65f.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Current default check flags original empty terminal fields in decisions.tsv
    row 282; trusted-base check flags thirteen such rows. Exact cell checks preserve
    those columns. Diagnostics outside the table and a table-only diagnostic with
    end-of-line blank detection disabled pass; no clean default check claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Whole actual canary, two exact notes cells and two append-only histories
  summary: Only projected curation_history changes. Each maintained table changes
    one soil-bedrock notes cell. Identity, definition, exact synonym, environmental-system
    parent, REPLACE mode, zero-count omission and UNGROUNDED/REVIEWED lifecycle are
    preserved. The saprolite neighbor is byte-identical to the application base.
  accessed_at: '2026-12-10T22:47:23Z'
  support: supports
- evidence_id: E2
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27528551/
  locator: Exact Valency PMID lookup
  summary: The stored PMID is a podocyte costimulatory-receptor paper with DOI 10.1016/j.kint.2016.06.022,
    unrelated to the habitat.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
  snapshot_sha256: 0ad30c4fb7bbeec2264a5e4854c606016e7388a22e7637528a0d0b1eea6bd53a
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/27458785/
  locator: Exact Valency metadata and DOI match
  summary: The stored DOI 10.1038/ismej.2016.103 is a swine-manure and housefly-larva
    resistome paper, unrelated to the interface.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
  snapshot_sha256: ba7b543ee4be12156998dd2d9b45298865fdd10e37ec0ffd2e1b255dd2578efc
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2019JG005216
  locator: 'Original institutional PDF pages 1–17: cover and complete main text; figures
    not visually inspected'
  summary: Four Arizona forest pedons were instrumented through soil-bedrock interfaces
    at 60–115 cm. Natural seasonal observations support the habitat context. Gas-derived
    pH/DIC, assumed apparent respiratory quotients and weathering partition estimates
    do not experimentally identify a microbial causal pathway.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
  snapshot_sha256: 032d3b7f5b99f0d3f132e39c69c1d5239c5d47ad1f1fa5559afda26445fa20d0
- evidence_id: E5
  kind: primary_source
  reference: https://czo-archive.criticalzone.org/images/national/associated-files/Shale%20Hills/Yesavage_final.pdf
  locator: '2014 dissertation chapter 2: full Methods/Results, selected Discussion
    and full Conclusions; Figure C-3 PDF page 199 visually inspected'
  summary: BART responses document iron-related organisms near the Shale Hills interface.
    Confirmed iron-reducer cultures are from upper toeslope soils, not the interface.
    Two competing isotope-fractionation mechanisms remain. The dissertation is cited
    as its own version, not silently equated with the unavailable final 2012 article.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
  snapshot_sha256: 5ded191ec84a1c9fcd94b8d9f9fbc33bc7b7c10cf4a2c442c1fbd6f9d0748499
- evidence_id: E6
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2439
  locator: Complete body and OPEN-state readback
  summary: Four mismatched citation notes span soil-bedrock and saprolite-bedrock
    records. Only the two soil notes are selected for correction.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T223210Z-soil-bedrock-interface-evidence-audit/review.yaml
  locator: Predecessor F1 and exact maintained note repairs
  summary: Both soil citation pairs are replaced in maintained inputs and generated
    products. The predecessor is immutable; the saprolite neighbor and causal graph
    evidence gap remain pending.
  accessed_at: '2026-12-10T22:47:23Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Soil-bedrock contact
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E4
  summary: Retain the source mint, critical-zone contact definition, exact synonym
    and broader environmental-system parent. The source biome is contextual; no whole
    host or triad value is promoted to habitat identity.
- assessment_id: A2
  area: evidence
  topic: Citation repair
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: Both soil notes now identify DOI10.1029/2019JG005216 as an Arizona forest
    soil-bedrock field study. All other cells and the distinct saprolite neighbor
    are preserved.
- assessment_id: A3
  area: graph
  topic: Causality and habitat transfer
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E4
  - E5
  summary: No graph is selected. Seasonal gas/weathering covariation and model assumptions
    do not isolate microbial causation. Qualitative BART responses do not establish
    an in situ weathering rate or exclusive mechanism. The demonstrated iron-reducer
    cultures come from upper toeslope soils and cannot be assigned to the interface.
- assessment_id: A4
  area: completeness
  topic: Remaining evidence
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E4
  - E5
  summary: An interface-matched manipulation, tracer or otherwise discriminating mechanistic
    study remains needed. This bounded search does not prove that no suitable study
    exists. Taxon/protein examples and broader interface mechanisms are uncurated.
findings:
- finding_id: F1
  issue_key: gold-1d9982b7bf-unrelated-interface-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Both soil-bedrock notes cite unrelated publications
  description: The PMID identifies a kidney paper and the DOI a manure/larval-gut
    paper. Neither supports the critical-zone habitat definition.
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact soil-bedrock item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact soil-bedrock definition notes cell
  rule_id: 'docs/CURATION.md: real cited evidence'
  native_severity: major
  normalization_reason: The authoritative citation pair fails publication identity
    and habitat relevance.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2439
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T223210Z-soil-bedrock-interface-evidence-audit
    finding_id: F1
  disposition_reason: The two soil citation notes and their generated projections
    are locally repaired. Issue2439 remains open for the separate saprolite notes,
    definition claim and publication prerequisites.
actions: []
limitations:
- Same-agent review, not independent peer review.
- The requested causal graph remains evidence-limited. No optional graph, taxon or
  protein is fabricated to fill coverage.
- Olshansky2019 is observational; the displayed 60-cm gas series is not automatically
  an interface measurement. pH/DIC and CO2-sink partition estimates depend on stated
  calculations and assumptions. Figures were not visually reviewed and supplementary
  data were not acquired.
- The dissertation was inspected in selected relevant sections, not all 223 pages.
  It is not asserted byte-equivalent to the final 2012 paper. Chapter 2 Methods mispoints
  the culture result to Table C-3, which actually reports Fe/Cr; the relevant culture
  results are in Figure C-3. The BART panel dates and Methods differ, and no quantitative
  BART result is curated.
- 'The final Yesavage2012 article was not acquired: library retrieval failed generically
  and the native ladder reported unavailable access in the invoked process. A local
  author-request draft was not sent.'
- The CCBY4 original Olshansky PDF and two public metadata responses are verified
  durable library imports with Drive publication pending, exit 2; they are not called
  shared. The copyrighted dissertation stays private; no upload attempted.
- Before saving the first audit, ignored-inclusive exact ID/label/slug searches in
  maintained overlays and native/legacy review roots found no existing direct target
  overlay or review there. That bounded pre-application result is not a present-day
  or repository-wide absence claim.
- The saprolite neighbor remains unchanged and has two citation mismatches plus an
  unverified iron/sulfur chemolithoautotroph definition clause under issue 2439.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- Default whitespace diagnostics flag original terminal empty TSV fields in thirteen
  changed decision rows across the branch; those columns were preserved.
- All3209 semantic input bytes are unchanged; the existing verified map bundle was
  retained.
- Working-tree hashes were captured at base 679adff13c23fae000e8e85a67ad3fcf9eb2b736
  before the follow-up commit.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2439
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T223210Z-soil-bedrock-interface-evidence-audit
  relationship: Locally resolves the two soil citation-note occurrences of F1; retains
    the causal evidence gap
```
