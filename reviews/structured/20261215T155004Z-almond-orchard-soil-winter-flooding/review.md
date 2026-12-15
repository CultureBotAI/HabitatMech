# Winter flood irrigation and almond orchard soil moisture in California

- Review: 20261215T155004Z-almond-orchard-soil-winter-flooding
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:46:23.912344Z
- Finished UTC: 2026-12-15T15:50:04.905968Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A monitored winter flood increased root-zone soil moisture in two commercial almond orchards. Peak timing and recovery differed between the sandy Delhi site and the Modesto site with fine sandy loam.

## Scope And Provenance

The soil water response to single winter flood events at two almond orchard sites.

Selection: The researchers measured water content directly in soil supporting fruit trees.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-orchard_soil | passed | True | ENVO:00005772 | The original orchard soil record passed closed-schema validation. |
| candidate-orchard_soil | passed | True | ENVO:00005772 | The overlay with the independent winter flooding study passed native validation. |
| projected-strict | passed | True | ENVO:00005772 | The regenerated candidate passed strict validation. |

## Scientific And Domain Assessments

### Depth and timing of measured soil water responses

evidence: supported. Targets: ENVO:00005772.

Figure 3 shows the event and moisture time series at each site. Application depths and soil textures differ between sites.

## Findings

### F1: Winter flooding and root-zone soil moisture are unrepresented

minor / open / confirmed; issue key: orchard-soil-winter-flood-field-moisture.

Parallel measurements at two California almond orchards describe how soil water content responds to winter flood irrigation. This field study covers a process distinct from the existing bottle experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field moisture measurements as a second orchard soil graph.

- Verify both sites, their application depths and the time to peak soil moisture at 45 cm.
- Check the forced canary, the earlier graph and the append-only history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard_soil.yaml; Definition, GOLD sources and existing graph | supports | The exact ENVO record is soil supporting orchard trees. It contains a bottle study of nitrogen transformations in tea orchard soil. |
| E2 | https://doi.org/10.3733/ca.2022a0008; Study sites, soil moisture monitoring and Table 1 | supports | The study applied winter floodwater in two almond orchards and measured soil moisture. Delhi received 8 inches per event, and Modesto received 6 inches. |
| E3 | https://doi.org/10.3733/ca.2022a0008; Figure 3 and the accompanying water-content results on printed page 73 | supports | Following one flood per site, soil water content at 45 cm peaked after 1 hour in Delhi and more than 24 hours in Modesto. The traces show a rise and subsequent decline at both sites. |
| E4 | https://doi.org/10.3733/ca.2022a0008; University copy of the same study, root-zone water residence results | supports | The UC Agriculture and Natural Resources copy also reports that soil water returned to its pre-flood level in less than 24 hours at Delhi and more than 72 hours at Modesto. |
| E5 | reviews/structured/20261212T085909Z-orchard-soil-dcd-applied-assessment/review.yaml; Existing review of the Hangzhou bottle experiment | supports | The earlier assessment accepted the measured microcosm endpoints within the conditions of that study. |

## Limits And Additional Notes

- Differences in water application, soil and other site conditions limit causal attribution of the between-orchard contrast.
- The measurements establish moisture changes at the sensors. Arrival of that water at an aquifer would require a separate observation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T155004Z-almond-orchard-soil-winter-flooding
kind: record
repository: CultureBotAI/HabitatMech
title: Winter flood irrigation and almond orchard soil moisture in California
started_at: '2026-12-15T15:46:23.912344Z'
finished_at: '2026-12-15T15:50:04.905968Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original soil moisture traces, checked
    the sampling depth and event durations in the article text, and matched the key
    values in a second copy of the same study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A monitored winter flood increased root-zone soil moisture in two commercial
  almond orchards. Peak timing and recovery differed between the sandy Delhi site
  and the Modesto site with fine sandy loam.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 13e614af930b6922aa4381a007230374b0de39535c5918d5a210871039def1e7
    role: target
  - path: reviews/structured/20261212T085909Z-orchard-soil-dcd-applied-assessment/review.yaml
    sha256: 75f26a172628112e0f2c7f95d59c6e194ab80b1e65b819ef7bcef8fcb458ec94
    role: context
targets:
- target_id: ENVO:00005772
  label: orchard soil
  kind: generated
  path: data/habitats/terrestrial/orchard_soil.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Orchard soil causal graph overlay
scope:
  description: The soil water response to single winter flood events at two almond
    orchard sites.
  selection: The researchers measured water content directly in soil supporting fruit
    trees.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard_soil.yaml
  locator: Definition, GOLD sources and existing graph
  summary: The exact ENVO record is soil supporting orchard trees. It contains a bottle
    study of nitrogen transformations in tea orchard soil.
  accessed_at: '2026-12-15T15:50:04.905968Z'
  support: supports
  snapshot_sha256: 13e614af930b6922aa4381a007230374b0de39535c5918d5a210871039def1e7
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3733/ca.2022a0008
  locator: Study sites, soil moisture monitoring and Table 1
  summary: The study applied winter floodwater in two almond orchards and measured
    soil moisture. Delhi received 8 inches per event, and Modesto received 6 inches.
  accessed_at: '2026-12-15T15:50:04.905968Z'
  support: supports
  snapshot_sha256: f65cdfa7f10ee3f82a6e8db02c740e0051a88677c91776cd63ad64abba5a4b2e
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3733/ca.2022a0008
  locator: Figure 3 and the accompanying water-content results on printed page 73
  summary: Following one flood per site, soil water content at 45 cm peaked after
    1 hour in Delhi and more than 24 hours in Modesto. The traces show a rise and
    subsequent decline at both sites.
  accessed_at: '2026-12-15T15:50:04.905968Z'
  support: supports
  snapshot_sha256: f65cdfa7f10ee3f82a6e8db02c740e0051a88677c91776cd63ad64abba5a4b2e
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3733/ca.2022a0008
  locator: University copy of the same study, root-zone water residence results
  summary: The UC Agriculture and Natural Resources copy also reports that soil water
    returned to its pre-flood level in less than 24 hours at Delhi and more than 72
    hours at Modesto.
  accessed_at: '2026-12-15T15:50:04.905968Z'
  support: supports
  snapshot_sha256: 6e0fc9de028c739360276a3940325a68dc3eb05fceeced59a7e9003058b2085c
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T085909Z-orchard-soil-dcd-applied-assessment/review.yaml
  locator: Existing review of the Hangzhou bottle experiment
  summary: The earlier assessment accepted the measured microcosm endpoints within
    the conditions of that study.
  accessed_at: '2026-12-15T15:50:04.905968Z'
  support: supports
  snapshot_sha256: 75f26a172628112e0f2c7f95d59c6e194ab80b1e65b819ef7bcef8fcb458ec94
checks:
- check_id: C1
  name: baseline-orchard_soil
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The original orchard soil record passed closed-schema validation.
- check_id: C2
  name: candidate-orchard_soil
  command: just validate-causal .temp/almond-orchard/orchard_soil-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The overlay with the independent winter flooding study passed native validation.
- check_id: C3
  name: projected-strict
  command: just validate-strict .temp/almond-orchard/orchard_soil-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The regenerated candidate passed strict validation.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth and timing of measured soil water responses
  outcome: supported
  summary: Figure 3 shows the event and moisture time series at each site. Application
    depths and soil textures differ between sites.
  target_ids:
  - ENVO:00005772
  evidence_ids:
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: orchard-soil-winter-flood-field-moisture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Winter flooding and root-zone soil moisture are unrepresented
  description: Parallel measurements at two California almond orchards describe how
    soil water content responds to winter flood irrigation. This field study covers
    a process distinct from the existing bottle experiment.
  target_ids:
  - ENVO:00005772
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Orchard soil causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Add the field moisture measurements as a second orchard soil graph.
  target_ids:
  - ENVO:00005772
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Orchard soil causal graph overlay
  acceptance_checks:
  - Verify both sites, their application depths and the time to peak soil moisture
    at 45 cm.
  - Check the forced canary, the earlier graph and the append-only history.
limitations:
- Differences in water application, soil and other site conditions limit causal attribution
  of the between-orchard contrast.
- The measurements establish moisture changes at the sensors. Arrival of that water
  at an aquifer would require a separate observation.
```
