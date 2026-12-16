# Surface mulch and measured soil moisture at the Brooklyn Botanic Garden

- Review: 20261216T170708Z-brooklyn-botanic-garden-mulch
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:05:37.359479Z
- Finished UTC: 2026-12-16T17:07:08.442328Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Tomson’s outdoor Brooklyn Botanic Garden trial compared seven 2-inch surface mulches with bare soil. At a soil depth of 2 inches, relative soil moisture averaged above 30% under mulch and 14% in bare soil. The single-garden time series used an unspecified relative-moisture scale. Its independent plot count and allocation are unreported.

## Scope And Provenance

Surface cover and relative moisture measured 2 inches below the soil surface in the Brooklyn Botanic Garden display during one autumn.

Selection: The native ENVO garden is an enclosure for displaying selected plant or animal life. The Brooklyn Botanic Garden outdoor demonstration directly represents that setting. The study measures soil within the garden. The enclosure keeps its two historical PREGO taxon assertions and its earlier Wisley horticultural-model study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000011 | data/habitats/terrestrial/garden.yaml | generated | garden |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000011 | The native validation passed. |
| overlay | passed | True | ENVO:00000011 | The native validation passed. |
| strict | passed | True | ENVO:00000011 | The native validation passed. |

## Scientific And Domain Assessments

### Field comparison of surface cover and relative soil moisture within an actual garden

evidence: supported. Targets: ENVO:00000011.

At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial. The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil readings were taken 2 inches below the surface. Across the autumn trial, relative soil moisture averaged above 30% under the 2-inch mulches and 14% in bare soil at the same depth. The page 11 graph displays repeated measurements as one mulched series and one bare-soil series. The text gives approximate low and high bare-soil readings of 5% and 30%.

## Findings

### F1: Brooklyn Botanic Garden mulch and relative soil moisture have direct field evidence

minor / open / confirmed; issue key: brooklyn-botanic-garden-mulch.

At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial. The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil readings were taken 2 inches below the surface. Across the autumn trial, relative soil moisture averaged above 30% under the 2-inch mulches and 14% in bare soil at the same depth. The page 11 graph displays repeated measurements as one mulched series and one bare-soil series. The text gives approximate low and high bare-soil readings of 5% and 30%.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Brooklyn Botanic Garden surface-mulch comparison and soil moisture result, preserving the prior Wisley graph and PREGO attestation.

- Read the original figure and prose for soil depth, mulch thickness, comparator, average and moisture scale.
- Confirm the site is a botanical display garden, distinguish its autumn observations from independent field plots, and keep the earlier Wisley graph and native history intact.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden.yaml; Native identity and source attestation | supports | The native ENVO garden is an enclosure for displaying selected plant or animal life. The Brooklyn Botanic Garden outdoor demonstration directly represents that setting. The study measures soil within the garden. The enclosure keeps its two historical PREGO taxon assertions and its earlier Wisley horticultural-model study. |
| E2 | https://archive.org/download/plantsgardens2119unse/plantsgardens2119unse.pdf#page=237; Tomson, Plants &amp; Gardens 21(4), pp. 11–12. Field trial, list of seven mulches and photo of the display. | supports | At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial. The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil readings were taken 2 inches below the surface. |
| E3 | https://archive.org/download/plantsgardens2119unse/plantsgardens2119unse.pdf#page=237; Printed p. 12 left column, repeated soil-moisture measurements and reported averages. Graph on p. 11 shows one curve for mulch and one for bare soil. | supports | Across the autumn trial, relative soil moisture averaged above 30% under the 2-inch mulches and 14% in bare soil at the same depth. The page 11 graph displays repeated measurements as one mulched series and one bare-soil series. The text gives approximate low and high bare-soil readings of 5% and 30%. |

## Limits And Additional Notes

- The author labels the endpoint relative soil moisture in percent. The reference basis, measuring instrument and calibration are unspecified. These readings do not determine volumetric or gravimetric water content, plant-available water or evaporative flux.
- The study took place in one display garden. The report gives no per-material plot counts, assignment method, material-specific means, variation among plots, or inferential test. The seven materials are different surface covers. Successive dates follow the same field comparison.
- The first and last graph labels are September 16 and November 24. The text gives November 25 as the end date. The issue appeared in March 1966 and the trial year is unstated. The graph annotates natural rainfall; rainfall was not assigned.
- The native ENVO garden is an enclosure for displaying selected plant or animal life. The Brooklyn Botanic Garden outdoor demonstration directly represents that setting. The study measures soil within the garden. The enclosure keeps its two historical PREGO taxon assertions and its earlier Wisley horticultural-model study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T170708Z-brooklyn-botanic-garden-mulch
kind: record
repository: CultureBotAI/HabitatMech
title: Surface mulch and measured soil moisture at the Brooklyn Botanic Garden
started_at: '2026-12-16T17:05:37.359479Z'
finished_at: '2026-12-16T17:07:08.442328Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original volume and digitally rendered field-trial
    pages. Matched the relative scale, plot and text end dates, field setting and
    reported means against a separate reading of those pages.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Tomson’s outdoor Brooklyn Botanic Garden trial compared seven 2-inch surface
  mulches with bare soil. At a soil depth of 2 inches, relative soil moisture averaged
  above 30% under mulch and 14% in bare soil. The single-garden time series used an
  unspecified relative-moisture scale. Its independent plot count and allocation are
  unreported.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/garden.yaml
    sha256: 2fa33e7f648db3a3ebbeed79f4107fde2562ba4178694d53c88c788f50996702
    role: target
  - path: reviews/structured/20261211T204636Z-garden-environment-model-soil-responses/review.yaml
    sha256: 9ba2a20510f5b84d1b9d97292797282cfd5ed83634efa38f49615f47e658b77a
    role: context
targets:
- target_id: ENVO:00000011
  label: garden
  path: data/habitats/terrestrial/garden.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
scope:
  description: Surface cover and relative moisture measured 2 inches below the soil
    surface in the Brooklyn Botanic Garden display during one autumn.
  selection: The native ENVO garden is an enclosure for displaying selected plant
    or animal life. The Brooklyn Botanic Garden outdoor demonstration directly represents
    that setting. The study measures soil within the garden. The enclosure keeps its
    two historical PREGO taxon assertions and its earlier Wisley horticultural-model
    study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000011
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden.yaml
  locator: Native identity and source attestation
  summary: The native ENVO garden is an enclosure for displaying selected plant or
    animal life. The Brooklyn Botanic Garden outdoor demonstration directly represents
    that setting. The study measures soil within the garden. The enclosure keeps its
    two historical PREGO taxon assertions and its earlier Wisley horticultural-model
    study.
  snapshot_sha256: 2fa33e7f648db3a3ebbeed79f4107fde2562ba4178694d53c88c788f50996702
  accessed_at: '2026-12-16T17:07:08.442328Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://archive.org/download/plantsgardens2119unse/plantsgardens2119unse.pdf#page=237
  locator: Tomson, Plants & Gardens 21(4), pp. 11–12. Field trial, list of seven mulches
    and photo of the display.
  summary: 'At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath
    a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial.
    The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with
    sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil
    readings were taken 2 inches below the surface.'
  snapshot_sha256: c1761c19c35585ccef7d9d0258ccbf3d42bcb503b43fec4d9e42ff4bb987d162
  accessed_at: '2026-12-16T17:07:08.442328Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://archive.org/download/plantsgardens2119unse/plantsgardens2119unse.pdf#page=237
  locator: Printed p. 12 left column, repeated soil-moisture measurements and reported
    averages. Graph on p. 11 shows one curve for mulch and one for bare soil.
  summary: Across the autumn trial, relative soil moisture averaged above 30% under
    the 2-inch mulches and 14% in bare soil at the same depth. The page 11 graph displays
    repeated measurements as one mulched series and one bare-soil series. The text
    gives approximate low and high bare-soil readings of 5% and 30%.
  snapshot_sha256: f0ae08ded2d8dbc14fae815a3b4afd8da923b59c9011e6d44b8593f64e6245d7
  accessed_at: '2026-12-16T17:07:08.442328Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/garden.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/brooklyn-botanic-garden-mulch/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/brooklyn-botanic-garden-mulch/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/brooklyn-botanic-garden-mulch/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000011
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field comparison of surface cover and relative soil moisture within an actual
    garden
  outcome: supported
  summary: 'At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath
    a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial.
    The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with
    sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil
    readings were taken 2 inches below the surface. Across the autumn trial, relative
    soil moisture averaged above 30% under the 2-inch mulches and 14% in bare soil
    at the same depth. The page 11 graph displays repeated measurements as one mulched
    series and one bare-soil series. The text gives approximate low and high bare-soil
    readings of 5% and 30%.'
  target_ids:
  - ENVO:00000011
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: brooklyn-botanic-garden-mulch
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Brooklyn Botanic Garden mulch and relative soil moisture have direct field
    evidence
  description: 'At the Brooklyn Botanic Garden, Robert S. Tomson compared soil beneath
    a 2-inch surface layer of mulch with uncovered soil in an outdoor field trial.
    The report identifies seven covers: buckwheat hulls, cocoa-bean hulls mixed with
    sawdust, crushed stone, pine bark, pine needles, sawdust and wood chips. All soil
    readings were taken 2 inches below the surface. Across the autumn trial, relative
    soil moisture averaged above 30% under the 2-inch mulches and 14% in bare soil
    at the same depth. The page 11 graph displays repeated measurements as one mulched
    series and one bare-soil series. The text gives approximate low and high bare-soil
    readings of 5% and 30%.'
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00000011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Brooklyn Botanic Garden surface-mulch comparison and soil
    moisture result, preserving the prior Wisley graph and PREGO attestation.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the original figure and prose for soil depth, mulch thickness, comparator,
    average and moisture scale.
  - Confirm the site is a botanical display garden, distinguish its autumn observations
    from independent field plots, and keep the earlier Wisley graph and native history
    intact.
  target_ids:
  - ENVO:00000011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden.yaml
    role: Authoritative study graph
limitations:
- The author labels the endpoint relative soil moisture in percent. The reference
  basis, measuring instrument and calibration are unspecified. These readings do not
  determine volumetric or gravimetric water content, plant-available water or evaporative
  flux.
- The study took place in one display garden. The report gives no per-material plot
  counts, assignment method, material-specific means, variation among plots, or inferential
  test. The seven materials are different surface covers. Successive dates follow
  the same field comparison.
- The first and last graph labels are September 16 and November 24. The text gives
  November 25 as the end date. The issue appeared in March 1966 and the trial year
  is unstated. The graph annotates natural rainfall; rainfall was not assigned.
- The native ENVO garden is an enclosure for displaying selected plant or animal life.
  The Brooklyn Botanic Garden outdoor demonstration directly represents that setting.
  The study measures soil within the garden. The enclosure keeps its two historical
  PREGO taxon assertions and its earlier Wisley horticultural-model study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T204636Z-garden-environment-model-soil-responses
  relationship: Duddigan et al. measured soil properties after incorporating compost
    in garden-model plots at Wisley. Tomson compared surface covers and relative soil
    moisture in an actual Brooklyn Botanic Garden display. The garden-soil trials
    from South Africa and Mizoram involve other sites and treatments; the present
    review concerns the garden enclosure only.
```
