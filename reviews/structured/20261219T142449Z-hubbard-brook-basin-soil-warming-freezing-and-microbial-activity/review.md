# Organic-horizon microbial biomass and activity after seasonal warming and winter freezing at Hubbard Brook

- Review: 20261219T142449Z-hubbard-brook-basin-soil-warming-freezing-and-microbial-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:23:02.341182Z
- Finished UTC: 2026-12-19T14:24:49.585834Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After four imposed winter freeze–thaw cycles, spring soil from the plots also warmed during the growing season had lower microbial biomass nitrogen in mid-May and lower potential respiration in early May than soil from the reference or warming-only plots. Potential net nitrogen mineralization showed no detectable treatment difference on any sampled date.

## Scope And Provenance

Organic-horizon soil in six forest plots at Hubbard Brook, in the Pemigewasset River drainage basin, New Hampshire.

Selection: The native GOLD drainage basin soil record covers soil in land draining to a common outlet. The Hubbard Brook Ecosystem Study locates the experimental forest in a valley draining to the Pemigewasset River. The six climate-treatment plots sample organic-horizon soil at one forested site. The primary study is independent of frozen GOLD membership and of the separate whole-catchment calcium experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 528cfc2b22c0620965dffdc43b621811b0fa8b3a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |

## Scientific And Domain Assessments

### Organic-horizon microbial biomass and activity after seasonal warming and winter freezing at Hubbard Brook

evidence: supported. Targets: habitatmech:GOLD.f3498a50c0.

After four imposed winter freeze–thaw cycles, spring soil from the plots also warmed during the growing season had lower microbial biomass nitrogen in mid-May and lower potential respiration in early May than soil from the reference or warming-only plots. Potential net nitrogen mineralization showed no detectable treatment difference on any sampled date.

## Findings

### F1: Seasonal field treatments changed spring biomass nitrogen and potential respiration in organic soil

minor / open / confirmed; issue key: hubbard-brook-basin-soil-warming-freezing-and-microbial-activity.

After four imposed winter freeze–thaw cycles, spring soil from the plots also warmed during the growing season had lower microbial biomass nitrogen in mid-May and lower potential respiration in early May than soil from the reference or warming-only plots. Potential net nitrogen mineralization showed no detectable treatment difference on any sampled date.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured plot climate, organic-soil microbial biomass and potential process responses, retaining all four earlier studies.

- Verify plot counts, horizon thickness and repeated sampling.
- Recheck the two spring figures, printed unit conflict, null mineralization test and peroxidase table.
- Regenerate the corpus and confirm preservation of all earlier material.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/drainage_basin_soil.yaml; Native identity and source attestation | supports | The native GOLD drainage basin soil record covers soil in land draining to a common outlet. The Hubbard Brook Ecosystem Study locates the experimental forest in a valley draining to the Pemigewasset River. The six climate-treatment plots sample organic-horizon soil at one forested site. The primary study is independent of frozen GOLD membership and of the separate whole-catchment calcium experiment. |
| E2 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 40–41, §§2.1–2.3 and Table 1 | supports | At the Hubbard Brook Experimental Forest six 11 × 13.5 m plots supplied two ambient references, two plots warmed by 5 °C during the snow-free season and two plots with the same warming plus four imposed freeze–thaw cycles per winter. Four organic-horizon portions per plot and visit spanned the full organic layer, 3–10 cm thick. Six visits yielded 144 portions in 2014 and four yielded 96 in 2015. Plots received the climate treatments; Table 1 separately gives pretreatment measurements. |
| E3 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 40–43, §§2.2, 2.6, 3.1 and Table 2 | supports | In reference, warmed and warmed-plus-freeze–thaw plots, respectively, median minimum winter soil temperatures were 0.01, −0.56 and −4.14 °C (groups b/b/a, overall P ≤ 0.001). Median maximum snow depth was 63.4, 55.8 and 22.2 cm (a/a/b, overall P ≤ 0.05). There were 0, 0 and 4 cycles per winter. Table 2 uses plot data from winters 2013–14 and 2014–15 and reports medians and interquartile ranges. |
| E4 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 41–44, §§2.4, 3.2, Table 3 and Figure 2a | supports | Mid-May points for reference, warmed and warmed-plus-freeze–thaw soil read approximately 320, 340 and 130 µg microbial biomass N g⁻¹ soil (Tukey a/a/b, means ± SD, two plots per treatment). Figure 2a shows no early-May separation and gives treatment × season P = 0.039. The authors describe an 85% spring decline through early May. That percentage is not the mid-May between-treatment contrast. Across dates Table 3 medians were 366.9, 369.2 and 327.4 µg N g⁻¹. |
| E5 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 41–44, §§2.5, 3.2, Table 3 and Figure 2c | supports | For organic soil collected in early May 2014 and assayed at 20 °C, potential microbial respiration was about 30% lower with growing-season warming plus winter freeze–thaw than in either reference or warmed-only soil (Tukey a/a/b). In September the reference exceeded both warmed groups (a/b/b). Figure 2c gives treatment × season P = 0.019 and labels the rate per day. Methods and Table 3 express the rate per hour; the Table 3 medians in reference/warmed/combined order were 11.3, 9.0 and 8.7 µg CO₂-C g⁻¹ soil h⁻¹. |
| E6 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 41–44, §§2.5, 3.2, Table 3 and Figure 2b | supports | Potential net nitrogen mineralization was estimated from the 28-day change in extractable ammonium plus nitrate at 20 °C in the soils collected during 2014. Medians for reference, warmed and combined arms were 1.5, 1.7 and 1.5 µg N g⁻¹ soil d⁻¹. No individual date showed an among-treatment difference. The seasonal effect was P = 0.010 while the treatment and treatment × season tests had P ≥ 0.05. |
| E7 | https://doi.org/10.1016/j.soilbio.2017.09.026; pp. 41–45, §§2.4, 3.2, Table 3 and Figure 4d | supports | Median potential peroxidase activity across collection dates was 1.3, 1.3 and 0.9 µmol L-DOPA g⁻¹ soil h⁻¹ in the reference, warmed and combined plots. Interquartile ranges were 0.9–1.8, 0.9–1.9 and 0.7–1.2 (groups a/a/b, overall P ≤ 0.001). This activity measures oxidation of the assay substrate by collected soil. It does not quantify loss of native soil organic carbon. |

## Limits And Additional Notes

- Two plots per treatment at one forest site received the climate treatments. The design did not include winter freeze–thaw alone. The combined versus warming-only comparison estimates the added winter intervention under growing-season warming. Snow removal and freezing co-occurred in the winter treatment.
- Each plot supplied four soil portions per visit. Repeated dates, portions and laboratory readings share their parent plots. Warming was applied in the field. Microbial biomass and potential process rates were measured in collected organic-horizon soil. Neither watershed export nor in situ ecosystem respiration was measured.
- The biomass timing and magnitude in the narrative differ from the plotted among-group comparison. The respiration axis in Figure 2c prints a daily unit while Methods, Table 3 and Figure 3a use an hourly unit. The dimensionless relative contrast is interpretable across those labels.
- Field warming and changing the temperature of a collected sample measure different responses. Soil moisture covaried with potential respiration; the study did not assign moisture independently.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T142449Z-hubbard-brook-basin-soil-warming-freezing-and-microbial-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Organic-horizon microbial biomass and activity after seasonal warming and winter
  freezing at Hubbard Brook
started_at: '2026-12-19T14:23:02.341182Z'
finished_at: '2026-12-19T14:24:49.585834Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the original field design, source material, tables,
    seasonal plot means, statistical comparisons, assay units and provenance.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After four imposed winter freeze–thaw cycles, spring soil from the plots
  also warmed during the growing season had lower microbial biomass nitrogen in mid-May
  and lower potential respiration in early May than soil from the reference or warming-only
  plots. Potential net nitrogen mineralization showed no detectable treatment difference
  on any sampled date.
source:
  git_revision: 528cfc2b22c0620965dffdc43b621811b0fa8b3a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: e185c7897eeea0657a944352b575844388349341de5ade3b92eeb44c31237165
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T025048Z-fernow-watershed-soil-leachate-cations/review.yaml
    sha256: b19b44120e85b002abb95be12984df37afd1bd20d484a8bd4aecc0c3a2f43d31
    role: context
targets:
- target_id: habitatmech:GOLD.f3498a50c0
  label: drainage basin soil
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
scope:
  description: Organic-horizon soil in six forest plots at Hubbard Brook, in the Pemigewasset
    River drainage basin, New Hampshire.
  selection: The native GOLD drainage basin soil record covers soil in land draining
    to a common outlet. The Hubbard Brook Ecosystem Study locates the experimental
    forest in a valley draining to the Pemigewasset River. The six climate-treatment
    plots sample organic-horizon soil at one forested site. The primary study is independent
    of frozen GOLD membership and of the separate whole-catchment calcium experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f3498a50c0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD drainage basin soil record covers soil in land draining
    to a common outlet. The Hubbard Brook Ecosystem Study locates the experimental
    forest in a valley draining to the Pemigewasset River. The six climate-treatment
    plots sample organic-horizon soil at one forested site. The primary study is independent
    of frozen GOLD membership and of the separate whole-catchment calcium experiment.
  snapshot_sha256: e185c7897eeea0657a944352b575844388349341de5ade3b92eeb44c31237165
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 40–41, §§2.1–2.3 and Table 1
  summary: At the Hubbard Brook Experimental Forest six 11 × 13.5 m plots supplied
    two ambient references, two plots warmed by 5 °C during the snow-free season and
    two plots with the same warming plus four imposed freeze–thaw cycles per winter.
    Four organic-horizon portions per plot and visit spanned the full organic layer,
    3–10 cm thick. Six visits yielded 144 portions in 2014 and four yielded 96 in
    2015. Plots received the climate treatments; Table 1 separately gives pretreatment
    measurements.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 40–43, §§2.2, 2.6, 3.1 and Table 2
  summary: In reference, warmed and warmed-plus-freeze–thaw plots, respectively, median
    minimum winter soil temperatures were 0.01, −0.56 and −4.14 °C (groups b/b/a,
    overall P ≤ 0.001). Median maximum snow depth was 63.4, 55.8 and 22.2 cm (a/a/b,
    overall P ≤ 0.05). There were 0, 0 and 4 cycles per winter. Table 2 uses plot
    data from winters 2013–14 and 2014–15 and reports medians and interquartile ranges.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 41–44, §§2.4, 3.2, Table 3 and Figure 2a
  summary: Mid-May points for reference, warmed and warmed-plus-freeze–thaw soil read
    approximately 320, 340 and 130 µg microbial biomass N g⁻¹ soil (Tukey a/a/b, means
    ± SD, two plots per treatment). Figure 2a shows no early-May separation and gives
    treatment × season P = 0.039. The authors describe an 85% spring decline through
    early May. That percentage is not the mid-May between-treatment contrast. Across
    dates Table 3 medians were 366.9, 369.2 and 327.4 µg N g⁻¹.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 41–44, §§2.5, 3.2, Table 3 and Figure 2c
  summary: For organic soil collected in early May 2014 and assayed at 20 °C, potential
    microbial respiration was about 30% lower with growing-season warming plus winter
    freeze–thaw than in either reference or warmed-only soil (Tukey a/a/b). In September
    the reference exceeded both warmed groups (a/b/b). Figure 2c gives treatment ×
    season P = 0.019 and labels the rate per day. Methods and Table 3 express the
    rate per hour; the Table 3 medians in reference/warmed/combined order were 11.3,
    9.0 and 8.7 µg CO₂-C g⁻¹ soil h⁻¹.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 41–44, §§2.5, 3.2, Table 3 and Figure 2b
  summary: Potential net nitrogen mineralization was estimated from the 28-day change
    in extractable ammonium plus nitrate at 20 °C in the soils collected during 2014.
    Medians for reference, warmed and combined arms were 1.5, 1.7 and 1.5 µg N g⁻¹
    soil d⁻¹. No individual date showed an among-treatment difference. The seasonal
    effect was P = 0.010 while the treatment and treatment × season tests had P ≥
    0.05.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.09.026
  locator: pp. 41–45, §§2.4, 3.2, Table 3 and Figure 4d
  summary: Median potential peroxidase activity across collection dates was 1.3, 1.3
    and 0.9 µmol L-DOPA g⁻¹ soil h⁻¹ in the reference, warmed and combined plots.
    Interquartile ranges were 0.9–1.8, 0.9–1.9 and 0.7–1.2 (groups a/a/b, overall
    P ≤ 0.001). This activity measures oxidation of the assay substrate by collected
    soil. It does not quantify loss of native soil organic carbon.
  snapshot_sha256: bdc3eefa382a9b3415e654818f8c4308edcaf2d06011221f621d164e46761ced
  accessed_at: '2026-12-19T14:24:49.585834Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/drainage_basin_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hubbard-brook-basin-soil-warming-freezing-and-microbial-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hubbard-brook-basin-soil-warming-freezing-and-microbial-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/hubbard-brook-basin-soil-warming-freezing-and-microbial-activity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Organic-horizon microbial biomass and activity after seasonal warming and
    winter freezing at Hubbard Brook
  outcome: supported
  summary: After four imposed winter freeze–thaw cycles, spring soil from the plots
    also warmed during the growing season had lower microbial biomass nitrogen in
    mid-May and lower potential respiration in early May than soil from the reference
    or warming-only plots. Potential net nitrogen mineralization showed no detectable
    treatment difference on any sampled date.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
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
  issue_key: hubbard-brook-basin-soil-warming-freezing-and-microbial-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Seasonal field treatments changed spring biomass nitrogen and potential respiration
    in organic soil
  description: After four imposed winter freeze–thaw cycles, spring soil from the
    plots also warmed during the growing season had lower microbial biomass nitrogen
    in mid-May and lower potential respiration in early May than soil from the reference
    or warming-only plots. Potential net nitrogen mineralization showed no detectable
    treatment difference on any sampled date.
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
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured plot climate, organic-soil microbial biomass and potential
    process responses, retaining all four earlier studies.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify plot counts, horizon thickness and repeated sampling.
  - Recheck the two spring figures, printed unit conflict, null mineralization test
    and peroxidase table.
  - Regenerate the corpus and confirm preservation of all earlier material.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
limitations:
- Two plots per treatment at one forest site received the climate treatments. The
  design did not include winter freeze–thaw alone. The combined versus warming-only
  comparison estimates the added winter intervention under growing-season warming.
  Snow removal and freezing co-occurred in the winter treatment.
- Each plot supplied four soil portions per visit. Repeated dates, portions and laboratory
  readings share their parent plots. Warming was applied in the field. Microbial biomass
  and potential process rates were measured in collected organic-horizon soil. Neither
  watershed export nor in situ ecosystem respiration was measured.
- The biomass timing and magnitude in the narrative differ from the plotted among-group
  comparison. The respiration axis in Figure 2c prints a daily unit while Methods,
  Table 3 and Figure 3a use an hourly unit. The dimensionless relative contrast is
  interpretable across those labels.
- Field warming and changing the temperature of a collected sample measure different
  responses. Soil moisture covaried with potential respiration; the study did not
  assign moisture independently.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T025048Z-fernow-watershed-soil-leachate-cations
  relationship: follows_up
```
