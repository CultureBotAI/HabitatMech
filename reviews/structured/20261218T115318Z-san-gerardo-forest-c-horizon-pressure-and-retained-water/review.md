# Review the effect of imposed suction on water retained by tropical forest C-horizon soil

- Review: 20261218T115318Z-san-gerardo-forest-c-horizon-pressure-and-retained-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:51:21.241344Z
- Finished UTC: 2026-12-18T11:53:18.028444Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Increasing suction reduced the water remaining in intact samples from the gravelly cloud-forest C horizon. The C material retained less water than neighboring forest Bw and buried Ab material at the same imposed suctions.

## Scope And Provenance

The frozen material is the designated C horizon of tropical forest soil. The intact sandy gravel in the San Gerardo cloud-forest C horizon is an example of this material. The underlying buried Ab and overlying Bw horizons serve as within-forest comparators. Only the cloud-forest sample series is used.

Selection: The frozen material is the designated C horizon of tropical forest soil. The intact sandy gravel in the San Gerardo cloud-forest C horizon is an example of this material. The underlying buried Ab and overlying Bw horizons serve as within-forest comparators. Only the cloud-forest sample series is used.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base adc591595c230ac7a26406630a3f77046e0bc6dc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c1dd680dc7 | data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml | generated | tropical forest soil C horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c1dd680dc7 | The native validation passed. |

## Scientific And Domain Assessments

### Water retained after equilibration at imposed soil water suction

graph: concern. Targets: habitatmech:GOLD.c1dd680dc7.

Tobón and colleagues sampled the gravelly sand C horizon beneath mature montane cloud forest near San Gerardo, Costa Rica. They saturated intact samples and weighed them after equilibration at successive levels of suction. The Methods describe three samples per site and depth, with 392 samples across the forest. Figure 52.3a gives no separate count or error bars for the forest C series. On the forest C-horizon curve in Figure 52.3a (cross symbols), volumetric water content was about 0.71 cm³/cm³ at the initial plotted point and 0.47–0.48, 0.38, 0.29 and 0.23–0.24 cm³/cm³ after equilibration at approximately 1, 10, 100 and 1500 kPa of suction. Applied suctions come from the Methods and the plotted horizontal axis is log₁₀ pressure head in cm. The symbols represent measurements. The continuous line is a fitted function. At approximately 1 and 100 kPa, the forest C horizon retained about 0.47–0.48 and 0.29 cm³/cm³. The corresponding measured symbols for the forest Bw horizon read about 0.71 and 0.47 cm³/cm³, and for the buried Ab horizon about 0.73 and 0.55 cm³/cm³ (Figure 52.3a). These are descriptive comparisons among separately collected horizons at common laboratory suctions. The figure gives no test for the contrasts.

## Findings

### F1: The tropical forest C horizon lacks its measured response to increasing suction

minor / open / confirmed; issue key: san-gerardo-forest-c-horizon-pressure-and-retained-water.

The existing San Gerardo graph describes field moisture, conductivity and catchment observations. The separate experiment measured the response of intact material to assigned laboratory suctions.

## Recommended Actions And Acceptance Checks

### ACT1

Add soil water content after equilibration at four imposed suctions and the comparison with neighboring forest horizons.

- Confirm the C-horizon material and the forest-only panel.
- Read the measured symbols and reconcile the pressure-head scale with the laboratory suctions.
- Distinguish field and laboratory units, fitted lines and repeated pressure levels.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1017/CBO9780511778384.054; Methods, soil sampling and water retention, pp. 503–505 | supports | Tobón and colleagues sampled the gravelly sand C horizon beneath mature montane cloud forest near San Gerardo, Costa Rica. They saturated intact samples and weighed them after equilibration at successive levels of suction. The Methods describe three samples per site and depth, with 392 samples across the forest. Figure 52.3a gives no separate count or error bars for the forest C series. |
| E2 | https://doi.org/10.1017/CBO9780511778384.054; Figure 52.3a, forest C horizon, p. 508 | supports | On the forest C-horizon curve in Figure 52.3a (cross symbols), volumetric water content was about 0.71 cm³/cm³ at the initial plotted point and 0.47–0.48, 0.38, 0.29 and 0.23–0.24 cm³/cm³ after equilibration at approximately 1, 10, 100 and 1500 kPa of suction. Applied suctions come from the Methods and the plotted horizontal axis is log₁₀ pressure head in cm. The symbols represent measurements. The continuous line is a fitted function. |
| E3 | https://doi.org/10.1017/CBO9780511778384.054; Figure 52.3a, forest Bw and buried Ab comparisons at the same suctions, p. 508 | supports | At approximately 1 and 100 kPa, the forest C horizon retained about 0.47–0.48 and 0.29 cm³/cm³. The corresponding measured symbols for the forest Bw horizon read about 0.71 and 0.47 cm³/cm³, and for the buried Ab horizon about 0.73 and 0.55 cm³/cm³ (Figure 52.3a). These are descriptive comparisons among separately collected horizons at common laboratory suctions. The figure gives no test for the contrasts. |

## Limits And Additional Notes

- The point readings are approximate. Figure 52.3a gives no separate sample count, dispersion or pairwise comparison for the C-horizon points.
- The forest and pasture study used two catchments. The water-retention series and the previously curated field sensors have separate sample designs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T115318Z-san-gerardo-forest-c-horizon-pressure-and-retained-water
kind: record
repository: CultureBotAI/HabitatMech
title: Review the effect of imposed suction on water retained by tropical forest C-horizon
  soil
started_at: '2026-12-18T11:51:21.241344Z'
finished_at: '2026-12-18T11:53:18.028444Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the measured cross symbols against the pressure
    head axis, fitted line and documented design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Increasing suction reduced the water remaining in intact samples from the
  gravelly cloud-forest C horizon. The C material retained less water than neighboring
  forest Bw and buried Ab material at the same imposed suctions.
source:
  git_revision: adc591595c230ac7a26406630a3f77046e0bc6dc
  state: git_commit
  inputs:
  - path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    sha256: 2fa7e71a36532dd3ee55ffa2597d770ff6abeabc215d534918c2f0186a61e21b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: be919befb2045d83e8397d5cfdcd9e46a881f30ef5a7801650ef700ec2ad4913
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
    sha256: 4ecfe7e297ad31e6f2895c43934366e6b0e86186ecdc1c31eb0805aa2976c932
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T094657Z-san-gerardo-forest-c-horizon-hydraulic-conductivity/review.yaml
    sha256: 9d6c6a463709480b4742c258c9e941c95db247ec8be3da5a54054192301a1781
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.c1dd680dc7
  label: tropical forest soil C horizon
  path: data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
scope:
  description: The frozen material is the designated C horizon of tropical forest
    soil. The intact sandy gravel in the San Gerardo cloud-forest C horizon is an
    example of this material. The underlying buried Ab and overlying Bw horizons serve
    as within-forest comparators. Only the cloud-forest sample series is used.
  selection: The frozen material is the designated C horizon of tropical forest soil.
    The intact sandy gravel in the San Gerardo cloud-forest C horizon is an example
    of this material. The underlying buried Ab and overlying Bw horizons serve as
    within-forest comparators. Only the cloud-forest sample series is used.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c1dd680dc7
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1017/CBO9780511778384.054
  locator: Methods, soil sampling and water retention, pp. 503–505
  summary: Tobón and colleagues sampled the gravelly sand C horizon beneath mature
    montane cloud forest near San Gerardo, Costa Rica. They saturated intact samples
    and weighed them after equilibration at successive levels of suction. The Methods
    describe three samples per site and depth, with 392 samples across the forest.
    Figure 52.3a gives no separate count or error bars for the forest C series.
  snapshot_sha256: 5a83c45d90d474428ef195dbb386ccab057ad1e4b9c28b2395b644154dde3ba3
  accessed_at: '2026-12-18T11:53:18.028444Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1017/CBO9780511778384.054
  locator: Figure 52.3a, forest C horizon, p. 508
  summary: On the forest C-horizon curve in Figure 52.3a (cross symbols), volumetric
    water content was about 0.71 cm³/cm³ at the initial plotted point and 0.47–0.48,
    0.38, 0.29 and 0.23–0.24 cm³/cm³ after equilibration at approximately 1, 10, 100
    and 1500 kPa of suction. Applied suctions come from the Methods and the plotted
    horizontal axis is log₁₀ pressure head in cm. The symbols represent measurements.
    The continuous line is a fitted function.
  snapshot_sha256: 5a83c45d90d474428ef195dbb386ccab057ad1e4b9c28b2395b644154dde3ba3
  accessed_at: '2026-12-18T11:53:18.028444Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1017/CBO9780511778384.054
  locator: Figure 52.3a, forest Bw and buried Ab comparisons at the same suctions,
    p. 508
  summary: At approximately 1 and 100 kPa, the forest C horizon retained about 0.47–0.48
    and 0.29 cm³/cm³. The corresponding measured symbols for the forest Bw horizon
    read about 0.71 and 0.47 cm³/cm³, and for the buried Ab horizon about 0.73 and
    0.55 cm³/cm³ (Figure 52.3a). These are descriptive comparisons among separately
    collected horizons at common laboratory suctions. The figure gives no test for
    the contrasts.
  snapshot_sha256: 5a83c45d90d474428ef195dbb386ccab057ad1e4b9c28b2395b644154dde3ba3
  accessed_at: '2026-12-18T11:53:18.028444Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/c_horizon_substratum__d00dc028.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-pressure-and-retained-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-pressure-and-retained-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/san-gerardo-forest-c-horizon-pressure-and-retained-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Water retained after equilibration at imposed soil water suction
  outcome: concern
  summary: Tobón and colleagues sampled the gravelly sand C horizon beneath mature
    montane cloud forest near San Gerardo, Costa Rica. They saturated intact samples
    and weighed them after equilibration at successive levels of suction. The Methods
    describe three samples per site and depth, with 392 samples across the forest.
    Figure 52.3a gives no separate count or error bars for the forest C series. On
    the forest C-horizon curve in Figure 52.3a (cross symbols), volumetric water content
    was about 0.71 cm³/cm³ at the initial plotted point and 0.47–0.48, 0.38, 0.29
    and 0.23–0.24 cm³/cm³ after equilibration at approximately 1, 10, 100 and 1500
    kPa of suction. Applied suctions come from the Methods and the plotted horizontal
    axis is log₁₀ pressure head in cm. The symbols represent measurements. The continuous
    line is a fitted function. At approximately 1 and 100 kPa, the forest C horizon
    retained about 0.47–0.48 and 0.29 cm³/cm³. The corresponding measured symbols
    for the forest Bw horizon read about 0.71 and 0.47 cm³/cm³, and for the buried
    Ab horizon about 0.73 and 0.55 cm³/cm³ (Figure 52.3a). These are descriptive comparisons
    among separately collected horizons at common laboratory suctions. The figure
    gives no test for the contrasts.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: san-gerardo-forest-c-horizon-pressure-and-retained-water
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest C horizon lacks its measured response to increasing suction
  description: The existing San Gerardo graph describes field moisture, conductivity
    and catchment observations. The separate experiment measured the response of intact
    material to assigned laboratory suctions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add soil water content after equilibration at four imposed suctions
    and the comparison with neighboring forest horizons.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the C-horizon material and the forest-only panel.
  - Read the measured symbols and reconcile the pressure-head scale with the laboratory
    suctions.
  - Distinguish field and laboratory units, fitted lines and repeated pressure levels.
  target_ids:
  - habitatmech:GOLD.c1dd680dc7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/c_horizon_substratum__d00dc028.yaml
    role: Authoritative study graph
limitations:
- The point readings are approximate. Figure 52.3a gives no separate sample count,
  dispersion or pairwise comparison for the C-horizon points.
- The forest and pasture study used two catchments. The water-retention series and
  the previously curated field sensors have separate sample designs.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T094657Z-san-gerardo-forest-c-horizon-hydraulic-conductivity
  relationship: follows_up
```
