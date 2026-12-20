# Net nitrogen turnover in upland forest soil above Scott Lake

- Review: 20261220T105004Z-scott-lake-upland-forest-soil-and-nitrogen-turnover
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T10:48:09.642280Z
- Finished UTC: 2026-12-20T10:50:04.294790Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Upland forest soil accumulated more nitrate and total inorganic nitrogen per square metre of organic horizon than either nearshore position. The dry-mass nitrate comparison gave overlapping statistical groups for the upland and both nearshore soils.

## Scope And Provenance

The 1996 study followed the organic soil horizon of a forested lakeshore from the shore into the upslope hardwood zone. Four field-incubation intervals estimated net change in extractable inorganic nitrogen.

Selection: At Scott Lake in Algonquin Park, Ontario, 12 transects in 1996 crossed the nearshore forest to the upland edge. Each included organic soil at 5 m, 10 m and an upslope position reported as 15–60 m. The investigators sought the far position above the conifer–deciduous transition within the watershed. They removed intact litter and mineral soil, then compared a starting subsample of homogenized organic soil with a subsample returned to that site in a buried bag. Four incubation periods yielded 47, 48 and 46 observations in the three respective distance classes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3d3630fd7e4646a320dfbef35e43858cc6c4f3ee.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |

## Scientific And Domain Assessments

### How did net nitrate and total inorganic nitrogen accumulation vary with lakeshore position, and how did the nitrate comparison depend on its denominator?

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

Upland forest soil accumulated more nitrate and total inorganic nitrogen per square metre of organic horizon than either nearshore position. The dry-mass nitrate comparison gave overlapping statistical groups for the upland and both nearshore soils.

## Findings

### F1: Existing upland lakeshore soil graphs omit the measured Scott Lake nitrogen comparison.

minor / open / confirmed; issue key: scott-lake-upland-forest-soil-and-nitrogen-turnover.

The organic-horizon field incubations separately report upland soil net nitrate accumulation and net inorganic nitrogen accumulation, with normalization-specific contrasts.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Scott Lake organic-soil nitrogen incubations and distinguish the area-based and mass-based results.

- Verify the 1996 transects, horizon and counts of repeated field incubations.
- Read the two 1996 denominators and adjusted comparison letters from the printed original Table 5.
- Check all six earlier graphs, earlier curation events and unrelated record fields.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/upland_zone.yaml; Habitat definition, source assertions and six previously curated studies | supports | The 1996 study followed the organic soil horizon of a forested lakeshore from the shore into the upslope hardwood zone. Four field-incubation intervals estimated net change in extractable inorganic nitrogen. |
| E2 | https://hdl.handle.net/10214/19841; Back, Methods pp. 29–37, Fig. 1 and Table 5 p. 75. 1996 across-ecotone sampling and incubation frequency. | supports | At Scott Lake in Algonquin Park, Ontario, 12 transects in 1996 crossed the nearshore forest to the upland edge. Each included organic soil at 5 m, 10 m and an upslope position reported as 15–60 m. The investigators sought the far position above the conifer–deciduous transition within the watershed. They removed intact litter and mineral soil, then compared a starting subsample of homogenized organic soil with a subsample returned to that site in a buried bag. Four incubation periods yielded 47, 48 and 46 observations in the three respective distance classes. |
| E3 | https://hdl.handle.net/10214/19841; Back, equations 10–11, Fig. 4b and Table 5 p. 75, final three rows, nitrification column. Results pp. 76–78. | supports | For the full organic horizon at 5 m, 10 m and 15–60 m, the 1996 adjusted mean net nitrate-N accumulation was 25.38 (95% CI 8.4–61.32), 17.21 (4.9–42.48) and 72.9 (38.7–132.78) mg NO₃–N m⁻² d⁻¹, respectively. The upslope rate exceeded both nearshore rates (Tukey–Kramer groups a, a, b at P &lt; 0.05). The change in extractable nitrate during the field incubation estimates net nitrification. |
| E4 | https://hdl.handle.net/10214/19841; Back, equation 13, Fig. 4b and Table 5 p. 75, final three rows, net mineralization column. | supports | For the same 1996 distance classes, back-transformed adjusted means for net change in extractable ammonium-N plus nitrate-N were 70.08 (95% CI −13.5 to 126.7), −41.28 (−90.9 to 8.3) and 143.1 (97.4 to 188.8) mg N m⁻² d⁻¹. The full-depth organic-horizon estimates had distinct Tukey–Kramer groups a, b and c at P &lt; 0.05. The combined mineralization change was fitted separately from the individual ion changes. |
| E5 | https://hdl.handle.net/10214/19841; Back, Fig. 4a and Table 5 p. 75, 1996 organic horizon mass-normalized block, nitrification column. | supports | When normalized per 100 g dry soil, the same 1996 net nitrate-N estimates were 106.2, 65.6 and 255.5 µg NO₃–N per 100 g d⁻¹ at 5 m, 10 m and 15–60 m, respectively. Their Tukey–Kramer groups were a, b and ab at P &lt; 0.05. The upland group shared a letter with each nearshore group. The areal calculation accounted for the shallower organic horizon in the upland soil. |

## Limits And Additional Notes

- Twelve transects in one lake catchment were selected to span four combinations of high and low rates measured at shoreline sites in the preceding field season. Each provided three positions over four incubation periods. Table 5 n values count bag observations. Distance, canopy, horizon thickness and soil hydrology covaried.
- Rates are net changes in inorganic nitrogen in field-incubated homogenized soils. The assay does not identify gross production, microbial biomass incorporation, a particular substrate source or downstream transport. The statistical comparisons use back-transformed adjusted means and 95% confidence intervals.
- In 1995 nine east-facing transects with moderate slopes were selected separately. Organic-horizon nitrate estimates in 1995 did not differ significantly among the three positions. The 1995 0–15 cm mineral horizon showed lower net nitrate accumulation at 15–60 m. The 1996 experiment used exclusively organic soil. Separate nearshore denitrification cores do not supply an upland estimate.
- The preliminary conference abstract summarized a spatial trend. The completed thesis separated results by year, horizon and normalization. Table 10 gives watershed-scaled projections using additional spatial and temporal assumptions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T105004Z-scott-lake-upland-forest-soil-and-nitrogen-turnover
kind: record
repository: CultureBotAI/HabitatMech
title: Net nitrogen turnover in upland forest soil above Scott Lake
started_at: '2026-12-20T10:48:09.642280Z'
finished_at: '2026-12-20T10:50:04.294790Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Back’s original University of Guelph thesis, its sampling
    design, calculations and Results. Verified Table 5 against the page scan, including
    a block omitted by the text layer, and examined six earlier graphs on the record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Upland forest soil accumulated more nitrate and total inorganic nitrogen
  per square metre of organic horizon than either nearshore position. The dry-mass
  nitrate comparison gave overlapping statistical groups for the upland and both nearshore
  soils.
source:
  git_revision: 3d3630fd7e4646a320dfbef35e43858cc6c4f3ee
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: 93a42eabfdd96b2babad27562e10873ae7d052267204dea472c2508c181820eb
    role: target
  - path: reviews/structured/20261219T025421Z-thomsons-lake-upland-soil-respiratory-activity/review.yaml
    sha256: 8c02747ca5d0ea9a9e6829edc0eede5a43e3066adfc6ea1f253d1745b4fc63a7
    role: context
targets:
- target_id: habitatmech:GOLD.16ef0500e1
  label: lakeshore upland zone soil
  path: data/habitats/terrestrial/upland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
scope:
  description: The 1996 study followed the organic soil horizon of a forested lakeshore
    from the shore into the upslope hardwood zone. Four field-incubation intervals
    estimated net change in extractable inorganic nitrogen.
  selection: At Scott Lake in Algonquin Park, Ontario, 12 transects in 1996 crossed
    the nearshore forest to the upland edge. Each included organic soil at 5 m, 10
    m and an upslope position reported as 15–60 m. The investigators sought the far
    position above the conifer–deciduous transition within the watershed. They removed
    intact litter and mineral soil, then compared a starting subsample of homogenized
    organic soil with a subsample returned to that site in a buried bag. Four incubation
    periods yielded 47, 48 and 46 observations in the three respective distance classes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/upland_zone.yaml
  locator: Habitat definition, source assertions and six previously curated studies
  summary: The 1996 study followed the organic soil horizon of a forested lakeshore
    from the shore into the upslope hardwood zone. Four field-incubation intervals
    estimated net change in extractable inorganic nitrogen.
  snapshot_sha256: 93a42eabfdd96b2babad27562e10873ae7d052267204dea472c2508c181820eb
  accessed_at: '2026-12-20T10:50:04.294790Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://hdl.handle.net/10214/19841
  locator: Back, Methods pp. 29–37, Fig. 1 and Table 5 p. 75. 1996 across-ecotone
    sampling and incubation frequency.
  summary: At Scott Lake in Algonquin Park, Ontario, 12 transects in 1996 crossed
    the nearshore forest to the upland edge. Each included organic soil at 5 m, 10
    m and an upslope position reported as 15–60 m. The investigators sought the far
    position above the conifer–deciduous transition within the watershed. They removed
    intact litter and mineral soil, then compared a starting subsample of homogenized
    organic soil with a subsample returned to that site in a buried bag. Four incubation
    periods yielded 47, 48 and 46 observations in the three respective distance classes.
  snapshot_sha256: aaa2c41e9f55e47fdbdf544d9adc43dca49818995631faf0e6a7ce7f9aefe3cc
  accessed_at: '2026-12-20T10:50:04.294790Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://hdl.handle.net/10214/19841
  locator: Back, equations 10–11, Fig. 4b and Table 5 p. 75, final three rows, nitrification
    column. Results pp. 76–78.
  summary: For the full organic horizon at 5 m, 10 m and 15–60 m, the 1996 adjusted
    mean net nitrate-N accumulation was 25.38 (95% CI 8.4–61.32), 17.21 (4.9–42.48)
    and 72.9 (38.7–132.78) mg NO₃–N m⁻² d⁻¹, respectively. The upslope rate exceeded
    both nearshore rates (Tukey–Kramer groups a, a, b at P < 0.05). The change in
    extractable nitrate during the field incubation estimates net nitrification.
  snapshot_sha256: aaa2c41e9f55e47fdbdf544d9adc43dca49818995631faf0e6a7ce7f9aefe3cc
  accessed_at: '2026-12-20T10:50:04.294790Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://hdl.handle.net/10214/19841
  locator: Back, equation 13, Fig. 4b and Table 5 p. 75, final three rows, net mineralization
    column.
  summary: For the same 1996 distance classes, back-transformed adjusted means for
    net change in extractable ammonium-N plus nitrate-N were 70.08 (95% CI −13.5 to
    126.7), −41.28 (−90.9 to 8.3) and 143.1 (97.4 to 188.8) mg N m⁻² d⁻¹. The full-depth
    organic-horizon estimates had distinct Tukey–Kramer groups a, b and c at P < 0.05.
    The combined mineralization change was fitted separately from the individual ion
    changes.
  snapshot_sha256: aaa2c41e9f55e47fdbdf544d9adc43dca49818995631faf0e6a7ce7f9aefe3cc
  accessed_at: '2026-12-20T10:50:04.294790Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://hdl.handle.net/10214/19841
  locator: Back, Fig. 4a and Table 5 p. 75, 1996 organic horizon mass-normalized block,
    nitrification column.
  summary: When normalized per 100 g dry soil, the same 1996 net nitrate-N estimates
    were 106.2, 65.6 and 255.5 µg NO₃–N per 100 g d⁻¹ at 5 m, 10 m and 15–60 m, respectively.
    Their Tukey–Kramer groups were a, b and ab at P < 0.05. The upland group shared
    a letter with each nearshore group. The areal calculation accounted for the shallower
    organic horizon in the upland soil.
  snapshot_sha256: aaa2c41e9f55e47fdbdf544d9adc43dca49818995631faf0e6a7ce7f9aefe3cc
  accessed_at: '2026-12-20T10:50:04.294790Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/scott-lake-upland-forest-soil-and-nitrogen-turnover/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/scott-lake-upland-forest-soil-and-nitrogen-turnover/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/scott-lake-upland-forest-soil-and-nitrogen-turnover/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did net nitrate and total inorganic nitrogen accumulation vary with lakeshore
    position, and how did the nitrate comparison depend on its denominator?
  outcome: supported
  summary: Upland forest soil accumulated more nitrate and total inorganic nitrogen
    per square metre of organic horizon than either nearshore position. The dry-mass
    nitrate comparison gave overlapping statistical groups for the upland and both
    nearshore soils.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: scott-lake-upland-forest-soil-and-nitrogen-turnover
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Existing upland lakeshore soil graphs omit the measured Scott Lake nitrogen
    comparison.
  description: The organic-horizon field incubations separately report upland soil
    net nitrate accumulation and net inorganic nitrogen accumulation, with normalization-specific
    contrasts.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Scott Lake organic-soil nitrogen incubations and distinguish
    the area-based and mass-based results.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the 1996 transects, horizon and counts of repeated field incubations.
  - Read the two 1996 denominators and adjusted comparison letters from the printed
    original Table 5.
  - Check all six earlier graphs, earlier curation events and unrelated record fields.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
limitations:
- Twelve transects in one lake catchment were selected to span four combinations of
  high and low rates measured at shoreline sites in the preceding field season. Each
  provided three positions over four incubation periods. Table 5 n values count bag
  observations. Distance, canopy, horizon thickness and soil hydrology covaried.
- Rates are net changes in inorganic nitrogen in field-incubated homogenized soils.
  The assay does not identify gross production, microbial biomass incorporation, a
  particular substrate source or downstream transport. The statistical comparisons
  use back-transformed adjusted means and 95% confidence intervals.
- In 1995 nine east-facing transects with moderate slopes were selected separately.
  Organic-horizon nitrate estimates in 1995 did not differ significantly among the
  three positions. The 1995 0–15 cm mineral horizon showed lower net nitrate accumulation
  at 15–60 m. The 1996 experiment used exclusively organic soil. Separate nearshore
  denitrification cores do not supply an upland estimate.
- The preliminary conference abstract summarized a spatial trend. The completed thesis
  separated results by year, horizon and normalization. Table 10 gives watershed-scaled
  projections using additional spatial and temporal assumptions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T025421Z-thomsons-lake-upland-soil-respiratory-activity
  relationship: follows_up
```
