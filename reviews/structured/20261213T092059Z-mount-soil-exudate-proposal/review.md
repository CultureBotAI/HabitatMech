# Mount: a mountain-soil experiment and imported synonym scope

- Review: 20261213T092059Z-mount-soil-exudate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:20:23.925851Z
- Finished UTC: 2026-12-13T09:20:59.745374Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph adds one soil-component response at a mountain within the broader mount class. One unique synonym scope is corrected privately; four source collisions remain. The same observations also support mountain, ridge and slope proposals. No maintained application is claimed.

## Scope And Provenance

Whole mount record, selected native inputs, bounded experimental example and imported synonym scope.

Selection: ENVO:00000477 from the frozen expanded terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000477 | data/habitats/terrestrial/mount.yaml | generated | mount |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000477 | Actual exit zero; log SHA256 6264eb2c485ce81f316d4f62f96c2ecea5e94592f521170112675164f4a7e324. |
| Native focused validation: current-strict | passed | True | ENVO:00000477 | Actual exit zero; log SHA256 a9f5a1e79ee156228f38cf1ed7fd5a13a09b4d3d575357ea6deb78c0de6ec05a. |
| Native focused validation: projection-strict | passed | True | ENVO:00000477 | Actual exit zero; log SHA256 93566c3fefff9367e2a0d0c75766fdd6977b95006c8bd8a8e6be6838331cd8ee. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000477 | Private proposal only. Actual event/history, maintained canary, regeneration, products and full QC remain pending. The running QC covers the preceding committed batch. |

## Scientific And Domain Assessments

### Mount, mountain and sampled soil

identity: supported. Targets: ENVO:00000477.

The named mountain falls within mount by the native definition and explicit subclass edge. Sampled soil is a component. The source does not support the same response in every hill or submerged mount. The elevated-landform parent remains broader.

### Treatment response and shared observations

graph: supported. Targets: ENVO:00000477.

One context edge locates the example and one response edge describes added-mixture stimulation of carbon dioxide production within each temperature. No landform geometry effect or independent experiment is inferred from repeated owner placement.

### Typed aliases and preserved source associations

provenance: concern. Targets: ENVO:00000477.

The five flattened exact ENVO aliases overstate the typed original. One can be repaired through the current hook; four need a source-preserving implementation review. All six PREGO taxa retain source labels and ranks without linkage to the experiment.

### Pending application and unresolved source collisions

completeness: concern. Targets: ENVO:00000477.

Actual application, required acceptance and an applied review are pending. Graph application and the unique alias correction would not resolve the four remaining collisions.

## Findings

### F1: Supported soil example is not maintained

minor / open / confirmed; issue key: envo-00000477-adamczyk2021-soil-assay-example-missing.

The current mount record lacks a graph. A private source-bounded example passed focused checks but awaits actual application and acceptance.

### F2: Monadnock has overstated exact scope

major / open / confirmed; issue key: envo-00000477-unique-synonym-scope.

The typed ENVO original marks monadnock RELATED. One guarded row corrects the unique source/text/scope match privately.

### F3: Four synonym repairs require preserving PREGO annotations

major / open / confirmed; issue key: envo-00000477-synonym-source-collisions.

Cerrito, cerro, dome and koppje retain overstated exact ENVO scopes alongside related PREGO annotations. The current guard cannot change the ENVO scope while preserving both source claims.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist this proposal and apply the graph plus one exact annotation row.

- Refresh current inputs and native finding heads; retain the historical proposal provenance and save it before mutation.
- Append one actual graph event and two native histories. Append only the exact monadnock correction to the current table, never the private full-table copy.
- Force and read the complete canary, regenerate without pruning, inspect full differences, and run causal, strict, evidence, ontology, corpus, products and full QC.
- Commit accepted work and save an applied scientific follow-up. Preserve identity, category, parent, PREGO associations, source counts and lifecycle.
- Resolve F1 and F2 only when proved fixed; retain F3.

### R2

Review a minimal source-preserving annotation implementation for the four remaining aliases.

- Preserve both ontology and PREGO annotations when text and scope coincide; do not erase source provenance to satisfy the current guard.
- Use meaningful regression checks, canaries and full acceptance before disposing the residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mount.yaml; Complete maintained record | supports | Mount is defined as a mountain or hill with an elevated-landform parent, six TAXON assertions and all six displayed PREGO associations. It is EXACT/SEEDED, with no graph or measured parameters. |
| E2 | .temp/soil-causal-20261210/mount-adamczyk2021-private/native-rows.json; All 16 selected native rows | supports | Ontology and PREGO inputs account for identity, broader parent, aliases, counts, labels and ranks. The native mountain-to-mount subclass edge supports the selected example. Source scores do not quantify abundance or experimental effect. |
| E3 | https://doi.org/10.1111/1462-2920.15383; Accepted manuscript: selected Experimental Procedures, respiration Results/Discussion and Figure 1 | supports | The experiment used soil from Muot da Barba Peider, explicitly called a mountain. The southeast active-layer comparison is artificial mixture versus water at each incubation temperature. |
| E4 | .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json; Original source-reading receipt; Methods pages 17-19 and Figure 1 re-inspected for this owner | supports | Four southeast field samples provide replication. Headspace carbon dioxide supports a bounded response. Added versus native carbon, individual compounds, taxon mediation and field flux were not resolved. |
| E5 | .temp/soil-causal-20261210/mount-adamczyk2021-projection-proof.json; Complete private native corpus comparison | supports | Only this owner gains causal_graphs, one synonym-scope correction and its derived annotation history. All 3217 other complete concepts remain unchanged. No actual graph event or session history is claimed. |
| E6 | .temp/soil-causal-20261210/mountain-adamczyk2021-private/mountain.yaml; Mountain graph representing the same experiment | supports | Distinct mount graph/node/edge identifiers preserve placement. The same experimental observations are also used by mountain, ridge and slope proposals; these are not independent replications. |
| E7 | .temp/soil-causal-20261210/mount-annotation-scope-assessment.json; Five imported ENVO aliases and native guard inspection | supports | Monadnock has a unique source/scope match. Cerrito, cerro, dome and koppje also have PREGO annotations, preventing a source-preserving change through the present guard. The guard is not bypassed. |
| E8 | https://purl.obolibrary.org/obo/envo.obo; Verified ENVO 2026-10-23 stanzas for mount and elevated landform | supports | All five aliases are RELATED in the typed original. The original explicitly includes submerged mounts. Cached original and registered object hashes match; no new download or upload is claimed. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive mechanism coverage.
- The entire current record, all selected native rows, candidate, projection and complete generated difference were read. Original PREGO strain-isolation contexts were not independently audited.
- The already inspected experiment and Figure 1 are reused; Methods pages 17-19 and Figure 1 were re-inspected for this broader owner. No new independent experiment has been added.
- The graph is restricted to southeast active-layer soil at one named mountain. It does not infer priming of native carbon, a particular mixture component, taxon mediation or field flux.
- The schema defines habitat_category as a coarse filesystem/reporting bucket, and native landform ancestry supplies TERRESTRIAL. The ontology explicitly allows submerged mounts; this category is not interpreted as proof that all members are above water.
- The accepted manuscript remains local under the established restricted-source preference. No upload or registration retry.
- Typed ontology evidence is the verified 2026-10-23 release, not a claim about a newly fetched latest release.
- Monadnock is the only unique correction in this plan. Four ontology/PREGO collisions remain open and cannot be erased by successful graph validation.
- Hidden/ignored-inclusive curation and canonical-review search found no prior target match; native overlay loading and recursive review traversal confirmed the selected absence.
- No canonical save, maintained mutation, actual event/history, commit or applied acceptance. The fixed53 application plan is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T092059Z-mount-soil-exudate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mount: a mountain-soil experiment and imported synonym scope'
started_at: '2026-12-13T09:20:23.925851Z'
finished_at: '2026-12-13T09:20:59.745374Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    native rows, inspected primary experiment and figure, typed ontology stanzas,
    private candidate, projection and complete generated difference. No independent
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
  - path: data/habitats/terrestrial/mount.yaml
    sha256: 3a6d08d06d160974b764bf89654a3212b9bfb11db01aab3f736fc1219400376c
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
- target_id: ENVO:00000477
  path: data/habitats/terrestrial/mount.yaml
  label: mount
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mount.yaml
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
summary: A private three-node, two-edge graph adds one soil-component response at
  a mountain within the broader mount class. One unique synonym scope is corrected
  privately; four source collisions remain. The same observations also support mountain,
  ridge and slope proposals. No maintained application is claimed.
scope:
  description: Whole mount record, selected native inputs, bounded experimental example
    and imported synonym scope.
  selection: ENVO:00000477 from the frozen expanded terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000477
  exclusions:
  - target: Historical PREGO sampling contexts, every terrestrial or submerged mount,
      global synonym extraction
    reason: The selected experiment concerns southeast soil on one named mountain.
      Source associations and the broader ontology class do not generalize that response
      to all settings.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/mount-adamczyk2021-private/mount.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000477
  summary: Actual exit zero; log SHA256 6264eb2c485ce81f316d4f62f96c2ecea5e94592f521170112675164f4a7e324.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/mount.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000477
  summary: Actual exit zero; log SHA256 a9f5a1e79ee156228f38cf1ed7fd5a13a09b4d3d575357ea6deb78c0de6ec05a.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/mount-adamczyk2021-private/projection-mount.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000477
  summary: Actual exit zero; log SHA256 93566c3fefff9367e2a0d0c75766fdd6977b95006c8bd8a8e6be6838331cd8ee.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000477
  summary: Private proposal only. Actual event/history, maintained canary, regeneration,
    products and full QC remain pending. The running QC covers the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mount.yaml
  locator: Complete maintained record
  summary: Mount is defined as a mountain or hill with an elevated-landform parent,
    six TAXON assertions and all six displayed PREGO associations. It is EXACT/SEEDED,
    with no graph or measured parameters.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 3a6d08d06d160974b764bf89654a3212b9bfb11db01aab3f736fc1219400376c
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/mount-adamczyk2021-private/native-rows.json
  locator: All 16 selected native rows
  summary: Ontology and PREGO inputs account for identity, broader parent, aliases,
    counts, labels and ranks. The native mountain-to-mount subclass edge supports
    the selected example. Source scores do not quantify abundance or experimental
    effect.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 7405d9d0b0e3acf6e443c8e359d14966bdb177783f6017e68564d29a5f59837c
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.15383
  locator: 'Accepted manuscript: selected Experimental Procedures, respiration Results/Discussion
    and Figure 1'
  summary: The experiment used soil from Muot da Barba Peider, explicitly called a
    mountain. The southeast active-layer comparison is artificial mixture versus water
    at each incubation temperature.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 11cf7fb4d5fd4d277bd78aa45459ced0015165e5d384b8f55699bc32b1fcd93e
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
  locator: Original source-reading receipt; Methods pages 17-19 and Figure 1 re-inspected
    for this owner
  summary: Four southeast field samples provide replication. Headspace carbon dioxide
    supports a bounded response. Added versus native carbon, individual compounds,
    taxon mediation and field flux were not resolved.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 930fcac7052476060d3a947f478ea1ad9ebb1179c568cbc970b2735bba88388c
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/mount-adamczyk2021-projection-proof.json
  locator: Complete private native corpus comparison
  summary: Only this owner gains causal_graphs, one synonym-scope correction and its
    derived annotation history. All 3217 other complete concepts remain unchanged.
    No actual graph event or session history is claimed.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 25f50748935616f83c360b9a50fde89f42d327f2b80da4be07e9a8f9ef3b7bb6
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-private/mountain.yaml
  locator: Mountain graph representing the same experiment
  summary: Distinct mount graph/node/edge identifiers preserve placement. The same
    experimental observations are also used by mountain, ridge and slope proposals;
    these are not independent replications.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: b15a8636e2ad499e6ef29f1c8387be4940c0c95822be1cd3db7540737203d922
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/mount-annotation-scope-assessment.json
  locator: Five imported ENVO aliases and native guard inspection
  summary: Monadnock has a unique source/scope match. Cerrito, cerro, dome and koppje
    also have PREGO annotations, preventing a source-preserving change through the
    present guard. The guard is not bypassed.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: c0bb7c4ac99ed4bb6fcb3842d4e4aef93e24162a6e49a714fdc490d1b531a33f
- evidence_id: E8
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified ENVO 2026-10-23 stanzas for mount and elevated landform
  summary: All five aliases are RELATED in the typed original. The original explicitly
    includes submerged mounts. Cached original and registered object hashes match;
    no new download or upload is claimed.
  accessed_at: '2026-12-13T09:20:59.745374Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
assessments:
- assessment_id: A1
  area: identity
  topic: Mount, mountain and sampled soil
  outcome: supported
  target_ids:
  - ENVO:00000477
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  summary: The named mountain falls within mount by the native definition and explicit
    subclass edge. Sampled soil is a component. The source does not support the same
    response in every hill or submerged mount. The elevated-landform parent remains
    broader.
- assessment_id: A2
  area: graph
  topic: Treatment response and shared observations
  outcome: supported
  target_ids:
  - ENVO:00000477
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: One context edge locates the example and one response edge describes added-mixture
    stimulation of carbon dioxide production within each temperature. No landform
    geometry effect or independent experiment is inferred from repeated owner placement.
- assessment_id: A3
  area: provenance
  topic: Typed aliases and preserved source associations
  outcome: concern
  target_ids:
  - ENVO:00000477
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: The five flattened exact ENVO aliases overstate the typed original. One
    can be repaired through the current hook; four need a source-preserving implementation
    review. All six PREGO taxa retain source labels and ranks without linkage to the
    experiment.
- assessment_id: A4
  area: completeness
  topic: Pending application and unresolved source collisions
  outcome: concern
  target_ids:
  - ENVO:00000477
  evidence_ids:
  - E5
  - E7
  summary: Actual application, required acceptance and an applied review are pending.
    Graph application and the unique alias correction would not resolve the four remaining
    collisions.
findings:
- finding_id: F1
  issue_key: envo-00000477-adamczyk2021-soil-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported soil example is not maintained
  description: The current mount record lacks a graph. A private source-bounded example
    passed focused checks but awaits actual application and acceptance.
  target_ids:
  - ENVO:00000477
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mount.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific source-backed finding; no universal mechanism
    or independent experimental replication is inferred.
- finding_id: F2
  issue_key: envo-00000477-unique-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Monadnock has overstated exact scope
  description: The typed ENVO original marks monadnock RELATED. One guarded row corrects
    the unique source/text/scope match privately.
  target_ids:
  - ENVO:00000477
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
    or independent experimental replication is inferred.
- finding_id: F3
  issue_key: envo-00000477-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Four synonym repairs require preserving PREGO annotations
  description: Cerrito, cerro, dome and koppje retain overstated exact ENVO scopes
    alongside related PREGO annotations. The current guard cannot change the ENVO
    scope while preserving both source claims.
  target_ids:
  - ENVO:00000477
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
    or independent experimental replication is inferred.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist this proposal and apply the graph
    plus one exact annotation row.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000477
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mount.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Native causal overlay loader, annotation correction hook, seeder and
    write_validated_habitat
  acceptance_checks:
  - Refresh current inputs and native finding heads; retain the historical proposal
    provenance and save it before mutation.
  - Append one actual graph event and two native histories. Append only the exact
    monadnock correction to the current table, never the private full-table copy.
  - Force and read the complete canary, regenerate without pruning, inspect full differences,
    and run causal, strict, evidence, ontology, corpus, products and full QC.
  - Commit accepted work and save an applied scientific follow-up. Preserve identity,
    category, parent, PREGO associations, source counts and lifecycle.
  - Resolve F1 and F2 only when proved fixed; retain F3.
- action_id: R2
  description: Review a minimal source-preserving annotation implementation for the
    four remaining aliases.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000477
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Preserve both ontology and PREGO annotations when text and scope coincide; do
    not erase source provenance to satisfy the current guard.
  - Use meaningful regression checks, canaries and full acceptance before disposing
    the residual finding.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive mechanism
  coverage.
- The entire current record, all selected native rows, candidate, projection and complete
  generated difference were read. Original PREGO strain-isolation contexts were not
  independently audited.
- The already inspected experiment and Figure 1 are reused; Methods pages 17-19 and
  Figure 1 were re-inspected for this broader owner. No new independent experiment
  has been added.
- The graph is restricted to southeast active-layer soil at one named mountain. It
  does not infer priming of native carbon, a particular mixture component, taxon mediation
  or field flux.
- The schema defines habitat_category as a coarse filesystem/reporting bucket, and
  native landform ancestry supplies TERRESTRIAL. The ontology explicitly allows submerged
  mounts; this category is not interpreted as proof that all members are above water.
- The accepted manuscript remains local under the established restricted-source preference.
  No upload or registration retry.
- Typed ontology evidence is the verified 2026-10-23 release, not a claim about a
  newly fetched latest release.
- Monadnock is the only unique correction in this plan. Four ontology/PREGO collisions
  remain open and cannot be erased by successful graph validation.
- Hidden/ignored-inclusive curation and canonical-review search found no prior target
  match; native overlay loading and recursive review traversal confirmed the selected
  absence.
- No canonical save, maintained mutation, actual event/history, commit or applied
  acceptance. The fixed53 application plan is unchanged.
links:
- https://doi.org/10.1111/1462-2920.15383
- https://pubmed.ncbi.nlm.nih.gov/33393203/
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/mount-adamczyk2021-projection-proof.json
- .temp/soil-causal-20261210/mount-annotation-scope-assessment.json
- .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
```
