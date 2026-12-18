# Iron addition and the fate of lignin methoxyl carbon in tropical forest soil

- Review: 20261218T211455Z-bisley-tropical-forest-soil-iron-and-lignin-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:12:45.298923Z
- Finished UTC: 2026-12-18T21:14:55.124720Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Iron addition reduced cumulative CO₂ from the labeled methoxyl groups of added lignin to 21% of the control. It also reduced total CO₂ production early in the experiment, while the cumulative total CO₂ comparison was nonsignificant.

## Scope And Provenance

Acid-extractable Fe(II), isotope-labeled CO₂ from added lignin methoxyl carbon, and total gas in a tropical montane forest soil.

Selection: Methods, accepted manuscript lines 68–85. The experiment used soil collected from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin labeled specifically in its methoxyl carbon and deposited on ground leaf litter. The paper identifies one watershed and gives no count of independent field sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5b87344c02b9e7e2b610d59e4a66aa5e0f473db1.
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

### Iron addition, extractable soil iron and mineralization of lignin methoxyl carbon

evidence: supported. Targets: habitatmech:GOLD.afbd4f90f7.

Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples. Across headspace regimes, Fe-treated soil released 21% of the control cumulative methoxyl carbon (P &lt; 0.0001). The cumulative labeled outcome showed no significant difference between oxygen regimes. The five assay units per arm supply the means and SE. This tracer represents the methoxyl group of the added lignin. Fig. 2c,d and Results. At day 3, mean CO₂ production was approximately 7.0 and 3.2 µmol C per g soil per day in aerobic control and Fe-treated samples, and 6.3 and 3.0 in fluctuating control and Fe-treated samples. The reported early Fe effect was significant (P &lt; 0.0001). By day 10 the authors found no Fe effect. Day-31 cumulative means in the same order were approximately 89 and 73, and 82 and 71 µmol C per incubation unit. The overall cumulative Fe comparison was nonsignificant (P = 0.15). The cumulative and interval endpoints have different units.

## Findings

### F1: The tropical forest soil record lacks the tested iron effect on labeled lignin methoxyl carbon

minor / open / confirmed; issue key: bisley-tropical-forest-soil-iron-and-lignin-carbon.

Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples. Across headspace regimes, Fe-treated soil released 21% of the control cumulative methoxyl carbon (P &lt; 0.0001). The cumulative labeled outcome showed no significant difference between oxygen regimes. The five assay units per arm supply the means and SE. This tracer represents the methoxyl group of the added lignin. Fig. 2c,d and Results. At day 3, mean CO₂ production was approximately 7.0 and 3.2 µmol C per g soil per day in aerobic control and Fe-treated samples, and 6.3 and 3.0 in fluctuating control and Fe-treated samples. The reported early Fe effect was significant (P &lt; 0.0001). By day 10 the authors found no Fe effect. Day-31 cumulative means in the same order were approximately 89 and 73, and 82 and 71 µmol C per incubation unit. The overall cumulative Fe comparison was nonsignificant (P = 0.15). The cumulative and interval endpoints have different units.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired iron and water comparisons for extractable soil Fe(II), cumulative labeled methoxyl carbon and total CO₂ under the two oxygen regimes.

- Check field soil identity and the position of the carbon label.
- Distinguish individual destructive Fe subsamples from the five gas-measurement units per arm.
- Verify the distinct denominators and time basis of all four carbon panels.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil.yaml; Native identity and source attestation | supports | Methods, accepted manuscript lines 68–85. The experiment used soil collected from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin labeled specifically in its methoxyl carbon and deposited on ground leaf litter. The paper identifies one watershed and gives no count of independent field sites. |
| E2 | https://doi.org/10.1016/j.soilbio.2016.04.010; accepted manuscript pp. 4–5, field soil and isotope position | supports | Methods, accepted manuscript lines 68–85. The experiment used soil collected from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin labeled specifically in its methoxyl carbon and deposited on ground leaf litter. The paper identifies one watershed and gives no count of independent field sites. |
| E3 | https://doi.org/10.1016/j.soilbio.2016.04.010; Methods pp. 4–5 and Fig. 1 caption | supports | Fig. 1 and Methods lines 86–94. The factorial treatment crossed aqueous Fe(II) addition (5 mg Fe per g soil) or a water control with either continuously aerobic or alternating aerobic and hypoxic headspace. Five incubation units per arm supplied gas measurements at 3–4 day intervals. Additional soil subsamples supplied the destructive Fe(II) measurements, one per treatment and day. These were laboratory treatments of collected forest soil. |
| E4 | https://doi.org/10.1016/j.soilbio.2016.04.010; Fig. 1, extractable soil iron and sampling units | supports | Fig. 1. On day 7 the extractable Fe(II) concentrations measured after Fe addition were approximately 1,200 µg/g in continuously aerobic soil and 2,200 µg/g in fluctuating soil. Water controls were about 50 and 400 µg/g, respectively. On day 21 the corresponding Fe-added and control pairs were about 520 and 1,770 versus 80 and 800 µg/g. Each point represents one acid-extracted soil subsample. The plotted decline in extractable Fe(II) does not quantify the separate contributions of oxidation and precipitation. |
| E5 | https://doi.org/10.1016/j.soilbio.2016.04.010; Fig. 2a and Results, isotope contribution to total gas | supports | Fig. 2a and Results. Across sampling dates, the proportion of total soil CO₂ assigned to added lignin methoxyls from its isotope label in the Fe-added arms was 15–55% of the water-control proportion (P &lt; 0.0001). At day 31, approximate control and Fe-added contributions were 0.69% and 0.35% under continuously aerobic conditions and 0.86% and 0.21% under fluctuating conditions. These are percentages of total evolved CO₂. |
| E6 | https://doi.org/10.1016/j.soilbio.2016.04.010; Fig. 2b and Results, cumulative labeled carbon | supports | Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples. Across headspace regimes, Fe-treated soil released 21% of the control cumulative methoxyl carbon (P &lt; 0.0001). The cumulative labeled outcome showed no significant difference between oxygen regimes. The five assay units per arm supply the means and SE. This tracer represents the methoxyl group of the added lignin. |
| E7 | https://doi.org/10.1016/j.soilbio.2016.04.010; Fig. 2c,d and Results, interval and cumulative total CO₂ | supports | Fig. 2c,d and Results. At day 3, mean CO₂ production was approximately 7.0 and 3.2 µmol C per g soil per day in aerobic control and Fe-treated samples, and 6.3 and 3.0 in fluctuating control and Fe-treated samples. The reported early Fe effect was significant (P &lt; 0.0001). By day 10 the authors found no Fe effect. Day-31 cumulative means in the same order were approximately 89 and 73, and 82 and 71 µmol C per incubation unit. The overall cumulative Fe comparison was nonsignificant (P = 0.15). The cumulative and interval endpoints have different units. |

## Limits And Additional Notes

- Methods, accepted manuscript lines 68–85. The experiment used soil collected from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin labeled specifically in its methoxyl carbon and deposited on ground leaf litter. The paper identifies one watershed and gives no count of independent field sites.
- Fig. 1. On day 7 the extractable Fe(II) concentrations measured after Fe addition were approximately 1,200 µg/g in continuously aerobic soil and 2,200 µg/g in fluctuating soil. Water controls were about 50 and 400 µg/g, respectively. On day 21 the corresponding Fe-added and control pairs were about 520 and 1,770 versus 80 and 800 µg/g. Each point represents one acid-extracted soil subsample. The plotted decline in extractable Fe(II) does not quantify the separate contributions of oxidation and precipitation.
- Possible binding of lignin to iron minerals was an interpretation. The 52- and 13-year residence times were extrapolated from fitted decay rates in the continuously aerobic treatments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T211455Z-bisley-tropical-forest-soil-iron-and-lignin-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Iron addition and the fate of lignin methoxyl carbon in tropical forest soil
started_at: '2026-12-18T21:12:45.298923Z'
finished_at: '2026-12-18T21:14:55.124720Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators’ accepted manuscript and checked the
    treatment design alongside the published article. Compared the plotted ferrous
    iron, labeled carbon and total CO₂ data, including the duration and denominator
    of each assay.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Iron addition reduced cumulative CO₂ from the labeled methoxyl groups of
  added lignin to 21% of the control. It also reduced total CO₂ production early in
  the experiment, while the cumulative total CO₂ comparison was nonsignificant.
source:
  git_revision: 5b87344c02b9e7e2b610d59e4a66aa5e0f473db1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: 82b2b166b3423536c555d10e2b06155d89ebe4fdd67755c5a333117dc339fc57
    role: target
  - path: reviews/structured/20261218T063559Z-gigante-litter-transfer-soil-flux-and-biomass/review.yaml
    sha256: 350b1335502a5a14109bc129b1b02a5ecded392f4214f7ebffc99608875f3338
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
  description: Acid-extractable Fe(II), isotope-labeled CO₂ from added lignin methoxyl
    carbon, and total gas in a tropical montane forest soil.
  selection: Methods, accepted manuscript lines 68–85. The experiment used soil collected
    from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental
    Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic
    sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin
    labeled specifically in its methoxyl carbon and deposited on ground leaf litter.
    The paper identifies one watershed and gives no count of independent field sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.afbd4f90f7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil.yaml
  locator: Native identity and source attestation
  summary: Methods, accepted manuscript lines 68–85. The experiment used soil collected
    from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental
    Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic
    sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin
    labeled specifically in its methoxyl carbon and deposited on ground leaf litter.
    The paper identifies one watershed and gives no count of independent field sites.
  snapshot_sha256: 82b2b166b3423536c555d10e2b06155d89ebe4fdd67755c5a333117dc339fc57
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: accepted manuscript pp. 4–5, field soil and isotope position
  summary: Methods, accepted manuscript lines 68–85. The experiment used soil collected
    from a tropical montane forest in the Bisley Watershed of the Luquillo Experimental
    Forest, Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic
    sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin
    labeled specifically in its methoxyl carbon and deposited on ground leaf litter.
    The paper identifies one watershed and gives no count of independent field sites.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: Methods pp. 4–5 and Fig. 1 caption
  summary: Fig. 1 and Methods lines 86–94. The factorial treatment crossed aqueous
    Fe(II) addition (5 mg Fe per g soil) or a water control with either continuously
    aerobic or alternating aerobic and hypoxic headspace. Five incubation units per
    arm supplied gas measurements at 3–4 day intervals. Additional soil subsamples
    supplied the destructive Fe(II) measurements, one per treatment and day. These
    were laboratory treatments of collected forest soil.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: Fig. 1, extractable soil iron and sampling units
  summary: Fig. 1. On day 7 the extractable Fe(II) concentrations measured after Fe
    addition were approximately 1,200 µg/g in continuously aerobic soil and 2,200
    µg/g in fluctuating soil. Water controls were about 50 and 400 µg/g, respectively.
    On day 21 the corresponding Fe-added and control pairs were about 520 and 1,770
    versus 80 and 800 µg/g. Each point represents one acid-extracted soil subsample.
    The plotted decline in extractable Fe(II) does not quantify the separate contributions
    of oxidation and precipitation.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: Fig. 2a and Results, isotope contribution to total gas
  summary: Fig. 2a and Results. Across sampling dates, the proportion of total soil
    CO₂ assigned to added lignin methoxyls from its isotope label in the Fe-added
    arms was 15–55% of the water-control proportion (P < 0.0001). At day 31, approximate
    control and Fe-added contributions were 0.69% and 0.35% under continuously aerobic
    conditions and 0.86% and 0.21% under fluctuating conditions. These are percentages
    of total evolved CO₂.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: Fig. 2b and Results, cumulative labeled carbon
  summary: Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered
    as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and
    Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples.
    Across headspace regimes, Fe-treated soil released 21% of the control cumulative
    methoxyl carbon (P < 0.0001). The cumulative labeled outcome showed no significant
    difference between oxygen regimes. The five assay units per arm supply the means
    and SE. This tracer represents the methoxyl group of the added lignin.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.04.010
  locator: Fig. 2c,d and Results, interval and cumulative total CO₂
  summary: Fig. 2c,d and Results. At day 3, mean CO₂ production was approximately
    7.0 and 3.2 µmol C per g soil per day in aerobic control and Fe-treated samples,
    and 6.3 and 3.0 in fluctuating control and Fe-treated samples. The reported early
    Fe effect was significant (P < 0.0001). By day 10 the authors found no Fe effect.
    Day-31 cumulative means in the same order were approximately 89 and 73, and 82
    and 71 µmol C per incubation unit. The overall cumulative Fe comparison was nonsignificant
    (P = 0.15). The cumulative and interval endpoints have different units.
  snapshot_sha256: 62157cf7149e4a085b76b838fb552e53c862a17b2060cd3361c6a2dfeafabe79
  accessed_at: '2026-12-18T21:14:55.124720Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/bisley-tropical-forest-soil-iron-and-lignin-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/bisley-tropical-forest-soil-iron-and-lignin-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/bisley-tropical-forest-soil-iron-and-lignin-carbon/projected.tsv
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
  topic: Iron addition, extractable soil iron and mineralization of lignin methoxyl
    carbon
  outcome: supported
  summary: Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered
    as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and
    Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples.
    Across headspace regimes, Fe-treated soil released 21% of the control cumulative
    methoxyl carbon (P < 0.0001). The cumulative labeled outcome showed no significant
    difference between oxygen regimes. The five assay units per arm supply the means
    and SE. This tracer represents the methoxyl group of the added lignin. Fig. 2c,d
    and Results. At day 3, mean CO₂ production was approximately 7.0 and 3.2 µmol
    C per g soil per day in aerobic control and Fe-treated samples, and 6.3 and 3.0
    in fluctuating control and Fe-treated samples. The reported early Fe effect was
    significant (P < 0.0001). By day 10 the authors found no Fe effect. Day-31 cumulative
    means in the same order were approximately 89 and 73, and 82 and 71 µmol C per
    incubation unit. The overall cumulative Fe comparison was nonsignificant (P =
    0.15). The cumulative and interval endpoints have different units.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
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
  issue_key: bisley-tropical-forest-soil-iron-and-lignin-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest soil record lacks the tested iron effect on labeled lignin
    methoxyl carbon
  description: Fig. 2b. At day 31 the cumulative amounts of methoxyl-derived ¹³C recovered
    as CO₂ were approximately 0.70 and 0.16 µmol in continuously aerobic control and
    Fe-added samples, and 0.66 and 0.12 µmol in fluctuating control and Fe-added samples.
    Across headspace regimes, Fe-treated soil released 21% of the control cumulative
    methoxyl carbon (P < 0.0001). The cumulative labeled outcome showed no significant
    difference between oxygen regimes. The five assay units per arm supply the means
    and SE. This tracer represents the methoxyl group of the added lignin. Fig. 2c,d
    and Results. At day 3, mean CO₂ production was approximately 7.0 and 3.2 µmol
    C per g soil per day in aerobic control and Fe-treated samples, and 6.3 and 3.0
    in fluctuating control and Fe-treated samples. The reported early Fe effect was
    significant (P < 0.0001). By day 10 the authors found no Fe effect. Day-31 cumulative
    means in the same order were approximately 89 and 73, and 82 and 71 µmol C per
    incubation unit. The overall cumulative Fe comparison was nonsignificant (P =
    0.15). The cumulative and interval endpoints have different units.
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
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired iron and water comparisons for extractable soil Fe(II),
    cumulative labeled methoxyl carbon and total CO₂ under the two oxygen regimes.
  finding_ids:
  - F1
  acceptance_checks:
  - Check field soil identity and the position of the carbon label.
  - Distinguish individual destructive Fe subsamples from the five gas-measurement
    units per arm.
  - Verify the distinct denominators and time basis of all four carbon panels.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Methods, accepted manuscript lines 68–85. The experiment used soil collected from
  a tropical montane forest in the Bisley Watershed of the Luquillo Experimental Forest,
  Puerto Rico. The field material was an Aquic Hapludox developed on volcaniclastic
  sediments. Each assay unit contained 1 g soil and added synthetic guaiacyl lignin
  labeled specifically in its methoxyl carbon and deposited on ground leaf litter.
  The paper identifies one watershed and gives no count of independent field sites.
- Fig. 1. On day 7 the extractable Fe(II) concentrations measured after Fe addition
  were approximately 1,200 µg/g in continuously aerobic soil and 2,200 µg/g in fluctuating
  soil. Water controls were about 50 and 400 µg/g, respectively. On day 21 the corresponding
  Fe-added and control pairs were about 520 and 1,770 versus 80 and 800 µg/g. Each
  point represents one acid-extracted soil subsample. The plotted decline in extractable
  Fe(II) does not quantify the separate contributions of oxidation and precipitation.
- Possible binding of lignin to iron minerals was an interpretation. The 52- and 13-year
  residence times were extrapolated from fitted decay rates in the continuously aerobic
  treatments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T063559Z-gigante-litter-transfer-soil-flux-and-biomass
  relationship: The previous review concerns an independent litter-transfer field
    experiment on Gigante Peninsula, Panama.
```
