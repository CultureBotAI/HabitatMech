# Evaporation from saturated fine and coarse sand in Guanzhong field lysimeters

- Review: 20261216T162234Z-guanzhong-sand-lysimeters
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:21:26.931386Z
- Finished UTC: 2026-12-16T16:22:34.562182Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Guanzhong lysimeters lost more water from saturated fine sand than from coarse sand on the measured days in each season. A second set of columns at the same station reproduced the higher afternoon peak over fine sand during May–August 2019.

## Scope And Provenance

Outdoor fine- and coarse-sand columns at a single field station near Xi’an with evaporation measured under a water table maintained at the sand surface.

Selection: The native record represents particulate sand. Its BacDive close match, GOLD soil path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions respectively. The two homogeneous experimental fills have measured median diameters in the sand range and were exposed to ambient weather. The independent field example does not identify the source samples. The paper’s separate gravel arm lies outside the selected comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000017 | data/habitats/terrestrial/sand.yaml | generated | sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000017 | The native validation passed. |
| overlay | passed | True | ENVO:01000017 | The native validation passed. |
| strict | passed | True | ENVO:01000017 | The native validation passed. |

## Scientific And Domain Assessments

### Effect of the selected sand texture on measured evaporative loss under sustained saturation

evidence: supported. Targets: ENVO:01000017.

At the Chang’an University field station near Xi’an in the Guanzhong Basin, Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand. The columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained the water table at the bare sand surface. Supplementary Table S1 gives median particle diameters of 0.28 and 0.54 mm, respectively. From September 2018 through August 2019, water supplied to maintain saturation gave seasonal evaporation totals for fine and coarse sand of 275.2 and 262.4 mm in spring (76 measured days), 373.3 and 337.7 mm in summer (80), 172.2 and 167.4 mm in autumn (73), and 36.65 and 33.22 mm in winter (44). The four sums total 857.35 and 800.72 mm over the 273 measured days, a 7.1% excess for fine relative to coarse sand. Rain or frozen material prevented evaporation measurements. For May through August 2019, the authors compared the original set of lysimeters with a second set at the same station. Supplementary Figure B shows the mean daily cycle peaking in the afternoon at approximately 0.46 mm/h on fine sand and 0.42 mm/h on coarse sand in both sets. These rounded values describe the peaks of the time-averaged curves. Each set had one column of each texture.

## Findings

### F1: Guanzhong lysimeters provide a field comparison of evaporation over saturated sand

minor / open / confirmed; issue key: guanzhong-sand-lysimeters.

At the Chang’an University field station near Xi’an in the Guanzhong Basin, Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand. The columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained the water table at the bare sand surface. Supplementary Table S1 gives median particle diameters of 0.28 and 0.54 mm, respectively. From September 2018 through August 2019, water supplied to maintain saturation gave seasonal evaporation totals for fine and coarse sand of 275.2 and 262.4 mm in spring (76 measured days), 373.3 and 337.7 mm in summer (80), 172.2 and 167.4 mm in autumn (73), and 36.65 and 33.22 mm in winter (44). The four sums total 857.35 and 800.72 mm over the 273 measured days, a 7.1% excess for fine relative to coarse sand. Rain or frozen material prevented evaporation measurements. For May through August 2019, the authors compared the original set of lysimeters with a second set at the same station. Supplementary Figure B shows the mean daily cycle peaking in the afternoon at approximately 0.46 mm/h on fine sand and 0.42 mm/h on coarse sand in both sets. These rounded values describe the peaks of the time-averaged curves. Each set had one column of each texture.

## Recommended Actions And Acceptance Checks

### ACT1

Append the seasonal evaporative losses and repeated warm-season hourly comparison for saturated sand at Guanzhong.

- Check the measured sand medians and constant water-table setup in the original article and supplement.
- Compare the labelled seasonal observations and measured-day counts in Figure 2I.
- Verify the two sets and temporal scope in supplementary Figure B and preserve earlier graph and historical source support.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sand.yaml; Native identity and source attestation | supports | The native record represents particulate sand. Its BacDive close match, GOLD soil path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions respectively. The two homogeneous experimental fills have measured median diameters in the sand range and were exposed to ambient weather. The independent field example does not identify the source samples. The paper’s separate gravel arm lies outside the selected comparison. |
| E2 | https://doi.org/10.3390/agronomy15102381; Sections 2.1–2.2 and Figure 1, pp. 2–5: field site, column geometry, water supply and reservoir-level measurement. Supplementary Table S1 lists the two median diameters. | supports | At the Chang’an University field station near Xi’an in the Guanzhong Basin, Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand. The columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained the water table at the bare sand surface. Supplementary Table S1 gives median particle diameters of 0.28 and 0.54 mm, respectively. |
| E3 | https://doi.org/10.3390/agronomy15102381; Section 3.1 and Figure 2I, pp. 6–7: labels above the fine and coarse seasonal bars, including numbers of measured days. | supports | From September 2018 through August 2019, water supplied to maintain saturation gave seasonal evaporation totals for fine and coarse sand of 275.2 and 262.4 mm in spring (76 measured days), 373.3 and 337.7 mm in summer (80), 172.2 and 167.4 mm in autumn (73), and 36.65 and 33.22 mm in winter (44). The four sums total 857.35 and 800.72 mm over the 273 measured days, a 7.1% excess for fine relative to coarse sand. Rain or frozen material prevented evaporation measurements. |
| E4 | https://doi.org/10.3390/agronomy15102381; Supplementary section S1 and Figure B, p. 2: original and repeat columns, mean hourly cycles. Table S1 under Tables: particle-size medians. | supports | For May through August 2019, the authors compared the original set of lysimeters with a second set at the same station. Supplementary Figure B shows the mean daily cycle peaking in the afternoon at approximately 0.46 mm/h on fine sand and 0.42 mm/h on coarse sand in both sets. These rounded values describe the peaks of the time-averaged curves. Each set had one column of each texture. |

## Limits And Additional Notes

- The complete seasonal sequence used one column per texture in one field installation. The duplicate set covered only May–August 2019. Independent field sites, random allocation and a year-long second set are undocumented. Time points measure repeated variation within columns.
- The water-level instrument measured reservoir replenishment over bare sand under a continuously maintained surface water table. The sums cover observable days only and do not estimate annual evaporation from an undisturbed, variably moist sand deposit.
- The 2025 Figure 2 amounts reproduce its 7.1% contrast relative to coarse sand. The earlier overlapping 2022 report (DOI 10.1016/j.jhydrol.2022.128194) states 7.3%. These publications do not supply two independent experiments. The 2025 August percentage in section 3.1 also differs from the percent calculated from Table 2’s measured monthly totals, so that percentage is omitted.
- Grain-size distributions, albedo and thermal properties differed together. The experiment did not uniquely separate their individual effects. Model-predicted evaporation, the separate gravel treatment and inferential tests across repeated readings are outside the claims.
- The native record represents particulate sand. Its BacDive close match, GOLD soil path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions respectively. The two homogeneous experimental fills have measured median diameters in the sand range and were exposed to ambient weather. The independent field example does not identify the source samples. The paper’s separate gravel arm lies outside the selected comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T162234Z-guanzhong-sand-lysimeters
kind: record
repository: CultureBotAI/HabitatMech
title: Evaporation from saturated fine and coarse sand in Guanzhong field lysimeters
started_at: '2026-12-16T16:21:26.931386Z'
finished_at: '2026-12-16T16:22:34.562182Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original publisher PDF, its printed seasonal bar
    labels, the separate measured and modeled values in Table 2, and the supplementary
    methods, hourly curves and texture table.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Guanzhong lysimeters lost more water from saturated fine sand than from
  coarse sand on the measured days in each season. A second set of columns at the
  same station reproduced the higher afternoon peak over fine sand during May–August
  2019.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sand.yaml
    sha256: 5dd4227a299dd423c7bcaeeb81eb8e06ebf82cc577b9910107fa58fdb5dc304c
    role: target
  - path: reviews/structured/20261211T231856Z-sand-material-inoculation-contact-angle/review.yaml
    sha256: 770b9f50d1c9b7b4c26b2c0401e715fe2ba13ea583afbaa76da18c7e727b3a2b
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:01000017
  label: sand
  path: data/habitats/terrestrial/sand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
scope:
  description: Outdoor fine- and coarse-sand columns at a single field station near
    Xi’an with evaporation measured under a water table maintained at the sand surface.
  selection: The native record represents particulate sand. Its BacDive close match,
    GOLD soil path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions
    respectively. The two homogeneous experimental fills have measured median diameters
    in the sand range and were exposed to ambient weather. The independent field example
    does not identify the source samples. The paper’s separate gravel arm lies outside
    the selected comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000017
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sand.yaml
  locator: Native identity and source attestation
  summary: The native record represents particulate sand. Its BacDive close match,
    GOLD soil path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions
    respectively. The two homogeneous experimental fills have measured median diameters
    in the sand range and were exposed to ambient weather. The independent field example
    does not identify the source samples. The paper’s separate gravel arm lies outside
    the selected comparison.
  snapshot_sha256: 5dd4227a299dd423c7bcaeeb81eb8e06ebf82cc577b9910107fa58fdb5dc304c
  accessed_at: '2026-12-16T16:22:34.562182Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy15102381
  locator: 'Sections 2.1–2.2 and Figure 1, pp. 2–5: field site, column geometry, water
    supply and reservoir-level measurement. Supplementary Table S1 lists the two median
    diameters.'
  summary: At the Chang’an University field station near Xi’an in the Guanzhong Basin,
    Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand. The
    columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained
    the water table at the bare sand surface. Supplementary Table S1 gives median
    particle diameters of 0.28 and 0.54 mm, respectively.
  snapshot_sha256: 3f78c86e2e06cdf7d0d9bace583266fb0a591b78b1cea60a84744fb5bcff54ee
  accessed_at: '2026-12-16T16:22:34.562182Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy15102381
  locator: 'Section 3.1 and Figure 2I, pp. 6–7: labels above the fine and coarse seasonal
    bars, including numbers of measured days.'
  summary: From September 2018 through August 2019, water supplied to maintain saturation
    gave seasonal evaporation totals for fine and coarse sand of 275.2 and 262.4 mm
    in spring (76 measured days), 373.3 and 337.7 mm in summer (80), 172.2 and 167.4
    mm in autumn (73), and 36.65 and 33.22 mm in winter (44). The four sums total
    857.35 and 800.72 mm over the 273 measured days, a 7.1% excess for fine relative
    to coarse sand. Rain or frozen material prevented evaporation measurements.
  snapshot_sha256: bb1a57a13121d7c14d474f3c5a99bd1495c5c79c30eda1d3ef0a26785e45a050
  accessed_at: '2026-12-16T16:22:34.562182Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy15102381
  locator: 'Supplementary section S1 and Figure B, p. 2: original and repeat columns,
    mean hourly cycles. Table S1 under Tables: particle-size medians.'
  summary: For May through August 2019, the authors compared the original set of lysimeters
    with a second set at the same station. Supplementary Figure B shows the mean daily
    cycle peaking in the afternoon at approximately 0.46 mm/h on fine sand and 0.42
    mm/h on coarse sand in both sets. These rounded values describe the peaks of the
    time-averaged curves. Each set had one column of each texture.
  snapshot_sha256: 09e59fb8017757ba1d0c88813f12b92a92bffd171a48e1a45e6cf5a8653a9fe8
  accessed_at: '2026-12-16T16:22:34.562182Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sand.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/guanzhong-sand-lysimeters/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/guanzhong-sand-lysimeters/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/guanzhong-sand-lysimeters/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000017
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effect of the selected sand texture on measured evaporative loss under sustained
    saturation
  outcome: supported
  summary: At the Chang’an University field station near Xi’an in the Guanzhong Basin,
    Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand. The
    columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained
    the water table at the bare sand surface. Supplementary Table S1 gives median
    particle diameters of 0.28 and 0.54 mm, respectively. From September 2018 through
    August 2019, water supplied to maintain saturation gave seasonal evaporation totals
    for fine and coarse sand of 275.2 and 262.4 mm in spring (76 measured days), 373.3
    and 337.7 mm in summer (80), 172.2 and 167.4 mm in autumn (73), and 36.65 and
    33.22 mm in winter (44). The four sums total 857.35 and 800.72 mm over the 273
    measured days, a 7.1% excess for fine relative to coarse sand. Rain or frozen
    material prevented evaporation measurements. For May through August 2019, the
    authors compared the original set of lysimeters with a second set at the same
    station. Supplementary Figure B shows the mean daily cycle peaking in the afternoon
    at approximately 0.46 mm/h on fine sand and 0.42 mm/h on coarse sand in both sets.
    These rounded values describe the peaks of the time-averaged curves. Each set
    had one column of each texture.
  target_ids:
  - ENVO:01000017
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: guanzhong-sand-lysimeters
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Guanzhong lysimeters provide a field comparison of evaporation over saturated
    sand
  description: At the Chang’an University field station near Xi’an in the Guanzhong
    Basin, Li et al. filled outdoor lysimeters with homogeneous fine or coarse sand.
    The columns had 1 m² of exposed surface and a depth of 70 cm. A reservoir maintained
    the water table at the bare sand surface. Supplementary Table S1 gives median
    particle diameters of 0.28 and 0.54 mm, respectively. From September 2018 through
    August 2019, water supplied to maintain saturation gave seasonal evaporation totals
    for fine and coarse sand of 275.2 and 262.4 mm in spring (76 measured days), 373.3
    and 337.7 mm in summer (80), 172.2 and 167.4 mm in autumn (73), and 36.65 and
    33.22 mm in winter (44). The four sums total 857.35 and 800.72 mm over the 273
    measured days, a 7.1% excess for fine relative to coarse sand. Rain or frozen
    material prevented evaporation measurements. For May through August 2019, the
    authors compared the original set of lysimeters with a second set at the same
    station. Supplementary Figure B shows the mean daily cycle peaking in the afternoon
    at approximately 0.46 mm/h on fine sand and 0.42 mm/h on coarse sand in both sets.
    These rounded values describe the peaks of the time-averaged curves. Each set
    had one column of each texture.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the seasonal evaporative losses and repeated warm-season hourly
    comparison for saturated sand at Guanzhong.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the measured sand medians and constant water-table setup in the original
    article and supplement.
  - Compare the labelled seasonal observations and measured-day counts in Figure 2I.
  - Verify the two sets and temporal scope in supplementary Figure B and preserve
    earlier graph and historical source support.
  target_ids:
  - ENVO:01000017
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sand.yaml
    role: Authoritative study graph
limitations:
- The complete seasonal sequence used one column per texture in one field installation.
  The duplicate set covered only May–August 2019. Independent field sites, random
  allocation and a year-long second set are undocumented. Time points measure repeated
  variation within columns.
- The water-level instrument measured reservoir replenishment over bare sand under
  a continuously maintained surface water table. The sums cover observable days only
  and do not estimate annual evaporation from an undisturbed, variably moist sand
  deposit.
- The 2025 Figure 2 amounts reproduce its 7.1% contrast relative to coarse sand. The
  earlier overlapping 2022 report (DOI 10.1016/j.jhydrol.2022.128194) states 7.3%.
  These publications do not supply two independent experiments. The 2025 August percentage
  in section 3.1 also differs from the percent calculated from Table 2’s measured
  monthly totals, so that percentage is omitted.
- Grain-size distributions, albedo and thermal properties differed together. The experiment
  did not uniquely separate their individual effects. Model-predicted evaporation,
  the separate gravel treatment and inferential tests across repeated readings are
  outside the claims.
- The native record represents particulate sand. Its BacDive close match, GOLD soil
  path and PREGO term retain 607 strain, 299 organism and 31 taxon assertions respectively.
  The two homogeneous experimental fills have measured median diameters in the sand
  range and were exposed to ambient weather. The independent field example does not
  identify the source samples. The paper’s separate gravel arm lies outside the selected
  comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T231856Z-sand-material-inoculation-contact-angle
  relationship: The earlier assessment and its applied follow-up establish a contact-angle
    change on dried quartz sand following a laboratory treatment. The field lysimeters
    instead measured evaporative loss above fine and coarse sand kept saturated. The
    three frozen counts, their units and the older graph retain their original scope.
```
