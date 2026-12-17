# Field measurement of terminus retreat and ice surface lowering at Scottbreen

- Review: 20261217T014529Z-scottbreen-glacier-snout-retreat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:43:05.203523Z
- Finished UTC: 2026-12-17T01:45:29.185858Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across the observed front, the ice margin retreated 3–9 m, averaging about 5 m over the survey interval. These distances describe variation along one glacier front. Retreat exposed a strip along the ice margin. Table A3 gives its mapped area as 4,851 m². Within that strip, 4,549 m² had detectable surface elevation change after thresholding, the area also quoted in the abstract. In the clear-ice terminus zone, 62,250 m² showed detectable lowering, averaging 0.86 ± 0.03 m on the lowering area. A further 731 m² showed detectable surface rise. Net thickness change across the full 63,469 m² mapped ice zone was −0.84 ± 0.02 m.

## Scope And Provenance

Kociuba, Gajek and Franczak surveyed Scottbreen, a valley glacier on Spitsbergen, from the same five fixed laser-scanning positions on 28 July and 18 August 2013. The two surveys cover one glacier over 21 days.

Selection: The reviewed owner denotes the lowest ice mass of a glacier. Its GOLD path ends in Glacier terminus with zero frozen study, organism and sample counters. The GOLD soil ancestor is a classification context. Issue 2485 already excluded it as a broader habitat. The independent Scottbreen field exemplar describes the terminus and the ground its retreat uncovered.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 967e15e16cee8326859f9e51d71fde9f1fa629f1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001529 | data/habitats/terrestrial/glacier_snout.yaml | generated | glacier snout |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001529 | The native validation passed. |
| overlay | passed | True | ENVO:01001529 | The native validation passed. |
| strict | passed | True | ENVO:01001529 | The native validation passed. |

## Scientific And Domain Assessments

### Repeated field mapping of the ice front and its newly exposed margin

evidence: supported. Targets: ENVO:01001529.

The authors compared elevation models on a 0.1-m grid, applied a 0.02-m minimum level of detection to each model, and propagated survey error when differencing them. The reported uncertainties describe the survey estimates. Scanning positions and grid cells sample the same terminus. Snow and ice ablation, ice motion and channel erosion can each affect the surface. The two surveys establish geometric change. They do not separate the influence of rain and air temperature or directly measure meltwater discharge. Sediment redistribution in the downstream forefield was assessed in a separate zone.

## Findings

### F1: The glacier snout record lacks a field measurement of terminus retreat and surface lowering

minor / open / confirmed; issue key: scottbreen-glacier-snout-retreat.

The existing graph describes a laboratory tracer response after medium addition to thawed material from John Evans Glacier. It supplies no measurement of Scottbreen’s field geometry. Kociuba, Gajek and Franczak surveyed Scottbreen, a valley glacier on Spitsbergen, from the same five fixed laser-scanning positions on 28 July and 18 August 2013. The two surveys cover one glacier over 21 days.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured summer ice-front retreat, newly exposed terrain and elevation differences for the Scottbreen terminus.

- Retain the John Evans Glacier tracer graph, its evidence design and the reviewed glacier-ice parent.
- Give the survey dates and independent glacier count, and distinguish raw mapped area from area of detectable change.
- Separate lowering on the affected ice area from net change in the entire zone, with survey error and weather attribution limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; GOLD 7972, glacier terminus source | supports | The reviewed owner denotes the lowest ice mass of a glacier. Its GOLD path ends in Glacier terminus with zero frozen study, organism and sample counters. The GOLD soil ancestor is a classification context. Issue 2485 already excluded it as a broader habitat. The independent Scottbreen field exemplar describes the terminus and the ground its retreat uncovered. |
| E2 | reviews/structured/20261215T125839Z-glacier-snout-experimental-evidence-design/review.yaml; Review of previous laboratory tracer graph | supports | The existing graph describes a laboratory tracer response after medium addition to thawed material from John Evans Glacier. It supplies no measurement of Scottbreen’s field geometry. |
| E3 | https://doi.org/10.3390/resources10010002; Methods §§3.2–3.4, abstract, Figures 4–5 | supports | Kociuba, Gajek and Franczak surveyed Scottbreen, a valley glacier on Spitsbergen, from the same five fixed laser-scanning positions on 28 July and 18 August 2013. The two surveys cover one glacier over 21 days. Across the observed front, the ice margin retreated 3–9 m, averaging about 5 m over the survey interval. These distances describe variation along one glacier front. |
| E4 | https://doi.org/10.3390/resources10010002; Results §§4.3.1–4.3.2, Tables A2 and A3 | supports | In the clear-ice terminus zone, 62,250 m² showed detectable lowering, averaging 0.86 ± 0.03 m on the lowering area. A further 731 m² showed detectable surface rise. Net thickness change across the full 63,469 m² mapped ice zone was −0.84 ± 0.02 m. Retreat exposed a strip along the ice margin. Table A3 gives its mapped area as 4,851 m². Within that strip, 4,549 m² had detectable surface elevation change after thresholding, the area also quoted in the abstract. The authors compared elevation models on a 0.1-m grid, applied a 0.02-m minimum level of detection to each model, and propagated survey error when differencing them. The reported uncertainties describe the survey estimates. Scanning positions and grid cells sample the same terminus. |

## Limits And Additional Notes

- Snow and ice ablation, ice motion and channel erosion can each affect the surface. The two surveys establish geometric change. They do not separate the influence of rain and air temperature or directly measure meltwater discharge. Sediment redistribution in the downstream forefield was assessed in a separate zone.
- The authors compared elevation models on a 0.1-m grid, applied a 0.02-m minimum level of detection to each model, and propagated survey error when differencing them. The reported uncertainties describe the survey estimates. Scanning positions and grid cells sample the same terminus.
- The raw area and the above-threshold area differ. The paper quotes the latter as the exposed area in its abstract.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T014529Z-scottbreen-glacier-snout-retreat
kind: record
repository: CultureBotAI/HabitatMech
title: Field measurement of terminus retreat and ice surface lowering at Scottbreen
started_at: '2026-12-17T01:43:05.203523Z'
finished_at: '2026-12-17T01:45:29.185858Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader confirmed the 3–9 m front displacement
    and the distinction between mean lowering on the affected ice area and net thickness
    change. Table A3 resolves the raw newly uncovered footprint versus its thresholded
    area.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across the observed front, the ice margin retreated 3–9 m, averaging about
  5 m over the survey interval. These distances describe variation along one glacier
  front. Retreat exposed a strip along the ice margin. Table A3 gives its mapped area
  as 4,851 m². Within that strip, 4,549 m² had detectable surface elevation change
  after thresholding, the area also quoted in the abstract. In the clear-ice terminus
  zone, 62,250 m² showed detectable lowering, averaging 0.86 ± 0.03 m on the lowering
  area. A further 731 m² showed detectable surface rise. Net thickness change across
  the full 63,469 m² mapped ice zone was −0.84 ± 0.02 m.
source:
  git_revision: 967e15e16cee8326859f9e51d71fde9f1fa629f1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacier_snout.yaml
    sha256: b8860e65deb81ed58056cec4f2e880f21b5636fd97014b0f15efc94d44f7780a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261215T125839Z-glacier-snout-experimental-evidence-design/review.yaml
    sha256: 0358119c727561f4c9461f98e250a9e91eef4aa7cdb191336efa1cb78b0ae1d2
    role: context
targets:
- target_id: ENVO:01001529
  label: glacier snout
  path: data/habitats/terrestrial/glacier_snout.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative study graph
scope:
  description: Kociuba, Gajek and Franczak surveyed Scottbreen, a valley glacier on
    Spitsbergen, from the same five fixed laser-scanning positions on 28 July and
    18 August 2013. The two surveys cover one glacier over 21 days.
  selection: The reviewed owner denotes the lowest ice mass of a glacier. Its GOLD
    path ends in Glacier terminus with zero frozen study, organism and sample counters.
    The GOLD soil ancestor is a classification context. Issue 2485 already excluded
    it as a broader habitat. The independent Scottbreen field exemplar describes the
    terminus and the ground its retreat uncovered.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001529
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: GOLD 7972, glacier terminus source
  summary: The reviewed owner denotes the lowest ice mass of a glacier. Its GOLD path
    ends in Glacier terminus with zero frozen study, organism and sample counters.
    The GOLD soil ancestor is a classification context. Issue 2485 already excluded
    it as a broader habitat. The independent Scottbreen field exemplar describes the
    terminus and the ground its retreat uncovered.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-17T01:45:29.185858Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261215T125839Z-glacier-snout-experimental-evidence-design/review.yaml
  locator: Review of previous laboratory tracer graph
  summary: The existing graph describes a laboratory tracer response after medium
    addition to thawed material from John Evans Glacier. It supplies no measurement
    of Scottbreen’s field geometry.
  snapshot_sha256: 0358119c727561f4c9461f98e250a9e91eef4aa7cdb191336efa1cb78b0ae1d2
  accessed_at: '2026-12-17T01:45:29.185858Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/resources10010002
  locator: Methods §§3.2–3.4, abstract, Figures 4–5
  summary: Kociuba, Gajek and Franczak surveyed Scottbreen, a valley glacier on Spitsbergen,
    from the same five fixed laser-scanning positions on 28 July and 18 August 2013.
    The two surveys cover one glacier over 21 days. Across the observed front, the
    ice margin retreated 3–9 m, averaging about 5 m over the survey interval. These
    distances describe variation along one glacier front.
  snapshot_sha256: 95c29d2fd8a93f9f9f9012a2bb8eb90b660949f9412014c06792abede9ac36c8
  accessed_at: '2026-12-17T01:45:29.185858Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/resources10010002
  locator: Results §§4.3.1–4.3.2, Tables A2 and A3
  summary: In the clear-ice terminus zone, 62,250 m² showed detectable lowering, averaging
    0.86 ± 0.03 m on the lowering area. A further 731 m² showed detectable surface
    rise. Net thickness change across the full 63,469 m² mapped ice zone was −0.84
    ± 0.02 m. Retreat exposed a strip along the ice margin. Table A3 gives its mapped
    area as 4,851 m². Within that strip, 4,549 m² had detectable surface elevation
    change after thresholding, the area also quoted in the abstract. The authors compared
    elevation models on a 0.1-m grid, applied a 0.02-m minimum level of detection
    to each model, and propagated survey error when differencing them. The reported
    uncertainties describe the survey estimates. Scanning positions and grid cells
    sample the same terminus.
  snapshot_sha256: 95c29d2fd8a93f9f9f9012a2bb8eb90b660949f9412014c06792abede9ac36c8
  accessed_at: '2026-12-17T01:45:29.185858Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacier_snout.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/scottbreen-glacier-snout-retreat/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/scottbreen-glacier-snout-retreat/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/scottbreen-glacier-snout-retreat/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001529
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Repeated field mapping of the ice front and its newly exposed margin
  outcome: supported
  summary: The authors compared elevation models on a 0.1-m grid, applied a 0.02-m
    minimum level of detection to each model, and propagated survey error when differencing
    them. The reported uncertainties describe the survey estimates. Scanning positions
    and grid cells sample the same terminus. Snow and ice ablation, ice motion and
    channel erosion can each affect the surface. The two surveys establish geometric
    change. They do not separate the influence of rain and air temperature or directly
    measure meltwater discharge. Sediment redistribution in the downstream forefield
    was assessed in a separate zone.
  target_ids:
  - ENVO:01001529
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: scottbreen-glacier-snout-retreat
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The glacier snout record lacks a field measurement of terminus retreat and
    surface lowering
  description: The existing graph describes a laboratory tracer response after medium
    addition to thawed material from John Evans Glacier. It supplies no measurement
    of Scottbreen’s field geometry. Kociuba, Gajek and Franczak surveyed Scottbreen,
    a valley glacier on Spitsbergen, from the same five fixed laser-scanning positions
    on 28 July and 18 August 2013. The two surveys cover one glacier over 21 days.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:01001529
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured summer ice-front retreat, newly exposed terrain and elevation
    differences for the Scottbreen terminus.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the John Evans Glacier tracer graph, its evidence design and the reviewed
    glacier-ice parent.
  - Give the survey dates and independent glacier count, and distinguish raw mapped
    area from area of detectable change.
  - Separate lowering on the affected ice area from net change in the entire zone,
    with survey error and weather attribution limits.
  target_ids:
  - ENVO:01001529
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Authoritative study graph
limitations:
- Snow and ice ablation, ice motion and channel erosion can each affect the surface.
  The two surveys establish geometric change. They do not separate the influence of
  rain and air temperature or directly measure meltwater discharge. Sediment redistribution
  in the downstream forefield was assessed in a separate zone.
- The authors compared elevation models on a 0.1-m grid, applied a 0.02-m minimum
  level of detection to each model, and propagated survey error when differencing
  them. The reported uncertainties describe the survey estimates. Scanning positions
  and grid cells sample the same terminus.
- The raw area and the above-threshold area differ. The paper quotes the latter as
  the exposed area in its abstract.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T125839Z-glacier-snout-experimental-evidence-design
  relationship: follows_up
```
