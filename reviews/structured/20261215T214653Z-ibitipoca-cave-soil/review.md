# Soil carbon and available phosphorus inside Bromélias Cave

- Review: 20261215T214653Z-ibitipoca-cave-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:45:50.990220Z
- Finished UTC: 2026-12-15T21:46:53.035862Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface soil inside Bromélias Cave contained less organic carbon and more extractable phosphorus than nearby elfin forest soil in a four-cave Brazilian field survey.

## Scope And Provenance

Interior and elfin forest rows for Bromélias Cave in Table 2 of the 2024 preprint by Schaefer and colleagues.

Selection: The GOLD record identifies soil within a cave. The authors collected cave-interior soil and reported guano deposits as separate samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5aba47d0e6 | data/habitats/terrestrial/soil__adaa5f28.yaml | generated | cave soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5aba47d0e6 | The native validation passed. |

## Scientific And Domain Assessments

### Location and measured surface soil chemistry at Bromélias Cave

evidence: supported. Targets: habitatmech:GOLD.5aba47d0e6.

The three interior samples each had less organic carbon and more Mehlich-1 extractable phosphorus than any of the three elfin forest samples at this cave. Location was observed. The comparison does not establish a cause for either difference.

## Findings

### F1: The record lacks measurements of the cave soil itself

minor / open / confirmed; issue key: ibitipoca-cave-soil.

The existing graph follows an isolate into a culture experiment. Field measurements from Ibitipoca describe the sampled soil and contrast it with the adjacent forest.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Bromélias interior and elfin forest soil comparison with field evidence for both chemical measurements.

- Retain every edge and evidence item in the earlier isolate graph.
- Identify the two locations, sampled depth and three composite samples per location.
- Use observational predicates for carbon and phosphorus, and identify the source as a preprint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil__adaa5f28.yaml; Native definition, GOLD source path and prior culture graph | supports | The record identifies soil within a cave and includes a separate isolate study. |
| E2 | https://doi.org/10.21203/rs.3.rs-5020227/v1; Publisher-deposited title, authors and preprint identifier | supports | Schaefer and colleagues report an observational survey of cave and forest soils in Ibitipoca State Park. |
| E3 | https://doi.org/10.21203/rs.3.rs-5020227/v1; Soil sampling, laboratory methods, Table 2 and discussion of total organic carbon. Snapshot records the curator's reading of the preprint. | supports | Three composite samples from each location provide material-specific organic carbon and available phosphorus results for Bromélias Cave. |

## Limits And Additional Notes

- The contrasts describe one cave within a four-cave survey.
- The investigators observed natural variation. A separate manipulation would be needed to attribute the differences to guano, vegetation, or transport.
- The source is version 1 of a preprint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214653Z-ibitipoca-cave-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Soil carbon and available phosphorus inside Bromélias Cave
started_at: '2026-12-15T21:45:50.990220Z'
finished_at: '2026-12-15T21:46:53.035862Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the native habitat definition and earlier study review
    with the preprint methods, six location-specific rows in Table 2 and the authors'
    discussion of soil without direct guano deposition.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface soil inside Bromélias Cave contained less organic carbon and more
  extractable phosphorus than nearby elfin forest soil in a four-cave Brazilian field
  survey.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil__adaa5f28.yaml
    sha256: 986cc0977bf7b87704cfec223c88f5dd272127314aff2a4ddd4a30a697905570
    role: target
  - path: reviews/structured/20261211T123551Z-cave-soil-graph-rebased/review.yaml
    sha256: f29afbb0ba4085ba85e080c71a61a8d6961aa5c90b728acd0700ad217581c147
    role: context
targets:
- target_id: habitatmech:GOLD.5aba47d0e6
  label: cave soil
  path: data/habitats/terrestrial/soil__adaa5f28.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
scope:
  description: Interior and elfin forest rows for Bromélias Cave in Table 2 of the
    2024 preprint by Schaefer and colleagues.
  selection: The GOLD record identifies soil within a cave. The authors collected
    cave-interior soil and reported guano deposits as separate samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5aba47d0e6
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil__adaa5f28.yaml
  locator: Native definition, GOLD source path and prior culture graph
  summary: The record identifies soil within a cave and includes a separate isolate
    study.
  snapshot_sha256: 986cc0977bf7b87704cfec223c88f5dd272127314aff2a4ddd4a30a697905570
  accessed_at: '2026-12-15T21:46:53.035862Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.21203/rs.3.rs-5020227/v1
  locator: Publisher-deposited title, authors and preprint identifier
  summary: Schaefer and colleagues report an observational survey of cave and forest
    soils in Ibitipoca State Park.
  snapshot_sha256: 4246a600e558c698c8dd1edaf6eb247fe5b23bacf3ed3051095caf43445b8b1c
  accessed_at: '2026-12-15T21:46:53.035862Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.21203/rs.3.rs-5020227/v1
  locator: Soil sampling, laboratory methods, Table 2 and discussion of total organic
    carbon. Snapshot records the curator's reading of the preprint.
  summary: Three composite samples from each location provide material-specific organic
    carbon and available phosphorus results for Bromélias Cave.
  snapshot_sha256: 8f8e6f271c8c6dde975852944255d9af1e337c4b44d0e41ba651b519e4bbceb8
  accessed_at: '2026-12-15T21:46:53.035862Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil__adaa5f28.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ibitipoca-cave-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ibitipoca-cave-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/ibitipoca-cave-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Location and measured surface soil chemistry at Bromélias Cave
  outcome: supported
  summary: The three interior samples each had less organic carbon and more Mehlich-1
    extractable phosphorus than any of the three elfin forest samples at this cave.
    Location was observed. The comparison does not establish a cause for either difference.
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: ibitipoca-cave-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks measurements of the cave soil itself
  description: The existing graph follows an isolate into a culture experiment. Field
    measurements from Ibitipoca describe the sampled soil and contrast it with the
    adjacent forest.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Bromélias interior and elfin forest soil comparison with field
    evidence for both chemical measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain every edge and evidence item in the earlier isolate graph.
  - Identify the two locations, sampled depth and three composite samples per location.
  - Use observational predicates for carbon and phosphorus, and identify the source
    as a preprint.
  target_ids:
  - habitatmech:GOLD.5aba47d0e6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__adaa5f28.yaml
    role: Authoritative study graph
limitations:
- The contrasts describe one cave within a four-cave survey.
- The investigators observed natural variation. A separate manipulation would be needed
  to attribute the differences to guano, vegetation, or transport.
- The source is version 1 of a preprint.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123551Z-cave-soil-graph-rebased
  relationship: The earlier review assessed a culture study traced to a cave-soil
    isolate. The field survey measured soil from a separate cave.
```
