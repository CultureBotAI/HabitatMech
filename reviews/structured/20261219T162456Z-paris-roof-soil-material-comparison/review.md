# Materials compared in the Paris green-roof soil study

- Review: 20261219T162456Z-paris-roof-soil-material-comparison
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T16:23:09.518123Z
- Finished UTC: 2026-12-19T16:24:56.769687Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Table 4 compares the original green-waste compost with the upper soil layer of three planted roof beds sampled after two and five years. Organic carbon, bulk density and cation exchange capacity are the physical and chemical variables measured across these materials.

## Scope And Provenance

The material comparison in the Paris roof-bed study.

Selection: The Paris graph covers three planted beds built from green-waste compost over crushed wood.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f768c2a0265f185dfafb4360f60364d61369958e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5d6193a7b8 | The native validation passed. |

## Scientific And Domain Assessments

### Compost parent material and upper-layer roof soil

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

Table 4 compares the original green-waste compost with the upper soil layer of three planted roof beds sampled after two and five years. Organic carbon, bulk density and cation exchange capacity are the physical and chemical variables measured across these materials.

## Findings

### F1: The Paris roof-soil graph types a set of sampled materials as a physicochemical variable

minor / open / confirmed; issue key: paris-roof-soil-material-comparison.

Table 4 compares the original green-waste compost with the upper soil layer of three planted roof beds sampled after two and five years. Organic carbon, bulk density and cation exchange capacity are the physical and chemical variables measured across these materials.

## Recommended Actions And Acceptance Checks

### ACT1

Identify the parent compost and the upper-layer soil sampled at two dates as the materials compared.

- The comparison node describes the sampled materials and the three reported properties keep their measurement type.
- Retain all graph and edge identifiers, all evidence objects, all quantitative results and all other graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Paris study, paris_roof_stage | supports | The existing node groups parent compost and sampling years. |
| E2 | https://doi.org/10.3390/ijerph17093210; Methods, bed design and sampling intervals, and Table 4 | supports | Table 4 compares the original green-waste compost with the upper soil layer of three planted roof beds sampled after two and five years. Organic carbon, bulk density and cation exchange capacity are the physical and chemical variables measured across these materials. |
| E3 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, HABITAT and ENVIRONMENTAL_PARAMETER | supports | Sampled environmental materials and measured physicochemical variables have distinct graph roles. |

## Limits And Additional Notes

- Annual additions of fresh compost restored bed height. Changes between the two soil sampling dates cannot isolate aging of a closed batch of compost.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T162456Z-paris-roof-soil-material-comparison
kind: record
repository: CultureBotAI/HabitatMech
title: Materials compared in the Paris green-roof soil study
started_at: '2026-12-19T16:23:09.518123Z'
finished_at: '2026-12-19T16:24:56.769687Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Rechecked the material identities and Table 4 values against
    the original article, the preserved independent reading and the schema.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Table 4 compares the original green-waste compost with the upper soil layer
  of three planted roof beds sampled after two and five years. Organic carbon, bulk
  density and cation exchange capacity are the physical and chemical variables measured
  across these materials.
source:
  git_revision: f768c2a0265f185dfafb4360f60364d61369958e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 4ac532ca066062c9487341b7551d2b5567a375318b78a5d55ac4fb1e9533c2ee
    role: target
  - path: reviews/structured/20261217T065115Z-paris-rooftop-compost-soil/review.yaml
    sha256: f9a1739c0c2852bf691070aaf4f0775464b2f6c6ff4a9776e0ab62e689debb80
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  label: green roof soil
  path: data/habitats/terrestrial/green_roof.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
scope:
  description: The material comparison in the Paris roof-bed study.
  selection: The Paris graph covers three planted beds built from green-waste compost
    over crushed wood.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Paris study, paris_roof_stage
  summary: The existing node groups parent compost and sampling years.
  snapshot_sha256: 4ac532ca066062c9487341b7551d2b5567a375318b78a5d55ac4fb1e9533c2ee
  accessed_at: '2026-12-19T16:24:56.769687Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph17093210
  locator: Methods, bed design and sampling intervals, and Table 4
  summary: Table 4 compares the original green-waste compost with the upper soil layer
    of three planted roof beds sampled after two and five years. Organic carbon, bulk
    density and cation exchange capacity are the physical and chemical variables measured
    across these materials.
  snapshot_sha256: 278bc7a7870e76fe6def21e875b448e8c9773e3548a5d4651b386de775c14f90
  accessed_at: '2026-12-19T16:24:56.769687Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, HABITAT and ENVIRONMENTAL_PARAMETER
  summary: Sampled environmental materials and measured physicochemical variables
    have distinct graph roles.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-19T16:24:56.769687Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/paris-roof-soil-material-comparison/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/paris-roof-soil-material-comparison/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/paris-roof-soil-material-comparison/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Compost parent material and upper-layer roof soil
  outcome: supported
  summary: Table 4 compares the original green-waste compost with the upper soil layer
    of three planted roof beds sampled after two and five years. Organic carbon, bulk
    density and cation exchange capacity are the physical and chemical variables measured
    across these materials.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: paris-roof-soil-material-comparison
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The Paris roof-soil graph types a set of sampled materials as a physicochemical
    variable
  description: Table 4 compares the original green-waste compost with the upper soil
    layer of three planted roof beds sampled after two and five years. Organic carbon,
    bulk density and cation exchange capacity are the physical and chemical variables
    measured across these materials.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify the parent compost and the upper-layer soil sampled at two
    dates as the materials compared.
  finding_ids:
  - F1
  acceptance_checks:
  - The comparison node describes the sampled materials and the three reported properties
    keep their measurement type.
  - Retain all graph and edge identifiers, all evidence objects, all quantitative
    results and all other graphs.
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative study graph
limitations:
- Annual additions of fresh compost restored bed height. Changes between the two soil
  sampling dates cannot isolate aging of a closed batch of compost.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T065115Z-paris-rooftop-compost-soil
  relationship: follows_up
```
