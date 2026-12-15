# Treatment node types in the Fox tunnel and California almond orchard field studies

- Review: 20261215T155944Z-field-study-treatment-node-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:56:54.435015Z
- Finished UTC: 2026-12-15T15:59:44.980061Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two graph nodes denote deliberately applied conditions. The experimental factor type distinguishes those treatments from the measured changes in ice position and soil moisture.

## Scope And Provenance

One applied-condition node in each of two field studies at the recorded revision.

Selection: Both studies distinguish a condition set by the investigators from a physical response measured afterward.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 2cd2bbb6d9923361d55d7ccc1a19928f9371869b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000068 | data/habitats/terrestrial/tunnel.yaml | generated | tunnel |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-tunnel | passed | True | ENVO:00000068 | The scoped validation completed successfully. |
| candidate-tunnel | passed | True | ENVO:00000068 | The scoped validation completed successfully. |
| baseline-orchard_soil | passed | True | ENVO:00005772 | The scoped validation completed successfully. |
| candidate-orchard_soil | passed | True | ENVO:00005772 | The scoped validation completed successfully. |
| Projected records | passed | True | ENVO:00000068, ENVO:00005772 | Both projected records passed strict validation. |

## Scientific And Domain Assessments

### Treatment and measured response

representation: concern. Targets: ENVO:00000068.

Researchers removed the dry material from a paired wall feature and exposed adjacent frozen materials to tunnel air. They monitored their relative retreat over 386 days.

### Treatment and measured response

representation: concern. Targets: ENVO:00005772.

Investigators applied defined flood irrigation treatments to the orchard plots. Soil water content was measured after these applications.

## Findings

### F1: Classify the intentional exposure of the paired wall feature as an experimental factor

minor / open / confirmed; issue key: tunnel-field-perturbation-node-type.

The investigators deliberately applied this condition. The existing node type describes a measured environmental variable.

### F2: Classify the applied winter irrigation treatment as an experimental factor

minor / open / confirmed; issue key: orchard-soil-field-perturbation-node-type.

The investigators deliberately applied this condition. The existing node type describes a measured environmental variable.

## Recommended Actions And Acceptance Checks

### ACT1

Update the type of the intentional exposure of the paired wall feature.

- Verify that the graph’s edges, citations, other nodes, and measured response are preserved.
- Regenerate the record with a native event and validate it.

### ACT2

Update the type of the applied winter irrigation treatment.

- Verify that the graph’s edges, citations, other nodes, and measured response are preserved.
- Regenerate the record with a native event and validate it.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum | supports | The schema defines an experimental factor as an assay, perturbation or experimental condition. An environmental parameter represents a physicochemical axis of the habitat. |
| E2 | curation/causal_graphs/tunnel.yaml; fox_wall_ice_and_loess_exposure | supports | The study treatment is currently classified as an environmental parameter. |
| E3 | https://doi.org/10.1038/s41467-019-09410-8; Results, measurements and observations, Figure 2 | supports | Researchers removed the dry material from a paired wall feature and exposed adjacent frozen materials to tunnel air. They monitored their relative retreat over 386 days. |
| E4 | curation/causal_graphs/orchard_soil.yaml; almond_orchard_winter_flooding | supports | The study treatment is currently classified as an environmental parameter. |
| E5 | https://doi.org/10.3733/ca.2022a0008; Materials and methods, Table 1 and Figure 3 | supports | Investigators applied defined flood irrigation treatments to the orchard plots. Soil water content was measured after these applications. |

## Limits And Additional Notes

- This review covers the two identified node types. The published response magnitudes and relationships were assessed in the original study reviews.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T155944Z-field-study-treatment-node-types
kind: batch
repository: CultureBotAI/HabitatMech
title: Treatment node types in the Fox tunnel and California almond orchard field
  studies
started_at: '2026-12-15T15:56:54.435015Z'
finished_at: '2026-12-15T15:59:44.980061Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the two original field studies and compared
    their applied conditions with the schema definitions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two graph nodes denote deliberately applied conditions. The experimental
  factor type distinguishes those treatments from the measured changes in ice position
  and soil moisture.
source:
  git_revision: 2cd2bbb6d9923361d55d7ccc1a19928f9371869b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 59106dc489ca727bd8c84362d3b7fb6bbcb16e675be5efab5b6fadf4360029ec
    role: target
  - path: data/habitats/terrestrial/tunnel.yaml
    sha256: 3fded42c6aa77a6c89fe498752a690261ccef89bd732c0d073acd4ec1ddf85de
    role: target
  - path: reviews/structured/20261215T154248Z-fox-tunnel-wall-ice-retreat/review.yaml
    sha256: f440638f78d6f60253167dc3880c494877b3f4a026448cae84dac18f20098961
    role: context
  - path: reviews/structured/20261215T155004Z-almond-orchard-soil-winter-flooding/review.yaml
    sha256: 611689c00a5434660e8ae35a7480eaca062557004bd5187932be444cca63b877
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000068
  label: tunnel
  kind: generated
  path: data/habitats/terrestrial/tunnel.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Authoritative tunnel graph overlay
- target_id: ENVO:00005772
  label: orchard soil
  kind: generated
  path: data/habitats/terrestrial/orchard_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative orchard soil graph overlay
scope:
  description: One applied-condition node in each of two field studies at the recorded
    revision.
  selection: Both studies distinguish a condition set by the investigators from a
    physical response measured afterward.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - ENVO:00000068
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum
  summary: The schema defines an experimental factor as an assay, perturbation or
    experimental condition. An environmental parameter represents a physicochemical
    axis of the habitat.
  accessed_at: '2026-12-15T15:59:44.980061Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/tunnel.yaml
  locator: fox_wall_ice_and_loess_exposure
  summary: The study treatment is currently classified as an environmental parameter.
  accessed_at: '2026-12-15T15:59:44.980061Z'
  support: supports
  snapshot_sha256: 1cdf1ac6096de29f05f1b95ab0b1863fd8e154a7c0446adea3ee0d5c39d1d46f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-09410-8
  locator: Results, measurements and observations, Figure 2
  summary: Researchers removed the dry material from a paired wall feature and exposed
    adjacent frozen materials to tunnel air. They monitored their relative retreat
    over 386 days.
  accessed_at: '2026-12-15T15:59:44.980061Z'
  support: supports
  snapshot_sha256: 9d07d07dceee7caa1529c357e843f8925487c6b700a7c7cb081f7925d6a1b487
- evidence_id: E4
  kind: record_content
  reference: curation/causal_graphs/orchard_soil.yaml
  locator: almond_orchard_winter_flooding
  summary: The study treatment is currently classified as an environmental parameter.
  accessed_at: '2026-12-15T15:59:44.980061Z'
  support: supports
  snapshot_sha256: 36eed02a771d5756353a878e27f059f4c4a1bd1278167d8eb79b0283c5bf6bec
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3733/ca.2022a0008
  locator: Materials and methods, Table 1 and Figure 3
  summary: Investigators applied defined flood irrigation treatments to the orchard
    plots. Soil water content was measured after these applications.
  accessed_at: '2026-12-15T15:59:44.980061Z'
  support: supports
  snapshot_sha256: f65cdfa7f10ee3f82a6e8db02c740e0051a88677c91776cd63ad64abba5a4b2e
checks:
- check_id: C1
  name: baseline-tunnel
  command: just validate data/habitats/terrestrial/tunnel.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  summary: The scoped validation completed successfully.
- check_id: C2
  name: candidate-tunnel
  command: just validate-causal .temp/field-study-factors/tunnel-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  summary: The scoped validation completed successfully.
- check_id: C3
  name: baseline-orchard_soil
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The scoped validation completed successfully.
- check_id: C4
  name: candidate-orchard_soil
  command: just validate-causal .temp/field-study-factors/orchard_soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The scoped validation completed successfully.
- check_id: C5
  name: Projected records
  command: just validate-strict .temp/field-study-factors/tunnel-projected.yaml .temp/field-study-factors/orchard_soil-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000068
  - ENVO:00005772
  summary: Both projected records passed strict validation.
assessments:
- assessment_id: A1
  area: representation
  topic: Treatment and measured response
  outcome: concern
  summary: Researchers removed the dry material from a paired wall feature and exposed
    adjacent frozen materials to tunnel air. They monitored their relative retreat
    over 386 days.
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: representation
  topic: Treatment and measured response
  outcome: concern
  summary: Investigators applied defined flood irrigation treatments to the orchard
    plots. Soil water content was measured after these applications.
  target_ids:
  - ENVO:00005772
  evidence_ids:
  - E1
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tunnel-field-perturbation-node-type
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify the intentional exposure of the paired wall feature as an experimental
    factor
  description: The investigators deliberately applied this condition. The existing
    node type describes a measured environmental variable.
  target_ids:
  - ENVO:00000068
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Authoritative tunnel graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
- finding_id: F2
  issue_key: orchard-soil-field-perturbation-node-type
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Classify the applied winter irrigation treatment as an experimental factor
  description: The investigators deliberately applied this condition. The existing
    node type describes a measured environmental variable.
  target_ids:
  - ENVO:00005772
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative orchard soil graph overlay
  evidence_ids:
  - E1
  - E4
  - E5
actions:
- action_id: ACT1
  description: Update the type of the intentional exposure of the paired wall feature.
  target_ids:
  - ENVO:00000068
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Authoritative tunnel graph overlay
  acceptance_checks:
  - Verify that the graph’s edges, citations, other nodes, and measured response are
    preserved.
  - Regenerate the record with a native event and validate it.
- action_id: ACT2
  description: Update the type of the applied winter irrigation treatment.
  target_ids:
  - ENVO:00005772
  finding_ids:
  - F2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative orchard soil graph overlay
  acceptance_checks:
  - Verify that the graph’s edges, citations, other nodes, and measured response are
    preserved.
  - Regenerate the record with a native event and validate it.
limitations:
- This review covers the two identified node types. The published response magnitudes
  and relationships were assessed in the original study reviews.
```
