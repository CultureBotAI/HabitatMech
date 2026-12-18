# Depth differences in annual temperature range and winter timing in Tavvavuoma frozen peat

- Review: 20261218T144650Z-tavvavuoma-peat-permafrost-seasonal-temperature-range
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:45:10.754358Z
- Finished UTC: 2026-12-18T14:46:50.159472Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated 2.05 m of peat over fine sand. At the deeper sensor, the temperature range was smaller in all eight calendar years.

## Scope And Provenance

Three-hourly field temperature records from the two T2 sensors lying inside peat, 2006–2013.

Selection: The existing Tavvavuoma graph identifies both sensors, the peat section and the observation period. The deposited time series supports depth-specific comparisons in addition to the endpoint means.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e14178514cc4ad7097577aa2a622f26fffde8c9e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.dd598a891d | data/habitats/terrestrial/permafrost__91ef9b0b.yaml | generated | peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |

## Scientific And Domain Assessments

### Annual temperature range and month of minimum mean temperature

graph: concern. Targets: habitatmech:GOLD.dd598a891d.

Each thermistor supplied 23,376 three-hourly readings across the same eight years. The depths printed in the workbooks changed from 100 and 200 cm in 2006 to 94 and 194 cm in 2013. The deeper sensor had a smaller annual maximum-minus-minimum range in every year from 2006 to 2013. The shallow and deep ranges were 4.24 and 1.89 °C in 2006 and 2.10 and 0.69 °C in 2013. The coldest monthly mean occurred one calendar month later at the deeper sensor in five of eight years. In 2009, 2012 and 2013 it occurred in April at both depths. This comparison uses monthly averages and does not estimate the exact lag in days.

## Findings

### F1: The sensor time series provides depth-specific seasonal ranges and timing beyond the annual means.

minor / open / confirmed; issue key: tavvavuoma-peat-permafrost-seasonal-temperature-range.

The existing series reports 2006 and 2013 means at two depths. The original three-hourly observations also test whether the annual range is smaller and the coldest month occurs later at depth.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured depth contrasts for annual temperature range and the coldest monthly mean.

- Keep the original annual-mean edges and the other two graphs.
- Check complete paired observations for ordinary and leap years.
- Verify depth-specific ranges and distinguish coincident from later coldest months.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.17043/sannel-2018-temperature-1; Ground-temperature workbook, column labels and timestamps in the 2006–2013 worksheets | supports | Each thermistor supplied 23,376 three-hourly readings across the same eight years. The depths printed in the workbooks changed from 100 and 200 cm in 2006 to 94 and 194 cm in 2013. |
| E2 | DOI:10.17043/sannel-2018-temperature-1; Ground-temperature workbook, annual minimum and maximum in each T2 sensor column | supports | The deeper sensor had a smaller annual maximum-minus-minimum range in every year from 2006 to 2013. The shallow and deep ranges were 4.24 and 1.89 °C in 2006 and 2.10 and 0.69 °C in 2013. |
| E3 | DOI:10.17043/sannel-2018-temperature-1; Ground-temperature workbook, monthly arithmetic means of three-hourly values within each calendar year | supports | The coldest monthly mean occurred one calendar month later at the deeper sensor in five of eight years. In 2009, 2012 and 2013 it occurred in April at both depths. This comparison uses monthly averages and does not estimate the exact lag in days. |

## Limits And Additional Notes

- Both sensors were on one thermistor cable in one peat plateau. Years are repeated observations of the same material.
- The range uses the minimum and maximum three-hourly readings in a calendar year. The timing comparison uses the minimum of twelve monthly means.
- The depth contrast cannot distinguish individual effects of snow cover, soil water or peat thermal properties.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T144650Z-tavvavuoma-peat-permafrost-seasonal-temperature-range
kind: record
repository: CultureBotAI/HabitatMech
title: Depth differences in annual temperature range and winter timing in Tavvavuoma
  frozen peat
started_at: '2026-12-18T14:45:10.754358Z'
finished_at: '2026-12-18T14:46:50.159472Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Recalculated ranges and monthly means from every dated value
    in the eight original annual worksheets. Checked the data against the archive
    and the previous source review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures
  inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated
  2.05 m of peat over fine sand. At the deeper sensor, the temperature range was smaller
  in all eight calendar years.
source:
  git_revision: e14178514cc4ad7097577aa2a622f26fffde8c9e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
    sha256: aa2e25fe0d4cc70a3b532f40061fed153034b337545a49edb8e48f1d86ebda2c
    role: target
  - path: reviews/structured/20261217T012236Z-tavvavuoma-frozen-peat-temperature/review.yaml
    sha256: 29300325b8fdaa5d028e4ba3ec4418ff718af4e705d854054fe294e97c3f6c65
    role: context
  - path: reviews/structured/20261218T022650Z-peera-palsa-pond-water-and-carbon-gas-yields/review.yaml
    sha256: a88ce7e796b6b4e5e749cce05aace9488a75c1faa5cab1dda0f666df3486a14c
    role: context
targets:
- target_id: habitatmech:GOLD.dd598a891d
  label: peat permafrost
  path: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
scope:
  description: Three-hourly field temperature records from the two T2 sensors lying
    inside peat, 2006–2013.
  selection: The existing Tavvavuoma graph identifies both sensors, the peat section
    and the observation period. The deposited time series supports depth-specific
    comparisons in addition to the endpoint means.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.dd598a891d
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.17043/sannel-2018-temperature-1
  locator: Ground-temperature workbook, column labels and timestamps in the 2006–2013
    worksheets
  summary: Each thermistor supplied 23,376 three-hourly readings across the same eight
    years. The depths printed in the workbooks changed from 100 and 200 cm in 2006
    to 94 and 194 cm in 2013.
  snapshot_sha256: 591d46f11738116b3e12db040d2d78823780a377f3e55278332896182cecbf35
  accessed_at: '2026-12-18T14:46:50.159472Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.17043/sannel-2018-temperature-1
  locator: Ground-temperature workbook, annual minimum and maximum in each T2 sensor
    column
  summary: The deeper sensor had a smaller annual maximum-minus-minimum range in every
    year from 2006 to 2013. The shallow and deep ranges were 4.24 and 1.89 °C in 2006
    and 2.10 and 0.69 °C in 2013.
  snapshot_sha256: 591d46f11738116b3e12db040d2d78823780a377f3e55278332896182cecbf35
  accessed_at: '2026-12-18T14:46:50.159472Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.17043/sannel-2018-temperature-1
  locator: Ground-temperature workbook, monthly arithmetic means of three-hourly values
    within each calendar year
  summary: The coldest monthly mean occurred one calendar month later at the deeper
    sensor in five of eight years. In 2009, 2012 and 2013 it occurred in April at
    both depths. This comparison uses monthly averages and does not estimate the exact
    lag in days.
  snapshot_sha256: 591d46f11738116b3e12db040d2d78823780a377f3e55278332896182cecbf35
  accessed_at: '2026-12-18T14:46:50.159472Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__91ef9b0b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tavvavuoma-peat-permafrost-seasonal-temperature-range/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tavvavuoma-peat-permafrost-seasonal-temperature-range/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/tavvavuoma-peat-permafrost-seasonal-temperature-range/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Annual temperature range and month of minimum mean temperature
  outcome: concern
  summary: Each thermistor supplied 23,376 three-hourly readings across the same eight
    years. The depths printed in the workbooks changed from 100 and 200 cm in 2006
    to 94 and 194 cm in 2013. The deeper sensor had a smaller annual maximum-minus-minimum
    range in every year from 2006 to 2013. The shallow and deep ranges were 4.24 and
    1.89 °C in 2006 and 2.10 and 0.69 °C in 2013. The coldest monthly mean occurred
    one calendar month later at the deeper sensor in five of eight years. In 2009,
    2012 and 2013 it occurred in April at both depths. This comparison uses monthly
    averages and does not estimate the exact lag in days.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: tavvavuoma-peat-permafrost-seasonal-temperature-range
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The sensor time series provides depth-specific seasonal ranges and timing
    beyond the annual means.
  description: The existing series reports 2006 and 2013 means at two depths. The
    original three-hourly observations also test whether the annual range is smaller
    and the coldest month occurs later at depth.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured depth contrasts for annual temperature range and the coldest
    monthly mean.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the original annual-mean edges and the other two graphs.
  - Check complete paired observations for ordinary and leap years.
  - Verify depth-specific ranges and distinguish coincident from later coldest months.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
limitations:
- Both sensors were on one thermistor cable in one peat plateau. Years are repeated
  observations of the same material.
- The range uses the minimum and maximum three-hourly readings in a calendar year.
  The timing comparison uses the minimum of twelve monthly means.
- The depth contrast cannot distinguish individual effects of snow cover, soil water
  or peat thermal properties.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T012236Z-tavvavuoma-frozen-peat-temperature
  relationship: follows_up
```
