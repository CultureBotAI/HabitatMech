# Stony desert: Namib soil hydration response and broad synonym repair

- Review: 20261213T061453Z-stony-desert-namib-hydration-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T06:10:52.707750Z
- Finished UTC: 2026-12-13T06:14:53.618931Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A local Namib gravel-plain soil wetting experiment supports a scoped hydrogen-uptake graph. The original ontology also supports changing the imported desert synonym from exact to broad. Both are privately projected, with maintained application and full acceptance pending.

## Scope And Provenance

Whole stony-desert record, all exact native rows and source assertions, ontology identity and synonym scope, selected Namib experiment and complete private projection.

Selection: Graphless soil-adjacent terrestrial owner in the expanded routing inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd8cad43b0d172280366445443c49695899b9e1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000183 | data/habitats/terrestrial/stony_desert.yaml | generated | stony desert |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation overlay | passed | True | ENVO:00000183 | Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-overlay.log SHA256 4ebfd1b72451cbdf6f6e8a69c33e8ecc7576a0b3162ed6798fc65ff695c316b2. |
| Native focused validation current-strict | passed | True | ENVO:00000183 | Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-current-strict.log SHA256 a13659dae4bf54449f00588ba9cd4b3f03564b1f90fa444880eafd260756d57a. |
| Native focused validation projection-strict | passed | True | ENVO:00000183 | Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-projection-strict.log SHA256 c107ac946dc27266fc5573bb62507b1b6487c9ff5968539c0b34ed80cdd923bf. |
| Maintained full acceptance | unavailable | True | ENVO:00000183 | The private projection is not included in prior committed QC. Maintained application and all required generation/product checks remain pending. |

## Scientific And Domain Assessments

### Landform and sampled soil distinction

identity: supported. Targets: ENVO:00000183.

Retain the native stony-desert landform and its desert-area parent. The reported gravel plain is a local setting example; a separate soil node prevents equating a soil sample with the whole landform.

### Namib wetting comparison

evidence: supported. Targets: ENVO:00000183.

The selected assay compares native dry with experimentally wetted soil. Original Figure 5c/d supports faster uptake after wetting with heat-killed controls. Distinct panel time scales and the separate Australian protocol are preserved.

### Biological endpoint without a named molecular mediator

graph: supported. Targets: ENVO:00000183.

The four-node graph records a supported biological uptake response measured by headspace depletion. It does not promote metagenomic gene predictions, taxon abundance or Australian carbon-tracer results into a Namib causal mechanism.

### Desert synonym scope

consistency: concern. Targets: ENVO:00000183.

The generic term desert lacks the defining surface restriction. A guarded EXACT-to-BROAD correction restores the inspected ontology assertion without changing raw source inventories or habitat identity.

### Imported counts, taxa and status

consistency: supported. Targets: ENVO:00000183.

Preserve the 193 TAXON assertion unit and ranked top-25 candidate associations, scores and evidence channel. They are not 193 sampled sites or causal actors. SEEDED status remains derived from unchanged native decisions; the graph does not confer whole-record REVIEWED status.

### Supported local example and remaining acceptance

completeness: concern. Targets: ENVO:00000183.

The supported proposal remains unapplied. One laboratory response does not prove exhaustive desert mechanisms or independent verification of all imported PREGO associations.

## Findings

### F1: Supported hydration graph is missing

minor / open / confirmed; issue key: envo-00000183-namib-hydration-example-missing.

The source-backed graph is privately validated but absent from the maintained record.

### F2: Generic desert synonym is incorrectly exact

major / open / confirmed; issue key: envo-00000183-desert-synonym-scope.

Restore the BROAD scope through the reviewed native annotation row.

## Recommended Actions And Acceptance Checks

### R1

Persist the assessed proposal and then apply the exact graph and synonym correction after preceding acceptance.

- Recheck current owner, source hashes, native inputs, absent overlay and exact synonym preconditions.
- Append only the reviewed correction to the actual current table; append one graph event and two native session histories.
- Read forced canary and full regeneration; preserve counts, taxa, identity, hierarchy and all inference limits.
- Pass required schema, evidence, ontology, reproduction, rendering and full QC checks, then save an applied scientific follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/stony_desert.yaml; Whole record | supports | Ontology-grounded and SEEDED; one PREGO attestation counts 193 TAXON assertions, with 25 ranked associations. No causal graph. |
| E2 | .temp/soil-causal-20261210/stony-desert-current-native-context.json; All 29 captured rows and exact-owner absence search | supports | PATHS, ontology identity and parent, PREGO summary and 25 ranked rows read. Hidden and ignored private review inputs were included in the search. |
| E3 | https://doi.org/10.1128/mSystems.01131-20; Original Results pages 9-10, Figure 5 page 11, Methods pages 13 and 15 | supports | Original Namib setting, separate wetting protocol, measured gas uptake and heat-killed controls inspected. The Australian assay is not transferred. |
| E4 | .temp/soil-causal-20261210/stony-desert-jordaan2020-source-assessment.json; Primary interpretation and visual-inspection hashes | supports | Retains sample-replication uncertainty, different figure time scales and exclusions of pooled effects and untested gene mediation. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained release 2026-10-23: full stony desert, rocky desert and desert area stanzas | supports | The stony-desert definition requires a gravel or stone surface; desert is BROAD, not EXACT. The current desert-area parent is consistent. |
| E6 | .temp/soil-causal-20261210/stony-desert-jordaan2020-projection-proof.json; Complete native private composition and focused checks | supports | Only one complete concept changes; all 3217 unrelated concepts remain equal. |
| E7 | .temp/soil-causal-20261210/gibber-jordaan2020-registration-verified.json; Previously imported original and exact local object/record verification | supports | CC BY original reused and rehashed. Prior actual ingestion exited 2. Current catalog found that version; retrieval failed generically, so the existing verified original was used without re-download or publication retry. |

## Limits And Additional Notes

- Same-agent assessment; no independent peer review or exhaustive scientific search.
- Whole maintained record, all 29 captured native rows, candidate, projection and full generated diff were read.
- Selected primary Results, Methods and Discussion sections were read and original pages 1, 11, 13 and 15 visually inspected. Other raw data and cited literature were not independently reanalysed.
- The paper reports three independent assay samples; original field-site replication is insufficiently specified and is not invented.
- The combined three-desert fold response and P-value are not assigned to Namib alone. No exact rate, hydrogenase, species or carbon-fixation pathway is curated.
- The 25 ranked PREGO associations were checked against frozen inputs, not independently traced to original environmental evidence.
- The original is already durably imported. Current catalog lookup found its version, but get failed generically; existing object and metadata hashes were independently verified. Prior publication receipt remains pending, without a new sharing claim.
- Schlesinger 2003, Gwizdala 2021 and Bosch 2024 were screened as leads only and are not graph evidence.
- Canonical proposal persistence, actual graph event and histories, maintained regeneration, commit and full QC remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T061453Z-stony-desert-namib-hydration-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stony desert: Namib soil hydration response and broad synonym repair'
started_at: '2026-12-13T06:10:52.707750Z'
finished_at: '2026-12-13T06:14:53.618931Z'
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
  git_revision: cd8cad43b0d172280366445443c49695899b9e1e
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/stony_desert.yaml
    sha256: efafb56aacb58f5219aaac6497be6b2eec0c6425ff56822fa9c0d3e1c4935824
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000183
  path: data/habitats/terrestrial/stony_desert.yaml
  label: stony desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stony_desert.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
summary: A local Namib gravel-plain soil wetting experiment supports a scoped hydrogen-uptake
  graph. The original ontology also supports changing the imported desert synonym
  from exact to broad. Both are privately projected, with maintained application and
  full acceptance pending.
scope:
  description: Whole stony-desert record, all exact native rows and source assertions,
    ontology identity and synonym scope, selected Namib experiment and complete private
    projection.
  selection: Graphless soil-adjacent terrestrial owner in the expanded routing inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000183
  exclusions:
  - target: Rocky desert, gibber plain soil and other desert owners
    reason: Distinct native records. The existing gibber graph was contextual only
      and is not edited or counted as new coverage.
checks:
- check_id: C1
  name: Native focused validation overlay
  command: just validate-causal .temp/soil-causal-20261210/stony-desert-jordaan2020-private/stony_desert.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000183
  summary: Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-overlay.log
    SHA256 4ebfd1b72451cbdf6f6e8a69c33e8ecc7576a0b3162ed6798fc65ff695c316b2.
- check_id: C2
  name: Native focused validation current-strict
  command: just validate-strict data/habitats/terrestrial/stony_desert.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000183
  summary: Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-current-strict.log
    SHA256 a13659dae4bf54449f00588ba9cd4b3f03564b1f90fa444880eafd260756d57a.
- check_id: C3
  name: Native focused validation projection-strict
  command: just validate-strict .temp/soil-causal-20261210/stony-desert-jordaan2020-private/projection-stony_desert.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000183
  summary: Actual exit zero. Log .temp/soil-causal-20261210/stony-desert-jordaan2020-projection-strict.log
    SHA256 c107ac946dc27266fc5573bb62507b1b6487c9ff5968539c0b34ed80cdd923bf.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000183
  summary: The private projection is not included in prior committed QC. Maintained
    application and all required generation/product checks remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/stony_desert.yaml
  locator: Whole record
  summary: Ontology-grounded and SEEDED; one PREGO attestation counts 193 TAXON assertions,
    with 25 ranked associations. No causal graph.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: efafb56aacb58f5219aaac6497be6b2eec0c6425ff56822fa9c0d3e1c4935824
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/stony-desert-current-native-context.json
  locator: All 29 captured rows and exact-owner absence search
  summary: PATHS, ontology identity and parent, PREGO summary and 25 ranked rows read.
    Hidden and ignored private review inputs were included in the search.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: 837909213e59e85491ef579480a367ea8b35590fd55f0c4525321dc0a6a21efb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/mSystems.01131-20
  locator: Original Results pages 9-10, Figure 5 page 11, Methods pages 13 and 15
  summary: Original Namib setting, separate wetting protocol, measured gas uptake
    and heat-killed controls inspected. The Australian assay is not transferred.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: 7e57617109d09928e150cd6bd260e09ffc12728fa09cc4ef978e6058a648e9ca
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/stony-desert-jordaan2020-source-assessment.json
  locator: Primary interpretation and visual-inspection hashes
  summary: Retains sample-replication uncertainty, different figure time scales and
    exclusions of pooled effects and untested gene mediation.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: 5df299e8b99e3015fe47829b23923592aa11cd65fe95b5e22d4b215c54d70f3e
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: 'Retained release 2026-10-23: full stony desert, rocky desert and desert
    area stanzas'
  summary: The stony-desert definition requires a gravel or stone surface; desert
    is BROAD, not EXACT. The current desert-area parent is consistent.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/stony-desert-jordaan2020-projection-proof.json
  locator: Complete native private composition and focused checks
  summary: Only one complete concept changes; all 3217 unrelated concepts remain equal.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: a77d4a38b9ac047357fabde437d29c412b2fc0fdefdc19f239485f08cdfd4194
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/gibber-jordaan2020-registration-verified.json
  locator: Previously imported original and exact local object/record verification
  summary: CC BY original reused and rehashed. Prior actual ingestion exited 2. Current
    catalog found that version; retrieval failed generically, so the existing verified
    original was used without re-download or publication retry.
  accessed_at: '2026-12-13T06:14:53.618931Z'
  support: supports
  snapshot_sha256: 4ea5c18013727d375fcf0cc9c891c1543b712e069627c63d179655b84d7fed47
assessments:
- assessment_id: A1
  area: identity
  topic: Landform and sampled soil distinction
  outcome: supported
  target_ids:
  - ENVO:00000183
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: Retain the native stony-desert landform and its desert-area parent. The
    reported gravel plain is a local setting example; a separate soil node prevents
    equating a soil sample with the whole landform.
- assessment_id: A2
  area: evidence
  topic: Namib wetting comparison
  outcome: supported
  target_ids:
  - ENVO:00000183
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
  - ENVO:00000183
  evidence_ids:
  - E3
  - E4
  - E6
  summary: The four-node graph records a supported biological uptake response measured
    by headspace depletion. It does not promote metagenomic gene predictions, taxon
    abundance or Australian carbon-tracer results into a Namib causal mechanism.
- assessment_id: A4
  area: consistency
  topic: Desert synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000183
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The generic term desert lacks the defining surface restriction. A guarded
    EXACT-to-BROAD correction restores the inspected ontology assertion without changing
    raw source inventories or habitat identity.
- assessment_id: A5
  area: consistency
  topic: Imported counts, taxa and status
  outcome: supported
  target_ids:
  - ENVO:00000183
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve the 193 TAXON assertion unit and ranked top-25 candidate associations,
    scores and evidence channel. They are not 193 sampled sites or causal actors.
    SEEDED status remains derived from unchanged native decisions; the graph does
    not confer whole-record REVIEWED status.
- assessment_id: A6
  area: completeness
  topic: Supported local example and remaining acceptance
  outcome: concern
  target_ids:
  - ENVO:00000183
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The supported proposal remains unapplied. One laboratory response does
    not prove exhaustive desert mechanisms or independent verification of all imported
    PREGO associations.
findings:
- finding_id: F1
  issue_key: envo-00000183-namib-hydration-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported hydration graph is missing
  description: The source-backed graph is privately validated but absent from the
    maintained record.
  target_ids:
  - ENVO:00000183
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stony_desert.yaml
    role: Conditional future owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
- finding_id: F2
  issue_key: envo-00000183-desert-synonym-scope
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Generic desert synonym is incorrectly exact
  description: Restore the BROAD scope through the reviewed native annotation row.
  target_ids:
  - ENVO:00000183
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
actions:
- action_id: R1
  description: Persist the assessed proposal and then apply the exact graph and synonym
    correction after preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000183
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stony_desert.yaml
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
limitations:
- Same-agent assessment; no independent peer review or exhaustive scientific search.
- Whole maintained record, all 29 captured native rows, candidate, projection and
  full generated diff were read.
- Selected primary Results, Methods and Discussion sections were read and original
  pages 1, 11, 13 and 15 visually inspected. Other raw data and cited literature were
  not independently reanalysed.
- The paper reports three independent assay samples; original field-site replication
  is insufficiently specified and is not invented.
- The combined three-desert fold response and P-value are not assigned to Namib alone.
  No exact rate, hydrogenase, species or carbon-fixation pathway is curated.
- The 25 ranked PREGO associations were checked against frozen inputs, not independently
  traced to original environmental evidence.
- The original is already durably imported. Current catalog lookup found its version,
  but get failed generically; existing object and metadata hashes were independently
  verified. Prior publication receipt remains pending, without a new sharing claim.
- Schlesinger 2003, Gwizdala 2021 and Bosch 2024 were screened as leads only and are
  not graph evidence.
- Canonical proposal persistence, actual graph event and histories, maintained regeneration,
  commit and full QC remain pending.
links:
- https://doi.org/10.1128/mSystems.01131-20
```
