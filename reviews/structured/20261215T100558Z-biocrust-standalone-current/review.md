# Summer watering and community cover in a soil-grown biocrust

- Review: 20261215T100558Z-biocrust-standalone-current
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:04:59Z
- Finished UTC: 2026-12-15T10:05:58Z
- Reviewer: Codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Summer water additions changed community composition in a controlled field experiment on soil-grown biocrust. The relative moss cover fell and cyanobacterial cover increased. The projection retains the broad habitat identity and the existing GOLD scope finding.

## Scope And Provenance

Broad biocrust, its soil subtype and the Castle Valley experiment; source placement is inspected as context.

Selection: Soil-adjacent owner identified by the current corpus boundary audit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000909 | data/habitats/host_associated/biocrust.yaml | generated | biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate | passed | True | ENVO:01000909 | Target-specific validation passed. |
| validate-strict | passed | True | ENVO:01000909 | Target-specific validation passed. |
| validate-causal | passed | True | ENVO:01000909 | Target-specific validation passed. |
| validate-strict | passed | True | ENVO:01000909 | Target-specific validation passed. |
| Maintained acceptance | skipped | True | ENVO:01000909 | The graph has been projected privately. |

## Scientific And Domain Assessments

### An experiment in an explicit soil subtype

identity: supported. Targets: ENVO:01000909.

The exact ENVO subclass supports a study of biocrust on sandy loam as one example for the broader material. The GOLD category remains under separate review.

### Randomized watering and proportional cover

graph: supported. Targets: ENVO:01000909.

The selected comparison uses watering-only and ambient plots. Four repeatedly surveyed frames per plot are subsamples. Figures 3 and 4 establish both directions in the later field observations.

### What the measured change can explain

scope: supported. Targets: ENVO:01000909.

Amount and frequency of water additions covary. Proportional cover is compositional. The data do not distinguish absolute cyanobacterial growth from redistribution of visible cover. The Arches trampling experiment was conducted at another site.

## Findings

### F1: Watering response in a soil-grown biocrust awaits application

minor / open / confirmed; issue key: envo-01000909-castle-valley-proportional-cover.

The broad record has no graph for the measured field responses in its soil subtype.

## Recommended Actions And Acceptance Checks

### R1

Apply the graph to the broad owner and retain the identified soil subtype in the site context.

- Verify the watering-only comparator and both proportional cover endpoints against Figures 3 and 4.
- Preserve the open algal-context source finding and the identity and graph of the soil subtype.
- Record the native graph event and history, inspect the regenerated canary, and run the repository gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/biocrust.yaml; Complete ENVO biocrust record and earlier context-parent correction | supports | ENVO defines a photosynthetically formed layer on solid material. The harmonized GOLD path occurs under algae. Its former host parent was excluded. |
| E2 | data/habitats/terrestrial/soil_biocrust.yaml; Parent list, definition and maintained soil-subtype graph | supports | ENVO:01000910 explicitly has biocrust as a parent. Its existing wet-up experiment at Green Butte measured net carbon dioxide exchange. |
| E3 | https://doi.org/10.1073/pnas.1509150112; Field sites, experimental design, community surveys and Table 1 | supports | Castle Valley plots were assigned four treatments in a randomized complete-block experiment. The 20 plots and four block degrees of freedom imply five plots per arm. Additional summer watering began in 2006. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/26371310/; Same study, Results, Table 2 and Figures 3 and 4 | supports | Relative to ambient controls, watering-only plots ended with lower proportional moss cover and higher proportional cyanobacterial cover. Table 2 tests the interaction across all treatments and survey times. |
| E5 | reviews/structured/20261015T114301Z-biocrust-publication/review.yaml; Open biocrust-algal-context-scope finding and associated action | supports | The direct ecology of soil crusts leaves the underlying algal-context mapping and category unresolved. |
| E6 | .temp/soil-causal-20261210/biocrust-ferrenberg2015-c384/proposal/terminal.json; Complete native projection and target validators | supports | The candidate adds four cited edges and changes only the graph field of the selected record. |
| ECurrent | .temp/seagrass-biocrust-live/biocrust/projection.json; Current clean-tip native projection with the two scoped overlays | supports | The complete projected record matches the previously source-reviewed standalone bytes. Its new graph is the sole field difference from the current owner. |

## Limits And Additional Notes

- Four-arm treatment and time interactions and multivariate tests do not give single-endpoint watering-only significance.
- The measured field site provides no information about the identity of an individual GOLD member.
- The plotted directions are reported without digitized point estimates.
- Previously recorded source readings and target checks retain their historical dates. The new native capture and whole-record comparison refer to the current clean git revision. Actual graph events, canaries, and session histories follow application.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T100558Z-biocrust-standalone-current
kind: record
repository: CultureBotAI/HabitatMech
title: Summer watering and community cover in a soil-grown biocrust
started_at: '2026-12-15T10:04:59Z'
finished_at: '2026-12-15T10:05:58Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: A second agent independently inspected the field design and
    original figure panels. The drafting agent checked the author-uploaded paper,
    the figures and the native records.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Summer water additions changed community composition in a controlled field
  experiment on soil-grown biocrust. The relative moss cover fell and cyanobacterial
  cover increased. The projection retains the broad habitat identity and the existing
  GOLD scope finding.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/causal_graphs/soil_biocrust.yaml
    sha256: 9e8d5eb2a4f02683b0c002a756a4696c110c7cdb1ba07f3c1f3ca889d29bf0da
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/input_retirements.tsv
    sha256: 30e52f83d8ce30ce8e87bbb40a68e8dfcfc728abff4b0bc374cdf9b2fdfeffc2
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/host_associated/biocrust.yaml
    sha256: 518486c990540f0d1a8f8fad287ae74b16bf1205091b5e34e72fc3ad1401e6ac
    role: target
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: ce59c35231f4c77aae6a58455bdfa7a13742a8fbbf52d8ac915918514f1ea024
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261015T110632Z-biocrust-record/review.yaml
    sha256: c66c7cfc05717280acf71aedf72d7d8fb57ebcabae45c8a93eb8bea7715cc987
    role: context
  - path: reviews/structured/20261015T112631Z-biocrust-remediation/review.yaml
    sha256: ccd2354558c7dba4a541c122ea897c4947c81427ab1fa3e84b7eb93e18e32ab9
    role: context
  - path: reviews/structured/20261015T114301Z-biocrust-publication/review.yaml
    sha256: 0da88aea868ac0fc8d8952e999b878dbf3810f9011c89042064f65cc559723b0
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000909
  path: data/habitats/host_associated/biocrust.yaml
  label: biocrust
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biocrust.yaml
    role: Proposed mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level grounding decision
scope:
  description: Broad biocrust, its soil subtype and the Castle Valley experiment;
    source placement is inspected as context.
  selection: Soil-adjacent owner identified by the current corpus boundary audit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000909
  exclusions: []
checks:
- check_id: C1
  name: validate
  command: just validate data/habitats/host_associated/biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000909
  summary: Target-specific validation passed.
- check_id: C2
  name: validate-strict
  command: just validate-strict data/habitats/host_associated/biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000909
  summary: Target-specific validation passed.
- check_id: C3
  name: validate-causal
  command: just validate-causal .temp/soil-causal-20261210/biocrust-ferrenberg2015-c384/proposal/causal_graphs/biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000909
  summary: Target-specific validation passed.
- check_id: C4
  name: validate-strict
  command: just validate-strict .temp/soil-causal-20261210/biocrust-ferrenberg2015-c384/proposal/biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000909
  summary: Target-specific validation passed.
- check_id: C5
  name: Maintained acceptance
  command: just qc
  required: true
  status: skipped
  target_ids:
  - ENVO:01000909
  summary: The graph has been projected privately.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/biocrust.yaml
  locator: Complete ENVO biocrust record and earlier context-parent correction
  summary: ENVO defines a photosynthetically formed layer on solid material. The harmonized
    GOLD path occurs under algae. Its former host parent was excluded.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
  snapshot_sha256: 518486c990540f0d1a8f8fad287ae74b16bf1205091b5e34e72fc3ad1401e6ac
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Parent list, definition and maintained soil-subtype graph
  summary: ENVO:01000910 explicitly has biocrust as a parent. Its existing wet-up
    experiment at Green Butte measured net carbon dioxide exchange.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
  snapshot_sha256: ce59c35231f4c77aae6a58455bdfa7a13742a8fbbf52d8ac915918514f1ea024
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1509150112
  locator: Field sites, experimental design, community surveys and Table 1
  summary: Castle Valley plots were assigned four treatments in a randomized complete-block
    experiment. The 20 plots and four block degrees of freedom imply five plots per
    arm. Additional summer watering began in 2006.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/26371310/
  locator: Same study, Results, Table 2 and Figures 3 and 4
  summary: Relative to ambient controls, watering-only plots ended with lower proportional
    moss cover and higher proportional cyanobacterial cover. Table 2 tests the interaction
    across all treatments and survey times.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261015T114301Z-biocrust-publication/review.yaml
  locator: Open biocrust-algal-context-scope finding and associated action
  summary: The direct ecology of soil crusts leaves the underlying algal-context mapping
    and category unresolved.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
  snapshot_sha256: 0da88aea868ac0fc8d8952e999b878dbf3810f9011c89042064f65cc559723b0
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/biocrust-ferrenberg2015-c384/proposal/terminal.json
  locator: Complete native projection and target validators
  summary: The candidate adds four cited edges and changes only the graph field of
    the selected record.
  accessed_at: '2026-12-15T09:49:02.264697Z'
  support: supports
  snapshot_sha256: 2b71d70e7ca7112e73cb3f25a315faccf9290c106f5d5d69241efc85878ffae2
- evidence_id: ECurrent
  kind: validation
  reference: .temp/seagrass-biocrust-live/biocrust/projection.json
  locator: Current clean-tip native projection with the two scoped overlays
  summary: The complete projected record matches the previously source-reviewed standalone
    bytes. Its new graph is the sole field difference from the current owner.
  accessed_at: '2026-12-15T10:05:58Z'
  support: supports
  snapshot_sha256: 818751b280771636e65eb3dc0e7e610f59019235f5ba0938542e2e8ab27c8417
assessments:
- assessment_id: A1
  area: identity
  topic: An experiment in an explicit soil subtype
  outcome: supported
  summary: The exact ENVO subclass supports a study of biocrust on sandy loam as one
    example for the broader material. The GOLD category remains under separate review.
  target_ids:
  - ENVO:01000909
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
- assessment_id: A2
  area: graph
  topic: Randomized watering and proportional cover
  outcome: supported
  summary: The selected comparison uses watering-only and ambient plots. Four repeatedly
    surveyed frames per plot are subsamples. Figures 3 and 4 establish both directions
    in the later field observations.
  target_ids:
  - ENVO:01000909
  evidence_ids:
  - E3
  - E4
  - E6
- assessment_id: A3
  area: scope
  topic: What the measured change can explain
  outcome: supported
  summary: Amount and frequency of water additions covary. Proportional cover is compositional.
    The data do not distinguish absolute cyanobacterial growth from redistribution
    of visible cover. The Arches trampling experiment was conducted at another site.
  target_ids:
  - ENVO:01000909
  evidence_ids:
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: envo-01000909-castle-valley-proportional-cover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Watering response in a soil-grown biocrust awaits application
  description: The broad record has no graph for the measured field responses in its
    soil subtype.
  target_ids:
  - ENVO:01000909
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  - ECurrent
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biocrust.yaml
    role: Proposed mechanism overlay
actions:
- action_id: R1
  description: Apply the graph to the broad owner and retain the identified soil subtype
    in the site context.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000909
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biocrust.yaml
    role: Proposed mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the watering-only comparator and both proportional cover endpoints against
    Figures 3 and 4.
  - Preserve the open algal-context source finding and the identity and graph of the
    soil subtype.
  - Record the native graph event and history, inspect the regenerated canary, and
    run the repository gates.
limitations:
- Four-arm treatment and time interactions and multivariate tests do not give single-endpoint
  watering-only significance.
- The measured field site provides no information about the identity of an individual
  GOLD member.
- The plotted directions are reported without digitized point estimates.
- Previously recorded source readings and target checks retain their historical dates.
  The new native capture and whole-record comparison refer to the current clean git
  revision. Actual graph events, canaries, and session histories follow application.
links:
- https://doi.org/10.1073/pnas.1509150112
- https://pubmed.ncbi.nlm.nih.gov/26371310/
```
