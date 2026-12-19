# Nitrogen addition altered microbial nitrogen turnover and autumn respired carbon isotopes in a temperate forest A horizon

- Review: 20261219T022736Z-zobelboden-forest-a-horizon-nitrogen-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:26:08.351963Z
- Finished UTC: 2026-12-19T02:27:36.513325Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a spruce forest at Zöbelboden, field nitrogen addition increased gross nitrification across sampling dates. Effects on gross ammonification varied with sampling date and statistical model. Nitrogen addition also changed the autumn isotope composition of carbon dioxide released by sampled A-horizon soil, while the treatment comparison for laboratory respiration rates was nonsignificant.

## Scope And Provenance

Hood-Nowotny et al. identified and sampled the organo-mineral A horizon beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition plot. These are independently documented examples of the temperate forest A horizon. Gross nitrogen rates are estimates from tracer dilution and negative estimates were recoded to zero. The respiration rate uses mass of CO₂ per dry mass of soil per hour. Its isotope ratio is per mil relative to VPDB. The experiment represents one forest stand. It did not partition changes in respired carbon among source organisms.

Selection: Hood-Nowotny et al. identified and sampled the organo-mineral A horizon beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition plot. These are independently documented examples of the temperate forest A horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8f83e9e7af704b2d5b68e984f884cf59f0f4a39d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen addition altered microbial nitrogen turnover and autumn respired carbon isotopes in a temperate forest A horizon

evidence: supported. Targets: habitatmech:GOLD.673a4b9b7b.

Methods. Five randomized blocks in a single temperate spruce stand contained one water-only and one nitrogen-addition plot apiece. The authors applied 80–100 kg N per hectare per year equivalent. They assayed the organo-mineral A horizon after moving aside the O horizon. Table 5. Gross nitrification in summer 2017 was 2.48 ± 0.82 and 27.29 ± 7.11 µg N per g dry soil per day in control and nitrogen-addition plots, respectively (SE, date-specific P &lt; 0.01). The across-date block-random-effect test gave P = 0.04. Spring means 10.52 and 3.68 ran in the other direction without a significant contrast. Table 5. Control and nitrogen plots gave 66.57 ± 15.55 and 31.48 ± 10.33 µg N per g dry soil per day in summer 2016 (SE, P &lt; 0.01). In spring 2017 means were 19.50 and 37.39 with no significant difference. The overall treatment comparison gave P &lt; 0.05 in the linear analysis and P = 0.066 with block as a random effect. Figure 4. In A-horizon material from the nitrogen plots the β-glucosidase and exochitinase activity bars reached about 36% and 26% of the control, respectively. The figure marks P &lt; 0.01 and P &lt; 0.001 in the respective treatment comparisons (five blocks). The ordinate shows relative activity in an assay with added substrate. Table 2. Autumn control and nitrogen means were 21.6 ± 2.8 and 14.9 ± 2.8 µg CO₂ per g dry soil per hour. Summer means were 12.0 ± 2.9 and 13.6 ± 2.6 in the same units (SEM, five blocks, two years averaged). Rates differed by season. The authors detected no treatment or year effect on the rate. Table 2 and Figure 3. Autumn respired δ¹³C in the control and nitrogen groups was −27.7 ± 0.3‰ and −26.8 ± 0.3‰ VPDB (SEM, P = 0.023). Summer means were −26.7 ± 0.3‰ and −27.1 ± 0.3‰ with no detected treatment difference. The isotope shift and the amount of CO₂ produced were measured separately.

## Findings

### F1: The forest A-horizon studies omit nitrogen-addition effects on microbial nitrogen turnover and respiratory carbon

minor / open / confirmed; issue key: zobelboden-forest-a-horizon-nitrogen-and-respiration.

The retained studies cover liming, dissolved carbon, field structure and a separate laboratory gas disappearance experiment. These field plots provide distinct measurements of gross nitrogen process rates and A-horizon respiration.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured forest A-horizon responses to prolonged nitrogen addition.

- Retain the source path, existing graphs and zero-count omission.
- Separate isotope-derived field nitrogen rates from laboratory enzyme activity, CO₂ production and isotope ratios.
- Preserve the treatment and seasonal nulls, block replication, and sensitivity to statistical model.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.673a4b9b7b; Native temperate forest mineral A horizon. | supports | Hood-Nowotny et al. identified and sampled the organo-mineral A horizon beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition plot. These are independently documented examples of the temperate forest A horizon. |
| E2 | DOI:10.1088/2515-7620/abe8c7; Hood-Nowotny et al., Methods, Tables 2 and 5 and Figures 3–6. | supports | In a spruce forest at Zöbelboden, field nitrogen addition increased gross nitrification across sampling dates. Effects on gross ammonification varied with sampling date and statistical model. Nitrogen addition also changed the autumn isotope composition of carbon dioxide released by sampled A-horizon soil, while the treatment comparison for laboratory respiration rates was nonsignificant. |
| E3 | DOI:10.1088/2515-7620/abe8c7; Figure 4 and Results on printed page 7. | supports | Activities are percent of the controls, with SEM. Respiration in the excised A soil had a seasonal effect, with a nonsignificant treatment effect. |
| E4 | DOI:10.1088/2515-7620/abe8c7; Table 5 and accompanying field process Results. | supports | One 1 m² plot per arm in each of five randomized blocks received nitrogen with irrigation or the same irrigation water alone since 2010. In 2016–17 they measured in-situ gross nitrogen turnover from isotope pool dilution and measured respiration separately in field-moist A-horizon soil in the laboratory. Subsamples and repeated seasons shared field plots. |
| E5 | reviews/structured/20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/review.yaml; Allegheny hardwood A-horizon lime study. | supports | The prior study followed solid mass, stocks and mineral chemistry. This experiment followed microbial process rates. |

## Limits And Additional Notes

- Gross nitrogen rates are estimates from tracer dilution and negative estimates were recoded to zero. The respiration rate uses mass of CO₂ per dry mass of soil per hour. Its isotope ratio is per mil relative to VPDB. The experiment represents one forest stand. It did not partition changes in respired carbon among source organisms.
- One 1 m² plot per arm in each of five randomized blocks received nitrogen with irrigation or the same irrigation water alone since 2010. In 2016–17 they measured in-situ gross nitrogen turnover from isotope pool dilution and measured respiration separately in field-moist A-horizon soil in the laboratory. Subsamples and repeated seasons shared field plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T022736Z-zobelboden-forest-a-horizon-nitrogen-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Nitrogen addition altered microbial nitrogen turnover and autumn respired carbon
  isotopes in a temperate forest A horizon
started_at: '2026-12-19T02:26:08.351963Z'
finished_at: '2026-12-19T02:27:36.513325Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the full original and figures. A second reader independently
    checked field material, plot replication, Table 2 rates and autumn isotope results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a spruce forest at Zöbelboden, field nitrogen addition increased gross
  nitrification across sampling dates. Effects on gross ammonification varied with
  sampling date and statistical model. Nitrogen addition also changed the autumn isotope
  composition of carbon dioxide released by sampled A-horizon soil, while the treatment
  comparison for laboratory respiration rates was nonsignificant.
source:
  git_revision: 8f83e9e7af704b2d5b68e984f884cf59f0f4a39d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: 0325ff1777d3ecc51b30f05e7265e63a96c2280759ec76a2a52e45a5291b2844
    role: target
  - path: reviews/structured/20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/review.yaml
    sha256: 17afb1a4c3a27e4cf4ca5bcd70ed859576002a136bfb61ebea772ccb0d603165
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Hood-Nowotny et al. identified and sampled the organo-mineral A horizon
    beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern
    Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition
    plot. These are independently documented examples of the temperate forest A horizon.
    Gross nitrogen rates are estimates from tracer dilution and negative estimates
    were recoded to zero. The respiration rate uses mass of CO₂ per dry mass of soil
    per hour. Its isotope ratio is per mil relative to VPDB. The experiment represents
    one forest stand. It did not partition changes in respired carbon among source
    organisms.
  selection: Hood-Nowotny et al. identified and sampled the organo-mineral A horizon
    beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern
    Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition
    plot. These are independently documented examples of the temperate forest A horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.673a4b9b7b
  locator: Native temperate forest mineral A horizon.
  summary: Hood-Nowotny et al. identified and sampled the organo-mineral A horizon
    beneath the litter-dominated O horizon of a spruce forest in the Austrian Northern
    Limestone Alps. Five field blocks each contained a water-only plot and a nitrogen-addition
    plot. These are independently documented examples of the temperate forest A horizon.
  snapshot_sha256: 0325ff1777d3ecc51b30f05e7265e63a96c2280759ec76a2a52e45a5291b2844
  accessed_at: '2026-12-19T02:27:36.513325Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1088/2515-7620/abe8c7
  locator: Hood-Nowotny et al., Methods, Tables 2 and 5 and Figures 3–6.
  summary: In a spruce forest at Zöbelboden, field nitrogen addition increased gross
    nitrification across sampling dates. Effects on gross ammonification varied with
    sampling date and statistical model. Nitrogen addition also changed the autumn
    isotope composition of carbon dioxide released by sampled A-horizon soil, while
    the treatment comparison for laboratory respiration rates was nonsignificant.
  snapshot_sha256: 8d429966079bccbf5e478443ad624f31d8ec8a26cee08426ad242fc93265de93
  accessed_at: '2026-12-19T02:27:36.513325Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1088/2515-7620/abe8c7
  locator: Figure 4 and Results on printed page 7.
  summary: Activities are percent of the controls, with SEM. Respiration in the excised
    A soil had a seasonal effect, with a nonsignificant treatment effect.
  snapshot_sha256: 4065ad5d808b7eb52d9bdbf4f0b64f4c2dde94b356414fd158d202c922c84298
  accessed_at: '2026-12-19T02:27:36.513325Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1088/2515-7620/abe8c7
  locator: Table 5 and accompanying field process Results.
  summary: One 1 m² plot per arm in each of five randomized blocks received nitrogen
    with irrigation or the same irrigation water alone since 2010. In 2016–17 they
    measured in-situ gross nitrogen turnover from isotope pool dilution and measured
    respiration separately in field-moist A-horizon soil in the laboratory. Subsamples
    and repeated seasons shared field plots.
  snapshot_sha256: 2f117387b59f86ea7c958f19f0445bda10a75fd452f931ff9223f9264592839a
  accessed_at: '2026-12-19T02:27:36.513325Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium/review.yaml
  locator: Allegheny hardwood A-horizon lime study.
  summary: The prior study followed solid mass, stocks and mineral chemistry. This
    experiment followed microbial process rates.
  snapshot_sha256: 17afb1a4c3a27e4cf4ca5bcd70ed859576002a136bfb61ebea772ccb0d603165
  accessed_at: '2026-12-19T02:27:36.513325Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/zobelboden-forest-a-horizon-nitrogen-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/zobelboden-forest-a-horizon-nitrogen-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/zobelboden-forest-a-horizon-nitrogen-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen addition altered microbial nitrogen turnover and autumn respired
    carbon isotopes in a temperate forest A horizon
  outcome: supported
  summary: Methods. Five randomized blocks in a single temperate spruce stand contained
    one water-only and one nitrogen-addition plot apiece. The authors applied 80–100
    kg N per hectare per year equivalent. They assayed the organo-mineral A horizon
    after moving aside the O horizon. Table 5. Gross nitrification in summer 2017
    was 2.48 ± 0.82 and 27.29 ± 7.11 µg N per g dry soil per day in control and nitrogen-addition
    plots, respectively (SE, date-specific P < 0.01). The across-date block-random-effect
    test gave P = 0.04. Spring means 10.52 and 3.68 ran in the other direction without
    a significant contrast. Table 5. Control and nitrogen plots gave 66.57 ± 15.55
    and 31.48 ± 10.33 µg N per g dry soil per day in summer 2016 (SE, P < 0.01). In
    spring 2017 means were 19.50 and 37.39 with no significant difference. The overall
    treatment comparison gave P < 0.05 in the linear analysis and P = 0.066 with block
    as a random effect. Figure 4. In A-horizon material from the nitrogen plots the
    β-glucosidase and exochitinase activity bars reached about 36% and 26% of the
    control, respectively. The figure marks P < 0.01 and P < 0.001 in the respective
    treatment comparisons (five blocks). The ordinate shows relative activity in an
    assay with added substrate. Table 2. Autumn control and nitrogen means were 21.6
    ± 2.8 and 14.9 ± 2.8 µg CO₂ per g dry soil per hour. Summer means were 12.0 ±
    2.9 and 13.6 ± 2.6 in the same units (SEM, five blocks, two years averaged). Rates
    differed by season. The authors detected no treatment or year effect on the rate.
    Table 2 and Figure 3. Autumn respired δ¹³C in the control and nitrogen groups
    was −27.7 ± 0.3‰ and −26.8 ± 0.3‰ VPDB (SEM, P = 0.023). Summer means were −26.7
    ± 0.3‰ and −27.1 ± 0.3‰ with no detected treatment difference. The isotope shift
    and the amount of CO₂ produced were measured separately.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: zobelboden-forest-a-horizon-nitrogen-and-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest A-horizon studies omit nitrogen-addition effects on microbial
    nitrogen turnover and respiratory carbon
  description: The retained studies cover liming, dissolved carbon, field structure
    and a separate laboratory gas disappearance experiment. These field plots provide
    distinct measurements of gross nitrogen process rates and A-horizon respiration.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured forest A-horizon responses to prolonged nitrogen addition.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the source path, existing graphs and zero-count omission.
  - Separate isotope-derived field nitrogen rates from laboratory enzyme activity,
    CO₂ production and isotope ratios.
  - Preserve the treatment and seasonal nulls, block replication, and sensitivity
    to statistical model.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- Gross nitrogen rates are estimates from tracer dilution and negative estimates were
  recoded to zero. The respiration rate uses mass of CO₂ per dry mass of soil per
  hour. Its isotope ratio is per mil relative to VPDB. The experiment represents one
  forest stand. It did not partition changes in respired carbon among source organisms.
- One 1 m² plot per arm in each of five randomized blocks received nitrogen with irrigation
  or the same irrigation water alone since 2010. In 2016–17 they measured in-situ
  gross nitrogen turnover from isotope pool dilution and measured respiration separately
  in field-moist A-horizon soil in the laboratory. Subsamples and repeated seasons
  shared field plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T100911Z-allegheny-hardwood-a-horizon-liming-carbon-and-aluminium
  relationship: The prior Allegheny field trial tested liming. Zöbelboden tested nitrogen
    addition in separate spruce forest field plots.
```
