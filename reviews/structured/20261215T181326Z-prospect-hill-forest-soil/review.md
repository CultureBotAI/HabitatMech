# Long-term experimental warming of hardwood forest soil at Prospect Hill

- Review: 20261215T181326Z-prospect-hill-forest-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T18:12:16.470873Z
- Finished UTC: 2026-12-15T18:13:26.202612Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a 26-year field experiment, warming the soil by 5 °C increased soil respiration in two periods separated by years with little or no increase. Direct measurements also showed lower forest-floor carbon stocks in the heated plots.

## Scope And Provenance

The forest soil of one mixed hardwood stand at Prospect Hill, Massachusetts, during 1991–2016.

Selection: The original paper identifies the forest and soil, documents a sustained heating intervention, and compares heated plots with plots disturbed by installation of unpowered cables.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Treatment comparator, multiyear flux changes and forest-floor carbon stocks

evidence: supported. Targets: ENVO:00002261.

The field experiment demonstrates a time-dependent respiration response and a measured reduction in carbon stocks of the forest floor. The full-profile carbon budget and its estimates for mineral soil have different evidence and interpretation.

## Findings

### F1: The forest soil record lacks the long-term Prospect Hill warming response

minor / open / confirmed; issue key: prospect-hill-forest-soil.

The current graph describes root and litter processes. The Massachusetts experiment provides a direct field test of temperature effects on soil respiration over multiple decades and on carbon stored in the forest floor.

## Recommended Actions And Acceptance Checks

### ACT1

Add the four reported periods of soil respiration response and the directly measured change in forest-floor carbon stocks, using the unpowered-cable controls.

- Identify the control treatment to which the authors compared the heated plots.
- Match reported dates and directions of the four phases to the 26-year published comparison.
- Distinguish the direct forest-floor stock measurement from calculated full-profile losses and the results for mineral topsoil.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil.yaml; Native forest soil record and existing root and litter mechanism | supports | The natural forest soil in the Prospect Hill experiment is a site-specific example of the native material. |
| E2 | https://doi.org/10.1126/science.aan2874; Field treatment methods, Figure 1 and direct carbon stock measurements on page 2 | supports | Compared with unpowered-cable controls, heated plots showed alternating phases of excess respiration and no excess. A direct stock comparison found less carbon in the forest floor after long-term warming. |
| E3 | https://doi.org/10.6073/pasta/fabc7cb23d98452d7b429f266cc85fe5; Frey and Melillo, Harvard Forest Data Archive HF005 v38, table hf005-05, treatment, datetime and co2_flux | supports | The archive provides individual chamber measurements from heated and disturbance-control plots in each of the study years. The phase estimates are from the paper’s analysis. |

## Limits And Additional Notes

- The results describe one mixed hardwood stand, with heating sustained at 5 °C above ambient.
- The chamber endpoint is total soil respiration, which includes root and microbial contributions.
- The forest-floor carbon measurement does not establish the same percentage loss at other depths. The direct measurements in the upper 30 cm of mineral soil found no statistically significant change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T181326Z-prospect-hill-forest-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Long-term experimental warming of hardwood forest soil at Prospect Hill
started_at: '2026-12-15T18:12:16.470873Z'
finished_at: '2026-12-15T18:13:26.202612Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original field report and inspected the
    individual flux table, treatment codes and year coverage of Harvard Forest dataset
    HF005 v38.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a 26-year field experiment, warming the soil by 5 °C increased soil respiration
  in two periods separated by years with little or no increase. Direct measurements
  also showed lower forest-floor carbon stocks in the heated plots.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: 49e4d93845d480035cdd3d0efbfc4e1a59cc7a15b1ae057d53db2217d92711c2
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T132308Z-forest-soil-causal-audit/review.yaml
    sha256: 7eff3e4bdc5f919324d6546386a772cc4e75ec5c9aa73110e9b3a33decd0f0c9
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
  locator: Native forest soil record and existing root and litter mechanism
  summary: The natural forest soil in the Prospect Hill experiment is a site-specific
    example of the native material.
  snapshot_sha256: 49e4d93845d480035cdd3d0efbfc4e1a59cc7a15b1ae057d53db2217d92711c2
  accessed_at: '2026-12-15T18:13:26.202612Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1126/science.aan2874
  locator: Field treatment methods, Figure 1 and direct carbon stock measurements
    on page 2
  summary: Compared with unpowered-cable controls, heated plots showed alternating
    phases of excess respiration and no excess. A direct stock comparison found less
    carbon in the forest floor after long-term warming.
  snapshot_sha256: 96b9d966509855b51b596e3f350d702578f9f706f4a316f2b42b8db55e3bc62b
  accessed_at: '2026-12-15T18:13:26.202612Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.6073/pasta/fabc7cb23d98452d7b429f266cc85fe5
  locator: Frey and Melillo, Harvard Forest Data Archive HF005 v38, table hf005-05,
    treatment, datetime and co2_flux
  summary: The archive provides individual chamber measurements from heated and disturbance-control
    plots in each of the study years. The phase estimates are from the paper’s analysis.
  snapshot_sha256: e271bccb0419dff21a0fd236b52ee31a9af11b5c26935e12c6cf1bdd4f629f1b
  accessed_at: '2026-12-15T18:13:26.202612Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/prospect-hill-forest-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/prospect-hill-forest-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/prospect-hill-forest-soil/projected.tsv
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
  topic: Treatment comparator, multiyear flux changes and forest-floor carbon stocks
  outcome: supported
  summary: The field experiment demonstrates a time-dependent respiration response
    and a measured reduction in carbon stocks of the forest floor. The full-profile
    carbon budget and its estimates for mineral soil have different evidence and interpretation.
  target_ids:
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: prospect-hill-forest-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest soil record lacks the long-term Prospect Hill warming response
  description: The current graph describes root and litter processes. The Massachusetts
    experiment provides a direct field test of temperature effects on soil respiration
    over multiple decades and on carbon stored in the forest floor.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four reported periods of soil respiration response and the
    directly measured change in forest-floor carbon stocks, using the unpowered-cable
    controls.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the control treatment to which the authors compared the heated plots.
  - Match reported dates and directions of the four phases to the 26-year published
    comparison.
  - Distinguish the direct forest-floor stock measurement from calculated full-profile
    losses and the results for mineral topsoil.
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
  review_id: 20261212T130213Z-upstream-soil-graph-continuity-applied
  relationship: Applied source review of the forest soil root and litter mechanism
```
