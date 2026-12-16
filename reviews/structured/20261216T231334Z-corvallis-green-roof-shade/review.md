# Daytime and nighttime temperature extremes in shaded and exposed green-roof media at Corvallis

- Review: 20261216T231334Z-corvallis-green-roof-shade
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:12:25.552679Z
- Finished UTC: 2026-12-16T23:13:34.103476Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During a 35-day rooftop experiment in Corvallis, the green-roof growing media beneath reflective covers had lower mean daytime maxima and higher mean nighttime minima than the exposed media. Both measurements came from probes in unplanted trays on one roof.

## Scope And Provenance

The native GOLD garden/green roof soil is a growing material. The Corvallis study tested that material directly in outdoor roof modules without growing plants. Its observations apply to the three prepared extensive green-roof media under the reported exposures.

Selection: The native GOLD garden/green roof soil is a growing material. The Corvallis study tested that material directly in outdoor roof modules without growing plants. Its observations apply to the three prepared extensive green-roof media under the reported exposures.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9a69aebd2124d2c0ab7771746bebf567b5cab882.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |

## Scientific And Domain Assessments

### Daytime and nighttime temperature extremes under rooftop shade

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Bollman et al. compared white reflective acrylic covers with open tubs on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September 15, 2016. Three tubs per exposure each held three unplanted trays of extensive green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice formulation was placed in each tub. The three open tubs and three covered tubs occupied successive parts of one west-to-east row. Across 35 days the mean daily daytime maximum temperature inside the growing medium was 35.1 ± 0.34 °C in exposed trays and 29.5 ± 0.91 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). The nine tray summaries per exposure came from three tubs. West-facing shaded tray positions received some afternoon sun; Table 1 pools all positions. Mean daily nighttime minimum temperature inside the growing medium was 13.0 ± 0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). These are pooled summaries of repeated readings in the same trays. One probe in the center of each tray measured temperature within the medium.

## Findings

### F1: The green-roof growing-medium record has a direct thermal comparison under reflective shading

minor / open / confirmed; issue key: corvallis-green-roof-shade.

Bollman et al. compared white reflective acrylic covers with open tubs on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September 15, 2016. Three tubs per exposure each held three unplanted trays of extensive green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice formulation was placed in each tub. The three open tubs and three covered tubs occupied successive parts of one west-to-east row. Across 35 days the mean daily daytime maximum temperature inside the growing medium was 35.1 ± 0.34 °C in exposed trays and 29.5 ± 0.91 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). The nine tray summaries per exposure came from three tubs. West-facing shaded tray positions received some afternoon sun; Table 1 pools all positions. Mean daily nighttime minimum temperature inside the growing medium was 13.0 ± 0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). These are pooled summaries of repeated readings in the same trays. One probe in the center of each tray measured temperature within the medium.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Corvallis comparison of summertime daytime maximum and nighttime minimum temperatures inside unplanted green-roof media.

- Verify both Table 1 rows, their units, standard errors and statistical tests against the original EPA tray-level data.
- Retain the three-tub experimental unit, three nested trays per tub, contiguous layout, unplanted medium and one-roof scope.
- Preserve both previous graphs and every existing curation event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Native identity and source attestation | supports | The native GOLD garden/green roof soil is a growing material. The Corvallis study tested that material directly in outdoor roof modules without growing plants. Its observations apply to the three prepared extensive green-roof media under the reported exposures. |
| E2 | https://doi.org/10.1016/j.jenvman.2020.111882; Bollman et al. (2021), Methods and Figures 1–2. The linked EPA workbook documents the tub and tray groups. | supports | Bollman et al. compared white reflective acrylic covers with open tubs on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September 15, 2016. Three tubs per exposure each held three unplanted trays of extensive green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice formulation was placed in each tub. The three open tubs and three covered tubs occupied successive parts of one west-to-east row. |
| E3 | https://doi.org/10.1016/j.jenvman.2020.111882; Table 1, Day Maximum, and Figure 3; EPA workbook, SAS Input and Results F5:F22. | supports | Across 35 days the mean daily daytime maximum temperature inside the growing medium was 35.1 ± 0.34 °C in exposed trays and 29.5 ± 0.91 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). The nine tray summaries per exposure came from three tubs. West-facing shaded tray positions received some afternoon sun; Table 1 pools all positions. |
| E4 | https://doi.org/10.1016/j.jenvman.2020.111882; Table 1, Night Minimum, and Figure 3; EPA workbook, SAS Input and Results H5:H22. | supports | Mean daily nighttime minimum temperature inside the growing medium was 13.0 ± 0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1, mean ± SE, reported P = 0.0005). These are pooled summaries of repeated readings in the same trays. One probe in the center of each tray measured temperature within the medium. |
| E5 | https://doi.org/10.23719/1520657; EPA original experimental data. SAS Input and Results A5:A22, F5:F22 and H5:H22. Shading groups: NS and S. | supports | Tray-level mean daily extrema in the original workbook independently reproduce the four published means and their standard errors. |

## Limits And Additional Notes

- All six tubs shared one rooftop and exposure varied with the location of the tubs along a single row. Three tubs per exposure carried three nested trays each. Media positions were balanced across tubs. The authors give no randomized assignment of shade structures.
- Temperature probes were inserted at an angle in each tray. Day and night were defined by the measured light level over exposed material. The probes supplied 15-minute averages of one-minute readings. Table 1 gives means and SE of the nine tray summaries per exposure.
- The east and middle positions under shade had lower daytime maxima than the west position. The authors pooled those positions for Table 1. They found smaller daytime differences on cloudy days.
- The experiment used unplanted growing media during one rain-free summer interval. It establishes a contrast in medium temperature. Indoor building energy use, thermal flux, evapotranspiration and plant responses were outside the measured endpoints.
- The earlier Kontich review concerns rooftop wetting. The Metzler graph concerns whole-soil inoculation. These studies and their original review dispositions are retained as recorded. The Corvallis study independently measures thermal extremes under overhead covers.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T231334Z-corvallis-green-roof-shade
kind: record
repository: CultureBotAI/HabitatMech
title: Daytime and nighttime temperature extremes in shaded and exposed green-roof
  media at Corvallis
started_at: '2026-12-16T23:12:25.552679Z'
finished_at: '2026-12-16T23:13:34.103476Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original experimental layout and temperature table,
    independently recomputed both means and their errors from the EPA data, and checked
    a second reading of the paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During a 35-day rooftop experiment in Corvallis, the green-roof growing media
  beneath reflective covers had lower mean daytime maxima and higher mean nighttime
  minima than the exposed media. Both measurements came from probes in unplanted trays
  on one roof.
source:
  git_revision: 9a69aebd2124d2c0ab7771746bebf567b5cab882
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: e24cf33b4ebe97836a83360e6dd60080d8e90c7279421f504758a6e221cf2829
    role: target
  - path: reviews/structured/20261210T205406Z-green-roof-soil-inoculation-and-owner-audit/review.yaml
    sha256: 8dab1a910be7dd3f3650d37c0e9879df37f918283ebdd6ba6777976dd383fdc5
    role: context
  - path: reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml
    sha256: 15e7ea78e6e45f3f461bfa57deceba1bff8795aedfe0e9c37221789ef149eacd
    role: context
  - path: reviews/structured/20261212T125641Z-green-roof-current-applied-followup/review.yaml
    sha256: d94f692b4b07745b3fef4ee259473ef2583ae2ae07f977cfca0a6685a451c1af
    role: context
  - path: reviews/structured/20261215T193412Z-kontich-green-roof-soil-water/review.yaml
    sha256: b2b3dd5f2688b45acf122527e12641f4fc5f91b1972e582820bc47340832a69a
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  label: green roof soil
  path: data/habitats/terrestrial/green_roof.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
scope:
  description: The native GOLD garden/green roof soil is a growing material. The Corvallis
    study tested that material directly in outdoor roof modules without growing plants.
    Its observations apply to the three prepared extensive green-roof media under
    the reported exposures.
  selection: The native GOLD garden/green roof soil is a growing material. The Corvallis
    study tested that material directly in outdoor roof modules without growing plants.
    Its observations apply to the three prepared extensive green-roof media under
    the reported exposures.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Native identity and source attestation
  summary: The native GOLD garden/green roof soil is a growing material. The Corvallis
    study tested that material directly in outdoor roof modules without growing plants.
    Its observations apply to the three prepared extensive green-roof media under
    the reported exposures.
  snapshot_sha256: e24cf33b4ebe97836a83360e6dd60080d8e90c7279421f504758a6e221cf2829
  accessed_at: '2026-12-16T23:13:34.103476Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2020.111882
  locator: Bollman et al. (2021), Methods and Figures 1–2. The linked EPA workbook
    documents the tub and tray groups.
  summary: Bollman et al. compared white reflective acrylic covers with open tubs
    on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September
    15, 2016. Three tubs per exposure each held three unplanted trays of extensive
    green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice
    formulation was placed in each tub. The three open tubs and three covered tubs
    occupied successive parts of one west-to-east row.
  snapshot_sha256: bc384ffc9bd13e71ca0a716bcdb8c32c997a8954ee706e9a800569bd04ab502c
  accessed_at: '2026-12-16T23:13:34.103476Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2020.111882
  locator: Table 1, Day Maximum, and Figure 3; EPA workbook, SAS Input and Results
    F5:F22.
  summary: Across 35 days the mean daily daytime maximum temperature inside the growing
    medium was 35.1 ± 0.34 °C in exposed trays and 29.5 ± 0.91 °C beneath the covers
    (Table 1, mean ± SE, reported P = 0.0005). The nine tray summaries per exposure
    came from three tubs. West-facing shaded tray positions received some afternoon
    sun; Table 1 pools all positions.
  snapshot_sha256: bc384ffc9bd13e71ca0a716bcdb8c32c997a8954ee706e9a800569bd04ab502c
  accessed_at: '2026-12-16T23:13:34.103476Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2020.111882
  locator: Table 1, Night Minimum, and Figure 3; EPA workbook, SAS Input and Results
    H5:H22.
  summary: Mean daily nighttime minimum temperature inside the growing medium was
    13.0 ± 0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1,
    mean ± SE, reported P = 0.0005). These are pooled summaries of repeated readings
    in the same trays. One probe in the center of each tray measured temperature within
    the medium.
  snapshot_sha256: bc384ffc9bd13e71ca0a716bcdb8c32c997a8954ee706e9a800569bd04ab502c
  accessed_at: '2026-12-16T23:13:34.103476Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.23719/1520657
  locator: 'EPA original experimental data. SAS Input and Results A5:A22, F5:F22 and
    H5:H22. Shading groups: NS and S.'
  summary: Tray-level mean daily extrema in the original workbook independently reproduce
    the four published means and their standard errors.
  snapshot_sha256: bc384ffc9bd13e71ca0a716bcdb8c32c997a8954ee706e9a800569bd04ab502c
  accessed_at: '2026-12-16T23:13:34.103476Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/corvallis-green-roof-shade/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/corvallis-green-roof-shade/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/corvallis-green-roof-shade/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Daytime and nighttime temperature extremes under rooftop shade
  outcome: supported
  summary: Bollman et al. compared white reflective acrylic covers with open tubs
    on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September
    15, 2016. Three tubs per exposure each held three unplanted trays of extensive
    green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice
    formulation was placed in each tub. The three open tubs and three covered tubs
    occupied successive parts of one west-to-east row. Across 35 days the mean daily
    daytime maximum temperature inside the growing medium was 35.1 ± 0.34 °C in exposed
    trays and 29.5 ± 0.91 °C beneath the covers (Table 1, mean ± SE, reported P =
    0.0005). The nine tray summaries per exposure came from three tubs. West-facing
    shaded tray positions received some afternoon sun; Table 1 pools all positions.
    Mean daily nighttime minimum temperature inside the growing medium was 13.0 ±
    0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1, mean
    ± SE, reported P = 0.0005). These are pooled summaries of repeated readings in
    the same trays. One probe in the center of each tray measured temperature within
    the medium.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: corvallis-green-roof-shade
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The green-roof growing-medium record has a direct thermal comparison under
    reflective shading
  description: Bollman et al. compared white reflective acrylic covers with open tubs
    on the roof of the US EPA laboratory in Corvallis, Oregon, from August 10 to September
    15, 2016. Three tubs per exposure each held three unplanted trays of extensive
    green-roof growing medium, approximately 9 cm deep. One tray of each peat/perlite/pumice
    formulation was placed in each tub. The three open tubs and three covered tubs
    occupied successive parts of one west-to-east row. Across 35 days the mean daily
    daytime maximum temperature inside the growing medium was 35.1 ± 0.34 °C in exposed
    trays and 29.5 ± 0.91 °C beneath the covers (Table 1, mean ± SE, reported P =
    0.0005). The nine tray summaries per exposure came from three tubs. West-facing
    shaded tray positions received some afternoon sun; Table 1 pools all positions.
    Mean daily nighttime minimum temperature inside the growing medium was 13.0 ±
    0.07 °C in exposed trays and 14.4 ± 0.12 °C beneath the covers (Table 1, mean
    ± SE, reported P = 0.0005). These are pooled summaries of repeated readings in
    the same trays. One probe in the center of each tray measured temperature within
    the medium.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Corvallis comparison of summertime daytime maximum and nighttime
    minimum temperatures inside unplanted green-roof media.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify both Table 1 rows, their units, standard errors and statistical tests against
    the original EPA tray-level data.
  - Retain the three-tub experimental unit, three nested trays per tub, contiguous
    layout, unplanted medium and one-roof scope.
  - Preserve both previous graphs and every existing curation event.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
limitations:
- All six tubs shared one rooftop and exposure varied with the location of the tubs
  along a single row. Three tubs per exposure carried three nested trays each. Media
  positions were balanced across tubs. The authors give no randomized assignment of
  shade structures.
- Temperature probes were inserted at an angle in each tray. Day and night were defined
  by the measured light level over exposed material. The probes supplied 15-minute
  averages of one-minute readings. Table 1 gives means and SE of the nine tray summaries
  per exposure.
- The east and middle positions under shade had lower daytime maxima than the west
  position. The authors pooled those positions for Table 1. They found smaller daytime
  differences on cloudy days.
- The experiment used unplanted growing media during one rain-free summer interval.
  It establishes a contrast in medium temperature. Indoor building energy use, thermal
  flux, evapotranspiration and plant responses were outside the measured endpoints.
- The earlier Kontich review concerns rooftop wetting. The Metzler graph concerns
  whole-soil inoculation. These studies and their original review dispositions are
  retained as recorded. The Corvallis study independently measures thermal extremes
  under overhead covers.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T193412Z-kontich-green-roof-soil-water
  relationship: The earlier Kontich review concerns rooftop wetting. The Metzler graph
    concerns whole-soil inoculation. These studies and their original review dispositions
    are retained as recorded. The Corvallis study independently measures thermal extremes
    under overhead covers.
```
