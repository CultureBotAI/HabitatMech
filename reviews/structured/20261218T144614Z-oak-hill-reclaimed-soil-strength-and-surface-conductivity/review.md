# Review Oak Hill Mine soil strength and surface hydraulic conductivity

- Review: 20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:44:43.946449Z
- Finished UTC: 2026-12-18T14:46:14.316278Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Angel et al., Fig. 3B and Soil Physical Properties. In March 2016 mean vertical cone penetration resistance between planting rows was about 3,500 kPa in the no-tillage control and 2,220 kPa after cross-ripping plus disking (groups a and c at α = 0.10). The four-treatment comparison adjusted for water content had P = 0.0497. Soil water content between rows showed no detected treatment difference (P = 0.8962). Fig. 3 shows means ± SE. Angel et al., Soil Sampling and Tables 2–3. Surface saturated hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76 ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements per measurement plot were subsamples within the five randomized blocks.

## Scope And Provenance

One five-block field trial at Oak Hill Mine. The earlier bauxite-mine poultry-litter experiment and the eight-field Inden recultivation chronosequence retain their own designs and results.

Selection: The mine soil was a growth medium made from salvaged pre-mining surface material placed over graded lignite overburden. Four treatments were randomized within each of five blocks at one Texas surface mine. Plot-level experimental replication was five per arm. Pit, probe and infiltrometer observations were subsamples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 54cb7955b03292a497ac3351357bf83780413474.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.18caa9152c | data/habitats/terrestrial/reclaimed.yaml | generated | reclaimed surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |

## Scientific And Domain Assessments

### Soil strength and saturated hydraulic conductivity following mine-soil tillage

evidence: supported. Targets: habitatmech:GOLD.18caa9152c.

The mine soil was a growth medium made from salvaged pre-mining surface material placed over graded lignite overburden. Four treatments were randomized within each of five blocks at one Texas surface mine. Plot-level experimental replication was five per arm. Pit, probe and infiltrometer observations were subsamples. Angel et al., Fig. 3A and Table 2. In July 2016 horizontal cone penetration resistance averaged about 1,820 kPa in the no-tillage control and 1,510 kPa after cross-ripping plus disking, with different letters (a and c at α = 0.10). The four-treatment and depth effects each had P &lt; 0.0001 and the interaction had P = 0.9850. Readings were taken in 10-cm increments to 90 cm. March and July measurements used different probe orientations. Angel et al., Soil Sampling and Tables 2–3. Surface saturated hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76 ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements per measurement plot were subsamples within the five randomized blocks.

## Findings

### F1: The Oak Hill graph lacks the measured soil-strength response and the separate hydraulic contrast

minor / open / confirmed; issue key: oak-hill-reclaimed-soil-strength-and-surface-conductivity.

Angel et al., Fig. 3A and Table 2. In July 2016 horizontal cone penetration resistance averaged about 1,820 kPa in the no-tillage control and 1,510 kPa after cross-ripping plus disking, with different letters (a and c at α = 0.10). The four-treatment and depth effects each had P &lt; 0.0001 and the interaction had P = 0.9850. Readings were taken in 10-cm increments to 90 cm. March and July measurements used different probe orientations. Angel et al., Soil Sampling and Tables 2–3. Surface saturated hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76 ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements per measurement plot were subsamples within the five randomized blocks.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the original Oak Hill graph with March and July penetration resistance and the surface hydraulic conductivity comparison.

- Preserve the three earlier Oak Hill edges and the two other studies.
- Verify the month, probe orientation, and treatment means against Fig. 3.
- Verify the four-arm conductivity test and its surface-only measurement basis.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.18caa9152c; Three native graphs and the existing density and porosity comparisons. | supports | One five-block field trial at Oak Hill Mine. The earlier bauxite-mine poultry-litter experiment and the eight-field Inden recultivation chronosequence retain their own designs and results. |
| E2 | DOI:10.2136/sssaj2017.09.0329; Methods, Fig. 1 and Fig. 3A–B, Tables 2–3. | supports | The mine soil was a growth medium made from salvaged pre-mining surface material placed over graded lignite overburden. Four treatments were randomized within each of five blocks at one Texas surface mine. Plot-level experimental replication was five per arm. Pit, probe and infiltrometer observations were subsamples. Angel et al., Fig. 3B and Soil Physical Properties. In March 2016 mean vertical cone penetration resistance between planting rows was about 3,500 kPa in the no-tillage control and 2,220 kPa after cross-ripping plus disking (groups a and c at α = 0.10). The four-treatment comparison adjusted for water content had P = 0.0497. Soil water content between rows showed no detected treatment difference (P = 0.8962). Fig. 3 shows means ± SE. Angel et al., Fig. 3A and Table 2. In July 2016 horizontal cone penetration resistance averaged about 1,820 kPa in the no-tillage control and 1,510 kPa after cross-ripping plus disking, with different letters (a and c at α = 0.10). The four-treatment and depth effects each had P &lt; 0.0001 and the interaction had P = 0.9850. Readings were taken in 10-cm increments to 90 cm. March and July measurements used different probe orientations. |
| E3 | DOI:10.2136/sssaj2017.09.0329; Surface conductivity from the double-ring field measurements and Tables 2–3. | supports | Angel et al., Soil Sampling and Tables 2–3. Surface saturated hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76 ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements per measurement plot were subsamples within the five randomized blocks. |

## Limits And Additional Notes

- March vertical and July horizontal soil strength cannot be compared as one time series.
- The randomized treatments were applied to five plots per arm at one mine. Surface conductivity had no detected difference across treatments.
- Inden chronosequence membership does not identify an assigned reclamation treatment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T144614Z-oak-hill-reclaimed-soil-strength-and-surface-conductivity
kind: record
repository: CultureBotAI/HabitatMech
title: Review Oak Hill Mine soil strength and surface hydraulic conductivity
started_at: '2026-12-18T14:44:43.946449Z'
finished_at: '2026-12-18T14:46:14.316278Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original randomized field trial, its penetrometer figures
    and the surface infiltrometer results. Compared against both neighboring soil
    studies and the three current graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Angel et al., Fig. 3B and Soil Physical Properties. In March 2016 mean vertical
  cone penetration resistance between planting rows was about 3,500 kPa in the no-tillage
  control and 2,220 kPa after cross-ripping plus disking (groups a and c at α = 0.10).
  The four-treatment comparison adjusted for water content had P = 0.0497. Soil water
  content between rows showed no detected treatment difference (P = 0.8962). Fig.
  3 shows means ± SE. Angel et al., Soil Sampling and Tables 2–3. Surface saturated
  hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76 ±
  0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus
  disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements
  per measurement plot were subsamples within the five randomized blocks.
source:
  git_revision: 54cb7955b03292a497ac3351357bf83780413474
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/reclaimed.yaml
    sha256: 6cdc37347610c97b6dff1ef28ea6b7e3022d8545a913cb6ae6dcd94c27091c8c
    role: target
  - path: reviews/structured/20261216T011359Z-oak-hill-reclaimed-soil-tillage/review.yaml
    sha256: d8268563f58ae9f43f74b2eafaa876f33163a00752f171cec35a200f770c4cf8
    role: context
  - path: reviews/structured/20261217T033841Z-inden-reclaimed-mine-soil-mineral-carbon/review.yaml
    sha256: b7860e32d21b8f6ed3df27ffa9bbe28f5dd3ccf0f08957b1c01801c809cc2a9a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.18caa9152c
  label: reclaimed surface mine soil
  path: data/habitats/terrestrial/reclaimed.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
scope:
  description: One five-block field trial at Oak Hill Mine. The earlier bauxite-mine
    poultry-litter experiment and the eight-field Inden recultivation chronosequence
    retain their own designs and results.
  selection: The mine soil was a growth medium made from salvaged pre-mining surface
    material placed over graded lignite overburden. Four treatments were randomized
    within each of five blocks at one Texas surface mine. Plot-level experimental
    replication was five per arm. Pit, probe and infiltrometer observations were subsamples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.18caa9152c
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.18caa9152c
  locator: Three native graphs and the existing density and porosity comparisons.
  summary: One five-block field trial at Oak Hill Mine. The earlier bauxite-mine poultry-litter
    experiment and the eight-field Inden recultivation chronosequence retain their
    own designs and results.
  snapshot_sha256: 82487d9d4193d465977df9c8cb43a5474999f65dd9e91b47d8dc80325e9c04da
  accessed_at: '2026-12-18T14:46:14.316278Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.2136/sssaj2017.09.0329
  locator: Methods, Fig. 1 and Fig. 3A–B, Tables 2–3.
  summary: The mine soil was a growth medium made from salvaged pre-mining surface
    material placed over graded lignite overburden. Four treatments were randomized
    within each of five blocks at one Texas surface mine. Plot-level experimental
    replication was five per arm. Pit, probe and infiltrometer observations were subsamples.
    Angel et al., Fig. 3B and Soil Physical Properties. In March 2016 mean vertical
    cone penetration resistance between planting rows was about 3,500 kPa in the no-tillage
    control and 2,220 kPa after cross-ripping plus disking (groups a and c at α =
    0.10). The four-treatment comparison adjusted for water content had P = 0.0497.
    Soil water content between rows showed no detected treatment difference (P = 0.8962).
    Fig. 3 shows means ± SE. Angel et al., Fig. 3A and Table 2. In July 2016 horizontal
    cone penetration resistance averaged about 1,820 kPa in the no-tillage control
    and 1,510 kPa after cross-ripping plus disking, with different letters (a and
    c at α = 0.10). The four-treatment and depth effects each had P < 0.0001 and the
    interaction had P = 0.9850. Readings were taken in 10-cm increments to 90 cm.
    March and July measurements used different probe orientations.
  snapshot_sha256: 4e34ebc0774d60fe849aa394a0c2230edb1b7a88ab839a0a763cb52fc7dcfce9
  accessed_at: '2026-12-18T14:46:14.316278Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.2136/sssaj2017.09.0329
  locator: Surface conductivity from the double-ring field measurements and Tables
    2–3.
  summary: Angel et al., Soil Sampling and Tables 2–3. Surface saturated hydraulic
    conductivity measured with a double-ring infiltrometer averaged 1.76 ± 0.46 cm/h
    in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping plus disking
    (means ± SE). The four-treatment test gave P = 0.5569. Two surface placements
    per measurement plot were subsamples within the five randomized blocks.
  snapshot_sha256: f5523d446f249731eb7efac4fcc49db31baefb3f00e100148e37778fd0583844
  accessed_at: '2026-12-18T14:46:14.316278Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oak-hill-reclaimed-soil-strength-and-surface-conductivity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oak-hill-reclaimed-soil-strength-and-surface-conductivity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/oak-hill-reclaimed-soil-strength-and-surface-conductivity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil strength and saturated hydraulic conductivity following mine-soil tillage
  outcome: supported
  summary: The mine soil was a growth medium made from salvaged pre-mining surface
    material placed over graded lignite overburden. Four treatments were randomized
    within each of five blocks at one Texas surface mine. Plot-level experimental
    replication was five per arm. Pit, probe and infiltrometer observations were subsamples.
    Angel et al., Fig. 3A and Table 2. In July 2016 horizontal cone penetration resistance
    averaged about 1,820 kPa in the no-tillage control and 1,510 kPa after cross-ripping
    plus disking, with different letters (a and c at α = 0.10). The four-treatment
    and depth effects each had P < 0.0001 and the interaction had P = 0.9850. Readings
    were taken in 10-cm increments to 90 cm. March and July measurements used different
    probe orientations. Angel et al., Soil Sampling and Tables 2–3. Surface saturated
    hydraulic conductivity measured with a double-ring infiltrometer averaged 1.76
    ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after cross-ripping
    plus disking (means ± SE). The four-treatment test gave P = 0.5569. Two surface
    placements per measurement plot were subsamples within the five randomized blocks.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: oak-hill-reclaimed-soil-strength-and-surface-conductivity
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The Oak Hill graph lacks the measured soil-strength response and the separate
    hydraulic contrast
  description: Angel et al., Fig. 3A and Table 2. In July 2016 horizontal cone penetration
    resistance averaged about 1,820 kPa in the no-tillage control and 1,510 kPa after
    cross-ripping plus disking, with different letters (a and c at α = 0.10). The
    four-treatment and depth effects each had P < 0.0001 and the interaction had P
    = 0.9850. Readings were taken in 10-cm increments to 90 cm. March and July measurements
    used different probe orientations. Angel et al., Soil Sampling and Tables 2–3.
    Surface saturated hydraulic conductivity measured with a double-ring infiltrometer
    averaged 1.76 ± 0.46 cm/h in the no-tillage control and 2.34 ± 0.62 cm/h after
    cross-ripping plus disking (means ± SE). The four-treatment test gave P = 0.5569.
    Two surface placements per measurement plot were subsamples within the five randomized
    blocks.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the original Oak Hill graph with March and July penetration
    resistance and the surface hydraulic conductivity comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three earlier Oak Hill edges and the two other studies.
  - Verify the month, probe orientation, and treatment means against Fig. 3.
  - Verify the four-arm conductivity test and its surface-only measurement basis.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
limitations:
- March vertical and July horizontal soil strength cannot be compared as one time
  series.
- The randomized treatments were applied to five plots per arm at one mine. Surface
  conductivity had no detected difference across treatments.
- Inden chronosequence membership does not identify an assigned reclamation treatment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T011359Z-oak-hill-reclaimed-soil-tillage
  relationship: Extends the same randomized field study with physical soil endpoints.
```
