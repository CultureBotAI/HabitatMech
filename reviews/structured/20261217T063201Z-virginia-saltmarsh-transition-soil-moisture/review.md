# Soil moisture across the Phillips Creek marsh–forest transition

- Review: 20261217T063201Z-virginia-saltmarsh-transition-soil-moisture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:29:58.692281Z
- Finished UTC: 2026-12-17T06:32:01.290192Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Along one summer transect at Phillips Creek, average moisture in the top 30 cm stayed near 40% over the lower elevations and declined to about 15% toward the upland fringe. Variability increased with elevation, and low-tide groundwater stood lower in the upland well.

## Scope And Provenance

The upper 30 cm of soil and low-tide wells on a Virginia marsh–forest transect in summer 1999.

Selection: The field transect crossed the vegetated high-marsh edge, the marsh–upland transition and the forest fringe. The end points provide context for the intervening transition soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4710d62c0cca02bedfcdbdd799b3f5beb653a58f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0bf8cdd127 | The native validation passed. |

## Scientific And Domain Assessments

### Near-surface soil moisture and water-table elevation at the Phillips Creek marsh–forest boundary

evidence: supported. Targets: habitatmech:GOLD.0bf8cdd127.

At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect from high marsh across the marsh–forest transition to the upland fringe. Sixteen probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from July 14 to August 13, 1999. Mean upper-soil water content stayed near 40% between elevations of 0.85 and 1.20 m above mean sea level. On the higher portion from 1.20 to 1.48 m, mean content fell from about 40% to 15% (linear fit R² = 0.89). Across the same transect, the coefficient of variation of upper-soil water content increased with surface elevation (exponential fit R² = 0.57). Individual probe locations remained sensitive to soil texture and local surface depressions. Daily low-tide measurements over the summer observation period placed the mean water table at 0.79 m above mean sea level at the transition well and 0.46 m at the upland well. These are water-surface elevations relative to the same datum.

## Findings

### F1: Summer soil water content declined across the higher part of the Phillips Creek marsh–forest transect

minor / open / confirmed; issue key: virginia-saltmarsh-transition-soil-moisture.

At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect from high marsh across the marsh–forest transition to the upland fringe. Sixteen probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from July 14 to August 13, 1999. Mean upper-soil water content stayed near 40% between elevations of 0.85 and 1.20 m above mean sea level. On the higher portion from 1.20 to 1.48 m, mean content fell from about 40% to 15% (linear fit R² = 0.89). Across the same transect, the coefficient of variation of upper-soil water content increased with surface elevation (exponential fit R² = 0.57). Individual probe locations remained sensitive to soil texture and local surface depressions. Daily low-tide measurements over the summer observation period placed the mean water table at 0.79 m above mean sea level at the transition well and 0.46 m at the upland well. These are water-surface elevations relative to the same datum.

## Recommended Actions And Acceptance Checks

### ACT1

Record the shallow soil-moisture profile and low-tide water-table observations with their elevation intervals and field design.

- Distinguish the constant lower-elevation mean from the decreasing higher-elevation mean.
- Identify the moisture depth, summer observation period and vertical reference used for both well measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/salt_marsh.yaml; Native identity and source attestation | supports | The field transect crossed the vegetated high-marsh edge, the marsh–upland transition and the forest fringe. The end points provide context for the intervening transition soil. |
| E2 | https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf; Chapter 2, sections 2.2.2.1–2 and Figure 2.3, transect and moisture measurements | supports | At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect from high marsh across the marsh–forest transition to the upland fringe. Sixteen probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from July 14 to August 13, 1999. |
| E3 | https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf; Chapter 2, section 2.3.3.2 and Figure 2.10a, two surface-elevation intervals | supports | Mean upper-soil water content stayed near 40% between elevations of 0.85 and 1.20 m above mean sea level. On the higher portion from 1.20 to 1.48 m, mean content fell from about 40% to 15% (linear fit R² = 0.89). |
| E4 | https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf; Chapter 2, section 2.3.3.2 and Figure 2.10b, moisture variability | supports | Across the same transect, the coefficient of variation of upper-soil water content increased with surface elevation (exponential fit R² = 0.57). Individual probe locations remained sensitive to soil texture and local surface depressions. |
| E5 | https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf; Chapter 2, sections 2.2.2.4 and 2.3.2 and Figure 2.8, transition and upland wells | supports | Daily low-tide measurements over the summer observation period placed the mean water table at 0.79 m above mean sea level at the transition well and 0.46 m at the upland well. These are water-surface elevations relative to the same datum. |

## Limits And Additional Notes

- The measurements cover one summer transect. Its position, vegetation, texture and ground elevation covary.
- The reported coefficients describe fitted associations. The measured well elevations use mean sea level as their reference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T063201Z-virginia-saltmarsh-transition-soil-moisture
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture across the Phillips Creek marsh–forest transition
started_at: '2026-12-17T06:29:58.692281Z'
finished_at: '2026-12-17T06:32:01.290192Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the 2001 thesis field methods and results in Chapter 2.
    Checked probe spacing and depth, dates, the two distinct elevation intervals and
    fits in Figure 2.10, and the low-tide well comparison in Figure 2.8.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Along one summer transect at Phillips Creek, average moisture in the top
  30 cm stayed near 40% over the lower elevations and declined to about 15% toward
  the upland fringe. Variability increased with elevation, and low-tide groundwater
  stood lower in the upland well.
source:
  git_revision: 4710d62c0cca02bedfcdbdd799b3f5beb653a58f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: ff0bb836e299ff232cc13fedab2bf9d68378436732f34a6f8c0811ea820bbebf
    role: target
  - path: reviews/structured/20261217T003238Z-porter-blohm-marsh-upland-soil-salinity/review.yaml
    sha256: ec8e8afc10eb4ae685652770f019cc7a30bc1742d37bdb9de3e3fca5344b77db
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  label: wetland-upland transition salt marsh soil
  path: data/habitats/terrestrial/salt_marsh.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
scope:
  description: The upper 30 cm of soil and low-tide wells on a Virginia marsh–forest
    transect in summer 1999.
  selection: The field transect crossed the vegetated high-marsh edge, the marsh–upland
    transition and the forest fringe. The end points provide context for the intervening
    transition soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/salt_marsh.yaml
  locator: Native identity and source attestation
  summary: The field transect crossed the vegetated high-marsh edge, the marsh–upland
    transition and the forest fringe. The end points provide context for the intervening
    transition soil.
  snapshot_sha256: ff0bb836e299ff232cc13fedab2bf9d68378436732f34a6f8c0811ea820bbebf
  accessed_at: '2026-12-17T06:32:01.290192Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf
  locator: Chapter 2, sections 2.2.2.1–2 and Figure 2.3, transect and moisture measurements
  summary: At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect
    from high marsh across the marsh–forest transition to the upland fringe. Sixteen
    probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from
    July 14 to August 13, 1999.
  snapshot_sha256: 8c5754e3a914a061412f7ddfaaf5cff9fa9e8ba83da9e4cca4ce62868ef15464
  accessed_at: '2026-12-17T06:32:01.290192Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf
  locator: Chapter 2, section 2.3.3.2 and Figure 2.10a, two surface-elevation intervals
  summary: Mean upper-soil water content stayed near 40% between elevations of 0.85
    and 1.20 m above mean sea level. On the higher portion from 1.20 to 1.48 m, mean
    content fell from about 40% to 15% (linear fit R² = 0.89).
  snapshot_sha256: 8c5754e3a914a061412f7ddfaaf5cff9fa9e8ba83da9e4cca4ce62868ef15464
  accessed_at: '2026-12-17T06:32:01.290192Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf
  locator: Chapter 2, section 2.3.3.2 and Figure 2.10b, moisture variability
  summary: Across the same transect, the coefficient of variation of upper-soil water
    content increased with surface elevation (exponential fit R² = 0.57). Individual
    probe locations remained sensitive to soil texture and local surface depressions.
  snapshot_sha256: 8c5754e3a914a061412f7ddfaaf5cff9fa9e8ba83da9e4cca4ce62868ef15464
  accessed_at: '2026-12-17T06:32:01.290192Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.vcrlter.virginia.edu/thesis/Dusterhoff2001.pdf
  locator: Chapter 2, sections 2.2.2.4 and 2.3.2 and Figure 2.8, transition and upland
    wells
  summary: Daily low-tide measurements over the summer observation period placed the
    mean water table at 0.79 m above mean sea level at the transition well and 0.46
    m at the upland well. These are water-surface elevations relative to the same
    datum.
  snapshot_sha256: 8c5754e3a914a061412f7ddfaaf5cff9fa9e8ba83da9e4cca4ce62868ef15464
  accessed_at: '2026-12-17T06:32:01.290192Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/salt_marsh.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/virginia-saltmarsh-transition-soil-moisture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/virginia-saltmarsh-transition-soil-moisture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/virginia-saltmarsh-transition-soil-moisture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Near-surface soil moisture and water-table elevation at the Phillips Creek
    marsh–forest boundary
  outcome: supported
  summary: At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect
    from high marsh across the marsh–forest transition to the upland fringe. Sixteen
    probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from
    July 14 to August 13, 1999. Mean upper-soil water content stayed near 40% between
    elevations of 0.85 and 1.20 m above mean sea level. On the higher portion from
    1.20 to 1.48 m, mean content fell from about 40% to 15% (linear fit R² = 0.89).
    Across the same transect, the coefficient of variation of upper-soil water content
    increased with surface elevation (exponential fit R² = 0.57). Individual probe
    locations remained sensitive to soil texture and local surface depressions. Daily
    low-tide measurements over the summer observation period placed the mean water
    table at 0.79 m above mean sea level at the transition well and 0.46 m at the
    upland well. These are water-surface elevations relative to the same datum.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: virginia-saltmarsh-transition-soil-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Summer soil water content declined across the higher part of the Phillips
    Creek marsh–forest transect
  description: At Phillips Creek marsh in Virginia, Dusterhoff monitored a 16 m transect
    from high marsh across the marsh–forest transition to the upland fringe. Sixteen
    probes at 1 m spacing recorded volumetric moisture in the upper 30 cm hourly from
    July 14 to August 13, 1999. Mean upper-soil water content stayed near 40% between
    elevations of 0.85 and 1.20 m above mean sea level. On the higher portion from
    1.20 to 1.48 m, mean content fell from about 40% to 15% (linear fit R² = 0.89).
    Across the same transect, the coefficient of variation of upper-soil water content
    increased with surface elevation (exponential fit R² = 0.57). Individual probe
    locations remained sensitive to soil texture and local surface depressions. Daily
    low-tide measurements over the summer observation period placed the mean water
    table at 0.79 m above mean sea level at the transition well and 0.46 m at the
    upland well. These are water-surface elevations relative to the same datum.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the shallow soil-moisture profile and low-tide water-table observations
    with their elevation intervals and field design.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish the constant lower-elevation mean from the decreasing higher-elevation
    mean.
  - Identify the moisture depth, summer observation period and vertical reference
    used for both well measurements.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative study graph
limitations:
- The measurements cover one summer transect. Its position, vegetation, texture and
  ground elevation covary.
- The reported coefficients describe fitted associations. The measured well elevations
  use mean sea level as their reference.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T003238Z-porter-blohm-marsh-upland-soil-salinity
  relationship: The Porter–Blohm graph records a salinity manipulation and plant-cover
    measurements. This separate field transect measures shallow soil water content
    and low-tide water-table elevation.
```
