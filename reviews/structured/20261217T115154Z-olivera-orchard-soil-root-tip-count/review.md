# Root-tip counts in the Spanish truffle orchard irrigation experiment

- Review: 20261217T115154Z-olivera-orchard-soil-root-tip-count
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:49:37.831660Z
- Finished UTC: 2026-12-17T11:51:54.313469Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Olivera and colleagues counted root tips colonized by Tuber melanosporum on each excavated seedling. Their May–July irrigation comparison increased that count, whereas the relative abundance of T. melanosporum showed no irrigation effect.

## Scope And Provenance

The first graph and the morphological endpoint in the Spanish orchard trial.

Selection: The native owner represents truffle orchard soil. Olivera et al. recovered roots of planted oak seedlings from five experimental orchard blocks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f2315877e81ce6b46491d9cb8c5156c55f07705e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.308838e7f5 | The native validation passed. |

## Scientific And Domain Assessments

### Taxon identity and colonized-tip count per seedling

evidence: supported. Targets: habitatmech:GOLD.308838e7f5.

Olivera and colleagues counted root tips colonized by Tuber melanosporum on each excavated seedling. Their May–July irrigation comparison increased that count, whereas the relative abundance of T. melanosporum showed no irrigation effect.

## Findings

### F1: The root-tip count is represented as a community process

minor / open / confirmed; issue key: olivera-orchard-soil-root-tip-count.

The response measures anatomically identified tips colonized by one fungal species. The native community-process type obscures the organism and the measured quantity.

## Recommended Actions And Acceptance Checks

### ACT1

Identify the truffle species as the response taxon and specify the absolute root-tip count per seedling in the irrigation edge.

- Represent the identified fungal species and preserve the absolute count per seedling in the edge.
- Preserve every evidence note including the null relative-abundance result, both other studies and earlier history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/truffle_orchard.yaml; First graph, irrigation response and endpoint node. | supports | The graph links the irrigation treatment to a number of colonized root tips encoded with the community-process type. |
| E2 | https://doi.org/10.1007/s00572-013-0545-4; Original Methods, root-tip identification and enumeration. Results and Figure 1 on original PDF page 6. | supports | Olivera and colleagues counted root tips colonized by Tuber melanosporum on each excavated seedling. Their May–July irrigation comparison increased that count, whereas the relative abundance of T. melanosporum showed no irrigation effect. |

## Limits And Additional Notes

- Independent experimental units are not individual root tips. The absolute count conveys neither fungal biomass nor fruiting-body yield.
- The authors did not specify random allocation of the irrigation treatments or a multiplicity correction for the pairwise comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T115154Z-olivera-orchard-soil-root-tip-count
kind: record
repository: CultureBotAI/HabitatMech
title: Root-tip counts in the Spanish truffle orchard irrigation experiment
started_at: '2026-12-17T11:49:37.831660Z'
finished_at: '2026-12-17T11:51:54.313469Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked root-tip enumeration, the May–July contrast and its
    relative-abundance comparison against the original PDF and Figure 1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Olivera and colleagues counted root tips colonized by Tuber melanosporum
  on each excavated seedling. Their May–July irrigation comparison increased that
  count, whereas the relative abundance of T. melanosporum showed no irrigation effect.
source:
  git_revision: f2315877e81ce6b46491d9cb8c5156c55f07705e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: 3a72898745036c1440a8c554f082e3efeeb0d1ea3dcdff5b1b9f2be9ec38e683
    role: target
  - path: reviews/structured/20261211T000523Z-truffle-orchard-soil-applied-field-graphs/review.yaml
    sha256: aae4b1c06423569b6e15f0b10af450644350508e9c4897424ae0350611857fdb
    role: context
  - path: reviews/structured/20261216T121946Z-french-truffle-orchard-soil-water/review.yaml
    sha256: fbb55bd5c4fefe6403e763a833fb1dda0e6beabdcb74dc69927c48fa506fe9b4
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.308838e7f5
  label: truffle orchard soil
  path: data/habitats/terrestrial/truffle_orchard.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
scope:
  description: The first graph and the morphological endpoint in the Spanish orchard
    trial.
  selection: The native owner represents truffle orchard soil. Olivera et al. recovered
    roots of planted oak seedlings from five experimental orchard blocks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/truffle_orchard.yaml
  locator: First graph, irrigation response and endpoint node.
  summary: The graph links the irrigation treatment to a number of colonized root
    tips encoded with the community-process type.
  snapshot_sha256: 3a72898745036c1440a8c554f082e3efeeb0d1ea3dcdff5b1b9f2be9ec38e683
  accessed_at: '2026-12-17T11:51:54.313469Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s00572-013-0545-4
  locator: Original Methods, root-tip identification and enumeration. Results and
    Figure 1 on original PDF page 6.
  summary: Olivera and colleagues counted root tips colonized by Tuber melanosporum
    on each excavated seedling. Their May–July irrigation comparison increased that
    count, whereas the relative abundance of T. melanosporum showed no irrigation
    effect.
  snapshot_sha256: 069c49fea8b04c0e0380c7873e384a157041f09bb3db62d889e87c97bff926f9
  accessed_at: '2026-12-17T11:51:54.313469Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/truffle_orchard.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/olivera-orchard-soil-root-tip-count/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/olivera-orchard-soil-root-tip-count/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-lake-brown-salt-crust-c384/.temp/olivera-orchard-soil-root-tip-count/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Taxon identity and colonized-tip count per seedling
  outcome: supported
  summary: Olivera and colleagues counted root tips colonized by Tuber melanosporum
    on each excavated seedling. Their May–July irrigation comparison increased that
    count, whereas the relative abundance of T. melanosporum showed no irrigation
    effect.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: olivera-orchard-soil-root-tip-count
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The root-tip count is represented as a community process
  description: The response measures anatomically identified tips colonized by one
    fungal species. The native community-process type obscures the organism and the
    measured quantity.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify the truffle species as the response taxon and specify the
    absolute root-tip count per seedling in the irrigation edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Represent the identified fungal species and preserve the absolute count per seedling
    in the edge.
  - Preserve every evidence note including the null relative-abundance result, both
    other studies and earlier history.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/truffle_orchard.yaml
    role: Authoritative study graph
limitations:
- Independent experimental units are not individual root tips. The absolute count
  conveys neither fungal biomass nor fruiting-body yield.
- The authors did not specify random allocation of the irrigation treatments or a
  multiplicity correction for the pairwise comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T000523Z-truffle-orchard-soil-applied-field-graphs
  relationship: follows_up
```
