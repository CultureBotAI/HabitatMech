# Review petroleum loading and measured evaporative water loss from sandy soil at Yangling

- Review: 20261218T075653Z-yangling-oil-sandy-soil-evaporation-and-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:54:49.340002Z
- Finished UTC: 2026-12-18T07:56:53.108112Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding petroleum to Dingbian sandy soil increased its measured water repellency. The soil columns admitted water more slowly and lost less water by evaporation as the petroleum loading increased.

## Scope And Provenance

Li et al. collected uncontaminated sandy soil in Dingbian County and petroleum in Jingbian County, Shaanxi, China. The petroleum-treated portions of that soil supplied the laboratory material at Yangling.

Selection: GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven organism occurrences. The petroleum-treated Dingbian sandy soil is an independent example of the soil material. Earlier graphs cover respiration, storm infiltration, aggregate stability and the permeability of loose and dense sand. None quantifies accumulated evaporation across assigned oil loadings.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cb853af6daf3eb2f45466512a10038b2aa37bc5d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |

## Scientific And Domain Assessments

### Assigned petroleum loading, water infiltration rate and cumulative evaporation in sandy soil

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

Li et al. collected uncontaminated sandy soil in Dingbian County and petroleum in Jingbian County, Shaanxi, China. The petroleum-treated portions of that soil supplied the laboratory material at Yangling. The laboratory comparison used nominal additions of 0, 5, 10, 20 and 40 g petroleum per kg soil. The zero-addition arm used uncontaminated sandy soil from the same source. Water infiltration and evaporation were measured in soil columns. The water-drop penetration test classified the 0 g/kg soil as hydrophilic (penetration in less than 5 s). At 5 and 10 g/kg the soil was slightly and strongly hydrophobic, respectively. At 20 and 40 g/kg both soils were extremely hydrophobic. At petroleum loadings of 0, 5, 10, 20 and 40 g/kg, the average water infiltration rates were 5.65, 2.88, 1.17, 0.24 and 0.13 mm/min, respectively. These are laboratory soil-column rates. At petroleum loadings of 0, 5, 10, 20 and 40 g/kg, cumulative evaporation was 59.62, 55.26, 53.91, 45.03 and 37.76 mm of water, respectively. These values express accumulated water loss over the laboratory observation period.

## Findings

### F1: The existing sandy soil graphs lack a controlled oil-loading series with evaporative water loss

minor / open / confirmed; issue key: yangling-oil-sandy-soil-evaporation-and-infiltration.

Adding petroleum to Dingbian sandy soil increased its measured water repellency. The soil columns admitted water more slowly and lost less water by evaporation as the petroleum loading increased.

## Recommended Actions And Acceptance Checks

### ACT1

Add the independent laboratory study of oil loading and water loss with its controls, soil origin, units and cumulative evaporation series.

- Retain four earlier graphs, existing curation history and the GOLD material attestation.
- Verify the actual source soil and the untreated comparison.
- Match all five petroleum loadings to rates and accumulated depths.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.b689001db7; Native source attestation and four preserved graphs | supports | GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven organism occurrences. The petroleum-treated Dingbian sandy soil is an independent example of the soil material. Earlier graphs cover respiration, storm infiltration, aggregate stability and the permeability of loose and dense sand. None quantifies accumulated evaporation across assigned oil loadings. |
| E2 | DOI:10.1016/j.jhydrol.2024.131990; Published abstract, sample-origin paragraph in Materials and methods, and Results under Soil water repellency | supports | Li et al. collected uncontaminated sandy soil in Dingbian County and petroleum in Jingbian County, Shaanxi, China. The petroleum-treated portions of that soil supplied the laboratory material at Yangling. The laboratory comparison used nominal additions of 0, 5, 10, 20 and 40 g petroleum per kg soil. The zero-addition arm used uncontaminated sandy soil from the same source. Water infiltration and evaporation were measured in soil columns. The water-drop penetration test classified the 0 g/kg soil as hydrophilic (penetration in less than 5 s). At 5 and 10 g/kg the soil was slightly and strongly hydrophobic, respectively. At 20 and 40 g/kg both soils were extremely hydrophobic. At petroleum loadings of 0, 5, 10, 20 and 40 g/kg, the average water infiltration rates were 5.65, 2.88, 1.17, 0.24 and 0.13 mm/min, respectively. These are laboratory soil-column rates. At petroleum loadings of 0, 5, 10, 20 and 40 g/kg, cumulative evaporation was 59.62, 55.26, 53.91, 45.03 and 37.76 mm of water, respectively. These values express accumulated water loss over the laboratory observation period. |
| E3 | reviews/structured/20261218T002823Z-field-oil-sandy-soil-packing-and-permeability/review.yaml; Lange oil-contaminated sandy soil physical study | supports | GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven organism occurrences. The petroleum-treated Dingbian sandy soil is an independent example of the soil material. Earlier graphs cover respiration, storm infiltration, aggregate stability and the permeability of loose and dense sand. None quantifies accumulated evaporation across assigned oil loadings. |

## Limits And Additional Notes

- The verified published results report the loading series and endpoints. The accessible primary text does not specify independent column counts, endpoint variability or elapsed evaporation time. Cumulative evaporation is a water depth. These measurements do not individually establish a mediating effect of repellency or quantify field runoff.
- The publisher preview and any manuscript or publisher-returned file remain local. Only the separately written numerical reading is eligible for the literature catalog.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T075653Z-yangling-oil-sandy-soil-evaporation-and-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Review petroleum loading and measured evaporative water loss from sandy soil
  at Yangling
started_at: '2026-12-18T07:54:49.340002Z'
finished_at: '2026-12-18T07:56:53.108112Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the origin of the soil and
    petroleum, the five dosages, both numerical series and their units against the
    primary publication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding petroleum to Dingbian sandy soil increased its measured water repellency.
  The soil columns admitted water more slowly and lost less water by evaporation as
  the petroleum loading increased.
source:
  git_revision: cb853af6daf3eb2f45466512a10038b2aa37bc5d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: 2a1bfd88fc3e10cdd9ef65d698d776e3e8e41778f78ddb3964b1e7edeadc83ad
    role: target
  - path: reviews/structured/20261218T002823Z-field-oil-sandy-soil-packing-and-permeability/review.yaml
    sha256: 68c2bc26bccf13f0907fcdb7bf21da903d51f1cc98c0ee5ceff522ea43199a9c
    role: context
targets:
- target_id: habitatmech:GOLD.b689001db7
  label: oil-contaminated sandy soil
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
scope:
  description: Li et al. collected uncontaminated sandy soil in Dingbian County and
    petroleum in Jingbian County, Shaanxi, China. The petroleum-treated portions of
    that soil supplied the laboratory material at Yangling.
  selection: GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven
    organism occurrences. The petroleum-treated Dingbian sandy soil is an independent
    example of the soil material. Earlier graphs cover respiration, storm infiltration,
    aggregate stability and the permeability of loose and dense sand. None quantifies
    accumulated evaporation across assigned oil loadings.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.b689001db7
  locator: Native source attestation and four preserved graphs
  summary: GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven
    organism occurrences. The petroleum-treated Dingbian sandy soil is an independent
    example of the soil material. Earlier graphs cover respiration, storm infiltration,
    aggregate stability and the permeability of loose and dense sand. None quantifies
    accumulated evaporation across assigned oil loadings.
  snapshot_sha256: 2a1bfd88fc3e10cdd9ef65d698d776e3e8e41778f78ddb3964b1e7edeadc83ad
  accessed_at: '2026-12-18T07:56:53.108112Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.jhydrol.2024.131990
  locator: Published abstract, sample-origin paragraph in Materials and methods, and
    Results under Soil water repellency
  summary: Li et al. collected uncontaminated sandy soil in Dingbian County and petroleum
    in Jingbian County, Shaanxi, China. The petroleum-treated portions of that soil
    supplied the laboratory material at Yangling. The laboratory comparison used nominal
    additions of 0, 5, 10, 20 and 40 g petroleum per kg soil. The zero-addition arm
    used uncontaminated sandy soil from the same source. Water infiltration and evaporation
    were measured in soil columns. The water-drop penetration test classified the
    0 g/kg soil as hydrophilic (penetration in less than 5 s). At 5 and 10 g/kg the
    soil was slightly and strongly hydrophobic, respectively. At 20 and 40 g/kg both
    soils were extremely hydrophobic. At petroleum loadings of 0, 5, 10, 20 and 40
    g/kg, the average water infiltration rates were 5.65, 2.88, 1.17, 0.24 and 0.13
    mm/min, respectively. These are laboratory soil-column rates. At petroleum loadings
    of 0, 5, 10, 20 and 40 g/kg, cumulative evaporation was 59.62, 55.26, 53.91, 45.03
    and 37.76 mm of water, respectively. These values express accumulated water loss
    over the laboratory observation period.
  snapshot_sha256: e61a268ea06ca6b5272d1564e5df7b4ad10c978b558d71fc0b6dbbc5b47ceb19
  accessed_at: '2026-12-18T07:56:53.108112Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261218T002823Z-field-oil-sandy-soil-packing-and-permeability/review.yaml
  locator: Lange oil-contaminated sandy soil physical study
  summary: GOLD ecosystem 4204 attests terrestrial oil-contaminated sand with seven
    organism occurrences. The petroleum-treated Dingbian sandy soil is an independent
    example of the soil material. Earlier graphs cover respiration, storm infiltration,
    aggregate stability and the permeability of loose and dense sand. None quantifies
    accumulated evaporation across assigned oil loadings.
  snapshot_sha256: 68c2bc26bccf13f0907fcdb7bf21da903d51f1cc98c0ee5ceff522ea43199a9c
  accessed_at: '2026-12-18T07:56:53.108112Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yangling-oil-sandy-soil-evaporation-and-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yangling-oil-sandy-soil-evaporation-and-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/yangling-oil-sandy-soil-evaporation-and-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Assigned petroleum loading, water infiltration rate and cumulative evaporation
    in sandy soil
  outcome: supported
  summary: Li et al. collected uncontaminated sandy soil in Dingbian County and petroleum
    in Jingbian County, Shaanxi, China. The petroleum-treated portions of that soil
    supplied the laboratory material at Yangling. The laboratory comparison used nominal
    additions of 0, 5, 10, 20 and 40 g petroleum per kg soil. The zero-addition arm
    used uncontaminated sandy soil from the same source. Water infiltration and evaporation
    were measured in soil columns. The water-drop penetration test classified the
    0 g/kg soil as hydrophilic (penetration in less than 5 s). At 5 and 10 g/kg the
    soil was slightly and strongly hydrophobic, respectively. At 20 and 40 g/kg both
    soils were extremely hydrophobic. At petroleum loadings of 0, 5, 10, 20 and 40
    g/kg, the average water infiltration rates were 5.65, 2.88, 1.17, 0.24 and 0.13
    mm/min, respectively. These are laboratory soil-column rates. At petroleum loadings
    of 0, 5, 10, 20 and 40 g/kg, cumulative evaporation was 59.62, 55.26, 53.91, 45.03
    and 37.76 mm of water, respectively. These values express accumulated water loss
    over the laboratory observation period.
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: yangling-oil-sandy-soil-evaporation-and-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing sandy soil graphs lack a controlled oil-loading series with
    evaporative water loss
  description: Adding petroleum to Dingbian sandy soil increased its measured water
    repellency. The soil columns admitted water more slowly and lost less water by
    evaporation as the petroleum loading increased.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the independent laboratory study of oil loading and water loss
    with its controls, soil origin, units and cumulative evaporation series.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain four earlier graphs, existing curation history and the GOLD material attestation.
  - Verify the actual source soil and the untreated comparison.
  - Match all five petroleum loadings to rates and accumulated depths.
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
limitations:
- The verified published results report the loading series and endpoints. The accessible
  primary text does not specify independent column counts, endpoint variability or
  elapsed evaporation time. Cumulative evaporation is a water depth. These measurements
  do not individually establish a mediating effect of repellency or quantify field
  runoff.
- The publisher preview and any manuscript or publisher-returned file remain local.
  Only the separately written numerical reading is eligible for the literature catalog.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T002823Z-field-oil-sandy-soil-packing-and-permeability
  relationship: Adds a petroleum-loading experiment and cumulative evaporative loss
    to the prior packing and permeability study.
```
