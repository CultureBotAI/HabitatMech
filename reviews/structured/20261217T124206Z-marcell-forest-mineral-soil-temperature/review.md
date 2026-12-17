# Review the temperature response of microbial respiration in Marcell forest mineral soil

- Review: 20261217T124206Z-marcell-forest-mineral-soil-temperature
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:39:27.781583Z
- Finished UTC: 2026-12-17T12:42:06.850933Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Warming the collected forest A-horizon soil from 5 to 20 °C increased 24-hour respiration almost sixfold. Microbial biomass carbon showed no detectable overall temperature effect in the analysis of both soil types.

## Scope And Provenance

Review the separate soil respiration and microbial biomass experiment on mineral A-horizon soil.

Selection: The GOLD classification identifies a mineral horizon in forest soil through gold.ecosystem:5589. The published soil description identifies the A horizon of Warba fine sandy loam in a mixed hardwood forest at Marcell Experimental Forest near Grand Rapids, Minnesota. The authors collected the organic-soil comparison in a separate bog.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 16af2d565bc2573512c8d1e657543d827ac146dd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f876b2a17e | data/habitats/terrestrial/forest_soil__c37a0f5c.yaml | generated | forest soil mineral horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |

## Scientific And Domain Assessments

### Respiration and microbial biomass carbon in Marcell forest A-horizon soil at four incubation temperatures

evidence: supported. Targets: habitatmech:GOLD.f876b2a17e.

The October 2012 mineral-soil collection came from the A horizon under aspen, maple and basswood. The article identifies the horizon and soil series without giving its depth in centimetres, number of field plots or between-plot variation. In the separate respiration and biomass experiment, four incubators each held soil at one of 5, 10, 15 or 20 °C. Following one week in the incubator, the investigators measured CO₂ accumulation over 24 hours and then determined microbial biomass carbon. Supplementary Section III and Table S1 specify four laboratory replicates per soil and temperature. Replicate soil samples shared the incubator assigned to their temperature. The six weekly tracer replicates belong to the earlier experiment. The mineral-soil means in Figure S1a were approximately 0.19 and 1.07 µg CO₂-C per g dry soil per hour at 5 and 20 °C, respectively. The authors report a nearly sixfold increase. The fitted mineral-soil slope across the four temperatures was 0.057 µg CO₂-C per g dry soil per hour per °C, R² = 0.99. The graph displays means with standard errors, some smaller than the plotting symbol. Table S1 gives respiration-assay soil microbial biomass C after incubation at 5, 10, 15 and 20 °C as 276 ± 33, 236 ± 8.8, 282 ± 43 and 263 ± 9.3 µg C per g dry soil, respectively (mean ± SE, four replicates per treatment). The concentration was estimated by fumigation-extraction with a carbon recovery correction of 0.45. The temperature term in the analysis with both soils was nonsignificant (P = 0.474). No mineral-soil-specific endpoint pairwise test was reported. The temperatures were applied to collected soil under controlled conditions. The observation concerns short-term CO₂ release and an assay estimate of standing microbial biomass. The authors also calculated microbial production and turnover from several measurements under assumptions about biomass steady state and carbon fate. The study does not supply a field turnover rate or a direct count of cell divisions.

## Findings

### F1: Forest soil mineral horizon lacks the Marcell microbial respiration and microbial biomass temperature experiment

minor / open / confirmed; issue key: marcell-forest-mineral-soil-temperature.

Warming the collected forest A-horizon soil from 5 to 20 °C increased 24-hour respiration almost sixfold. Microbial biomass carbon showed no detectable overall temperature effect in the analysis of both soil types.

## Recommended Actions And Acceptance Checks

### ACT1

Add the short-term temperature, measured respiration and microbial biomass comparison for Marcell A-horizon soil.

- Preserve the existing Paracou and Achenkirch graphs and prior curation history.
- Report the four laboratory replicates and one incubator per treatment temperature.
- Separate observed carbon dioxide release and estimated biomass from calculated turnover.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.f876b2a17e; Native forest soil mineral horizon and GOLD path. | supports | The GOLD classification identifies a mineral horizon in forest soil through gold.ecosystem:5589. The published soil description identifies the A horizon of Warba fine sandy loam in a mixed hardwood forest at Marcell Experimental Forest near Grand Rapids, Minnesota. The authors collected the organic-soil comparison in a separate bog. |
| E2 | https://doi.org/10.1038/nclimate2361; Supplementary Methods I and III, and main Methods. | supports | The October 2012 mineral-soil collection came from the A horizon under aspen, maple and basswood. The article identifies the horizon and soil series without giving its depth in centimetres, number of field plots or between-plot variation. In the separate respiration and biomass experiment, four incubators each held soil at one of 5, 10, 15 or 20 °C. Following one week in the incubator, the investigators measured CO₂ accumulation over 24 hours and then determined microbial biomass carbon. Supplementary Section III and Table S1 specify four laboratory replicates per soil and temperature. Replicate soil samples shared the incubator assigned to their temperature. The six weekly tracer replicates belong to the earlier experiment. |
| E3 | https://doi.org/10.1038/nclimate2361; Journal pp. 903–905, Supplementary Table S1, Figure S1a and Supplementary Section IV. | supports | The mineral-soil means in Figure S1a were approximately 0.19 and 1.07 µg CO₂-C per g dry soil per hour at 5 and 20 °C, respectively. The authors report a nearly sixfold increase. The fitted mineral-soil slope across the four temperatures was 0.057 µg CO₂-C per g dry soil per hour per °C, R² = 0.99. The graph displays means with standard errors, some smaller than the plotting symbol. Table S1 gives respiration-assay soil microbial biomass C after incubation at 5, 10, 15 and 20 °C as 276 ± 33, 236 ± 8.8, 282 ± 43 and 263 ± 9.3 µg C per g dry soil, respectively (mean ± SE, four replicates per treatment). The concentration was estimated by fumigation-extraction with a carbon recovery correction of 0.45. The temperature term in the analysis with both soils was nonsignificant (P = 0.474). No mineral-soil-specific endpoint pairwise test was reported. The temperatures were applied to collected soil under controlled conditions. The observation concerns short-term CO₂ release and an assay estimate of standing microbial biomass. The authors also calculated microbial production and turnover from several measurements under assumptions about biomass steady state and carbon fate. The study does not supply a field turnover rate or a direct count of cell divisions. |
| E4 | 20261216T104301Z-achenkirch-forest-mineral-soil-drought; Previous forest mineral soil field study and currently preserved record. | supports | The two previous graphs concern fertilization and substrate-induced respiration at Paracou and a throughfall-exclusion experiment at Achenkirch. The Marcell experiment adds a laboratory temperature contrast using mineral A-horizon soil from a hardwood stand. |

## Limits And Additional Notes

- The October 2012 mineral-soil collection came from the A horizon under aspen, maple and basswood. The article identifies the horizon and soil series without giving its depth in centimetres, number of field plots or between-plot variation.
- In the separate respiration and biomass experiment, four incubators each held soil at one of 5, 10, 15 or 20 °C. Following one week in the incubator, the investigators measured CO₂ accumulation over 24 hours and then determined microbial biomass carbon. Supplementary Section III and Table S1 specify four laboratory replicates per soil and temperature. Replicate soil samples shared the incubator assigned to their temperature. The six weekly tracer replicates belong to the earlier experiment.
- The temperatures were applied to collected soil under controlled conditions. The observation concerns short-term CO₂ release and an assay estimate of standing microbial biomass. The authors also calculated microbial production and turnover from several measurements under assumptions about biomass steady state and carbon fate. The study does not supply a field turnover rate or a direct count of cell divisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T124206Z-marcell-forest-mineral-soil-temperature
kind: record
repository: CultureBotAI/HabitatMech
title: Review the temperature response of microbial respiration in Marcell forest
  mineral soil
started_at: '2026-12-17T12:39:27.781583Z'
finished_at: '2026-12-17T12:42:06.850933Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the reported horizon, the separate laboratory experiment,
    all mineral-soil entries in Table S1 and the open mineral-soil markers in Figure
    S1a of the publisher supplement against the USDA-hosted journal article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Warming the collected forest A-horizon soil from 5 to 20 °C increased 24-hour
  respiration almost sixfold. Microbial biomass carbon showed no detectable overall
  temperature effect in the analysis of both soil types.
source:
  git_revision: 16af2d565bc2573512c8d1e657543d827ac146dd
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    sha256: e8fe8d950b18f1b40bee99818257b99053c402bbc696e34a791bbf7481595357
    role: context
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
  - path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
    sha256: 76d88466761aa7b61a471253eac276224a0e2bb56edaf7fae4bf629de8498212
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
  - path: reviews/structured/20261216T104301Z-achenkirch-forest-mineral-soil-drought/review.yaml
    sha256: 81c4d5c0472a0098516cbdf7a72d7bbc834be40d2c03538f1c33252129d73185
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.f876b2a17e
  label: forest soil mineral horizon
  path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
scope:
  description: Review the separate soil respiration and microbial biomass experiment
    on mineral A-horizon soil.
  selection: The GOLD classification identifies a mineral horizon in forest soil through
    gold.ecosystem:5589. The published soil description identifies the A horizon of
    Warba fine sandy loam in a mixed hardwood forest at Marcell Experimental Forest
    near Grand Rapids, Minnesota. The authors collected the organic-soil comparison
    in a separate bog.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f876b2a17e
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.f876b2a17e
  locator: Native forest soil mineral horizon and GOLD path.
  summary: The GOLD classification identifies a mineral horizon in forest soil through
    gold.ecosystem:5589. The published soil description identifies the A horizon of
    Warba fine sandy loam in a mixed hardwood forest at Marcell Experimental Forest
    near Grand Rapids, Minnesota. The authors collected the organic-soil comparison
    in a separate bog.
  snapshot_sha256: 76d88466761aa7b61a471253eac276224a0e2bb56edaf7fae4bf629de8498212
  accessed_at: '2026-12-17T12:42:06.850933Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/nclimate2361
  locator: Supplementary Methods I and III, and main Methods.
  summary: The October 2012 mineral-soil collection came from the A horizon under
    aspen, maple and basswood. The article identifies the horizon and soil series
    without giving its depth in centimetres, number of field plots or between-plot
    variation. In the separate respiration and biomass experiment, four incubators
    each held soil at one of 5, 10, 15 or 20 °C. Following one week in the incubator,
    the investigators measured CO₂ accumulation over 24 hours and then determined
    microbial biomass carbon. Supplementary Section III and Table S1 specify four
    laboratory replicates per soil and temperature. Replicate soil samples shared
    the incubator assigned to their temperature. The six weekly tracer replicates
    belong to the earlier experiment.
  snapshot_sha256: cd2f4d2db2ddf118b7ff31c64e418338b9b8f3515ef59a90f2abfa8cc5f712bc
  accessed_at: '2026-12-17T12:42:06.850933Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/nclimate2361
  locator: Journal pp. 903–905, Supplementary Table S1, Figure S1a and Supplementary
    Section IV.
  summary: The mineral-soil means in Figure S1a were approximately 0.19 and 1.07 µg
    CO₂-C per g dry soil per hour at 5 and 20 °C, respectively. The authors report
    a nearly sixfold increase. The fitted mineral-soil slope across the four temperatures
    was 0.057 µg CO₂-C per g dry soil per hour per °C, R² = 0.99. The graph displays
    means with standard errors, some smaller than the plotting symbol. Table S1 gives
    respiration-assay soil microbial biomass C after incubation at 5, 10, 15 and 20
    °C as 276 ± 33, 236 ± 8.8, 282 ± 43 and 263 ± 9.3 µg C per g dry soil, respectively
    (mean ± SE, four replicates per treatment). The concentration was estimated by
    fumigation-extraction with a carbon recovery correction of 0.45. The temperature
    term in the analysis with both soils was nonsignificant (P = 0.474). No mineral-soil-specific
    endpoint pairwise test was reported. The temperatures were applied to collected
    soil under controlled conditions. The observation concerns short-term CO₂ release
    and an assay estimate of standing microbial biomass. The authors also calculated
    microbial production and turnover from several measurements under assumptions
    about biomass steady state and carbon fate. The study does not supply a field
    turnover rate or a direct count of cell divisions.
  snapshot_sha256: 69fed7a5f32f70cd707ff1558960fae7d9eacf57b3fa3aa04baf3b86b6382e88
  accessed_at: '2026-12-17T12:42:06.850933Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T104301Z-achenkirch-forest-mineral-soil-drought
  locator: Previous forest mineral soil field study and currently preserved record.
  summary: The two previous graphs concern fertilization and substrate-induced respiration
    at Paracou and a throughfall-exclusion experiment at Achenkirch. The Marcell experiment
    adds a laboratory temperature contrast using mineral A-horizon soil from a hardwood
    stand.
  snapshot_sha256: 81c4d5c0472a0098516cbdf7a72d7bbc834be40d2c03538f1c33252129d73185
  accessed_at: '2026-12-17T12:42:06.850933Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-forest-mineral-soil-temperature/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-forest-mineral-soil-temperature/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-forest-mineral-soil-temperature/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Respiration and microbial biomass carbon in Marcell forest A-horizon soil
    at four incubation temperatures
  outcome: supported
  summary: The October 2012 mineral-soil collection came from the A horizon under
    aspen, maple and basswood. The article identifies the horizon and soil series
    without giving its depth in centimetres, number of field plots or between-plot
    variation. In the separate respiration and biomass experiment, four incubators
    each held soil at one of 5, 10, 15 or 20 °C. Following one week in the incubator,
    the investigators measured CO₂ accumulation over 24 hours and then determined
    microbial biomass carbon. Supplementary Section III and Table S1 specify four
    laboratory replicates per soil and temperature. Replicate soil samples shared
    the incubator assigned to their temperature. The six weekly tracer replicates
    belong to the earlier experiment. The mineral-soil means in Figure S1a were approximately
    0.19 and 1.07 µg CO₂-C per g dry soil per hour at 5 and 20 °C, respectively. The
    authors report a nearly sixfold increase. The fitted mineral-soil slope across
    the four temperatures was 0.057 µg CO₂-C per g dry soil per hour per °C, R² =
    0.99. The graph displays means with standard errors, some smaller than the plotting
    symbol. Table S1 gives respiration-assay soil microbial biomass C after incubation
    at 5, 10, 15 and 20 °C as 276 ± 33, 236 ± 8.8, 282 ± 43 and 263 ± 9.3 µg C per
    g dry soil, respectively (mean ± SE, four replicates per treatment). The concentration
    was estimated by fumigation-extraction with a carbon recovery correction of 0.45.
    The temperature term in the analysis with both soils was nonsignificant (P = 0.474).
    No mineral-soil-specific endpoint pairwise test was reported. The temperatures
    were applied to collected soil under controlled conditions. The observation concerns
    short-term CO₂ release and an assay estimate of standing microbial biomass. The
    authors also calculated microbial production and turnover from several measurements
    under assumptions about biomass steady state and carbon fate. The study does not
    supply a field turnover rate or a direct count of cell divisions.
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: marcell-forest-mineral-soil-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Forest soil mineral horizon lacks the Marcell microbial respiration and microbial
    biomass temperature experiment
  description: Warming the collected forest A-horizon soil from 5 to 20 °C increased
    24-hour respiration almost sixfold. Microbial biomass carbon showed no detectable
    overall temperature effect in the analysis of both soil types.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the short-term temperature, measured respiration and microbial
    biomass comparison for Marcell A-horizon soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing Paracou and Achenkirch graphs and prior curation history.
  - Report the four laboratory replicates and one incubator per treatment temperature.
  - Separate observed carbon dioxide release and estimated biomass from calculated
    turnover.
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
limitations:
- The October 2012 mineral-soil collection came from the A horizon under aspen, maple
  and basswood. The article identifies the horizon and soil series without giving
  its depth in centimetres, number of field plots or between-plot variation.
- In the separate respiration and biomass experiment, four incubators each held soil
  at one of 5, 10, 15 or 20 °C. Following one week in the incubator, the investigators
  measured CO₂ accumulation over 24 hours and then determined microbial biomass carbon.
  Supplementary Section III and Table S1 specify four laboratory replicates per soil
  and temperature. Replicate soil samples shared the incubator assigned to their temperature.
  The six weekly tracer replicates belong to the earlier experiment.
- The temperatures were applied to collected soil under controlled conditions. The
  observation concerns short-term CO₂ release and an assay estimate of standing microbial
  biomass. The authors also calculated microbial production and turnover from several
  measurements under assumptions about biomass steady state and carbon fate. The study
  does not supply a field turnover rate or a direct count of cell divisions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T104301Z-achenkirch-forest-mineral-soil-drought
  relationship: The two previous graphs concern fertilization and substrate-induced
    respiration at Paracou and a throughfall-exclusion experiment at Achenkirch. The
    Marcell experiment adds a laboratory temperature contrast using mineral A-horizon
    soil from a hardwood stand.
```
