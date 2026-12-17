# Trace the Gigante mineral-soil carbon-content comparison to the corrected figure

- Review: 20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:07:02.893408Z
- Finished UTC: 2026-12-17T13:12:34.660935Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors replaced Figure 1b after correcting the carbon-content calculation to compare equal soil masses. The 17% surface concentration difference comes from Figure 1a. The revised content panel gives the comparison for the separate storage result.

## Scope And Provenance

One field evidence edge for the 15-year litter manipulation on the Gigante Peninsula.

Selection: The native record denotes tropical forest mineral soil. The authors explicitly identify the mineral soil in the incubation and describe their field cores and sites in the same Oxisol.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 603bd70cb8b21f170297cbc5e79c41792f8bf0d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6b897bb191 | data/habitats/terrestrial/mineral_soil.yaml | generated | tropical forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6b897bb191 | The native validation passed. |

## Scientific And Domain Assessments

### Evidence for equal-mass soil carbon content after long-term litter addition

evidence: supported. Targets: habitatmech:GOLD.6b897bb191.

The authors replaced Figure 1b after correcting the carbon-content calculation to compare equal soil masses. The 17% surface concentration difference comes from Figure 1a. The revised content panel gives the comparison for the separate storage result.

## Findings

### F1: The carbon-content comparison relies on a corrected figure

minor / open / confirmed; issue key: gigante-mineral-soil-corrected-carbon-figure.

The 2019 study reports the concentration and incubation results. Its 2020 correction supplies the recalculated carbon-content panel used for the equal-soil-mass comparison in the same graph edge.

## Recommended Actions And Acceptance Checks

### ACT1

Cite the 2020 author correction alongside the original study on the mineral-soil carbon comparison.

- Match the additional reference to the field comparison involving soil carbon content.
- Retain the study reference for the concentration observation and the other measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/mineral_soil.yaml; gigante_mineral_concentration_edge | supports | This edge reports concentrations and an equal-mass content comparison. |
| E2 | https://doi.org/10.1038/s41598-020-69595-7; Correction, revised Figure 1b and mass adjustment | supports | The authors replaced Figure 1b after correcting the carbon-content calculation to compare equal soil masses. The 17% surface concentration difference comes from Figure 1a. The revised content panel gives the comparison for the separate storage result. |
| E3 | https://doi.org/10.1038/s41598-019-54487-2; Field results and Figure 1a | supports | Figure 1 and the first results paragraph. After 15 years the addition plots contained about 17% more organic carbon per unit soil mass at 0–10 cm than controls. The 10–20 and 20–30 cm intervals showed no concentration difference. After correcting for bulk density, the authors detected no significant increase in organic carbon content at any of the three depth intervals. |

## Limits And Additional Notes

- The corrected Figure 3a concerns a different fractionation endpoint. Figure 2 of the original paper gives the incubation results.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T131234Z-gigante-mineral-soil-corrected-carbon-figure
kind: record
repository: CultureBotAI/HabitatMech
title: Trace the Gigante mineral-soil carbon-content comparison to the corrected figure
started_at: '2026-12-17T13:07:02.893408Z'
finished_at: '2026-12-17T13:12:34.660935Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the earlier review, original experiment and correction
    against the field concentration and content endpoints.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors replaced Figure 1b after correcting the carbon-content calculation
  to compare equal soil masses. The 17% surface concentration difference comes from
  Figure 1a. The revised content panel gives the comparison for the separate storage
  result.
source:
  git_revision: 603bd70cb8b21f170297cbc5e79c41792f8bf0d9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil.yaml
    sha256: 98ef244a37400eb78507062eb94fd567b26fb426a94363475c33fd8871ba0776
    role: target
  - path: reviews/structured/20261216T093852Z-gigante-tropical-mineral-soil/review.yaml
    sha256: a5d09ff8c6e57499aaeb86925a3bd493d471bac35ff99dfb9de36f673d594add
    role: context
targets:
- target_id: habitatmech:GOLD.6b897bb191
  label: tropical forest mineral soil
  path: data/habitats/terrestrial/mineral_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
scope:
  description: One field evidence edge for the 15-year litter manipulation on the
    Gigante Peninsula.
  selection: The native record denotes tropical forest mineral soil. The authors explicitly
    identify the mineral soil in the incubation and describe their field cores and
    sites in the same Oxisol.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6b897bb191
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/mineral_soil.yaml
  locator: gigante_mineral_concentration_edge
  summary: This edge reports concentrations and an equal-mass content comparison.
  snapshot_sha256: 264215f0dde13cf663e18568f9ee23c18f82a3824a107f4f8cc1fa56780d4dd8
  accessed_at: '2026-12-17T13:12:34.660935Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-69595-7
  locator: Correction, revised Figure 1b and mass adjustment
  summary: The authors replaced Figure 1b after correcting the carbon-content calculation
    to compare equal soil masses. The 17% surface concentration difference comes from
    Figure 1a. The revised content panel gives the comparison for the separate storage
    result.
  snapshot_sha256: 5d1a7bc1b6648d878baa46d3a15337636d641dbfe065674b9325579b78cae12e
  accessed_at: '2026-12-17T13:12:34.660935Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-54487-2
  locator: Field results and Figure 1a
  summary: Figure 1 and the first results paragraph. After 15 years the addition plots
    contained about 17% more organic carbon per unit soil mass at 0–10 cm than controls.
    The 10–20 and 20–30 cm intervals showed no concentration difference. After correcting
    for bulk density, the authors detected no significant increase in organic carbon
    content at any of the three depth intervals.
  snapshot_sha256: 41dd62a955f26542a9f25982380edfcd2f0fa1b59e55f9c96c7da5dedeab9658
  accessed_at: '2026-12-17T13:12:34.660935Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-mineral-soil-corrected-carbon-figure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-mineral-soil-corrected-carbon-figure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/gigante-mineral-soil-corrected-carbon-figure/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6b897bb191
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Evidence for equal-mass soil carbon content after long-term litter addition
  outcome: supported
  summary: The authors replaced Figure 1b after correcting the carbon-content calculation
    to compare equal soil masses. The 17% surface concentration difference comes from
    Figure 1a. The revised content panel gives the comparison for the separate storage
    result.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: gigante-mineral-soil-corrected-carbon-figure
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The carbon-content comparison relies on a corrected figure
  description: The 2019 study reports the concentration and incubation results. Its
    2020 correction supplies the recalculated carbon-content panel used for the equal-soil-mass
    comparison in the same graph edge.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Cite the 2020 author correction alongside the original study on the
    mineral-soil carbon comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the additional reference to the field comparison involving soil carbon content.
  - Retain the study reference for the concentration observation and the other measurements.
  target_ids:
  - habitatmech:GOLD.6b897bb191
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil.yaml
    role: Authoritative study graph
limitations:
- The corrected Figure 3a concerns a different fractionation endpoint. Figure 2 of
  the original paper gives the incubation results.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T093852Z-gigante-tropical-mineral-soil
  relationship: follows_up
```
