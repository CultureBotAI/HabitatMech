# Review paired soil-community respiration and biomass estimates in Zürich gardens

- Review: 20261219T040602Z-zurich-garden-soil-respiration-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:04:53.192361Z
- Finished UTC: 2026-12-19T04:06:02.234012Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil from 170 garden plots released more CO₂-C on average with glucose or cysteine than with water in a paired laboratory assay. Grass plots had lower basal respiration and higher microbial biomass C than vegetable beds in the field survey.

## Scope And Provenance

Tresch et al., Methods §2.1 and Table S1. In March 2015 the investigators sampled two plots in each of 85 Zürich gardens. Five 0–20 cm soil cores formed one composite per plot, yielding 170 field samples from 42 allotment and 43 home gardens. The plots comprised 47 vegetable beds, 52 perennial flower or berry plots and 71 grass plots. Tresch et al., Methods §2.4 and Table S2. Each plot composite supplied soil for a five-hour carbon-substrate assay with a water-only reference. Each condition had five technical repeats per plot. Colorimetric observations calibrated against CO₂ evolution yielded the respiratory estimates. The carbon sources contributing to the total gas evolved remained unresolved.

Selection: Tresch and colleagues sampled the soils of 42 allotment and 43 home gardens in Zürich. These field observations concern garden environments independently of the two PREGO text-mined associations on the record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e4a3ce74aa5377f012b72f65f970321e710c154.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000011 | data/habitats/terrestrial/garden.yaml | generated | garden |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000011 | The native validation passed. |
| overlay | passed | True | ENVO:00000011 | The native validation passed. |
| strict | passed | True | ENVO:00000011 | The native validation passed. |

## Scientific And Domain Assessments

### Plot-matched soil CO₂ release after carbon inputs and biomass C differences across garden plots

evidence: supported. Targets: ENVO:00000011.

Table S4 and raw_data.csv, Gluc and H2O. Mean ± SE across 170 plot composites was 5.67 ± 0.09 with glucose and 2.06 ± 0.08 with water, in µg CO₂-C per g soil per hour. Matching the two entries within each plot gives a mean increase of 3.6055 in those units. Glucose gave a higher rate in 169 plots and a lower rate in one. These are descriptive comparisons. Table S4 and raw_data.csv, Cys and H2O. Cysteine gave 2.56 ± 0.08 versus 2.06 ± 0.08 µg CO₂-C per g soil per hour with water, means ± SE across 170 plots. The mean within-plot difference was +0.4979. Cysteine gave a higher rate in 139 plots and a lower rate in 31. These comparisons use plot-matched material. Tresch et al., A Gardener’s Influence on Urban Soil Quality, Table 3. Vegetable, perennial herbaceous and grass plots had mean basal rates of 0.27 ± 0.02, 0.24 ± 0.02 and 0.22 ± 0.01 µg CO₂-C per g soil per hour, respectively. Compared with vegetable beds, the grass estimate was −0.05 ± 0.02 (P = 0.02). The herbaceous comparison had P = 0.44. Garden identity was a random effect, and garden type and urban warming were covariates. Plot use was observed in the field.

## Findings

### F1: The garden record lacks direct measurements of soil community respiration

minor / open / confirmed; issue key: zurich-garden-soil-respiration-and-microbial-biomass.

The two existing studies establish soil water, nutrient and density outcomes. The Zürich plot-matched substrate experiment and field survey supply direct respiration and biomass comparisons.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Zürich garden survey with the matched substrate comparisons, basal and cumulative release, and field plot-use models.

- Verify the garden, plot and pooled-core counts in the source CSV and primary study.
- Reproduce paired substrate versus water estimates and the separate one-week rate and four-week cumulative measurements.
- Check the field model estimates and the differences in biomass summaries between the two reports.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000011; Native garden record, two PREGO assertions and two existing field graphs. | supports | Tresch and colleagues sampled the soils of 42 allotment and 43 home gardens in Zürich. These field observations concern garden environments independently of the two PREGO text-mined associations on the record. |
| E2 | DOI:10.3389/fenvs.2018.00136; Study design and biological indicators, §§2.1 and 2.4. | supports | Tresch et al., Methods §2.1 and Table S1. In March 2015 the investigators sampled two plots in each of 85 Zürich gardens. Five 0–20 cm soil cores formed one composite per plot, yielding 170 field samples from 42 allotment and 43 home gardens. The plots comprised 47 vegetable beds, 52 perennial flower or berry plots and 71 grass plots. |
| E3 | DOI:10.3389/fenvs.2018.00136; Publisher Supplementary Material, Tables S1, S2, S4, S6. | supports | Tresch et al., Methods §2.4 and Table S2. Each plot composite supplied soil for a five-hour carbon-substrate assay with a water-only reference. Each condition had five technical repeats per plot. Colorimetric observations calibrated against CO₂ evolution yielded the respiratory estimates. The carbon sources contributing to the total gas evolved remained unresolved. Methods §2.4, Table S4, raw_data.csv columns basal_respiration and Cmin. In a separate incubation the one-week basal rate averaged 0.237 µg CO₂-C per g soil per hour. Four-week cumulative mineralization averaged 0.153 g CO₂-C per kg soil (170 plot composites). The water-only value of 2.06 belongs to the five-hour substrate panel. |
| E4 | DOI:10.3389/fenvs.2018.00136; Data Sheet 2 / R_project / raw_data.csv, Gluc, Cys, H2O, basal_respiration, Cmin and Cmic. | supports | Table S4 and raw_data.csv, Gluc and H2O. Mean ± SE across 170 plot composites was 5.67 ± 0.09 with glucose and 2.06 ± 0.08 with water, in µg CO₂-C per g soil per hour. Matching the two entries within each plot gives a mean increase of 3.6055 in those units. Glucose gave a higher rate in 169 plots and a lower rate in one. These are descriptive comparisons. Table S4 and raw_data.csv, Cys and H2O. Cysteine gave 2.56 ± 0.08 versus 2.06 ± 0.08 µg CO₂-C per g soil per hour with water, means ± SE across 170 plots. The mean within-plot difference was +0.4979. Cysteine gave a higher rate in 139 plots and a lower rate in 31. These comparisons use plot-matched material. |
| E5 | DOI:10.3389/fenvs.2018.00025; Table 3 and its mixed-model footnote, grass and herbaceous contrasts. | supports | Tresch et al., A Gardener’s Influence on Urban Soil Quality, Table 3. Vegetable, perennial herbaceous and grass plots had mean basal rates of 0.27 ± 0.02, 0.24 ± 0.02 and 0.22 ± 0.01 µg CO₂-C per g soil per hour, respectively. Compared with vegetable beds, the grass estimate was −0.05 ± 0.02 (P = 0.02). The herbaceous comparison had P = 0.44. Garden identity was a random effect, and garden type and urban warming were covariates. Plot use was observed in the field. Tresch et al., A Gardener’s Influence on Urban Soil Quality, Table 3. Mean microbial biomass C estimated by fumigation and extraction was 713.06 ± 41.4, 796.28 ± 36.9 and 888.72 ± 34.1 mg/kg in vegetable, perennial herbaceous and grass plots. The estimated grass–vegetable difference was +157.13 ± 47.07 mg/kg (P = 0.01). The herbaceous comparison had P = 0.15. In the later raw-data release, arithmetic means for the three cover groups were 687.02, 790.84 and 901.30 mg/kg. Both reports concern the same survey. |

## Limits And Additional Notes

- Each garden supplied two field plots. The five technical repeats per assay condition and five pooled soil cores per plot were subsamples.
- Gas evolution was measured ex situ. The response unit is printed per g soil without a dry or wet mass qualifier. The assays give total CO₂ evolution without isotope-specific partitioning of the added carbon.
- The mixed models concern observed plot use. The data paper and the comparison publication summarize one survey and give different absolute biomass C means for its plot-use groups.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T040602Z-zurich-garden-soil-respiration-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Review paired soil-community respiration and biomass estimates in Zürich gardens
started_at: '2026-12-19T04:04:53.192361Z'
finished_at: '2026-12-19T04:06:02.234012Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Recomputed the plot-matched glucose, cysteine and water observations
    from the investigators’ archive and checked them against original supplementary
    tables, the two publications and an independent numerical reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil from 170 garden plots released more CO₂-C on average with glucose or
  cysteine than with water in a paired laboratory assay. Grass plots had lower basal
  respiration and higher microbial biomass C than vegetable beds in the field survey.
source:
  git_revision: 8e4a3ce74aa5377f012b72f65f970321e710c154
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/garden.yaml
    sha256: 816a82536a3e79c822d1370d50c8ade5b76f8e38107ca32042262ecea943c72c
    role: target
  - path: reviews/structured/20261216T170708Z-brooklyn-botanic-garden-mulch/review.yaml
    sha256: bf658ca2908a0e51d33d3ab736b312491f47e58502488063803fd24481120f9f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000011
  label: garden
  path: data/habitats/terrestrial/garden.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
scope:
  description: Tresch et al., Methods §2.1 and Table S1. In March 2015 the investigators
    sampled two plots in each of 85 Zürich gardens. Five 0–20 cm soil cores formed
    one composite per plot, yielding 170 field samples from 42 allotment and 43 home
    gardens. The plots comprised 47 vegetable beds, 52 perennial flower or berry plots
    and 71 grass plots. Tresch et al., Methods §2.4 and Table S2. Each plot composite
    supplied soil for a five-hour carbon-substrate assay with a water-only reference.
    Each condition had five technical repeats per plot. Colorimetric observations
    calibrated against CO₂ evolution yielded the respiratory estimates. The carbon
    sources contributing to the total gas evolved remained unresolved.
  selection: Tresch and colleagues sampled the soils of 42 allotment and 43 home gardens
    in Zürich. These field observations concern garden environments independently
    of the two PREGO text-mined associations on the record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000011
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000011
  locator: Native garden record, two PREGO assertions and two existing field graphs.
  summary: Tresch and colleagues sampled the soils of 42 allotment and 43 home gardens
    in Zürich. These field observations concern garden environments independently
    of the two PREGO text-mined associations on the record.
  snapshot_sha256: 816a82536a3e79c822d1370d50c8ade5b76f8e38107ca32042262ecea943c72c
  accessed_at: '2026-12-19T04:06:02.234012Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3389/fenvs.2018.00136
  locator: Study design and biological indicators, §§2.1 and 2.4.
  summary: Tresch et al., Methods §2.1 and Table S1. In March 2015 the investigators
    sampled two plots in each of 85 Zürich gardens. Five 0–20 cm soil cores formed
    one composite per plot, yielding 170 field samples from 42 allotment and 43 home
    gardens. The plots comprised 47 vegetable beds, 52 perennial flower or berry plots
    and 71 grass plots.
  snapshot_sha256: 29bdd4cbf64d5f4897e94a8b2df4d6e92a3ceee6a8e9af4d750b19b23311cd1d
  accessed_at: '2026-12-19T04:06:02.234012Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3389/fenvs.2018.00136
  locator: Publisher Supplementary Material, Tables S1, S2, S4, S6.
  summary: Tresch et al., Methods §2.4 and Table S2. Each plot composite supplied
    soil for a five-hour carbon-substrate assay with a water-only reference. Each
    condition had five technical repeats per plot. Colorimetric observations calibrated
    against CO₂ evolution yielded the respiratory estimates. The carbon sources contributing
    to the total gas evolved remained unresolved. Methods §2.4, Table S4, raw_data.csv
    columns basal_respiration and Cmin. In a separate incubation the one-week basal
    rate averaged 0.237 µg CO₂-C per g soil per hour. Four-week cumulative mineralization
    averaged 0.153 g CO₂-C per kg soil (170 plot composites). The water-only value
    of 2.06 belongs to the five-hour substrate panel.
  snapshot_sha256: 9dafda31a6ed6b6f6586b75c79432cfd259586a4be5a3f209b6beee00c7ff982
  accessed_at: '2026-12-19T04:06:02.234012Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3389/fenvs.2018.00136
  locator: Data Sheet 2 / R_project / raw_data.csv, Gluc, Cys, H2O, basal_respiration,
    Cmin and Cmic.
  summary: Table S4 and raw_data.csv, Gluc and H2O. Mean ± SE across 170 plot composites
    was 5.67 ± 0.09 with glucose and 2.06 ± 0.08 with water, in µg CO₂-C per g soil
    per hour. Matching the two entries within each plot gives a mean increase of 3.6055
    in those units. Glucose gave a higher rate in 169 plots and a lower rate in one.
    These are descriptive comparisons. Table S4 and raw_data.csv, Cys and H2O. Cysteine
    gave 2.56 ± 0.08 versus 2.06 ± 0.08 µg CO₂-C per g soil per hour with water, means
    ± SE across 170 plots. The mean within-plot difference was +0.4979. Cysteine gave
    a higher rate in 139 plots and a lower rate in 31. These comparisons use plot-matched
    material.
  snapshot_sha256: dea22fbced2ca0be2e6b6098c2eefdfa85768a30b0569257f83ba2f21ee6b433
  accessed_at: '2026-12-19T04:06:02.234012Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.3389/fenvs.2018.00025
  locator: Table 3 and its mixed-model footnote, grass and herbaceous contrasts.
  summary: Tresch et al., A Gardener’s Influence on Urban Soil Quality, Table 3. Vegetable,
    perennial herbaceous and grass plots had mean basal rates of 0.27 ± 0.02, 0.24
    ± 0.02 and 0.22 ± 0.01 µg CO₂-C per g soil per hour, respectively. Compared with
    vegetable beds, the grass estimate was −0.05 ± 0.02 (P = 0.02). The herbaceous
    comparison had P = 0.44. Garden identity was a random effect, and garden type
    and urban warming were covariates. Plot use was observed in the field. Tresch
    et al., A Gardener’s Influence on Urban Soil Quality, Table 3. Mean microbial
    biomass C estimated by fumigation and extraction was 713.06 ± 41.4, 796.28 ± 36.9
    and 888.72 ± 34.1 mg/kg in vegetable, perennial herbaceous and grass plots. The
    estimated grass–vegetable difference was +157.13 ± 47.07 mg/kg (P = 0.01). The
    herbaceous comparison had P = 0.15. In the later raw-data release, arithmetic
    means for the three cover groups were 687.02, 790.84 and 901.30 mg/kg. Both reports
    concern the same survey.
  snapshot_sha256: 1c1b2b5b8c6506844945de2f47ddafb83885fde2ea402707cabb5e94494855d9
  accessed_at: '2026-12-19T04:06:02.234012Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zurich-garden-soil-respiration-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zurich-garden-soil-respiration-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/zurich-garden-soil-respiration-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Plot-matched soil CO₂ release after carbon inputs and biomass C differences
    across garden plots
  outcome: supported
  summary: Table S4 and raw_data.csv, Gluc and H2O. Mean ± SE across 170 plot composites
    was 5.67 ± 0.09 with glucose and 2.06 ± 0.08 with water, in µg CO₂-C per g soil
    per hour. Matching the two entries within each plot gives a mean increase of 3.6055
    in those units. Glucose gave a higher rate in 169 plots and a lower rate in one.
    These are descriptive comparisons. Table S4 and raw_data.csv, Cys and H2O. Cysteine
    gave 2.56 ± 0.08 versus 2.06 ± 0.08 µg CO₂-C per g soil per hour with water, means
    ± SE across 170 plots. The mean within-plot difference was +0.4979. Cysteine gave
    a higher rate in 139 plots and a lower rate in 31. These comparisons use plot-matched
    material. Tresch et al., A Gardener’s Influence on Urban Soil Quality, Table 3.
    Vegetable, perennial herbaceous and grass plots had mean basal rates of 0.27 ±
    0.02, 0.24 ± 0.02 and 0.22 ± 0.01 µg CO₂-C per g soil per hour, respectively.
    Compared with vegetable beds, the grass estimate was −0.05 ± 0.02 (P = 0.02).
    The herbaceous comparison had P = 0.44. Garden identity was a random effect, and
    garden type and urban warming were covariates. Plot use was observed in the field.
  target_ids:
  - ENVO:00000011
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: zurich-garden-soil-respiration-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The garden record lacks direct measurements of soil community respiration
  description: The two existing studies establish soil water, nutrient and density
    outcomes. The Zürich plot-matched substrate experiment and field survey supply
    direct respiration and biomass comparisons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00000011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Zürich garden survey with the matched substrate comparisons,
    basal and cumulative release, and field plot-use models.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the garden, plot and pooled-core counts in the source CSV and primary study.
  - Reproduce paired substrate versus water estimates and the separate one-week rate
    and four-week cumulative measurements.
  - Check the field model estimates and the differences in biomass summaries between
    the two reports.
  target_ids:
  - ENVO:00000011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
limitations:
- Each garden supplied two field plots. The five technical repeats per assay condition
  and five pooled soil cores per plot were subsamples.
- Gas evolution was measured ex situ. The response unit is printed per g soil without
  a dry or wet mass qualifier. The assays give total CO₂ evolution without isotope-specific
  partitioning of the added carbon.
- The mixed models concern observed plot use. The data paper and the comparison publication
  summarize one survey and give different absolute biomass C means for its plot-use
  groups.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T170708Z-brooklyn-botanic-garden-mulch
  relationship: Adds community measurements from the Zürich garden survey to the earlier
    Brooklyn soil-moisture and Wisley soil-chemistry studies.
```
