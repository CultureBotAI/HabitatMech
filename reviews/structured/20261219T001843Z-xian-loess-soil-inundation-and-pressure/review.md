# Depth-resolved soil pressure during and after field inundation at Xi’an

- Review: 20261219T001843Z-xian-loess-soil-inundation-and-pressure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T00:17:33.268912Z
- Finished UTC: 2026-12-19T00:18:43.401611Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During inundation, pressure rose by different amounts at different depths in each profile. In the second profile, excess pressure at 10 and 16 m declined after inundation ended.

## Scope And Provenance

Field measurements of pressure changes with depth within the two experimental soil profiles.

Selection: Both field sites include loess and buried paleosol horizons. The measurements concern whole soil profiles documented at Xi’an.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b6f03420490ae8408ef015b22ecd51f9b5da2546.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Field inundation and pressure changes within two loess soil profiles at Xi’an

evidence: supported. Targets: ENVO:00001998.

The researchers applied water to the first Xi’an loess profile and monitored soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative to the initial pressure at each sensor. The second field inundation experiment monitored pressure in the loess and paleosol profile at 10, 16, 24 and 30 m. The study reports changes from each sensor’s initial reading. At day 30 of the first experiment, pressure exceeded the local initial readings by approximately 63 kPa at 5 m and 145 kPa at 10 m. Values are read from the plotted curves. At day 30 in the same profile, the changes at 14 and 18 m were approximately 12 and 4 kPa, respectively. Each value is a change at that depth relative to its own baseline. At day 20 of the second experiment, the plotted pressure increases were approximately 120, 65, 13 and 29 kPa at 10, 16, 24 and 30 m, respectively. After inundation ended, the excess pressure at 10 and 16 m had declined to approximately 66 and 22 kPa by day 40, from approximately 120 and 65 kPa on day 20. Both readings remained above their initial levels.

## Findings

### F1: Field inundation produced distinct soil pressure responses with depth

minor / open / confirmed; issue key: xian-loess-soil-inundation-and-pressure.

The researchers applied water to the first Xi’an loess profile and monitored soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative to the initial pressure at each sensor. The second field inundation experiment monitored pressure in the loess and paleosol profile at 10, 16, 24 and 30 m. The study reports changes from each sensor’s initial reading. At day 30 of the first experiment, pressure exceeded the local initial readings by approximately 63 kPa at 5 m and 145 kPa at 10 m. Values are read from the plotted curves. At day 30 in the same profile, the changes at 14 and 18 m were approximately 12 and 4 kPa, respectively. Each value is a change at that depth relative to its own baseline. At day 20 of the second experiment, the plotted pressure increases were approximately 120, 65, 13 and 29 kPa at 10, 16, 24 and 30 m, respectively. After inundation ended, the excess pressure at 10 and 16 m had declined to approximately 66 and 22 kPa by day 40, from approximately 120 and 65 kPa on day 20. Both readings remained above their initial levels.

## Recommended Actions And Acceptance Checks

### ACT1

Add within-profile changes from pressure baselines at the two field sites.

- Check depth, day, units and initial-pressure baselines against Figure 7.
- Interpret the two natural sites separately.
- Exclude the Figure 6 moisture panels with inconsistent assignments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil.yaml; Native identity and source attestation | supports | Both field sites include loess and buried paleosol horizons. The measurements concern whole soil profiles documented at Xi’an. |
| E2 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Section 2.2.2 and Figure 7a | supports | The researchers applied water to the first Xi’an loess profile and monitored soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative to the initial pressure at each sensor. |
| E3 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Section 2.2.2 and Figure 7b | supports | The second field inundation experiment monitored pressure in the loess and paleosol profile at 10, 16, 24 and 30 m. The study reports changes from each sensor’s initial reading. |
| E4 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Figure 7a, day 30 | supports | At day 30 of the first experiment, pressure exceeded the local initial readings by approximately 63 kPa at 5 m and 145 kPa at 10 m. Values are read from the plotted curves. |
| E5 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Figure 7a, day 30 | supports | At day 30 in the same profile, the changes at 14 and 18 m were approximately 12 and 4 kPa, respectively. Each value is a change at that depth relative to its own baseline. |
| E6 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Figure 7b, day 20 | supports | At day 20 of the second experiment, the plotted pressure increases were approximately 120, 65, 13 and 29 kPa at 10, 16, 24 and 30 m, respectively. |
| E7 | https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009; Figure 7b, days 20 and 40, and section 2.2.2 | supports | After inundation ended, the excess pressure at 10 and 16 m had declined to approximately 66 and 22 kPa by day 40, from approximately 120 and 65 kPa on day 20. Both readings remained above their initial levels. |

## Limits And Additional Notes

- The sites differ in layering and the field wetting design. Their contrast does not isolate one feature.
- Section 2.2.2 and Figure 7 show one paleosol layer at site 1 and multiple layers at site 2. The shading and panel labels in Figure 6 imply the opposite assignment. Figure 6 moisture profiles are excluded from the quantitative graph.
- Pressure differences are approximate readings of Figure 7. No uncertainty is supplied for readings at these times. The natural profiles include loess and buried soil horizons. Direct attribution to an individual layer requires additional evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T001843Z-xian-loess-soil-inundation-and-pressure
kind: record
repository: CultureBotAI/HabitatMech
title: Depth-resolved soil pressure during and after field inundation at Xi’an
started_at: '2026-12-19T00:17:33.268912Z'
finished_at: '2026-12-19T00:18:43.401611Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the published curves, axis units, depths and times
    in Figure 7 with section 2.2.2. Checked the site labels independently against
    the moisture panels in Figure 6.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During inundation, pressure rose by different amounts at different depths
  in each profile. In the second profile, excess pressure at 10 and 16 m declined
  after inundation ended.
source:
  git_revision: b6f03420490ae8408ef015b22ecd51f9b5da2546
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: f6c4dc7067fac16df3ba14eddbfb3fbdfff23da0e7faabc8831f9fc8b7520524
    role: target
  - path: reviews/structured/20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization/review.yaml
    sha256: 09b32225aad17349a36fba1d098a22156c80c85f58346d91051de23ce72ab193
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: Field measurements of pressure changes with depth within the two experimental
    soil profiles.
  selection: Both field sites include loess and buried paleosol horizons. The measurements
    concern whole soil profiles documented at Xi’an.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil.yaml
  locator: Native identity and source attestation
  summary: Both field sites include loess and buried paleosol horizons. The measurements
    concern whole soil profiles documented at Xi’an.
  snapshot_sha256: f6c4dc7067fac16df3ba14eddbfb3fbdfff23da0e7faabc8831f9fc8b7520524
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Section 2.2.2 and Figure 7a
  summary: The researchers applied water to the first Xi’an loess profile and monitored
    soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative to the initial
    pressure at each sensor.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Section 2.2.2 and Figure 7b
  summary: The second field inundation experiment monitored pressure in the loess
    and paleosol profile at 10, 16, 24 and 30 m. The study reports changes from each
    sensor’s initial reading.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Figure 7a, day 30
  summary: At day 30 of the first experiment, pressure exceeded the local initial
    readings by approximately 63 kPa at 5 m and 145 kPa at 10 m. Values are read from
    the plotted curves.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Figure 7a, day 30
  summary: At day 30 in the same profile, the changes at 14 and 18 m were approximately
    12 and 4 kPa, respectively. Each value is a change at that depth relative to its
    own baseline.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Figure 7b, day 20
  summary: At day 20 of the second experiment, the plotted pressure increases were
    approximately 120, 65, 13 and 29 kPa at 10, 16, 24 and 30 m, respectively.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.16152/j.cnki.xdxbzr.2024-01-009
  locator: Figure 7b, days 20 and 40, and section 2.2.2
  summary: After inundation ended, the excess pressure at 10 and 16 m had declined
    to approximately 66 and 22 kPa by day 40, from approximately 120 and 65 kPa on
    day 20. Both readings remained above their initial levels.
  snapshot_sha256: 755fc9638ccddc1e9fc0f83e65cc8e0a84ba635e346c7f44b6fb4049f65b86fd
  accessed_at: '2026-12-19T00:18:43.401611Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/xian-loess-soil-inundation-and-pressure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/xian-loess-soil-inundation-and-pressure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/xian-loess-soil-inundation-and-pressure/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field inundation and pressure changes within two loess soil profiles at Xi’an
  outcome: supported
  summary: The researchers applied water to the first Xi’an loess profile and monitored
    soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative to the initial
    pressure at each sensor. The second field inundation experiment monitored pressure
    in the loess and paleosol profile at 10, 16, 24 and 30 m. The study reports changes
    from each sensor’s initial reading. At day 30 of the first experiment, pressure
    exceeded the local initial readings by approximately 63 kPa at 5 m and 145 kPa
    at 10 m. Values are read from the plotted curves. At day 30 in the same profile,
    the changes at 14 and 18 m were approximately 12 and 4 kPa, respectively. Each
    value is a change at that depth relative to its own baseline. At day 20 of the
    second experiment, the plotted pressure increases were approximately 120, 65,
    13 and 29 kPa at 10, 16, 24 and 30 m, respectively. After inundation ended, the
    excess pressure at 10 and 16 m had declined to approximately 66 and 22 kPa by
    day 40, from approximately 120 and 65 kPa on day 20. Both readings remained above
    their initial levels.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: xian-loess-soil-inundation-and-pressure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field inundation produced distinct soil pressure responses with depth
  description: The researchers applied water to the first Xi’an loess profile and
    monitored soil pressure at 5, 10, 14 and 18 m. The plotted changes are relative
    to the initial pressure at each sensor. The second field inundation experiment
    monitored pressure in the loess and paleosol profile at 10, 16, 24 and 30 m. The
    study reports changes from each sensor’s initial reading. At day 30 of the first
    experiment, pressure exceeded the local initial readings by approximately 63 kPa
    at 5 m and 145 kPa at 10 m. Values are read from the plotted curves. At day 30
    in the same profile, the changes at 14 and 18 m were approximately 12 and 4 kPa,
    respectively. Each value is a change at that depth relative to its own baseline.
    At day 20 of the second experiment, the plotted pressure increases were approximately
    120, 65, 13 and 29 kPa at 10, 16, 24 and 30 m, respectively. After inundation
    ended, the excess pressure at 10 and 16 m had declined to approximately 66 and
    22 kPa by day 40, from approximately 120 and 65 kPa on day 20. Both readings remained
    above their initial levels.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add within-profile changes from pressure baselines at the two field
    sites.
  finding_ids:
  - F1
  acceptance_checks:
  - Check depth, day, units and initial-pressure baselines against Figure 7.
  - Interpret the two natural sites separately.
  - Exclude the Figure 6 moisture panels with inconsistent assignments.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- The sites differ in layering and the field wetting design. Their contrast does not
  isolate one feature.
- Section 2.2.2 and Figure 7 show one paleosol layer at site 1 and multiple layers
  at site 2. The shading and panel labels in Figure 6 imply the opposite assignment.
  Figure 6 moisture profiles are excluded from the quantitative graph.
- Pressure differences are approximate readings of Figure 7. No uncertainty is supplied
  for readings at these times. The natural profiles include loess and buried soil
  horizons. Direct attribution to an individual layer requires additional evidence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization
  relationship: follows_up
```
