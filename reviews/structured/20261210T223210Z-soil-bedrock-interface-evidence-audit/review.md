# Soil-bedrock interface: citation repair and causal evidence limits

- Review: 20261210T223210Z-soil-bedrock-interface-evidence-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T22:32:10Z
- Finished UTC: 2026-12-10T22:32:10Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The soil-bedrock habitat identity is supported by an inspected Arizona field study, but both maintained citation notes are unrelated. Correct those two notes. The inspected field associations and iron-related culture assays do not justify a causal interface mechanism graph; retain an explicit evidence gap.

## Scope And Provenance

Whole soil-bedrock record and every contributing source concept, authoritative inputs, and bounded searches for causal evidence.

Selection: Next soil-priority record without a maintained causal overlay.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base de06b97c94133450d683722ec673dd9c7dc86b32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.1d9982b7bf | One whole record; zero structural errors. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.1d9982b7bf | Retained-base publication prerequisite remains blocked; no full QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Soil-bedrock contact

identity: supported. Targets: habitatmech:GOLD.1d9982b7bf.

Retain the source mint, critical-zone contact definition, exact synonym and broader environmental-system parent. The source biome is contextual; no whole host or triad value is promoted to habitat identity.

### Citation repair

evidence: concern. Targets: habitatmech:GOLD.1d9982b7bf.

Replace the exact incorrect pair in each soil notes cell with DOI 10.1029/2019JG005216, labeled as an Arizona forest soil-bedrock field study. Preserve every other cell and the neighbor.

### Causality and habitat transfer

graph: unknown. Targets: habitatmech:GOLD.1d9982b7bf.

No graph is selected. Seasonal gas/weathering covariation and model assumptions do not isolate microbial causation. Qualitative BART responses do not establish an in situ weathering rate or exclusive mechanism. The demonstrated iron-reducer cultures come from upper toeslope soils and cannot be assigned to the interface.

### Remaining evidence

completeness: unknown. Targets: habitatmech:GOLD.1d9982b7bf.

An interface-matched manipulation, tracer or otherwise discriminating mechanistic study remains needed. This bounded search does not prove that no suitable study exists. Taxon/protein examples and broader interface mechanisms are uncurated.

## Findings

### F1: Both soil-bedrock notes cite unrelated publications

major / open / confirmed; issue key: gold-1d9982b7bf-unrelated-interface-citations.

The PMID identifies a kidney paper and the DOI a manure/larval-gut paper. Neither supports the critical-zone habitat definition.

## Recommended Actions And Acceptance Checks

### A1

Repair two soil citation notes with append-only history and regenerate the record, preserving scientific identity.

- Only the two exact notes cells change.
- Inspect a forced canary before full regeneration.
- Verify strict target, corpus reproduction, affected validation and generated site.
- Save a follow-up disposition; do not count citation repair as a new causal graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Whole record; GOLD raw row 1720; decision row 282; term request row 278 | supports | Three GOLD nodes share the exact soil-bedrock path; only node 6081 is displayed. Raw counts are zero and omitted. No exact-path biosample or triad rows occur. REPLACE retains environmental system ENVO:01000254 and suppresses the contextual terrestrial-biome parent. Source mint, definition, exact synonym and UNGROUNDED/REVIEWED lifecycle are retained. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/27528551/; Exact Valency PMID lookup | supports | The stored PMID is a podocyte costimulatory-receptor paper with DOI 10.1016/j.kint.2016.06.022, unrelated to the habitat. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/27458785/; Exact Valency metadata and DOI match | supports | The stored DOI 10.1038/ismej.2016.103 is a swine-manure and housefly-larva resistome paper, unrelated to the interface. |
| E4 | https://doi.org/10.1029/2019JG005216; Original institutional PDF pages 1–17: cover and complete main text; figures not visually inspected | supports | Four Arizona forest pedons were instrumented through soil-bedrock interfaces at 60–115 cm. Natural seasonal observations support the habitat context. Gas-derived pH/DIC, assumed apparent respiratory quotients and weathering partition estimates do not experimentally identify a microbial causal pathway. |
| E5 | https://czo-archive.criticalzone.org/images/national/associated-files/Shale%20Hills/Yesavage_final.pdf; 2014 dissertation chapter 2: full Methods/Results, selected Discussion and full Conclusions; Figure C-3 PDF page 199 visually inspected | supports | BART responses document iron-related organisms near the Shale Hills interface. Confirmed iron-reducer cultures are from upper toeslope soils, not the interface. Two competing isotope-fractionation mechanisms remain. The dissertation is cited as its own version, not silently equated with the unavailable final 2012 article. |
| E6 | https://github.com/CultureBotAI/HabitatMech/issues/2439; Complete body and OPEN-state readback | supports | Four mismatched citation notes span soil-bedrock and saprolite-bedrock records. Only the two soil notes are selected for correction. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- The requested causal graph remains evidence-limited. No optional graph, taxon or protein is fabricated to fill coverage.
- Olshansky2019 is observational; the displayed 60-cm gas series is not automatically an interface measurement. pH/DIC and CO2-sink partition estimates depend on stated calculations and assumptions. Figures were not visually reviewed and supplementary data were not acquired.
- The dissertation was inspected in selected relevant sections, not all 223 pages. It is not asserted byte-equivalent to the final 2012 paper. Chapter 2 Methods mispoints the culture result to Table C-3, which actually reports Fe/Cr; the relevant culture results are in Figure C-3. The BART panel dates and Methods differ, and no quantitative BART result is curated.
- The final Yesavage2012 article was not acquired: library retrieval failed generically and the native ladder reported unavailable access in the invoked process. A local author-request draft was not sent.
- The CCBY4 original Olshansky PDF and two public metadata responses are verified durable library imports with Drive publication pending, exit 2; they are not called shared. The copyrighted dissertation stays private; no upload attempted.
- Ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy review roots found no direct current target overlay/review there. That bounded result is not global absence throughout all ignored repository state.
- The saprolite neighbor remains unchanged and has two citation mismatches plus an unverified iron/sulfur chemolithoautotroph definition clause under issue 2439.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force without retry.
- All authoritative input hashes agree with commit de06b97c94133450d683722ec673dd9c7dc86b32.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T223210Z-soil-bedrock-interface-evidence-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil-bedrock interface: citation repair and causal evidence limits'
started_at: '2026-12-10T22:32:10Z'
finished_at: '2026-12-10T22:32:10Z'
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
summary: The soil-bedrock habitat identity is supported by an inspected Arizona field
  study, but both maintained citation notes are unrelated. Correct those two notes.
  The inspected field associations and iron-related culture assays do not justify
  a causal interface mechanism graph; retain an explicit evidence gap.
source:
  git_revision: de06b97c94133450d683722ec673dd9c7dc86b32
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 8709a4d1742576c993257b2241d79970cef2f7fdb8cf69d09e17f364f7c0db39
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 32ec24a3acede7d8800f612226df1f679f3e5ded3dd710b4de0bc4b4ed916e1f
    role: context
  - path: curation/term_requests.tsv
    sha256: dbda93e610f9d0fd7d063c70d8669e1a986055816234d6562a5688b8d3bbb459
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: d4fe459a7bf695b9e6c85d6d969b6a2ab3cb99b7d7597df436b89f7ac09f5570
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
  description: Whole soil-bedrock record and every contributing source concept, authoritative
    inputs, and bounded searches for causal evidence.
  selection: Next soil-priority record without a maintained causal overlay.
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
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/soil_bedrock_interface.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: One whole record; zero structural errors.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Retained-base publication prerequisite remains blocked; no full QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Whole record; GOLD raw row 1720; decision row 282; term request row 278
  summary: Three GOLD nodes share the exact soil-bedrock path; only node 6081 is displayed.
    Raw counts are zero and omitted. No exact-path biosample or triad rows occur.
    REPLACE retains environmental system ENVO:01000254 and suppresses the contextual
    terrestrial-biome parent. Source mint, definition, exact synonym and UNGROUNDED/REVIEWED
    lifecycle are retained.
  accessed_at: '2026-12-10T22:32:10Z'
  support: supports
  snapshot_sha256: 7d7f7c67d1cc1c6e3599fa3976e810dafab406461d2b2c88ca0d0a803ac7a6dc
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
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: Replace the exact incorrect pair in each soil notes cell with DOI 10.1029/2019JG005216,
    labeled as an Arizona forest soil-bedrock field study. Preserve every other cell
    and the neighbor.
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
  status: open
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
actions:
- action_id: A1
  description: Repair two soil citation notes with append-only history and regenerate
    the record, preserving scientific identity.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact soil-bedrock item notes cell
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact soil-bedrock definition notes cell
  generator: src/habitatmech/seed.py; scripts/build_term_requests.py; scripts/render_pages.py
  acceptance_checks:
  - Only the two exact notes cells change.
  - Inspect a forced canary before full regeneration.
  - Verify strict target, corpus reproduction, affected validation and generated site.
  - Save a follow-up disposition; do not count citation repair as a new causal graph.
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
- Ignored-inclusive exact ID/label/slug searches in maintained overlays and native/legacy
  review roots found no direct current target overlay/review there. That bounded result
  is not global absence throughout all ignored repository state.
- The saprolite neighbor remains unchanged and has two citation mismatches plus an
  unverified iron/sulfur chemolithoautotroph definition clause under issue 2439.
- Earlier tag-publication and two copyrighted-source-upload rejections remain in force
  without retry.
- All authoritative input hashes agree with commit de06b97c94133450d683722ec673dd9c7dc86b32.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2439
```
