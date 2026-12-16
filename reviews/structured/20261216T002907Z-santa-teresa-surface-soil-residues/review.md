# Maize surface residue, water content and temperature in Brazilian surface soil

- Review: 20261216T002907Z-santa-teresa-surface-soil-residues
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:27:43.796160Z
- Finished UTC: 2026-12-16T00:29:07.306798Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Retaining maize residue on undisturbed field plots increased mean gravimetric soil water in the top 5 cm and lowered the mean weekly temperature reading at the surface.

## Scope And Provenance

The maize and unamended arms of a 19-week randomized complete-block experiment in plots without soil disturbance at Santa Teresa, Espírito Santo, Brazil.

Selection: The study sampled the upper 5 cm and measured temperature at the soil surface, directly matching the ENVO surface-soil class.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:02000059 | data/habitats/terrestrial/surface_soil.yaml | generated | surface soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:02000059 | The native validation passed. |
| overlay | passed | True | ENVO:02000059 | The native validation passed. |
| strict | passed | True | ENVO:02000059 | The native validation passed. |

## Scientific And Domain Assessments

### Effects of retaining maize residue on near-surface soil water and temperature

evidence: supported. Targets: ENVO:02000059.

Tables 2 and 3 report distinct means for maize and control in the undisturbed treatment, with four blocks. The water content is gravimetric and the temperature measurements began at noon each week.

## Findings

### F1: A replicated field trial measures physical changes in surface soil under maize mulch

minor / open / confirmed; issue key: santa-teresa-surface-soil-residues.

The existing Antarctic potential-rate assay can be complemented by a field treatment measuring upper-layer water and temperature.

## Recommended Actions And Acceptance Checks

### ACT1

Add the within-undisturbed-arm maize comparison while retaining the original Antarctic graph.

- Identify four blocks, the 19-week observation window, irrigation and the absence of a living crop.
- Report gravimetric water content for 0–5 cm and weekly surface temperature readings with their units.
- Compare maize residue against the unamended plots under the same tillage treatment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_soil.yaml; ENVO surface soil identity and existing substrate-amendment incubation | supports | The record covers the soil surface layer. |
| E2 | https://doi.org/10.1590/1983-21252021v34n416rc; Vieira et al. (2021), Materials and Methods, Table 2 (water content) and Table 3 (temperature) | supports | Within the plots without soil disturbance, the authors compared maize surface residue with an unamended control for both soil responses. |

## Limits And Additional Notes

- Soil temperature was sampled once per week starting at noon.
- The trial had no growing crop and supplies no crop yield or microbial response measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T002907Z-santa-teresa-surface-soil-residues
kind: record
repository: CultureBotAI/HabitatMech
title: Maize surface residue, water content and temperature in Brazilian surface soil
started_at: '2026-12-16T00:27:43.796160Z'
finished_at: '2026-12-16T00:29:07.306798Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the 2017 field design, sampling times, treatment groups
    and response units in the publisher's original Tables 2 and 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Retaining maize residue on undisturbed field plots increased mean gravimetric
  soil water in the top 5 cm and lowered the mean weekly temperature reading at the
  surface.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_soil.yaml
    sha256: d9ea86818d4abde234f13dfd623cc89efb7aa98db533a93ac7ddd29d647e9f8e
    role: target
targets:
- target_id: ENVO:02000059
  label: surface soil
  path: data/habitats/terrestrial/surface_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
scope:
  description: The maize and unamended arms of a 19-week randomized complete-block
    experiment in plots without soil disturbance at Santa Teresa, Espírito Santo,
    Brazil.
  selection: The study sampled the upper 5 cm and measured temperature at the soil
    surface, directly matching the ENVO surface-soil class.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:02000059
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_soil.yaml
  locator: ENVO surface soil identity and existing substrate-amendment incubation
  summary: The record covers the soil surface layer.
  snapshot_sha256: d9ea86818d4abde234f13dfd623cc89efb7aa98db533a93ac7ddd29d647e9f8e
  accessed_at: '2026-12-16T00:29:07.306798Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1590/1983-21252021v34n416rc
  locator: Vieira et al. (2021), Materials and Methods, Table 2 (water content) and
    Table 3 (temperature)
  summary: Within the plots without soil disturbance, the authors compared maize surface
    residue with an unamended control for both soil responses.
  snapshot_sha256: 10f87aefda1fcd2eedc5f139aa6024d1f12070adeaf64111f2ba8473db332606
  accessed_at: '2026-12-16T00:29:07.306798Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/santa-teresa-surface-soil-residues/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/santa-teresa-surface-soil-residues/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/santa-teresa-surface-soil-residues/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:02000059
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of retaining maize residue on near-surface soil water and temperature
  outcome: supported
  summary: Tables 2 and 3 report distinct means for maize and control in the undisturbed
    treatment, with four blocks. The water content is gravimetric and the temperature
    measurements began at noon each week.
  target_ids:
  - ENVO:02000059
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: santa-teresa-surface-soil-residues
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated field trial measures physical changes in surface soil under
    maize mulch
  description: The existing Antarctic potential-rate assay can be complemented by
    a field treatment measuring upper-layer water and temperature.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the within-undisturbed-arm maize comparison while retaining the
    original Antarctic graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify four blocks, the 19-week observation window, irrigation and the absence
    of a living crop.
  - Report gravimetric water content for 0–5 cm and weekly surface temperature readings
    with their units.
  - Compare maize residue against the unamended plots under the same tillage treatment.
  target_ids:
  - ENVO:02000059
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_soil.yaml
    role: Authoritative study graph
limitations:
- Soil temperature was sampled once per week starting at noon.
- The trial had no growing crop and supplies no crop yield or microbial response measurement.
related_reviews: []
```
