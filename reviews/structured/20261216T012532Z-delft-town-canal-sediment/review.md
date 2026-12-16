# Accumulated bed deposits in the canals of central Delft

- Review: 20261216T012532Z-delft-town-canal-sediment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:23:50.926347Z
- Finished UTC: 2026-12-16T01:25:32.822680Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The field survey found 20–40 cm of deposited material in the city centre, with deposits approaching 1 m at some connected reaches. Material was thinner where water entered the network.

## Scope And Provenance

Delft's inner-city canal network in 1996–1997, 12 years after its preceding dredging operation.

Selection: These artificial waterways traverse the city and connect to the Rijn-Schie canal. The study measured their bed deposits directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.96a29ab857 | data/habitats/engineered/town_canal.yaml | generated | town canal |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.96a29ab857 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.96a29ab857 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.96a29ab857 | The native validation passed. |

## Scientific And Domain Assessments

### Spatial pattern of bed sediment thickness in a municipal canal network

evidence: supported. Targets: habitatmech:GOLD.96a29ab857.

The published field map locates the sampling reaches. Measurements made every 5–15 m directly support the reported thickness contrasts. Annual sediment flux estimates and modelled vessel responses are outside this comparison.

## Findings

### F1: Spatial pattern of bed sediment thickness in a municipal canal network has direct field evidence

minor / open / confirmed; issue key: delft-town-canal-sediment.

The published field map locates the sampling reaches. Measurements made every 5–15 m directly support the reported thickness contrasts. Annual sediment flux estimates and modelled vessel responses are outside this comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field distribution of deposited sediment in the Delft municipal canal network.

- Distinguish the central canals, connected reaches and immediate inlet areas.
- Keep the survey timing and method and do not assign transport rates or vessel speeds from model results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/town_canal.yaml; Native identity and source attestation | supports | These artificial waterways traverse the city and connect to the Rijn-Schie canal. The study measured their bed deposits directly. |
| E2 | https://www.ewa-online.eu/files/downloads/publications/E-Water_Journal/87_2002_04l.pdf; Kelderman (2002), Delft field study, Figure 2A–B and ‘Sludge thickness measurements’, pp. 5–6. The author supervised the Delft research program. | supports | The field map and accompanying measurements identify central, inlet-connected and pumping-station reaches in the inner city. The survey took place 12 years after dredging. |

## Limits And Additional Notes

- This survey measured deposit thickness at one period. It did not track individual sediment movements or isolate dredging, currents and vessel passages as causes.
- Site-level field evidence does not establish the origin of the GOLD observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T012532Z-delft-town-canal-sediment
kind: record
repository: CultureBotAI/HabitatMech
title: Accumulated bed deposits in the canals of central Delft
started_at: '2026-12-16T01:23:50.926347Z'
finished_at: '2026-12-16T01:25:32.822680Z'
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
summary: The field survey found 20–40 cm of deposited material in the city centre,
  with deposits approaching 1 m at some connected reaches. Material was thinner where
  water entered the network.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/town_canal.yaml
    sha256: 9fecb1eae3cbc70bec7145f012c4ce6c8fb600b38f418e84267ae6fb01c12575
    role: target
  - path: reviews/structured/20261011T195847Z-town_canal/review.yaml
    sha256: 06dc236745c18873e9a24390ef16ee81573fa06b337504206d8a09ffe15a2ee2
    role: context
targets:
- target_id: habitatmech:GOLD.96a29ab857
  label: town canal
  path: data/habitats/engineered/town_canal.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/town_canal.yaml
    role: Authoritative study graph
scope:
  description: Delft's inner-city canal network in 1996–1997, 12 years after its preceding
    dredging operation.
  selection: These artificial waterways traverse the city and connect to the Rijn-Schie
    canal. The study measured their bed deposits directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.96a29ab857
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/town_canal.yaml
  locator: Native identity and source attestation
  summary: These artificial waterways traverse the city and connect to the Rijn-Schie
    canal. The study measured their bed deposits directly.
  snapshot_sha256: 9fecb1eae3cbc70bec7145f012c4ce6c8fb600b38f418e84267ae6fb01c12575
  accessed_at: '2026-12-16T01:25:32.822680Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.ewa-online.eu/files/downloads/publications/E-Water_Journal/87_2002_04l.pdf
  locator: Kelderman (2002), Delft field study, Figure 2A–B and ‘Sludge thickness
    measurements’, pp. 5–6. The author supervised the Delft research program.
  summary: The field map and accompanying measurements identify central, inlet-connected
    and pumping-station reaches in the inner city. The survey took place 12 years
    after dredging.
  snapshot_sha256: 4fc6e657c302fda754a4b8949d27c2aab8a2d273d7d6b0a1a6ad8ed0b28cd19f
  accessed_at: '2026-12-16T01:25:32.822680Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/town_canal.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96a29ab857
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/delft-town-canal-sediment/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96a29ab857
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/delft-town-canal-sediment/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/delft-town-canal-sediment/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.96a29ab857
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Spatial pattern of bed sediment thickness in a municipal canal network
  outcome: supported
  summary: The published field map locates the sampling reaches. Measurements made
    every 5–15 m directly support the reported thickness contrasts. Annual sediment
    flux estimates and modelled vessel responses are outside this comparison.
  target_ids:
  - habitatmech:GOLD.96a29ab857
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: delft-town-canal-sediment
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Spatial pattern of bed sediment thickness in a municipal canal network has
    direct field evidence
  description: The published field map locates the sampling reaches. Measurements
    made every 5–15 m directly support the reported thickness contrasts. Annual sediment
    flux estimates and modelled vessel responses are outside this comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.96a29ab857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/town_canal.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field distribution of deposited sediment in the Delft municipal
    canal network.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish the central canals, connected reaches and immediate inlet areas.
  - Keep the survey timing and method and do not assign transport rates or vessel
    speeds from model results.
  target_ids:
  - habitatmech:GOLD.96a29ab857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/town_canal.yaml
    role: Authoritative study graph
limitations:
- This survey measured deposit thickness at one period. It did not track individual
  sediment movements or isolate dredging, currents and vessel passages as causes.
- Site-level field evidence does not establish the origin of the GOLD observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T195847Z-town_canal
  relationship: The prior review documents the source identity and its existing qualifications.
```
