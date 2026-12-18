# Burial soil and damage to prepared dove long bones in the Lower Rio Grande Valley

- Review: 20261218T193223Z-lower-rio-grande-valley-soil-burial-and-dove-bone-damage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:31:01.342107Z
- Finished UTC: 2026-12-18T19:32:23.835908Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Benito soil had damage in all recovered bones, including all five ulnae. The original report gives different assignments for the other two soil totals in Table 2 and section 4.2.

## Scope And Provenance

The original soil-burial graph and the remaining physically scored outcomes from the same experiment.

Selection: GOLD ecosystems 7506 and 7507 identify skeletonized avian remains. Prepared long bones from Zenaida asiatica represent the experimental material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 05ba4506ecc7375e0c19a0248781ea4fab390a66.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ab6354f42c | data/habitats/host_associated/skeletonized_remains__25008b61.yaml | generated | skeletonized avian remains |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ab6354f42c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ab6354f42c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ab6354f42c | The native validation passed. |

## Scientific And Domain Assessments

### Damage to recovered ulnae and all long bones across three soil treatments

evidence: supported. Targets: habitatmech:GOLD.ab6354f42c.

Table 2, ulna row. After burial, 5 of 5 ulnae were damaged in Benito sandy clay, 1 of 6 in Hidalgo sandy clay loam and 2 of 6 in Falfurrias loamy sand. Counts refer to individual bones. Bones could share a donor or container. Table 2 gives 25/25 damaged long bones in Benito, 15/23 in Hidalgo and 14/22 in Falfurrias when the five element rows are summed. Section 4.2 assigns 14/22 to Hidalgo and 15/23 to Falfurrias. Both give 54/70 overall and complete damage in Benito. The element mix and several soil properties differed among treatments.

## Findings

### F1: The original graph covers the radius comparison and omits two independently reported outcomes

minor / open / confirmed; issue key: lower-rio-grande-valley-soil-burial-and-dove-bone-damage.

The Benito soil had damage in all recovered bones, including all five ulnae. The original report gives different assignments for the other two soil totals in Table 2 and section 4.2.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the existing burial comparison with the ulna counts and the pooled damage outcome. Preserve both published assignments of the pooled counts and the original radius edges.

- Recalculate the soil totals from the five rows of Table 2.
- Check the ulna row and both soil assignments against section 4.2.
- Verify all three existing edges and four nodes are unchanged.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1016/j.quaint.2021.01.014; Table 2, ulna row | supports | Table 2, ulna row. After burial, 5 of 5 ulnae were damaged in Benito sandy clay, 1 of 6 in Hidalgo sandy clay loam and 2 of 6 in Falfurrias loamy sand. Counts refer to individual bones. Bones could share a donor or container. |
| E2 | https://doi.org/10.1016/j.quaint.2021.01.014; Table 2, five element rows and Results section 4.2 | supports | Table 2 gives 25/25 damaged long bones in Benito, 15/23 in Hidalgo and 14/22 in Falfurrias when the five element rows are summed. Section 4.2 assigns 14/22 to Hidalgo and 15/23 to Falfurrias. Both give 54/70 overall and complete damage in Benito. The element mix and several soil properties differed among treatments. |
| E3 | reviews/structured/20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal/review.yaml; Prior scientific review of the same experiment | supports | The existing evidentiary comparison covers prepared dove radii. |

## Limits And Additional Notes

- Fifteen doves supplied the specimens. Like elements could share one of 39 containers. The observations count bones and cannot establish independent donor or container effects.
- Clay, permeability and composition varied together. The experiment assessed physical damage and did not isolate a microbial mechanism.
- The two lower-damage soils have transposed pooled counts between Table 2 and the narrative. Individual ulna and radius counts are taken directly from their respective table rows.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T193223Z-lower-rio-grande-valley-soil-burial-and-dove-bone-damage
kind: record
repository: CultureBotAI/HabitatMech
title: Burial soil and damage to prepared dove long bones in the Lower Rio Grande
  Valley
started_at: '2026-12-18T19:31:01.342107Z'
finished_at: '2026-12-18T19:32:23.835908Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Transcribed five rows of the original table and compared the
    eight column totals with the Results. Checked the experimental unit, the native
    avian identity and the three earlier reviews.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Benito soil had damage in all recovered bones, including all five ulnae.
  The original report gives different assignments for the other two soil totals in
  Table 2 and section 4.2.
source:
  git_revision: 05ba4506ecc7375e0c19a0248781ea4fab390a66
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
    sha256: 8243717d64ddb6b41f29112d36caa353ff0f03bfcacb6e9759a188360de5ccd4
    role: target
  - path: reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml
    sha256: 02bf2a3952c359e7a87e4c82b23da81542a536ff62d835eed492258c7988aeae
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal/review.yaml
    sha256: 5412c13fb942411ae837ed4715d6c921eb4752d15c96ea22ee0f83a0421927f6
    role: context
targets:
- target_id: habitatmech:GOLD.ab6354f42c
  label: skeletonized avian remains
  path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Authoritative study graph
scope:
  description: The original soil-burial graph and the remaining physically scored
    outcomes from the same experiment.
  selection: GOLD ecosystems 7506 and 7507 identify skeletonized avian remains. Prepared
    long bones from Zenaida asiatica represent the experimental material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ab6354f42c
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1016/j.quaint.2021.01.014
  locator: Table 2, ulna row
  summary: Table 2, ulna row. After burial, 5 of 5 ulnae were damaged in Benito sandy
    clay, 1 of 6 in Hidalgo sandy clay loam and 2 of 6 in Falfurrias loamy sand. Counts
    refer to individual bones. Bones could share a donor or container.
  snapshot_sha256: c00cfaf03d329af203e1b1d124f6a4489038b2f5ac383d21a8101848d30bdfb1
  accessed_at: '2026-12-18T19:32:23.835908Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.quaint.2021.01.014
  locator: Table 2, five element rows and Results section 4.2
  summary: Table 2 gives 25/25 damaged long bones in Benito, 15/23 in Hidalgo and
    14/22 in Falfurrias when the five element rows are summed. Section 4.2 assigns
    14/22 to Hidalgo and 15/23 to Falfurrias. Both give 54/70 overall and complete
    damage in Benito. The element mix and several soil properties differed among treatments.
  snapshot_sha256: c00cfaf03d329af203e1b1d124f6a4489038b2f5ac383d21a8101848d30bdfb1
  accessed_at: '2026-12-18T19:32:23.835908Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal/review.yaml
  locator: Prior scientific review of the same experiment
  summary: The existing evidentiary comparison covers prepared dove radii.
  snapshot_sha256: 5412c13fb942411ae837ed4715d6c921eb4752d15c96ea22ee0f83a0421927f6
  accessed_at: '2026-12-18T19:32:23.835908Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/lower-rio-grande-valley-soil-burial-and-dove-bone-damage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/lower-rio-grande-valley-soil-burial-and-dove-bone-damage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/lower-rio-grande-valley-soil-burial-and-dove-bone-damage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Damage to recovered ulnae and all long bones across three soil treatments
  outcome: supported
  summary: Table 2, ulna row. After burial, 5 of 5 ulnae were damaged in Benito sandy
    clay, 1 of 6 in Hidalgo sandy clay loam and 2 of 6 in Falfurrias loamy sand. Counts
    refer to individual bones. Bones could share a donor or container. Table 2 gives
    25/25 damaged long bones in Benito, 15/23 in Hidalgo and 14/22 in Falfurrias when
    the five element rows are summed. Section 4.2 assigns 14/22 to Hidalgo and 15/23
    to Falfurrias. Both give 54/70 overall and complete damage in Benito. The element
    mix and several soil properties differed among treatments.
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: lower-rio-grande-valley-soil-burial-and-dove-bone-damage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The original graph covers the radius comparison and omits two independently
    reported outcomes
  description: The Benito soil had damage in all recovered bones, including all five
    ulnae. The original report gives different assignments for the other two soil
    totals in Table 2 and section 4.2.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the existing burial comparison with the ulna counts and the
    pooled damage outcome. Preserve both published assignments of the pooled counts
    and the original radius edges.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate the soil totals from the five rows of Table 2.
  - Check the ulna row and both soil assignments against section 4.2.
  - Verify all three existing edges and four nodes are unchanged.
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Authoritative study graph
limitations:
- Fifteen doves supplied the specimens. Like elements could share one of 39 containers.
  The observations count bones and cannot establish independent donor or container
  effects.
- Clay, permeability and composition varied together. The experiment assessed physical
  damage and did not isolate a microbial mechanism.
- The two lower-damage soils have transposed pooled counts between Table 2 and the
  narrative. Individual ulna and radius counts are taken directly from their respective
  table rows.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal
  relationship: follows_up
```
