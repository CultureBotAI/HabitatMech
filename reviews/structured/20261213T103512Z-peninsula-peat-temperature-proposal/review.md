# Peninsula: a bounded peat-temperature response and synonym collisions

- Review: 20261213T103512Z-peninsula-peat-temperature-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T10:33:44.630842Z
- Finished UTC: 2026-12-13T10:35:12.706975Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph describes a controlled peat-incubation response at a verified peninsula site. It reuses the same Tveit experiment as the island proposal. Fourteen synonym-scope collisions remain unresolved; application and full acceptance are pending.

## Scope And Provenance

Whole current peninsula record, native identity and annotation inputs, and one measured soil-component response.

Selection: ENVO:00000305 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000305 | data/habitats/terrestrial/peninsula.yaml | generated | peninsula |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: current-strict | passed | True | ENVO:00000305 | Actual exit zero; log SHA256 668eb80244c45837bcdd1ae3c24bbb7e75f26b3678ec9b1da26078949c4fe5d1. |
| Native focused validation: overlay | passed | True | ENVO:00000305 | Actual exit zero; log SHA256 7a27cc0e7356eb6eeda364da4de0970ad8d9ad9cb4f7a68df30d19c2dab61d77. |
| Native focused validation: projection-strict | passed | True | ENVO:00000305 | Actual exit zero; log SHA256 127e682d11abeaf0e3815253f8ea574aebad3fae96406666858ba4d50c96f1e0. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000305 | Private graph only. Actual graph event, native session history, forced canary, maintained regeneration, products and full acceptance are pending. The live QC covers an earlier committed batch. |

## Scientific And Domain Assessments

### Peninsula and sampled peat component

identity: supported. Targets: ENVO:00000305.

The owner remains a landform, with both broader parents preserved. The exact official placename chain places the sampled peat on a peninsula. Peat does not replace the landform identity; TERRESTRIAL remains a coarse reporting category.

### Bounded temperature response and reused evidence

graph: supported. Targets: ENVO:00000305.

One contextual edge and one response edge represent the measured comparison. Two laboratory series are not independent field replicates. Reusing the experiment for a nested landform context does not add an independent observation. No organism, protein or syntrophic mediator is asserted.

### Fourteen source collisions

scope: concern. Targets: ENVO:00000305.

The exact imported ENVO scopes overstate the ontology evidence. All fourteen texts also have PREGO entries. A source-preserving implementation is needed before correction; deleting entries or replacing source labels would lose provenance.

### Imported associations and unchanged lifecycle

provenance: supported. Targets: ENVO:00000305.

All 23 displayed associations, the 23-TAXON assertion count, aliases, definition and parents are retained. The source score is not abundance, and these taxa are not assigned to the experiment. Existing EXACT/SEEDED status is not promoted.

### Unapplied graph and unresolved annotations

completeness: concern. Targets: ENVO:00000305.

Focused private validation does not establish maintained acceptance or exhaustive mechanism coverage. The graph proposal cannot resolve the fourteen annotation collisions.

## Findings

### F1: Supported peat-component experiment is not maintained

minor / open / confirmed; issue key: envo-00000305-tveit2015-peat-assay-missing.

The current record lacks a graph. The private bounded temperature-response proposal awaits actual application and full acceptance.

### F2: Fourteen synonym-scope corrections require preserving both sources

major / open / confirmed; issue key: envo-00000305-synonym-source-collisions.

Cape, foreland, head, headland, hook, neck, ness, point, point (physiographic), points, promontgory, promontory, tongue and winged headland have overstated ENVO exact scopes alongside PREGO related annotations. The current native guard rejects those collisions.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist this proposal and apply only the bounded peat graph.

- Refresh current source hashes and all finding heads; save the native proposal before maintained mutation.
- Append one actual graph event and one native session history; preserve all source annotations and existing lifecycle.
- Force and read the entire canary, regenerate without pruning, inspect the complete record/site differences, and run causal, strict, evidence, ontology, corpus, product and full QC.
- Commit accepted work and save an applied follow-up before resolving F1. Keep F2 open and record that this source experiment is shared with the island example.

### R2

Review source-preserving annotation support before correcting the fourteen ENVO scopes.

- Preserve the distinct ENVO and PREGO provenance when text and corrected scope coincide.
- Use meaningful regression checks, canaries and full native acceptance before resolving this residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peninsula.yaml; Complete maintained YAML | supports | EXACT/SEEDED peninsula under part of a landmass and surface landform. One PREGO attestation has 23 TAXON assertions, all 23 associations are displayed, and no graph or measured parameter instance is present. |
| E2 | .temp/soil-causal-20261210/peninsula-native-rows.json; All 32 selected native rows | supports | PATHS, PREGO, ontology terms and subclass rows account for source identity, definition, parents, aliases and all displayed taxa. Source scores and ranks are not assay abundances or experimental counts. |
| E3 | https://doi.org/10.1073/pnas.1420797112; Selected original Methods, initial Results and original Figure 1A/B | supports | Uninhibited peat aliquot series A/B from one field block compare 10 with 1 Celsius over equal 39-day periods following 171 days of preincubation. Methane-production rate is higher at 10 Celsius. This is the same experiment as the island proposal. |
| E4 | https://api.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d; Complete official Knudsenheia JSON item | supports | The named sampling locality is on northern Broggerhalvoya. The geographical claim supports context only. |
| E5 | https://api.npolar.no/placename/; Original query response, exact item 40cbebc1-5117-54ca-a1c6-201d46deb35d | supports | The official Broggerhalvoya entry explicitly describes a peninsula south of Kongsfjorden. The response has one returned item and a count field of zero; no completeness inference is drawn from that count field. |
| E6 | .temp/soil-causal-20261210/peninsula-context-baseline.json; Native baseline and all fourteen annotation collisions | supports | Every ENVO alias is imported as exact but has a separate PREGO related-synonym annotation. The native guard cannot change just one source while preserving both entries. No annotation correction is included. |
| E7 | https://purl.obolibrary.org/obo/envo.obo; Verified 2026-10-23 original peninsula and both parent stanzas | supports | The original supports the label, definition and both strictly broader parents. All fourteen distinct peninsula aliases have RELATED scope. |
| E8 | .temp/soil-causal-20261210/peninsula-tveit2015-projection-proof.json; Private complete-corpus comparison and focused native checks | supports | Only this owner gains causal_graphs. All 3217 unrelated complete concepts remain unchanged. No event, session history, status promotion or maintained mutation is claimed. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive peninsula mechanism coverage.
- The entire current record, candidate, generated projection and complete difference, all 32 native rows, three original ontology stanzas and both original geographic JSON responses were read.
- The primary reading covers selected Tveit Methods, Results and original Figure 1A/B. The full omics analysis, raw data and supplemental material were not independently audited.
- The 171-day preincubation, anoxic slurry preparation and single field block constrain extrapolation to undisturbed habitats. No exact effect size, pairwise P value, universal threshold or field flux is claimed.
- This is the same laboratory experiment as the island proposal; coverage of two nested landforms does not constitute independent replication.
- The handbook contains inconsistent island wording for Broggerhalvoya. The exact official placename entry, not that wording or a search excerpt, establishes peninsula classification.
- All historical PREGO associations are preserved, but their original isolation contexts and present-day taxon nomenclature were not revalidated.
- The ontology evidence is the verified 2026-10-23 release. All fourteen annotation collisions remain open; no source-erasing correction is attempted.
- The Tveit XML and figure remain local. Factual geographic artifact registration is tracked separately; running ingestion is not shared status.
- Hidden/ignored-inclusive overlay search and native loading found no prior target graph. A limnetic-zone review contains peninsula in a GOLD MIxS context row but is not a peninsula target review.
- No canonical save, actual graph event/session history, maintained mutation, commit or applied acceptance occurred. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T103512Z-peninsula-peat-temperature-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Peninsula: a bounded peat-temperature response and synonym collisions'
started_at: '2026-12-13T10:33:44.630842Z'
finished_at: '2026-12-13T10:35:12.706975Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the entire current record,
    all 32 selected native rows, original ontology stanzas, previously inspected Tveit
    primary sections and Figure 1, complete official placename originals, private
    candidate, projection and generated difference. No independent peer review.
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
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/peninsula.yaml
    sha256: 48376f0ee5d2374dd504d81dcef36d4ea27090d7d56eaa2aeabd8f29f191390d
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
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000305
  path: data/habitats/terrestrial/peninsula.yaml
  label: peninsula
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peninsula.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
summary: A private three-node, two-edge graph describes a controlled peat-incubation
  response at a verified peninsula site. It reuses the same Tveit experiment as the
  island proposal. Fourteen synonym-scope collisions remain unresolved; application
  and full acceptance are pending.
scope:
  description: Whole current peninsula record, native identity and annotation inputs,
    and one measured soil-component response.
  selection: ENVO:00000305 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000305
  exclusions:
  - target: All peninsula environments, historical PREGO isolation contexts and source
      omics networks
    reason: One field peat block supplies this assay. Neither the imported taxa nor
      source associations establish experimental mediation or peninsula-wide responses.
checks:
- check_id: C1
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/peninsula.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000305
  summary: Actual exit zero; log SHA256 668eb80244c45837bcdd1ae3c24bbb7e75f26b3678ec9b1da26078949c4fe5d1.
- check_id: C2
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/peninsula-tveit2015-private/peninsula.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000305
  summary: Actual exit zero; log SHA256 7a27cc0e7356eb6eeda364da4de0970ad8d9ad9cb4f7a68df30d19c2dab61d77.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/peninsula-tveit2015-private/projection-peninsula.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000305
  summary: Actual exit zero; log SHA256 127e682d11abeaf0e3815253f8ea574aebad3fae96406666858ba4d50c96f1e0.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000305
  summary: Private graph only. Actual graph event, native session history, forced
    canary, maintained regeneration, products and full acceptance are pending. The
    live QC covers an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peninsula.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED peninsula under part of a landmass and surface landform. One
    PREGO attestation has 23 TAXON assertions, all 23 associations are displayed,
    and no graph or measured parameter instance is present.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: 48376f0ee5d2374dd504d81dcef36d4ea27090d7d56eaa2aeabd8f29f191390d
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/peninsula-native-rows.json
  locator: All 32 selected native rows
  summary: PATHS, PREGO, ontology terms and subclass rows account for source identity,
    definition, parents, aliases and all displayed taxa. Source scores and ranks are
    not assay abundances or experimental counts.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: b636f92d683f1e402ceca29bf81ac718ec15ddde629c75e1b225ae05f5c82101
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1420797112
  locator: Selected original Methods, initial Results and original Figure 1A/B
  summary: Uninhibited peat aliquot series A/B from one field block compare 10 with
    1 Celsius over equal 39-day periods following 171 days of preincubation. Methane-production
    rate is higher at 10 Celsius. This is the same experiment as the island proposal.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: 8e272be41810d8d32d55266498be18d7a95636ef3706ab37084c9c51f3d0b1a6
- evidence_id: E4
  kind: primary_source
  reference: https://api.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d
  locator: Complete official Knudsenheia JSON item
  summary: The named sampling locality is on northern Broggerhalvoya. The geographical
    claim supports context only.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: c119eda20c4b6caa414be568b1f56eda3cd491a9d2b45ca111c88088e13e95b2
- evidence_id: E5
  kind: primary_source
  reference: https://api.npolar.no/placename/
  locator: Original query response, exact item 40cbebc1-5117-54ca-a1c6-201d46deb35d
  summary: The official Broggerhalvoya entry explicitly describes a peninsula south
    of Kongsfjorden. The response has one returned item and a count field of zero;
    no completeness inference is drawn from that count field.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: 109721dfd97a7ddb7da641e6a6841124fffa72ffa16640f264284e59de764209
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/peninsula-context-baseline.json
  locator: Native baseline and all fourteen annotation collisions
  summary: Every ENVO alias is imported as exact but has a separate PREGO related-synonym
    annotation. The native guard cannot change just one source while preserving both
    entries. No annotation correction is included.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: c5ad269f7b8e64391917094ea89d0f71e3ae22600ae3b4b03258312292fbcafd
- evidence_id: E7
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified 2026-10-23 original peninsula and both parent stanzas
  summary: The original supports the label, definition and both strictly broader parents.
    All fourteen distinct peninsula aliases have RELATED scope.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/peninsula-tveit2015-projection-proof.json
  locator: Private complete-corpus comparison and focused native checks
  summary: Only this owner gains causal_graphs. All 3217 unrelated complete concepts
    remain unchanged. No event, session history, status promotion or maintained mutation
    is claimed.
  accessed_at: '2026-12-13T10:35:12.706975Z'
  support: supports
  snapshot_sha256: 6ccb9036906df522e85049151dc1a13f10d87fa2fb28d674166a71f729723511
assessments:
- assessment_id: A1
  area: identity
  topic: Peninsula and sampled peat component
  outcome: supported
  target_ids:
  - ENVO:00000305
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E7
  summary: The owner remains a landform, with both broader parents preserved. The
    exact official placename chain places the sampled peat on a peninsula. Peat does
    not replace the landform identity; TERRESTRIAL remains a coarse reporting category.
- assessment_id: A2
  area: graph
  topic: Bounded temperature response and reused evidence
  outcome: supported
  target_ids:
  - ENVO:00000305
  evidence_ids:
  - E3
  - E4
  - E5
  - E8
  summary: One contextual edge and one response edge represent the measured comparison.
    Two laboratory series are not independent field replicates. Reusing the experiment
    for a nested landform context does not add an independent observation. No organism,
    protein or syntrophic mediator is asserted.
- assessment_id: A3
  area: scope
  topic: Fourteen source collisions
  outcome: concern
  target_ids:
  - ENVO:00000305
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The exact imported ENVO scopes overstate the ontology evidence. All fourteen
    texts also have PREGO entries. A source-preserving implementation is needed before
    correction; deleting entries or replacing source labels would lose provenance.
- assessment_id: A4
  area: provenance
  topic: Imported associations and unchanged lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000305
  evidence_ids:
  - E1
  - E2
  - E8
  summary: All 23 displayed associations, the 23-TAXON assertion count, aliases, definition
    and parents are retained. The source score is not abundance, and these taxa are
    not assigned to the experiment. Existing EXACT/SEEDED status is not promoted.
- assessment_id: A5
  area: completeness
  topic: Unapplied graph and unresolved annotations
  outcome: concern
  target_ids:
  - ENVO:00000305
  evidence_ids:
  - E6
  - E8
  summary: Focused private validation does not establish maintained acceptance or
    exhaustive mechanism coverage. The graph proposal cannot resolve the fourteen
    annotation collisions.
findings:
- finding_id: F1
  issue_key: envo-00000305-tveit2015-peat-assay-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported peat-component experiment is not maintained
  description: The current record lacks a graph. The private bounded temperature-response
    proposal awaits actual application and full acceptance.
  target_ids:
  - ENVO:00000305
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peninsula.yaml
    role: Potential authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing local example, not a universal peninsula
    mechanism or new independent experiment.
- finding_id: F2
  issue_key: envo-00000305-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Fourteen synonym-scope corrections require preserving both sources
  description: Cape, foreland, head, headland, hook, neck, ness, point, point (physiographic),
    points, promontgory, promontory, tongue and winged headland have overstated ENVO
    exact scopes alongside PREGO related annotations. The current native guard rejects
    those collisions.
  target_ids:
  - ENVO:00000305
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Original typed ontology evidence and the native exact-precondition
    guard show a source-preservation requirement. No entry is removed to satisfy it.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist this proposal and apply only the
    bounded peat graph.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000305
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peninsula.yaml
    role: Potential authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current source hashes and all finding heads; save the native proposal
    before maintained mutation.
  - Append one actual graph event and one native session history; preserve all source
    annotations and existing lifecycle.
  - Force and read the entire canary, regenerate without pruning, inspect the complete
    record/site differences, and run causal, strict, evidence, ontology, corpus, product
    and full QC.
  - Commit accepted work and save an applied follow-up before resolving F1. Keep F2
    open and record that this source experiment is shared with the island example.
- action_id: R2
  description: Review source-preserving annotation support before correcting the fourteen
    ENVO scopes.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000305
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Preserve the distinct ENVO and PREGO provenance when text and corrected scope
    coincide.
  - Use meaningful regression checks, canaries and full native acceptance before resolving
    this residual finding.
limitations:
- Same-agent partial review, not independent peer review or exhaustive peninsula mechanism
  coverage.
- The entire current record, candidate, generated projection and complete difference,
  all 32 native rows, three original ontology stanzas and both original geographic
  JSON responses were read.
- The primary reading covers selected Tveit Methods, Results and original Figure 1A/B.
  The full omics analysis, raw data and supplemental material were not independently
  audited.
- The 171-day preincubation, anoxic slurry preparation and single field block constrain
  extrapolation to undisturbed habitats. No exact effect size, pairwise P value, universal
  threshold or field flux is claimed.
- This is the same laboratory experiment as the island proposal; coverage of two nested
  landforms does not constitute independent replication.
- The handbook contains inconsistent island wording for Broggerhalvoya. The exact
  official placename entry, not that wording or a search excerpt, establishes peninsula
  classification.
- All historical PREGO associations are preserved, but their original isolation contexts
  and present-day taxon nomenclature were not revalidated.
- The ontology evidence is the verified 2026-10-23 release. All fourteen annotation
  collisions remain open; no source-erasing correction is attempted.
- The Tveit XML and figure remain local. Factual geographic artifact registration
  is tracked separately; running ingestion is not shared status.
- Hidden/ignored-inclusive overlay search and native loading found no prior target
  graph. A limnetic-zone review contains peninsula in a GOLD MIxS context row but
  is not a peninsula target review.
- No canonical save, actual graph event/session history, maintained mutation, commit
  or applied acceptance occurred. Fixed53 remains unchanged.
links:
- https://doi.org/10.1073/pnas.1420797112
- https://data.npolar.no/placename/6e80eed3-7ce9-5478-8f19-3f644474e80d
- https://data.npolar.no/placename/40cbebc1-5117-54ca-a1c6-201d46deb35d
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/peninsula-tveit2015-projection-proof.json
- .temp/soil-causal-20261210/peninsula-tveit2015-source-reading.json
```
