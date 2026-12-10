# Geothermal field soil: applied isotope graph and citation repairs

- Review: 20261210T204605Z-geothermal-soil-applied-isotope-and-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:40:53Z
- Finished UTC: 2026-12-10T20:46:05Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The two-edge graph preserves the experimentally supported methane-dependent isotope-incorporation comparison. Both maintained notes now cite the inspected geothermal-soil source, resolving the local unrelated-reference finding. Source and identity fields are preserved. Definition steam/gas clauses and full publication QC remain incomplete.

## Scope And Provenance

Whole actual geothermal-soil record, both applied edges, exact note repairs and the sole affected target of predecessor F1.

Selection: Application from the preceding scientific audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e498d89f6ac5feb8ef2143b8b373b2b876e0cbe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.df411b28d5 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml | generated | geothermal field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.df411b28d5 | Actual forced canary, strict target, exact 3210-record reproduction, 174 overlays/189 graphs, 1072 histories, 37 affected tests, ontology, evidence with unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site checks passed. Initial overlay/history inputs remain byte-identical; those gates were not unnecessarily repeated. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.df411b28d5 | The retained-base publication prerequisite remains blocked. No full-QC or whole-corpus scientific pass is claimed. |
| overlays | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 3d841576bfcf293492549c277743523793014cd37c71b4c3edb39ea0952b2f92. |
| history | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 c44de9ee1accf1cc482118a32f3ef841fb3868173fba38438666e03abae02e43. |
| affected-tests | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 9d962e4eb1e59939d303932c3d4720014aada113d9a458af21dd15129c2dd8e6. 37 passed in 47.47s |
| lint | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 57995916c55eb129142e46927e80f75cd6720d5a8650b56e4cf93a1c0a114b7c. |
| evidence | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 09863a02f1ecbffab0112ae23aafae0f66342e0576d39f0d229d1a7d3644a29e. |
| generated-site | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 09cfa205d80b0c7f2d545ff3bbe49c1f8b9b2b47a7506cf54bf2cc9d35788612. |
| term-requests | passed | True | habitatmech:GOLD.df411b28d5 | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Standard diff whitespace diagnostics | failed | True | habitatmech:GOLD.df411b28d5 | Current diff flags decisions.tsv row 1255; trusted-base diff also flags prior rows 171, 889, 1117, 1304, 1339 and 1371. Original empty terminal fields are preserved and exact table-cell comparisons show notes-only repairs. Default checks outside the table pass; table-only checking with end-of-line blank detection disabled also passes. No clean default result is claimed. |

## Scientific And Domain Assessments

### Geothermal soil material

identity: supported. Targets: habitatmech:GOLD.df411b28d5.

Retain the minted soil-material identity and soil parent. The original source directly samples acidic heated geothermal soil. Steam exposure and acidic-gas clauses in the existing definition are not independently established for all habitat members by this experiment.

### Unrelated reference pair

evidence: supported. Targets: habitatmech:GOLD.df411b28d5.

Both maintained notes now identify the replacement source explicitly as geothermal-soil context. The exact unrelated pair is removed from this target and its generated page. Every other source-table cell is retained. Issue #2413 remains open.

### Methane-dependent isotope incorporation

graph: supported. Targets: habitatmech:GOLD.df411b28d5.

Two soil depth samples were assayed at 45 and 55 degrees C with duplicate incubations. Methane addition with labeled carbon dioxide shifts relative pmoA DNA density compared with labeled carbon dioxide alone. This is evidence of carbon incorporation under laboratory conditions, not a quantitative rate, gene-expression effect or identified protein mechanism. Whole-community heavy-fraction assignments can include other autotrophs and cross-feeding.

## Findings

### F1: Geothermal-soil notes cite unrelated RSV and lake studies

major / resolved / confirmed; issue key: gold-df411b28d5-geothermal-unrelated-citations.

The decision and term-request notes pair PMID 25609811 and DOI 10.1038/ismej.2014.254. These resolve to two different publications outside the soil context and propagate into generated history.

Disposition: Both exact maintained note occurrences now cite inspected geothermal-soil evidence. Native regeneration and site/term-request outputs preserve the replacement. This resolves the local unrelated-reference finding only; issue #2413 stays open, full definition support remains partial and publication prerequisites remain unmet.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/geothermal_field__9caac2d8.yaml; Complete actual canary, maintained overlay and notes, three append-only histories and regenerated site/term-request products | supports | Only causal_graphs and curation_history change in the record. Each maintained table changes exactly one notes cell. All other cells, one ORGANISM assertion, two source nodes, absence of exact-path biosample/triad context, definition, synonym, soil parent and UNGROUNDED/REVIEWED lifecycle are preserved. |
| E2 | https://doi.org/10.3389/fmicb.2012.00303; Sharp, Stott and Dunfield 2012, PMID 22912630; original publisher XML entire Methods and Results including Table 1; original Figure 2 visually inspected | supports | Two geothermal-soil depth samples were incubated in duplicate with labeled carbon dioxide and methane or without methane. The methane-containing treatment shifted the verrucomicrobial pmoA DNA profile toward higher density; the no-methane comparison showed little or no shift. The source supports substrate-dependent carbon assimilation in this assay, not field temperature causality, absolute abundance, transcription or a protein-instance mechanism. |
| E3 | https://www.frontiersin.org/files/Articles/29579/xml-images/fmicb-03-00303-g0002.webp; Figure 2A TIK4 and 2B TIK5, original publisher image and XML caption | supports | Unlabeled methane plus labeled carbon dioxide shifts the normalized DNA profile to heavier fractions than labeled carbon dioxide alone. Each profile is normalized to its own maximum; points are technical qPCR duplicate means and one representative incubation is shown from duplicate experiments. No effect size or P value is inferred from the plot. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/25609811/; https://pubmed.ncbi.nlm.nih.gov/25575307/; Exact CBORG Valency identifier lookups, titles, abstracts and returned DOIs | supports | PMID 25609811 is an RSV whole-genome epidemiology study, DOI 10.1128/JVI.03391-14. DOI 10.1038/ismej.2014.254 identifies a sulfurous-lake metagenomic study, PMID 25575307. Neither supplies geothermal-soil evidence. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2413; Issue #2413, complete body and OPEN-state readback | supports | The finding records the two unrelated references and requires replacing the pair in both maintained note cells while preserving every other cell. |
| E6 | reviews/structured/20261210T203951Z-geothermal-soil-isotope-and-citation-audit/review.yaml; Preceding finding F1 and its exact target | supports | The prior unrelated-reference finding is reassessed against the applied source and generated bytes; no broader definition completion is inferred. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- TIK4 and TIK5 are two depth samples from one geothermal area, not independent geothermal-field replicates. Incubations were duplicated; technical qPCR replicates do not add biological replication.
- Methane was supplied at 10 percent headspace with 10 percent labeled carbon dioxide. This does not establish environmental gas concentrations or a field carbon budget.
- The 14-day and more-than-95-percent methane-consumption endpoint applies to the methane incubations; no methane consumption is assigned to the no-methane control.
- Relative DNA density profiles were normalized separately; neither absolute cell number nor pmoA expression is measured. No formal comparison P value or fixation-rate magnitude is reported for the selected response.
- No isolate species, gene accession or protein instance is assigned from environmental qPCR or partial 16S similarity. The culture V4 experiment is not substituted for the soil experiment.
- The original entire Methods and Results, Table 1 and Figure 2 were inspected. The full Discussion, supplementary data and all cited articles were not comprehensively reviewed.
- The original XML carries verified CC BY 3.0; its library import is locally durable with Drive publication pending, exit 2. Three exact Valency metadata objects are also durable and pending. Initial sandboxed CLI import attempts failed before receipt creation; authorized calls returned verified local receipts. No shared status is claimed.
- Full underlying GOLD organism, genome and sample inventories were not reanalyzed. Missing exact-path biosample and triad context is a bounded inventory observation.
- Existing definition steam and acidic-gas clauses remain incompletely assessed; comprehensive scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion is unavailable.
- Default whitespace diagnostics flag preserved empty terminal TSV columns in seven changed decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base 1e498d89f6ac5feb8ef2143b8b373b2b876e0cbe before this follow-up commit.
- The original Figure 2 has a verified durable local library import under CC BY 3.0, with Drive publication pending, exit 2.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T204605Z-geothermal-soil-applied-isotope-and-citations
kind: record
repository: CultureBotAI/HabitatMech
title: 'Geothermal field soil: applied isotope graph and citation repairs'
started_at: '2026-12-10T20:40:53Z'
finished_at: '2026-12-10T20:46:05Z'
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
summary: The two-edge graph preserves the experimentally supported methane-dependent
  isotope-incorporation comparison. Both maintained notes now cite the inspected geothermal-soil
  source, resolving the local unrelated-reference finding. Source and identity fields
  are preserved. Definition steam/gas clauses and full publication QC remain incomplete.
source:
  git_revision: 1e498d89f6ac5feb8ef2143b8b373b2b876e0cbe
  state: working_tree
  inputs:
  - path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    sha256: 48562c7b36270afa4cb4f27cf03e5aa1c737a0fdddf89f8eb421d15e95aea523
    role: context
  - path: curation/decisions.tsv
    sha256: 7e97775708536fb9bf871eb12397dcd5eb93c1f84250dd2300773188c140ff7b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: d0a426a0e078d195302446ee2a46943e6c4decc702a5400cb9d65aba13f7a954
    role: context
  - path: curation/term_requests.tsv
    sha256: 7f048a1bca8f24aab83b7215ba855333320efae2559f2f9f98d52bef2911feaf
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
    sha256: 28ac2f22ccf85140b9f872a82f38a70ac54da86c8732127e247a4d2d5e827e88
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
  - path: reviews/structured/20261210T203951Z-geothermal-soil-isotope-and-citation-audit/review.yaml
    sha256: 39874a90e68037577f1905169a9f5669ba95192cbfc7aaa4a4c2f95b1cb54fd6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.df411b28d5
  path: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  label: geothermal field soil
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
    path: curation/causal_graphs/geothermal_field__9caac2d8.yaml
    role: Maintained mechanism overlay
scope:
  description: Whole actual geothermal-soil record, both applied edges, exact note
    repairs and the sole affected target of predecessor F1.
  selection: Application from the preceding scientific audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.df411b28d5
  exclusions:
  - target: Universal geothermal processes, warming effects, absolute growth or fixation
      rates and specific protein mechanisms
    reason: The selected experiment establishes a bounded substrate-dependent isotope
      response and assay identity.
checks:
- check_id: C1
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Actual forced canary, strict target, exact 3210-record reproduction, 174
    overlays/189 graphs, 1072 histories, 37 affected tests, ontology, evidence with
    unchanged exceptions, lint, floor, semantic bundle, term-request and native generated-site
    checks passed. Initial overlay/history inputs remain byte-identical; those gates
    were not unnecessarily repeated.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: The retained-base publication prerequisite remains blocked. No full-QC
    or whole-corpus scientific pass is claimed.
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 3d841576bfcf293492549c277743523793014cd37c71b4c3edb39ea0952b2f92.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 c44de9ee1accf1cc482118a32f3ef841fb3868173fba38438666e03abae02e43.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 9d962e4eb1e59939d303932c3d4720014aada113d9a458af21dd15129c2dd8e6.
    37 passed in 47.47s
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 57995916c55eb129142e46927e80f75cd6720d5a8650b56e4cf93a1c0a114b7c.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/geothermal-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 09863a02f1ecbffab0112ae23aafae0f66342e0576d39f0d229d1a7d3644a29e.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 09cfa205d80b0c7f2d545ff3bbe49c1f8b9b2b47a7506cf54bf2cc9d35788612.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Standard diff whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.df411b28d5
  summary: Current diff flags decisions.tsv row 1255; trusted-base diff also flags
    prior rows 171, 889, 1117, 1304, 1339 and 1371. Original empty terminal fields
    are preserved and exact table-cell comparisons show notes-only repairs. Default
    checks outside the table pass; table-only checking with end-of-line blank detection
    disabled also passes. No clean default result is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/geothermal_field__9caac2d8.yaml
  locator: Complete actual canary, maintained overlay and notes, three append-only
    histories and regenerated site/term-request products
  summary: Only causal_graphs and curation_history change in the record. Each maintained
    table changes exactly one notes cell. All other cells, one ORGANISM assertion,
    two source nodes, absence of exact-path biosample/triad context, definition, synonym,
    soil parent and UNGROUNDED/REVIEWED lifecycle are preserved.
  accessed_at: '2026-12-10T20:46:05Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2012.00303
  locator: Sharp, Stott and Dunfield 2012, PMID 22912630; original publisher XML entire
    Methods and Results including Table 1; original Figure 2 visually inspected
  summary: Two geothermal-soil depth samples were incubated in duplicate with labeled
    carbon dioxide and methane or without methane. The methane-containing treatment
    shifted the verrucomicrobial pmoA DNA profile toward higher density; the no-methane
    comparison showed little or no shift. The source supports substrate-dependent
    carbon assimilation in this assay, not field temperature causality, absolute abundance,
    transcription or a protein-instance mechanism.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: eea333adc545b90f982f5c7037d8e13ead849e3a716f92d2c31472c989e0db6d
- evidence_id: E3
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/29579/xml-images/fmicb-03-00303-g0002.webp
  locator: Figure 2A TIK4 and 2B TIK5, original publisher image and XML caption
  summary: Unlabeled methane plus labeled carbon dioxide shifts the normalized DNA
    profile to heavier fractions than labeled carbon dioxide alone. Each profile is
    normalized to its own maximum; points are technical qPCR duplicate means and one
    representative incubation is shown from duplicate experiments. No effect size
    or P value is inferred from the plot.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: ad41ea8eb7651438df6010e4b3f641d40f76292f49b7e5048311f3bf79174076
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/25609811/; https://pubmed.ncbi.nlm.nih.gov/25575307/
  locator: Exact CBORG Valency identifier lookups, titles, abstracts and returned
    DOIs
  summary: PMID 25609811 is an RSV whole-genome epidemiology study, DOI 10.1128/JVI.03391-14.
    DOI 10.1038/ismej.2014.254 identifies a sulfurous-lake metagenomic study, PMID
    25575307. Neither supplies geothermal-soil evidence.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
  snapshot_sha256: eab1294dfa54e99382b90a0e5209da0dbad85945abe012933112f1ca3d93df15
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2413
  locator: 'Issue #2413, complete body and OPEN-state readback'
  summary: The finding records the two unrelated references and requires replacing
    the pair in both maintained note cells while preserving every other cell.
  accessed_at: '2026-12-10T20:39:51Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T203951Z-geothermal-soil-isotope-and-citation-audit/review.yaml
  locator: Preceding finding F1 and its exact target
  summary: The prior unrelated-reference finding is reassessed against the applied
    source and generated bytes; no broader definition completion is inferred.
  accessed_at: '2026-12-10T20:46:05Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Geothermal soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  summary: Retain the minted soil-material identity and soil parent. The original
    source directly samples acidic heated geothermal soil. Steam exposure and acidic-gas
    clauses in the existing definition are not independently established for all habitat
    members by this experiment.
- assessment_id: A2
  area: evidence
  topic: Unrelated reference pair
  outcome: supported
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: 'Both maintained notes now identify the replacement source explicitly as
    geothermal-soil context. The exact unrelated pair is removed from this target
    and its generated page. Every other source-table cell is retained. Issue #2413
    remains open.'
- assessment_id: A3
  area: graph
  topic: Methane-dependent isotope incorporation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.df411b28d5
  evidence_ids:
  - E2
  - E3
  summary: Two soil depth samples were assayed at 45 and 55 degrees C with duplicate
    incubations. Methane addition with labeled carbon dioxide shifts relative pmoA
    DNA density compared with labeled carbon dioxide alone. This is evidence of carbon
    incorporation under laboratory conditions, not a quantitative rate, gene-expression
    effect or identified protein mechanism. Whole-community heavy-fraction assignments
    can include other autotrophs and cross-feeding.
findings:
- finding_id: F1
  issue_key: gold-df411b28d5-geothermal-unrelated-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Geothermal-soil notes cite unrelated RSV and lake studies
  description: The decision and term-request notes pair PMID 25609811 and DOI 10.1038/ismej.2014.254.
    These resolve to two different publications outside the soil context and propagate
    into generated history.
  target_ids:
  - habitatmech:GOLD.df411b28d5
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
  normalization_reason: Neither identifier supports the native geothermal-soil context.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2413
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T203951Z-geothermal-soil-isotope-and-citation-audit
    finding_id: F1
  disposition_reason: 'Both exact maintained note occurrences now cite inspected geothermal-soil
    evidence. Native regeneration and site/term-request outputs preserve the replacement.
    This resolves the local unrelated-reference finding only; issue #2413 stays open,
    full definition support remains partial and publication prerequisites remain unmet.'
actions: []
limitations:
- Same-agent review, not independent peer review.
- TIK4 and TIK5 are two depth samples from one geothermal area, not independent geothermal-field
  replicates. Incubations were duplicated; technical qPCR replicates do not add biological
  replication.
- Methane was supplied at 10 percent headspace with 10 percent labeled carbon dioxide.
  This does not establish environmental gas concentrations or a field carbon budget.
- The 14-day and more-than-95-percent methane-consumption endpoint applies to the
  methane incubations; no methane consumption is assigned to the no-methane control.
- Relative DNA density profiles were normalized separately; neither absolute cell
  number nor pmoA expression is measured. No formal comparison P value or fixation-rate
  magnitude is reported for the selected response.
- No isolate species, gene accession or protein instance is assigned from environmental
  qPCR or partial 16S similarity. The culture V4 experiment is not substituted for
  the soil experiment.
- The original entire Methods and Results, Table 1 and Figure 2 were inspected. The
  full Discussion, supplementary data and all cited articles were not comprehensively
  reviewed.
- The original XML carries verified CC BY 3.0; its library import is locally durable
  with Drive publication pending, exit 2. Three exact Valency metadata objects are
  also durable and pending. Initial sandboxed CLI import attempts failed before receipt
  creation; authorized calls returned verified local receipts. No shared status is
  claimed.
- Full underlying GOLD organism, genome and sample inventories were not reanalyzed.
  Missing exact-path biosample and triad context is a bounded inventory observation.
- Existing definition steam and acidic-gas clauses remain incompletely assessed; comprehensive
  scientific completion is partial.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion
  is unavailable.
- Default whitespace diagnostics flag preserved empty terminal TSV columns in seven
  changed decision rows across the branch. No fields were stripped to hide the diagnostic.
- Exact working-tree hashes attest applied bytes at base 1e498d89f6ac5feb8ef2143b8b373b2b876e0cbe
  before this follow-up commit.
- The original Figure 2 has a verified durable local library import under CC BY 3.0,
  with Drive publication pending, exit 2.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2413
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T203951Z-geothermal-soil-isotope-and-citation-audit
  relationship: Applies the assay graph and resolves unrelated-citation finding F1
    locally
```
