# Runoff and sediment loss from temperate forest soils under simulated rainfall

- Review: 20261218T092734Z-hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:25:34.657309Z
- Finished UTC: 2026-12-18T09:27:34.604571Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Zemke applied the same calibrated rainfall sequence to forest surfaces. Undisturbed topsoil retained most of the input on the plot. Runoff and sediment export were higher on the sampled forest roads.

## Scope And Provenance

Undisturbed forest topsoil, skid trails and forest-road surfaces in two Rhineland-Palatinate headwater catchments.

Selection: The native GOLD path denotes soil in temperate forests. Six undisturbed plots in western German forests supply the soil observations. The remaining plots document comparisons with forestry infrastructure.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e861a5af2c7525f61dd7b7da712e41dd32e95935.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |

## Scientific And Domain Assessments

### Comparison of runoff and sediment export from undisturbed temperate forest soil, skid trails and forestry roads

evidence: supported. Targets: habitatmech:GOLD.fa541933af.

The author sampled six undisturbed topsoil plots, three in each forested catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100% on the three Hunsrück-Hochwald plots. Each 0.64 m² plot received three 30-minute events separated by five minutes. Calibration gave an intensity of 45 mm/h, median drop diameter of 0.28 mm and kinetic energy of 4.6 J m⁻² mm⁻¹. The mean cumulative runoff from the six undisturbed plots was 2.50 L/m² over the three events. The reported mean runoff coefficient was 3.7%. Mean sediment export from the undisturbed plots was 2.1, 1.3 and 1.3 g/m² in successive events, for a reported total of 4.7 g/m². Four rutted and five unrutted skid-trail plots formed separate comparison groups. Across the sequence, mean runoff was 40.78 L/m² from rutted plots and 10.08 L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and 14.8%, respectively. The road comparison comprised four fortified and four unfortified plots. All four unfortified plots were in the Laacher See catchment. Fortified and unfortified road plots produced means of 55.77 and 62.76 L/m², respectively. Their mean runoff coefficients were 81.9% and 92.1%. Table 9 gives 118.5 g/m² for fortified roads and 272.2 g/m² for unfortified roads over three events. The corresponding undisturbed mean was 4.7 g/m².

## Findings

### F1: Measured rainfall runoff and erosion are absent from the temperate forest soil graphs

minor / open / confirmed; issue key: hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion.

The author sampled six undisturbed topsoil plots, three in each forested catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100% on the three Hunsrück-Hochwald plots. Each 0.64 m² plot received three 30-minute events separated by five minutes. Calibration gave an intensity of 45 mm/h, median drop diameter of 0.28 mm and kinetic energy of 4.6 J m⁻² mm⁻¹. The mean cumulative runoff from the six undisturbed plots was 2.50 L/m² over the three events. The reported mean runoff coefficient was 3.7%. Mean sediment export from the undisturbed plots was 2.1, 1.3 and 1.3 g/m² in successive events, for a reported total of 4.7 g/m². Four rutted and five unrutted skid-trail plots formed separate comparison groups. Across the sequence, mean runoff was 40.78 L/m² from rutted plots and 10.08 L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and 14.8%, respectively. The road comparison comprised four fortified and four unfortified plots. All four unfortified plots were in the Laacher See catchment. Fortified and unfortified road plots produced means of 55.77 and 62.76 L/m², respectively. Their mean runoff coefficients were 81.9% and 92.1%. Table 9 gives 118.5 g/m² for fortified roads and 272.2 g/m² for unfortified roads over three events. The corresponding undisturbed mean was 4.7 g/m².

## Recommended Actions And Acceptance Checks

### ACT1

Add the experimentally applied rainfall sequence and the measured runoff and sediment export from the forest plots and comparison surfaces.

- Verify calibration, number of plots, number of rainfall events and durations in Tables 2 and 3.
- Check surface-specific water volumes and runoff coefficients against Table 5 and sediment units and means against Table 9.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil.yaml; Native identity and source attestation | supports | The native GOLD path denotes soil in temperate forests. Six undisturbed plots in western German forests supply the soil observations. The remaining plots document comparisons with forestry infrastructure. |
| E2 | https://doi.org/10.3390/hydrology3030025; Section 2.1 and Table 3, plots 18–23 | supports | The author sampled six undisturbed topsoil plots, three in each forested catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100% on the three Hunsrück-Hochwald plots. |
| E3 | https://doi.org/10.3390/hydrology3030025; Sections 2.2–2.4 and Table 2 | supports | Each 0.64 m² plot received three 30-minute events separated by five minutes. Calibration gave an intensity of 45 mm/h, median drop diameter of 0.28 mm and kinetic energy of 4.6 J m⁻² mm⁻¹. |
| E4 | https://doi.org/10.3390/hydrology3030025; Tables 4 and 5 | supports | The mean cumulative runoff from the six undisturbed plots was 2.50 L/m² over the three events. The reported mean runoff coefficient was 3.7%. |
| E5 | https://doi.org/10.3390/hydrology3030025; Table 9, undisturbed topsoil row | supports | Mean sediment export from the undisturbed plots was 2.1, 1.3 and 1.3 g/m² in successive events, for a reported total of 4.7 g/m². |
| E6 | https://doi.org/10.3390/hydrology3030025; Table 3, plots 9–17 | supports | Four rutted and five unrutted skid-trail plots formed separate comparison groups. |
| E7 | https://doi.org/10.3390/hydrology3030025; Table 5 | supports | Across the sequence, mean runoff was 40.78 L/m² from rutted plots and 10.08 L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and 14.8%, respectively. |
| E8 | https://doi.org/10.3390/hydrology3030025; Table 3, plots 1–8 | supports | The road comparison comprised four fortified and four unfortified plots. All four unfortified plots were in the Laacher See catchment. |
| E9 | https://doi.org/10.3390/hydrology3030025; Table 5 | supports | Fortified and unfortified road plots produced means of 55.77 and 62.76 L/m², respectively. Their mean runoff coefficients were 81.9% and 92.1%. |
| E10 | https://doi.org/10.3390/hydrology3030025; Tables 8 and 9 | supports | Table 9 gives 118.5 g/m² for fortified roads and 272.2 g/m² for unfortified roads over three events. The corresponding undisturbed mean was 4.7 g/m². |

## Limits And Additional Notes

- The undisturbed plots represent the temperate forest soil. Fortified and unfortified roads are comparison surfaces, including imported base material on fortified roads. The study did not assign pedogenic horizons.
- The five surface categories contained different plots with different cover, slope and traffic history. Three events repeated on a plot are a single sequence. The 30-minute events do not represent independent trials.
- The paper reports a possible 10% rainfall-input error and derives infiltration by subtraction. Runoff and eroded sediment were collected directly. Table 9 gives mean accumulated sediment. Its rounded values do not reproduce the 36-fold and 68-fold ratios given in the discussion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T092734Z-hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Runoff and sediment loss from temperate forest soils under simulated rainfall
started_at: '2026-12-18T09:25:34.657309Z'
finished_at: '2026-12-18T09:27:34.604571Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field design and numerical tables in the original
    publication, along with the native habitat, predecessor study, and the adjoining
    simulated-rainfall material review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Zemke applied the same calibrated rainfall sequence to forest surfaces. Undisturbed
  topsoil retained most of the input on the plot. Runoff and sediment export were
  higher on the sampled forest roads.
source:
  git_revision: e861a5af2c7525f61dd7b7da712e41dd32e95935
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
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
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: 7a6e79d24e42d4c3100565b30966ab5452e98884d9e5bc68c0de2c6257f3b404
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T062402Z-zhaotuan-temperate-forest-soil-biomass/review.yaml
    sha256: dc1bebe95386c5f70429376e78b28ad29f91dbabc375487039d6b8197336e0d6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.fa541933af
  label: temperate forest soil
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Undisturbed forest topsoil, skid trails and forest-road surfaces in
    two Rhineland-Palatinate headwater catchments.
  selection: The native GOLD path denotes soil in temperate forests. Six undisturbed
    plots in western German forests supply the soil observations. The remaining plots
    document comparisons with forestry infrastructure.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa541933af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD path denotes soil in temperate forests. Six undisturbed
    plots in western German forests supply the soil observations. The remaining plots
    document comparisons with forestry infrastructure.
  snapshot_sha256: 7a6e79d24e42d4c3100565b30966ab5452e98884d9e5bc68c0de2c6257f3b404
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Section 2.1 and Table 3, plots 18–23
  summary: The author sampled six undisturbed topsoil plots, three in each forested
    catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100%
    on the three Hunsrück-Hochwald plots.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Sections 2.2–2.4 and Table 2
  summary: Each 0.64 m² plot received three 30-minute events separated by five minutes.
    Calibration gave an intensity of 45 mm/h, median drop diameter of 0.28 mm and
    kinetic energy of 4.6 J m⁻² mm⁻¹.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Tables 4 and 5
  summary: The mean cumulative runoff from the six undisturbed plots was 2.50 L/m²
    over the three events. The reported mean runoff coefficient was 3.7%.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Table 9, undisturbed topsoil row
  summary: Mean sediment export from the undisturbed plots was 2.1, 1.3 and 1.3 g/m²
    in successive events, for a reported total of 4.7 g/m².
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Table 3, plots 9–17
  summary: Four rutted and five unrutted skid-trail plots formed separate comparison
    groups.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Table 5
  summary: Across the sequence, mean runoff was 40.78 L/m² from rutted plots and 10.08
    L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and 14.8%,
    respectively.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Table 3, plots 1–8
  summary: The road comparison comprised four fortified and four unfortified plots.
    All four unfortified plots were in the Laacher See catchment.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Table 5
  summary: Fortified and unfortified road plots produced means of 55.77 and 62.76
    L/m², respectively. Their mean runoff coefficients were 81.9% and 92.1%.
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.3390/hydrology3030025
  locator: Tables 8 and 9
  summary: Table 9 gives 118.5 g/m² for fortified roads and 272.2 g/m² for unfortified
    roads over three events. The corresponding undisturbed mean was 4.7 g/m².
  snapshot_sha256: 9c6f2a4d0346842c31cb57bcd775c33c18a9d5f7cf672410629734119fc6ae84
  accessed_at: '2026-12-18T09:27:34.604571Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Comparison of runoff and sediment export from undisturbed temperate forest
    soil, skid trails and forestry roads
  outcome: supported
  summary: The author sampled six undisturbed topsoil plots, three in each forested
    catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100%
    on the three Hunsrück-Hochwald plots. Each 0.64 m² plot received three 30-minute
    events separated by five minutes. Calibration gave an intensity of 45 mm/h, median
    drop diameter of 0.28 mm and kinetic energy of 4.6 J m⁻² mm⁻¹. The mean cumulative
    runoff from the six undisturbed plots was 2.50 L/m² over the three events. The
    reported mean runoff coefficient was 3.7%. Mean sediment export from the undisturbed
    plots was 2.1, 1.3 and 1.3 g/m² in successive events, for a reported total of
    4.7 g/m². Four rutted and five unrutted skid-trail plots formed separate comparison
    groups. Across the sequence, mean runoff was 40.78 L/m² from rutted plots and
    10.08 L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and
    14.8%, respectively. The road comparison comprised four fortified and four unfortified
    plots. All four unfortified plots were in the Laacher See catchment. Fortified
    and unfortified road plots produced means of 55.77 and 62.76 L/m², respectively.
    Their mean runoff coefficients were 81.9% and 92.1%. Table 9 gives 118.5 g/m²
    for fortified roads and 272.2 g/m² for unfortified roads over three events. The
    corresponding undisturbed mean was 4.7 g/m².
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
findings:
- finding_id: F1
  issue_key: hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Measured rainfall runoff and erosion are absent from the temperate forest
    soil graphs
  description: The author sampled six undisturbed topsoil plots, three in each forested
    catchment. Vegetation cover ranged from 2% to 100% in Laacher See and was 100%
    on the three Hunsrück-Hochwald plots. Each 0.64 m² plot received three 30-minute
    events separated by five minutes. Calibration gave an intensity of 45 mm/h, median
    drop diameter of 0.28 mm and kinetic energy of 4.6 J m⁻² mm⁻¹. The mean cumulative
    runoff from the six undisturbed plots was 2.50 L/m² over the three events. The
    reported mean runoff coefficient was 3.7%. Mean sediment export from the undisturbed
    plots was 2.1, 1.3 and 1.3 g/m² in successive events, for a reported total of
    4.7 g/m². Four rutted and five unrutted skid-trail plots formed separate comparison
    groups. Across the sequence, mean runoff was 40.78 L/m² from rutted plots and
    10.08 L/m² from unrutted plots. Their mean runoff coefficients were 59.9% and
    14.8%, respectively. The road comparison comprised four fortified and four unfortified
    plots. All four unfortified plots were in the Laacher See catchment. Fortified
    and unfortified road plots produced means of 55.77 and 62.76 L/m², respectively.
    Their mean runoff coefficients were 81.9% and 92.1%. Table 9 gives 118.5 g/m²
    for fortified roads and 272.2 g/m² for unfortified roads over three events. The
    corresponding undisturbed mean was 4.7 g/m².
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
  - E8
  - E9
  - E10
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the experimentally applied rainfall sequence and the measured runoff
    and sediment export from the forest plots and comparison surfaces.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify calibration, number of plots, number of rainfall events and durations in
    Tables 2 and 3.
  - Check surface-specific water volumes and runoff coefficients against Table 5 and
    sediment units and means against Table 9.
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The undisturbed plots represent the temperate forest soil. Fortified and unfortified
  roads are comparison surfaces, including imported base material on fortified roads.
  The study did not assign pedogenic horizons.
- The five surface categories contained different plots with different cover, slope
  and traffic history. Three events repeated on a plot are a single sequence. The
  30-minute events do not represent independent trials.
- The paper reports a possible 10% rainfall-input error and derives infiltration by
  subtraction. Runoff and eroded sediment were collected directly. Table 9 gives mean
  accumulated sediment. Its rounded values do not reproduce the 36-fold and 68-fold
  ratios given in the discussion.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T062402Z-zhaotuan-temperate-forest-soil-biomass
  relationship: follows_up
```
