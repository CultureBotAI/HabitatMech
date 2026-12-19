# Tillage history, drainage and nutrient concentrations beneath Rowden Moor pasture

- Review: 20261219T133943Z-rowden-moor-pasture-mineral-soil-tillage-and-drainage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T13:37:28.862837Z
- Finished UTC: 2026-12-19T13:39:43.772960Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the undrained plots ploughed five years before sampling than in either long-unploughed group. The authors found no significant differences among the four management combinations for carbon or phosphorus at this depth.

## Scope And Provenance

Pasture mineral soil at 10–30 cm in the Rowden Moor drainage and reseeding study.

Selection: GOLD ecosystem 8079 identifies pasture mineral soil. The selected measurements came from the 10–30 cm interval in clayey soils under grazed permanent pasture. The surface interval may include the turf and serves only as context for the published interaction tests.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4ae408ca4326c662470b4096a0a2b9a272023741.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.debc272058 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml | generated | pasture mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |

## Scientific And Domain Assessments

### Tillage history, drainage and nutrient concentrations beneath Rowden Moor pasture

evidence: supported. Targets: habitatmech:GOLD.debc272058.

At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the undrained plots ploughed five years before sampling than in either long-unploughed group. The authors found no significant differences among the four management combinations for carbon or phosphorus at this depth.

## Findings

### F1: Rowden Moor field plots support a mineral-soil nitrogen contrast

minor / open / confirmed; issue key: rowden-moor-pasture-mineral-soil-tillage-and-drainage.

At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the undrained plots ploughed five years before sampling than in either long-unploughed group. The authors found no significant differences among the four management combinations for carbon or phosphorus at this depth.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured soil nitrogen contrast and the lower-depth carbon, phosphorus and pH comparisons.

- Verify sample nesting and restrict the graph to 10–30 cm.
- Check nitrogen concentrations against the 80 lower-depth records and distinguish the interaction P values from within-depth contrasts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml; Native identity and source attestation | supports | GOLD ecosystem 8079 identifies pasture mineral soil. The selected measurements came from the 10–30 cm interval in clayey soils under grazed permanent pasture. The surface interval may include the turf and serves only as context for the published interaction tests. |
| E2 | https://doi.org/10.1002/glr2.70033; Materials and methods, study site, experimental design and soil sampling. | supports | Eight one-hectare sheep-pasture plots combined two drainage histories with two tillage histories. Each of the four combinations had two plots. Ten cores per plot were subsamples, and each core provided a 10–30 cm interval in August 2022. |
| E3 | https://doi.org/10.1002/glr2.70033; Results, Figure 1b and Table 1. | supports | At 10–30 cm the authors found higher total nitrogen in undrained plots ploughed five years earlier than in both groups unploughed for at least 30 years. The three-way interaction with depth had P = 0.013. This P value is for the interaction across both depths. |
| E4 | https://doi.org/10.23637/mx8uwhme; data.csv, C_to_N_ratio for the 10–30 cm interval, grouped by plot and management history. | supports | For plots ploughed five years earlier, mean soil carbon-to-nitrogen mass ratios were 8.86 under drainage and 8.79 without drainage. Long-unploughed plots averaged 8.92 and 9.31, respectively. These are descriptive means of the core-level ratios, averaged within plots and then equally across the two plots in each group. |
| E5 | https://doi.org/10.1002/glr2.70033; Results and Figure 1a, comparisons within the lower depth. | supports | At 10–30 cm the four combinations of drainage and tillage history did not differ significantly in total carbon concentration. The authors found differences among management combinations at 0–10 cm. |
| E6 | https://doi.org/10.1002/glr2.70033; Results and Figure 1c, total phosphorus concentrations. | supports | The authors report no significant differences among the four management combinations at 10–30 cm. The overall interaction between drainage, tillage history and depth had P = 0.022. Phosphorus was reported in mg/kg. |
| E7 | https://doi.org/10.1002/glr2.70033; Results and Figure 1d, soil pH measured in water. | supports | The authors describe similar pH among management combinations within each depth. Their three-way interaction across depths had P = 0.005. The 10–30 cm comparison concerns a water-based pH measurement. |

## Limits And Additional Notes

- Ploughing in 2017 was followed by reseeding. Management histories include both operations.
- There were two independent one-hectare plots per management combination. Paired depths and ten cores per plot are repeated observations.
- The endpoints are concentrations and soil pH. Carbon stocks, nutrient fluxes and microbial responses were unmeasured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T133943Z-rowden-moor-pasture-mineral-soil-tillage-and-drainage
kind: record
repository: CultureBotAI/HabitatMech
title: Tillage history, drainage and nutrient concentrations beneath Rowden Moor pasture
started_at: '2026-12-19T13:37:28.862837Z'
finished_at: '2026-12-19T13:39:43.772960Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the primary article and reanalysed every archived depth
    sample by plot. Verified the 10–30 cm interval against the curated pasture mineral-soil
    definition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the undrained
  plots ploughed five years before sampling than in either long-unploughed group.
  The authors found no significant differences among the four management combinations
  for carbon or phosphorus at this depth.
source:
  git_revision: 4ae408ca4326c662470b4096a0a2b9a272023741
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
    sha256: 030aaee3899e35cb4bf506cec94df012eaaa18bfc4d8f1c906ea2633f1fddd9e
    role: target
  - path: reviews/structured/20261217T142636Z-jaun-pasture-mineral-soil-warming/review.yaml
    sha256: f75f5ed1767a2b9dd3388310c0076dec8b2118e68a7469e2915e8b39dc945d21
    role: context
targets:
- target_id: habitatmech:GOLD.debc272058
  label: pasture mineral soil
  path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
scope:
  description: Pasture mineral soil at 10–30 cm in the Rowden Moor drainage and reseeding
    study.
  selection: GOLD ecosystem 8079 identifies pasture mineral soil. The selected measurements
    came from the 10–30 cm interval in clayey soils under grazed permanent pasture.
    The surface interval may include the turf and serves only as context for the published
    interaction tests.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.debc272058
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  locator: Native identity and source attestation
  summary: GOLD ecosystem 8079 identifies pasture mineral soil. The selected measurements
    came from the 10–30 cm interval in clayey soils under grazed permanent pasture.
    The surface interval may include the turf and serves only as context for the published
    interaction tests.
  snapshot_sha256: 030aaee3899e35cb4bf506cec94df012eaaa18bfc4d8f1c906ea2633f1fddd9e
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/glr2.70033
  locator: Materials and methods, study site, experimental design and soil sampling.
  summary: Eight one-hectare sheep-pasture plots combined two drainage histories with
    two tillage histories. Each of the four combinations had two plots. Ten cores
    per plot were subsamples, and each core provided a 10–30 cm interval in August
    2022.
  snapshot_sha256: 3f8cf42a06dc1c618575b2054a489b9f7b17ee67be3372e7e625afaefaf5b85b
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/glr2.70033
  locator: Results, Figure 1b and Table 1.
  summary: At 10–30 cm the authors found higher total nitrogen in undrained plots
    ploughed five years earlier than in both groups unploughed for at least 30 years.
    The three-way interaction with depth had P = 0.013. This P value is for the interaction
    across both depths.
  snapshot_sha256: 3f8cf42a06dc1c618575b2054a489b9f7b17ee67be3372e7e625afaefaf5b85b
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.23637/mx8uwhme
  locator: data.csv, C_to_N_ratio for the 10–30 cm interval, grouped by plot and management
    history.
  summary: For plots ploughed five years earlier, mean soil carbon-to-nitrogen mass
    ratios were 8.86 under drainage and 8.79 without drainage. Long-unploughed plots
    averaged 8.92 and 9.31, respectively. These are descriptive means of the core-level
    ratios, averaged within plots and then equally across the two plots in each group.
  snapshot_sha256: 04946efd21c1e74d97f5283655686dd7fc4cf5e69a87b2b331c4f72af7e16952
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/glr2.70033
  locator: Results and Figure 1a, comparisons within the lower depth.
  summary: At 10–30 cm the four combinations of drainage and tillage history did not
    differ significantly in total carbon concentration. The authors found differences
    among management combinations at 0–10 cm.
  snapshot_sha256: 3f8cf42a06dc1c618575b2054a489b9f7b17ee67be3372e7e625afaefaf5b85b
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/glr2.70033
  locator: Results and Figure 1c, total phosphorus concentrations.
  summary: The authors report no significant differences among the four management
    combinations at 10–30 cm. The overall interaction between drainage, tillage history
    and depth had P = 0.022. Phosphorus was reported in mg/kg.
  snapshot_sha256: 3f8cf42a06dc1c618575b2054a489b9f7b17ee67be3372e7e625afaefaf5b85b
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1002/glr2.70033
  locator: Results and Figure 1d, soil pH measured in water.
  summary: The authors describe similar pH among management combinations within each
    depth. Their three-way interaction across depths had P = 0.005. The 10–30 cm comparison
    concerns a water-based pH measurement.
  snapshot_sha256: 3f8cf42a06dc1c618575b2054a489b9f7b17ee67be3372e7e625afaefaf5b85b
  accessed_at: '2026-12-19T13:39:43.772960Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/rowden-moor-pasture-mineral-soil-tillage-and-drainage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/rowden-moor-pasture-mineral-soil-tillage-and-drainage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/rowden-moor-pasture-mineral-soil-tillage-and-drainage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tillage history, drainage and nutrient concentrations beneath Rowden Moor
    pasture
  outcome: supported
  summary: At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the undrained
    plots ploughed five years before sampling than in either long-unploughed group.
    The authors found no significant differences among the four management combinations
    for carbon or phosphorus at this depth.
  target_ids:
  - habitatmech:GOLD.debc272058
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
  issue_key: rowden-moor-pasture-mineral-soil-tillage-and-drainage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Rowden Moor field plots support a mineral-soil nitrogen contrast
  description: At 10–30 cm beneath sheep pasture, soil nitrogen was higher in the
    undrained plots ploughed five years before sampling than in either long-unploughed
    group. The authors found no significant differences among the four management
    combinations for carbon or phosphorus at this depth.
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
  - habitatmech:GOLD.debc272058
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured soil nitrogen contrast and the lower-depth carbon,
    phosphorus and pH comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify sample nesting and restrict the graph to 10–30 cm.
  - Check nitrogen concentrations against the 80 lower-depth records and distinguish
    the interaction P values from within-depth contrasts.
  target_ids:
  - habitatmech:GOLD.debc272058
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
limitations:
- Ploughing in 2017 was followed by reseeding. Management histories include both operations.
- There were two independent one-hectare plots per management combination. Paired
  depths and ten cores per plot are repeated observations.
- The endpoints are concentrations and soil pH. Carbon stocks, nutrient fluxes and
  microbial responses were unmeasured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T142636Z-jaun-pasture-mineral-soil-warming
  relationship: The preceding review covers an independent laboratory warming study
    of pasture mineral soil.
```
