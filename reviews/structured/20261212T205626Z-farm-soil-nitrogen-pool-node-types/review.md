# Farm soil: type extractable nitrogen pools as chemicals

- Review: 20261212T205626Z-farm-soil-nitrogen-pool-node-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T20:54:31.790957Z
- Finished UTC: 2026-12-12T20:56:26Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private correction changes only two farm-soil nitrogen-pool node types. Full native projection preserves all other target content and 3217 unrelated complete concepts. One minor finding remains open pending maintained application and acceptance.

## Scope And Provenance

Two measured extractable-nitrogen nodes in the existing farm-soil graph, with every current record component read for preservation.

Selection: Soil-priority follow-up to the bounded STATE/QUALITY node inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Corrected overlay validation | passed | True | ENVO:00005749 | Observed session 17638 exit zero; the candidate preserves its existing history and contains no new event. |
| Independent full-corpus projection | passed | True | ENVO:00005749 | Observed session 95105 exit zero, including native closed-schema writing and exact two-type-only difference checks. |
| Native current source capture | passed | True | ENVO:00005749 | Observed capture/candidate session 80097 exit zero. Native assert_current_source returned successfully again in review preparation. |
| Applied correction and acceptance | skipped | True | ENVO:00005749 | Actual event/history, forced canary, full regeneration, render, required gates and applied finding disposition remain pending. No compatibility with a future changed integration base is claimed. |

## Scientific And Domain Assessments

### Chemical-pool meaning and preserved measurement scope

graph: supported. Targets: ENVO:00005749.

The corrected CHEMICAL types match the stated nitrate and ammonium pools. The intervention, sampling layer, 28-day assay, original labels and descriptions are preserved. No gross nitrification rate, loss route or isolated enzyme mediator is inferred.

### Current mismatch remains unapplied

completeness: concern. Targets: ENVO:00005749.

The maintained graph still has both STATE values. Structural checks and a private projection do not apply the correction or establish complete record/goal acceptance. No new graph, node or edge coverage is added.

## Findings

### F1: Extractable nitrogen pools are typed as cellular states

minor / open / confirmed; issue key: envo-00005749-extractable-nitrogen-pool-node-types.

farm_nitrate_pool and farm_ammonium_pool denote measured chemical species/pools, yet use the native cellular STATE type. Change both to CHEMICAL while preserving their exact labels, endpoint descriptions, references and treatment directions.

## Recommended Actions And Acceptance Checks

### R1

Apply the exact two-type correction through the maintained overlay and native provenance workflow.

- Recheck current input hashes and composition after any intervening changes; preserve all graph/node/edge identities and earlier events.
- Append one actual graph-update event and one native session history, force-canary and inspect the whole target, then regenerate and render.
- Run required gates, prove unrelated records unchanged and save an applied follow-up linked to this exact finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/farm_soil.yaml; Complete current record components | supports | Complete maintained overlay plus all non-graph record fields were read after graph equality was verified. Preserve EXACT/REVIEWED status, GOLD 113 ORGANISM and PREGO 461 TAXON assertions separately, all 25 ranks and scores, synonyms, parent and existing events. |
| E2 | curation/causal_graphs/farm_soil.yaml; Entire graph, including both nitrogen-pool nodes | supports | The two nodes explicitly describe day-28 KCl-extractable nitrate-N and ammonium-N, measured colorimetrically. Their current STATE types contradict their stated chemical-pool meaning; context and two treatment-response edges remain unchanged. |
| E3 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum STATE and CHEMICAL | supports | STATE is a cellular bioenergetic or molecular steady state. CHEMICAL is a chemical entity; the stated nitrogen species fit that meaning while their existing assay descriptions preserve the measured pool scope. |
| E4 | .temp/soil-causal-20261210/farm-endpoint-type-projection-proof.json; Independent native full-corpus projection | supports | Observed session 95105 exit zero. Only two node_type values change in this owner; all 3217 other complete concepts, target non-graph fields, existing history, node labels/descriptions, edges and evidence remain equal. Output was written through write_validated_habitat. |
| E5 | reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml; Entire human-readable farm/meadow applied review; farm-soil assessment and Jia 2009 source locator | supports | Earlier source assessment supports the specified 40-50 cm cropped-soil incubation and nitrogen-pool contrast, with no gross-rate, taxon or enzyme-mediator inference. This is retained context, not fresh primary-source access or reassessment of meadow soil. |
| E6 | .temp/soil-causal-20261210/farm-endpoint-type-candidate-preparation.json; Current capture, exact node delta and bounded prior-review search | supports | Ignored-inclusive text search returned three canonical review files; parsing their targets found two farm/meadow reviews with no findings. The pasture/ranch mention is context only. No prior nitrogen-pool node-type finding was found among the matching canonical bundles. |

## Limits And Additional Notes

- Partial same-agent node-type review, not a fresh primary-paper, taxonomic, source-observation or whole-record scientific audit.
- Earlier farm/meadow review is historical; its stated blocked publication status is not asserted as the current authorization state. This new observation does not re-review meadow soil.
- The private correction changes only two node_type values. No source acquisition, publication, external issue action, tag push or maintained edit occurred.
- The fourteen-owner application plan and separate three-desert correction are not automatically expanded by this independent proposal. Future compatibility and actual event/history/application/gates remain outstanding.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T205626Z-farm-soil-nitrogen-pool-node-types
kind: record
repository: CultureBotAI/HabitatMech
title: 'Farm soil: type extractable nitrogen pools as chemicals'
started_at: '2026-12-12T20:54:31.790957Z'
finished_at: '2026-12-12T20:56:26Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-current-component reading and bounded schema/measurement-type
    reassessment; no fresh independent primary-source review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A private correction changes only two farm-soil nitrogen-pool node types.
  Full native projection preserves all other target content and 3217 unrelated complete
  concepts. One minor finding remains open pending maintained application and acceptance.
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/farm_soil.yaml
    sha256: 61c54831b680e3b1df1ab7babf024f7730c30d0f34bfd2b06e4206c2143cfd92
    role: context
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: ba6035e27d9c57c13b475e09868af2cdaa2bb9c4e07a7029609392ecb41bab33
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
  - path: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
    sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00005749
  path: data/habitats/terrestrial/farm_soil.yaml
  label: farm soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Maintained nitrogen-pool nodes and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: Two measured extractable-nitrogen nodes in the existing farm-soil graph,
    with every current record component read for preservation.
  selection: Soil-priority follow-up to the bounded STATE/QUALITY node inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005749
  exclusions:
  - target: Fresh primary-paper, taxonomy, source-sample and meadow-soil reassessment
    reason: The node correction follows the explicit existing endpoint description
      and schema; earlier experimental interpretations are retained without broader
      scientific reacceptance.
checks:
- check_id: C1
  name: Corrected overlay validation
  command: just validate-causal .temp/soil-causal-20261210/farm-endpoint-type-candidate/farm_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: Observed session 17638 exit zero; the candidate preserves its existing
    history and contains no new event.
- check_id: C2
  name: Independent full-corpus projection
  command: uv run python .temp/soil-causal-20261210/project_farm_endpoint_type.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: Observed session 95105 exit zero, including native closed-schema writing
    and exact two-type-only difference checks.
- check_id: C3
  name: Native current source capture
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: Observed capture/candidate session 80097 exit zero. Native assert_current_source
    returned successfully again in review preparation.
- check_id: C4
  name: Applied correction and acceptance
  status: skipped
  required: true
  target_ids:
  - ENVO:00005749
  summary: Actual event/history, forced canary, full regeneration, render, required
    gates and applied finding disposition remain pending. No compatibility with a
    future changed integration base is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/farm_soil.yaml
  locator: Complete current record components
  summary: Complete maintained overlay plus all non-graph record fields were read
    after graph equality was verified. Preserve EXACT/REVIEWED status, GOLD 113 ORGANISM
    and PREGO 461 TAXON assertions separately, all 25 ranks and scores, synonyms,
    parent and existing events.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: ba6035e27d9c57c13b475e09868af2cdaa2bb9c4e07a7029609392ecb41bab33
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/farm_soil.yaml
  locator: Entire graph, including both nitrogen-pool nodes
  summary: The two nodes explicitly describe day-28 KCl-extractable nitrate-N and
    ammonium-N, measured colorimetrically. Their current STATE types contradict their
    stated chemical-pool meaning; context and two treatment-response edges remain
    unchanged.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: 61c54831b680e3b1df1ab7babf024f7730c30d0f34bfd2b06e4206c2143cfd92
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum STATE and CHEMICAL
  summary: STATE is a cellular bioenergetic or molecular steady state. CHEMICAL is
    a chemical entity; the stated nitrogen species fit that meaning while their existing
    assay descriptions preserve the measured pool scope.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/farm-endpoint-type-projection-proof.json
  locator: Independent native full-corpus projection
  summary: Observed session 95105 exit zero. Only two node_type values change in this
    owner; all 3217 other complete concepts, target non-graph fields, existing history,
    node labels/descriptions, edges and evidence remain equal. Output was written
    through write_validated_habitat.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: 2bead8ca7ca2c266de39299a6ab53dd4ad29cc179360d0f982e5a591d59440ef
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
  locator: Entire human-readable farm/meadow applied review; farm-soil assessment
    and Jia 2009 source locator
  summary: Earlier source assessment supports the specified 40-50 cm cropped-soil
    incubation and nitrogen-pool contrast, with no gross-rate, taxon or enzyme-mediator
    inference. This is retained context, not fresh primary-source access or reassessment
    of meadow soil.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/farm-endpoint-type-candidate-preparation.json
  locator: Current capture, exact node delta and bounded prior-review search
  summary: Ignored-inclusive text search returned three canonical review files; parsing
    their targets found two farm/meadow reviews with no findings. The pasture/ranch
    mention is context only. No prior nitrogen-pool node-type finding was found among
    the matching canonical bundles.
  accessed_at: '2026-12-12T20:56:26Z'
  support: supports
  snapshot_sha256: d4ca2dd44fe3520d85b0b21c0917a185db74b3d23aa865b86c0542080b67c3df
assessments:
- assessment_id: A1
  area: graph
  topic: Chemical-pool meaning and preserved measurement scope
  outcome: supported
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The corrected CHEMICAL types match the stated nitrate and ammonium pools.
    The intervention, sampling layer, 28-day assay, original labels and descriptions
    are preserved. No gross nitrification rate, loss route or isolated enzyme mediator
    is inferred.
- assessment_id: A2
  area: completeness
  topic: Current mismatch remains unapplied
  outcome: concern
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E2
  - E4
  - E6
  summary: The maintained graph still has both STATE values. Structural checks and
    a private projection do not apply the correction or establish complete record/goal
    acceptance. No new graph, node or edge coverage is added.
findings:
- finding_id: F1
  issue_key: envo-00005749-extractable-nitrogen-pool-node-types
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Extractable nitrogen pools are typed as cellular states
  description: farm_nitrate_pool and farm_ammonium_pool denote measured chemical species/pools,
    yet use the native cellular STATE type. Change both to CHEMICAL while preserving
    their exact labels, endpoint descriptions, references and treatment directions.
  target_ids:
  - ENVO:00005749
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Maintained nitrogen-pool nodes and actual curation event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation error in two nodes; no habitat identity,
    treatment contrast or source evidence is rejected.
actions:
- action_id: R1
  description: Apply the exact two-type correction through the maintained overlay
    and native provenance workflow.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Maintained nitrogen-pool nodes and actual curation event
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck current input hashes and composition after any intervening changes; preserve
    all graph/node/edge identities and earlier events.
  - Append one actual graph-update event and one native session history, force-canary
    and inspect the whole target, then regenerate and render.
  - Run required gates, prove unrelated records unchanged and save an applied follow-up
    linked to this exact finding.
limitations:
- Partial same-agent node-type review, not a fresh primary-paper, taxonomic, source-observation
  or whole-record scientific audit.
- Earlier farm/meadow review is historical; its stated blocked publication status
  is not asserted as the current authorization state. This new observation does not
  re-review meadow soil.
- The private correction changes only two node_type values. No source acquisition,
  publication, external issue action, tag push or maintained edit occurred.
- The fourteen-owner application plan and separate three-desert correction are not
  automatically expanded by this independent proposal. Future compatibility and actual
  event/history/application/gates remain outstanding.
links:
- .temp/soil-causal-20261210/farm-endpoint-type-projection-proof.json
- .temp/soil-causal-20261210/farm-endpoint-type-candidate-preparation.json
```
