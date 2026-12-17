# Node types for the Avdat soil water and bacterial assemblage observations

- Review: 20261217T111446Z-avdat-soil-node-types
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:13:10.316125Z
- Finished UTC: 2026-12-17T11:14:46.652302Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 2 measures gravimetric water content. Figure 4 characterizes the sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness. Neither community composition turnover nor a process rate is determined by the richness and evenness comparison.

## Scope And Provenance

Two node types and the community label in the Avdat simulated-rain study.

Selection: The last graph in the desert soil overlay documents the Avdat laboratory rainfall study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bbaedc51fc0994551c793b17dc7c237d7fcd3a89.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### Representation of a measured soil parameter and assayed assemblage

evidence: supported. Targets: habitatmech:GOLD.e2cd238930.

Figure 2 measures gravimetric water content. Figure 4 characterizes the sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness. Neither community composition turnover nor a process rate is determined by the richness and evenness comparison.

## Findings

### F1: Two Avdat observations used exposure and process types

minor / open / confirmed; issue key: avdat-soil-node-types.

Figure 2 measures gravimetric water content. Figure 4 characterizes the sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness. Neither community composition turnover nor a process rate is determined by the richness and evenness comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Represent measured water content as an environmental parameter and the assayed bacterial assemblage as a community.

- Keep all four existing graph IDs and every edge, citation, numeric observation and predicate.
- Change only the water node type and the bacterial assemblage node type and label.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; Avdat study, its soil water and sequence-richness nodes | supports | The existing graph classifies measured water as an exposure and an observed assemblage statistic as a process. |
| E2 | https://doi.org/10.3389/fmicb.2017.01078; Figures 2B and 4, soil water and bacterial community diversity | supports | Figure 2 measures gravimetric water content. Figure 4 characterizes the sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness. Neither community composition turnover nor a process rate is determined by the richness and evenness comparison. |
| E3 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, ENVIRONMENTAL_PARAMETER and COMMUNITY | supports | An environmental parameter can describe a physicochemical property of soil, while a community is the assemblage sampled. |

## Limits And Additional Notes

- The day-21 comparison describes three columns per rain condition and carries no day-specific hypothesis test.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T111446Z-avdat-soil-node-types
kind: record
repository: CultureBotAI/HabitatMech
title: Node types for the Avdat soil water and bacterial assemblage observations
started_at: '2026-12-17T11:13:10.316125Z'
finished_at: '2026-12-17T11:14:46.652302Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked both node labels against the native schema definitions,
    publication figures and the original saved review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 2 measures gravimetric water content. Figure 4 characterizes the sampled
  bacterial assemblage by observed RNA sequence-cluster richness and evenness. Neither
  community composition turnover nor a process rate is determined by the richness
  and evenness comparison.
source:
  git_revision: bbaedc51fc0994551c793b17dc7c237d7fcd3a89
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: bb0eb41c2822367e3eea169b2b4254a8e20a4834d3f657f3145ec10ff3fb354a
    role: target
  - path: reviews/structured/20261217T110203Z-avdat-desert-soil-hydration/review.yaml
    sha256: 36e355952c6d2f0432bb471339d992e34c114bb41835c3b2dfd78a0184c1b619
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: Two node types and the community label in the Avdat simulated-rain
    study.
  selection: The last graph in the desert soil overlay documents the Avdat laboratory
    rainfall study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Avdat study, its soil water and sequence-richness nodes
  summary: The existing graph classifies measured water as an exposure and an observed
    assemblage statistic as a process.
  snapshot_sha256: bb0eb41c2822367e3eea169b2b4254a8e20a4834d3f657f3145ec10ff3fb354a
  accessed_at: '2026-12-17T11:14:46.652302Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.01078
  locator: Figures 2B and 4, soil water and bacterial community diversity
  summary: Figure 2 measures gravimetric water content. Figure 4 characterizes the
    sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness.
    Neither community composition turnover nor a process rate is determined by the
    richness and evenness comparison.
  snapshot_sha256: 5be06f1c551b5591ed678fbbb3087258a522b2bb420dc21a59a53fc9f2a40fde
  accessed_at: '2026-12-17T11:14:46.652302Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, ENVIRONMENTAL_PARAMETER and COMMUNITY
  summary: An environmental parameter can describe a physicochemical property of soil,
    while a community is the assemblage sampled.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-17T11:14:46.652302Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-soil-node-types/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-soil-node-types/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/avdat-soil-node-types/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Representation of a measured soil parameter and assayed assemblage
  outcome: supported
  summary: Figure 2 measures gravimetric water content. Figure 4 characterizes the
    sampled bacterial assemblage by observed RNA sequence-cluster richness and evenness.
    Neither community composition turnover nor a process rate is determined by the
    richness and evenness comparison.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: avdat-soil-node-types
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Two Avdat observations used exposure and process types
  description: Figure 2 measures gravimetric water content. Figure 4 characterizes
    the sampled bacterial assemblage by observed RNA sequence-cluster richness and
    evenness. Neither community composition turnover nor a process rate is determined
    by the richness and evenness comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent measured water content as an environmental parameter and
    the assayed bacterial assemblage as a community.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep all four existing graph IDs and every edge, citation, numeric observation
    and predicate.
  - Change only the water node type and the bacterial assemblage node type and label.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- The day-21 comparison describes three columns per rain condition and carries no
  day-specific hypothesis test.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T110203Z-avdat-desert-soil-hydration
  relationship: follows_up
```
