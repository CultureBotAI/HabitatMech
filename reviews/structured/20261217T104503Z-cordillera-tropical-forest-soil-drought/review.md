# Review field soil fungal richness after rainfall resumed in Dominican montane forests

- Review: 20261217T104503Z-cordillera-tropical-forest-soil-drought
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:41:21.112686Z
- Finished UTC: 2026-12-17T10:45:03.521245Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil fungal richness rose after rainfall resumed in plots formerly under five months of complete rainfall exclusion. Whole leaves lost less dry mass under eleven months of continuous exclusion than under ambient rainfall at both montane forest sites.

## Scope And Provenance

Assess the duration of field rainfall exclusion against group-level fungal richness in soil and the companion litter measurements.

Selection: The frozen GOLD path places Tropical forest beneath terrestrial soil, with two ecosystem nodes and three directly assigned organisms across that path. Its native definition identifies forest soil in a tropical forest. The new study collected topsoil within montane forests of the Dominican Republic; the separate litterbag outcome describes material deployed in the same field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 93ae0a2de83805fafa2f0579d5f50d07a858e2a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.afbd4f90f7 | data/habitats/terrestrial/tropical_forest_soil.yaml | generated | tropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall exclusion, soil fungal richness and litter mass loss in Dominican montane forests

evidence: supported. Targets: habitatmech:GOLD.afbd4f90f7.

In 2018 Sapsford and Martin sampled the upper 12.5 cm of soil after removing loose litter in two tropical montane forests, one at 1,350 m and one at 2,250 m. Each site contained 24 plots of 1 m² in ambient–treatment pairs. Twelve plots were ambient, six excluded half the rainfall for 11 months, and three each excluded all rainfall for five or eleven months. Mid-January soil samples preceded treatment. Investigators removed the five-month shelters in mid-June and returned in mid-December, six months after removal. Sensors at 7.5 cm recorded volumetric soil water content in three plots per treatment per site. The Results summarize 49% in ambient plots, 23% under half exclusion and 17% under intense exclusion, without separate site means in the text. Gravimetric moisture measured at the three collection dates showed no significant treatment pair within either site. In Figure 2A the five-month exclusion plots had estimated rarefied fungal richness of approximately 62, 69 and 113 taxa per standardized soil sample at months 0, 5 and 11 at the lower site and 78, 106 and 137 at the upper site. The month-11 estimate exceeded baseline at both sites. Only the lower site also differed significantly between months 5 and 11. Points show estimated marginal means with 95% confidence intervals. The overall treatment-by-time test gave P = 0.031. The study found no terminal excess over ambient and no detectable drought effect on fungal hyphal length, bacterial richness or bacterial abundance. Whole Podocarpus gracilior leaves from one botanical collection provided a common litter substrate. At month 11, the fraction of initial dry leaf mass lost was approximately 73% in ambient plots and 44% under continuous exclusion at the lower site, and 57% and 35%, respectively, at the upper site (Figure 1F estimated marginal means). At both sites, the five-month exclusion plots were statistically indistinguishable from ambient plots at month 11. Separate bags supplied each harvest. Each elevation represents one forest. Twelve paired ambient plots and three plots in each full-exclusion duration supplied field comparisons per site. Repeated sampling and the bags within plots do not supply further sites. Fungal richness is a standardized estimate of the number of fungal taxa. Litter mass loss integrates processes affecting the bag contents, and the study did not apportion the loss to soil fungi.

## Findings

### F1: The tropical forest soil graphs lack the measured soil community response after field rainfall resumed

minor / open / confirmed; issue key: cordillera-tropical-forest-soil-drought.

Soil fungal richness rose after rainfall resumed in plots formerly under five months of complete rainfall exclusion. Whole leaves lost less dry mass under eleven months of continuous exclusion than under ambient rainfall at both montane forest sites.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Cordillera field study on experimental rainfall exclusion and recovery.

- Preserve both earlier studies and the native GOLD source identity.
- Keep January baseline, June shelter removal and December recovery measurements distinct.
- Report the two site comparisons and retain the treatment null for the abundance endpoints.
- Keep topsoil fungal richness distinct from litterbag leaf mass loss.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.afbd4f90f7; Native definition, source path, parent habitats and previous graphs. | supports | The frozen GOLD path places Tropical forest beneath terrestrial soil, with two ecosystem nodes and three directly assigned organisms across that path. Its native definition identifies forest soil in a tropical forest. The new study collected topsoil within montane forests of the Dominican Republic; the separate litterbag outcome describes material deployed in the same field plots. |
| E2 | https://doi.org/10.1093/femsec/fiag112; Field sampling and drought treatments, Figs. 1E and 2A–D, Fig. S3, Results. | supports | In 2018 Sapsford and Martin sampled the upper 12.5 cm of soil after removing loose litter in two tropical montane forests, one at 1,350 m and one at 2,250 m. Each site contained 24 plots of 1 m² in ambient–treatment pairs. Twelve plots were ambient, six excluded half the rainfall for 11 months, and three each excluded all rainfall for five or eleven months. Mid-January soil samples preceded treatment. Investigators removed the five-month shelters in mid-June and returned in mid-December, six months after removal. Sensors at 7.5 cm recorded volumetric soil water content in three plots per treatment per site. The Results summarize 49% in ambient plots, 23% under half exclusion and 17% under intense exclusion, without separate site means in the text. Gravimetric moisture measured at the three collection dates showed no significant treatment pair within either site. In Figure 2A the five-month exclusion plots had estimated rarefied fungal richness of approximately 62, 69 and 113 taxa per standardized soil sample at months 0, 5 and 11 at the lower site and 78, 106 and 137 at the upper site. The month-11 estimate exceeded baseline at both sites. Only the lower site also differed significantly between months 5 and 11. Points show estimated marginal means with 95% confidence intervals. The overall treatment-by-time test gave P = 0.031. The study found no terminal excess over ambient and no detectable drought effect on fungal hyphal length, bacterial richness or bacterial abundance. |
| E3 | https://doi.org/10.1093/femsec/fiag112; Litterbag experiment, Figure 1F and Results. | supports | Whole Podocarpus gracilior leaves from one botanical collection provided a common litter substrate. At month 11, the fraction of initial dry leaf mass lost was approximately 73% in ambient plots and 44% under continuous exclusion at the lower site, and 57% and 35%, respectively, at the upper site (Figure 1F estimated marginal means). At both sites, the five-month exclusion plots were statistically indistinguishable from ambient plots at month 11. Separate bags supplied each harvest. |
| E4 | 20261215T224000Z-gigante-tropical-soil-litter; Gigante litter-transfer soil review. | supports | The two existing graphs cover a soil glucose-addition assay and litter-transfer effects on respiration at Gigante, Panama. The Dominican study independently compared rain exclusion and recovery in two montane forests. |

## Limits And Additional Notes

- Each elevation represents one forest. Twelve paired ambient plots and three plots in each full-exclusion duration supplied field comparisons per site. Repeated sampling and the bags within plots do not supply further sites. Fungal richness is a standardized estimate of the number of fungal taxa. Litter mass loss integrates processes affecting the bag contents, and the study did not apportion the loss to soil fungi.
- The two existing graphs cover a soil glucose-addition assay and litter-transfer effects on respiration at Gigante, Panama. The Dominican study independently compared rain exclusion and recovery in two montane forests.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T104503Z-cordillera-tropical-forest-soil-drought
kind: record
repository: CultureBotAI/HabitatMech
title: Review field soil fungal richness after rainfall resumed in Dominican montane
  forests
started_at: '2026-12-17T10:41:21.112686Z'
finished_at: '2026-12-17T10:45:03.521245Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original field design, statistical results, and both
    figure panels, including the confidence intervals and grouping letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil fungal richness rose after rainfall resumed in plots formerly under
  five months of complete rainfall exclusion. Whole leaves lost less dry mass under
  eleven months of continuous exclusion than under ambient rainfall at both montane
  forest sites.
source:
  git_revision: 93ae0a2de83805fafa2f0579d5f50d07a858e2a9
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: f8077b0e5ebdf60ae780c725a6426e3af96f653fb35c446dfaea84b7f3dee42a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261215T224000Z-gigante-tropical-soil-litter/review.yaml
    sha256: 5a332ccf603bf0b662962dd0af1dbd7f693582e943a23502d47c254e327bd30b
    role: context
targets:
- target_id: habitatmech:GOLD.afbd4f90f7
  label: tropical forest soil
  path: data/habitats/terrestrial/tropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess the duration of field rainfall exclusion against group-level
    fungal richness in soil and the companion litter measurements.
  selection: The frozen GOLD path places Tropical forest beneath terrestrial soil,
    with two ecosystem nodes and three directly assigned organisms across that path.
    Its native definition identifies forest soil in a tropical forest. The new study
    collected topsoil within montane forests of the Dominican Republic; the separate
    litterbag outcome describes material deployed in the same field plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.afbd4f90f7
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.afbd4f90f7
  locator: Native definition, source path, parent habitats and previous graphs.
  summary: The frozen GOLD path places Tropical forest beneath terrestrial soil, with
    two ecosystem nodes and three directly assigned organisms across that path. Its
    native definition identifies forest soil in a tropical forest. The new study collected
    topsoil within montane forests of the Dominican Republic; the separate litterbag
    outcome describes material deployed in the same field plots.
  snapshot_sha256: f8077b0e5ebdf60ae780c725a6426e3af96f653fb35c446dfaea84b7f3dee42a
  accessed_at: '2026-12-17T10:45:03.521245Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiag112
  locator: Field sampling and drought treatments, Figs. 1E and 2A–D, Fig. S3, Results.
  summary: In 2018 Sapsford and Martin sampled the upper 12.5 cm of soil after removing
    loose litter in two tropical montane forests, one at 1,350 m and one at 2,250
    m. Each site contained 24 plots of 1 m² in ambient–treatment pairs. Twelve plots
    were ambient, six excluded half the rainfall for 11 months, and three each excluded
    all rainfall for five or eleven months. Mid-January soil samples preceded treatment.
    Investigators removed the five-month shelters in mid-June and returned in mid-December,
    six months after removal. Sensors at 7.5 cm recorded volumetric soil water content
    in three plots per treatment per site. The Results summarize 49% in ambient plots,
    23% under half exclusion and 17% under intense exclusion, without separate site
    means in the text. Gravimetric moisture measured at the three collection dates
    showed no significant treatment pair within either site. In Figure 2A the five-month
    exclusion plots had estimated rarefied fungal richness of approximately 62, 69
    and 113 taxa per standardized soil sample at months 0, 5 and 11 at the lower site
    and 78, 106 and 137 at the upper site. The month-11 estimate exceeded baseline
    at both sites. Only the lower site also differed significantly between months
    5 and 11. Points show estimated marginal means with 95% confidence intervals.
    The overall treatment-by-time test gave P = 0.031. The study found no terminal
    excess over ambient and no detectable drought effect on fungal hyphal length,
    bacterial richness or bacterial abundance.
  snapshot_sha256: 1affb391ee1daff746ea01462c7bd9afae92e74f9a427d08aa188a187d0831a5
  accessed_at: '2026-12-17T10:45:03.521245Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiag112
  locator: Litterbag experiment, Figure 1F and Results.
  summary: Whole Podocarpus gracilior leaves from one botanical collection provided
    a common litter substrate. At month 11, the fraction of initial dry leaf mass
    lost was approximately 73% in ambient plots and 44% under continuous exclusion
    at the lower site, and 57% and 35%, respectively, at the upper site (Figure 1F
    estimated marginal means). At both sites, the five-month exclusion plots were
    statistically indistinguishable from ambient plots at month 11. Separate bags
    supplied each harvest.
  snapshot_sha256: 057a2d1bed2f2767bffbf28ca5fc2b1be5849beb2f8df701648217f9f5bbfa9b
  accessed_at: '2026-12-17T10:45:03.521245Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T224000Z-gigante-tropical-soil-litter
  locator: Gigante litter-transfer soil review.
  summary: The two existing graphs cover a soil glucose-addition assay and litter-transfer
    effects on respiration at Gigante, Panama. The Dominican study independently compared
    rain exclusion and recovery in two montane forests.
  snapshot_sha256: 5a332ccf603bf0b662962dd0af1dbd7f693582e943a23502d47c254e327bd30b
  accessed_at: '2026-12-17T10:45:03.521245Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-tropical-forest-soil-drought/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-tropical-forest-soil-drought/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/cordillera-tropical-forest-soil-drought/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall exclusion, soil fungal richness and litter mass loss in Dominican
    montane forests
  outcome: supported
  summary: In 2018 Sapsford and Martin sampled the upper 12.5 cm of soil after removing
    loose litter in two tropical montane forests, one at 1,350 m and one at 2,250
    m. Each site contained 24 plots of 1 m² in ambient–treatment pairs. Twelve plots
    were ambient, six excluded half the rainfall for 11 months, and three each excluded
    all rainfall for five or eleven months. Mid-January soil samples preceded treatment.
    Investigators removed the five-month shelters in mid-June and returned in mid-December,
    six months after removal. Sensors at 7.5 cm recorded volumetric soil water content
    in three plots per treatment per site. The Results summarize 49% in ambient plots,
    23% under half exclusion and 17% under intense exclusion, without separate site
    means in the text. Gravimetric moisture measured at the three collection dates
    showed no significant treatment pair within either site. In Figure 2A the five-month
    exclusion plots had estimated rarefied fungal richness of approximately 62, 69
    and 113 taxa per standardized soil sample at months 0, 5 and 11 at the lower site
    and 78, 106 and 137 at the upper site. The month-11 estimate exceeded baseline
    at both sites. Only the lower site also differed significantly between months
    5 and 11. Points show estimated marginal means with 95% confidence intervals.
    The overall treatment-by-time test gave P = 0.031. The study found no terminal
    excess over ambient and no detectable drought effect on fungal hyphal length,
    bacterial richness or bacterial abundance. Whole Podocarpus gracilior leaves from
    one botanical collection provided a common litter substrate. At month 11, the
    fraction of initial dry leaf mass lost was approximately 73% in ambient plots
    and 44% under continuous exclusion at the lower site, and 57% and 35%, respectively,
    at the upper site (Figure 1F estimated marginal means). At both sites, the five-month
    exclusion plots were statistically indistinguishable from ambient plots at month
    11. Separate bags supplied each harvest. Each elevation represents one forest.
    Twelve paired ambient plots and three plots in each full-exclusion duration supplied
    field comparisons per site. Repeated sampling and the bags within plots do not
    supply further sites. Fungal richness is a standardized estimate of the number
    of fungal taxa. Litter mass loss integrates processes affecting the bag contents,
    and the study did not apportion the loss to soil fungi.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: cordillera-tropical-forest-soil-drought
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest soil graphs lack the measured soil community response
    after field rainfall resumed
  description: Soil fungal richness rose after rainfall resumed in plots formerly
    under five months of complete rainfall exclusion. Whole leaves lost less dry mass
    under eleven months of continuous exclusion than under ambient rainfall at both
    montane forest sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Cordillera field study on experimental rainfall exclusion
    and recovery.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier studies and the native GOLD source identity.
  - Keep January baseline, June shelter removal and December recovery measurements
    distinct.
  - Report the two site comparisons and retain the treatment null for the abundance
    endpoints.
  - Keep topsoil fungal richness distinct from litterbag leaf mass loss.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Each elevation represents one forest. Twelve paired ambient plots and three plots
  in each full-exclusion duration supplied field comparisons per site. Repeated sampling
  and the bags within plots do not supply further sites. Fungal richness is a standardized
  estimate of the number of fungal taxa. Litter mass loss integrates processes affecting
  the bag contents, and the study did not apportion the loss to soil fungi.
- The two existing graphs cover a soil glucose-addition assay and litter-transfer
  effects on respiration at Gigante, Panama. The Dominican study independently compared
  rain exclusion and recovery in two montane forests.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224000Z-gigante-tropical-soil-litter
  relationship: The two existing graphs cover a soil glucose-addition assay and litter-transfer
    effects on respiration at Gigante, Panama. The Dominican study independently compared
    rain exclusion and recovery in two montane forests.
```
