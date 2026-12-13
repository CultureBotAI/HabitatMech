# Groundwater: measured uranium concentration and clone-library fraction

- Review: 20261213T000719Z-groundwater-endpoint-representation-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T00:05:42.813790Z
- Finished UTC: 2026-12-13T00:07:19.175496Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two existing groundwater endpoints exceed their native type meanings. The private correction represents dissolved uranium concentration as an environmental parameter and the Geobacteraceae clone fraction through an explicit clone-library assay. It preserves the initial field responses, source and limitations. One minor finding remains open until application and acceptance.

## Scope And Provenance

Endpoint semantics of the committed Rifle acetate-response graph; complete current record and overlay inspected, with source Methods, relevant Results, caption and original Figure 7 revisited.

Selection: Follow-up to the committed groundwater graph after detecting that no prepared application plan included these endpoint types.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001004 | data/habitats/aquatic/groundwater__585f08d9.yaml | generated | groundwater |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation 1 | passed | True | ENVO:01001004 | Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-overlay-validation.log SHA256 c1fc0318d1cf29b18f1cdff545345b94c4a38ea4b9ab0e485ca348491f64d211. |
| Focused native validation 2 | passed | True | ENVO:01001004 | Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-current-validation.log SHA256 ea0ce25ed88015a0831de1bfe1a73964c3dcc777c8ee3cba16af392dfc2b5b01. |
| Focused native validation 3 | passed | True | ENVO:01001004 | Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-projection-validation.log SHA256 b106b87ec8e9bcf256a6f2525add82695920248b1615f61ef0eb5133c4c5073a. |
| Existing regression function on private proposed overlay | passed | True | ENVO:01001004 | The proposed existing function returned without assertion failure; this is not a full pytest or corpus-QC run. Ruff also passed. |
| Full corpus quality gate | unavailable | True | ENVO:01001004 | Session14218 is still running on frozen clean ed3. It does not include this proposal. A later maintained application requires its own full acceptance. |

## Scientific And Domain Assessments

### Native endpoint meanings

graph: concern. Targets: ENVO:01001004.

A measured uranium concentration is not an unmeasured exposure, and a percentage of cloned sequences is not an interacting assemblage. The private proposal preserves the quantity and early response while changing the representation.

### Assay and field scope

evidence: supported. Targets: ENVO:01001004.

The revised assay description follows the inspected Methods and figure. No absolute growth, viability, measured U(IV), isolated microbial mediation or independent treatment-zone replication is added.

### Unchanged native context and history

consistency: supported. Targets: ENVO:01001004.

Identifier, definition, parent, imported bands, source counts and units, fifty associations and all historical events remain unchanged. Imported associations were not independently verified as residents. Earlier citation finding dispositions remain with their separate application follow-up.

### Private projection and matching regression

consistency: supported. Targets: ENVO:01001004.

The native projection changes only causal_graphs for one owner. A matching existing-test update is prepared and exercised privately; it must accompany the later overlay application.

## Findings

### F1: Measured groundwater endpoints use exposure and community types

minor / open / confirmed; issue key: envo-01001004-groundwater-measured-endpoint-types.

The uranium-concentration node uses ENVIRONMENTAL_FACTOR and the Geobacteraceae clone-fraction node uses COMMUNITY. The validated private correction uses ENVIRONMENTAL_PARAMETER and an explicit EXPERIMENTAL_FACTOR assay with a clone-fraction predicate. Apply the matching existing-test change in the same later batch.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed overlay and matching existing regression update after the frozen acceptance sequence and an execution-base recheck.

- Preserve stable graph/node/edge identifiers, source notes and existing history; append one actual UPDATE_CAUSAL_GRAPH event and one native session history.
- Recheck overlap with intervening curation and test changes; keep this correction distinct from the twenty-four and twelve-owner plans.
- Inspect the complete canary, generated diff and rendered product; run focused regression, strict schema/evidence checks, reproduction and full QC.
- Resolve only this endpoint-representation finding after verified application; do not resolve the separate historical citation review here.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/groundwater__585f08d9.yaml; Whole current record and causal overlay | supports | Groundwater retains ENVO:01001004, EXACT/SEEDED status, parent ENVO:00005792, three source attestations, nine imported qualitative parameter bands and fifty labeled source associations. The existing graph uses ENVIRONMENTAL_FACTOR for measured uranium concentration and COMMUNITY for a clone-library fraction. |
| E2 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | ENVIRONMENTAL_FACTOR excludes measured parameters. COMMUNITY denotes an interacting assemblage. ENVIRONMENTAL_PARAMETER describes a physicochemical axis and EXPERIMENTAL_FACTOR can represent an assay. These definitions motivate the two scoped corrections. |
| E3 | https://doi.org/10.1128/AEM.69.10.5884-5891.2003; Analysis of groundwater samples; 16S rDNA-based microbial community analysis | supports | Filtered-water uranium was measured by kinetic phosphorescence. The community endpoint came from amplified, pooled and cloned 16S rDNA, with at least thirty clones sequenced per library. It is a relative assay outcome rather than direct absolute cell abundance. |
| E4 | https://doi.org/10.1128/AEM.69.10.5884-5891.2003; Community Results and original Figure 7 with caption | supports | The y axis is percentage of 16S rDNA sequences. M-07 is the representative downgradient well and B-02 the control. The existing day-17 text/day-18 figure discrepancy remains explicit, with no new exact-day estimate or treatment replication asserted. |
| E5 | .temp/soil-causal-20261210/groundwater-endpoint-types-projection-proof.json; Native projection and three focused checks | supports | The proposed graph still has three nodes and two edges. Only this owner changes among 3218 complete native concepts; the remaining 3217 match. Overlay and current/projected strict checks passed. Existing history and all non-graph fields are preserved. |
| E6 | .temp/soil-causal-20261210/groundwater-endpoint-types-test-proposal.json; Proposed existing regression function and lint | supports | The existing test function was invoked directly against the private candidate and returned successfully. Lint passed. The test proposal updates the clone-fraction predicate and checks the two endpoint types; no maintained test changed. |
| E7 | reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml; Exact-owner review membership and findings F1-F4 | supports | The earlier four findings concern unrelated references and unsupported mechanisms in the retired graph. This partial proposal does not change their disposition; the pending thirteen-owner applied review handles that lineage. |

## Limits And Additional Notes

- Same-agent partial review. Whole current record and proposed graph were read; the projected graph and full generated diff were inspected against that current record. This is not an exhaustive review of groundwater ecology or imported taxonomy.
- Original Figure 7 was visually reinspected. Relevant original Methods, Results and caption were reread. No new raw-data analysis, whole-paper review or Figure 3 pixel audit was performed in this follow-up.
- Existing copyright-asserted article and figure files remain local. No new source acquisition, ingestion, upload or shared-status claim occurred.
- The existing thirteen-owner follow-up must acknowledge that this separate endpoint finding remains pending. The four older groundwater findings retain their own lineage.
- A prior conversational handoff placed this correction in the twelve-owner plan incorrectly; both application plans were inspected and contain no groundwater owner. This proposal is separate.
- Full QC is still running on the committed tree. No maintained application, actual curation event, native session history, review save or commit occurred during preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T000719Z-groundwater-endpoint-representation-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Groundwater: measured uranium concentration and clone-library fraction'
started_at: '2026-12-13T00:05:42.813790Z'
finished_at: '2026-12-13T00:07:19.175496Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-method, native-type and private-projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/groundwater.yaml
    sha256: ab8d6e4748aae4cbe91cfc73f0b948e1239bdc349f7d205ae21df01199b725d3
    role: context
  - path: data/habitats/aquatic/groundwater__585f08d9.yaml
    sha256: f2d9ed098b2ebf1d800ac0bbb441cdbf8bb8805d7a6089113838c48c1b108a0b
    role: target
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
  - path: reviews/structured/20261012T015251Z-groundwater__585f08d9/review.yaml
    sha256: 42cdd7e75a2c44d11f1d66cb8da3b1597049f0b2f9b1b670a2243877b4c7b391
    role: context
  - path: reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
    sha256: 407ef0d535e944064b022cac3a3942972715b5b030824072e99bd62baaf315a6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_stage2_causal_graph_curation.py
    sha256: b1ac7a44e523f1397982db2540b992d7bf1f9635bdb32af004c68e307a221095
    role: context
targets:
- target_id: ENVO:01001004
  path: data/habitats/aquatic/groundwater__585f08d9.yaml
  label: groundwater
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative causal overlay and endpoint semantics
summary: Two existing groundwater endpoints exceed their native type meanings. The
  private correction represents dissolved uranium concentration as an environmental
  parameter and the Geobacteraceae clone fraction through an explicit clone-library
  assay. It preserves the initial field responses, source and limitations. One minor
  finding remains open until application and acceptance.
scope:
  description: Endpoint semantics of the committed Rifle acetate-response graph; complete
    current record and overlay inspected, with source Methods, relevant Results, caption
    and original Figure 7 revisited.
  selection: Follow-up to the committed groundwater graph after detecting that no
    prepared application plan included these endpoint types.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001004
  exclusions:
  - target: Full habitat identity, imported taxon residency and original groundwater
      citation-finding dispositions
    reason: Native identity and imported context are preserved. The four earlier citation
      and causal-chain findings have a separate pending applied follow-up for the
      thirteen-owner batch.
checks:
- check_id: C1
  name: Focused native validation 1
  command: just validate-causal .temp/soil-causal-20261210/groundwater-endpoint-types-candidate/groundwater.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001004
  summary: Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-overlay-validation.log
    SHA256 c1fc0318d1cf29b18f1cdff545345b94c4a38ea4b9ab0e485ca348491f64d211.
- check_id: C2
  name: Focused native validation 2
  command: just validate-strict data/habitats/aquatic/groundwater__585f08d9.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001004
  summary: Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-current-validation.log
    SHA256 ea0ce25ed88015a0831de1bfe1a73964c3dcc777c8ee3cba16af392dfc2b5b01.
- check_id: C3
  name: Focused native validation 3
  command: just validate-strict .temp/soil-causal-20261210/groundwater-endpoint-types-projection/groundwater__585f08d9.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001004
  summary: Observed exit zero; log .temp/soil-causal-20261210/groundwater-endpoint-types-projection-validation.log
    SHA256 b106b87ec8e9bcf256a6f2525add82695920248b1615f61ef0eb5133c4c5073a.
- check_id: C4
  name: Existing regression function on private proposed overlay
  command: Direct invocation of test_groundwater_causal_graph_overlay_is_present_and_grounded
    with CAUSAL_GRAPHS_DIR set to the private candidate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001004
  summary: The proposed existing function returned without assertion failure; this
    is not a full pytest or corpus-QC run. Ruff also passed.
- check_id: C5
  name: Full corpus quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01001004
  summary: Session14218 is still running on frozen clean ed3. It does not include
    this proposal. A later maintained application requires its own full acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/groundwater__585f08d9.yaml
  locator: Whole current record and causal overlay
  summary: Groundwater retains ENVO:01001004, EXACT/SEEDED status, parent ENVO:00005792,
    three source attestations, nine imported qualitative parameter bands and fifty
    labeled source associations. The existing graph uses ENVIRONMENTAL_FACTOR for
    measured uranium concentration and COMMUNITY for a clone-library fraction.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: f2d9ed098b2ebf1d800ac0bbb441cdbf8bb8805d7a6089113838c48c1b108a0b
- evidence_id: E2
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  summary: ENVIRONMENTAL_FACTOR excludes measured parameters. COMMUNITY denotes an
    interacting assemblage. ENVIRONMENTAL_PARAMETER describes a physicochemical axis
    and EXPERIMENTAL_FACTOR can represent an assay. These definitions motivate the
    two scoped corrections.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.10.5884-5891.2003
  locator: Analysis of groundwater samples; 16S rDNA-based microbial community analysis
  summary: Filtered-water uranium was measured by kinetic phosphorescence. The community
    endpoint came from amplified, pooled and cloned 16S rDNA, with at least thirty
    clones sequenced per library. It is a relative assay outcome rather than direct
    absolute cell abundance.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: fde80d924767357accdc8ec3d3ea099f520489fab5a193cf787f07afa725439e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.69.10.5884-5891.2003
  locator: Community Results and original Figure 7 with caption
  summary: The y axis is percentage of 16S rDNA sequences. M-07 is the representative
    downgradient well and B-02 the control. The existing day-17 text/day-18 figure
    discrepancy remains explicit, with no new exact-day estimate or treatment replication
    asserted.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: 8d8fa04e857fa995d1626571393d3bdca3e0ef68323484db840c00c969a7c618
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/groundwater-endpoint-types-projection-proof.json
  locator: Native projection and three focused checks
  summary: The proposed graph still has three nodes and two edges. Only this owner
    changes among 3218 complete native concepts; the remaining 3217 match. Overlay
    and current/projected strict checks passed. Existing history and all non-graph
    fields are preserved.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: 7b2bfaf91c6d36c86f9252ee26d17c59f5e0249d4acee3771c63ac9093fef14b
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/groundwater-endpoint-types-test-proposal.json
  locator: Proposed existing regression function and lint
  summary: The existing test function was invoked directly against the private candidate
    and returned successfully. Lint passed. The test proposal updates the clone-fraction
    predicate and checks the two endpoint types; no maintained test changed.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: 42a108868f63c2b3f92c857a269c5153485ea998fdf7b9de75c7e89d10c5e1f9
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
  locator: Exact-owner review membership and findings F1-F4
  summary: The earlier four findings concern unrelated references and unsupported
    mechanisms in the retired graph. This partial proposal does not change their disposition;
    the pending thirteen-owner applied review handles that lineage.
  accessed_at: '2026-12-13T00:07:19.175496Z'
  support: supports
  snapshot_sha256: 407ef0d535e944064b022cac3a3942972715b5b030824072e99bd62baaf315a6
assessments:
- assessment_id: A1
  area: graph
  topic: Native endpoint meanings
  outcome: concern
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: A measured uranium concentration is not an unmeasured exposure, and a percentage
    of cloned sequences is not an interacting assemblage. The private proposal preserves
    the quantity and early response while changing the representation.
- assessment_id: A2
  area: evidence
  topic: Assay and field scope
  outcome: supported
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E3
  - E4
  summary: The revised assay description follows the inspected Methods and figure.
    No absolute growth, viability, measured U(IV), isolated microbial mediation or
    independent treatment-zone replication is added.
- assessment_id: A3
  area: consistency
  topic: Unchanged native context and history
  outcome: supported
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E1
  - E5
  - E7
  summary: Identifier, definition, parent, imported bands, source counts and units,
    fifty associations and all historical events remain unchanged. Imported associations
    were not independently verified as residents. Earlier citation finding dispositions
    remain with their separate application follow-up.
- assessment_id: A4
  area: consistency
  topic: Private projection and matching regression
  outcome: supported
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E5
  - E6
  summary: The native projection changes only causal_graphs for one owner. A matching
    existing-test update is prepared and exercised privately; it must accompany the
    later overlay application.
findings:
- finding_id: F1
  issue_key: envo-01001004-groundwater-measured-endpoint-types
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.edges.predicate
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative groundwater endpoint types and assay representation
  - repository: CultureBotAI/HabitatMech
    path: tests/test_stage2_causal_graph_curation.py
    role: Existing regression expectations for the curated endpoint predicate
  title: Measured groundwater endpoints use exposure and community types
  description: The uranium-concentration node uses ENVIRONMENTAL_FACTOR and the Geobacteraceae
    clone-fraction node uses COMMUNITY. The validated private correction uses ENVIRONMENTAL_PARAMETER
    and an explicit EXPERIMENTAL_FACTOR assay with a clone-fraction predicate. Apply
    the matching existing-test change in the same later batch.
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded representation mismatch. Existing response directions
    and source support are retained; no source citation or field-effect rejection
    is asserted.
actions:
- action_id: R1
  description: Apply the reviewed overlay and matching existing regression update
    after the frozen acceptance sequence and an execution-base recheck.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01001004
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative groundwater endpoint types and assay representation
  - repository: CultureBotAI/HabitatMech
    path: tests/test_stage2_causal_graph_curation.py
    role: Existing regression expectations for the curated endpoint predicate
  generator: Native overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Preserve stable graph/node/edge identifiers, source notes and existing history;
    append one actual UPDATE_CAUSAL_GRAPH event and one native session history.
  - Recheck overlap with intervening curation and test changes; keep this correction
    distinct from the twenty-four and twelve-owner plans.
  - Inspect the complete canary, generated diff and rendered product; run focused
    regression, strict schema/evidence checks, reproduction and full QC.
  - Resolve only this endpoint-representation finding after verified application;
    do not resolve the separate historical citation review here.
limitations:
- Same-agent partial review. Whole current record and proposed graph were read; the
  projected graph and full generated diff were inspected against that current record.
  This is not an exhaustive review of groundwater ecology or imported taxonomy.
- Original Figure 7 was visually reinspected. Relevant original Methods, Results and
  caption were reread. No new raw-data analysis, whole-paper review or Figure 3 pixel
  audit was performed in this follow-up.
- Existing copyright-asserted article and figure files remain local. No new source
  acquisition, ingestion, upload or shared-status claim occurred.
- The existing thirteen-owner follow-up must acknowledge that this separate endpoint
  finding remains pending. The four older groundwater findings retain their own lineage.
- A prior conversational handoff placed this correction in the twelve-owner plan incorrectly;
  both application plans were inspected and contain no groundwater owner. This proposal
  is separate.
- Full QC is still running on the committed tree. No maintained application, actual
  curation event, native session history, review save or commit occurred during preparation.
links:
- reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
```
