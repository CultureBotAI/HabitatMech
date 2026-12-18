# Water-table variation and peat surface movement in North Selangor swamp forests

- Review: 20261218T231616Z-north-selangor-forested-peat-water-table-and-surface-motion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T23:14:33.851358Z
- Finished UTC: 2026-12-18T23:16:16.099149Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The surface of shallow peat in degraded forest rose and fell with the water table. The field study also measured net subsidence and seasonal surface oscillations in degraded and recovering forests.

## Scope And Provenance

Peat soil at six forest sites and automated measurements at one degraded forest site.

Selection: The native habitat is peat soil in a forested peatland. Both Malaysian forest classes retained tree cover. The field study provides independent examples of this material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 818edf22f9c16ab4a14a12a8b96434b633af0e3c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35031d7053 | data/habitats/terrestrial/forest.yaml | generated | forested peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |

## Scientific And Domain Assessments

### Field water levels and vertical motion of forested peat soil

evidence: supported. Targets: habitatmech:GOLD.35031d7053.

Ledger and colleagues monitored peat soil at three degraded and three recovering forest sites in North Selangor, Malaysia. Both forest classes had been selectively logged. Ditches and canals had been blocked at recovering sites. Manual measurements spanned July 2018 to January 2020. The median site-mean water level was 42 cm below the peat surface in degraded forest and 5 cm above it in recovering forest. Median water-table ranges were 67 and 26 cm, respectively. These summaries describe three sites per forest class. Median rates of surface change were −0.5 cm per year in degraded forest and −0.6 cm per year in recovering forest. The interquartile ranges were 1.4 and 7.4 cm per year. Both signed medians indicate subsidence. Pairwise testing did not distinguish the two forest classes. After detrending the manual pole measurements, the authors took the maximum minus the minimum across three seasonal cycles. Median amplitudes were 1.1 cm in degraded forest and 2.8 cm in recovering forest, with interquartile ranges of 1.0 and 1.4 cm. At the one degraded forest site with a working camera, peat surface elevation increased with water level (R² = 0.74, P &lt; 0.001). The camera recorded 2.7 cm of oscillation. The recovering forest lacked a usable camera record. The regression uses repeated observations at one site. At the automated degraded forest site, water rose from underlying marine clay into the peat at about 34 cm depth. The authors identified surface uplift after a lag of about four days. Surface movement could include volume changes in the underlying clay.

## Findings

### F1: A field time series connects water levels to measured movement of forested peat

minor / open / confirmed; issue key: north-selangor-forested-peat-water-table-and-surface-motion.

Ledger and colleagues monitored peat soil at three degraded and three recovering forest sites in North Selangor, Malaysia. Both forest classes had been selectively logged. Ditches and canals had been blocked at recovering sites. Manual measurements spanned July 2018 to January 2020. The median site-mean water level was 42 cm below the peat surface in degraded forest and 5 cm above it in recovering forest. Median water-table ranges were 67 and 26 cm, respectively. These summaries describe three sites per forest class. Median rates of surface change were −0.5 cm per year in degraded forest and −0.6 cm per year in recovering forest. The interquartile ranges were 1.4 and 7.4 cm per year. Both signed medians indicate subsidence. Pairwise testing did not distinguish the two forest classes. After detrending the manual pole measurements, the authors took the maximum minus the minimum across three seasonal cycles. Median amplitudes were 1.1 cm in degraded forest and 2.8 cm in recovering forest, with interquartile ranges of 1.0 and 1.4 cm. At the one degraded forest site with a working camera, peat surface elevation increased with water level (R² = 0.74, P &lt; 0.001). The camera recorded 2.7 cm of oscillation. The recovering forest lacked a usable camera record. The regression uses repeated observations at one site. At the automated degraded forest site, water rose from underlying marine clay into the peat at about 34 cm depth. The authors identified surface uplift after a lag of about four days. Surface movement could include volume changes in the underlying clay.

## Recommended Actions And Acceptance Checks

### ACT1

Append the forest peat observations on water level, subsidence, seasonal movement and the one-site response lag.

- Verify sign conventions for water level and subsidence in the two forest classes.
- Distinguish pole comparisons from the single camera site and check the response lag.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest.yaml; Native identity and source attestation | supports | The native habitat is peat soil in a forested peatland. Both Malaysian forest classes retained tree cover. The field study provides independent examples of this material. |
| E2 | https://doi.org/10.3389/fenvs.2023.1182100; Table 1 and Figure 3 | supports | Ledger and colleagues monitored peat soil at three degraded and three recovering forest sites in North Selangor, Malaysia. Both forest classes had been selectively logged. Ditches and canals had been blocked at recovering sites. Manual measurements spanned July 2018 to January 2020. |
| E3 | https://doi.org/10.3389/fenvs.2023.1182100; Table 2, forest rows | supports | The median site-mean water level was 42 cm below the peat surface in degraded forest and 5 cm above it in recovering forest. Median water-table ranges were 67 and 26 cm, respectively. These summaries describe three sites per forest class. |
| E4 | https://doi.org/10.3389/fenvs.2023.1182100; Table 2, signed subsidence rates | supports | Median rates of surface change were −0.5 cm per year in degraded forest and −0.6 cm per year in recovering forest. The interquartile ranges were 1.4 and 7.4 cm per year. Both signed medians indicate subsidence. Pairwise testing did not distinguish the two forest classes. |
| E5 | https://doi.org/10.3389/fenvs.2023.1182100; Table 4 and Statistical Analysis | supports | After detrending the manual pole measurements, the authors took the maximum minus the minimum across three seasonal cycles. Median amplitudes were 1.1 cm in degraded forest and 2.8 cm in recovering forest, with interquartile ranges of 1.0 and 1.4 cm. |
| E6 | https://doi.org/10.3389/fenvs.2023.1182100; Figure 7A–B and Table 4 | supports | At the one degraded forest site with a working camera, peat surface elevation increased with water level (R² = 0.74, P &lt; 0.001). The camera recorded 2.7 cm of oscillation. The recovering forest lacked a usable camera record. The regression uses repeated observations at one site. |
| E7 | https://doi.org/10.3389/fenvs.2023.1182100; Figure 8A and Discussion | supports | At the automated degraded forest site, water rose from underlying marine clay into the peat at about 34 cm depth. The authors identified surface uplift after a lag of about four days. Surface movement could include volume changes in the underlying clay. |

## Limits And Additional Notes

- Each forest class had three field sites. The degraded forest had a usable camera at one site. The recovering forest had manual measurements only. Class medians summarize site means, and pairwise contrasts do not establish a difference between the forest classes.
- The forest comparison is observational. Restoration history, vegetation and site hydrology may vary together.
- The seasonal oscillation range was calculated after detrending. The subsidence rate retains the signed trend.
- The shallow camera site overlies marine clay that can expand or contract. The four-day lag is a single reported event.
- The field sites were independent of the three frozen GOLD organism assertions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T231616Z-north-selangor-forested-peat-water-table-and-surface-motion
kind: record
repository: CultureBotAI/HabitatMech
title: Water-table variation and peat surface movement in North Selangor swamp forests
started_at: '2026-12-18T23:14:33.851358Z'
finished_at: '2026-12-18T23:16:16.099149Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the forest site descriptions, checked the signed summaries
    in Tables 2 and 4, and distinguished repeated camera measurements in Figure 7
    from between-site statistics.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The surface of shallow peat in degraded forest rose and fell with the water
  table. The field study also measured net subsidence and seasonal surface oscillations
  in degraded and recovering forests.
source:
  git_revision: 818edf22f9c16ab4a14a12a8b96434b633af0e3c
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest.yaml
    sha256: 4867f51f10f206d6361e6e9f3de77b9467f58cd53d082c25b4c6ac660893f5b3
    role: target
  - path: reviews/structured/20261217T101653Z-bohemian-spruce-swamp-surface-peat-oxidation/review.yaml
    sha256: 85e60ebad711b53e857503b9fa6689b894bc2332dc71c24e25e39fbcd62afd70
    role: context
targets:
- target_id: habitatmech:GOLD.35031d7053
  label: forested peat soil
  path: data/habitats/terrestrial/forest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
scope:
  description: Peat soil at six forest sites and automated measurements at one degraded
    forest site.
  selection: The native habitat is peat soil in a forested peatland. Both Malaysian
    forest classes retained tree cover. The field study provides independent examples
    of this material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35031d7053
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest.yaml
  locator: Native identity and source attestation
  summary: The native habitat is peat soil in a forested peatland. Both Malaysian
    forest classes retained tree cover. The field study provides independent examples
    of this material.
  snapshot_sha256: 4867f51f10f206d6361e6e9f3de77b9467f58cd53d082c25b4c6ac660893f5b3
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Table 1 and Figure 3
  summary: Ledger and colleagues monitored peat soil at three degraded and three recovering
    forest sites in North Selangor, Malaysia. Both forest classes had been selectively
    logged. Ditches and canals had been blocked at recovering sites. Manual measurements
    spanned July 2018 to January 2020.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Table 2, forest rows
  summary: The median site-mean water level was 42 cm below the peat surface in degraded
    forest and 5 cm above it in recovering forest. Median water-table ranges were
    67 and 26 cm, respectively. These summaries describe three sites per forest class.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Table 2, signed subsidence rates
  summary: Median rates of surface change were −0.5 cm per year in degraded forest
    and −0.6 cm per year in recovering forest. The interquartile ranges were 1.4 and
    7.4 cm per year. Both signed medians indicate subsidence. Pairwise testing did
    not distinguish the two forest classes.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Table 4 and Statistical Analysis
  summary: After detrending the manual pole measurements, the authors took the maximum
    minus the minimum across three seasonal cycles. Median amplitudes were 1.1 cm
    in degraded forest and 2.8 cm in recovering forest, with interquartile ranges
    of 1.0 and 1.4 cm.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Figure 7A–B and Table 4
  summary: At the one degraded forest site with a working camera, peat surface elevation
    increased with water level (R² = 0.74, P < 0.001). The camera recorded 2.7 cm
    of oscillation. The recovering forest lacked a usable camera record. The regression
    uses repeated observations at one site.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2023.1182100
  locator: Figure 8A and Discussion
  summary: At the automated degraded forest site, water rose from underlying marine
    clay into the peat at about 34 cm depth. The authors identified surface uplift
    after a lag of about four days. Surface movement could include volume changes
    in the underlying clay.
  snapshot_sha256: 1c22182920f76652bc6d65fd083209ee2a356fcf92d2b93e0b0e0d582122063b
  accessed_at: '2026-12-18T23:16:16.099149Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/north-selangor-forested-peat-water-table-and-surface-motion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/north-selangor-forested-peat-water-table-and-surface-motion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/north-selangor-forested-peat-water-table-and-surface-motion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field water levels and vertical motion of forested peat soil
  outcome: supported
  summary: Ledger and colleagues monitored peat soil at three degraded and three recovering
    forest sites in North Selangor, Malaysia. Both forest classes had been selectively
    logged. Ditches and canals had been blocked at recovering sites. Manual measurements
    spanned July 2018 to January 2020. The median site-mean water level was 42 cm
    below the peat surface in degraded forest and 5 cm above it in recovering forest.
    Median water-table ranges were 67 and 26 cm, respectively. These summaries describe
    three sites per forest class. Median rates of surface change were −0.5 cm per
    year in degraded forest and −0.6 cm per year in recovering forest. The interquartile
    ranges were 1.4 and 7.4 cm per year. Both signed medians indicate subsidence.
    Pairwise testing did not distinguish the two forest classes. After detrending
    the manual pole measurements, the authors took the maximum minus the minimum across
    three seasonal cycles. Median amplitudes were 1.1 cm in degraded forest and 2.8
    cm in recovering forest, with interquartile ranges of 1.0 and 1.4 cm. At the one
    degraded forest site with a working camera, peat surface elevation increased with
    water level (R² = 0.74, P < 0.001). The camera recorded 2.7 cm of oscillation.
    The recovering forest lacked a usable camera record. The regression uses repeated
    observations at one site. At the automated degraded forest site, water rose from
    underlying marine clay into the peat at about 34 cm depth. The authors identified
    surface uplift after a lag of about four days. Surface movement could include
    volume changes in the underlying clay.
  target_ids:
  - habitatmech:GOLD.35031d7053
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
  issue_key: north-selangor-forested-peat-water-table-and-surface-motion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field time series connects water levels to measured movement of forested
    peat
  description: Ledger and colleagues monitored peat soil at three degraded and three
    recovering forest sites in North Selangor, Malaysia. Both forest classes had been
    selectively logged. Ditches and canals had been blocked at recovering sites. Manual
    measurements spanned July 2018 to January 2020. The median site-mean water level
    was 42 cm below the peat surface in degraded forest and 5 cm above it in recovering
    forest. Median water-table ranges were 67 and 26 cm, respectively. These summaries
    describe three sites per forest class. Median rates of surface change were −0.5
    cm per year in degraded forest and −0.6 cm per year in recovering forest. The
    interquartile ranges were 1.4 and 7.4 cm per year. Both signed medians indicate
    subsidence. Pairwise testing did not distinguish the two forest classes. After
    detrending the manual pole measurements, the authors took the maximum minus the
    minimum across three seasonal cycles. Median amplitudes were 1.1 cm in degraded
    forest and 2.8 cm in recovering forest, with interquartile ranges of 1.0 and 1.4
    cm. At the one degraded forest site with a working camera, peat surface elevation
    increased with water level (R² = 0.74, P < 0.001). The camera recorded 2.7 cm
    of oscillation. The recovering forest lacked a usable camera record. The regression
    uses repeated observations at one site. At the automated degraded forest site,
    water rose from underlying marine clay into the peat at about 34 cm depth. The
    authors identified surface uplift after a lag of about four days. Surface movement
    could include volume changes in the underlying clay.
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
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the forest peat observations on water level, subsidence, seasonal
    movement and the one-site response lag.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify sign conventions for water level and subsidence in the two forest classes.
  - Distinguish pole comparisons from the single camera site and check the response
    lag.
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
limitations:
- Each forest class had three field sites. The degraded forest had a usable camera
  at one site. The recovering forest had manual measurements only. Class medians summarize
  site means, and pairwise contrasts do not establish a difference between the forest
  classes.
- The forest comparison is observational. Restoration history, vegetation and site
  hydrology may vary together.
- The seasonal oscillation range was calculated after detrending. The subsidence rate
  retains the signed trend.
- The shallow camera site overlies marine clay that can expand or contract. The four-day
  lag is a single reported event.
- The field sites were independent of the three frozen GOLD organism assertions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T101653Z-bohemian-spruce-swamp-surface-peat-oxidation
  relationship: follows_up
```
