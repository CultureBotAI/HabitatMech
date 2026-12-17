# Field temperature changes in the frozen peat of Tavvavuoma

- Review: 20261217T012236Z-tavvavuoma-frozen-peat-temperature
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:20:11.482977Z
- Finished UTC: 2026-12-17T01:22:36.821379Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The annual mean at the shallower sensor was −0.86 °C in 2006, −1.00 °C in 2009 and −0.44 °C in 2013. Its 2013 mean was 0.42 °C warmer than its 2006 mean. The annual mean at the deeper sensor was −0.63 °C in 2006, −0.67 °C in 2009 and −0.26 °C in 2013. Its 2013 mean was 0.38 °C warmer than its 2006 mean.

## Scope And Provenance

At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated 2.05 m of peat over fine sand.

Selection: The GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Permafrost identifies soil consisting of perennially frozen peat. The two central-plateau thermistor depths used here were both within the 2.05 m peat layer at borehole T2.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d262c2a89577bbd9ef628a5bfc491b17fc3b4702.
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

### Annual temperatures within permanently frozen peat at two depths in borehole T2

evidence: supported. Targets: habitatmech:GOLD.dd598a891d.

The study followed two sensors on the same cable at three-hour intervals for eight calendar years. In the annual data sheets, the shallower sensor depth changes from 100 to 94 cm below the surface and the deeper one from 200 to 194 cm. The authors report calibrated temperature accuracy of ±0.05 °C. Annual means were recalculated from the dated three-hourly observations in the eight annual worksheets of the study dataset (DOI:10.17043/sannel-2018-temperature-1). There are 2,920 readings per sensor per ordinary year and 2,928 in leap years. These are repeated field observations at one borehole. The time series includes intervening declines. The temperature observations alone do not isolate the effect of any meteorological driver.

## Findings

### F1: The peat permafrost record lacks an in-place temperature series at depths verified to be frozen peat

minor / open / confirmed; issue key: tavvavuoma-frozen-peat-temperature.

At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated 2.05 m of peat over fine sand. The Finnish Peera and Canadian Lutose studies measured carbon-gas release in incubations of field-collected peat. Tavvavuoma supplied a field temperature series from a thermistor cable in intact frozen peat.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured multiyear temperature changes at the two Tavvavuoma sensors in frozen peat.

- Preserve both existing peat incubations, graph evidence, source rows and prior curation history.
- Bind both thermistor series to borehole T2 and its 2.05 m peat section.
- Identify the starting and ending depths, eight annual means from one borehole, intervening declines and the distinction between endpoint warming and fitted trends.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD 5808, Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Permafrost | supports | The GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Permafrost identifies soil consisting of perennially frozen peat. The two central-plateau thermistor depths used here were both within the 2.05 m peat layer at borehole T2. |
| E2 | reviews/structured/20261216T102606Z-lutose-peat-soil-permafrost/review.yaml; Previous Lutose assessment and the peat incubation graphs | supports | The Finnish Peera and Canadian Lutose studies measured carbon-gas release in incubations of field-collected peat. Tavvavuoma supplied a field temperature series from a thermistor cable in intact frozen peat. |
| E3 | https://doi.org/10.1002/ppp.1862; Methods and Figs. 4i and 5a in Sannel et al. (2016) | supports | The study followed two sensors on the same cable at three-hour intervals for eight calendar years. In the annual data sheets, the shallower sensor depth changes from 100 to 94 cm below the surface and the deeper one from 200 to 194 cm. The authors report calibrated temperature accuracy of ±0.05 °C. Dividing the endpoint differences by seven elapsed years gives +0.060 and +0.054 °C/year. Linear fits to all eight annual means instead give +0.020 and +0.032 °C/year. The graph reports annual means and endpoint differences. |
| E4 | https://doi.org/10.1002/ppp.2045; Sannel (2020), Tables 1 and 2, central plateau T2 | supports | At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated 2.05 m of peat over fine sand. At T2, all readings from both selected sensors were below 0 °C throughout the eight years. The annual late-season thaw-depth series ranged from 51 to 61 cm. Table 1 of Sannel (2020) identifies the thickness of the peat specifically at T2. |
| E5 | https://doi.org/10.17043/sannel-2018-temperature-1; Ground temperature workbook, T2, 2006 through 2013 annual sheets, nominal 1- and 2-m thermistors | supports | Annual means were recalculated from the dated three-hourly observations in the eight annual worksheets of the study dataset (DOI:10.17043/sannel-2018-temperature-1). There are 2,920 readings per sensor per ordinary year and 2,928 in leap years. The annual mean at the shallower sensor was −0.86 °C in 2006, −1.00 °C in 2009 and −0.44 °C in 2013. Its 2013 mean was 0.42 °C warmer than its 2006 mean. The annual mean at the deeper sensor was −0.63 °C in 2006, −0.67 °C in 2009 and −0.26 °C in 2013. Its 2013 mean was 0.38 °C warmer than its 2006 mean. |
| E6 | https://doi.org/10.17043/sannel-2018-temperature-1; Late-season thaw depth and snow depth workbook, annual thaw depth, 2006–2013 | supports | At T2, all readings from both selected sensors were below 0 °C throughout the eight years. The annual late-season thaw-depth series ranged from 51 to 61 cm. Table 1 of Sannel (2020) identifies the thickness of the peat specifically at T2. |

## Limits And Additional Notes

- These are repeated field observations at one borehole. The time series includes intervening declines. The temperature observations alone do not isolate the effect of any meteorological driver.
- The study followed two sensors on the same cable at three-hour intervals for eight calendar years. In the annual data sheets, the shallower sensor depth changes from 100 to 94 cm below the surface and the deeper one from 200 to 194 cm. The authors report calibrated temperature accuracy of ±0.05 °C.
- Dividing the endpoint differences by seven elapsed years gives +0.060 and +0.054 °C/year. Linear fits to all eight annual means instead give +0.020 and +0.032 °C/year. The graph reports annual means and endpoint differences.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T012236Z-tavvavuoma-frozen-peat-temperature
kind: record
repository: CultureBotAI/HabitatMech
title: Field temperature changes in the frozen peat of Tavvavuoma
started_at: '2026-12-17T01:20:11.482977Z'
finished_at: '2026-12-17T01:22:36.821379Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the two original field papers, read the peat thickness
    at T2 and recalculated eight annual means per thermistor from the archived source
    workbook. A second reader independently verified the site, three annual means
    per depth, changing depth headers and endpoint-rate calculation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The annual mean at the shallower sensor was −0.86 °C in 2006, −1.00 °C in
  2009 and −0.44 °C in 2013. Its 2013 mean was 0.42 °C warmer than its 2006 mean.
  The annual mean at the deeper sensor was −0.63 °C in 2006, −0.67 °C in 2009 and
  −0.26 °C in 2013. Its 2013 mean was 0.38 °C warmer than its 2006 mean.
source:
  git_revision: d262c2a89577bbd9ef628a5bfc491b17fc3b4702
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
    sha256: 0e4de153ba9565739632dbf4c7fb12538fa3af75bb1739fca10a025772e398d2
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T102606Z-lutose-peat-soil-permafrost/review.yaml
    sha256: cefb19483a30b8b773fdfcb2647e8c0d869b7d037aa78ea93f68cef1f4a9e2d5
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
  description: At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures
    inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated
    2.05 m of peat over fine sand.
  selection: The GOLD leaf Environmental > Terrestrial > Soil > Peat > Permafrost
    identifies soil consisting of perennially frozen peat. The two central-plateau
    thermistor depths used here were both within the 2.05 m peat layer at borehole
    T2.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.dd598a891d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD 5808, Environmental > Terrestrial > Soil > Peat > Permafrost
  summary: The GOLD leaf Environmental > Terrestrial > Soil > Peat > Permafrost identifies
    soil consisting of perennially frozen peat. The two central-plateau thermistor
    depths used here were both within the 2.05 m peat layer at borehole T2.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T01:22:36.821379Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T102606Z-lutose-peat-soil-permafrost/review.yaml
  locator: Previous Lutose assessment and the peat incubation graphs
  summary: The Finnish Peera and Canadian Lutose studies measured carbon-gas release
    in incubations of field-collected peat. Tavvavuoma supplied a field temperature
    series from a thermistor cable in intact frozen peat.
  snapshot_sha256: cefb19483a30b8b773fdfcb2647e8c0d869b7d037aa78ea93f68cef1f4a9e2d5
  accessed_at: '2026-12-17T01:22:36.821379Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ppp.1862
  locator: Methods and Figs. 4i and 5a in Sannel et al. (2016)
  summary: The study followed two sensors on the same cable at three-hour intervals
    for eight calendar years. In the annual data sheets, the shallower sensor depth
    changes from 100 to 94 cm below the surface and the deeper one from 200 to 194
    cm. The authors report calibrated temperature accuracy of ±0.05 °C. Dividing the
    endpoint differences by seven elapsed years gives +0.060 and +0.054 °C/year. Linear
    fits to all eight annual means instead give +0.020 and +0.032 °C/year. The graph
    reports annual means and endpoint differences.
  snapshot_sha256: 44c72535dadf411891267259a5c8313a3701f6b581e071c16f512fdef92e0099
  accessed_at: '2026-12-17T01:22:36.821379Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/ppp.2045
  locator: Sannel (2020), Tables 1 and 2, central plateau T2
  summary: At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures
    inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated
    2.05 m of peat over fine sand. At T2, all readings from both selected sensors
    were below 0 °C throughout the eight years. The annual late-season thaw-depth
    series ranged from 51 to 61 cm. Table 1 of Sannel (2020) identifies the thickness
    of the peat specifically at T2.
  snapshot_sha256: fbbf97b3bab4a4e401a753403f3aadb12f37cecf533399333c31cf218507ff6c
  accessed_at: '2026-12-17T01:22:36.821379Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.17043/sannel-2018-temperature-1
  locator: Ground temperature workbook, T2, 2006 through 2013 annual sheets, nominal
    1- and 2-m thermistors
  summary: Annual means were recalculated from the dated three-hourly observations
    in the eight annual worksheets of the study dataset (DOI:10.17043/sannel-2018-temperature-1).
    There are 2,920 readings per sensor per ordinary year and 2,928 in leap years.
    The annual mean at the shallower sensor was −0.86 °C in 2006, −1.00 °C in 2009
    and −0.44 °C in 2013. Its 2013 mean was 0.42 °C warmer than its 2006 mean. The
    annual mean at the deeper sensor was −0.63 °C in 2006, −0.67 °C in 2009 and −0.26
    °C in 2013. Its 2013 mean was 0.38 °C warmer than its 2006 mean.
  snapshot_sha256: 591d46f11738116b3e12db040d2d78823780a377f3e55278332896182cecbf35
  accessed_at: '2026-12-17T01:22:36.821379Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.17043/sannel-2018-temperature-1
  locator: Late-season thaw depth and snow depth workbook, annual thaw depth, 2006–2013
  summary: At T2, all readings from both selected sensors were below 0 °C throughout
    the eight years. The annual late-season thaw-depth series ranged from 51 to 61
    cm. Table 1 of Sannel (2020) identifies the thickness of the peat specifically
    at T2.
  snapshot_sha256: 377263f8e258a32600d90c969506d568a5d47c01fdaa4447056ebf8b647831c2
  accessed_at: '2026-12-17T01:22:36.821379Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tavvavuoma-frozen-peat-temperature/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tavvavuoma-frozen-peat-temperature/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/tavvavuoma-frozen-peat-temperature/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Annual temperatures within permanently frozen peat at two depths in borehole
    T2
  outcome: supported
  summary: The study followed two sensors on the same cable at three-hour intervals
    for eight calendar years. In the annual data sheets, the shallower sensor depth
    changes from 100 to 94 cm below the surface and the deeper one from 200 to 194
    cm. The authors report calibrated temperature accuracy of ±0.05 °C. Annual means
    were recalculated from the dated three-hourly observations in the eight annual
    worksheets of the study dataset (DOI:10.17043/sannel-2018-temperature-1). There
    are 2,920 readings per sensor per ordinary year and 2,928 in leap years. These
    are repeated field observations at one borehole. The time series includes intervening
    declines. The temperature observations alone do not isolate the effect of any
    meteorological driver.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: tavvavuoma-frozen-peat-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The peat permafrost record lacks an in-place temperature series at depths
    verified to be frozen peat
  description: At Tavvavuoma in northern Sweden, a thermistor cable recorded temperatures
    inside a perennially frozen peat plateau from 2006 through 2013. Borehole T2 penetrated
    2.05 m of peat over fine sand. The Finnish Peera and Canadian Lutose studies measured
    carbon-gas release in incubations of field-collected peat. Tavvavuoma supplied
    a field temperature series from a thermistor cable in intact frozen peat.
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
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured multiyear temperature changes at the two Tavvavuoma
    sensors in frozen peat.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both existing peat incubations, graph evidence, source rows and prior
    curation history.
  - Bind both thermistor series to borehole T2 and its 2.05 m peat section.
  - Identify the starting and ending depths, eight annual means from one borehole,
    intervening declines and the distinction between endpoint warming and fitted trends.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
limitations:
- These are repeated field observations at one borehole. The time series includes
  intervening declines. The temperature observations alone do not isolate the effect
  of any meteorological driver.
- The study followed two sensors on the same cable at three-hour intervals for eight
  calendar years. In the annual data sheets, the shallower sensor depth changes from
  100 to 94 cm below the surface and the deeper one from 200 to 194 cm. The authors
  report calibrated temperature accuracy of ±0.05 °C.
- Dividing the endpoint differences by seven elapsed years gives +0.060 and +0.054
  °C/year. Linear fits to all eight annual means instead give +0.020 and +0.032 °C/year.
  The graph reports annual means and endpoint differences.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T102606Z-lutose-peat-soil-permafrost
  relationship: follows_up
```
