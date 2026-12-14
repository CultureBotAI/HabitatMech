# Ridge: a soil experiment and imported annotation scope

- Review: 20261213T090418Z-ridge-soil-exudate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:02:37.146067Z
- Finished UTC: 2026-12-13T09:04:18.282790Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph adds a bounded soil-component response. Three unique ENVO synonym scopes are also corrected in the private projection; seven source collisions remain. This is the same experiment as the mountain proposal, not independent replication. No maintained application is claimed.

## Scope And Provenance

Whole current ridge record, all selected native rows, experimental component scope and annotation limitations.

Selection: ENVO:00000283 from the frozen expanded terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000283 | data/habitats/terrestrial/ridge.yaml | generated | ridge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000283 | Actual exit zero; log SHA256 999ade95dd57105eb05bad9523f98b17f459a822e1de0307bfa2607ee6460f16. |
| Native focused validation: current-strict | passed | True | ENVO:00000283 | Actual exit zero; log SHA256 b968f9826660738ae58fad338062b1afcb533f9ec5511dbdd1c04c6de75872e3. |
| Native focused validation: projection-strict | passed | True | ENVO:00000283 | Actual exit zero; log SHA256 a140b38223d413e1998530b4575d199b54fa3ffc4685beeead7e19392ab731ed. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000283 | Private proposal only. Native event/history, maintained canary, regeneration, products and full QC remain pending. The live QC covers the preceding batch. |

## Scientific And Domain Assessments

### Landform and soil component

identity: supported. Targets: ENVO:00000283.

The source explicitly supports this landform setting. Its sampled soil is a component, not a synonymous habitat. The broader native parent is retained.

### Experimental direction and shared observations

graph: supported. Targets: ENVO:00000283.

One context edge identifies the sampled component; one treatment-response edge retains the within-temperature addition contrast. No landform geometry, slope aspect, native-carbon partitioning or independent replication is inferred.

### Imported associations and typed annotation scope

provenance: concern. Targets: ENVO:00000283.

The input-derived PREGO associations remain separate from the experiment. Their original isolate or sample contexts were not independently audited. Typed non-exact ontology aliases cannot be treated as exact identity.

### Pending application and residual findings

completeness: concern. Targets: ENVO:00000283.

Actual application, full acceptance and an applied review remain pending. A successful graph application alone will not resolve the retained annotation limitations.

## Findings

### F1: Supported soil-component graph is not maintained

minor / open / confirmed; issue key: envo-00000283-adamczyk2021-soil-assay-example-missing.

The current record has no graph. The private proposal has focused validation but awaits actual application and full acceptance.

### F2: Three unique aliases have overstated exact scope

major / open / confirmed; issue key: envo-00000283-unique-synonym-scopes.

Arete should be related; beach ridge and icecap ridge should be narrow under the inspected ENVO release. Three guarded rows repair these privately without altering PREGO or other owners.

### F3: Seven ontology synonym repairs require preserving PREGO annotations

major / open / confirmed; issue key: envo-00000283-synonym-source-collisions.

Beach cusp, crest, cuesta, hogback, rise (seafloor), spur and spur (physiographic) retain overstated ENVO exact scopes. Each also has a PREGO annotation; the current correction guard cannot preserve both sources when changing only the ENVO scope.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist the proposal and apply the verified graph and three exact annotation rows.

- Refresh current input hashes and finding heads; save the scientific proposal before mutation.
- Append one actual graph event and native session history plus one annotation session history; append only the three exact rows to the actual current table, never a stale private table.
- Force and read the canary, regenerate without pruning, inspect complete differences, and run causal, strict, evidence, ontology, corpus, products and full QC.
- Commit accepted work and save an applied scientific follow-up. Retain all unrelated identity, source, taxon and lifecycle fields.
- Resolve only findings proved fixed; retain F3.

### R2

Review a minimal source-preserving annotation implementation before attempting remaining repairs.

- Preserve both ontology and PREGO source annotations when their text and scope coincide; do not erase source provenance to satisfy a guard.
- For missing labels, design an explicit empty-value precondition and verify names and scope; do not silently turn an unknown value into a wildcard.
- Use meaningful regression checks, canaries and full native acceptance before disposing residual findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/ridge.yaml; Whole maintained record | supports | Ridge has an elevated-landform parent, 126 TAXON assertions and 25 displayed PREGO associations. The complete record is EXACT/SEEDED, without a graph or environmental measurements. |
| E2 | .temp/soil-causal-20261210/ridge-adamczyk2021-private/native-rows.json; All 36 selected native rows | supports | The exact identity, hierarchy, synonyms and source metadata were traced. Displayed taxa are a capped subset of the source pool; count and score are not abundance or independent experiments. |
| E3 | https://doi.org/10.1111/1462-2920.15383; Accepted manuscript: selected Experimental Procedures, respiration Results/Discussion and Figure 1 | supports | The source explicitly locates sampled soil on the southeast slope of a ridge. Mixture addition versus water control supports one bounded incubation response at each temperature. |
| E4 | .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json; Previously completed original source and figure reading | supports | The selected southeast samples have four field replicates. No priming, single-compound effect, taxon mediator or field flux is inferred. No new independent experiment has been added. |
| E5 | .temp/soil-causal-20261210/ridge-adamczyk2021-projection-proof.json; Full private corpus comparison | supports | Only causal_graphs, three synonym scopes and their native derived history change for this owner. All 3217 unrelated complete concepts remain unchanged. No actual event or native session history is claimed. |
| E6 | .temp/soil-causal-20261210/mountain-adamczyk2021-private/mountain.yaml; Mountain proposal representing the same experiment | supports | The new owner has distinct graph/node/edge identifiers. The cited observations are shared and do not imply habitat equivalence or independent replication. |
| E7 | .temp/soil-causal-20261210/ridge-annotation-scope-assessment.json; Exact source collisions and native correction constraints | supports | Three aliases have unique source/scope matches; seven have additional PREGO annotations. These limitations are not worked around by deleting annotations or altering source inventories. |
| E8 | https://purl.obolibrary.org/obo/envo.obo; Inspected ENVO release 2026-10-23 stanzas for ENVO:00000283 | supports | Arete is RELATED; beach ridge and icecap ridge are NARROW. Seven further aliases have typed non-exact scopes that conflict with the current flattened import. The cached original and registered object hashes match; no new acquisition or upload. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive mechanism coverage.
- The entire current record, all selected native rows, candidate, projection and complete generated difference were read. Historical source sample contexts were not independently audited.
- The inspected experimental source and Figure 1 are reused from the mountain review. Repeated placement across landform owners is not independent replication.
- The graph is restricted to southeast active-layer soil. No slope-angle or aspect effect, native-carbon priming, particular mixture component, taxon mediator or field flux is inferred.
- The original manuscript is copyright asserted and remains local under the established storage preference. No registration or upload retry.
- The typed ontology evidence is the verified 2026-10-23 release; it is not represented as a new latest-release fetch. A web OLS request failed and was not used as evidence.
- The guarded unique corrections leave seven ridge collisions unresolved.
- Hidden/ignored-inclusive current overlay/correction search and native loading found no existing owner overlay or correction. Recursive canonical reviews found no ridge target review.
- No canonical save, maintained mutation, actual event/history, commit or applied acceptance. The fixed53 batch is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T090418Z-ridge-soil-exudate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Ridge: a soil experiment and imported annotation scope'
started_at: '2026-12-13T09:02:37.146067Z'
finished_at: '2026-12-13T09:04:18.282790Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    native rows, previously inspected primary experiment and figure, typed ontology
    stanzas, private proposal and complete generated difference. No independent peer
    review.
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
  - path: data/habitats/terrestrial/ridge.yaml
    sha256: 684062d4d052801cd627b24b0fd6d4ef555d286be89b4f5b8304a0a36f7ffdc0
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
- target_id: ENVO:00000283
  path: data/habitats/terrestrial/ridge.yaml
  label: ridge
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ridge.yaml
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
summary: A private three-node, two-edge graph adds a bounded soil-component response.
  Three unique ENVO synonym scopes are also corrected in the private projection; seven
  source collisions remain. This is the same experiment as the mountain proposal,
  not independent replication. No maintained application is claimed.
scope:
  description: Whole current ridge record, all selected native rows, experimental
    component scope and annotation limitations.
  selection: ENVO:00000283 from the frozen expanded terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000283
  exclusions:
  - target: Historical PREGO sampling contexts, global synonym extraction and universal
      mechanisms
    reason: Source associations are not the experimental observations. The local proposal
      does not establish mechanisms for every landform or repair global extractor
      semantics.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/ridge-adamczyk2021-private/ridge.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000283
  summary: Actual exit zero; log SHA256 999ade95dd57105eb05bad9523f98b17f459a822e1de0307bfa2607ee6460f16.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/ridge.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000283
  summary: Actual exit zero; log SHA256 b968f9826660738ae58fad338062b1afcb533f9ec5511dbdd1c04c6de75872e3.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/ridge-adamczyk2021-private/projection-ridge.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000283
  summary: Actual exit zero; log SHA256 a140b38223d413e1998530b4575d199b54fa3ffc4685beeead7e19392ab731ed.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000283
  summary: Private proposal only. Native event/history, maintained canary, regeneration,
    products and full QC remain pending. The live QC covers the preceding batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/ridge.yaml
  locator: Whole maintained record
  summary: Ridge has an elevated-landform parent, 126 TAXON assertions and 25 displayed
    PREGO associations. The complete record is EXACT/SEEDED, without a graph or environmental
    measurements.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 684062d4d052801cd627b24b0fd6d4ef555d286be89b4f5b8304a0a36f7ffdc0
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/ridge-adamczyk2021-private/native-rows.json
  locator: All 36 selected native rows
  summary: The exact identity, hierarchy, synonyms and source metadata were traced.
    Displayed taxa are a capped subset of the source pool; count and score are not
    abundance or independent experiments.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 65fe6a60f1f003f3cbbf0f0eddc41084e0cbc09ccc5dc6b322e4cebbb89a628a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.15383
  locator: 'Accepted manuscript: selected Experimental Procedures, respiration Results/Discussion
    and Figure 1'
  summary: The source explicitly locates sampled soil on the southeast slope of a
    ridge. Mixture addition versus water control supports one bounded incubation response
    at each temperature.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 11cf7fb4d5fd4d277bd78aa45459ced0015165e5d384b8f55699bc32b1fcd93e
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
  locator: Previously completed original source and figure reading
  summary: The selected southeast samples have four field replicates. No priming,
    single-compound effect, taxon mediator or field flux is inferred. No new independent
    experiment has been added.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 930fcac7052476060d3a947f478ea1ad9ebb1179c568cbc970b2735bba88388c
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/ridge-adamczyk2021-projection-proof.json
  locator: Full private corpus comparison
  summary: Only causal_graphs, three synonym scopes and their native derived history
    change for this owner. All 3217 unrelated complete concepts remain unchanged.
    No actual event or native session history is claimed.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 0b2b12d3c6d32f59377db6fcdab24e5adebf1200deaeb56518198d9e3196eef3
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/mountain-adamczyk2021-private/mountain.yaml
  locator: Mountain proposal representing the same experiment
  summary: The new owner has distinct graph/node/edge identifiers. The cited observations
    are shared and do not imply habitat equivalence or independent replication.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: b15a8636e2ad499e6ef29f1c8387be4940c0c95822be1cd3db7540737203d922
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/ridge-annotation-scope-assessment.json
  locator: Exact source collisions and native correction constraints
  summary: Three aliases have unique source/scope matches; seven have additional PREGO
    annotations. These limitations are not worked around by deleting annotations or
    altering source inventories.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: c7e7ed9e7e1ddaf89ba5b41726d44e0e7c56826600ed4be07a93f403cc8876cf
- evidence_id: E8
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Inspected ENVO release 2026-10-23 stanzas for ENVO:00000283
  summary: Arete is RELATED; beach ridge and icecap ridge are NARROW. Seven further
    aliases have typed non-exact scopes that conflict with the current flattened import.
    The cached original and registered object hashes match; no new acquisition or
    upload.
  accessed_at: '2026-12-13T09:04:18.282790Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
assessments:
- assessment_id: A1
  area: identity
  topic: Landform and soil component
  outcome: supported
  target_ids:
  - ENVO:00000283
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The source explicitly supports this landform setting. Its sampled soil
    is a component, not a synonymous habitat. The broader native parent is retained.
- assessment_id: A2
  area: graph
  topic: Experimental direction and shared observations
  outcome: supported
  target_ids:
  - ENVO:00000283
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: One context edge identifies the sampled component; one treatment-response
    edge retains the within-temperature addition contrast. No landform geometry, slope
    aspect, native-carbon partitioning or independent replication is inferred.
- assessment_id: A3
  area: provenance
  topic: Imported associations and typed annotation scope
  outcome: concern
  target_ids:
  - ENVO:00000283
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: The input-derived PREGO associations remain separate from the experiment.
    Their original isolate or sample contexts were not independently audited. Typed
    non-exact ontology aliases cannot be treated as exact identity.
- assessment_id: A4
  area: completeness
  topic: Pending application and residual findings
  outcome: concern
  target_ids:
  - ENVO:00000283
  evidence_ids:
  - E5
  - E7
  summary: Actual application, full acceptance and an applied review remain pending.
    A successful graph application alone will not resolve the retained annotation
    limitations.
findings:
- finding_id: F1
  issue_key: envo-00000283-adamczyk2021-soil-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported soil-component graph is not maintained
  description: The current record has no graph. The private proposal has focused validation
    but awaits actual application and full acceptance.
  target_ids:
  - ENVO:00000283
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ridge.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Record-specific supported finding; no universal ecological
    mechanism or independent replication is inferred.
- finding_id: F2
  issue_key: envo-00000283-unique-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Three unique aliases have overstated exact scope
  description: Arete should be related; beach ridge and icecap ridge should be narrow
    under the inspected ENVO release. Three guarded rows repair these privately without
    altering PREGO or other owners.
  target_ids:
  - ENVO:00000283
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
  normalization_reason: Record-specific supported finding; no universal ecological
    mechanism or independent replication is inferred.
- finding_id: F3
  issue_key: envo-00000283-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Seven ontology synonym repairs require preserving PREGO annotations
  description: Beach cusp, crest, cuesta, hogback, rise (seafloor), spur and spur
    (physiographic) retain overstated ENVO exact scopes. Each also has a PREGO annotation;
    the current correction guard cannot preserve both sources when changing only the
    ENVO scope.
  target_ids:
  - ENVO:00000283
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
  normalization_reason: Record-specific supported finding; no universal ecological
    mechanism or independent replication is inferred.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist the proposal and apply the verified
    graph and three exact annotation rows.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000283
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ridge.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Native causal overlay loader, annotation correction hook, seeder and
    write_validated_habitat
  acceptance_checks:
  - Refresh current input hashes and finding heads; save the scientific proposal before
    mutation.
  - Append one actual graph event and native session history plus one annotation session
    history; append only the three exact rows to the actual current table, never a
    stale private table.
  - Force and read the canary, regenerate without pruning, inspect complete differences,
    and run causal, strict, evidence, ontology, corpus, products and full QC.
  - Commit accepted work and save an applied scientific follow-up. Retain all unrelated
    identity, source, taxon and lifecycle fields.
  - Resolve only findings proved fixed; retain F3.
- action_id: R2
  description: Review a minimal source-preserving annotation implementation before
    attempting remaining repairs.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000283
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Preserve both ontology and PREGO source annotations when their text and scope
    coincide; do not erase source provenance to satisfy a guard.
  - For missing labels, design an explicit empty-value precondition and verify names
    and scope; do not silently turn an unknown value into a wildcard.
  - Use meaningful regression checks, canaries and full native acceptance before disposing
    residual findings.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive mechanism
  coverage.
- The entire current record, all selected native rows, candidate, projection and complete
  generated difference were read. Historical source sample contexts were not independently
  audited.
- The inspected experimental source and Figure 1 are reused from the mountain review.
  Repeated placement across landform owners is not independent replication.
- The graph is restricted to southeast active-layer soil. No slope-angle or aspect
  effect, native-carbon priming, particular mixture component, taxon mediator or field
  flux is inferred.
- The original manuscript is copyright asserted and remains local under the established
  storage preference. No registration or upload retry.
- The typed ontology evidence is the verified 2026-10-23 release; it is not represented
  as a new latest-release fetch. A web OLS request failed and was not used as evidence.
- The guarded unique corrections leave seven ridge collisions unresolved.
- Hidden/ignored-inclusive current overlay/correction search and native loading found
  no existing owner overlay or correction. Recursive canonical reviews found no ridge
  target review.
- No canonical save, maintained mutation, actual event/history, commit or applied
  acceptance. The fixed53 batch is unchanged.
links:
- https://doi.org/10.1111/1462-2920.15383
- https://pubmed.ncbi.nlm.nih.gov/33393203/
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/ridge-adamczyk2021-projection-proof.json
- .temp/soil-causal-20261210/ridge-annotation-scope-assessment.json
- .temp/soil-causal-20261210/mountain-adamczyk2021-source-reading.json
```
