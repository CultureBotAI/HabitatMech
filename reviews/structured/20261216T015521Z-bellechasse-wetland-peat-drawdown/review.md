# Peat surface subsidence after experimental drainage in a Québec fen

- Review: 20261216T015521Z-bellechasse-wetland-peat-drawdown
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:53:42.316232Z
- Finished UTC: 2026-12-16T01:55:21.151189Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After drainage lowered the water level in one fen pool by about 20 cm, the authors reported surface subsidence of 5 cm at hummocks, 15 cm at lawns and 20 cm at hollows.

## Scope And Provenance

One pool–lawn–ridge complex near St. Charles-de-Bellechasse was drained in June 2002. The authors followed it and a second undisturbed sector through August 2004.

Selection: The study describes wetland peat in a poor fen. It observes movement of the peat surface at hummocks, lawns and hollows.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcbbbfaedc | data/habitats/terrestrial/peat.yaml | generated | wetland peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |

## Scientific And Domain Assessments

### Peat-surface response to a field water-level manipulation

evidence: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

One treated sector and one undisturbed sector were monitored before and after drainage. Subsidence varied by microform, so pool water-level change and water-table depth relative to the moving peat surface are distinct measurements.

## Findings

### F1: Peat-surface response to a field water-level manipulation has direct field evidence

minor / open / confirmed; issue key: bellechasse-wetland-peat-drawdown.

One treated sector and one undisturbed sector were monitored before and after drainage. Subsidence varied by microform, so pool water-level change and water-table depth relative to the moving peat surface are distinct measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add the pool drawdown and the observed peat-surface subsidence to the wetland peat soil record.

- Keep the approximately 20 cm water-level change specific to the drained pool.
- Match each reported subsidence value to the correct peat microform.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat.yaml; Native identity and source attestation | supports | The study describes wetland peat in a poor fen. It observes movement of the peat surface at hummocks, lawns and hollows. |
| E2 | https://doi.org/10.1029/2006GB002715; Strack and Waddington (2007), sections 2, 3.1 and 4.1, including Table 2. | supports | The authors monitored two sectors of the same poor fen before connecting one pool to a drainage ditch. They report pool water-level drawdown and peat-surface subsidence across three microforms. |

## Limits And Additional Notes

- The study had one drained sector. Plots along the microtopographic gradient sample variation within that sector.
- The peat was initially about 100 cm deep in the treated sector and 120 cm deep in the comparison sector.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T015521Z-bellechasse-wetland-peat-drawdown
kind: record
repository: CultureBotAI/HabitatMech
title: Peat surface subsidence after experimental drainage in a Québec fen
started_at: '2026-12-16T01:53:42.316232Z'
finished_at: '2026-12-16T01:55:21.151189Z'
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
summary: After drainage lowered the water level in one fen pool by about 20 cm, the
  authors reported surface subsidence of 5 cm at hummocks, 15 cm at lawns and 20 cm
  at hollows.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/peat.yaml
    sha256: 5a1822b04731bbe430622e3a013e78a9a4c987483d715d5973b34bb2c9b4d3fa
    role: target
  - path: reviews/structured/20261212T092826Z-peat-applied-assessment/review.yaml
    sha256: df119b4aff7cac6d613f4198b5c40b2097ed4b6fae1709a4e61f1b4f53653fd0
    role: context
targets:
- target_id: habitatmech:GOLD.bcbbbfaedc
  label: wetland peat soil
  path: data/habitats/terrestrial/peat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
scope:
  description: One pool–lawn–ridge complex near St. Charles-de-Bellechasse was drained
    in June 2002. The authors followed it and a second undisturbed sector through
    August 2004.
  selection: The study describes wetland peat in a poor fen. It observes movement
    of the peat surface at hummocks, lawns and hollows.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcbbbfaedc
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat.yaml
  locator: Native identity and source attestation
  summary: The study describes wetland peat in a poor fen. It observes movement of
    the peat surface at hummocks, lawns and hollows.
  snapshot_sha256: 5a1822b04731bbe430622e3a013e78a9a4c987483d715d5973b34bb2c9b4d3fa
  accessed_at: '2026-12-16T01:55:21.151189Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2006GB002715
  locator: Strack and Waddington (2007), sections 2, 3.1 and 4.1, including Table
    2.
  summary: The authors monitored two sectors of the same poor fen before connecting
    one pool to a drainage ditch. They report pool water-level drawdown and peat-surface
    subsidence across three microforms.
  snapshot_sha256: 2ea39e4ac8f36e503fe5c5a0933b6a73c19216abd17e8896b84226277e69fc60
  accessed_at: '2026-12-16T01:55:21.151189Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bellechasse-wetland-peat-drawdown/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bellechasse-wetland-peat-drawdown/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/bellechasse-wetland-peat-drawdown/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Peat-surface response to a field water-level manipulation
  outcome: supported
  summary: One treated sector and one undisturbed sector were monitored before and
    after drainage. Subsidence varied by microform, so pool water-level change and
    water-table depth relative to the moving peat surface are distinct measurements.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: bellechasse-wetland-peat-drawdown
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Peat-surface response to a field water-level manipulation has direct field
    evidence
  description: One treated sector and one undisturbed sector were monitored before
    and after drainage. Subsidence varied by microform, so pool water-level change
    and water-table depth relative to the moving peat surface are distinct measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the pool drawdown and the observed peat-surface subsidence to the
    wetland peat soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the approximately 20 cm water-level change specific to the drained pool.
  - Match each reported subsidence value to the correct peat microform.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
limitations:
- The study had one drained sector. Plots along the microtopographic gradient sample
  variation within that sector.
- The peat was initially about 100 cm deep in the treated sector and 120 cm deep in
  the comparison sector.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T092826Z-peat-applied-assessment
  relationship: The prior review documents the source identity and its existing qualifications.
```
