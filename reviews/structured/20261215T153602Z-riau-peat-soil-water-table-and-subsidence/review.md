# Water table depth and surface subsidence in Riau plantation peat soil

- Review: 20261215T153602Z-riau-peat-soil-water-table-and-subsidence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:33:17.647545Z
- Finished UTC: 2026-12-15T15:36:02.909153Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Riau Acacia study measured water levels and peat surface subsidence at the same 125 locations. Its fitted association can be represented separately from the existing methane studies.

## Scope And Provenance

Field measurements of water table depth and peat surface lowering on drained peat domes supporting Acacia plantations in Sumatra.

Selection: The study describes the sampled material, peat thickness and reference surface for subsidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005774 | data/habitats/terrestrial/peat_soil.yaml | generated | peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-peat_soil | passed | True | ENVO:00005774 | The original peat soil record passed closed-schema validation. |
| candidate-peat_soil | passed | True | ENVO:00005774 | The overlay with the new field study passed native validation. |
| projected-strict | passed | True | ENVO:00005774 | The generated candidate passed strict validation. |

## Scientific And Domain Assessments

### Water table sign, surface reference and population

evidence: supported. Targets: ENVO:00005774.

The relationship uses individual Acacia locations. A metre farther below the peat surface corresponds to a more negative position in the original equation and a greater fitted subsidence rate.

## Findings

### F1: Paired water level and peat subsidence observations are missing

minor / open / confirmed; issue key: peat-soil-riau-water-table-and-surface-subsidence.

The Riau study measured the lowering of a peat surface relative to the mineral substrate. The current record covers methane transformation and lacks this soil physical response.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field water level and subsidence relationship to the peat soil overlay.

- Check the fitted slope against the figure, units, uncertainty and Acacia sampling population.
- Regenerate the native peat soil record with all three graphs, verify the forced canary and validate its history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat_soil.yaml; Habitat definition, parentage, sources and causal graphs | supports | The record represents peat soil and already has two methane-related graphs. Its GOLD source places peat under terrestrial soil. |
| E2 | https://doi.org/10.5194/bg-9-1053-2012; Sections 2.1–2.3 and Table 1 | supports | Water table measurements and peat surface displacement were paired at 125 Acacia plantation locations in Riau. The poles were anchored in mineral substrate beneath the peat. |
| E3 | https://doi.org/10.5194/bg-9-1053-2012; Section 3.7 and Figure 5, upper panel | supports | Deeper average water levels were associated with faster peat surface lowering. The fitted change was 4.98 cm per year for each additional metre below the surface. Depth accounts for 21% of the between-location variation in the fit. |
| E4 | https://doi.org/10.5194/bg-9-1053-2012; Table 2 and discussion of oil palm sites | supports | Mean annual subsidence in Acacia plantations was 5.0 cm with a standard deviation of 2.2. The authors found no comparable water-table relationship at their oil palm sites. Total surface displacement was measured directly. Carbon loss estimates draw on additional assumptions. |
| E5 | reviews/structured/20261212T114305Z-peat-soil-current-applied-followup/review.yaml; Resolved scope and fragment-reference findings | supports | A previous review resolved the scope of the existing methane graphs and their protein references. |

## Limits And Additional Notes

- Observational differences between locations allow other influences on subsidence.
- The authors analysed the oil palm population separately and found no comparable water-table relationship there.
- The physical measurements integrate several processes. The graph makes no independent estimate of carbon emissions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T153602Z-riau-peat-soil-water-table-and-subsidence
kind: record
repository: CultureBotAI/HabitatMech
title: Water table depth and surface subsidence in Riau plantation peat soil
started_at: '2026-12-15T15:33:17.647545Z'
finished_at: '2026-12-15T15:36:02.909153Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the sign convention and sampling population
    in the regression against the rendered figure, the method and two original tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Riau Acacia study measured water levels and peat surface subsidence at
  the same 125 locations. Its fitted association can be represented separately from
  the existing methane studies.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/peat_soil.yaml
    sha256: ffc685ae8f2d682c5279a391bf0d25e6c1a1f65d3e48b42d4ac1acd5d8d67cb5
    role: target
  - path: reviews/structured/20261212T114305Z-peat-soil-current-applied-followup/review.yaml
    sha256: 214074a0e5d8b1897dffbfbb289697fa036707ec61b84ccba961833f2cd0d44b
    role: context
targets:
- target_id: ENVO:00005774
  label: peat soil
  kind: generated
  path: data/habitats/terrestrial/peat_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Peat soil causal graph overlay
scope:
  description: Field measurements of water table depth and peat surface lowering on
    drained peat domes supporting Acacia plantations in Sumatra.
  selection: The study describes the sampled material, peat thickness and reference
    surface for subsidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005774
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat_soil.yaml
  locator: Habitat definition, parentage, sources and causal graphs
  summary: The record represents peat soil and already has two methane-related graphs.
    Its GOLD source places peat under terrestrial soil.
  accessed_at: '2026-12-15T15:36:02.909153Z'
  support: supports
  snapshot_sha256: ffc685ae8f2d682c5279a391bf0d25e6c1a1f65d3e48b42d4ac1acd5d8d67cb5
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-1053-2012
  locator: Sections 2.1–2.3 and Table 1
  summary: Water table measurements and peat surface displacement were paired at 125
    Acacia plantation locations in Riau. The poles were anchored in mineral substrate
    beneath the peat.
  accessed_at: '2026-12-15T15:36:02.909153Z'
  support: supports
  snapshot_sha256: 1cb249aa13a51554e033edbc9fd781be4e2916935cda3a1f27535b5dad129efa
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-1053-2012
  locator: Section 3.7 and Figure 5, upper panel
  summary: Deeper average water levels were associated with faster peat surface lowering.
    The fitted change was 4.98 cm per year for each additional metre below the surface.
    Depth accounts for 21% of the between-location variation in the fit.
  accessed_at: '2026-12-15T15:36:02.909153Z'
  support: supports
  snapshot_sha256: 1cb249aa13a51554e033edbc9fd781be4e2916935cda3a1f27535b5dad129efa
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-9-1053-2012
  locator: Table 2 and discussion of oil palm sites
  summary: Mean annual subsidence in Acacia plantations was 5.0 cm with a standard
    deviation of 2.2. The authors found no comparable water-table relationship at
    their oil palm sites. Total surface displacement was measured directly. Carbon
    loss estimates draw on additional assumptions.
  accessed_at: '2026-12-15T15:36:02.909153Z'
  support: supports
  snapshot_sha256: 1cb249aa13a51554e033edbc9fd781be4e2916935cda3a1f27535b5dad129efa
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T114305Z-peat-soil-current-applied-followup/review.yaml
  locator: Resolved scope and fragment-reference findings
  summary: A previous review resolved the scope of the existing methane graphs and
    their protein references.
  accessed_at: '2026-12-15T15:36:02.909153Z'
  support: supports
  snapshot_sha256: 214074a0e5d8b1897dffbfbb289697fa036707ec61b84ccba961833f2cd0d44b
checks:
- check_id: C1
  name: baseline-peat_soil
  command: just validate data/habitats/terrestrial/peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The original peat soil record passed closed-schema validation.
- check_id: C2
  name: candidate-peat_soil
  command: just validate-causal .temp/riau-peat/peat_soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The overlay with the new field study passed native validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/riau-peat/peat_soil-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005774
  summary: The generated candidate passed strict validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water table sign, surface reference and population
  outcome: supported
  summary: The relationship uses individual Acacia locations. A metre farther below
    the peat surface corresponds to a more negative position in the original equation
    and a greater fitted subsidence rate.
  target_ids:
  - ENVO:00005774
  evidence_ids:
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: peat-soil-riau-water-table-and-surface-subsidence
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Paired water level and peat subsidence observations are missing
  description: The Riau study measured the lowering of a peat surface relative to
    the mineral substrate. The current record covers methane transformation and lacks
    this soil physical response.
  target_ids:
  - ENVO:00005774
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Peat soil causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Add the field water level and subsidence relationship to the peat soil
    overlay.
  target_ids:
  - ENVO:00005774
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_soil.yaml
    role: Peat soil causal graph overlay
  acceptance_checks:
  - Check the fitted slope against the figure, units, uncertainty and Acacia sampling
    population.
  - Regenerate the native peat soil record with all three graphs, verify the forced
    canary and validate its history.
limitations:
- Observational differences between locations allow other influences on subsidence.
- The authors analysed the oil palm population separately and found no comparable
  water-table relationship there.
- The physical measurements integrate several processes. The graph makes no independent
  estimate of carbon emissions.
```
