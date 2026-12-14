# Sulfur spring: isolate oxygen response and broader synonym

- Review: 20261213T214734Z-sulfur-spring-oxygen-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T21:27:00Z
- Finished UTC: 2026-12-13T21:47:34.607671Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private proposal adds a defined-medium oxygen response for a Ney Springs isolate, with measured OD600 as the endpoint. It restores spring (hydrographic) to the original broad synonym scope. The experimental source is explicitly identified as a masters thesis.

## Scope And Provenance

One ENVO sulfur-spring owner, its exact PREGO source and one isolate oxygen experiment.

Selection: ENVO:00000126 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000126 | data/habitats/terrestrial/sulfur_spring.yaml | generated | sulfur spring |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000126 | Actual focused validation; log SHA256 479bc27afc9d600963ff873dc915114ff0802ae8f7bb01af8b8069853d311cdf. |
| current-strict | passed | True | ENVO:00000126 | Actual focused validation; log SHA256 b89775822ad59efe100eaea446208b094446d769f2f89dfe118e46ea6989257f. |
| projection-strict | passed | True | ENVO:00000126 | Actual focused validation; log SHA256 c4165f1152ed5dce6686fd00586afe150cd3ad055379dcbbd1d43b25c1cd7238. |
| Whole-corpus private isolation | passed | True | ENVO:00000126 | Only this complete concept changes; all3,217 other concepts are unchanged. |
| Applied quality gate | unavailable | True | ENVO:00000126 | Private proposal only. Fresh applied acceptance is required; the active QC belongs to the preceding committed batch. |
| Applied ontology correspondence | unavailable | True | ENVO:00000126 | Private proposal only. Fresh applied acceptance is required; the active QC belongs to the preceding committed batch. |

## Scientific And Domain Assessments

### Habitat and provenance

identity: supported. Targets: ENVO:00000126.

Ney Springs provides the isolate provenance for an example within the sulfur-spring habitat type. No existing PREGO taxon is identified as the assay organism.

### Typed synonym scope

identity: concern. Targets: ENVO:00000126.

Hydrographic spring is broader than sulfur spring. Correct only the unique ENVO annotation; preserve the other four synonyms and true mineral-spring superclass.

### Oxygen response in defined culture

graph: supported. Targets: ENVO:00000126.

An imposed oxygen contrast supports the measured later OD600 response. It does not establish a universal oxygen optimum, field abundance mechanism, sulfur flux or genetic mediator.

### Evidence and lifecycle limits

provenance: supported. Targets: ENVO:00000126.

The source is a masters thesis, not a peer-reviewed journal article. Triplicates do not establish replication across isolates or springs. Preserve EXACT/SEEDED status and all source counts.

### Unapplied proposal

completeness: concern. Targets: ENVO:00000126.

The maintained record remains graphless. One bounded experimental response is proposed; full mechanism coverage, application and fresh acceptance are not complete.

## Findings

### F1: Hydrographic spring is broader than sulfur spring

minor / open / confirmed; issue key: sulfur-spring-hydrographic-synonym-scope.

Restore the original BROAD scope for this exact ENVO synonym annotation.

### F2: A supported culture oxygen response is absent

minor / open / confirmed; issue key: sulfur-spring-causal-graph-gap.

Add the bounded isolate assay, retaining the thesis publication status and measured endpoint.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and synonym correction after preceding-batch acceptance.

- Wait for preceding fixed53 full QC acceptance; refresh source pins and native finding heads.
- Apply only the reviewed overlay and exact annotation row, preserving other input bytes and all existing source associations.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force and inspect the complete canary, regenerate corpus and site, inspect changed content, and pass reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1-F2. Retain measured OD600, later-time scope, thesis publication status and assay limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sulfur_spring.yaml; Complete maintained record | supports | EXACT/SEEDED sulfur spring, mineral-spring superclass,70TAXON source count and25attached ranked taxa. No graph exists. All source associations and lifecycle fields are preserved. |
| E2 | .temp/soil-causal-20261210/sulfur-spring-trutschel2025-private/exact-context.json; Exact PATHS490, PREGO habitat208, taxon4072-4096, ontology6711-6712 and subclass4758/5328 logical rows; scoped native search | supports | Exact source/context rows were read. The hidden/ignored-inclusive search matched an older warm-spring-sediment review where sulfur spring is merely MIxS context, not its target. The incoming mesophilic sulfur-spring edge does not make that narrower term a parent. |
| E3 | http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874; Alibaglouei2024 masters thesis; Methods2.1, printed pages3-4 (PDF11-12) | supports | The study identifies Ney Springs as the origin of isolate R3 and specifies the imposed headspace oxygen comparison in defined thiosulfate medium. Original pages and the complete Methods section were inspected. |
| E4 | http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874; Results3.2, printed pages13-14; Figure2 and caption, printed page15 (PDF21-23) | supports | Original figure pixels agree with the qualitative oxygen response: the21percent treatment is higher at sampled days2-5 than the5/10percent treatments. The anaerobic series remains at baseline. Caption reports triplicates; the error measure is not defined. No digitized effect size or formal statistical test is asserted. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original ENVO release2026-10-23, complete ENVO:00000126 stanza | supports | The original explicitly types spring (hydrographic) as BROAD, sulphur spring as EXACT and mineral spring as the superclass. The previously registered original is reused without a raw ontology refresh. |
| E6 | .temp/soil-causal-20261210/sulfur-alibaglouei2024-source-reading.json; Source comparison, original-page reading and storage scope | supports | The thesis supports a narrowly scoped culture endpoint. The2022 sulfur-assay supplement remains unread and the2025 cell-count assay is not selected. The thesis original remains local; no publication was attempted for the all-rights-reserved work. |
| E7 | .temp/soil-causal-20261210/sulfur-alibaglouei2024-projection-proof.json; One exact annotation append and complete graph projection | supports | A three-node/two-edge graph and one synonym-scope correction affect only this owner. Complete current record, projection and diff were read. No actual graph event or native session history has been appended. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent peer review or exhaustive mechanism coverage.
- One isolate and a defined-medium experiment reported in a masters thesis. The caption reports triplicates but does not define the deviation measure; no formal significance test is claimed.
- The response is measured OD600 at later sampled times, not direct cell number, carbon fixation, sulfur flux or an in situ growth rate. No universal oxygen optimum is inferred.
- Headspace oxygen is the imposed factor; dissolved oxygen during growth was not reported in the inspected assay sections. The oxygen experiment uses modified medium, so separate pH-series results are not transferred.
- No taxa, gene/protein instances, enzyme activities or habitat parameter ranges are added. Existing PREGO associations are not individually revalidated or assigned as mediators.
- Original thesis title, complete Methods2.1, Results3.2 and Figure2 pixels were read. Additional primary web sections are recorded separately; remaining figures, complete references and later independent replication were not exhaustively reviewed.
- The thesis repository explicitly marks the work all rights reserved. Its original and renders are retained locally for curation and were not registered or published. The separately acquired2022 CC-BY-NC-ND original was imported durably with publication pending; its Supplementary File9 remains unread. No2025 original was acquired.
- No maintained edit, actual graph event, native session history or canonical review save has occurred. Combined compatibility and fresh applied acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T214734Z-sulfur-spring-oxygen-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Sulfur spring: isolate oxygen response and broader synonym'
started_at: '2026-12-13T21:27:00Z'
finished_at: '2026-12-13T21:47:34.607671Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent inspection of the complete maintained record
    and generated projection, exact source rows, original thesis Methods/Results and
    Figure2 pixels, and typed ontology stanza. No independent peer review.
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
  - path: data/habitats/terrestrial/sulfur_spring.yaml
    sha256: dc46bed2c613609c518aef6d1e7739f1c3d341338ee8a0d61a3550e524f5df67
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
- target_id: ENVO:00000126
  path: data/habitats/terrestrial/sulfur_spring.yaml
  label: sulfur spring
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Maintained target input
summary: The private proposal adds a defined-medium oxygen response for a Ney Springs
  isolate, with measured OD600 as the endpoint. It restores spring (hydrographic)
  to the original broad synonym scope. The experimental source is explicitly identified
  as a masters thesis.
scope:
  description: One ENVO sulfur-spring owner, its exact PREGO source and one isolate
    oxygen experiment.
  selection: ENVO:00000126 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000126
  exclusions:
  - target: Mineral-spring, mesophilic sulfur-spring and other hydrothermal records
    reason: A broader parent and a narrower child remain distinct. This assay is not
      inherited as proof for other owners.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/sulfur-spring-trutschel2025-private/sulfur_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  summary: Actual focused validation; log SHA256 479bc27afc9d600963ff873dc915114ff0802ae8f7bb01af8b8069853d311cdf.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/sulfur_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  summary: Actual focused validation; log SHA256 b89775822ad59efe100eaea446208b094446d769f2f89dfe118e46ea6989257f.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/sulfur-spring-trutschel2025-private/projection-sulfur_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  summary: Actual focused validation; log SHA256 c4165f1152ed5dce6686fd00586afe150cd3ad055379dcbbd1d43b25c1cd7238.
- check_id: C4
  name: Whole-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/project_sulfur_alibaglouei2024.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000126
  summary: Only this complete concept changes; all3,217 other concepts are unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000126
  summary: Private proposal only. Fresh applied acceptance is required; the active
    QC belongs to the preceding committed batch.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000126
  summary: Private proposal only. Fresh applied acceptance is required; the active
    QC belongs to the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sulfur_spring.yaml
  locator: Complete maintained record
  summary: EXACT/SEEDED sulfur spring, mineral-spring superclass,70TAXON source count
    and25attached ranked taxa. No graph exists. All source associations and lifecycle
    fields are preserved.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: dc46bed2c613609c518aef6d1e7739f1c3d341338ee8a0d61a3550e524f5df67
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/sulfur-spring-trutschel2025-private/exact-context.json
  locator: Exact PATHS490, PREGO habitat208, taxon4072-4096, ontology6711-6712 and
    subclass4758/5328 logical rows; scoped native search
  summary: Exact source/context rows were read. The hidden/ignored-inclusive search
    matched an older warm-spring-sediment review where sulfur spring is merely MIxS
    context, not its target. The incoming mesophilic sulfur-spring edge does not make
    that narrower term a parent.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: 683ec41af76eb5c1e03be3a093f0d00b039dd6d4a20a4d031e7d378c33108bd2
- evidence_id: E3
  kind: primary_source
  reference: http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874
  locator: Alibaglouei2024 masters thesis; Methods2.1, printed pages3-4 (PDF11-12)
  summary: The study identifies Ney Springs as the origin of isolate R3 and specifies
    the imposed headspace oxygen comparison in defined thiosulfate medium. Original
    pages and the complete Methods section were inspected.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: 146efd1a38e72cdbf33eb1c4a3da19347a9192a9e438ea359dc538c714cac40c
- evidence_id: E4
  kind: primary_source
  reference: http://rave.ohiolink.edu/etdc/view?acc_num=ucin1721234051109874
  locator: Results3.2, printed pages13-14; Figure2 and caption, printed page15 (PDF21-23)
  summary: 'Original figure pixels agree with the qualitative oxygen response: the21percent
    treatment is higher at sampled days2-5 than the5/10percent treatments. The anaerobic
    series remains at baseline. Caption reports triplicates; the error measure is
    not defined. No digitized effect size or formal statistical test is asserted.'
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: 146efd1a38e72cdbf33eb1c4a3da19347a9192a9e438ea359dc538c714cac40c
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original ENVO release2026-10-23, complete ENVO:00000126 stanza
  summary: The original explicitly types spring (hydrographic) as BROAD, sulphur spring
    as EXACT and mineral spring as the superclass. The previously registered original
    is reused without a raw ontology refresh.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/sulfur-alibaglouei2024-source-reading.json
  locator: Source comparison, original-page reading and storage scope
  summary: The thesis supports a narrowly scoped culture endpoint. The2022 sulfur-assay
    supplement remains unread and the2025 cell-count assay is not selected. The thesis
    original remains local; no publication was attempted for the all-rights-reserved
    work.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: df775f6cf202a5cc8cda5b30f5a879036398060c7496ae1b2136a74dfc7c21fd
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/sulfur-alibaglouei2024-projection-proof.json
  locator: One exact annotation append and complete graph projection
  summary: A three-node/two-edge graph and one synonym-scope correction affect only
    this owner. Complete current record, projection and diff were read. No actual
    graph event or native session history has been appended.
  accessed_at: '2026-12-13T21:47:34.607671Z'
  support: supports
  snapshot_sha256: cffe66daec3ee0932d8b37e34b21e4240cafb82210a229df95ba6578bf0cd7ce
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat and provenance
  outcome: supported
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Ney Springs provides the isolate provenance for an example within the sulfur-spring
    habitat type. No existing PREGO taxon is identified as the assay organism.
- assessment_id: A2
  area: identity
  topic: Typed synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E1
  - E5
  - E7
  summary: Hydrographic spring is broader than sulfur spring. Correct only the unique
    ENVO annotation; preserve the other four synonyms and true mineral-spring superclass.
- assessment_id: A3
  area: graph
  topic: Oxygen response in defined culture
  outcome: supported
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E3
  - E4
  - E6
  - E7
  summary: An imposed oxygen contrast supports the measured later OD600 response.
    It does not establish a universal oxygen optimum, field abundance mechanism, sulfur
    flux or genetic mediator.
- assessment_id: A4
  area: provenance
  topic: Evidence and lifecycle limits
  outcome: supported
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E6
  summary: The source is a masters thesis, not a peer-reviewed journal article. Triplicates
    do not establish replication across isolates or springs. Preserve EXACT/SEEDED
    status and all source counts.
- assessment_id: A5
  area: completeness
  topic: Unapplied proposal
  outcome: concern
  target_ids:
  - ENVO:00000126
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The maintained record remains graphless. One bounded experimental response
    is proposed; full mechanism coverage, application and fresh acceptance are not
    complete.
findings:
- finding_id: F1
  issue_key: sulfur-spring-hydrographic-synonym-scope
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Hydrographic spring is broader than sulfur spring
  description: Restore the original BROAD scope for this exact ENVO synonym annotation.
  target_ids:
  - ENVO:00000126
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
  normalization_reason: One synonym annotation and an optional mechanism gap are minor;
    canonical identity, hierarchy and source counts are intact. Findings remain open
    until accepted application.
- finding_id: F2
  issue_key: sulfur-spring-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported culture oxygen response is absent
  description: Add the bounded isolate assay, retaining the thesis publication status
    and measured endpoint.
  target_ids:
  - ENVO:00000126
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
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: One synonym annotation and an optional mechanism gap are minor;
    canonical identity, hierarchy and source counts are intact. Findings remain open
    until accepted application.
actions:
- action_id: R1
  description: Apply the reviewed graph and synonym correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000126
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sulfur_spring.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation correction and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 full QC acceptance; refresh source pins and native
    finding heads.
  - Apply only the reviewed overlay and exact annotation row, preserving other input
    bytes and all existing source associations.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force and inspect the complete canary, regenerate corpus and site, inspect changed
    content, and pass reproduction, ontology correspondence and fresh full QC.
  - Save an applied scientific follow-up before resolving F1-F2. Retain measured OD600,
    later-time scope, thesis publication status and assay limits.
limitations:
- Same-agent partial scientific review, not independent peer review or exhaustive
  mechanism coverage.
- One isolate and a defined-medium experiment reported in a masters thesis. The caption
  reports triplicates but does not define the deviation measure; no formal significance
  test is claimed.
- The response is measured OD600 at later sampled times, not direct cell number, carbon
  fixation, sulfur flux or an in situ growth rate. No universal oxygen optimum is
  inferred.
- Headspace oxygen is the imposed factor; dissolved oxygen during growth was not reported
  in the inspected assay sections. The oxygen experiment uses modified medium, so
  separate pH-series results are not transferred.
- No taxa, gene/protein instances, enzyme activities or habitat parameter ranges are
  added. Existing PREGO associations are not individually revalidated or assigned
  as mediators.
- Original thesis title, complete Methods2.1, Results3.2 and Figure2 pixels were read.
  Additional primary web sections are recorded separately; remaining figures, complete
  references and later independent replication were not exhaustively reviewed.
- The thesis repository explicitly marks the work all rights reserved. Its original
  and renders are retained locally for curation and were not registered or published.
  The separately acquired2022 CC-BY-NC-ND original was imported durably with publication
  pending; its Supplementary File9 remains unread. No2025 original was acquired.
- No maintained edit, actual graph event, native session history or canonical review
  save has occurred. Combined compatibility and fresh applied acceptance remain required.
links:
- .temp/soil-causal-20261210/sulfur-alibaglouei2024-projection-proof.json
- .temp/soil-causal-20261210/sulfur-alibaglouei2024-projection-reading.json
- .temp/soil-causal-20261210/sulfur-alibaglouei2024-source-reading.json
```
