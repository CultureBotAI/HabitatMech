# Plain: a Namib soil hydration example and imported synonym-scope defects

- Review: 20261213T072603Z-plain-namib-hydration-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T07:21:57.682314Z
- Finished UTC: 2026-12-13T07:26:03.840454Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A local Namib gravel-plain soil experiment supports a bounded hydrogen-uptake graph. The three imported ENVO synonyms have related scope in the inspected ontology. Only the singleton interfluve correction is privately projected; two source collisions and two unlabeled taxon associations remain unresolved. Maintained application and full acceptance are pending.

## Scope And Provenance

Whole plain record, all forty selected native rows, ontology identity and typed synonyms, selected Namib soil experiment and complete private projection.

Selection: Graphless soil-adjacent terrestrial owner in the expanded routing inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000086 | data/habitats/terrestrial/plain.yaml | generated | plain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation overlay | passed | True | ENVO:00000086 | Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-overlay.log SHA256 f083c4477fb9b5e0c7208a0954ab9a226f6493a5572f2b39860d6c6a3bf509f1. |
| Native focused validation current-strict | passed | True | ENVO:00000086 | Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-current-strict.log SHA256 5d9c3a54d12322e2a2385090765840663595a43740869ce37ab35209980f9e95. |
| Native focused validation projection-strict | passed | True | ENVO:00000086 | Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-projection-strict.log SHA256 675bf4465a69c562fbf1b6ebdc44b697bd505e6fcc9816f237adfa344a264634. |
| Maintained full acceptance | unavailable | True | ENVO:00000086 | The private projection is not included in prior committed QC. Maintained application and all required generation/product checks remain pending. |

## Scientific And Domain Assessments

### Landform and sampled soil distinction

identity: supported. Targets: ENVO:00000086.

Preserve the broad plain landform and its surface-landform parent. The primary Methods explicitly identify the sampled Namib gravel plain. A distinct surface-soil node prevents equivalence between the sampled compartment and the entire landform; no original PREGO specimen is identified.

### Namib wetting comparison

evidence: supported. Targets: ENVO:00000086.

The selected assay compares native dry with experimentally wetted soil. Original Figure 5c/d supports faster uptake after wetting with heat-killed controls. Distinct panel time scales and the separate Australian protocol are preserved.

### Biological endpoint without a named molecular mediator

graph: supported. Targets: ENVO:00000086.

The four-node graph records a supported biological uptake response measured by headspace depletion. It does not promote metagenomic gene predictions, taxon abundance or Australian carbon-tracer results into a Namib causal mechanism.

### Three imported synonym scopes and two source collisions

consistency: concern. Targets: ENVO:00000086.

All three ENVO exact annotations conflict with related scope in the inspected original. The native private projection corrects interfluve. Llanos and outwash plain each also have an independent PREGO related annotation, so a source-preserving representation is required before completing those repairs.

### Imported counts, taxa and status

consistency: supported. Targets: ENVO:00000086.

Preserve 2589 TAXON assertions, all 25 ranks and scores, environmental_samples channel and derived SEEDED status. The separate upstream direct-assertion count is not added to the TAXON count. These annotations are not experimental mediators or 2589 independent sites.

### Supported local example and remaining acceptance

completeness: concern. Targets: ENVO:00000086.

The private graph provides one local laboratory contrast. Application and full acceptance remain pending; the experiment does not establish exhaustive plain-soil mechanisms or validate all imported associations.

### Two unlabeled source associations

provenance: unknown. Targets: ENVO:00000086.

Taxids 104660 and 328552 at ranks 8 and 17 have blank labels in both frozen source rows and the current record. Their original sample roles and current scientific names were not independently reconstructed; no biological absence, false occurrence or causal role is inferred.

## Findings

### F1: Supported hydration graph is missing

minor / open / confirmed; issue key: envo-00000086-namib-hydration-example-missing.

The source-backed graph is privately validated but absent from the maintained record.

### F2: Three related ENVO synonyms are represented as exact

major / open / confirmed; issue key: envo-00000086-flattened-ontology-synonym-scopes.

The inspected original types interfluve, llanos and outwash plain as RELATED. A guarded interfluve correction is ready but unapplied. The other two names also carry PREGO related annotations; their correction requires preserving both sources rather than overwriting one. This major finding remains open after the bounded singleton repair until all three scopes are resolved.

### F3: Two ranked associations retain missing scientific labels

minor / open / confirmed; issue key: envo-00000086-prego-unlabeled-association-provenance.

Ranks 8 and 17 retain taxids 104660 and 328552 without source labels. Original sample roles have not been inspected. Preserve the attributed observations without asserting characteristic presence, deleting them, or assigning them as the experimental hydrogen-uptake actors.

## Recommended Actions And Acceptance Checks

### R1

Persist the assessed proposal and apply the exact graph plus interfluve correction after preceding acceptance; retain the two unresolved synonym-source collisions.

- Recheck current owner, source hashes, native inputs, absent overlay and exact synonym preconditions.
- Append only the reviewed correction to the actual current table; append one graph event and two native session histories.
- Read forced canary and full regeneration; preserve counts, taxa, identity, hierarchy and all inference limits.
- Pass required schema, evidence, ontology, reproduction, rendering and full QC checks, then save an applied scientific follow-up.
- Do not resolve the full three-synonym finding merely because interfluve is corrected; preserve both ENVO and PREGO source attribution for the remaining names.

### R2

Resolve the remaining two synonym-source collisions and unlabeled association provenance through inspected source evidence and supported native inputs.

- Retain both independent sources when restoring llanos and outwash plain to related scope.
- Verify exact taxon identities and original sample roles before adding supported labels; do not invent missing-value sentinels or hand-edit generated records.
- Regenerate and inspect the affected record, run applicable native checks and retain finding continuity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/plain.yaml; Whole record | supports | Exact ENVO plain identity and SEEDED status; one PREGO attestation counts 2589 TAXON assertions and supplies 25 ranked associations. No causal graph is maintained. |
| E2 | .temp/soil-causal-20261210/plain-current-native-context.json; All 40 captured native rows and exact-owner absence search | supports | PATHS, ontology identity and incident hierarchy edges, PREGO summary and 25 ranked source rows read. Exact-owner overlay traversal and canonical/private review search included hidden and ignored paths; no target-matched predecessor was found. |
| E3 | https://doi.org/10.1128/mSystems.01131-20; Original Results pages 9-10, Figure 5 page 11, Methods pages 13 and 15 | supports | Original Namib setting, separate wetting protocol, measured gas uptake and heat-killed controls inspected. The Australian assay is not transferred. |
| E4 | .temp/soil-causal-20261210/plain-jordaan2020-source-assessment.json; Primary interpretation and visual-inspection hashes | supports | Retains sample-replication uncertainty, different figure time scales and exclusions of pooled effects and untested gene mediation. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained release 2026-10-23: complete plain and surface-landform stanzas | supports | Plain is a surface landform. Interfluve, llanos and outwash plain are explicitly RELATED synonyms; the generated ENVO annotations are EXACT. The first is a singleton source, while the latter two coexist with PREGO related annotations. |
| E6 | .temp/soil-causal-20261210/plain-jordaan2020-projection-proof.json; Complete native private composition and focused checks | supports | Only one complete concept changes; all 3217 unrelated concepts remain equal. |
| E7 | .temp/soil-causal-20261210/gibber-jordaan2020-registration-verified.json; Previously imported original and exact local object/record verification | supports | Existing CC BY original, hash-named local object and registered metadata were reverified. The earlier catalog/get and ingestion receipts remain historical: ingestion exited 2 and publication remains pending. This reuse made no acquisition, ingestion or publication retry. |

## Limits And Additional Notes

- Same-agent partial assessment; no independent peer review or exhaustive primary-source search.
- Whole current record, all forty selected native rows, complete private candidate, projection and generated diff were read.
- For this reuse, original Figure 5 and Methods pages 13 and 15 were visually read and the selected Results on pages 9-10 were read in the validated extraction. Other article sections and raw data were not newly reanalysed.
- Three independent assay samples are reported; the number and independence of original Namib field collections remain insufficiently specified.
- Figure 5 time scales differ. No pooled three-desert fold change or P-value, precise rate constant, named organism, hydrogenase or carbon-fixation mediator is assigned to the Namib contrast.
- The same Namib assay is used for the separate stony-desert proposal, not an independent experiment. The Australian hydration and isotope protocols are not transferred.
- Only interfluve is corrected privately. The llanos and outwash plain ENVO/PREGO collisions remain unresolved, as do two blank taxon labels and original sampling roles.
- Existing local source and registered-object hashes match. The previous exit-2 publication state remains pending; no new acquisition, get, ingestion or upload occurred.
- Roley and Pendall source assessments were consulted as alternatives but are not graph evidence; their originals were not newly inspected for this proposal.
- Canonical proposal persistence, actual graph event and histories, maintained regeneration, commit and full QC remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T072603Z-plain-namib-hydration-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Plain: a Namib soil hydration example and imported synonym-scope defects'
started_at: '2026-12-13T07:21:57.682314Z'
finished_at: '2026-12-13T07:26:03.840454Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate whole-record assessment, selected primary
    sections and original figure inspection, and native projection review. No independent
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
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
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
  - path: data/habitats/terrestrial/plain.yaml
    sha256: c7fe5cf915a9adcd25e5bfff4089da60d06e36cb2373be88afc12d8a67ad24de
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
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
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
- target_id: ENVO:00000086
  path: data/habitats/terrestrial/plain.yaml
  label: plain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plain.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
summary: A local Namib gravel-plain soil experiment supports a bounded hydrogen-uptake
  graph. The three imported ENVO synonyms have related scope in the inspected ontology.
  Only the singleton interfluve correction is privately projected; two source collisions
  and two unlabeled taxon associations remain unresolved. Maintained application and
  full acceptance are pending.
scope:
  description: Whole plain record, all forty selected native rows, ontology identity
    and typed synonyms, selected Namib soil experiment and complete private projection.
  selection: Graphless soil-adjacent terrestrial owner in the expanded routing inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000086
  exclusions:
  - target: Other plains, stony desert and gibber plain soil
    reason: These are distinct owners or field settings. The same Namib experiment
      also appears in the stony-desert proposal and is not independent replication.
      The Australian experiment is not transferred.
checks:
- check_id: C1
  name: Native focused validation overlay
  command: just validate-causal .temp/soil-causal-20261210/plain-jordaan2020-private/plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000086
  summary: Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-overlay.log
    SHA256 f083c4477fb9b5e0c7208a0954ab9a226f6493a5572f2b39860d6c6a3bf509f1.
- check_id: C2
  name: Native focused validation current-strict
  command: just validate-strict data/habitats/terrestrial/plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000086
  summary: Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-current-strict.log
    SHA256 5d9c3a54d12322e2a2385090765840663595a43740869ce37ab35209980f9e95.
- check_id: C3
  name: Native focused validation projection-strict
  command: just validate-strict .temp/soil-causal-20261210/plain-jordaan2020-private/projection-plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000086
  summary: Actual exit zero. Log .temp/soil-causal-20261210/plain-jordaan2020-projection-strict.log
    SHA256 675bf4465a69c562fbf1b6ebdc44b697bd505e6fcc9816f237adfa344a264634.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000086
  summary: The private projection is not included in prior committed QC. Maintained
    application and all required generation/product checks remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/plain.yaml
  locator: Whole record
  summary: Exact ENVO plain identity and SEEDED status; one PREGO attestation counts
    2589 TAXON assertions and supplies 25 ranked associations. No causal graph is
    maintained.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: c7fe5cf915a9adcd25e5bfff4089da60d06e36cb2373be88afc12d8a67ad24de
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/plain-current-native-context.json
  locator: All 40 captured native rows and exact-owner absence search
  summary: PATHS, ontology identity and incident hierarchy edges, PREGO summary and
    25 ranked source rows read. Exact-owner overlay traversal and canonical/private
    review search included hidden and ignored paths; no target-matched predecessor
    was found.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: f5820fe1214ef82dee97fc311d9bf7c1f3cec60c8400dc4ca176b44f1489976f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01131-20
  locator: Original Results pages 9-10, Figure 5 page 11, Methods pages 13 and 15
  summary: Original Namib setting, separate wetting protocol, measured gas uptake
    and heat-killed controls inspected. The Australian assay is not transferred.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: 7e57617109d09928e150cd6bd260e09ffc12728fa09cc4ef978e6058a648e9ca
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/plain-jordaan2020-source-assessment.json
  locator: Primary interpretation and visual-inspection hashes
  summary: Retains sample-replication uncertainty, different figure time scales and
    exclusions of pooled effects and untested gene mediation.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: 311f7949984d8bed11a22468d3c3b1cd2026dae32dda1f3c6b723c6cbe006c19
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: 'Retained release 2026-10-23: complete plain and surface-landform stanzas'
  summary: Plain is a surface landform. Interfluve, llanos and outwash plain are explicitly
    RELATED synonyms; the generated ENVO annotations are EXACT. The first is a singleton
    source, while the latter two coexist with PREGO related annotations.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/plain-jordaan2020-projection-proof.json
  locator: Complete native private composition and focused checks
  summary: Only one complete concept changes; all 3217 unrelated concepts remain equal.
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: b2825644cb127caa720c62dc5f983ab3e040664fa22f7e8f7c196c82b8282ce7
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/gibber-jordaan2020-registration-verified.json
  locator: Previously imported original and exact local object/record verification
  summary: 'Existing CC BY original, hash-named local object and registered metadata
    were reverified. The earlier catalog/get and ingestion receipts remain historical:
    ingestion exited 2 and publication remains pending. This reuse made no acquisition,
    ingestion or publication retry.'
  accessed_at: '2026-12-13T07:26:03.840454Z'
  support: supports
  snapshot_sha256: 4ea5c18013727d375fcf0cc9c891c1543b712e069627c63d179655b84d7fed47
assessments:
- assessment_id: A1
  area: identity
  topic: Landform and sampled soil distinction
  outcome: supported
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Preserve the broad plain landform and its surface-landform parent. The
    primary Methods explicitly identify the sampled Namib gravel plain. A distinct
    surface-soil node prevents equivalence between the sampled compartment and the
    entire landform; no original PREGO specimen is identified.
- assessment_id: A2
  area: evidence
  topic: Namib wetting comparison
  outcome: supported
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E3
  - E4
  summary: The selected assay compares native dry with experimentally wetted soil.
    Original Figure 5c/d supports faster uptake after wetting with heat-killed controls.
    Distinct panel time scales and the separate Australian protocol are preserved.
- assessment_id: A3
  area: graph
  topic: Biological endpoint without a named molecular mediator
  outcome: supported
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E3
  - E4
  - E6
  summary: The four-node graph records a supported biological uptake response measured
    by headspace depletion. It does not promote metagenomic gene predictions, taxon
    abundance or Australian carbon-tracer results into a Namib causal mechanism.
- assessment_id: A4
  area: consistency
  topic: Three imported synonym scopes and two source collisions
  outcome: concern
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E5
  - E6
  summary: All three ENVO exact annotations conflict with related scope in the inspected
    original. The native private projection corrects interfluve. Llanos and outwash
    plain each also have an independent PREGO related annotation, so a source-preserving
    representation is required before completing those repairs.
- assessment_id: A5
  area: consistency
  topic: Imported counts, taxa and status
  outcome: supported
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve 2589 TAXON assertions, all 25 ranks and scores, environmental_samples
    channel and derived SEEDED status. The separate upstream direct-assertion count
    is not added to the TAXON count. These annotations are not experimental mediators
    or 2589 independent sites.
- assessment_id: A6
  area: completeness
  topic: Supported local example and remaining acceptance
  outcome: concern
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The private graph provides one local laboratory contrast. Application and
    full acceptance remain pending; the experiment does not establish exhaustive plain-soil
    mechanisms or validate all imported associations.
- assessment_id: A7
  area: provenance
  topic: Two unlabeled source associations
  outcome: unknown
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  summary: Taxids 104660 and 328552 at ranks 8 and 17 have blank labels in both frozen
    source rows and the current record. Their original sample roles and current scientific
    names were not independently reconstructed; no biological absence, false occurrence
    or causal role is inferred.
findings:
- finding_id: F1
  issue_key: envo-00000086-namib-hydration-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported hydration graph is missing
  description: The source-backed graph is privately validated but absent from the
    maintained record.
  target_ids:
  - ENVO:00000086
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plain.yaml
    role: Conditional future owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
- finding_id: F2
  issue_key: envo-00000086-flattened-ontology-synonym-scopes
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Three related ENVO synonyms are represented as exact
  description: The inspected original types interfluve, llanos and outwash plain as
    RELATED. A guarded interfluve correction is ready but unapplied. The other two
    names also carry PREGO related annotations; their correction requires preserving
    both sources rather than overwriting one. This major finding remains open after
    the bounded singleton repair until all three scopes are resolved.
  target_ids:
  - ENVO:00000086
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
- finding_id: F3
  issue_key: envo-00000086-prego-unlabeled-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Two ranked associations retain missing scientific labels
  description: Ranks 8 and 17 retain taxids 104660 and 328552 without source labels.
    Original sample roles have not been inspected. Preserve the attributed observations
    without asserting characteristic presence, deleting them, or assigning them as
    the experimental hydrogen-uptake actors.
  target_ids:
  - ENVO:00000086
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen source associations; trace original provenance and use a supported
      native correction surface
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded source-provenance and label gap; the record habitat
    identity and independent experimental comparison are not rejected.
actions:
- action_id: R1
  description: Persist the assessed proposal and apply the exact graph plus interfluve
    correction after preceding acceptance; retain the two unresolved synonym-source
    collisions.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000086
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plain.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  generator: Native causal overlay and annotation loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck current owner, source hashes, native inputs, absent overlay and exact
    synonym preconditions.
  - Append only the reviewed correction to the actual current table; append one graph
    event and two native session histories.
  - Read forced canary and full regeneration; preserve counts, taxa, identity, hierarchy
    and all inference limits.
  - Pass required schema, evidence, ontology, reproduction, rendering and full QC
    checks, then save an applied scientific follow-up.
  - Do not resolve the full three-synonym finding merely because interfluve is corrected;
    preserve both ENVO and PREGO source attribution for the remaining names.
- action_id: R2
  description: Resolve the remaining two synonym-source collisions and unlabeled association
    provenance through inspected source evidence and supported native inputs.
  finding_ids:
  - F2
  - F3
  target_ids:
  - ENVO:00000086
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen source associations; trace original provenance and use a supported
      native correction surface
  acceptance_checks:
  - Retain both independent sources when restoring llanos and outwash plain to related
    scope.
  - Verify exact taxon identities and original sample roles before adding supported
    labels; do not invent missing-value sentinels or hand-edit generated records.
  - Regenerate and inspect the affected record, run applicable native checks and retain
    finding continuity.
limitations:
- Same-agent partial assessment; no independent peer review or exhaustive primary-source
  search.
- Whole current record, all forty selected native rows, complete private candidate,
  projection and generated diff were read.
- For this reuse, original Figure 5 and Methods pages 13 and 15 were visually read
  and the selected Results on pages 9-10 were read in the validated extraction. Other
  article sections and raw data were not newly reanalysed.
- Three independent assay samples are reported; the number and independence of original
  Namib field collections remain insufficiently specified.
- Figure 5 time scales differ. No pooled three-desert fold change or P-value, precise
  rate constant, named organism, hydrogenase or carbon-fixation mediator is assigned
  to the Namib contrast.
- The same Namib assay is used for the separate stony-desert proposal, not an independent
  experiment. The Australian hydration and isotope protocols are not transferred.
- Only interfluve is corrected privately. The llanos and outwash plain ENVO/PREGO
  collisions remain unresolved, as do two blank taxon labels and original sampling
  roles.
- Existing local source and registered-object hashes match. The previous exit-2 publication
  state remains pending; no new acquisition, get, ingestion or upload occurred.
- Roley and Pendall source assessments were consulted as alternatives but are not
  graph evidence; their originals were not newly inspected for this proposal.
- Canonical proposal persistence, actual graph event and histories, maintained regeneration,
  commit and full QC remain pending.
links:
- https://doi.org/10.1128/mSystems.01131-20
```
