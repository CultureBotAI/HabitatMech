# Glucose addition increased respiration and microbial biomass carbon in Monteverde forest-floor humus

- Review: 20261216T022755Z-monteverde-humus-glucose-incubation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:25:31.423727Z
- Finished UTC: 2026-12-16T02:27:55.819972Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Glucose addition increased CO₂ evolution and microbial biomass carbon in incubated humus from four plots. After five days, the authors attributed 42.2% of the utilized glucose carbon to additional CO₂ and 12.4% to additional microbial biomass, using differences from the untreated controls.

## Scope And Provenance

Laboratory incubations of organic H-horizon material from the floor of a tropical montane forest at Monteverde, Costa Rica.

Selection: The field collection explicitly separated the forest-floor organic H horizon from the underlying A1 horizon and canopy deposits. Only FF-H results enter this graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 25e96e444e2eac0998e6a4ce2d58b116ca922d6e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2eda4df10 | data/habitats/terrestrial/humus__06910d6f.yaml | generated | tropical forest humus |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2eda4df10 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2eda4df10 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2eda4df10 | The native validation passed. |

## Scientific And Domain Assessments

### Measured response of forest-floor humus to experimental carbon addition

evidence: supported. Targets: habitatmech:GOLD.e2eda4df10.

The organic H-horizon treatment directly tests the response to added glucose. Table 6 estimates the partitioning of utilized carbon from measured treatment–control differences.

## Findings

### F1: A controlled carbon addition changed respiration and biomass in tropical forest-floor humus

minor / open / confirmed; issue key: monteverde-humus-glucose-incubation.

The organic H-horizon treatment directly tests the response to added glucose. Table 6 estimates the partitioning of utilized carbon from measured treatment–control differences.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired laboratory treatment and response measurements from the Monteverde forest-floor H horizon.

- Restrict the results to FF-H and the five-day laboratory comparison.
- Express the Table 6 fractions relative to glucose carbon utilized and retain the control-difference method.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/humus__06910d6f.yaml; Native identity and source attestation | supports | The field collection explicitly separated the forest-floor organic H horizon from the underlying A1 horizon and canopy deposits. Only FF-H results enter this graph. |
| E2 | https://doi.org/10.1016/0038-0717(90)90015-R; Vance and Nadkarni (1990), Methods, Figures 4–5 and Table 6, FF-H row. Results read in the original article as displayed by Academia.edu. | supports | Four plot composites provided forest-floor H material for parallel glucose and control incubations. The researchers measured CO₂ evolution and microbial biomass carbon. |

## Limits And Additional Notes

- The estimates describe the laboratory glucose treatment. They do not quantify annual respiration or natural carbon inputs.
- Each of four plots supplied one composite of twelve cores. Individual cores do not provide independent experimental replication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T022755Z-monteverde-humus-glucose-incubation
kind: record
repository: CultureBotAI/HabitatMech
title: Glucose addition increased respiration and microbial biomass carbon in Monteverde
  forest-floor humus
started_at: '2026-12-16T02:25:31.423727Z'
finished_at: '2026-12-16T02:27:55.819972Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Glucose addition increased CO₂ evolution and microbial biomass carbon in
  incubated humus from four plots. After five days, the authors attributed 42.2% of
  the utilized glucose carbon to additional CO₂ and 12.4% to additional microbial
  biomass, using differences from the untreated controls.
source:
  git_revision: 25e96e444e2eac0998e6a4ce2d58b116ca922d6e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/humus__06910d6f.yaml
    sha256: aa3aa71aa394b608432fb9dc8e0c6d2da80accb2837c7bacb8141ced37fa85e4
    role: target
  - path: reviews/structured/20261215T213151Z-monteverde-forest-floor-humus/review.yaml
    sha256: c658cfcb9841949d7c1a46d437a47663e01a67d99582d585dc3f145dde87de4b
    role: context
targets:
- target_id: habitatmech:GOLD.e2eda4df10
  label: tropical forest humus
  path: data/habitats/terrestrial/humus__06910d6f.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Authoritative study graph
scope:
  description: Laboratory incubations of organic H-horizon material from the floor
    of a tropical montane forest at Monteverde, Costa Rica.
  selection: The field collection explicitly separated the forest-floor organic H
    horizon from the underlying A1 horizon and canopy deposits. Only FF-H results
    enter this graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2eda4df10
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/humus__06910d6f.yaml
  locator: Native identity and source attestation
  summary: The field collection explicitly separated the forest-floor organic H horizon
    from the underlying A1 horizon and canopy deposits. Only FF-H results enter this
    graph.
  snapshot_sha256: aa3aa71aa394b608432fb9dc8e0c6d2da80accb2837c7bacb8141ced37fa85e4
  accessed_at: '2026-12-16T02:27:55.819972Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/0038-0717(90)90015-R
  locator: Vance and Nadkarni (1990), Methods, Figures 4–5 and Table 6, FF-H row.
    Results read in the original article as displayed by Academia.edu.
  summary: Four plot composites provided forest-floor H material for parallel glucose
    and control incubations. The researchers measured CO₂ evolution and microbial
    biomass carbon.
  snapshot_sha256: 5bb43ff578d16855d9e474cf2c7f66ffb639b07b9d05d34b70c8f681263e79e2
  accessed_at: '2026-12-16T02:27:55.819972Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/humus__06910d6f.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/monteverde-humus-glucose-incubation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/monteverde-humus-glucose-incubation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/monteverde-humus-glucose-incubation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured response of forest-floor humus to experimental carbon addition
  outcome: supported
  summary: The organic H-horizon treatment directly tests the response to added glucose.
    Table 6 estimates the partitioning of utilized carbon from measured treatment–control
    differences.
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: monteverde-humus-glucose-incubation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled carbon addition changed respiration and biomass in tropical
    forest-floor humus
  description: The organic H-horizon treatment directly tests the response to added
    glucose. Table 6 estimates the partitioning of utilized carbon from measured treatment–control
    differences.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired laboratory treatment and response measurements from
    the Monteverde forest-floor H horizon.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict the results to FF-H and the five-day laboratory comparison.
  - Express the Table 6 fractions relative to glucose carbon utilized and retain the
    control-difference method.
  target_ids:
  - habitatmech:GOLD.e2eda4df10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/humus__06910d6f.yaml
    role: Authoritative study graph
limitations:
- The estimates describe the laboratory glucose treatment. They do not quantify annual
  respiration or natural carbon inputs.
- Each of four plots supplied one composite of twelve cores. Individual cores do not
  provide independent experimental replication.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T213151Z-monteverde-forest-floor-humus
  relationship: The prior review documents the source identity and its existing qualifications.
```
