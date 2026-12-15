# Heating and lactic acid in air-exposed maize silage from three German farm silos

- Review: 20261215T201855Z-maize-silage-air-exposure
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T20:17:40.864311Z
- Finished UTC: 2026-12-15T20:18:55.957146Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Maize silage from three untreated bunker silos warmed to 2 °C above ambient sooner at 33 °C than at 23 °C. After seven days, the silage at the warmer temperature also contained less lactic acid per unit of dry matter.

## Scope And Provenance

Untreated whole-crop maize silage from three bunker silos at Frankenforst Research Farm, tested in air-exposed jars.

Selection: The experiment studied the fermented feed itself and distinguished it from the storage structure and the process of ensiling.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00003030 | data/habitats/other/silage.yaml | generated | silage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00003030 | The native validation passed. |
| overlay | passed | True | ENVO:00003030 | The native validation passed. |
| strict | passed | True | ENVO:00003030 | The native validation passed. |

## Scientific And Domain Assessments

### Effect of incubation temperature on silage heating and residual lactic acid

evidence: supported. Targets: ENVO:00003030.

Figure 1 gives the time at which the mean silage temperature exceeded ambient by 2 °C. Table 2 compares the final lactic acid content at the two incubation temperatures within the control farm. The independently sourced additive-treated silage is outside this comparison.

## Findings

### F1: The silage material record lacks a measured response to temperature after exposure to air

minor / open / confirmed; issue key: maize-silage-air-exposure.

Temperature records and independent chemical measurements provide a bounded comparison in already fermented forage.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two-temperature comparison for heating time and residual lactic acid in the untreated Frankenforst maize silage.

- Scope the example to control silage from the three bunker silos at one farm.
- Define the temperature difference relative to the chamber and report lactic acid per kilogram of dry matter.
- Preserve all PREGO strain entries and avoid assigning the response to any of them.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/silage.yaml; Native silage definition and PREGO attestation | supports | ENVO describes fermented, high-moisture forage, and PREGO supplies a source association with three taxa. |
| E2 | https://doi.org/10.1038/s41598-021-88082-1; Shan et al. (2021), Experimental materials, Figure 1 and Table 2 | supports | Control-farm replicates reached the temperature threshold earlier under warmer incubation and had less residual lactic acid at day seven. |

## Limits And Additional Notes

- Both groups were exposed to air. The experiment compared incubation temperatures within an air-exposed sample set.
- The untreated and additive-treated silages came from different farms. The graph uses one farm and makes no additive-effect estimate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T201855Z-maize-silage-air-exposure
kind: record
repository: CultureBotAI/HabitatMech
title: Heating and lactic acid in air-exposed maize silage from three German farm
  silos
started_at: '2026-12-15T20:17:40.864311Z'
finished_at: '2026-12-15T20:18:55.957146Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the farm and sampling design in Methods,
    the reference temperature in Figure 1 and the untreated columns and dry-matter
    units in Table 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Maize silage from three untreated bunker silos warmed to 2 °C above ambient
  sooner at 33 °C than at 23 °C. After seven days, the silage at the warmer temperature
  also contained less lactic acid per unit of dry matter.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/silage.yaml
    sha256: 457851c603955e8aef2ac579c745fd812f4f60102e55ab2b73c55add5e6227fa
    role: target
targets:
- target_id: ENVO:00003030
  label: silage
  path: data/habitats/other/silage.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silage.yaml
    role: Authoritative study graph
scope:
  description: Untreated whole-crop maize silage from three bunker silos at Frankenforst
    Research Farm, tested in air-exposed jars.
  selection: The experiment studied the fermented feed itself and distinguished it
    from the storage structure and the process of ensiling.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00003030
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/silage.yaml
  locator: Native silage definition and PREGO attestation
  summary: ENVO describes fermented, high-moisture forage, and PREGO supplies a source
    association with three taxa.
  snapshot_sha256: 457851c603955e8aef2ac579c745fd812f4f60102e55ab2b73c55add5e6227fa
  accessed_at: '2026-12-15T20:18:55.957146Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-021-88082-1
  locator: Shan et al. (2021), Experimental materials, Figure 1 and Table 2
  summary: Control-farm replicates reached the temperature threshold earlier under
    warmer incubation and had less residual lactic acid at day seven.
  snapshot_sha256: b3caf6e206ccbb2a3b4d679e31c58b01a412a7114716b1984bbe5a5c1aeaf7a2
  accessed_at: '2026-12-15T20:18:55.957146Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/silage.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00003030
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/maize-silage-air-exposure/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00003030
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/maize-silage-air-exposure/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/maize-silage-air-exposure/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00003030
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effect of incubation temperature on silage heating and residual lactic acid
  outcome: supported
  summary: Figure 1 gives the time at which the mean silage temperature exceeded ambient
    by 2 °C. Table 2 compares the final lactic acid content at the two incubation
    temperatures within the control farm. The independently sourced additive-treated
    silage is outside this comparison.
  target_ids:
  - ENVO:00003030
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: maize-silage-air-exposure
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The silage material record lacks a measured response to temperature after
    exposure to air
  description: Temperature records and independent chemical measurements provide a
    bounded comparison in already fermented forage.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00003030
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silage.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two-temperature comparison for heating time and residual lactic
    acid in the untreated Frankenforst maize silage.
  finding_ids:
  - F1
  acceptance_checks:
  - Scope the example to control silage from the three bunker silos at one farm.
  - Define the temperature difference relative to the chamber and report lactic acid
    per kilogram of dry matter.
  - Preserve all PREGO strain entries and avoid assigning the response to any of them.
  target_ids:
  - ENVO:00003030
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silage.yaml
    role: Authoritative study graph
limitations:
- Both groups were exposed to air. The experiment compared incubation temperatures
  within an air-exposed sample set.
- The untreated and additive-treated silages came from different farms. The graph
  uses one farm and makes no additive-effect estimate.
related_reviews: []
```
