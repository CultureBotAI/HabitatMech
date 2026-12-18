# Horizon-specific soil leachate responses to ammonium sulfate at Fernow

- Review: 20261218T025048Z-fernow-watershed-soil-leachate-cations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:47:55.693710Z
- Finished UTC: 2026-12-18T02:50:48.187530Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil leachate from the treated Fernow watershed gained nitrate and lost acid-neutralizing capacity relative to the reference. Calcium and magnesium responses depended on soil horizon.

## Scope And Provenance

Gravity-drained soil water beneath the A, B and C horizons of two forested catchments at Fernow Experimental Forest, West Virginia.

Selection: Gravity-drained soil water beneath the A, B and C horizons of two forested catchments at Fernow Experimental Forest, West Virginia.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9363ffe7f64675300060d6b31c7ce1fd9c817cd0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |

## Scientific And Domain Assessments

### Horizon-specific soil leachate responses to ammonium sulfate at Fernow

evidence: supported. Targets: habitatmech:GOLD.f3498a50c0.

Edwards and colleagues compared a catchment receiving ammonium sulfate (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate beneath the A, B and, where accessible, C horizons at average depths of 13, 79 and 119 cm. Below the C horizon, the treated-minus-reference calcium concentration had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48 for 1994–1997 (P = 0.621), with no samples collected in 1994. The 1989–1997 slopes of the treated-minus-reference magnesium concentration were +0.003, +4.36 and +9.25 µeq/L per year below A, B and C. The A-horizon trend had P = 1.000, while the B and C trends met the study’s 0.05 significance criterion. The treated-minus-reference nitrate concentration increased at all three depths. Its slopes were +18.22, +39.58 and +40.86 µeq/L per year beneath A, B and C, respectively. Acid-neutralizing capacity declined relative to the reference at each depth. The slopes of the treated-minus-reference difference were −52.73, −42.31 and −26.08 µeq/L per year beneath A, B and C, respectively.

## Findings

### F1: Horizon-specific soil leachate responses to ammonium sulfate at Fernow

minor / open / confirmed; issue key: fernow-watershed-soil-leachate-cations.

Edwards and colleagues compared a catchment receiving ammonium sulfate (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate beneath the A, B and, where accessible, C horizons at average depths of 13, 79 and 119 cm. Below the C horizon, the treated-minus-reference calcium concentration had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48 for 1994–1997 (P = 0.621), with no samples collected in 1994. The 1989–1997 slopes of the treated-minus-reference magnesium concentration were +0.003, +4.36 and +9.25 µeq/L per year below A, B and C. The A-horizon trend had P = 1.000, while the B and C trends met the study’s 0.05 significance criterion. The treated-minus-reference nitrate concentration increased at all three depths. Its slopes were +18.22, +39.58 and +40.86 µeq/L per year beneath A, B and C, respectively. Acid-neutralizing capacity declined relative to the reference at each depth. The slopes of the treated-minus-reference difference were −52.73, −42.31 and −26.08 µeq/L per year beneath A, B and C, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured trends in soil leachate from the paired watershed experiment.

- Reproduce the horizon-specific trends from Table IV.
- Validate the regenerated habitat record and every source citation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/drainage_basin_soil.yaml; Native identity and source attestation | supports | Gravity-drained soil water beneath the A, B and C horizons of two forested catchments at Fernow Experimental Forest, West Virginia. |
| E2 | https://doi.org/10.1023/A:1020181800320; Methods §§2.1–2.3 | supports | Edwards and colleagues compared a catchment receiving ammonium sulfate (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate beneath the A, B and, where accessible, C horizons at average depths of 13, 79 and 119 cm. |
| E3 | https://doi.org/10.1023/A:1020181800320; Results, Figures 2–3 and Table IV | supports | Below the C horizon, the treated-minus-reference calcium concentration had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48 for 1994–1997 (P = 0.621), with no samples collected in 1994. |
| E4 | https://doi.org/10.1023/A:1020181800320; Results and Table IV, Mg row | supports | The 1989–1997 slopes of the treated-minus-reference magnesium concentration were +0.003, +4.36 and +9.25 µeq/L per year below A, B and C. The A-horizon trend had P = 1.000, while the B and C trends met the study’s 0.05 significance criterion. |
| E5 | https://doi.org/10.1023/A:1020181800320; Results and Table IV, nitrate row | supports | The treated-minus-reference nitrate concentration increased at all three depths. Its slopes were +18.22, +39.58 and +40.86 µeq/L per year beneath A, B and C, respectively. |
| E6 | https://doi.org/10.1023/A:1020181800320; Results and Table IV, ANC row | supports | Acid-neutralizing capacity declined relative to the reference at each depth. The slopes of the treated-minus-reference difference were −52.73, −42.31 and −26.08 µeq/L per year beneath A, B and C, respectively. |

## Limits And Additional Notes

- The authors compared one treated watershed and one reference. Repeated measurements within each watershed do not replicate the watershed treatment.
- The measurements describe concentrations in gravity-drained soil leachate. They do not quantify solid-phase nutrient stocks, total element export or a landscape-wide effect. No leachate samples were collected in 1994.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T025048Z-fernow-watershed-soil-leachate-cations
kind: record
repository: CultureBotAI/HabitatMech
title: Horizon-specific soil leachate responses to ammonium sulfate at Fernow
started_at: '2026-12-18T02:47:55.693710Z'
finished_at: '2026-12-18T02:50:48.187530Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the soil horizons, sampling gap, comparator, units,
    Sen slopes and Mann–Kendall probabilities against the authors’ original Table
    IV.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil leachate from the treated Fernow watershed gained nitrate and lost acid-neutralizing
  capacity relative to the reference. Calcium and magnesium responses depended on
  soil horizon.
source:
  git_revision: 9363ffe7f64675300060d6b31c7ce1fd9c817cd0
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 103bf5e86f20336d98ee273af8877238fdb18caa1063167839c6aff45e67e3c6
    role: target
  - path: reviews/structured/20261217T133320Z-hubbard-brook-watershed-soil-calcium/review.yaml
    sha256: 6cbdcc36284324819d607c91a9f96b1f7e6149b84b6c0f483b9ec964c6fe30fd
    role: context
targets:
- target_id: habitatmech:GOLD.f3498a50c0
  label: drainage basin soil
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
scope:
  description: Gravity-drained soil water beneath the A, B and C horizons of two forested
    catchments at Fernow Experimental Forest, West Virginia.
  selection: Gravity-drained soil water beneath the A, B and C horizons of two forested
    catchments at Fernow Experimental Forest, West Virginia.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f3498a50c0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin_soil.yaml
  locator: Native identity and source attestation
  summary: Gravity-drained soil water beneath the A, B and C horizons of two forested
    catchments at Fernow Experimental Forest, West Virginia.
  snapshot_sha256: 103bf5e86f20336d98ee273af8877238fdb18caa1063167839c6aff45e67e3c6
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1023/A:1020181800320
  locator: Methods §§2.1–2.3
  summary: Edwards and colleagues compared a catchment receiving ammonium sulfate
    (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate
    beneath the A, B and, where accessible, C horizons at average depths of 13, 79
    and 119 cm.
  snapshot_sha256: 9a9344f58c13688ff7949a0763667501167efbcb5a58893f6945caf26013b9fd
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/A:1020181800320
  locator: Results, Figures 2–3 and Table IV
  summary: Below the C horizon, the treated-minus-reference calcium concentration
    had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon
    slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48
    for 1994–1997 (P = 0.621), with no samples collected in 1994.
  snapshot_sha256: 9a9344f58c13688ff7949a0763667501167efbcb5a58893f6945caf26013b9fd
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1023/A:1020181800320
  locator: Results and Table IV, Mg row
  summary: The 1989–1997 slopes of the treated-minus-reference magnesium concentration
    were +0.003, +4.36 and +9.25 µeq/L per year below A, B and C. The A-horizon trend
    had P = 1.000, while the B and C trends met the study’s 0.05 significance criterion.
  snapshot_sha256: 9a9344f58c13688ff7949a0763667501167efbcb5a58893f6945caf26013b9fd
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1023/A:1020181800320
  locator: Results and Table IV, nitrate row
  summary: The treated-minus-reference nitrate concentration increased at all three
    depths. Its slopes were +18.22, +39.58 and +40.86 µeq/L per year beneath A, B
    and C, respectively.
  snapshot_sha256: 9a9344f58c13688ff7949a0763667501167efbcb5a58893f6945caf26013b9fd
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1023/A:1020181800320
  locator: Results and Table IV, ANC row
  summary: Acid-neutralizing capacity declined relative to the reference at each depth.
    The slopes of the treated-minus-reference difference were −52.73, −42.31 and −26.08
    µeq/L per year beneath A, B and C, respectively.
  snapshot_sha256: 9a9344f58c13688ff7949a0763667501167efbcb5a58893f6945caf26013b9fd
  accessed_at: '2026-12-18T02:50:48.187530Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/drainage_basin_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/fernow-watershed-soil-leachate-cations/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/fernow-watershed-soil-leachate-cations/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-saline-marsh-revision-c384/.temp/fernow-watershed-soil-leachate-cations/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Horizon-specific soil leachate responses to ammonium sulfate at Fernow
  outcome: supported
  summary: Edwards and colleagues compared a catchment receiving ammonium sulfate
    (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate
    beneath the A, B and, where accessible, C horizons at average depths of 13, 79
    and 119 cm. Below the C horizon, the treated-minus-reference calcium concentration
    had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon
    slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48
    for 1994–1997 (P = 0.621), with no samples collected in 1994. The 1989–1997 slopes
    of the treated-minus-reference magnesium concentration were +0.003, +4.36 and
    +9.25 µeq/L per year below A, B and C. The A-horizon trend had P = 1.000, while
    the B and C trends met the study’s 0.05 significance criterion. The treated-minus-reference
    nitrate concentration increased at all three depths. Its slopes were +18.22, +39.58
    and +40.86 µeq/L per year beneath A, B and C, respectively. Acid-neutralizing
    capacity declined relative to the reference at each depth. The slopes of the treated-minus-reference
    difference were −52.73, −42.31 and −26.08 µeq/L per year beneath A, B and C, respectively.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: fernow-watershed-soil-leachate-cations
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Horizon-specific soil leachate responses to ammonium sulfate at Fernow
  description: Edwards and colleagues compared a catchment receiving ammonium sulfate
    (WS3) with an untreated reference catchment (WS4). Zero-tension pans sampled leachate
    beneath the A, B and, where accessible, C horizons at average depths of 13, 79
    and 119 cm. Below the C horizon, the treated-minus-reference calcium concentration
    had a positive Sen slope of 28.50 µeq/L per year over 1989–1997. The A-horizon
    slope was +28.76 during 1989–1993 (P = 0.003). The late A-horizon slope was −9.48
    for 1994–1997 (P = 0.621), with no samples collected in 1994. The 1989–1997 slopes
    of the treated-minus-reference magnesium concentration were +0.003, +4.36 and
    +9.25 µeq/L per year below A, B and C. The A-horizon trend had P = 1.000, while
    the B and C trends met the study’s 0.05 significance criterion. The treated-minus-reference
    nitrate concentration increased at all three depths. Its slopes were +18.22, +39.58
    and +40.86 µeq/L per year beneath A, B and C, respectively. Acid-neutralizing
    capacity declined relative to the reference at each depth. The slopes of the treated-minus-reference
    difference were −52.73, −42.31 and −26.08 µeq/L per year beneath A, B and C, respectively.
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
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured trends in soil leachate from the paired watershed
    experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Reproduce the horizon-specific trends from Table IV.
  - Validate the regenerated habitat record and every source citation.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
limitations:
- The authors compared one treated watershed and one reference. Repeated measurements
  within each watershed do not replicate the watershed treatment.
- The measurements describe concentrations in gravity-drained soil leachate. They
  do not quantify solid-phase nutrient stocks, total element export or a landscape-wide
  effect. No leachate samples were collected in 1994.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T133320Z-hubbard-brook-watershed-soil-calcium
  relationship: The earlier graph follows a calcium addition at Hubbard Brook. The
    Fernow experiment applied ammonium sulfate and measured soil leachate.
```
