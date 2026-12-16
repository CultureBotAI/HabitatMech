# Floodplain sediment deposition and particle size across the River Culm floodplain

- Review: 20261216T151850Z-river-culm-floodplain-deposition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:17:08.128522Z
- Finished UTC: 2026-12-16T15:18:50.795910Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Rewe in Devon, deposits left by River Culm floods generally showed lower mass per unit area and finer particle size with distance from the channel. Local relief and drainage ditches produced departures from those trends.

## Scope And Provenance

Flood-deposited river sediment captured over one year on a transect across the River Culm floodplain at Rewe.

Selection: The study collected sediment carried out of the River Culm and deposited overbank on its floodplain, matching the source path’s fluvial material and floodplain setting.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.49273d9a48 | data/habitats/terrestrial/fluvial_sediment.yaml | generated | floodplain fluvial sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.49273d9a48 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.49273d9a48 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.49273d9a48 | The native validation passed. |

## Scientific And Domain Assessments

### Lateral changes in overbank deposition and particle size

evidence: supported. Targets: habitatmech:GOLD.49273d9a48.

Simm and Walling monitored overbank river deposits with sediment traps for twelve months across the Culm floodplain at Rewe, Devon. Annual deposition was 790.50, 151.57 and 86.36 g/m² at stations 15, 80 and 150 m from the channel, respectively. Local topography produced departures at other stations. The coarsest deposits occurred within a few metres of the channel. Deposited sediment generally became finer farther across the floodplain, with departures around secondary flow paths.

## Findings

### F1: Floodplain sediment deposition and particle size across the River Culm floodplain

minor / open / confirmed; issue key: river-culm-floodplain-deposition.

Simm and Walling monitored overbank river deposits with sediment traps for twelve months across the Culm floodplain at Rewe, Devon. Annual deposition was 790.50, 151.57 and 86.36 g/m² at stations 15, 80 and 150 m from the channel, respectively. Local topography produced departures at other stations. The coarsest deposits occurred within a few metres of the channel. Deposited sediment generally became finer farther across the floodplain, with departures around secondary flow paths.

## Recommended Actions And Acceptance Checks

### ACT1

Append the independently observed spatial gradients in the flood-deposited material.

- Keep the transect relationship observational.
- Use mass deposited per unit area per year.
- Retain the original porewater experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/fluvial_sediment.yaml; Native identity and source attestation | supports | The study collected sediment carried out of the River Culm and deposited overbank on its floodplain, matching the source path’s fluvial material and floodplain setting. |
| E2 | https://doi.org/10.1080/02626669809492168; Methods, Rewe floodplain and collection of overbank deposits. | supports | Simm and Walling monitored overbank river deposits with sediment traps for twelve months across the Culm floodplain at Rewe, Devon. |
| E3 | https://doi.org/10.1080/02626669809492168; Table 1 and Figure 3(a), annual dry mass captured across the transect. | supports | Annual deposition was 790.50, 151.57 and 86.36 g/m² at stations 15, 80 and 150 m from the channel, respectively. Local topography produced departures at other stations. |
| E4 | https://doi.org/10.1080/02626669809492168; Primary results on particle size and the near-channel and distal exceptions. | supports | The coarsest deposits occurred within a few metres of the channel. Deposited sediment generally became finer farther across the floodplain, with departures around secondary flow paths. |

## Limits And Additional Notes

- The selected stations illustrate the general trend. Annual deposition was not strictly monotonic with distance, and individual floods varied.
- Local topography and secondary flow near drainage ditches affected both deposition and particle size.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T151850Z-river-culm-floodplain-deposition
kind: record
repository: CultureBotAI/HabitatMech
title: Floodplain sediment deposition and particle size across the River Culm floodplain
started_at: '2026-12-16T15:17:08.128522Z'
finished_at: '2026-12-16T15:18:50.795910Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary journal article, compared Table 1 with Figure
    3 and inspected the reported particle-size trends, near-channel maxima and local
    departures.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Rewe in Devon, deposits left by River Culm floods generally showed lower
  mass per unit area and finer particle size with distance from the channel. Local
  relief and drainage ditches produced departures from those trends.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/fluvial_sediment.yaml
    sha256: d9b8e288fb08acc0b17f7702edcb36014643edb50656c94936b89d89d81e8e7b
    role: target
  - path: reviews/structured/20261211T200304Z-fluvial-sediment-citation-water-regime/review.yaml
    sha256: 9cb6a43e4243ec8def5a3aa9256fb58f04eac13f5eb1e2bd5170efb725f26822
    role: context
targets:
- target_id: habitatmech:GOLD.49273d9a48
  label: floodplain fluvial sediment
  path: data/habitats/terrestrial/fluvial_sediment.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fluvial_sediment.yaml
    role: Authoritative study graph
scope:
  description: Flood-deposited river sediment captured over one year on a transect
    across the River Culm floodplain at Rewe.
  selection: The study collected sediment carried out of the River Culm and deposited
    overbank on its floodplain, matching the source path’s fluvial material and floodplain
    setting.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.49273d9a48
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/fluvial_sediment.yaml
  locator: Native identity and source attestation
  summary: The study collected sediment carried out of the River Culm and deposited
    overbank on its floodplain, matching the source path’s fluvial material and floodplain
    setting.
  snapshot_sha256: d9b8e288fb08acc0b17f7702edcb36014643edb50656c94936b89d89d81e8e7b
  accessed_at: '2026-12-16T15:18:50.795910Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/02626669809492168
  locator: Methods, Rewe floodplain and collection of overbank deposits.
  summary: Simm and Walling monitored overbank river deposits with sediment traps
    for twelve months across the Culm floodplain at Rewe, Devon.
  snapshot_sha256: 35e97ebf1e61991fe7f8a2e974ec3fb119557934dccbcee78d55def23392aac7
  accessed_at: '2026-12-16T15:18:50.795910Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/02626669809492168
  locator: Table 1 and Figure 3(a), annual dry mass captured across the transect.
  summary: Annual deposition was 790.50, 151.57 and 86.36 g/m² at stations 15, 80
    and 150 m from the channel, respectively. Local topography produced departures
    at other stations.
  snapshot_sha256: 35e97ebf1e61991fe7f8a2e974ec3fb119557934dccbcee78d55def23392aac7
  accessed_at: '2026-12-16T15:18:50.795910Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/02626669809492168
  locator: Primary results on particle size and the near-channel and distal exceptions.
  summary: The coarsest deposits occurred within a few metres of the channel. Deposited
    sediment generally became finer farther across the floodplain, with departures
    around secondary flow paths.
  snapshot_sha256: 35e97ebf1e61991fe7f8a2e974ec3fb119557934dccbcee78d55def23392aac7
  accessed_at: '2026-12-16T15:18:50.795910Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/fluvial_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/river-culm-floodplain-deposition/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/river-culm-floodplain-deposition/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/river-culm-floodplain-deposition/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.49273d9a48
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Lateral changes in overbank deposition and particle size
  outcome: supported
  summary: Simm and Walling monitored overbank river deposits with sediment traps
    for twelve months across the Culm floodplain at Rewe, Devon. Annual deposition
    was 790.50, 151.57 and 86.36 g/m² at stations 15, 80 and 150 m from the channel,
    respectively. Local topography produced departures at other stations. The coarsest
    deposits occurred within a few metres of the channel. Deposited sediment generally
    became finer farther across the floodplain, with departures around secondary flow
    paths.
  target_ids:
  - habitatmech:GOLD.49273d9a48
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: river-culm-floodplain-deposition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Floodplain sediment deposition and particle size across the River Culm floodplain
  description: Simm and Walling monitored overbank river deposits with sediment traps
    for twelve months across the Culm floodplain at Rewe, Devon. Annual deposition
    was 790.50, 151.57 and 86.36 g/m² at stations 15, 80 and 150 m from the channel,
    respectively. Local topography produced departures at other stations. The coarsest
    deposits occurred within a few metres of the channel. Deposited sediment generally
    became finer farther across the floodplain, with departures around secondary flow
    paths.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.49273d9a48
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fluvial_sediment.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the independently observed spatial gradients in the flood-deposited
    material.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the transect relationship observational.
  - Use mass deposited per unit area per year.
  - Retain the original porewater experiment.
  target_ids:
  - habitatmech:GOLD.49273d9a48
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fluvial_sediment.yaml
    role: Authoritative study graph
limitations:
- The selected stations illustrate the general trend. Annual deposition was not strictly
  monotonic with distance, and individual floods varied.
- Local topography and secondary flow near drainage ditches affected both deposition
  and particle size.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T200304Z-fluvial-sediment-citation-water-regime
  relationship: The earlier graph measured porewater nitrate after water treatments
    of a Maryland storm deposit. The Devon study measured where river sediment accumulated
    and how its grain size varied.
```
