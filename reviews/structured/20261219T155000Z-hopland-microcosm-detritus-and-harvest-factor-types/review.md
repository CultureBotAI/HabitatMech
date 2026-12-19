# Experimental factors in the Hopland sidecar soil study

- Review: 20261219T155000Z-hopland-microcosm-detritus-and-harvest-factor-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:48:50.815935Z
- Finished UTC: 2026-12-19T15:50:00.376478Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The investigators assigned an aged oat-root detritus treatment and a control. They harvested independent sidecars at four scheduled ages of marked roots. Both variables describe the experimental design. The observed differences in moisture across harvests compare distinct microcosms.

## Scope And Provenance

Two design variables in the Hopland sidecar soil graph.

Selection: The source habitat is soil held in a microcosm. This audit covers the experiment on residual sidecar soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e64cc8ca99712b661dfd78396fd211728cb6be5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1d707114a | data/habitats/engineered/soil__5796ed83.yaml | generated | microcosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |

## Scientific And Domain Assessments

### Detritus amendment and independent destructive harvests

evidence: supported. Targets: habitatmech:GOLD.b1d707114a.

The investigators assigned an aged oat-root detritus treatment and a control. They harvested independent sidecars at four scheduled ages of marked roots. Both variables describe the experimental design. The observed differences in moisture across harvests compare distinct microcosms.

## Findings

### F1: The assigned amendment and harvest schedule have environmental exposure types

minor / open / confirmed; issue key: hopland-microcosm-detritus-and-harvest-factor-types.

The investigators assigned an aged oat-root detritus treatment and a control. They harvested independent sidecars at four scheduled ages of marked roots. Both variables describe the experimental design. The observed differences in moisture across harvests compare distinct microcosms.

## Recommended Actions And Acceptance Checks

### ACT1

Classify the assigned amendment and the scheduled harvests as experimental factors.

- Both experimental design variables carry the experimental-factor type.
- The four graphs retain their edges, citations and quantitative measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__5796ed83.yaml; Hopland sidecar soil graph, amendment and harvest nodes | supports | Both design variables currently carry the environmental-factor type. |
| E2 | https://doi.org/10.1038/s41396-019-0582-x; Methods, microcosm design, marked-root ages and destructive sampling | supports | The investigators assigned an aged oat-root detritus treatment and a control. They harvested independent sidecars at four scheduled ages of marked roots. Both variables describe the experimental design. The observed differences in moisture across harvests compare distinct microcosms. |
| E3 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, EXPERIMENTAL_FACTOR | supports | The schema provides an experimental-factor type for experimental conditions and perturbations. |

## Limits And Additional Notes

- Each harvest used separate microcosms. The cross-harvest comparison cannot measure a within-microcosm change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T155000Z-hopland-microcosm-detritus-and-harvest-factor-types
kind: record
repository: CultureBotAI/HabitatMech
title: Experimental factors in the Hopland sidecar soil study
started_at: '2026-12-19T15:48:50.815935Z'
finished_at: '2026-12-19T15:50:00.376478Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the microcosm design in the primary article alongside the
    graph and the schema definitions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The investigators assigned an aged oat-root detritus treatment and a control.
  They harvested independent sidecars at four scheduled ages of marked roots. Both
  variables describe the experimental design. The observed differences in moisture
  across harvests compare distinct microcosms.
source:
  git_revision: 8e64cc8ca99712b661dfd78396fd211728cb6be5
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__5796ed83.yaml
    sha256: 4487dec07d4a0aa272f4e6c49181502125b2d2706324761d60dbe62cd0edb814
    role: target
  - path: reviews/structured/20261218T150350Z-hopland-sidecar-soil-carbon-ph-and-harvest-moisture/review.yaml
    sha256: 24e459d6b65262d00d1a2512958afc47b2826af35a91866dbc732d944e231420
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b1d707114a
  label: microcosm soil
  path: data/habitats/engineered/soil__5796ed83.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
scope:
  description: Two design variables in the Hopland sidecar soil graph.
  selection: The source habitat is soil held in a microcosm. This audit covers the
    experiment on residual sidecar soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1d707114a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__5796ed83.yaml
  locator: Hopland sidecar soil graph, amendment and harvest nodes
  summary: Both design variables currently carry the environmental-factor type.
  snapshot_sha256: 4487dec07d4a0aa272f4e6c49181502125b2d2706324761d60dbe62cd0edb814
  accessed_at: '2026-12-19T15:50:00.376478Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Methods, microcosm design, marked-root ages and destructive sampling
  summary: The investigators assigned an aged oat-root detritus treatment and a control.
    They harvested independent sidecars at four scheduled ages of marked roots. Both
    variables describe the experimental design. The observed differences in moisture
    across harvests compare distinct microcosms.
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
  accessed_at: '2026-12-19T15:50:00.376478Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, EXPERIMENTAL_FACTOR
  summary: The schema provides an experimental-factor type for experimental conditions
    and perturbations.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-19T15:50:00.376478Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5796ed83.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hopland-microcosm-detritus-and-harvest-factor-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hopland-microcosm-detritus-and-harvest-factor-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hopland-microcosm-detritus-and-harvest-factor-types/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Detritus amendment and independent destructive harvests
  outcome: supported
  summary: The investigators assigned an aged oat-root detritus treatment and a control.
    They harvested independent sidecars at four scheduled ages of marked roots. Both
    variables describe the experimental design. The observed differences in moisture
    across harvests compare distinct microcosms.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hopland-microcosm-detritus-and-harvest-factor-types
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The assigned amendment and harvest schedule have environmental exposure types
  description: The investigators assigned an aged oat-root detritus treatment and
    a control. They harvested independent sidecars at four scheduled ages of marked
    roots. Both variables describe the experimental design. The observed differences
    in moisture across harvests compare distinct microcosms.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Classify the assigned amendment and the scheduled harvests as experimental
    factors.
  finding_ids:
  - F1
  acceptance_checks:
  - Both experimental design variables carry the experimental-factor type.
  - The four graphs retain their edges, citations and quantitative measurements.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
limitations:
- Each harvest used separate microcosms. The cross-harvest comparison cannot measure
  a within-microcosm change.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T150350Z-hopland-sidecar-soil-carbon-ph-and-harvest-moisture
  relationship: follows_up
```
