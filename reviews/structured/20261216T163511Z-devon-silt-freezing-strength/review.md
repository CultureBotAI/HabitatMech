# Temperature and deformation rate affect the tensile strength of Devon silt

- Review: 20261216T163511Z-devon-silt-freezing-strength
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T16:33:06.439111Z
- Finished UTC: 2026-12-16T16:35:11.285153Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In four-point bending tests on Devon silt, lower temperatures near freezing increased peak tensile strength. At −0.70 °C, increasing the deformation rate reduced peak strength.

## Scope And Provenance

Prepared specimens of consolidated Devon silt tested under near-freezing conditions, with a colder comparison used to define the limits of the deformation-rate response.

Selection: Devon silt has a reported particle-size composition of 75% silt and 25% clay. It represents the silt-dominated particulate material in this ENVO record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aaccda9657cf0e99b40c41105125fafb531b06b2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000016 | The native validation passed. |
| overlay | passed | True | ENVO:01000016 | The native validation passed. |
| strict | passed | True | ENVO:01000016 | The native validation passed. |

## Scientific And Domain Assessments

### Temperature and loading-rate dependence of tensile strength in silt

evidence: supported. Targets: ENVO:01000016.

The authors tested consolidated Devon silt consisting of 75% silt and 25% clay. They derived peak tensile strength from the load at failure in four-point bending tests on prepared beams. Across the near-freezing temperature series, peak tensile strength rose from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C. Measurements apply to the consolidated specimens at the stated test temperatures. At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head displacement rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found the direction of the rate response changed in a colder comparison at −5.45 °C.

## Findings

### F1: The bending tests distinguish temperature effects from rate effects at a fixed temperature

minor / open / confirmed; issue key: devon-silt-freezing-strength.

The authors tested consolidated Devon silt consisting of 75% silt and 25% clay. They derived peak tensile strength from the load at failure in four-point bending tests on prepared beams. Across the near-freezing temperature series, peak tensile strength rose from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C. Measurements apply to the consolidated specimens at the stated test temperatures. At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head displacement rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found the direction of the rate response changed in a colder comparison at −5.45 °C.

## Recommended Actions And Acceptance Checks

### ACT1

Add the separate near-freezing temperature and deformation-rate comparisons for Devon silt.

- Keep the measured endpoint as tensile strength.
- Bind the loading-rate response to the stated specimen temperature.
- Retain the source material’s 75% silt fraction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/silt.yaml; Native identity and source attestation | supports | Devon silt has a reported particle-size composition of 75% silt and 25% clay. It represents the silt-dominated particulate material in this ENVO record. |
| E2 | https://doi.org/10.7939/R3ZG6GG6M; Published version of the experiments, chapter 3, pp. 40–58. | supports | In four-point bending tests on Devon silt, lower temperatures near freezing increased peak tensile strength. At −0.70 °C, increasing the deformation rate reduced peak strength. |
| E3 | https://doi.org/10.7939/R3ZG6GG6M; Chapter 3, Soil properties and sample preparation, pp. 45–47. | supports | The authors tested consolidated Devon silt consisting of 75% silt and 25% clay. They derived peak tensile strength from the load at failure in four-point bending tests on prepared beams. |
| E4 | https://doi.org/10.7939/R3ZG6GG6M; Chapter 3, Figure 6 and conclusions, pp. 50 and 57. | supports | Across the near-freezing temperature series, peak tensile strength rose from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C. Measurements apply to the consolidated specimens at the stated test temperatures. |
| E5 | https://doi.org/10.7939/R3ZG6GG6M; Chapter 3, Table 1, Figures 7–8 and conclusions, pp. 51–53 and 58. | supports | At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head displacement rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found the direction of the rate response changed in a colder comparison at −5.45 °C. |
| E6 | https://doi.org/10.1016/j.coldregions.2011.05.002; Chapter 3 publication statement, journal volume 68, pp. 85–90. | supports | The author identifies this chapter as a version of the 2011 Cold Regions Science and Technology paper. It describes the same experiments. |

## Limits And Additional Notes

- The values describe laboratory specimens prepared from a slurry and consolidated. Field frost heave and microbial activity were outside these measurements.
- The deformation-rate effect depended on temperature, as shown by the colder comparison. The stated endpoint values come from the test at −0.70 °C.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T163511Z-devon-silt-freezing-strength
kind: record
repository: CultureBotAI/HabitatMech
title: Temperature and deformation rate affect the tensile strength of Devon silt
started_at: '2026-12-16T16:33:06.439111Z'
finished_at: '2026-12-16T16:35:11.285153Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original experimental chapter in the author’s University
    of Alberta thesis and checked its publication statement against the journal paper.
    Compared the results with the existing mechanical test on a different silt.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In four-point bending tests on Devon silt, lower temperatures near freezing
  increased peak tensile strength. At −0.70 °C, increasing the deformation rate reduced
  peak strength.
source:
  git_revision: aaccda9657cf0e99b40c41105125fafb531b06b2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/silt.yaml
    sha256: 14675fdda7f5dfb185dad8794c612886f71b3b7ef5c56fbd8cfe56a7439c1424
    role: target
  - path: reviews/structured/20261215T113820Z-silt-experimental-evidence-design/review.yaml
    sha256: cdac5a25d8a60fb8dd88421d34a7e9d7362906c21f4d501917a2148082ffd3aa
    role: context
targets:
- target_id: ENVO:01000016
  label: silt
  path: data/habitats/terrestrial/silt.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
scope:
  description: Prepared specimens of consolidated Devon silt tested under near-freezing
    conditions, with a colder comparison used to define the limits of the deformation-rate
    response.
  selection: Devon silt has a reported particle-size composition of 75% silt and 25%
    clay. It represents the silt-dominated particulate material in this ENVO record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000016
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/silt.yaml
  locator: Native identity and source attestation
  summary: Devon silt has a reported particle-size composition of 75% silt and 25%
    clay. It represents the silt-dominated particulate material in this ENVO record.
  snapshot_sha256: 14675fdda7f5dfb185dad8794c612886f71b3b7ef5c56fbd8cfe56a7439c1424
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.7939/R3ZG6GG6M
  locator: Published version of the experiments, chapter 3, pp. 40–58.
  summary: In four-point bending tests on Devon silt, lower temperatures near freezing
    increased peak tensile strength. At −0.70 °C, increasing the deformation rate
    reduced peak strength.
  snapshot_sha256: ff0cb3a2f6db8bce74a9f9ba59acc7d16195d59b83b0a49ddf02ebdb2f87225e
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7939/R3ZG6GG6M
  locator: Chapter 3, Soil properties and sample preparation, pp. 45–47.
  summary: The authors tested consolidated Devon silt consisting of 75% silt and 25%
    clay. They derived peak tensile strength from the load at failure in four-point
    bending tests on prepared beams.
  snapshot_sha256: ff0cb3a2f6db8bce74a9f9ba59acc7d16195d59b83b0a49ddf02ebdb2f87225e
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7939/R3ZG6GG6M
  locator: Chapter 3, Figure 6 and conclusions, pp. 50 and 57.
  summary: Across the near-freezing temperature series, peak tensile strength rose
    from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C. Measurements apply to the consolidated
    specimens at the stated test temperatures.
  snapshot_sha256: ff0cb3a2f6db8bce74a9f9ba59acc7d16195d59b83b0a49ddf02ebdb2f87225e
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.7939/R3ZG6GG6M
  locator: Chapter 3, Table 1, Figures 7–8 and conclusions, pp. 51–53 and 58.
  summary: At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head
    displacement rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found
    the direction of the rate response changed in a colder comparison at −5.45 °C.
  snapshot_sha256: ff0cb3a2f6db8bce74a9f9ba59acc7d16195d59b83b0a49ddf02ebdb2f87225e
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.coldregions.2011.05.002
  locator: Chapter 3 publication statement, journal volume 68, pp. 85–90.
  summary: The author identifies this chapter as a version of the 2011 Cold Regions
    Science and Technology paper. It describes the same experiments.
  snapshot_sha256: ff0cb3a2f6db8bce74a9f9ba59acc7d16195d59b83b0a49ddf02ebdb2f87225e
  accessed_at: '2026-12-16T16:35:11.285153Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/silt.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/devon-silt-freezing-strength/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/devon-silt-freezing-strength/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/devon-silt-freezing-strength/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000016
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Temperature and loading-rate dependence of tensile strength in silt
  outcome: supported
  summary: The authors tested consolidated Devon silt consisting of 75% silt and 25%
    clay. They derived peak tensile strength from the load at failure in four-point
    bending tests on prepared beams. Across the near-freezing temperature series,
    peak tensile strength rose from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C.
    Measurements apply to the consolidated specimens at the stated test temperatures.
    At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head displacement
    rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found the direction
    of the rate response changed in a colder comparison at −5.45 °C.
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: devon-silt-freezing-strength
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The bending tests distinguish temperature effects from rate effects at a
    fixed temperature
  description: The authors tested consolidated Devon silt consisting of 75% silt and
    25% clay. They derived peak tensile strength from the load at failure in four-point
    bending tests on prepared beams. Across the near-freezing temperature series,
    peak tensile strength rose from 686 kPa at −0.30 °C to 1,220 kPa at −1.40 °C.
    Measurements apply to the consolidated specimens at the stated test temperatures.
    At −0.70 °C, peak tensile strength fell from 900 kPa at a loading-head displacement
    rate of 0.08 mm/min to 484 kPa at 8.0 mm/min. The authors also found the direction
    of the rate response changed in a colder comparison at −5.45 °C.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the separate near-freezing temperature and deformation-rate comparisons
    for Devon silt.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the measured endpoint as tensile strength.
  - Bind the loading-rate response to the stated specimen temperature.
  - Retain the source material’s 75% silt fraction.
  target_ids:
  - ENVO:01000016
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Authoritative study graph
limitations:
- The values describe laboratory specimens prepared from a slurry and consolidated.
  Field frost heave and microbial activity were outside these measurements.
- The deformation-rate effect depended on temperature, as shown by the colder comparison.
  The stated endpoint values come from the test at −0.70 °C.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T113820Z-silt-experimental-evidence-design
  relationship: The existing review addressed the evidence type for a separate silt
    compressive-strength study. This experiment measures peak tensile strength in
    temperature-controlled bending tests.
```
