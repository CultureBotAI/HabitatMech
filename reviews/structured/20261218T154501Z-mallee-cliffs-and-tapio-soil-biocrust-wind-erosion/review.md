# Soil biocrust disturbance and wind erosion at Mallee Cliffs and Tapio

- Review: 20261218T154501Z-mallee-cliffs-and-tapio-soil-biocrust-wind-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T15:43:30.075215Z
- Finished UTC: 2026-12-18T15:45:01.011283Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Severe disturbance increased sediment flux at both sites. Moderate disturbance produced little change in flux on the loam and a larger change on the sand. Reported threshold friction velocities declined at both sites.

## Scope And Provenance

Replicated disturbance plots on dry biological soil crusts at Mallee Cliffs National Park and Tapio Station in New South Wales.

Selection: The ENVO record includes biological crust on soil. The source study distinguished lichen, moss and cyanobacterial components of the surface cover. The existing Moab experiment measured threshold movement of grains and crust pieces in a different field design.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5a57bb9d7934693b6dac71cbb448435ba433ef87.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### Soil biocrust disturbance and wind erosion at Mallee Cliffs and Tapio

evidence: supported. Targets: ENVO:01000910.

Mallee Cliffs National Park supplied the loamy soil and Tapio Station the sandy soil. Both had biological surface crusts. Investigators tested dry soils with less than 1% moisture. At each site the authors randomly allocated ten plots to each of three disturbance levels. They simulated livestock disturbance mechanically and measured sediment transport in a field wind tunnel. Across nil, moderate and high disturbance, biological crust cover averaged 55.3%, 30.0% and 4.5% on the loam and 36.6%, 24.0% and 13.5% on the sand. At an equivalent 10 m wind speed of 65 km/h, flux from the loam was 0.30, 0.40 and 8.00 g per metre per second under nil, moderate and severe disturbance. The values were read from the plotted wind-response curves. At the same equivalent wind speed, flux from the sand was 8.20, 12.50 and 33.70 g per metre per second under nil, moderate and severe disturbance. Each texture was tested at one site. Threshold friction velocities for nil, moderate and high disturbance were 0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18 m/s on sand. The Results define onset at a sediment flux of 0.1 g per metre per second and the table footnote gives 0.01. These are the published velocity estimates.

## Findings

### F1: Field disturbance altered biocrust cover, sediment flux and erosion thresholds in two Australian soils

minor / open / confirmed; issue key: mallee-cliffs-and-tapio-soil-biocrust-wind-erosion.

Mallee Cliffs National Park supplied the loamy soil and Tapio Station the sandy soil. Both had biological surface crusts. Investigators tested dry soils with less than 1% moisture. At each site the authors randomly allocated ten plots to each of three disturbance levels. They simulated livestock disturbance mechanically and measured sediment transport in a field wind tunnel. Across nil, moderate and high disturbance, biological crust cover averaged 55.3%, 30.0% and 4.5% on the loam and 36.6%, 24.0% and 13.5% on the sand. At an equivalent 10 m wind speed of 65 km/h, flux from the loam was 0.30, 0.40 and 8.00 g per metre per second under nil, moderate and severe disturbance. The values were read from the plotted wind-response curves. At the same equivalent wind speed, flux from the sand was 8.20, 12.50 and 33.70 g per metre per second under nil, moderate and severe disturbance. Each texture was tested at one site. Threshold friction velocities for nil, moderate and high disturbance were 0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18 m/s on sand. The Results define onset at a sediment flux of 0.1 g per metre per second and the table footnote gives 0.01. These are the published velocity estimates.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured effects of experimental crust disturbance on flux and erosion thresholds at the two Australian field sites.

- Verify the number of randomized plots and the site associated with each texture.
- Verify Table I cover and flux values and the observed velocity column in Table II.
- Disclose the threshold criterion discrepancy and preserve all four earlier graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Native identity and source attestation | supports | The ENVO record includes biological crust on soil. The source study distinguished lichen, moss and cyanobacterial components of the surface cover. The existing Moab experiment measured threshold movement of grains and crust pieces in a different field design. |
| E2 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Methods, sites and portable wind tunnel | supports | Mallee Cliffs National Park supplied the loamy soil and Tapio Station the sandy soil. Both had biological surface crusts. Investigators tested dry soils with less than 1% moisture. |
| E3 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Methods, treatment allocation | supports | At each site the authors randomly allocated ten plots to each of three disturbance levels. They simulated livestock disturbance mechanically and measured sediment transport in a field wind tunnel. |
| E4 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Table I, percentage surface cover | supports | Across nil, moderate and high disturbance, biological crust cover averaged 55.3%, 30.0% and 4.5% on the loam and 36.6%, 24.0% and 13.5% on the sand. |
| E5 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Table I, Mallee Cliffs loam, flux at 65 km/h | supports | At an equivalent 10 m wind speed of 65 km/h, flux from the loam was 0.30, 0.40 and 8.00 g per metre per second under nil, moderate and severe disturbance. The values were read from the plotted wind-response curves. |
| E6 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Table I, Tapio sand, flux at 65 km/h | supports | At the same equivalent wind speed, flux from the sand was 8.20, 12.50 and 33.70 g per metre per second under nil, moderate and severe disturbance. Each texture was tested at one site. |
| E7 | https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x; Table II, observed threshold friction velocity and footnote, and Results on page 969 | supports | Threshold friction velocities for nil, moderate and high disturbance were 0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18 m/s on sand. The Results define onset at a sediment flux of 0.1 g per metre per second and the table footnote gives 0.01. These are the published velocity estimates. |

## Limits And Additional Notes

- The two sites differ in substrate and other field conditions. One site per texture limits inference about texture.
- Flux at 65 km/h is an estimate from response curves at the equivalent wind speed 10 m above ground.
- The Results and the Table II footnote report different sediment flux criteria for erosion onset.
- Mechanical treatments simulated stock disturbance. Actual livestock and field wind erosion rates were not measured in this trial.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T154501Z-mallee-cliffs-and-tapio-soil-biocrust-wind-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Soil biocrust disturbance and wind erosion at Mallee Cliffs and Tapio
started_at: '2026-12-18T15:43:30.075215Z'
finished_at: '2026-12-18T15:45:01.011283Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the controlled field design, all six Table I flux estimates
    and the six observed friction velocities in Table II against the publisher original,
    including the conflicting threshold definitions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Severe disturbance increased sediment flux at both sites. Moderate disturbance
  produced little change in flux on the loam and a larger change on the sand. Reported
  threshold friction velocities declined at both sites.
source:
  git_revision: 5a57bb9d7934693b6dac71cbb448435ba433ef87
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: d6a7f86292d4d95d49364ba8c25db38abaad9c33524626cd388617286f028c33
    role: target
  - path: reviews/structured/20261217T225848Z-moab-soil-biocrust-and-wind-erosion/review.yaml
    sha256: ae1ec583834584bf454a3b993c7eaa7f63e17f2d18a495bcb46e39e960ed3a28
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Replicated disturbance plots on dry biological soil crusts at Mallee
    Cliffs National Park and Tapio Station in New South Wales.
  selection: The ENVO record includes biological crust on soil. The source study distinguished
    lichen, moss and cyanobacterial components of the surface cover. The existing
    Moab experiment measured threshold movement of grains and crust pieces in a different
    field design.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Native identity and source attestation
  summary: The ENVO record includes biological crust on soil. The source study distinguished
    lichen, moss and cyanobacterial components of the surface cover. The existing
    Moab experiment measured threshold movement of grains and crust pieces in a different
    field design.
  snapshot_sha256: d6a7f86292d4d95d49364ba8c25db38abaad9c33524626cd388617286f028c33
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Methods, sites and portable wind tunnel
  summary: Mallee Cliffs National Park supplied the loamy soil and Tapio Station the
    sandy soil. Both had biological surface crusts. Investigators tested dry soils
    with less than 1% moisture.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Methods, treatment allocation
  summary: At each site the authors randomly allocated ten plots to each of three
    disturbance levels. They simulated livestock disturbance mechanically and measured
    sediment transport in a field wind tunnel.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Table I, percentage surface cover
  summary: Across nil, moderate and high disturbance, biological crust cover averaged
    55.3%, 30.0% and 4.5% on the loam and 36.6%, 24.0% and 13.5% on the sand.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Table I, Mallee Cliffs loam, flux at 65 km/h
  summary: At an equivalent 10 m wind speed of 65 km/h, flux from the loam was 0.30,
    0.40 and 8.00 g per metre per second under nil, moderate and severe disturbance.
    The values were read from the plotted wind-response curves.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Table I, Tapio sand, flux at 65 km/h
  summary: At the same equivalent wind speed, flux from the sand was 8.20, 12.50 and
    33.70 g per metre per second under nil, moderate and severe disturbance. Each
    texture was tested at one site.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://onlinelibrary.wiley.com/doi/10.1002/%28sici%291096-9837%281998110%2923%3A11%3C963%3A%3Aaid-esp914%3E3.0.co%3B2-x
  locator: Table II, observed threshold friction velocity and footnote, and Results
    on page 969
  summary: Threshold friction velocities for nil, moderate and high disturbance were
    0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18 m/s on sand. The Results
    define onset at a sediment flux of 0.1 g per metre per second and the table footnote
    gives 0.01. These are the published velocity estimates.
  snapshot_sha256: c4dce5a844f143546a02c031be7fe29fc75ad881c4c23786843f6fcb6f7a1a5d
  accessed_at: '2026-12-18T15:45:01.011283Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mallee-cliffs-and-tapio-soil-biocrust-wind-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mallee-cliffs-and-tapio-soil-biocrust-wind-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/mallee-cliffs-and-tapio-soil-biocrust-wind-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil biocrust disturbance and wind erosion at Mallee Cliffs and Tapio
  outcome: supported
  summary: Mallee Cliffs National Park supplied the loamy soil and Tapio Station the
    sandy soil. Both had biological surface crusts. Investigators tested dry soils
    with less than 1% moisture. At each site the authors randomly allocated ten plots
    to each of three disturbance levels. They simulated livestock disturbance mechanically
    and measured sediment transport in a field wind tunnel. Across nil, moderate and
    high disturbance, biological crust cover averaged 55.3%, 30.0% and 4.5% on the
    loam and 36.6%, 24.0% and 13.5% on the sand. At an equivalent 10 m wind speed
    of 65 km/h, flux from the loam was 0.30, 0.40 and 8.00 g per metre per second
    under nil, moderate and severe disturbance. The values were read from the plotted
    wind-response curves. At the same equivalent wind speed, flux from the sand was
    8.20, 12.50 and 33.70 g per metre per second under nil, moderate and severe disturbance.
    Each texture was tested at one site. Threshold friction velocities for nil, moderate
    and high disturbance were 0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18
    m/s on sand. The Results define onset at a sediment flux of 0.1 g per metre per
    second and the table footnote gives 0.01. These are the published velocity estimates.
  target_ids:
  - ENVO:01000910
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
  issue_key: mallee-cliffs-and-tapio-soil-biocrust-wind-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field disturbance altered biocrust cover, sediment flux and erosion thresholds
    in two Australian soils
  description: Mallee Cliffs National Park supplied the loamy soil and Tapio Station
    the sandy soil. Both had biological surface crusts. Investigators tested dry soils
    with less than 1% moisture. At each site the authors randomly allocated ten plots
    to each of three disturbance levels. They simulated livestock disturbance mechanically
    and measured sediment transport in a field wind tunnel. Across nil, moderate and
    high disturbance, biological crust cover averaged 55.3%, 30.0% and 4.5% on the
    loam and 36.6%, 24.0% and 13.5% on the sand. At an equivalent 10 m wind speed
    of 65 km/h, flux from the loam was 0.30, 0.40 and 8.00 g per metre per second
    under nil, moderate and severe disturbance. The values were read from the plotted
    wind-response curves. At the same equivalent wind speed, flux from the sand was
    8.20, 12.50 and 33.70 g per metre per second under nil, moderate and severe disturbance.
    Each texture was tested at one site. Threshold friction velocities for nil, moderate
    and high disturbance were 0.62, 0.54 and 0.25 m/s on loam and 0.30, 0.24 and 0.18
    m/s on sand. The Results define onset at a sediment flux of 0.1 g per metre per
    second and the table footnote gives 0.01. These are the published velocity estimates.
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
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured effects of experimental crust disturbance on flux
    and erosion thresholds at the two Australian field sites.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the number of randomized plots and the site associated with each texture.
  - Verify Table I cover and flux values and the observed velocity column in Table
    II.
  - Disclose the threshold criterion discrepancy and preserve all four earlier graphs.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- The two sites differ in substrate and other field conditions. One site per texture
  limits inference about texture.
- Flux at 65 km/h is an estimate from response curves at the equivalent wind speed
  10 m above ground.
- The Results and the Table II footnote report different sediment flux criteria for
  erosion onset.
- Mechanical treatments simulated stock disturbance. Actual livestock and field wind
  erosion rates were not measured in this trial.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T225848Z-moab-soil-biocrust-and-wind-erosion
  relationship: follows_up
```
