# Vegetation cover, season and water infiltration in Bear Creek riparian buffer soil

- Review: 20261217T060747Z-bear-creek-riparian-soil-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T06:05:52.891012Z
- Finished UTC: 2026-12-17T06:07:47.072044Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On Coland soil in a planted riparian buffer at Bear Creek, 60-minute ponded infiltration varied among the silver maple, cool-season grass and switchgrass plots. Within the switchgrass plot the August mean was lower than the June and autumn means. The sample design included one plot per cover.

## Scope And Provenance

Coland soil beneath the maple, cool-season grass and switchgrass cover plots in one central Iowa riparian buffer, 1995.

Selection: The investigated plots were explicitly located within the streamside multi-species buffer along Bear Creek. Sampled material was in-place floodplain soil and undisturbed soil cores beside the rings. The independent field example does not establish source membership or a universal biochemical process.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 28ca7dc81b26953cf76dae2ed973d72f3dd0883f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e87336ed95 | The native validation passed. |

## Scientific And Domain Assessments

### Variation in ponded infiltration and antecedent moisture within an established riparian buffer

evidence: supported. Targets: habitatmech:GOLD.e87336ed95.

In 1995 Bharati and colleagues measured Coland soil in a streamside buffer established in 1990 along Bear Creek, Iowa. They selected one 44-m plot in each cover type and sampled eight subplots per period, blocked by day. The selected silver maple, cool-season grass filter and switchgrass locations were all inside the buffer. In August 1995, the mean cumulative water depth entering the soil over 60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath the cool-season grass filter and 8 cm beneath switchgrass. These are Figure 1 bar-height estimates with SE bars, from eight randomly selected subplots per cover. The buffered sites used the same ponded double-ring method. In the same switchgrass plot, mean 60-minute cumulative infiltration was approximately 27 cm in June, 8 cm in August and 20 cm in October–November 1995. Each visit sampled eight subplots at new positions within the plot. Figure 1 shows means with SE. The journal reports August lower than the other periods at P &lt; 0.05. In August the surface soil next to the infiltration rings had mean antecedent gravimetric water contents of 0.30 ± 0.04 beneath maple, 0.39 ± 0.03 beneath the cool-season grass filter and 0.40 ± 0.02 beneath switchgrass. Table 2 gives means ± SD for 0–7 cm cores. These gravimetric mass ratios were measured before the infiltration tests.

## Findings

### F1: The Bear Creek field study measures infiltration beneath three buffer vegetation covers

minor / open / confirmed; issue key: bear-creek-riparian-soil-infiltration.

In 1995 Bharati and colleagues measured Coland soil in a streamside buffer established in 1990 along Bear Creek, Iowa. They selected one 44-m plot in each cover type and sampled eight subplots per period, blocked by day. The selected silver maple, cool-season grass filter and switchgrass locations were all inside the buffer. In August 1995, the mean cumulative water depth entering the soil over 60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath the cool-season grass filter and 8 cm beneath switchgrass. These are Figure 1 bar-height estimates with SE bars, from eight randomly selected subplots per cover. The buffered sites used the same ponded double-ring method. In the same switchgrass plot, mean 60-minute cumulative infiltration was approximately 27 cm in June, 8 cm in August and 20 cm in October–November 1995. Each visit sampled eight subplots at new positions within the plot. Figure 1 shows means with SE. The journal reports August lower than the other periods at P &lt; 0.05. In August the surface soil next to the infiltration rings had mean antecedent gravimetric water contents of 0.30 ± 0.04 beneath maple, 0.39 ± 0.03 beneath the cool-season grass filter and 0.40 ± 0.02 beneath switchgrass. Table 2 gives means ± SD for 0–7 cm cores. These gravimetric mass ratios were measured before the infiltration tests.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three within-buffer comparisons of cumulative infiltration by cover, seasonal infiltration beneath switchgrass, and antecedent surface soil moisture.

- Preserve both earlier graphs and carry forward the native soil definition qualification and the source path.
- Read Figure 1 and Table 2 against the original methods and distinguish eight subplots from independent cover plots, cumulative water depth from rate, and SE from SD.
- Regenerate the one native owner, inspect added evidence and event bytes, and verify the strict committed source scan.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_zone.yaml; Native identity and source attestation | supports | The investigated plots were explicitly located within the streamside multi-species buffer along Bear Creek. Sampled material was in-place floodplain soil and undisturbed soil cores beside the rings. The independent field example does not establish source membership or a universal biochemical process. |
| E2 | https://doi.org/10.1023/A:1021344807285; Materials and methods, pp. 250–251, probe locations and infiltrometers | supports | In 1995 Bharati and colleagues measured Coland soil in a streamside buffer established in 1990 along Bear Creek, Iowa. They selected one 44-m plot in each cover type and sampled eight subplots per period, blocked by day. The selected silver maple, cool-season grass filter and switchgrass locations were all inside the buffer. |
| E3 | https://doi.org/10.1023/A:1021344807285; Figure 1, August bars, p. 252; 60-minute cumulative infiltration, p. 251 | supports | In August 1995, the mean cumulative water depth entering the soil over 60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath the cool-season grass filter and 8 cm beneath switchgrass. These are Figure 1 bar-height estimates with SE bars, from eight randomly selected subplots per cover. The buffered sites used the same ponded double-ring method. |
| E4 | https://doi.org/10.1023/A:1021344807285; Figure 1 switchgrass bars, p. 252, and seasonal comparison, p. 252 | supports | In the same switchgrass plot, mean 60-minute cumulative infiltration was approximately 27 cm in June, 8 cm in August and 20 cm in October–November 1995. Each visit sampled eight subplots at new positions within the plot. Figure 1 shows means with SE. The journal reports August lower than the other periods at P &lt; 0.05. |
| E5 | https://doi.org/10.1023/A:1021344807285; Table 2, p. 255, August column; sample preparation, p. 251 | supports | In August the surface soil next to the infiltration rings had mean antecedent gravimetric water contents of 0.30 ± 0.04 beneath maple, 0.39 ± 0.03 beneath the cool-season grass filter and 0.40 ± 0.02 beneath switchgrass. Table 2 gives means ± SD for 0–7 cm cores. These gravimetric mass ratios were measured before the infiltration tests. |

## Limits And Additional Notes

- One buffer in Story County was planted along nearly 1,000 m of stream. All three selected cover plots lie in that buffer. The maple zone was closest to the creek and switchgrass was planted farther upslope; the cool-season grass filter was former pasture left to grow after cattle removal. The vegetation types also differed in measured particle size, so their comparison combines vegetation, spatial position and use history.
- Figure 1 reports eight measurements per cover per period. The eight subplots measure spatial variability within one cover plot. Random allocation of cover to independent field units is not reported. The original trial also included cultivated and grazed comparison sites on adjacent farms, which are outside the three cover plots selected here.
- Cumulative infiltration in centimetres was calculated from ponded water-level changes in the double-ring infiltrometer over 60 minutes. It measures water entering the soil under this field test. No storm runoff, field-scale solute retention, unponded infiltration or saturated conductivity follows from these measurements. Each set of three nearby 0–7 cm cores is subsampling for soil density and antecedent moisture.
- Field gravimetric water content and ponded infiltration were measured separately. Suggested effects of roots, soil fauna or macropore networks were not experimentally isolated. The native definition’s broader redox and denitrification language was previously qualified and is outside this study.
- The author’s 1997 thesis reports related measurements from the same campaign, including separate crop-row and interrow observations. It does not provide an independent riparian field study. The plotted and tabulated numbers here follow the 2002 journal article.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T060747Z-bear-creek-riparian-soil-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Vegetation cover, season and water infiltration in Bear Creek riparian buffer
  soil
started_at: '2026-12-17T06:05:52.891012Z'
finished_at: '2026-12-17T06:07:47.072044Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the publisher PDF, sampling locations, original Figure
    1, Table 2, water-depth basis, plot independence, cover position, and precursor
    thesis. An independent reader checked the plotted and tabulated values and the
    original design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On Coland soil in a planted riparian buffer at Bear Creek, 60-minute ponded
  infiltration varied among the silver maple, cool-season grass and switchgrass plots.
  Within the switchgrass plot the August mean was lower than the June and autumn means.
  The sample design included one plot per cover.
source:
  git_revision: 28ca7dc81b26953cf76dae2ed973d72f3dd0883f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 833f7db021501fea3a839c16bd65f4f3f7aa19117735935d87eddefa416bd783
    role: target
  - path: reviews/structured/20261216T030001Z-john-day-riparian-soil-exclosures/review.yaml
    sha256: 8860a727973cb0f9e2a70a0ec4438349eade230992c8454fcacc5f49486b3a9d
    role: context
targets:
- target_id: habitatmech:GOLD.e87336ed95
  label: riparian zone soil
  path: data/habitats/terrestrial/riparian_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
scope:
  description: Coland soil beneath the maple, cool-season grass and switchgrass cover
    plots in one central Iowa riparian buffer, 1995.
  selection: The investigated plots were explicitly located within the streamside
    multi-species buffer along Bear Creek. Sampled material was in-place floodplain
    soil and undisturbed soil cores beside the rings. The independent field example
    does not establish source membership or a universal biochemical process.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e87336ed95
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_zone.yaml
  locator: Native identity and source attestation
  summary: The investigated plots were explicitly located within the streamside multi-species
    buffer along Bear Creek. Sampled material was in-place floodplain soil and undisturbed
    soil cores beside the rings. The independent field example does not establish
    source membership or a universal biochemical process.
  snapshot_sha256: 833f7db021501fea3a839c16bd65f4f3f7aa19117735935d87eddefa416bd783
  accessed_at: '2026-12-17T06:07:47.072044Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1023/A:1021344807285
  locator: Materials and methods, pp. 250–251, probe locations and infiltrometers
  summary: In 1995 Bharati and colleagues measured Coland soil in a streamside buffer
    established in 1990 along Bear Creek, Iowa. They selected one 44-m plot in each
    cover type and sampled eight subplots per period, blocked by day. The selected
    silver maple, cool-season grass filter and switchgrass locations were all inside
    the buffer.
  snapshot_sha256: c6867b2f43bec1c7a368d051458a443baff83b6b6e59fbb4c229c1908f76dcde
  accessed_at: '2026-12-17T06:07:47.072044Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/A:1021344807285
  locator: Figure 1, August bars, p. 252; 60-minute cumulative infiltration, p. 251
  summary: In August 1995, the mean cumulative water depth entering the soil over
    60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath the cool-season
    grass filter and 8 cm beneath switchgrass. These are Figure 1 bar-height estimates
    with SE bars, from eight randomly selected subplots per cover. The buffered sites
    used the same ponded double-ring method.
  snapshot_sha256: c6867b2f43bec1c7a368d051458a443baff83b6b6e59fbb4c229c1908f76dcde
  accessed_at: '2026-12-17T06:07:47.072044Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1023/A:1021344807285
  locator: Figure 1 switchgrass bars, p. 252, and seasonal comparison, p. 252
  summary: In the same switchgrass plot, mean 60-minute cumulative infiltration was
    approximately 27 cm in June, 8 cm in August and 20 cm in October–November 1995.
    Each visit sampled eight subplots at new positions within the plot. Figure 1 shows
    means with SE. The journal reports August lower than the other periods at P <
    0.05.
  snapshot_sha256: c6867b2f43bec1c7a368d051458a443baff83b6b6e59fbb4c229c1908f76dcde
  accessed_at: '2026-12-17T06:07:47.072044Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1023/A:1021344807285
  locator: Table 2, p. 255, August column; sample preparation, p. 251
  summary: In August the surface soil next to the infiltration rings had mean antecedent
    gravimetric water contents of 0.30 ± 0.04 beneath maple, 0.39 ± 0.03 beneath the
    cool-season grass filter and 0.40 ± 0.02 beneath switchgrass. Table 2 gives means
    ± SD for 0–7 cm cores. These gravimetric mass ratios were measured before the
    infiltration tests.
  snapshot_sha256: c6867b2f43bec1c7a368d051458a443baff83b6b6e59fbb4c229c1908f76dcde
  accessed_at: '2026-12-17T06:07:47.072044Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riparian_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bear-creek-riparian-soil-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bear-creek-riparian-soil-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bear-creek-riparian-soil-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Variation in ponded infiltration and antecedent moisture within an established
    riparian buffer
  outcome: supported
  summary: In 1995 Bharati and colleagues measured Coland soil in a streamside buffer
    established in 1990 along Bear Creek, Iowa. They selected one 44-m plot in each
    cover type and sampled eight subplots per period, blocked by day. The selected
    silver maple, cool-season grass filter and switchgrass locations were all inside
    the buffer. In August 1995, the mean cumulative water depth entering the soil
    over 60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath the
    cool-season grass filter and 8 cm beneath switchgrass. These are Figure 1 bar-height
    estimates with SE bars, from eight randomly selected subplots per cover. The buffered
    sites used the same ponded double-ring method. In the same switchgrass plot, mean
    60-minute cumulative infiltration was approximately 27 cm in June, 8 cm in August
    and 20 cm in October–November 1995. Each visit sampled eight subplots at new positions
    within the plot. Figure 1 shows means with SE. The journal reports August lower
    than the other periods at P < 0.05. In August the surface soil next to the infiltration
    rings had mean antecedent gravimetric water contents of 0.30 ± 0.04 beneath maple,
    0.39 ± 0.03 beneath the cool-season grass filter and 0.40 ± 0.02 beneath switchgrass.
    Table 2 gives means ± SD for 0–7 cm cores. These gravimetric mass ratios were
    measured before the infiltration tests.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: bear-creek-riparian-soil-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Bear Creek field study measures infiltration beneath three buffer vegetation
    covers
  description: In 1995 Bharati and colleagues measured Coland soil in a streamside
    buffer established in 1990 along Bear Creek, Iowa. They selected one 44-m plot
    in each cover type and sampled eight subplots per period, blocked by day. The
    selected silver maple, cool-season grass filter and switchgrass locations were
    all inside the buffer. In August 1995, the mean cumulative water depth entering
    the soil over 60 minutes was approximately 46 cm beneath silver maple, 20 cm beneath
    the cool-season grass filter and 8 cm beneath switchgrass. These are Figure 1
    bar-height estimates with SE bars, from eight randomly selected subplots per cover.
    The buffered sites used the same ponded double-ring method. In the same switchgrass
    plot, mean 60-minute cumulative infiltration was approximately 27 cm in June,
    8 cm in August and 20 cm in October–November 1995. Each visit sampled eight subplots
    at new positions within the plot. Figure 1 shows means with SE. The journal reports
    August lower than the other periods at P < 0.05. In August the surface soil next
    to the infiltration rings had mean antecedent gravimetric water contents of 0.30
    ± 0.04 beneath maple, 0.39 ± 0.03 beneath the cool-season grass filter and 0.40
    ± 0.02 beneath switchgrass. Table 2 gives means ± SD for 0–7 cm cores. These gravimetric
    mass ratios were measured before the infiltration tests.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three within-buffer comparisons of cumulative infiltration
    by cover, seasonal infiltration beneath switchgrass, and antecedent surface soil
    moisture.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier graphs and carry forward the native soil definition qualification
    and the source path.
  - Read Figure 1 and Table 2 against the original methods and distinguish eight subplots
    from independent cover plots, cumulative water depth from rate, and SE from SD.
  - Regenerate the one native owner, inspect added evidence and event bytes, and verify
    the strict committed source scan.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative study graph
limitations:
- One buffer in Story County was planted along nearly 1,000 m of stream. All three
  selected cover plots lie in that buffer. The maple zone was closest to the creek
  and switchgrass was planted farther upslope; the cool-season grass filter was former
  pasture left to grow after cattle removal. The vegetation types also differed in
  measured particle size, so their comparison combines vegetation, spatial position
  and use history.
- Figure 1 reports eight measurements per cover per period. The eight subplots measure
  spatial variability within one cover plot. Random allocation of cover to independent
  field units is not reported. The original trial also included cultivated and grazed
  comparison sites on adjacent farms, which are outside the three cover plots selected
  here.
- Cumulative infiltration in centimetres was calculated from ponded water-level changes
  in the double-ring infiltrometer over 60 minutes. It measures water entering the
  soil under this field test. No storm runoff, field-scale solute retention, unponded
  infiltration or saturated conductivity follows from these measurements. Each set
  of three nearby 0–7 cm cores is subsampling for soil density and antecedent moisture.
- Field gravimetric water content and ponded infiltration were measured separately.
  Suggested effects of roots, soil fauna or macropore networks were not experimentally
  isolated. The native definition’s broader redox and denitrification language was
  previously qualified and is outside this study.
- The author’s 1997 thesis reports related measurements from the same campaign, including
  separate crop-row and interrow observations. It does not provide an independent
  riparian field study. The plotted and tabulated numbers here follow the 2002 journal
  article.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T030001Z-john-day-riparian-soil-exclosures
  relationship: Roley studied responses to stream-water addition. The Middle Fork
    John Day study compared areas open and closed to livestock. The new case compares
    three perennial vegetation zones within a planted buffer and examines repeated
    seasonal infiltration in one switchgrass plot.
```
