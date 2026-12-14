# Mountain: an experimental response in sampled alpine soil

- Review: 20261213T085838Z-mountain-soil-exudate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T08:58:09.836497Z
- Finished UTC: 2026-12-13T08:58:38.669095Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph adds one experimental soil response at a documented mountain site. The proposal preserves all existing record fields and is not yet maintained or accepted.

## Scope And Provenance

Whole mountain record and exact native context; a source-bounded graph for a sampled soil component.

Selection: ENVO:00000081 from the frozen expanded terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000081 | data/habitats/terrestrial/mountain.yaml | generated | mountain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000081 | Actual exit zero; log SHA256 06e6da66b0c51d2f2ae9cab445a7ea49b67ce8712b29af3a3b513ee58a6ccae3. |
| Native focused validation: current-strict | passed | True | ENVO:00000081 | Actual exit zero; log SHA256 8fbaaa6e031e2357cd62aeda37e211e0f368257114c96d0372b5060b5eadbfd4. |
| Native focused validation: projection-strict | passed | True | ENVO:00000081 | Actual exit zero; log SHA256 c170865f5ea72b35a024f3934d4a23c28d58df6675d7e1ea220305581a4da105. |
| Maintained application and acceptance | unavailable | True | ENVO:00000081 | Private preparation only. Native event/history, forced canary, maintained regeneration and full acceptance remain pending. Live QC covers the earlier committed batch. |

## Scientific And Domain Assessments

### Mountain landform and sampled soil component

identity: supported. Targets: ENVO:00000081.

The original identifies a mountain ridge. Its soil is a component, not a replacement identity. The native mount parent, defined as mountain or hill, is broader than mountain.

### Direction and experimental scope

graph: supported. Targets: ENVO:00000081.

The addition causes an assay response under the selected conditions. One context edge does not assert that mountain identity causes the treatment. The graph does not infer field-scale flux, native-carbon priming, an individual compound effect or a microbial taxon mediator.

### Inherited PREGO associations

provenance: supported. Targets: ENVO:00000081.

All twelve taxa trace to maintained source rows and remain separate from the experiment. Score and rank are source metadata, not abundance or experimental effect sizes. Original isolate-level habitat contexts remain unverified.

### Application and scientific limits

completeness: concern. Targets: ENVO:00000081.

The proposal is private and requires actual application, acceptance and an applied review. This assessment does not establish complete mountain mechanism coverage or an independent peer review.

## Findings

### F1: Supported mountain soil example is not maintained

minor / open / confirmed; issue key: envo-00000081-adamczyk2021-soil-assay-example-missing.

The current record lacks a graph. A primary incubation supports a bounded soil-component example, privately validated but not yet applied or accepted.

## Recommended Actions And Acceptance Checks

### R1

After the fixed 53-record batch acceptance, persist the proposal and apply this bounded overlay.

- Refresh current owner/source hashes and native finding lineage; preserve historical proposal provenance.
- Save the proposal before mutation; append one actual ADD_CAUSAL_GRAPH event and one native session history.
- Force and read the complete canary, regenerate without pruning, and inspect full record and product differences.
- Run required causal, strict, evidence, ontology, corpus, product and full-QC checks. Preserve identity, parent, synonyms, taxa, source metadata and EXACT/SEEDED lifecycle.
- Commit accepted changes and save an applied scientific follow-up before resolving F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mountain.yaml; Complete maintained record | supports | An ENVO landform with mount parent, ontology and PREGO synonyms, twelve TAXON assertions and twelve ranked PREGO strains. No graph or measured environmental parameters. EXACT/SEEDED is retained. |
| E2 | .temp/soil-causal-20261210/mountain-adamczyk2021-private/native-rows.json; All 25 selected native rows | supports | Identity and hierarchy trace to the ontology slice. Counts, scores, ranks and labels trace to the PREGO annotated_genomes_isolates channel. Empty corroboration fields do not demonstrate absence. |
| E3 | https://doi.org/10.1111/1462-2920.15383; Accepted manuscript: relevant Experimental Procedures, respiration Results and Discussion, Figure 1 | supports | A controlled addition to soil sampled at Muot da Barba Peider supports a component-level example. Treatment and comparison are restricted to the southeast active-layer samples. |
| E4 | .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json; Source reading and original Figure 1 inspection | supports | The selected comparison is artificial exudates versus water control at each temperature. Figure 1 corroborates the direction without supplying separately tested pairwise P values. Native-carbon priming is not demonstrated. |
| E5 | .temp/soil-causal-20261210/mountain-adamczyk2021-projection-proof.json; Full private native corpus comparison | supports | Only this owner gains causal_graphs. Every other target field and 3217 unrelated complete concepts is unchanged. No actual event, history or maintained application is claimed. |
| E6 | .temp/soil-causal-20261210/mountain-adamczyk2021-acquisition.json; Legal discovery and local source provenance | supports | The legal full-text helper obtained the accepted manuscript from the institutional DORA repository. Identity and copyright/version statement were checked. Catalog lookup returned empty; get failed generically. The original remains local. |

## Limits And Additional Notes

- Same-agent partial assessment. It neither independently revalidates every historical PREGO isolation context nor exhaustively surveys mountain mechanisms.
- The whole current record, all selected native rows, whole candidate and projection, and complete generated difference were read. No new taxon or protein instance is asserted.
- Selected accepted-manuscript Methods, Results, Discussion and Figure 1 were inspected. Supplemental Table S1, raw data, all other figures and all taxonomic claims were not audited.
- Only southeast active-layer soil is selected. Its four field replicates are distinct from repeated gas measurements. The composite fourth permafrost sample is not counted as independent replication in this graph.
- The selected comparison is within each temperature; it does not independently estimate a temperature effect. Statistical main effects do not establish separate pairwise significance for every combination.
- The respiration assay does not partition added versus native carbon. Priming, individual mixture constituents, community mediation and field carbon loss remain unassigned.
- Methods report ten days after the last application to harvest, whereas the figure caption reports nine days after the last measurement. No graph claim depends on that precise interval.
- Native synonyms and PREGO taxonomy are preserved as input-derived associations, not promoted into independent ecological evidence for this assay.
- Hidden/ignored-inclusive exact source search found no prior source use in the task, overlays or reviews; native overlay loading and recursive canonical review traversal found no current target overlay or review. An earlier broad search included a nonexistent directory and is not used as absence evidence.
- The accepted manuscript is copyright asserted. It stays local following the established user preference for restricted articles. No registration, upload or successful-sharing claim is made.
- The catalog and get requests overlapped legal full-text discovery. Catalog completed empty, get returned a generic failure, and discovery succeeded; no authentication or integrity explanation is inferred.
- No canonical review save, maintained mutation, event, history, commit or applied acceptance. The fixed 53-record batch is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T085838Z-mountain-soil-exudate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mountain: an experimental response in sampled alpine soil'
started_at: '2026-12-13T08:58:09.836497Z'
finished_at: '2026-12-13T08:58:38.669095Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    native input rows, selected original source sections, Figure 1, private candidate,
    projection and complete generated difference. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/mountain.yaml
    sha256: 51b7c36065a6f5d7291a1810f6ef8307af85c23beb6e2298dc27c1668a6725bb
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000081
  path: data/habitats/terrestrial/mountain.yaml
  label: mountain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mountain.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: A private three-node, two-edge graph adds one experimental soil response
  at a documented mountain site. The proposal preserves all existing record fields
  and is not yet maintained or accepted.
scope:
  description: Whole mountain record and exact native context; a source-bounded graph
    for a sampled soil component.
  selection: ENVO:00000081 from the frozen expanded terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000081
  exclusions:
  - target: Original isolation contexts of twelve PREGO taxa and universal mountain
      mechanisms
    reason: The selected experiment does not resolve historical strain-isolation contexts
      or establish the response in every mountain. No new taxon or protein claim is
      made.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/mountain-adamczyk2021-private/mountain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000081
  summary: Actual exit zero; log SHA256 06e6da66b0c51d2f2ae9cab445a7ea49b67ce8712b29af3a3b513ee58a6ccae3.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/mountain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000081
  summary: Actual exit zero; log SHA256 8fbaaa6e031e2357cd62aeda37e211e0f368257114c96d0372b5060b5eadbfd4.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/mountain-adamczyk2021-private/projection-mountain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000081
  summary: Actual exit zero; log SHA256 c170865f5ea72b35a024f3934d4a23c28d58df6675d7e1ea220305581a4da105.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000081
  summary: Private preparation only. Native event/history, forced canary, maintained
    regeneration and full acceptance remain pending. Live QC covers the earlier committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mountain.yaml
  locator: Complete maintained record
  summary: An ENVO landform with mount parent, ontology and PREGO synonyms, twelve
    TAXON assertions and twelve ranked PREGO strains. No graph or measured environmental
    parameters. EXACT/SEEDED is retained.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: 51b7c36065a6f5d7291a1810f6ef8307af85c23beb6e2298dc27c1668a6725bb
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-private/native-rows.json
  locator: All 25 selected native rows
  summary: Identity and hierarchy trace to the ontology slice. Counts, scores, ranks
    and labels trace to the PREGO annotated_genomes_isolates channel. Empty corroboration
    fields do not demonstrate absence.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: 9ddcbc8c314ac067a49328df6ece7d7c3713d65c4b53b7fa691d9108ade11ba2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.15383
  locator: 'Accepted manuscript: relevant Experimental Procedures, respiration Results
    and Discussion, Figure 1'
  summary: A controlled addition to soil sampled at Muot da Barba Peider supports
    a component-level example. Treatment and comparison are restricted to the southeast
    active-layer samples.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: 11cf7fb4d5fd4d277bd78aa45459ced0015165e5d384b8f55699bc32b1fcd93e
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
  locator: Source reading and original Figure 1 inspection
  summary: The selected comparison is artificial exudates versus water control at
    each temperature. Figure 1 corroborates the direction without supplying separately
    tested pairwise P values. Native-carbon priming is not demonstrated.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: 930fcac7052476060d3a947f478ea1ad9ebb1179c568cbc970b2735bba88388c
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-projection-proof.json
  locator: Full private native corpus comparison
  summary: Only this owner gains causal_graphs. Every other target field and 3217
    unrelated complete concepts is unchanged. No actual event, history or maintained
    application is claimed.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: 8c8ff9f9d69efbd84b90f20669fbf4f0001928d8b99301ef27d6298d94ecc400
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-acquisition.json
  locator: Legal discovery and local source provenance
  summary: The legal full-text helper obtained the accepted manuscript from the institutional
    DORA repository. Identity and copyright/version statement were checked. Catalog
    lookup returned empty; get failed generically. The original remains local.
  accessed_at: '2026-12-13T08:58:38.669095Z'
  support: supports
  snapshot_sha256: a7a2c8f2736284115d5d04697545b04eae68d9c25af15d7a2ba73638cca0d6e8
assessments:
- assessment_id: A1
  area: identity
  topic: Mountain landform and sampled soil component
  outcome: supported
  target_ids:
  - ENVO:00000081
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The original identifies a mountain ridge. Its soil is a component, not
    a replacement identity. The native mount parent, defined as mountain or hill,
    is broader than mountain.
- assessment_id: A2
  area: graph
  topic: Direction and experimental scope
  outcome: supported
  target_ids:
  - ENVO:00000081
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The addition causes an assay response under the selected conditions. One
    context edge does not assert that mountain identity causes the treatment. The
    graph does not infer field-scale flux, native-carbon priming, an individual compound
    effect or a microbial taxon mediator.
- assessment_id: A3
  area: provenance
  topic: Inherited PREGO associations
  outcome: supported
  target_ids:
  - ENVO:00000081
  evidence_ids:
  - E1
  - E2
  - E5
  summary: All twelve taxa trace to maintained source rows and remain separate from
    the experiment. Score and rank are source metadata, not abundance or experimental
    effect sizes. Original isolate-level habitat contexts remain unverified.
- assessment_id: A4
  area: completeness
  topic: Application and scientific limits
  outcome: concern
  target_ids:
  - ENVO:00000081
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The proposal is private and requires actual application, acceptance and
    an applied review. This assessment does not establish complete mountain mechanism
    coverage or an independent peer review.
findings:
- finding_id: F1
  issue_key: envo-00000081-adamczyk2021-soil-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported mountain soil example is not maintained
  description: The current record lacks a graph. A primary incubation supports a bounded
    soil-component example, privately validated but not yet applied or accepted.
  target_ids:
  - ENVO:00000081
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mountain.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A goal-specific missing experimental example, not proof of
    a universal mountain mechanism or a defect in the original PREGO observations.
actions:
- action_id: R1
  description: After the fixed 53-record batch acceptance, persist the proposal and
    apply this bounded overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000081
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mountain.yaml
    role: Future authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current owner/source hashes and native finding lineage; preserve historical
    proposal provenance.
  - Save the proposal before mutation; append one actual ADD_CAUSAL_GRAPH event and
    one native session history.
  - Force and read the complete canary, regenerate without pruning, and inspect full
    record and product differences.
  - Run required causal, strict, evidence, ontology, corpus, product and full-QC checks.
    Preserve identity, parent, synonyms, taxa, source metadata and EXACT/SEEDED lifecycle.
  - Commit accepted changes and save an applied scientific follow-up before resolving
    F1.
limitations:
- Same-agent partial assessment. It neither independently revalidates every historical
  PREGO isolation context nor exhaustively surveys mountain mechanisms.
- The whole current record, all selected native rows, whole candidate and projection,
  and complete generated difference were read. No new taxon or protein instance is
  asserted.
- Selected accepted-manuscript Methods, Results, Discussion and Figure 1 were inspected.
  Supplemental Table S1, raw data, all other figures and all taxonomic claims were
  not audited.
- Only southeast active-layer soil is selected. Its four field replicates are distinct
  from repeated gas measurements. The composite fourth permafrost sample is not counted
  as independent replication in this graph.
- The selected comparison is within each temperature; it does not independently estimate
  a temperature effect. Statistical main effects do not establish separate pairwise
  significance for every combination.
- The respiration assay does not partition added versus native carbon. Priming, individual
  mixture constituents, community mediation and field carbon loss remain unassigned.
- Methods report ten days after the last application to harvest, whereas the figure
  caption reports nine days after the last measurement. No graph claim depends on
  that precise interval.
- Native synonyms and PREGO taxonomy are preserved as input-derived associations,
  not promoted into independent ecological evidence for this assay.
- Hidden/ignored-inclusive exact source search found no prior source use in the task,
  overlays or reviews; native overlay loading and recursive canonical review traversal
  found no current target overlay or review. An earlier broad search included a nonexistent
  directory and is not used as absence evidence.
- The accepted manuscript is copyright asserted. It stays local following the established
  user preference for restricted articles. No registration, upload or successful-sharing
  claim is made.
- The catalog and get requests overlapped legal full-text discovery. Catalog completed
  empty, get returned a generic failure, and discovery succeeded; no authentication
  or integrity explanation is inferred.
- No canonical review save, maintained mutation, event, history, commit or applied
  acceptance. The fixed 53-record batch is unchanged.
links:
- https://doi.org/10.1111/1462-2920.15383
- https://pubmed.ncbi.nlm.nih.gov/33393203/
- .temp/soil-causal-20261210/mountain-adamczyk2021-projection-proof.json
- .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
- .temp/soil-causal-20261210/mountain-adamczyk2021-acquisition.json
```
