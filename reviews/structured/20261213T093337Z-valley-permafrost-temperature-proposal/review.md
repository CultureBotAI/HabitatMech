# Valley: a sampled-permafrost temperature response and synonym scope

- Review: 20261213T093337Z-valley-permafrost-temperature-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:29:31.075618Z
- Finished UTC: 2026-12-13T09:33:37.239249Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph supplies one permafrost-component example at University Valley. Five unique synonym scopes are corrected privately; eighteen ontology/PREGO collisions remain. The dry-valley proposal uses the same experiment, not independent replication. Maintained application is pending.

## Scope And Provenance

Whole valley record, selected native inputs, one experimentally measured component response and imported synonym scope.

Selection: ENVO:00000100 from the frozen expanded terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000100 | data/habitats/terrestrial/valley.yaml | generated | valley |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000100 | Actual exit zero; log SHA256 2e053dc884cceee70654d2302e59ee9132192616d61673c412c7be96a41bb7f6. |
| Native focused validation: current-strict | passed | True | ENVO:00000100 | Actual exit zero; log SHA256 7427f5f6714cd4445c0a506e5ecbf830cf5143a5357c14e0cec814d9bd829f98. |
| Native focused validation: projection-strict | passed | True | ENVO:00000100 | Actual exit zero; log SHA256 81e6cd7533f8ab31e6e135f19533ff64da10c864c69ad9e3613fdc42a7bc2eeb. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000100 | Private proposal only. Actual event/history, maintained canary, regeneration, products and full QC are pending. The live QC run covers the earlier committed batch. |

## Scientific And Domain Assessments

### Valley landform and sampled permafrost

identity: supported. Targets: ENVO:00000100.

University Valley supplies a soil-component example within valley. Its cold upper location does not change the relative depression identity. The geographic-basin parent is broader; sampled permafrost is not substituted for the landform.

### Fixed-temperature response with killed controls

graph: supported. Targets: ENVO:00000100.

One context edge locates the sampled material and one response edge retains the +5 versus -5 Celsius contrast. The experiment measures added-acetate mineralization, not native organic-matter turnover or field flux. No universal threshold or taxon mediator is inferred.

### Imported scopes and retained source associations

provenance: concern. Targets: ENVO:00000100.

All twenty-three ENVO exact aliases overstate their typed source. Five can be corrected through the existing guard; eighteen require source-preserving implementation review. All eighteen PREGO taxa remain source associations, with original isolation contexts unaudited.

### Application and residual annotation findings

completeness: concern. Targets: ENVO:00000100.

Actual application and required acceptance remain pending. Successful graph application and five unique repairs would not resolve the eighteen source collisions.

## Findings

### F1: Supported permafrost-component example is not maintained

minor / open / confirmed; issue key: envo-00000100-goordial2016-permafrost-assay-missing.

The current valley record lacks a graph. The private source-bounded response passed focused checks but awaits actual application and full acceptance.

### F2: Five unique aliases have overstated exact scope

major / open / confirmed; issue key: envo-00000100-unique-synonym-scopes.

Graben, ravine, seachannel, trench and water gap should be RELATED under the inspected ENVO release. Five exact guarded rows repair these privately.

### F3: Eighteen synonym repairs require preserving PREGO annotations

major / open / confirmed; issue key: envo-00000100-synonym-source-collisions.

Chasm, coulee, dale, glacial gorge, glacial trough, glen, goe, gorge, gulch, gully, hollow, lavaka, median valley, moat, re-entrant, shelf valley, strath and vale retain overstated exact ENVO scopes alongside PREGO annotations. The current correction guard cannot change only the ENVO scope while preserving both sources.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist this proposal and apply the graph plus five exact annotation rows.

- Refresh current inputs and finding heads; retain historical proposal provenance and save the proposal before mutation.
- Append one actual graph event and two native histories. Append only the five exact rows to the then-current annotation table; never copy the private full table.
- Force and read the complete canary, regenerate without pruning, inspect full differences, and run causal, strict, evidence, ontology, corpus, product and full-QC checks.
- Commit accepted work and save an applied follow-up. Preserve identity, hierarchy, all eighteen PREGO associations, counts and lifecycle.
- Resolve F1/F2 only after evidence of acceptance; retain F3.

### R2

Review a minimal source-preserving annotation implementation for the eighteen remaining aliases.

- Preserve ontology and PREGO provenance when text/scope coincide; do not delete annotations to satisfy the current guard.
- Use meaningful regression checks, target canaries and full native acceptance before disposing the residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/valley.yaml; Complete maintained valley record | supports | An erosional elongated depression with a geographic-basin parent, eighteen TAXON assertions and all eighteen displayed PREGO associations. It is EXACT/SEEDED, without a graph or measured environmental parameters. |
| E2 | .temp/soil-causal-20261210/valley-goordial2016-private/native-rows.json; All 35 selected native rows | supports | Ontology and PREGO rows account for identity, hierarchy, synonyms, counts, labels and ranks. The explicit dry-valley-to-valley subclass edge supports placement of the sampled example. Source scores and ranks are not abundance or assay measurements. |
| E3 | https://doi.org/10.1038/ismej.2015.239; Collection and radiorespiration Methods; selected Results; original Figure 3 on printed page 1619 | supports | Parallel +5 and -5 Celsius cultures of IT-5 cm core material from 50-55 cm depth received the same acetate amendment and KOH traps. Figure 3 supports greater cumulative labelled-carbon mineralization at +5 Celsius for that selected material. |
| E4 | .temp/soil-causal-20261210/valley-goordial2016-source-reading.json; Re-inspected source methods, result paragraph and original Figure 3 pixels | supports | Triplicate laboratory aliquots and killed controls are distinct from field replication. Four of seven sampled soils lacked detectable activity even at +5 Celsius. The selected response cannot be generalized to all valley soils. |
| E5 | .temp/soil-causal-20261210/valley-goordial2016-projection-proof.json; Complete private native corpus comparison | supports | Only this owner gains causal_graphs, five synonym-scope corrections and their derived annotation history. All 3217 unrelated complete concepts remain unchanged. No actual graph event or session history is claimed. |
| E6 | .temp/soil-causal-20261210/dry-valley-goordial-v2-candidate/dry_valley.yaml; Dry-valley proposal representing the same source experiment | supports | Distinct valley graph/node/edge identifiers preserve the broader owner placement. This is shared experimental evidence, not another experiment or habitat identity equivalence. |
| E7 | .temp/soil-causal-20261210/valley-annotation-scope-assessment.json; Twenty-three ENVO aliases and the native correction guard | supports | Five unique aliases can use exact guarded rows. Eighteen also have PREGO annotations, which the current guard cannot preserve during a scope change. No source annotation is removed to force acceptance. |
| E8 | https://purl.obolibrary.org/obo/envo.obo; Verified ENVO 2026-10-23 valley and geographic-basin stanzas | supports | Graben, ravine, seachannel, trench and water gap are RELATED. All other imported exact aliases have typed related or narrow scopes. Cached original and registered object hashes match; no new ontology acquisition is claimed. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive valley-mechanism coverage.
- The entire current record, all thirty-five selected native rows, candidate, projection and complete generated difference were read. Historical PREGO isolation contexts and current taxon nomenclature were not independently revalidated.
- The inspected original PDF/XML and Figure 3 are reused from the dry-valley review. Collection and radiorespiration Methods, the relevant Results paragraph and original Figure 3 were re-inspected for this owner.
- Only the IT-5 cm core 50-55 cm sample and its parallel +5 versus -5 Celsius incubation are selected. Triplicate aliquots are not independent valleys or field cores; no cross-temperature P value or digitized effect size is asserted.
- Four of seven sampled soils had no detectable acetate mineralization even at +5 Celsius. This example does not establish a universal temperature response, liquid-water mechanism or absence of all subzero metabolism.
- Acetate addition and long incubation do not quantify native organic-matter turnover or field carbon flux. Introduced Planococcus biomass and sandstone cryptoendolith assays are excluded.
- Cached originals and the registered PDF object were hash-verified. Prior PDF import returned exit2 with Drive pending; no retry or successful-sharing claim is made.
- The typed ontology evidence is the verified 2026-10-23 release, not a newly fetched latest release. Five guarded corrections leave eighteen source collisions open.
- Hidden/ignored-inclusive curation/review search and native overlay loading found no existing valley overlay or prior target review. This absence is scoped to the selected owner.
- No canonical save, maintained mutation, actual event/history, commit or applied acceptance. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T093337Z-valley-permafrost-temperature-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Valley: a sampled-permafrost temperature response and synonym scope'
started_at: '2026-12-13T09:29:31.075618Z'
finished_at: '2026-12-13T09:33:37.239249Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    native rows, primary Methods and selected Results, original Figure 3, typed ontology
    stanzas, private candidate, projection and complete generated difference. No independent
    peer review.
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
  - path: data/habitats/terrestrial/valley.yaml
    sha256: 86be767d8466542a2352becc75c73b6c567eb20bfa313a7d8801c1c2a0afc972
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
- target_id: ENVO:00000100
  path: data/habitats/terrestrial/valley.yaml
  label: valley
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/valley.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
summary: A private three-node, two-edge graph supplies one permafrost-component example
  at University Valley. Five unique synonym scopes are corrected privately; eighteen
  ontology/PREGO collisions remain. The dry-valley proposal uses the same experiment,
  not independent replication. Maintained application is pending.
scope:
  description: Whole valley record, selected native inputs, one experimentally measured
    component response and imported synonym scope.
  selection: ENVO:00000100 from the frozen expanded terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000100
  exclusions:
  - target: Historical PREGO isolation contexts, every valley, other samples and introduced-biomass
      assays
    reason: The selected contrast concerns one native permafrost sample under fixed
      laboratory conditions; source associations are not participants in that experiment.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/valley-goordial2016-private/valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000100
  summary: Actual exit zero; log SHA256 2e053dc884cceee70654d2302e59ee9132192616d61673c412c7be96a41bb7f6.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000100
  summary: Actual exit zero; log SHA256 7427f5f6714cd4445c0a506e5ecbf830cf5143a5357c14e0cec814d9bd829f98.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/valley-goordial2016-private/projection-valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000100
  summary: Actual exit zero; log SHA256 81e6cd7533f8ab31e6e135f19533ff64da10c864c69ad9e3613fdc42a7bc2eeb.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000100
  summary: Private proposal only. Actual event/history, maintained canary, regeneration,
    products and full QC are pending. The live QC run covers the earlier committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/valley.yaml
  locator: Complete maintained valley record
  summary: An erosional elongated depression with a geographic-basin parent, eighteen
    TAXON assertions and all eighteen displayed PREGO associations. It is EXACT/SEEDED,
    without a graph or measured environmental parameters.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 86be767d8466542a2352becc75c73b6c567eb20bfa313a7d8801c1c2a0afc972
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/valley-goordial2016-private/native-rows.json
  locator: All 35 selected native rows
  summary: Ontology and PREGO rows account for identity, hierarchy, synonyms, counts,
    labels and ranks. The explicit dry-valley-to-valley subclass edge supports placement
    of the sampled example. Source scores and ranks are not abundance or assay measurements.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 09d6ef7e71bd2fa45403e0d2b8f13c220114f47a591991fbc15b997b86f1fcbe
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2015.239
  locator: Collection and radiorespiration Methods; selected Results; original Figure
    3 on printed page 1619
  summary: Parallel +5 and -5 Celsius cultures of IT-5 cm core material from 50-55
    cm depth received the same acetate amendment and KOH traps. Figure 3 supports
    greater cumulative labelled-carbon mineralization at +5 Celsius for that selected
    material.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 1c1a40e324b5d3801c014d97d32c6ffb8c13ee7109d49293dd8b33ab578981bf
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/valley-goordial2016-source-reading.json
  locator: Re-inspected source methods, result paragraph and original Figure 3 pixels
  summary: Triplicate laboratory aliquots and killed controls are distinct from field
    replication. Four of seven sampled soils lacked detectable activity even at +5
    Celsius. The selected response cannot be generalized to all valley soils.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: e91f1c6c31414c957f0c759528d8a66b0bb816f0d068b296742b127f4d181265
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/valley-goordial2016-projection-proof.json
  locator: Complete private native corpus comparison
  summary: Only this owner gains causal_graphs, five synonym-scope corrections and
    their derived annotation history. All 3217 unrelated complete concepts remain
    unchanged. No actual graph event or session history is claimed.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 89a7ccb7de7efa64d9f77525dfb79920dab8bec8346f6c5805e9a53fd3f2b5c6
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/dry-valley-goordial-v2-candidate/dry_valley.yaml
  locator: Dry-valley proposal representing the same source experiment
  summary: Distinct valley graph/node/edge identifiers preserve the broader owner
    placement. This is shared experimental evidence, not another experiment or habitat
    identity equivalence.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: bb4583494451012e9a59458d71f9694589598cbabab1e59d83bb70a250abfc04
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/valley-annotation-scope-assessment.json
  locator: Twenty-three ENVO aliases and the native correction guard
  summary: Five unique aliases can use exact guarded rows. Eighteen also have PREGO
    annotations, which the current guard cannot preserve during a scope change. No
    source annotation is removed to force acceptance.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 9f7961c0de42bc42c98c6faf912492f65eba90905acec4f6915b04f3fdad5558
- evidence_id: E8
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified ENVO 2026-10-23 valley and geographic-basin stanzas
  summary: Graben, ravine, seachannel, trench and water gap are RELATED. All other
    imported exact aliases have typed related or narrow scopes. Cached original and
    registered object hashes match; no new ontology acquisition is claimed.
  accessed_at: '2026-12-13T09:33:37.239249Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
assessments:
- assessment_id: A1
  area: identity
  topic: Valley landform and sampled permafrost
  outcome: supported
  target_ids:
  - ENVO:00000100
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  summary: University Valley supplies a soil-component example within valley. Its
    cold upper location does not change the relative depression identity. The geographic-basin
    parent is broader; sampled permafrost is not substituted for the landform.
- assessment_id: A2
  area: graph
  topic: Fixed-temperature response with killed controls
  outcome: supported
  target_ids:
  - ENVO:00000100
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: One context edge locates the sampled material and one response edge retains
    the +5 versus -5 Celsius contrast. The experiment measures added-acetate mineralization,
    not native organic-matter turnover or field flux. No universal threshold or taxon
    mediator is inferred.
- assessment_id: A3
  area: provenance
  topic: Imported scopes and retained source associations
  outcome: concern
  target_ids:
  - ENVO:00000100
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: All twenty-three ENVO exact aliases overstate their typed source. Five
    can be corrected through the existing guard; eighteen require source-preserving
    implementation review. All eighteen PREGO taxa remain source associations, with
    original isolation contexts unaudited.
- assessment_id: A4
  area: completeness
  topic: Application and residual annotation findings
  outcome: concern
  target_ids:
  - ENVO:00000100
  evidence_ids:
  - E5
  - E7
  summary: Actual application and required acceptance remain pending. Successful graph
    application and five unique repairs would not resolve the eighteen source collisions.
findings:
- finding_id: F1
  issue_key: envo-00000100-goordial2016-permafrost-assay-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported permafrost-component example is not maintained
  description: The current valley record lacks a graph. The private source-bounded
    response passed focused checks but awaits actual application and full acceptance.
  target_ids:
  - ENVO:00000100
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/valley.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or additional experimental replication is inferred.
- finding_id: F2
  issue_key: envo-00000100-unique-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Five unique aliases have overstated exact scope
  description: Graben, ravine, seachannel, trench and water gap should be RELATED
    under the inspected ENVO release. Five exact guarded rows repair these privately.
  target_ids:
  - ENVO:00000100
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or additional experimental replication is inferred.
- finding_id: F3
  issue_key: envo-00000100-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Eighteen synonym repairs require preserving PREGO annotations
  description: Chasm, coulee, dale, glacial gorge, glacial trough, glen, goe, gorge,
    gulch, gully, hollow, lavaka, median valley, moat, re-entrant, shelf valley, strath
    and vale retain overstated exact ENVO scopes alongside PREGO annotations. The
    current correction guard cannot change only the ENVO scope while preserving both
    sources.
  target_ids:
  - ENVO:00000100
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or additional experimental replication is inferred.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist this proposal and apply the graph
    plus five exact annotation rows.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000100
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/valley.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Native overlay loader, annotation hook, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current inputs and finding heads; retain historical proposal provenance
    and save the proposal before mutation.
  - Append one actual graph event and two native histories. Append only the five exact
    rows to the then-current annotation table; never copy the private full table.
  - Force and read the complete canary, regenerate without pruning, inspect full differences,
    and run causal, strict, evidence, ontology, corpus, product and full-QC checks.
  - Commit accepted work and save an applied follow-up. Preserve identity, hierarchy,
    all eighteen PREGO associations, counts and lifecycle.
  - Resolve F1/F2 only after evidence of acceptance; retain F3.
- action_id: R2
  description: Review a minimal source-preserving annotation implementation for the
    eighteen remaining aliases.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000100
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Preserve ontology and PREGO provenance when text/scope coincide; do not delete
    annotations to satisfy the current guard.
  - Use meaningful regression checks, target canaries and full native acceptance before
    disposing the residual finding.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive valley-mechanism
  coverage.
- The entire current record, all thirty-five selected native rows, candidate, projection
  and complete generated difference were read. Historical PREGO isolation contexts
  and current taxon nomenclature were not independently revalidated.
- The inspected original PDF/XML and Figure 3 are reused from the dry-valley review.
  Collection and radiorespiration Methods, the relevant Results paragraph and original
  Figure 3 were re-inspected for this owner.
- Only the IT-5 cm core 50-55 cm sample and its parallel +5 versus -5 Celsius incubation
  are selected. Triplicate aliquots are not independent valleys or field cores; no
  cross-temperature P value or digitized effect size is asserted.
- Four of seven sampled soils had no detectable acetate mineralization even at +5
  Celsius. This example does not establish a universal temperature response, liquid-water
  mechanism or absence of all subzero metabolism.
- Acetate addition and long incubation do not quantify native organic-matter turnover
  or field carbon flux. Introduced Planococcus biomass and sandstone cryptoendolith
  assays are excluded.
- Cached originals and the registered PDF object were hash-verified. Prior PDF import
  returned exit2 with Drive pending; no retry or successful-sharing claim is made.
- The typed ontology evidence is the verified 2026-10-23 release, not a newly fetched
  latest release. Five guarded corrections leave eighteen source collisions open.
- Hidden/ignored-inclusive curation/review search and native overlay loading found
  no existing valley overlay or prior target review. This absence is scoped to the
  selected owner.
- No canonical save, maintained mutation, actual event/history, commit or applied
  acceptance. Fixed53 remains unchanged.
links:
- https://doi.org/10.1038/ismej.2015.239
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4918446/
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/valley-goordial2016-projection-proof.json
- .temp/soil-causal-20261210/valley-annotation-scope-assessment.json
- .temp/soil-causal-20261210/valley-goordial2016-source-reading.json
```
