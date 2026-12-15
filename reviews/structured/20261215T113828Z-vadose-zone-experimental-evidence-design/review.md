# Study design for the redox indicator assay in Hanford vadose sediment

- Review: 20261215T113828Z-vadose-zone-experimental-evidence-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:35:09Z
- Finished UTC: 2026-12-15T11:38:28.332137Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two methanol tubes scored positive for pink resorufin and the two unamended tubes remained blue at the selected time and water content. The result is a qualitative indicator reading from an ex situ biochemical assay. Both graph evidence items currently use OTHER.

## Scope And Provenance

The setting and response evidence in one current graph.

Selection: One of three controlled environmental experiments flagged by a source-type audit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-strict | passed | True | ENVO:00000328 | All three complete baseline records pass. |
| vadose_zone-baseline | passed | True | ENVO:00000328 | The current mechanism overlay validates. |
| vadose_zone-candidate | passed | True | ENVO:00000328 | The proposed study types and context note validate. |
| projected-strict | passed | True | ENVO:00000328 | The three native projected records pass. Only the selected three of 3218 owner concepts change. |

## Scientific And Domain Assessments

### Field source and experimental material

provenance: supported. Targets: ENVO:00000328.

Bagwell et al. (2018), PNNL-28055, Methods 2.1, pp. 7–8. The Hanford vadose zone supplied sediment core C9632, sample B3B0C6. The authors removed sediment from the core and used it in a redox-indicator tube assay with methanol and no-added-substrate arms.

### Recorded measurement and comparator

evidence: supported. Targets: ENVO:00000328.

The two methanol tubes scored positive for pink resorufin and the two unamended tubes remained blue at the selected time and water content. The result is a qualitative indicator reading from an ex situ biochemical assay.

### Study design on both edges

graph: concern. Targets: ENVO:00000328.

The two predicates name an experimental context and its measured response. The paper directly supports both. IN_VITRO describes the experiment more specifically than OTHER.

## Findings

### F1: The evidence design is missing for the treatment and its measured response

minor / open / confirmed; issue key: vadose-zone-experimental-evidence-design.

The cited primary source documents the design on both edges. OTHER obscures the type of evidence supporting the graph and the context note repeats the generic assignment.

## Recommended Actions And Acceptance Checks

### A1

Assign IN_VITRO to the experimental context and measured response and clarify the field source in the context note.

- Keep all graph, node and edge identifiers, comparator, result direction and citations.
- Check the complete generated record against the source-checked proposal and its authentic appended event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/vadose_zone.yaml; Both graph edges and complete generated record | supports | The two supporting evidence items use OTHER for a specifically documented experiment. The context note also names the fallback value. |
| E2 | https://doi.org/10.2172/1489412; PNNL-28055, Methods 2.1, printed pp. 7–8 | supports | Bagwell et al. (2018), PNNL-28055, Methods 2.1, pp. 7–8. The Hanford vadose zone supplied sediment core C9632, sample B3B0C6. The authors removed sediment from the core and used it in a redox-indicator tube assay with methanol and no-added-substrate arms. |
| E3 | https://doi.org/10.2172/1489412; Results 2.2, Table 3, printed p. 9, methanol and no-added-substrate rows, 4% volumetric water content, day 19 | supports | The two methanol tubes scored positive for pink resorufin and the two unamended tubes remained blue at the selected time and water content. The result is a qualitative indicator reading from an ex situ biochemical assay. |
| E4 | src/habitatmech/schema/habitatmech.yaml; EvidenceSourceEnum and SupportLevelEnum | supports | The evidence-source field records the study design behind the narrow claim. The findings below cover the existing experiment and measured endpoint. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; 20261212T183231Z-eighteen-owners-applied-followup F14 | context_only | A previous applied review resolved the original graph-addition finding. This assessment addresses the evidence classifications of the existing graph. |

## Limits And Additional Notes

- One source core supplied duplicate tubes. The sterile-control row does not specify an independently matched methanol control. The assay does not partition mechanisms, identify a contaminant transformation or give a field rate.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup F14.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T113828Z-vadose-zone-experimental-evidence-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study design for the redox indicator assay in Hanford vadose sediment
started_at: '2026-12-15T11:35:09Z'
finished_at: '2026-12-15T11:38:28.332137Z'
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
  - path: curation/causal_graphs/vadose_zone.yaml
    sha256: aa86484e3675511c55de94ad7ea542c2db082b65a55a90abda7bd5841d14d22f
    role: context
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: 87e833ace95086fe031b55f860c5ea522610b86f79c5f33eb2b7279e67fa2211
    role: target
  - path: reviews/structured/20261212T025635Z-vadose-zone-methanol-indicator-response/review.yaml
    sha256: 573c92bd83c080041158ef7df7f65d9adcc70c4b3829a242699bad34e3fa116a
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000328
  path: data/habitats/terrestrial/vadose_zone.yaml
  kind: generated
  label: vadose zone
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative mechanism overlay
summary: The two methanol tubes scored positive for pink resorufin and the two unamended
  tubes remained blue at the selected time and water content. The result is a qualitative
  indicator reading from an ex situ biochemical assay. Both graph evidence items currently
  use OTHER.
scope:
  description: The setting and response evidence in one current graph.
  selection: One of three controlled environmental experiments flagged by a source-type
    audit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000328
checks:
- check_id: C1
  name: baseline-strict
  command: just validate-strict data/habitats/terrestrial/silt.yaml data/habitats/terrestrial/vadose_zone.yaml
    data/habitats/terrestrial/sea_coast.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: All three complete baseline records pass.
- check_id: C2
  name: vadose_zone-baseline
  command: just validate-causal curation/causal_graphs/vadose_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The current mechanism overlay validates.
- check_id: C3
  name: vadose_zone-candidate
  command: just validate-causal .temp/assay-design/vadose_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The proposed study types and context note validate.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/assay-design/silt-record.yaml .temp/assay-design/vadose_zone-record.yaml
    .temp/assay-design/sea_coast-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000328
  summary: The three native projected records pass. Only the selected three of 3218
    owner concepts change.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/vadose_zone.yaml
  locator: Both graph edges and complete generated record
  summary: The two supporting evidence items use OTHER for a specifically documented
    experiment. The context note also names the fallback value.
  support: supports
  accessed_at: '2026-12-15T11:38:28.312175Z'
  snapshot_sha256: aa86484e3675511c55de94ad7ea542c2db082b65a55a90abda7bd5841d14d22f
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2172/1489412
  locator: PNNL-28055, Methods 2.1, printed pp. 7–8
  summary: Bagwell et al. (2018), PNNL-28055, Methods 2.1, pp. 7–8. The Hanford vadose
    zone supplied sediment core C9632, sample B3B0C6. The authors removed sediment
    from the core and used it in a redox-indicator tube assay with methanol and no-added-substrate
    arms.
  support: supports
  accessed_at: '2026-12-15T11:38:28.312524Z'
  snapshot_sha256: da3d602302dab5fbd6c8e795ac198607bf5e361d03dd56368f80eefafeddf3e1
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2172/1489412
  locator: Results 2.2, Table 3, printed p. 9, methanol and no-added-substrate rows,
    4% volumetric water content, day 19
  summary: The two methanol tubes scored positive for pink resorufin and the two unamended
    tubes remained blue at the selected time and water content. The result is a qualitative
    indicator reading from an ex situ biochemical assay.
  support: supports
  accessed_at: '2026-12-15T11:38:28.321314Z'
  snapshot_sha256: da3d602302dab5fbd6c8e795ac198607bf5e361d03dd56368f80eefafeddf3e1
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: EvidenceSourceEnum and SupportLevelEnum
  summary: The evidence-source field records the study design behind the narrow claim.
    The findings below cover the existing experiment and measured endpoint.
  support: supports
  accessed_at: '2026-12-15T11:38:28.329479Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: 20261212T183231Z-eighteen-owners-applied-followup F14
  summary: A previous applied review resolved the original graph-addition finding.
    This assessment addresses the evidence classifications of the existing graph.
  support: context_only
  accessed_at: '2026-12-15T11:38:28.330267Z'
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
assessments:
- assessment_id: A1
  area: provenance
  topic: Field source and experimental material
  outcome: supported
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  summary: Bagwell et al. (2018), PNNL-28055, Methods 2.1, pp. 7–8. The Hanford vadose
    zone supplied sediment core C9632, sample B3B0C6. The authors removed sediment
    from the core and used it in a redox-indicator tube assay with methanol and no-added-substrate
    arms.
- assessment_id: A2
  area: evidence
  topic: Recorded measurement and comparator
  outcome: supported
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E2
  - E3
  summary: The two methanol tubes scored positive for pink resorufin and the two unamended
    tubes remained blue at the selected time and water content. The result is a qualitative
    indicator reading from an ex situ biochemical assay.
- assessment_id: A3
  area: graph
  topic: Study design on both edges
  outcome: concern
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The two predicates name an experimental context and its measured response.
    The paper directly supports both. IN_VITRO describes the experiment more specifically
    than OTHER.
findings:
- finding_id: F1
  issue_key: vadose-zone-experimental-evidence-design
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The evidence design is missing for the treatment and its measured response
  description: The cited primary source documents the design on both edges. OTHER
    obscures the type of evidence supporting the graph and the context note repeats
    the generic assignment.
  target_ids:
  - ENVO:00000328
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
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: A1
  description: Assign IN_VITRO to the experimental context and measured response and
    clarify the field source in the context note.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000328
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Authoritative mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep all graph, node and edge identifiers, comparator, result direction and citations.
  - Check the complete generated record against the source-checked proposal and its
    authentic appended event.
limitations:
- One source core supplied duplicate tubes. The sterile-control row does not specify
  an independently matched methanol control. The assay does not partition mechanisms,
  identify a contaminant transformation or give a field rate.
- The prior graph-addition family remains resolved at 20261212T183231Z-eighteen-owners-applied-followup
  F14.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T025635Z-vadose-zone-methanol-indicator-response
  relationship: Previously assessed the graph addition for this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T183231Z-eighteen-owners-applied-followup
  relationship: Previously assessed the graph addition for this owner.
```
