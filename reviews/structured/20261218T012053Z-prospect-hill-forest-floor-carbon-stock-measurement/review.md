# Measured forest-floor carbon stocks at Prospect Hill

- Review: 20261218T012053Z-prospect-hill-forest-floor-carbon-stock-measurement
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T01:19:32.059829Z
- Finished UTC: 2026-12-18T01:20:53.829496Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Melillo and colleagues measured stocks in the organic forest floor. Warming reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for the full profile was derived from respiration. The field result calls for a decrease directed at the stock itself.

## Scope And Provenance

The forest soil of one mixed hardwood stand at Prospect Hill, Massachusetts, during 1991–2016.

Selection: The original paper identifies the forest and soil, documents a sustained heating intervention, and compares heated plots with plots disturbed by installation of unpowered cables.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bb160236df6e427964820c8db535b779274b300b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002261 | The native validation passed. |
| overlay | passed | True | ENVO:00002261 | The native validation passed. |
| strict | passed | True | ENVO:00002261 | The native validation passed. |

## Scientific And Domain Assessments

### Distinguish measured forest-floor stock from the full-profile flux estimate

evidence: supported. Targets: ENVO:00002261.

Melillo and colleagues measured stocks in the organic forest floor. Warming reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for the full profile was derived from respiration. The field result calls for a decrease directed at the stock itself.

## Findings

### F1: Warming edge and endpoint both encode a decrease

minor / open / confirmed; issue key: prospect-hill-forest-floor-carbon-stock-measurement.

Melillo and colleagues measured stocks in the organic forest floor. Warming reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for the full profile was derived from respiration. The field result calls for a decrease directed at the stock itself.

## Recommended Actions And Acceptance Checks

### ACT1

Name the measured forest-floor carbon stock and retain the direction on the warming edge.

- Verify the stock, time interval, loss and flux-derived estimate against the paper.
- Compare edge references and the adjacent graph records with their source commits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil.yaml; Prospect Hill graph, forest-floor carbon node and warming edge | supports | The warming edge and the original stock label both encode a decrease. |
| E2 | https://doi.org/10.1126/science.aan2874; Results on page 102 and Figure S1 as described in the article | supports | Melillo and colleagues measured stocks in the organic forest floor. Warming reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for the full profile was derived from respiration. The field result calls for a decrease directed at the stock itself. |

## Limits And Additional Notes

- The results describe one mixed hardwood stand, with heating sustained at 5 °C above ambient.
- The chamber endpoint is total soil respiration, which includes root and microbial contributions.
- The forest-floor carbon measurement does not establish the same percentage loss at other depths. The direct measurements in the upper 30 cm of mineral soil found no statistically significant change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T012053Z-prospect-hill-forest-floor-carbon-stock-measurement
kind: record
repository: CultureBotAI/HabitatMech
title: Measured forest-floor carbon stocks at Prospect Hill
started_at: '2026-12-18T01:19:32.059829Z'
finished_at: '2026-12-18T01:20:53.829496Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the treatment comparison and both carbon estimates in the
    original Harvard Forest paper; checked the prior native graph and archived source.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Melillo and colleagues measured stocks in the organic forest floor. Warming
  reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for the
  full profile was derived from respiration. The field result calls for a decrease
  directed at the stock itself.
source:
  git_revision: bb160236df6e427964820c8db535b779274b300b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: c72abd2de0c31c544e9976bbeb90f5951ec14dc3c538cf9396280c7ca46d71bd
    role: target
  - path: reviews/structured/20261215T181326Z-prospect-hill-forest-soil/review.yaml
    sha256: b1b8eb4efdd3571ad86811f47532bcc6720c86d8594081a556bc967829f09f2a
    role: context
  - path: reviews/structured/20261217T025714Z-hubbard-brook-forest-soil-snow-and-nitrogen/review.yaml
    sha256: 28709757b14d68edf7c9a637dbdb7720542cdf110000182659b19abd8e8807f0
    role: context
targets:
- target_id: ENVO:00002261
  label: forest soil
  path: data/habitats/terrestrial/forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
scope:
  description: The forest soil of one mixed hardwood stand at Prospect Hill, Massachusetts,
    during 1991–2016.
  selection: The original paper identifies the forest and soil, documents a sustained
    heating intervention, and compares heated plots with plots disturbed by installation
    of unpowered cables.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002261
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil.yaml
  locator: Prospect Hill graph, forest-floor carbon node and warming edge
  summary: The warming edge and the original stock label both encode a decrease.
  snapshot_sha256: c72abd2de0c31c544e9976bbeb90f5951ec14dc3c538cf9396280c7ca46d71bd
  accessed_at: '2026-12-18T01:20:53.829496Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1126/science.aan2874
  locator: Results on page 102 and Figure S1 as described in the article
  summary: Melillo and colleagues measured stocks in the organic forest floor. Warming
    reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for
    the full profile was derived from respiration. The field result calls for a decrease
    directed at the stock itself.
  snapshot_sha256: 96b9d966509855b51b596e3f350d702578f9f706f4a316f2b42b8db55e3bc62b
  accessed_at: '2026-12-18T01:20:53.829496Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/prospect-hill-forest-floor-carbon-stock-measurement/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/prospect-hill-forest-floor-carbon-stock-measurement/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/prospect-hill-forest-floor-carbon-stock-measurement/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Distinguish measured forest-floor stock from the full-profile flux estimate
  outcome: supported
  summary: Melillo and colleagues measured stocks in the organic forest floor. Warming
    reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate for
    the full profile was derived from respiration. The field result calls for a decrease
    directed at the stock itself.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: prospect-hill-forest-floor-carbon-stock-measurement
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Warming edge and endpoint both encode a decrease
  description: Melillo and colleagues measured stocks in the organic forest floor.
    Warming reduced that stock by 800 ± 300 g C m⁻² over 26 years. The larger estimate
    for the full profile was derived from respiration. The field result calls for
    a decrease directed at the stock itself.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Name the measured forest-floor carbon stock and retain the direction
    on the warming edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the stock, time interval, loss and flux-derived estimate against the paper.
  - Compare edge references and the adjacent graph records with their source commits.
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
limitations:
- The results describe one mixed hardwood stand, with heating sustained at 5 °C above
  ambient.
- The chamber endpoint is total soil respiration, which includes root and microbial
  contributions.
- The forest-floor carbon measurement does not establish the same percentage loss
  at other depths. The direct measurements in the upper 30 cm of mineral soil found
  no statistically significant change.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T181326Z-prospect-hill-forest-soil
  relationship: Reassesses the measured carbon response in the original warming graph.
```
