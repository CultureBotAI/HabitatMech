# Water level, water content and temperature during drying of western Arabian dune sand

- Review: 20261218T162459Z-western-arabian-dune-sand-water-and-temperature-profiles
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:23:26.578700Z
- Finished UTC: 2026-12-18T16:24:59.439055Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After saturation, the water level stabilized at about 0.97 m below the surface. Water content declined more at 40 cm than at 100 cm, and daily temperature fluctuations were larger near the surface.

## Scope And Provenance

Water level, volumetric moisture and temperature of excavated dune sand during wetting and subsequent field exposure.

Selection: Mughal and colleagues excavated and mixed sand from one desert dune in southwestern Saudi Arabia and monitored it in one buried, non-weighing lysimeter under summer field conditions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5c9bf83c4d27e2fc173d6eb07c90717c18303c36.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005800 | data/habitats/terrestrial/desert_sand.yaml | generated | desert sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005800 | The native validation passed. |
| overlay | passed | True | ENVO:00005800 | The native validation passed. |
| strict | passed | True | ENVO:00005800 | The native validation passed. |

## Scientific And Domain Assessments

### Water level, water content and temperature during drying of western Arabian dune sand

evidence: supported. Targets: ENVO:00005800.

In summer 2012 the investigators monitored one buried, non-weighing lysimeter filled with excavated and mixed sand from a desert dune in southwestern Saudi Arabia. They wetted the bare sand from below and followed it under natural conditions. The nearby weather station recorded no rainfall. The 14 water-content and temperature sensors between 3 and 100 cm measured positions in this one column. Repeated wetting caused seven early fluctuations in the water level recorded by pressure transducers. During subsequent drying the level fell to about 0.85 m below the surface near the end of July and stabilized at about 0.97 m. The authors interpret the final level, reached after about 56 days, as the depth at which evaporation ceased to draw down the water table in this column. Figure 5 depicts water level and includes a gap in August. Evaporation flux was estimated separately. After wetting, the volumetric water content at 40, 45 and 100 cm was approximately 0.33–0.35 m³/m³. At the last plotted visit the sensor readings were approximately 0.17, 0.24 and 0.34 m³/m³ at the respective depths (Figure 6C). The 40-cm trace began falling before the 45-cm trace. Values are readings of the measured curves in a single sand column. The paper reports no uncertainty or between-depth test for these endpoints. Wetting cooled the initially hot sand. During the subsequent field exposure, the authors report mean diurnal temperature fluctuations of 10–20 °C in the upper 10 cm and 3–7 °C at 12–35 cm. Figure 7C shows temperatures close to 35–37 °C at 100 cm after the initial cooling. These measurements describe one depth profile through time.

## Findings

### F1: Desert sand lacks measured subsurface water and thermal responses to a wetting and drying episode

minor / open / confirmed; issue key: western-arabian-dune-sand-water-and-temperature-profiles.

The prior nitrogen and wind-transport graphs describe other responses. The lysimeter experiment measured water level, depth-specific water content and temperature through the same drying period.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured water level, moisture and temperature of the dune sand with their respective times and depth scales.

- Bind the excavated source sand and field exposure to the original study.
- Read the water and temperature observations independently of estimated evaporation.
- Preserve the two earlier graphs and check the number of independent field columns.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert_sand.yaml; Native ENVO desert-sand owner, GOLD/PREGO attestations and two earlier study graphs | supports | Mughal and colleagues excavated and mixed sand from one desert dune in southwestern Saudi Arabia and monitored it in one buried, non-weighing lysimeter under summer field conditions. |
| E2 | https://doi.org/10.3390/w7126669; Sections 2.1 and 2.5, pp. 6969–6972, source dune, single field installation and monitored depths | supports | In summer 2012 the investigators monitored one buried, non-weighing lysimeter filled with excavated and mixed sand from a desert dune in southwestern Saudi Arabia. They wetted the bare sand from below and followed it under natural conditions. The nearby weather station recorded no rainfall. The 14 water-content and temperature sensors between 3 and 100 cm measured positions in this one column. |
| E3 | https://doi.org/10.3390/w7126669; Section 3.2, Fig. 5, p. 6974, measured water level relative to the sand surface, and abstract p. 6967 for duration | supports | Repeated wetting caused seven early fluctuations in the water level recorded by pressure transducers. During subsequent drying the level fell to about 0.85 m below the surface near the end of July and stabilized at about 0.97 m. The authors interpret the final level, reached after about 56 days, as the depth at which evaporation ceased to draw down the water table in this column. Figure 5 depicts water level and includes a gap in August. Evaporation flux was estimated separately. |
| E4 | https://doi.org/10.3390/w7126669; Section 3.3 and Fig. 6C, pp. 6974–6975, sensor-derived volumetric water-content curves at 40, 45 and 100 cm | supports | After wetting, the volumetric water content at 40, 45 and 100 cm was approximately 0.33–0.35 m³/m³. At the last plotted visit the sensor readings were approximately 0.17, 0.24 and 0.34 m³/m³ at the respective depths (Figure 6C). The 40-cm trace began falling before the 45-cm trace. Values are readings of the measured curves in a single sand column. The paper reports no uncertainty or between-depth test for these endpoints. |
| E5 | https://doi.org/10.3390/w7126669; Section 3.4 and Fig. 7A–C, pp. 6975–6976, measured sand temperatures | supports | Wetting cooled the initially hot sand. During the subsequent field exposure, the authors report mean diurnal temperature fluctuations of 10–20 °C in the upper 10 cm and 3–7 °C at 12–35 cm. Figure 7C shows temperatures close to 35–37 °C at 100 cm after the initial cooling. These measurements describe one depth profile through time. |

## Limits And Additional Notes

- The study used one container of repacked dune sand. Time points and sensor depths are repeated measurements within that container. It provides a field exposure in the excavated material, with no independently replicated lysimeters.
- Section 2.1 reports July 18–September 14, 2012. Figures 5–7 show the initial wetting traces before the July 15 tick. Use relative stages and the reported duration for comparisons.
- The estimated extinction depth is an interpretation of water-level stabilization. Sections 3.5–4 calculate potential evaporation and simulate water movement in HYDRUS. The pressure and moisture readings alone do not establish a vapor flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T162459Z-western-arabian-dune-sand-water-and-temperature-profiles
kind: record
repository: CultureBotAI/HabitatMech
title: Water level, water content and temperature during drying of western Arabian
  dune sand
started_at: '2026-12-18T16:23:26.578700Z'
finished_at: '2026-12-18T16:24:59.439055Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the publisher PDF and inspected Figures 5, 6 and 7. A second
    reader checked the water-level interpretation, field design and measured temperature
    ranges.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After saturation, the water level stabilized at about 0.97 m below the surface.
  Water content declined more at 40 cm than at 100 cm, and daily temperature fluctuations
  were larger near the surface.
source:
  git_revision: 5c9bf83c4d27e2fc173d6eb07c90717c18303c36
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert_sand.yaml
    sha256: 3c06cf4d7632474f22e5f0734ddccf336d1b5de9d9f9ed65a1c231de24a64d59
    role: target
  - path: reviews/structured/20261216T154124Z-tazhong-desert-sand-field-campaigns/review.yaml
    sha256: c62784037a70f2278c5e831db2e14a2a35bf979d4b27e9467205c58812dfdf10
    role: context
targets:
- target_id: ENVO:00005800
  label: desert sand
  path: data/habitats/terrestrial/desert_sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
scope:
  description: Water level, volumetric moisture and temperature of excavated dune
    sand during wetting and subsequent field exposure.
  selection: Mughal and colleagues excavated and mixed sand from one desert dune in
    southwestern Saudi Arabia and monitored it in one buried, non-weighing lysimeter
    under summer field conditions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005800
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert_sand.yaml
  locator: Native ENVO desert-sand owner, GOLD/PREGO attestations and two earlier
    study graphs
  summary: Mughal and colleagues excavated and mixed sand from one desert dune in
    southwestern Saudi Arabia and monitored it in one buried, non-weighing lysimeter
    under summer field conditions.
  snapshot_sha256: 3c06cf4d7632474f22e5f0734ddccf336d1b5de9d9f9ed65a1c231de24a64d59
  accessed_at: '2026-12-18T16:24:59.439055Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w7126669
  locator: Sections 2.1 and 2.5, pp. 6969–6972, source dune, single field installation
    and monitored depths
  summary: In summer 2012 the investigators monitored one buried, non-weighing lysimeter
    filled with excavated and mixed sand from a desert dune in southwestern Saudi
    Arabia. They wetted the bare sand from below and followed it under natural conditions.
    The nearby weather station recorded no rainfall. The 14 water-content and temperature
    sensors between 3 and 100 cm measured positions in this one column.
  snapshot_sha256: a9a499be6b15344ab6b53170e141df7c6c7268320dab1b8a7301856135d8eb58
  accessed_at: '2026-12-18T16:24:59.439055Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/w7126669
  locator: Section 3.2, Fig. 5, p. 6974, measured water level relative to the sand
    surface, and abstract p. 6967 for duration
  summary: Repeated wetting caused seven early fluctuations in the water level recorded
    by pressure transducers. During subsequent drying the level fell to about 0.85
    m below the surface near the end of July and stabilized at about 0.97 m. The authors
    interpret the final level, reached after about 56 days, as the depth at which
    evaporation ceased to draw down the water table in this column. Figure 5 depicts
    water level and includes a gap in August. Evaporation flux was estimated separately.
  snapshot_sha256: a9a499be6b15344ab6b53170e141df7c6c7268320dab1b8a7301856135d8eb58
  accessed_at: '2026-12-18T16:24:59.439055Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/w7126669
  locator: Section 3.3 and Fig. 6C, pp. 6974–6975, sensor-derived volumetric water-content
    curves at 40, 45 and 100 cm
  summary: After wetting, the volumetric water content at 40, 45 and 100 cm was approximately
    0.33–0.35 m³/m³. At the last plotted visit the sensor readings were approximately
    0.17, 0.24 and 0.34 m³/m³ at the respective depths (Figure 6C). The 40-cm trace
    began falling before the 45-cm trace. Values are readings of the measured curves
    in a single sand column. The paper reports no uncertainty or between-depth test
    for these endpoints.
  snapshot_sha256: a9a499be6b15344ab6b53170e141df7c6c7268320dab1b8a7301856135d8eb58
  accessed_at: '2026-12-18T16:24:59.439055Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/w7126669
  locator: Section 3.4 and Fig. 7A–C, pp. 6975–6976, measured sand temperatures
  summary: Wetting cooled the initially hot sand. During the subsequent field exposure,
    the authors report mean diurnal temperature fluctuations of 10–20 °C in the upper
    10 cm and 3–7 °C at 12–35 cm. Figure 7C shows temperatures close to 35–37 °C at
    100 cm after the initial cooling. These measurements describe one depth profile
    through time.
  snapshot_sha256: a9a499be6b15344ab6b53170e141df7c6c7268320dab1b8a7301856135d8eb58
  accessed_at: '2026-12-18T16:24:59.439055Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert_sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/western-arabian-dune-sand-water-and-temperature-profiles/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/western-arabian-dune-sand-water-and-temperature-profiles/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/western-arabian-dune-sand-water-and-temperature-profiles/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water level, water content and temperature during drying of western Arabian
    dune sand
  outcome: supported
  summary: In summer 2012 the investigators monitored one buried, non-weighing lysimeter
    filled with excavated and mixed sand from a desert dune in southwestern Saudi
    Arabia. They wetted the bare sand from below and followed it under natural conditions.
    The nearby weather station recorded no rainfall. The 14 water-content and temperature
    sensors between 3 and 100 cm measured positions in this one column. Repeated wetting
    caused seven early fluctuations in the water level recorded by pressure transducers.
    During subsequent drying the level fell to about 0.85 m below the surface near
    the end of July and stabilized at about 0.97 m. The authors interpret the final
    level, reached after about 56 days, as the depth at which evaporation ceased to
    draw down the water table in this column. Figure 5 depicts water level and includes
    a gap in August. Evaporation flux was estimated separately. After wetting, the
    volumetric water content at 40, 45 and 100 cm was approximately 0.33–0.35 m³/m³.
    At the last plotted visit the sensor readings were approximately 0.17, 0.24 and
    0.34 m³/m³ at the respective depths (Figure 6C). The 40-cm trace began falling
    before the 45-cm trace. Values are readings of the measured curves in a single
    sand column. The paper reports no uncertainty or between-depth test for these
    endpoints. Wetting cooled the initially hot sand. During the subsequent field
    exposure, the authors report mean diurnal temperature fluctuations of 10–20 °C
    in the upper 10 cm and 3–7 °C at 12–35 cm. Figure 7C shows temperatures close
    to 35–37 °C at 100 cm after the initial cooling. These measurements describe one
    depth profile through time.
  target_ids:
  - ENVO:00005800
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: western-arabian-dune-sand-water-and-temperature-profiles
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Desert sand lacks measured subsurface water and thermal responses to a wetting
    and drying episode
  description: The prior nitrogen and wind-transport graphs describe other responses.
    The lysimeter experiment measured water level, depth-specific water content and
    temperature through the same drying period.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005800
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured water level, moisture and temperature of the dune
    sand with their respective times and depth scales.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind the excavated source sand and field exposure to the original study.
  - Read the water and temperature observations independently of estimated evaporation.
  - Preserve the two earlier graphs and check the number of independent field columns.
  target_ids:
  - ENVO:00005800
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Authoritative study graph
limitations:
- The study used one container of repacked dune sand. Time points and sensor depths
  are repeated measurements within that container. It provides a field exposure in
  the excavated material, with no independently replicated lysimeters.
- Section 2.1 reports July 18–September 14, 2012. Figures 5–7 show the initial wetting
  traces before the July 15 tick. Use relative stages and the reported duration for
  comparisons.
- The estimated extinction depth is an interpretation of water-level stabilization.
  Sections 3.5–4 calculate potential evaporation and simulate water movement in HYDRUS.
  The pressure and moisture readings alone do not establish a vapor flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T154124Z-tazhong-desert-sand-field-campaigns
  relationship: The Tazhong study describes wind-driven sand transport. The Saudi
    field installation measures the response of excavated dune sand to wetting and
    drying.
```
