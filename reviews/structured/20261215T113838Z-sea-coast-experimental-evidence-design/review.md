# Study design for oxygen consumption in repacked coastal sediment

- Review: 20261215T113838Z-sea-coast-experimental-evidence-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:35:09Z
- Finished UTC: 2026-12-15T11:38:38.393872Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 3A shows a larger magnitude of dissolved oxygen removal across the glucose-amended reactors (E) than across the matched nitrate-containing reactors (B) for each seasonal collection. Oxygen loss was measured across repacked reactor cells. Both graph evidence items currently use OTHER.

## Scope And Provenance

The setting and response evidence in one current graph.

Selection: One of three controlled environmental experiments flagged by a source-type audit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000303 | data/habitats/terrestrial/sea_coast.yaml | generated | sea coast |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-strict | passed | True | ENVO:00000303 | All three complete baseline records pass. |
| sea_coast-baseline | passed | True | ENVO:00000303 | The current mechanism overlay validates. |
| sea_coast-candidate | passed | True | ENVO:00000303 | The proposed study types and context note validate. |
| projected-strict | passed | True | ENVO:00000303 | The three native projected records pass. Only the selected three of 3218 owner concepts change. |

## Scientific And Domain Assessments

### Field source and experimental material

provenance: supported. Targets: ENVO:00000303.

Jiang et al. (2021), Methods pp. 2–4 and Table 1. Sandy sediment from a beach seepage face in Sanggou Bay was repacked into laboratory flow-through reactors. Groups B and E compare matched oxygenated inflows with and without added glucose. The record’s PREGO associations and coastal-soil source are separate.

### Recorded measurement and comparator

evidence: supported. Targets: ENVO:00000303.

Figure 3A shows a larger magnitude of dissolved oxygen removal across the glucose-amended reactors (E) than across the matched nitrate-containing reactors (B) for each seasonal collection. Oxygen loss was measured across repacked reactor cells.

### Study design on both edges

graph: concern. Targets: ENVO:00000303.

The two predicates name an experimental context and its measured response. The paper directly supports both. LABORATORY describes the experiment more specifically than OTHER.

## Findings

### F1: The evidence design is missing for the treatment and its measured response

minor / open / confirmed; issue key: sea-coast-experimental-evidence-design.

The cited primary source documents the design on both edges. OTHER obscures the type of evidence supporting the graph and the context note repeats the generic assignment.

## Recommended Actions And Acceptance Checks

### A1

Assign LABORATORY to the experimental context and measured response and clarify the field source in the context note.

- Keep all graph, node and edge identifiers, comparator, result direction and citations.
- Check the complete generated record against the source-checked proposal and its authentic appended event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/sea_coast.yaml; Both graph edges and complete generated record | supports | The two supporting evidence items use OTHER for a specifically documented experiment. The context note also names the fallback value. |
| E2 | https://doi.org/10.3389/fmars.2021.642143; Original sample collection, flow-through reactor experiments and Table 1, pp. 2–4 | supports | Jiang et al. (2021), Methods pp. 2–4 and Table 1. Sandy sediment from a beach seepage face in Sanggou Bay was repacked into laboratory flow-through reactors. Groups B and E compare matched oxygenated inflows with and without added glucose. The record’s PREGO associations and coastal-soil source are separate. |
| E3 | https://doi.org/10.3389/fmars.2021.642143; Results on dissolved oxygen, p. 5, and Figure 3A, p. 7, groups B and E | supports | Figure 3A shows a larger magnitude of dissolved oxygen removal across the glucose-amended reactors (E) than across the matched nitrate-containing reactors (B) for each seasonal collection. Oxygen loss was measured across repacked reactor cells. |
| E4 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and SupportLevelEnum | supports | The evidence-source field records the study design behind the narrow claim. The findings below cover the existing experiment and measured endpoint. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F12 | context_only | A previous applied review resolved the original graph-addition finding. This assessment addresses the evidence classifications of the existing graph. |

## Limits And Additional Notes

- Three reactors per arm and repeated effluent measurements do not provide independent beach replication. The text and figure normalize rates differently. Neither rate magnitude nor the biological share of oxygen loss can be assigned.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup F12.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T113838Z-sea-coast-experimental-evidence-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study design for oxygen consumption in repacked coastal sediment
started_at: '2026-12-15T11:35:09Z'
finished_at: '2026-12-15T11:38:38.393872Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the experiment and existing graph with
    the retained original methods, result and figure or table, and prepared the candidate.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/sea_coast.yaml
    sha256: c8358d7319b3dee4272cbd37ea4752fce3f743201fbebf17c23e4da4a150d38d
    role: context
  - path: data/habitats/terrestrial/sea_coast.yaml
    sha256: 816787b1fa14cf8d323a3a88b2419e44bba51425d56f77202da9ff8b92cfe8a8
    role: target
  - path: reviews/structured/20261212T022453Z-sea-coast-sediment-oxygen-response/review.yaml
    sha256: 4a2524da1c148fb57e8999e3b247333943cd56e2b0cce3aedd9c89c96ac439de
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000303
  path: data/habitats/terrestrial/sea_coast.yaml
  kind: generated
  label: sea coast
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative mechanism overlay
summary: Figure 3A shows a larger magnitude of dissolved oxygen removal across the
  glucose-amended reactors (E) than across the matched nitrate-containing reactors
  (B) for each seasonal collection. Oxygen loss was measured across repacked reactor
  cells. Both graph evidence items currently use OTHER.
scope:
  description: The setting and response evidence in one current graph.
  selection: One of three controlled environmental experiments flagged by a source-type
    audit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000303
checks:
- check_id: C1
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/silt.yaml data/habitats/terrestrial/vadose_zone.yaml
    data/habitats/terrestrial/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: All three complete baseline records pass.
- check_id: C2
  name: sea_coast-baseline
  command: just validate-causal curation/causal_graphs/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The current mechanism overlay validates.
- check_id: C3
  name: sea_coast-candidate
  command: just validate-causal .temp/assay-design/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The proposed study types and context note validate.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/assay-design/silt-record.yaml .temp/assay-design/vadose_zone-record.yaml
    .temp/assay-design/sea_coast-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000303
  summary: The three native projected records pass. Only the selected three of 3218
    owner concepts change.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/sea_coast.yaml
  locator: Both graph edges and complete generated record
  summary: The two supporting evidence items use OTHER for a specifically documented
    experiment. The context note also names the fallback value.
  support: supports
  accessed_at: '2026-12-15T11:38:38.359001Z'
  snapshot_sha256: c8358d7319b3dee4272cbd37ea4752fce3f743201fbebf17c23e4da4a150d38d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2021.642143
  locator: Original sample collection, flow-through reactor experiments and Table
    1, pp. 2–4
  summary: Jiang et al. (2021), Methods pp. 2–4 and Table 1. Sandy sediment from a
    beach seepage face in Sanggou Bay was repacked into laboratory flow-through reactors.
    Groups B and E compare matched oxygenated inflows with and without added glucose.
    The record’s PREGO associations and coastal-soil source are separate.
  support: supports
  accessed_at: '2026-12-15T11:38:38.359364Z'
  snapshot_sha256: 7a37124e9cbfa5f86e948b1f26d62740279b67536a97eb9c722a1c6e49b62f89
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2021.642143
  locator: Results on dissolved oxygen, p. 5, and Figure 3A, p. 7, groups B and E
  summary: Figure 3A shows a larger magnitude of dissolved oxygen removal across the
    glucose-amended reactors (E) than across the matched nitrate-containing reactors
    (B) for each seasonal collection. Oxygen loss was measured across repacked reactor
    cells.
  support: supports
  accessed_at: '2026-12-15T11:38:38.374959Z'
  snapshot_sha256: 7a37124e9cbfa5f86e948b1f26d62740279b67536a97eb9c722a1c6e49b62f89
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and SupportLevelEnum
  summary: The evidence-source field records the study design behind the narrow claim.
    The findings below cover the existing experiment and measured endpoint.
  support: supports
  accessed_at: '2026-12-15T11:38:38.391617Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F12
  summary: A previous applied review resolved the original graph-addition finding.
    This assessment addresses the evidence classifications of the existing graph.
  support: context_only
  accessed_at: '2026-12-15T11:38:38.392109Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
assessments:
- assessment_id: A1
  area: provenance
  topic: Field source and experimental material
  outcome: supported
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E2
  summary: Jiang et al. (2021), Methods pp. 2–4 and Table 1. Sandy sediment from a
    beach seepage face in Sanggou Bay was repacked into laboratory flow-through reactors.
    Groups B and E compare matched oxygenated inflows with and without added glucose.
    The record’s PREGO associations and coastal-soil source are separate.
- assessment_id: A2
  area: evidence
  topic: Recorded measurement and comparator
  outcome: supported
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E2
  - E3
  summary: Figure 3A shows a larger magnitude of dissolved oxygen removal across the
    glucose-amended reactors (E) than across the matched nitrate-containing reactors
    (B) for each seasonal collection. Oxygen loss was measured across repacked reactor
    cells.
- assessment_id: A3
  area: graph
  topic: Study design on both edges
  outcome: concern
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The two predicates name an experimental context and its measured response.
    The paper directly supports both. LABORATORY describes the experiment more specifically
    than OTHER.
findings:
- finding_id: F1
  issue_key: sea-coast-experimental-evidence-design
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The evidence design is missing for the treatment and its measured response
  description: The cited primary source documents the design on both edges. OTHER
    obscures the type of evidence supporting the graph and the context note repeats
    the generic assignment.
  target_ids:
  - ENVO:00000303
  field_paths:
  - causal_graphs[0].edges[0].evidence[0].evidence_source
  - causal_graphs[0].edges[0].evidence[0].notes
  - causal_graphs[0].edges[1].evidence[0].evidence_source
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Assign LABORATORY to the experimental context and measured response
    and clarify the field source in the context note.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000303
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all graph, node and edge identifiers, comparator, result direction and citations.
  - Check the complete generated record against the source-checked proposal and its
    authentic appended event.
limitations:
- Three reactors per arm and repeated effluent measurements do not provide independent
  beach replication. The text and figure normalize rates differently. Neither rate
  magnitude nor the biological share of oxygen loss can be assigned.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup
  F12.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T022453Z-sea-coast-sediment-oxygen-response
  relationship: Previously assessed the graph addition for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Previously assessed the graph addition for this owner.
```
