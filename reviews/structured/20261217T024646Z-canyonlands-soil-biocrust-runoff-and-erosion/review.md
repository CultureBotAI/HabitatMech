# Runoff and sediment loss after disturbance of light and dark soil biocrusts near Canyonlands

- Review: 20261217T024646Z-canyonlands-soil-biocrust-runoff-and-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:44:56.352469Z
- Finished UTC: 2026-12-17T02:46:46.241370Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Disturbance reduced early runoff from light crusts. Trampling raised the measured 30-minute runoff and sediment export from dark crusts in a separate field experiment.

## Scope And Provenance

Light cyanobacterial and dark cyanobacterial–lichen soil biocrusts on loamy fine sand in southeastern Utah.

Selection: The researchers selected naturally crusted soil between plants. They measured runoff and collected eroded sediment from the treated biocrust surfaces.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 31c128e73e9382caba5a964c7955dc5aae5e559e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### Disturbance changes runoff and sediment export from desert soil biocrusts

evidence: supported. Targets: ENVO:01000910.

Near the Island-in-the-Sky District of Canyonlands National Park, investigators disturbed subplots in seven dark biocrust plots in October 2001 and eight light biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light crusts. After ten minutes, intact light biocrusts yielded 27% of the applied water as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact light crusts averaged 46% runoff, compared with 35% after scraping and 36% after scraping and trampling. In the separate dark-crust trial, trampled subplots produced 46% cumulative runoff over 30 minutes, compared with 37% in intact controls and 34% after scraping. The dark-crust treatments did not differ significantly at ten minutes. During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m² of dry sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE, P = 0.09). The paper used a 0.10 significance threshold. Total sediment loss did not differ significantly among treatments in the light-crust trial.

## Findings

### F1: The runoff response depended on biocrust type, treatment and elapsed rainfall

minor / open / confirmed; issue key: canyonlands-soil-biocrust-runoff-and-erosion.

Near the Island-in-the-Sky District of Canyonlands National Park, investigators disturbed subplots in seven dark biocrust plots in October 2001 and eight light biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light crusts. After ten minutes, intact light biocrusts yielded 27% of the applied water as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact light crusts averaged 46% runoff, compared with 35% after scraping and 36% after scraping and trampling. In the separate dark-crust trial, trampled subplots produced 46% cumulative runoff over 30 minutes, compared with 37% in intact controls and 34% after scraping. The dark-crust treatments did not differ significantly at ten minutes. During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m² of dry sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE, P = 0.09). The paper used a 0.10 significance threshold. Total sediment loss did not differ significantly among treatments in the light-crust trial.

## Recommended Actions And Acceptance Checks

### ACT1

Record the light- and dark-crust runoff comparisons and the dark-crust sediment result with their respective controls.

- Distinguish the dates, number of plots and rainfall intensities of the two trials.
- Separate ten-minute and thirty-minute cumulative runoff from dry sediment mass.
- Retain the uncertainty and statistical threshold for sediment loss.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Native identity and source attestation | supports | The researchers selected naturally crusted soil between plants. They measured runoff and collected eroded sediment from the treated biocrust surfaces. |
| E2 | https://doi.org/10.1002/ecs2.1691; Methods, Site description, Treatments and Rainfall simulation, pp. 3–5. | supports | Near the Island-in-the-Sky District of Canyonlands National Park, investigators disturbed subplots in seven dark biocrust plots in October 2001 and eight light biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light crusts. |
| E3 | https://doi.org/10.1002/ecs2.1691; Results, Volumetric runoff; Figures 2a and 3. | supports | After ten minutes, intact light biocrusts yielded 27% of the applied water as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact light crusts averaged 46% runoff, compared with 35% after scraping and 36% after scraping and trampling. |
| E4 | https://doi.org/10.1002/ecs2.1691; Results, Volumetric runoff; Figures 2b and 3. | supports | In the separate dark-crust trial, trampled subplots produced 46% cumulative runoff over 30 minutes, compared with 37% in intact controls and 34% after scraping. The dark-crust treatments did not differ significantly at ten minutes. |
| E5 | https://doi.org/10.1002/ecs2.1691; Results, Sediment loss; Figure 4 and Methods, Statistical analysis. | supports | During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m² of dry sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE, P = 0.09). The paper used a 0.10 significance threshold. Total sediment loss did not differ significantly among treatments in the light-crust trial. |

## Limits And Additional Notes

- The light- and dark-crust trials were conducted in different seasons and years. Comparisons within each trial have contemporaneous controls.
- Rainfall intensity was chosen to produce runoff on coarse soil. The results apply to those high-intensity plot experiments.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T024646Z-canyonlands-soil-biocrust-runoff-and-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Runoff and sediment loss after disturbance of light and dark soil biocrusts
  near Canyonlands
started_at: '2026-12-17T02:44:56.352469Z'
finished_at: '2026-12-17T02:46:46.241370Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the field design, treatment allocation, runoff denominator,
    uncertainty and decision threshold in Methods and Figures 2–4 of the original
    article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Disturbance reduced early runoff from light crusts. Trampling raised the
  measured 30-minute runoff and sediment export from dark crusts in a separate field
  experiment.
source:
  git_revision: 31c128e73e9382caba5a964c7955dc5aae5e559e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: 61f428ada72c135eac6fe7737e5094fcd023922e05bf047531d9e0f9658f4aa4
    role: target
  - path: reviews/structured/20261215T224705Z-colorado-soil-biocrust-trampling/review.yaml
    sha256: 51310c7b724efa0ec0f204d58415f51a9dfd134d5f1d0c571b8fad19ce869c80
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Light cyanobacterial and dark cyanobacterial–lichen soil biocrusts
    on loamy fine sand in southeastern Utah.
  selection: The researchers selected naturally crusted soil between plants. They
    measured runoff and collected eroded sediment from the treated biocrust surfaces.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Native identity and source attestation
  summary: The researchers selected naturally crusted soil between plants. They measured
    runoff and collected eroded sediment from the treated biocrust surfaces.
  snapshot_sha256: 61f428ada72c135eac6fe7737e5094fcd023922e05bf047531d9e0f9658f4aa4
  accessed_at: '2026-12-17T02:46:46.241370Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.1691
  locator: Methods, Site description, Treatments and Rainfall simulation, pp. 3–5.
  summary: Near the Island-in-the-Sky District of Canyonlands National Park, investigators
    disturbed subplots in seven dark biocrust plots in October 2001 and eight light
    biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated
    rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light
    crusts.
  snapshot_sha256: 4dfe2e4a45bbbd6cd6872ff8c20fc3082221f5ba0cd341e90ca23bb96b74e54d
  accessed_at: '2026-12-17T02:46:46.241370Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.1691
  locator: Results, Volumetric runoff; Figures 2a and 3.
  summary: After ten minutes, intact light biocrusts yielded 27% of the applied water
    as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact
    light crusts averaged 46% runoff, compared with 35% after scraping and 36% after
    scraping and trampling.
  snapshot_sha256: 4dfe2e4a45bbbd6cd6872ff8c20fc3082221f5ba0cd341e90ca23bb96b74e54d
  accessed_at: '2026-12-17T02:46:46.241370Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.1691
  locator: Results, Volumetric runoff; Figures 2b and 3.
  summary: In the separate dark-crust trial, trampled subplots produced 46% cumulative
    runoff over 30 minutes, compared with 37% in intact controls and 34% after scraping.
    The dark-crust treatments did not differ significantly at ten minutes.
  snapshot_sha256: 4dfe2e4a45bbbd6cd6872ff8c20fc3082221f5ba0cd341e90ca23bb96b74e54d
  accessed_at: '2026-12-17T02:46:46.241370Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/ecs2.1691
  locator: Results, Sediment loss; Figure 4 and Methods, Statistical analysis.
  summary: During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m² of dry
    sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE, P = 0.09).
    The paper used a 0.10 significance threshold. Total sediment loss did not differ
    significantly among treatments in the light-crust trial.
  snapshot_sha256: 4dfe2e4a45bbbd6cd6872ff8c20fc3082221f5ba0cd341e90ca23bb96b74e54d
  accessed_at: '2026-12-17T02:46:46.241370Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/canyonlands-soil-biocrust-runoff-and-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/canyonlands-soil-biocrust-runoff-and-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/canyonlands-soil-biocrust-runoff-and-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Disturbance changes runoff and sediment export from desert soil biocrusts
  outcome: supported
  summary: Near the Island-in-the-Sky District of Canyonlands National Park, investigators
    disturbed subplots in seven dark biocrust plots in October 2001 and eight light
    biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated
    rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light
    crusts. After ten minutes, intact light biocrusts yielded 27% of the applied water
    as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact
    light crusts averaged 46% runoff, compared with 35% after scraping and 36% after
    scraping and trampling. In the separate dark-crust trial, trampled subplots produced
    46% cumulative runoff over 30 minutes, compared with 37% in intact controls and
    34% after scraping. The dark-crust treatments did not differ significantly at
    ten minutes. During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m²
    of dry sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE,
    P = 0.09). The paper used a 0.10 significance threshold. Total sediment loss did
    not differ significantly among treatments in the light-crust trial.
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: canyonlands-soil-biocrust-runoff-and-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The runoff response depended on biocrust type, treatment and elapsed rainfall
  description: Near the Island-in-the-Sky District of Canyonlands National Park, investigators
    disturbed subplots in seven dark biocrust plots in October 2001 and eight light
    biocrust plots in June 2002. The Colorado Plateau plots had loamy fine sand. Simulated
    rain lasted 30 minutes, averaging 227 mm/h for dark crusts and 222 mm/h for light
    crusts. After ten minutes, intact light biocrusts yielded 27% of the applied water
    as runoff. The three disturbed treatments yielded 12–16%. After 30 minutes, intact
    light crusts averaged 46% runoff, compared with 35% after scraping and 36% after
    scraping and trampling. In the separate dark-crust trial, trampled subplots produced
    46% cumulative runoff over 30 minutes, compared with 37% in intact controls and
    34% after scraping. The dark-crust treatments did not differ significantly at
    ten minutes. During the dark-crust trial, trampled plots lost 1,555 ± 594 g/m²
    of dry sediment, compared with 398 ± 148 g/m² from intact controls (means ± SE,
    P = 0.09). The paper used a 0.10 significance threshold. Total sediment loss did
    not differ significantly among treatments in the light-crust trial.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the light- and dark-crust runoff comparisons and the dark-crust
    sediment result with their respective controls.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish the dates, number of plots and rainfall intensities of the two trials.
  - Separate ten-minute and thirty-minute cumulative runoff from dry sediment mass.
  - Retain the uncertainty and statistical threshold for sediment loss.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- The light- and dark-crust trials were conducted in different seasons and years.
  Comparisons within each trial have contemporaneous controls.
- Rainfall intensity was chosen to produce runoff on coarse soil. The results apply
  to those high-intensity plot experiments.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224705Z-colorado-soil-biocrust-trampling
  relationship: The previous trampling study examined biocrust biomass and composition.
    These field trials measured runoff and export of soil particles after a single
    disturbance.
```
