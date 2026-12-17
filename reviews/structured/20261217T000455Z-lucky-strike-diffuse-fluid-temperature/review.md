# Temperature of diffuse hydrothermal fluid in two Montsegur cracks at Lucky Strike

- Review: 20261217T000455Z-lucky-strike-diffuse-fluid-temperature
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:03:16.397724Z
- Finished UTC: 2026-12-17T00:04:55.468565Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Temperatures recorded inside two diffuse-discharge cracks at Montsegur differed in their mean and temporal variability in 2009–2010. The two crack records also differed in how closely they tracked tidal pressure and current at the principal lunar semidiurnal frequency.

## Scope And Provenance

At Montsegur in the Lucky Strike vent field, both probes measured shimmering diffuse hydrothermal fluid inside seafloor cracks. This independent physical example fits the fluid described by the native definition. GOLD 4030 retains its 99 organism assertions.

Selection: At Montsegur in the Lucky Strike vent field, both probes measured shimmering diffuse hydrothermal fluid inside seafloor cracks. This independent physical example fits the fluid described by the native definition. GOLD 4030 retains its 99 organism assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5c80d6475a | data/habitats/aquatic/diffuse_flow.yaml | generated | diffuse-flow hydrothermal vent fluid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5c80d6475a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5c80d6475a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5c80d6475a | The native validation passed. |

## Scientific And Domain Assessments

### Temperature variability and tidal coherence of diffuse crack discharge

evidence: supported. Targets: habitatmech:GOLD.5c80d6475a.

For two Montsegur cracks monitored from September 2009 to October 2010 at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD 2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each probe tip was inside a crack discharging shimmering water; the readings belong to two locations at one mound. During 27 December 2009 through 5 January 2010, the 959 temperature readings from the probe in crack C01 ranged from 67.18 to 67.91 °C. These are the limits of the archived observations in the ten-day window plotted in Fig. 9a. The sensor precision was ±0.22 °C. At the principal lunar semidiurnal frequency (M₂), the coherence of crack-fluid temperature with concurrent bottom pressure was approximately 0.32 for C01 and 0.57 for C02. These are dimensionless estimates read from Fig. 11b for the 2009–2010 deployment. At the same M₂ frequency, the coherence of crack-fluid temperature with concurrent near-bottom current was approximately 0.12 for C01 and 0.62 for C02 (Fig. 11b, 2009–2010). One current meter recorded 14 m above the seafloor, about 60 m east of Tour Eiffel that year.

## Findings

### F1: The fluid record lacks a measured thermal comparison between identified diffuse-discharge cracks

minor / open / confirmed; issue key: lucky-strike-diffuse-fluid-temperature.

For two Montsegur cracks monitored from September 2009 to October 2010 at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD 2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each probe tip was inside a crack discharging shimmering water; the readings belong to two locations at one mound. During 27 December 2009 through 5 January 2010, the 959 temperature readings from the probe in crack C01 ranged from 67.18 to 67.91 °C. These are the limits of the archived observations in the ten-day window plotted in Fig. 9a. The sensor precision was ±0.22 °C. At the principal lunar semidiurnal frequency (M₂), the coherence of crack-fluid temperature with concurrent bottom pressure was approximately 0.32 for C01 and 0.57 for C02. These are dimensionless estimates read from Fig. 11b for the 2009–2010 deployment. At the same M₂ frequency, the coherence of crack-fluid temperature with concurrent near-bottom current was approximately 0.12 for C01 and 0.62 for C02 (Fig. 11b, 2009–2010). One current meter recorded 14 m above the seafloor, about 60 m east of Tour Eiffel that year.

## Recommended Actions And Acceptance Checks

### ACT1

Append the two Montsegur crack temperature records and their observed semidiurnal coherence with pressure and current.

- Confirm each instrument tip was in a discharging crack and match its serial number to Table 2 and the PANGAEA child dataset.
- Recompute the ten-day C01 range from readings inside deployment.
- Check the 2009 pressure and current symbols and their two crack labels on the original Figure 11b. Preserve prior graph, history and the source-scope finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/diffuse_flow.yaml; Native identity and source attestation | supports | At Montsegur in the Lucky Strike vent field, both probes measured shimmering diffuse hydrothermal fluid inside seafloor cracks. This independent physical example fits the fluid described by the native definition. GOLD 4030 retains its 99 organism assertions. |
| E2 | https://doi.org/10.1002/2013JB010478; Table 2, Montsegur C01/C02; §§3.1–3.4 and Fig. 2. In-crack instruments and screened pre-recovery records. | supports | For two Montsegur cracks monitored from September 2009 to October 2010 at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD 2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each probe tip was inside a crack discharging shimmering water; the readings belong to two locations at one mound. |
| E3 | https://doi.org/10.1594/PANGAEA.820388; MS_C01_090907_101004_LW00004, archived 15-minute observations from 2009-12-27 (inclusive) until 2010-01-06 (exclusive). Fig. 9a in the article displays this window. | supports | During 27 December 2009 through 5 January 2010, the 959 temperature readings from the probe in crack C01 ranged from 67.18 to 67.91 °C. These are the limits of the archived observations in the ten-day window plotted in Fig. 9a. The sensor precision was ±0.22 °C. |
| E4 | https://doi.org/10.1002/2013JB010478; Fig. 11b, 2009 panel, black circles at MS 67 °C and MS 30 °C. Table 2 maps the labels to cracks C01 and C02. | supports | At the principal lunar semidiurnal frequency (M₂), the coherence of crack-fluid temperature with concurrent bottom pressure was approximately 0.32 for C01 and 0.57 for C02. These are dimensionless estimates read from Fig. 11b for the 2009–2010 deployment. |
| E5 | https://doi.org/10.1002/2013JB010478; Fig. 11b, 2009 panel, open triangles at MS 67 °C and MS 30 °C. Methods §3.2 and Results §4.3. | supports | At the same M₂ frequency, the coherence of crack-fluid temperature with concurrent near-bottom current was approximately 0.12 for C01 and 0.62 for C02 (Fig. 11b, 2009–2010). One current meter recorded 14 m above the seafloor, about 60 m east of Tour Eiffel that year. |
| E6 | https://doi.org/10.1594/PANGAEA.820389; MS_C02_090907_101004_LW00001, same 10-day internal deployment window. | supports | The 960 recorded C02 temperatures in that interval ranged from 17.772 to 27.998 °C; this independent data-file readback also verifies the C02 sensor identity. |

## Limits And Additional Notes

- Two crack positions in one field were monitored repeatedly. Temporal standard deviations describe fluctuations at individual sensors. The other temperatures collected in chimneys and above microbial mats are separate measurements.
- The authors trimmed intervals when the probes were outside their deployment positions for Table 2. PANGAEA explicitly says the raw files also include shipboard and water-column observations during deployment and retrieval. Only the ten days well inside deployment were recalculated from raw data.
- Current and pressure were measured at separate locations. Spectral coherence has no sign and tests neither causal direction nor the independent effect of each tidal variable. Fluid discharge rate, subsurface pressure and mixing proportions were not measured by the temperature probes.
- The first deployment had a full year of current data. Current logger problems restricted the two later years to about 110 days each for coherence. Just four mat-boundary-layer records had coherence estimates; the first two were more coherent with current than pressure and the later two showed similar or greater coherence with pressure. These contextual near-mat observations are excluded from the crack-fluid comparison.
- The October review left F1 open on whether the GOLD source represents fluid, a discharge region or a vent subtype. The existing graph concerns sulfur oxidation and mineral colonization at other sites. This independent study of temperature at Montsegur does not adjudicate source-wide identity or any earlier biological claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T000455Z-lucky-strike-diffuse-fluid-temperature
kind: record
repository: CultureBotAI/HabitatMech
title: Temperature of diffuse hydrothermal fluid in two Montsegur cracks at Lucky
  Strike
started_at: '2026-12-17T00:03:16.397724Z'
finished_at: '2026-12-17T00:04:55.468565Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full original article and authors’ field data. A second
    curator checked the crack identifications and spectral coherence values against
    the original figure.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Temperatures recorded inside two diffuse-discharge cracks at Montsegur differed
  in their mean and temporal variability in 2009–2010. The two crack records also
  differed in how closely they tracked tidal pressure and current at the principal
  lunar semidiurnal frequency.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/diffuse_flow.yaml
    sha256: fc4731db56210b97af3d7fc5ee142063f4b46b59d223f598914b33b49f2fa84e
    role: target
  - path: reviews/structured/20261012T001731Z-diffuse_flow/review.yaml
    sha256: c1131f3177c5b24e6485a24fdd2d3cfee21fa3294ccf5b58d781ff46bc01ffae
    role: context
targets:
- target_id: habitatmech:GOLD.5c80d6475a
  label: diffuse-flow hydrothermal vent fluid
  path: data/habitats/aquatic/diffuse_flow.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/diffuse_flow.yaml
    role: Authoritative study graph
scope:
  description: At Montsegur in the Lucky Strike vent field, both probes measured shimmering
    diffuse hydrothermal fluid inside seafloor cracks. This independent physical example
    fits the fluid described by the native definition. GOLD 4030 retains its 99 organism
    assertions.
  selection: At Montsegur in the Lucky Strike vent field, both probes measured shimmering
    diffuse hydrothermal fluid inside seafloor cracks. This independent physical example
    fits the fluid described by the native definition. GOLD 4030 retains its 99 organism
    assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5c80d6475a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/diffuse_flow.yaml
  locator: Native identity and source attestation
  summary: At Montsegur in the Lucky Strike vent field, both probes measured shimmering
    diffuse hydrothermal fluid inside seafloor cracks. This independent physical example
    fits the fluid described by the native definition. GOLD 4030 retains its 99 organism
    assertions.
  snapshot_sha256: fc4731db56210b97af3d7fc5ee142063f4b46b59d223f598914b33b49f2fa84e
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/2013JB010478
  locator: Table 2, Montsegur C01/C02; §§3.1–3.4 and Fig. 2. In-crack instruments
    and screened pre-recovery records.
  summary: For two Montsegur cracks monitored from September 2009 to October 2010
    at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD
    2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each
    probe tip was inside a crack discharging shimmering water; the readings belong
    to two locations at one mound.
  snapshot_sha256: 1d9abe6623a5692aff34802cadf0f2df20f9952e3d7db6d5c0ffc0636ea727bb
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.820388
  locator: MS_C01_090907_101004_LW00004, archived 15-minute observations from 2009-12-27
    (inclusive) until 2010-01-06 (exclusive). Fig. 9a in the article displays this
    window.
  summary: During 27 December 2009 through 5 January 2010, the 959 temperature readings
    from the probe in crack C01 ranged from 67.18 to 67.91 °C. These are the limits
    of the archived observations in the ten-day window plotted in Fig. 9a. The sensor
    precision was ±0.22 °C.
  snapshot_sha256: 0de13b36de98d04a71deda2d4beb25e9db37de94537521d705e8b1705e42f91d
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/2013JB010478
  locator: Fig. 11b, 2009 panel, black circles at MS 67 °C and MS 30 °C. Table 2 maps
    the labels to cracks C01 and C02.
  summary: At the principal lunar semidiurnal frequency (M₂), the coherence of crack-fluid
    temperature with concurrent bottom pressure was approximately 0.32 for C01 and
    0.57 for C02. These are dimensionless estimates read from Fig. 11b for the 2009–2010
    deployment.
  snapshot_sha256: 1d9abe6623a5692aff34802cadf0f2df20f9952e3d7db6d5c0ffc0636ea727bb
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/2013JB010478
  locator: Fig. 11b, 2009 panel, open triangles at MS 67 °C and MS 30 °C. Methods
    §3.2 and Results §4.3.
  summary: At the same M₂ frequency, the coherence of crack-fluid temperature with
    concurrent near-bottom current was approximately 0.12 for C01 and 0.62 for C02
    (Fig. 11b, 2009–2010). One current meter recorded 14 m above the seafloor, about
    60 m east of Tour Eiffel that year.
  snapshot_sha256: 1d9abe6623a5692aff34802cadf0f2df20f9952e3d7db6d5c0ffc0636ea727bb
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.820389
  locator: MS_C02_090907_101004_LW00001, same 10-day internal deployment window.
  summary: The 960 recorded C02 temperatures in that interval ranged from 17.772 to
    27.998 °C; this independent data-file readback also verifies the C02 sensor identity.
  snapshot_sha256: b8a1c64a087c9c5dcf0a7da821f004ccd5076f96b0aee3f9e023c12cc5fac435
  accessed_at: '2026-12-17T00:04:55.468565Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/diffuse_flow.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5c80d6475a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lucky-strike-diffuse-fluid-temperature/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5c80d6475a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lucky-strike-diffuse-fluid-temperature/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lucky-strike-diffuse-fluid-temperature/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5c80d6475a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Temperature variability and tidal coherence of diffuse crack discharge
  outcome: supported
  summary: For two Montsegur cracks monitored from September 2009 to October 2010
    at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD
    2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each
    probe tip was inside a crack discharging shimmering water; the readings belong
    to two locations at one mound. During 27 December 2009 through 5 January 2010,
    the 959 temperature readings from the probe in crack C01 ranged from 67.18 to
    67.91 °C. These are the limits of the archived observations in the ten-day window
    plotted in Fig. 9a. The sensor precision was ±0.22 °C. At the principal lunar
    semidiurnal frequency (M₂), the coherence of crack-fluid temperature with concurrent
    bottom pressure was approximately 0.32 for C01 and 0.57 for C02. These are dimensionless
    estimates read from Fig. 11b for the 2009–2010 deployment. At the same M₂ frequency,
    the coherence of crack-fluid temperature with concurrent near-bottom current was
    approximately 0.12 for C01 and 0.62 for C02 (Fig. 11b, 2009–2010). One current
    meter recorded 14 m above the seafloor, about 60 m east of Tour Eiffel that year.
  target_ids:
  - habitatmech:GOLD.5c80d6475a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: lucky-strike-diffuse-fluid-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The fluid record lacks a measured thermal comparison between identified diffuse-discharge
    cracks
  description: For two Montsegur cracks monitored from September 2009 to October 2010
    at about 1,701 m depth, mean fluid temperature was 67.04 °C at C01 (temporal SD
    2.71 °C, 390.8 days) and 29.23 °C at C02 (temporal SD 14.40 °C, 391.3 days). Each
    probe tip was inside a crack discharging shimmering water; the readings belong
    to two locations at one mound. During 27 December 2009 through 5 January 2010,
    the 959 temperature readings from the probe in crack C01 ranged from 67.18 to
    67.91 °C. These are the limits of the archived observations in the ten-day window
    plotted in Fig. 9a. The sensor precision was ±0.22 °C. At the principal lunar
    semidiurnal frequency (M₂), the coherence of crack-fluid temperature with concurrent
    bottom pressure was approximately 0.32 for C01 and 0.57 for C02. These are dimensionless
    estimates read from Fig. 11b for the 2009–2010 deployment. At the same M₂ frequency,
    the coherence of crack-fluid temperature with concurrent near-bottom current was
    approximately 0.12 for C01 and 0.62 for C02 (Fig. 11b, 2009–2010). One current
    meter recorded 14 m above the seafloor, about 60 m east of Tour Eiffel that year.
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
  - habitatmech:GOLD.5c80d6475a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/diffuse_flow.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the two Montsegur crack temperature records and their observed
    semidiurnal coherence with pressure and current.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm each instrument tip was in a discharging crack and match its serial number
    to Table 2 and the PANGAEA child dataset.
  - Recompute the ten-day C01 range from readings inside deployment.
  - Check the 2009 pressure and current symbols and their two crack labels on the
    original Figure 11b. Preserve prior graph, history and the source-scope finding.
  target_ids:
  - habitatmech:GOLD.5c80d6475a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/diffuse_flow.yaml
    role: Authoritative study graph
limitations:
- Two crack positions in one field were monitored repeatedly. Temporal standard deviations
  describe fluctuations at individual sensors. The other temperatures collected in
  chimneys and above microbial mats are separate measurements.
- The authors trimmed intervals when the probes were outside their deployment positions
  for Table 2. PANGAEA explicitly says the raw files also include shipboard and water-column
  observations during deployment and retrieval. Only the ten days well inside deployment
  were recalculated from raw data.
- Current and pressure were measured at separate locations. Spectral coherence has
  no sign and tests neither causal direction nor the independent effect of each tidal
  variable. Fluid discharge rate, subsurface pressure and mixing proportions were
  not measured by the temperature probes.
- The first deployment had a full year of current data. Current logger problems restricted
  the two later years to about 110 days each for coherence. Just four mat-boundary-layer
  records had coherence estimates; the first two were more coherent with current than
  pressure and the later two showed similar or greater coherence with pressure. These
  contextual near-mat observations are excluded from the crack-fluid comparison.
- The October review left F1 open on whether the GOLD source represents fluid, a discharge
  region or a vent subtype. The existing graph concerns sulfur oxidation and mineral
  colonization at other sites. This independent study of temperature at Montsegur
  does not adjudicate source-wide identity or any earlier biological claim.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T001731Z-diffuse_flow
  relationship: The October review left F1 open on whether the GOLD source represents
    fluid, a discharge region or a vent subtype. The existing graph concerns sulfur
    oxidation and mineral colonization at other sites. This independent study of temperature
    at Montsegur does not adjudicate source-wide identity or any earlier biological
    claim.
```
