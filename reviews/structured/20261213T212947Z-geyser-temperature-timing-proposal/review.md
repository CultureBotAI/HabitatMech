# Geyser: temperature-dependent assay timing and a broader synonym

- Review: 20261213T212947Z-geyser-temperature-timing-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T21:17:00Z
- Finished UTC: 2026-12-13T21:29:47.181888Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private proposal adds the earlier sampled detection of cell-attributable bicarbonate incorporation in erupted-water microcosms at 90 rather than 70 degrees C. It also restores the upstream broad synonym scope of thermal feature. No cumulative-fixation increase, field rate or taxon-specific pathway is claimed.

## Scope And Provenance

One ENVO geyser record, its exact PREGO source and one erupted-water temperature experiment.

Selection: ENVO:00000050 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000050 | data/habitats/terrestrial/geyser.yaml | generated | geyser |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000050 | Actual focused validation; log SHA256 1a7437976e1aa1b4d71b761d1c4608efa33e751e35cc50e43b2417d8224da9bd. |
| current-strict | passed | True | ENVO:00000050 | Actual focused validation; log SHA256 c54a513048d026b6ab85ce8029763188892e99433d4968e6dc7099650cbc89d6. |
| projection-strict | passed | True | ENVO:00000050 | Actual focused validation; log SHA256 f45e311a2051e81fac5a75cf927e5b4c548a735817d17f185b0618d9ccc9d1aa. |
| Whole-corpus private isolation | passed | True | ENVO:00000050 | Only this complete concept changes; all 3,217 others are unchanged. |
| Applied quality gate | unavailable | True | ENVO:00000050 | Private proposal only; fresh applied acceptance is required. The running QC belongs to the preceding committed batch. |
| Applied ontology correspondence | unavailable | True | ENVO:00000050 | Private proposal only; fresh applied acceptance is required. The running QC belongs to the preceding committed batch. |

## Scientific And Domain Assessments

### Geyser and source scope

identity: supported. Targets: ENVO:00000050.

Erupted Old Faithful water supports an example for this habitat type. Retain hot spring as the true superclass and all existing source assertions.

### Typed synonym scope

identity: concern. Targets: ENVO:00000050.

Thermal feature is broader than geyser. Restore only the unique ENVO synonym annotation to BROAD_SYNONYM.

### Temperature and sampled detection timing

graph: supported. Targets: ENVO:00000050.

The imposed incubation contrast supports earlier sampled detection at 90 degrees C. The measured endpoint is acid-treated filter-retained radiolabel. It is not greater total uptake or evidence that one named organism mediates it.

### Lifecycle and replication

provenance: supported. Targets: ENVO:00000050.

Preserve EXACT/SEEDED status. Triplicate assay vials come from one collection and do not establish replication across eruptions or geysers.

### Unapplied proposal

completeness: concern. Targets: ENVO:00000050.

The maintained record is still graphless. This partial review supports one bounded experimental response; application and fresh acceptance remain pending.

## Findings

### F1: Thermal feature is broader than geyser

minor / open / confirmed; issue key: geyser-thermal-feature-synonym-scope.

Restore the original typed ontology scope for this exact ENVO annotation.

### F2: A supported assay timing response is absent

minor / open / confirmed; issue key: geyser-causal-graph-gap.

Add the bounded erupted-water graph with its endpoint, control and sampling limits intact.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and synonym correction after preceding-batch acceptance.

- Wait for preceding fixed 53-record batch full QC acceptance; refresh source pins and native finding heads.
- Apply only the reviewed overlay and exact synonym row, preserving all other input bytes, source counts and lifecycle fields.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force and inspect the complete canary, regenerate corpus and site, inspect all changed content, and pass reproduction, correspondence and fresh full QC.
- Save the applied scientific follow-up before resolving F1-F2. Preserve the timing-only endpoint, conflicting control-pore descriptions and assay-replication limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/geyser.yaml; Complete current record | supports | EXACT/SEEDED geyser with three PREGO TAXON associations, hot-spring superclass, two synonyms and no graph. Canonical identity and all three existing associations are retained. |
| E2 | .temp/soil-causal-20261210/geyser-keller2023-private/exact-context.json; Exact PATHS row 451, PREGO habitat row 454, taxon rows 3513-3515, ontology rows 6638-6639 and subclass row 4678 rows; hidden/ignored-inclusive native search | supports | No matching target review or overlay was found in the four named native trees, including ignored files. This is scoped absence, not global absence. PREGO taxon associations do not identify the organisms mediating the new assay endpoint. |
| E3 | https://doi.org/10.1093/pnasnexus/pgad066; Original JATS pgad066-s3.1 and pgad066-s3.3: sample collection and activity assays | supports | The 2020 vent water was captured during eruption. Dark radiolabeled-bicarbonate assays used 90/70 degrees C and triplicate vials per condition and sampled time. Filtered controls were included; the Methods conflicts on their filtration pore size. |
| E4 | https://doi.org/10.1093/pnasnexus/pgad066; Complete original JATS pgad066-s1.3 and Figure3 caption | supports | The text reports cell-attributable vent-water incorporation at 2 hours at 90 degrees C versus first detection at 8 hours at 70 degrees C. The caption identifies biotic assay time courses. Later incorporation is reported higher at 70 degrees C, so the graph selects timing only. No significance, image digitization or exact onset-time claim is made. Figure pixels were not retrieved. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original ENVO release 2026-10-23, complete ENVO:00000050 stanza | supports | The original explicitly types thermal feature as BROAD and identifies hot spring as the superclass. Its exact previously registered original bytes are reused; no raw refresh is made. |
| E6 | .temp/soil-causal-20261210/geyser-keller2023-source-reading.json; Bounded source reading, acquisition and rejected inferences | supports | No taxon or protein attribution, adaptation or ecotype mechanism, field productivity rate, cell-lysis explanation or quantitative vent-pool comparison is selected. Registration outcomes remain explicit. |
| E7 | .temp/soil-causal-20261210/geyser-keller2023-projection-proof.json; Private graph, one append row and complete projected record | supports | A three-node/two-edge graph and one synonym correction affect only this owner. Complete current record, projection and diff were read. No actual graph event or native session history exists yet. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent peer review or exhaustive mechanism coverage.
- The endpoint comes from one 2020 collection of erupted water. Assay triplicates do not establish replication across independent eruptions or geysers.
- First measured detection at 2 versus 8 hours is not an exact onset time. No time-zero measurement or statistical significance for that timing contrast is asserted.
- Figure3 is described as biotic time courses in its caption; the Results explicitly subtracts abiotic controls. Pixel retrieval failed and the timing contrast rests on the complete original Results text. Control preparation is described with both 0.1 and 0.22 micrometer filters, an unresolved source inconsistency.
- Unknown dissolved carbon and degassing differences preclude calibrated mass rates and direct quantitative vent-pool comparisons. Later uptake favors70C, so no overall warming benefit is claimed.
- Thermocrinis attribution, ecotypes, thermal adaptation, electron donors, cell lysis and cross-feeding remain hypotheses or separate evidence. No new taxa, gene/protein instances or parameter ranges are added.
- Only the original source sections and Figure3 caption identified in the reading receipt were inspected. Archive retrieval timed out and the direct public component returned HTTP 403. No figure pixels, whole supplement or full reference audit was performed.
- The CC-BY original article is durably imported with exit 2; Drive publication remains pending at the recorded attempt. No figure was acquired or registered. User-designated local-only papers remain local.
- No maintained edit, actual event, native session history or canonical review save has occurred. Combined compatibility and fresh applied acceptance are required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T212947Z-geyser-temperature-timing-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Geyser: temperature-dependent assay timing and a broader synonym'
started_at: '2026-12-13T21:17:00Z'
finished_at: '2026-12-13T21:29:47.181888Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent inspection of the complete native record
    and projection, exact frozen source rows, original assay Methods and Results,
    Figure3 caption and typed ontology stanza. Figure pixels could not be retrieved.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/hot_spring.yaml
    sha256: ffee4f6aa076c707582be0110182034054f2fc53c481d18bcc866254080e2ad4
    role: context
  - path: data/habitats/terrestrial/geyser.yaml
    sha256: 6b3157c6067e9be1ea3a54c059144b00032df5f654ee75db85e298fd6169077b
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
- target_id: ENVO:00000050
  path: data/habitats/terrestrial/geyser.yaml
  label: geyser
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geyser.yaml
    role: Maintained target input
summary: A private proposal adds the earlier sampled detection of cell-attributable
  bicarbonate incorporation in erupted-water microcosms at 90 rather than 70 degrees
  C. It also restores the upstream broad synonym scope of thermal feature. No cumulative-fixation
  increase, field rate or taxon-specific pathway is claimed.
scope:
  description: One ENVO geyser record, its exact PREGO source and one erupted-water
    temperature experiment.
  selection: ENVO:00000050 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000050
  exclusions:
  - target: Hot spring, splash pool and other hydrothermal records
    reason: Parent graphs and pool experiments are not inherited as evidence for this
      vent-water contrast.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/geyser-keller2023-private/geyser.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000050
  summary: Actual focused validation; log SHA256 1a7437976e1aa1b4d71b761d1c4608efa33e751e35cc50e43b2417d8224da9bd.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/geyser.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000050
  summary: Actual focused validation; log SHA256 c54a513048d026b6ab85ce8029763188892e99433d4968e6dc7099650cbc89d6.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/geyser-keller2023-private/projection-geyser.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000050
  summary: Actual focused validation; log SHA256 f45e311a2051e81fac5a75cf927e5b4c548a735817d17f185b0618d9ccc9d1aa.
- check_id: C4
  name: Whole-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/project_geyser_keller2023.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000050
  summary: Only this complete concept changes; all 3,217 others are unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000050
  summary: Private proposal only; fresh applied acceptance is required. The running
    QC belongs to the preceding committed batch.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000050
  summary: Private proposal only; fresh applied acceptance is required. The running
    QC belongs to the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/geyser.yaml
  locator: Complete current record
  summary: EXACT/SEEDED geyser with three PREGO TAXON associations, hot-spring superclass,
    two synonyms and no graph. Canonical identity and all three existing associations
    are retained.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 6b3157c6067e9be1ea3a54c059144b00032df5f654ee75db85e298fd6169077b
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/geyser-keller2023-private/exact-context.json
  locator: Exact PATHS row 451, PREGO habitat row 454, taxon rows 3513-3515, ontology
    rows 6638-6639 and subclass row 4678 rows; hidden/ignored-inclusive native search
  summary: No matching target review or overlay was found in the four named native
    trees, including ignored files. This is scoped absence, not global absence. PREGO
    taxon associations do not identify the organisms mediating the new assay endpoint.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: a76f148222b9e3551b1d4eff01eebdfa0ceb8d422229d5052d4ee7d473695f75
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/pnasnexus/pgad066
  locator: 'Original JATS pgad066-s3.1 and pgad066-s3.3: sample collection and activity
    assays'
  summary: The 2020 vent water was captured during eruption. Dark radiolabeled-bicarbonate
    assays used 90/70 degrees C and triplicate vials per condition and sampled time.
    Filtered controls were included; the Methods conflicts on their filtration pore
    size.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 84fa30ebe7e87bc96d00e3697cf447749527edf2c400d74200da1a91c5cbf22e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/pnasnexus/pgad066
  locator: Complete original JATS pgad066-s1.3 and Figure3 caption
  summary: The text reports cell-attributable vent-water incorporation at 2 hours
    at 90 degrees C versus first detection at 8 hours at 70 degrees C. The caption
    identifies biotic assay time courses. Later incorporation is reported higher at
    70 degrees C, so the graph selects timing only. No significance, image digitization
    or exact onset-time claim is made. Figure pixels were not retrieved.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 84fa30ebe7e87bc96d00e3697cf447749527edf2c400d74200da1a91c5cbf22e
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original ENVO release 2026-10-23, complete ENVO:00000050 stanza
  summary: The original explicitly types thermal feature as BROAD and identifies hot
    spring as the superclass. Its exact previously registered original bytes are reused;
    no raw refresh is made.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/geyser-keller2023-source-reading.json
  locator: Bounded source reading, acquisition and rejected inferences
  summary: No taxon or protein attribution, adaptation or ecotype mechanism, field
    productivity rate, cell-lysis explanation or quantitative vent-pool comparison
    is selected. Registration outcomes remain explicit.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 852ba3ec4888f22fa8ad76a941b55b2f416b7f4aa1a2fc99f5024005ccd51acb
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/geyser-keller2023-projection-proof.json
  locator: Private graph, one append row and complete projected record
  summary: A three-node/two-edge graph and one synonym correction affect only this
    owner. Complete current record, projection and diff were read. No actual graph
    event or native session history exists yet.
  accessed_at: '2026-12-13T21:29:47.181888Z'
  support: supports
  snapshot_sha256: 3f2fe627d31c2211b249ce5c0c79b7820275adfe56c35cc2028c0a449d45f007
assessments:
- assessment_id: A1
  area: identity
  topic: Geyser and source scope
  outcome: supported
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Erupted Old Faithful water supports an example for this habitat type. Retain
    hot spring as the true superclass and all existing source assertions.
- assessment_id: A2
  area: identity
  topic: Typed synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E1
  - E5
  - E7
  summary: Thermal feature is broader than geyser. Restore only the unique ENVO synonym
    annotation to BROAD_SYNONYM.
- assessment_id: A3
  area: graph
  topic: Temperature and sampled detection timing
  outcome: supported
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E3
  - E4
  - E6
  - E7
  summary: The imposed incubation contrast supports earlier sampled detection at 90
    degrees C. The measured endpoint is acid-treated filter-retained radiolabel. It
    is not greater total uptake or evidence that one named organism mediates it.
- assessment_id: A4
  area: provenance
  topic: Lifecycle and replication
  outcome: supported
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  summary: Preserve EXACT/SEEDED status. Triplicate assay vials come from one collection
    and do not establish replication across eruptions or geysers.
- assessment_id: A5
  area: completeness
  topic: Unapplied proposal
  outcome: concern
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The maintained record is still graphless. This partial review supports
    one bounded experimental response; application and fresh acceptance remain pending.
findings:
- finding_id: F1
  issue_key: geyser-thermal-feature-synonym-scope
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Thermal feature is broader than geyser
  description: Restore the original typed ontology scope for this exact ENVO annotation.
  target_ids:
  - ENVO:00000050
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: One scoped synonym annotation and an optional mechanism gap
    are minor. Canonical identity, superclass and source counts are intact. Findings
    stay open until accepted application.
- finding_id: F2
  issue_key: geyser-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported assay timing response is absent
  description: Add the bounded erupted-water graph with its endpoint, control and
    sampling limits intact.
  target_ids:
  - ENVO:00000050
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geyser.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: One scoped synonym annotation and an optional mechanism gap
    are minor. Canonical identity, superclass and source counts are intact. Findings
    stay open until accepted application.
actions:
- action_id: R1
  description: Apply the reviewed graph and synonym correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000050
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geyser.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation correction and validated seeder
  acceptance_checks:
  - Wait for preceding fixed 53-record batch full QC acceptance; refresh source pins
    and native finding heads.
  - Apply only the reviewed overlay and exact synonym row, preserving all other input
    bytes, source counts and lifecycle fields.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force and inspect the complete canary, regenerate corpus and site, inspect all
    changed content, and pass reproduction, correspondence and fresh full QC.
  - Save the applied scientific follow-up before resolving F1-F2. Preserve the timing-only
    endpoint, conflicting control-pore descriptions and assay-replication limits.
limitations:
- Same-agent partial scientific review, not independent peer review or exhaustive
  mechanism coverage.
- The endpoint comes from one 2020 collection of erupted water. Assay triplicates
  do not establish replication across independent eruptions or geysers.
- First measured detection at 2 versus 8 hours is not an exact onset time. No time-zero
  measurement or statistical significance for that timing contrast is asserted.
- Figure3 is described as biotic time courses in its caption; the Results explicitly
  subtracts abiotic controls. Pixel retrieval failed and the timing contrast rests
  on the complete original Results text. Control preparation is described with both
  0.1 and 0.22 micrometer filters, an unresolved source inconsistency.
- Unknown dissolved carbon and degassing differences preclude calibrated mass rates
  and direct quantitative vent-pool comparisons. Later uptake favors70C, so no overall
  warming benefit is claimed.
- Thermocrinis attribution, ecotypes, thermal adaptation, electron donors, cell lysis
  and cross-feeding remain hypotheses or separate evidence. No new taxa, gene/protein
  instances or parameter ranges are added.
- Only the original source sections and Figure3 caption identified in the reading
  receipt were inspected. Archive retrieval timed out and the direct public component
  returned HTTP 403. No figure pixels, whole supplement or full reference audit was
  performed.
- The CC-BY original article is durably imported with exit 2; Drive publication remains
  pending at the recorded attempt. No figure was acquired or registered. User-designated
  local-only papers remain local.
- No maintained edit, actual event, native session history or canonical review save
  has occurred. Combined compatibility and fresh applied acceptance are required.
links:
- .temp/soil-causal-20261210/geyser-keller2023-projection-proof.json
- .temp/soil-causal-20261210/geyser-keller2023-projection-reading.json
- .temp/soil-causal-20261210/geyser-keller2023-source-reading.json
```
