# Runoff, sediment and phosphorus export from Iowa catchments with prairie strips

- Review: 20261216T151157Z-iowa-prairie-strip-drainage-basins
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:10:18.319692Z
- Finished UTC: 2026-12-16T15:11:57.667392Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In experimental corn–soybean catchments, planting prairie strips reduced total surface runoff by 37%. Sediment and total phosphorus export at the outlets were lower by factors of 20 and 4.3, respectively.

## Scope And Provenance

Catchment-outlet surface runoff, sediment loss and total phosphorus export under the prairie-strip treatments and all-crop controls.

Selection: The unit of comparison was a small drainage basin planted in corn and soybeans at the Neal Smith National Wildlife Refuge in central Iowa. Measurements at the catchment outlets describe material leaving the drainage areas.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000291 | data/habitats/terrestrial/drainage_basin.yaml | generated | drainage basin |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000291 | The native validation passed. |
| overlay | passed | True | ENVO:00000291 | The native validation passed. |
| strict | passed | True | ENVO:00000291 | The native validation passed. |

## Scientific And Domain Assessments

### Changes in water, eroded soil and phosphorus export from cultivated drainage basins

evidence: supported. Targets: ENVO:00000291.

Twelve small Iowa catchments were assigned to corn–soybean treatments with either continuous crops or strips of native prairie vegetation. Runoff and transported material were collected at catchment outlets. Catchments containing prairie strips produced 37% less total surface runoff than the fully cropped catchments. Sediment export was lower in the prairie-strip catchments by a factor of 20 (95% CI 5.6–50) relative to the fully cropped controls. Total phosphorus export in surface runoff was lower in the prairie-strip catchments by a factor of 4.3 (95% CI 1.4–14).

## Findings

### F1: Prairie strips reduced export of water, sediment and phosphorus at catchment outlets

minor / open / confirmed; issue key: iowa-prairie-strip-drainage-basins.

Twelve small Iowa catchments were assigned to corn–soybean treatments with either continuous crops or strips of native prairie vegetation. Runoff and transported material were collected at catchment outlets. Catchments containing prairie strips produced 37% less total surface runoff than the fully cropped catchments. Sediment export was lower in the prairie-strip catchments by a factor of 20 (95% CI 5.6–50) relative to the fully cropped controls. Total phosphorus export in surface runoff was lower in the prairie-strip catchments by a factor of 4.3 (95% CI 1.4–14).

## Recommended Actions And Acceptance Checks

### ACT1

Append the measured catchment-scale responses to the existing drainage basin graph collection.

- Use the pooled comparison of catchments with strips versus entirely cropped catchments.
- Keep total phosphorus export distinct from concentration.
- Preserve the existing component-scale study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/drainage_basin.yaml; Native identity and source attestation | supports | The unit of comparison was a small drainage basin planted in corn and soybeans at the Neal Smith National Wildlife Refuge in central Iowa. Measurements at the catchment outlets describe material leaving the drainage areas. |
| E2 | https://doi.org/10.1073/pnas.1620229114; Original publication metadata and abstract, intervention and catchment response. | supports | In experimental corn–soybean catchments, planting prairie strips reduced total surface runoff by 37%. Sediment and total phosphorus export at the outlets were lower by factors of 20 and 4.3, respectively. |
| E3 | https://doi.org/10.1073/pnas.1620229114; Study design and methods, replicated catchment experiment. | supports | Twelve small Iowa catchments were assigned to corn–soybean treatments with either continuous crops or strips of native prairie vegetation. Runoff and transported material were collected at catchment outlets. |
| E4 | https://doi.org/10.1073/pnas.1620229114; Published abstract and Results, total runoff contrast. | supports | Catchments containing prairie strips produced 37% less total surface runoff than the fully cropped catchments. |
| E5 | https://doi.org/10.1073/pnas.1620229114; Results and Figure 2, sediment loss in surface runoff. | supports | Sediment export was lower in the prairie-strip catchments by a factor of 20 (95% CI 5.6–50) relative to the fully cropped controls. |
| E6 | https://doi.org/10.1073/pnas.1620229114; Results, Figure S2 and Table S2, total phosphorus loss in surface runoff. | supports | Total phosphorus export in surface runoff was lower in the prairie-strip catchments by a factor of 4.3 (95% CI 1.4–14). |

## Limits And Additional Notes

- The prairie-strip treatments differed in area and placement. The reported effect sizes compare the pooled strip treatments with the fully cropped controls.
- The soil-loss estimate measures sediment transported through the outlets. It does not measure all erosion or redeposition within the catchments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T151157Z-iowa-prairie-strip-drainage-basins
kind: record
repository: CultureBotAI/HabitatMech
title: Runoff, sediment and phosphorus export from Iowa catchments with prairie strips
started_at: '2026-12-16T15:10:18.319692Z'
finished_at: '2026-12-16T15:11:57.667392Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the pooled treatment contrast and the direction of the
    export ratios in the original paper’s Results, Figure 2 and Table S2 against its
    archived abstract. The published correction adds an acknowledgment.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In experimental corn–soybean catchments, planting prairie strips reduced
  total surface runoff by 37%. Sediment and total phosphorus export at the outlets
  were lower by factors of 20 and 4.3, respectively.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/drainage_basin.yaml
    sha256: 9ab79f3714fe4ad98929992eec688f587e5cebbba31655252da4e45d85ed9b30
    role: target
  - path: reviews/structured/20261213T044041Z-roley-six-soil-core-precision-followup/review.yaml
    sha256: cd0b3ceb97b3c0ec4ad4359f079ecc79fe7ea167f5b1d120a115d50c07ed9d51
    role: context
targets:
- target_id: ENVO:00000291
  label: drainage basin
  path: data/habitats/terrestrial/drainage_basin.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Authoritative study graph
scope:
  description: Catchment-outlet surface runoff, sediment loss and total phosphorus
    export under the prairie-strip treatments and all-crop controls.
  selection: The unit of comparison was a small drainage basin planted in corn and
    soybeans at the Neal Smith National Wildlife Refuge in central Iowa. Measurements
    at the catchment outlets describe material leaving the drainage areas.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000291
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin.yaml
  locator: Native identity and source attestation
  summary: The unit of comparison was a small drainage basin planted in corn and soybeans
    at the Neal Smith National Wildlife Refuge in central Iowa. Measurements at the
    catchment outlets describe material leaving the drainage areas.
  snapshot_sha256: 9ab79f3714fe4ad98929992eec688f587e5cebbba31655252da4e45d85ed9b30
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1620229114
  locator: Original publication metadata and abstract, intervention and catchment
    response.
  summary: In experimental corn–soybean catchments, planting prairie strips reduced
    total surface runoff by 37%. Sediment and total phosphorus export at the outlets
    were lower by factors of 20 and 4.3, respectively.
  snapshot_sha256: 9364dab0d4e17596e06088336a6c243d33cb4d819dbbaab72aabe2e459e7851f
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1620229114
  locator: Study design and methods, replicated catchment experiment.
  summary: Twelve small Iowa catchments were assigned to corn–soybean treatments with
    either continuous crops or strips of native prairie vegetation. Runoff and transported
    material were collected at catchment outlets.
  snapshot_sha256: 9db9cdfa61a0f0ced0609086950bd664c19c73083218ae4982eab8c6955ebb59
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1620229114
  locator: Published abstract and Results, total runoff contrast.
  summary: Catchments containing prairie strips produced 37% less total surface runoff
    than the fully cropped catchments.
  snapshot_sha256: 9364dab0d4e17596e06088336a6c243d33cb4d819dbbaab72aabe2e459e7851f
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1620229114
  locator: Results and Figure 2, sediment loss in surface runoff.
  summary: Sediment export was lower in the prairie-strip catchments by a factor of
    20 (95% CI 5.6–50) relative to the fully cropped controls.
  snapshot_sha256: 9db9cdfa61a0f0ced0609086950bd664c19c73083218ae4982eab8c6955ebb59
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1620229114
  locator: Results, Figure S2 and Table S2, total phosphorus loss in surface runoff.
  summary: Total phosphorus export in surface runoff was lower in the prairie-strip
    catchments by a factor of 4.3 (95% CI 1.4–14).
  snapshot_sha256: 9db9cdfa61a0f0ced0609086950bd664c19c73083218ae4982eab8c6955ebb59
  accessed_at: '2026-12-16T15:11:57.667392Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/drainage_basin.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/iowa-prairie-strip-drainage-basins/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/iowa-prairie-strip-drainage-basins/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/iowa-prairie-strip-drainage-basins/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000291
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Changes in water, eroded soil and phosphorus export from cultivated drainage
    basins
  outcome: supported
  summary: Twelve small Iowa catchments were assigned to corn–soybean treatments with
    either continuous crops or strips of native prairie vegetation. Runoff and transported
    material were collected at catchment outlets. Catchments containing prairie strips
    produced 37% less total surface runoff than the fully cropped catchments. Sediment
    export was lower in the prairie-strip catchments by a factor of 20 (95% CI 5.6–50)
    relative to the fully cropped controls. Total phosphorus export in surface runoff
    was lower in the prairie-strip catchments by a factor of 4.3 (95% CI 1.4–14).
  target_ids:
  - ENVO:00000291
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: iowa-prairie-strip-drainage-basins
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Prairie strips reduced export of water, sediment and phosphorus at catchment
    outlets
  description: Twelve small Iowa catchments were assigned to corn–soybean treatments
    with either continuous crops or strips of native prairie vegetation. Runoff and
    transported material were collected at catchment outlets. Catchments containing
    prairie strips produced 37% less total surface runoff than the fully cropped catchments.
    Sediment export was lower in the prairie-strip catchments by a factor of 20 (95%
    CI 5.6–50) relative to the fully cropped controls. Total phosphorus export in
    surface runoff was lower in the prairie-strip catchments by a factor of 4.3 (95%
    CI 1.4–14).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00000291
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the measured catchment-scale responses to the existing drainage
    basin graph collection.
  finding_ids:
  - F1
  acceptance_checks:
  - Use the pooled comparison of catchments with strips versus entirely cropped catchments.
  - Keep total phosphorus export distinct from concentration.
  - Preserve the existing component-scale study.
  target_ids:
  - ENVO:00000291
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Authoritative study graph
limitations:
- The prairie-strip treatments differed in area and placement. The reported effect
  sizes compare the pooled strip treatments with the fully cropped controls.
- The soil-loss estimate measures sediment transported through the outlets. It does
  not measure all erosion or redeposition within the catchments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T044041Z-roley-six-soil-core-precision-followup
  relationship: The Roley review concerns a stream-water and soil-core assay within
    a basin. The Iowa experiment instead measures export at multiple catchment outlets.
```
