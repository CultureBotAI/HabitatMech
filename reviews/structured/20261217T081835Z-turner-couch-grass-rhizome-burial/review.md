# Deeper burial reduced carbohydrate reserves and new rhizome mass in couch grass

- Review: 20261217T081835Z-turner-couch-grass-rhizome-burial
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:17:05.267011Z
- Finished UTC: 2026-12-17T08:18:35.148786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Deeper planting reduced the carbohydrate remaining in the original couch-grass rhizomes and the dry mass of new rhizomes. At 63 days the 1-inch and 4-inch treatments averaged 0.70 and 0.56 g hydrolysable carbohydrate and 2.36 and 1.13 g of new rhizome dry matter per harvested box section.

## Scope And Provenance

Excavated couch-grass rhizomes from a British arable field replanted into sandy loam in outdoor experimental boxes. The comparison concerns carbohydrate in the originally planted stem fragments and dry mass of newly formed rhizomes at the final harvest.

Selection: The native GOLD plant-rhizome path grounds exactly to the BTO subterranean stem. Original plant material and newly formed rhizomes were separated from roots and shoots for measurement. The earlier ginger study concerns a different field intervention.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| BTO:0001181 | data/habitats/host_associated/rhizome.yaml | generated | rhizome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | BTO:0001181 | The native validation passed. |
| overlay | passed | True | BTO:0001181 | The native validation passed. |
| strict | passed | True | BTO:0001181 | The native validation passed. |

## Scientific And Domain Assessments

### Effects of soil burial on the carbohydrate content and growth of underground couch-grass stems

evidence: supported. Targets: BTO:0001181.

Turner collected couch-grass rhizomes from an arable field near Begbroke Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting depths, three fragment lengths and three shoot-removal treatments. Each section started with 36 inches of total rhizome length. At day 63 the planted rhizomes contained 0.70, 0.65 and 0.56 g hydrolysable carbohydrate per harvested box section at burial depths of 1, 2 and 4 inches, respectively. Table 3 gives these depth means across fragment lengths and shoot-removal regimes, with SE 0.02 g. At day 63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and 1.13 g per harvested section at burial depths of 1, 2 and 4 inches, respectively (Table 5, SE 0.11 g). Differences in initial establishment and subsequent growth both contributed to this endpoint.

## Findings

### F1: The depth experiment measures reserve loss and new growth in separately recovered rhizome tissue

minor / open / confirmed; issue key: turner-couch-grass-rhizome-burial.

Turner collected couch-grass rhizomes from an arable field near Begbroke Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting depths, three fragment lengths and three shoot-removal treatments. Each section started with 36 inches of total rhizome length. At day 63 the planted rhizomes contained 0.70, 0.65 and 0.56 g hydrolysable carbohydrate per harvested box section at burial depths of 1, 2 and 4 inches, respectively. Table 3 gives these depth means across fragment lengths and shoot-removal regimes, with SE 0.02 g. At day 63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and 1.13 g per harvested section at burial depths of 1, 2 and 4 inches, respectively (Table 5, SE 0.11 g). Differences in initial establishment and subsequent growth both contributed to this endpoint.

## Recommended Actions And Acceptance Checks

### ACT1

Add the depth comparison for carbohydrate remaining in planted couch-grass rhizomes and dry mass of newly formed rhizomes at day 63.

- Preserve the existing ginger study and the native rhizome attestation.
- Document the section denominator, three burial depths, two blocks and distinction between original and new rhizome tissue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/rhizome.yaml; Native identity and source attestation | supports | The native GOLD plant-rhizome path grounds exactly to the BTO subterranean stem. Original plant material and newly formed rhizomes were separated from roots and shoots for measurement. The earlier ginger study concerns a different field intervention. |
| E2 | https://doi.org/10.1111/j.1365-3180.1968.tb01434.x; Materials and methods, pp. 300–301 | supports | Turner collected couch-grass rhizomes from an arable field near Begbroke Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting depths, three fragment lengths and three shoot-removal treatments. Each section started with 36 inches of total rhizome length. |
| E3 | https://doi.org/10.1111/j.1365-3180.1968.tb01434.x; Results, Table 3, pp. 302–303 | supports | At day 63 the planted rhizomes contained 0.70, 0.65 and 0.56 g hydrolysable carbohydrate per harvested box section at burial depths of 1, 2 and 4 inches, respectively. Table 3 gives these depth means across fragment lengths and shoot-removal regimes, with SE 0.02 g. |
| E4 | https://doi.org/10.1111/j.1365-3180.1968.tb01434.x; Table 5 and discussion of establishment and new growth, pp. 303–307 | supports | At day 63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and 1.13 g per harvested section at burial depths of 1, 2 and 4 inches, respectively (Table 5, SE 0.11 g). Differences in initial establishment and subsequent growth both contributed to this endpoint. |

## Limits And Additional Notes

- The design had two independently treated boxes per complete treatment combination. One section from each box was harvested at each of three dates. Each day-63 depth mean includes 18 boxes across nine length-by-shoot-removal combinations.
- The two tables report main treatment means and standard errors. The paper describes interactions among the factors. It supplies no pairwise P value for these depth means.
- Table 1 scored a segment as established if an aerial shoot emerged. Survival language in the abstract and discussion does not establish a tissue-viability assay.
- The experiment used soil-filled boxes at one site. The depth comparisons describe the tested fragment lengths and shoot-removal regimes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T081835Z-turner-couch-grass-rhizome-burial
kind: record
repository: CultureBotAI/HabitatMech
title: Deeper burial reduced carbohydrate reserves and new rhizome mass in couch grass
started_at: '2026-12-17T08:17:05.267011Z'
finished_at: '2026-12-17T08:18:35.148786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The complete original tables, design and sampled compartments
    were reviewed. An independent reader checked treatment-level replication, both
    three-depth comparisons, the reported standard errors and the distinction between
    tissue chemistry and shoot emergence.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Deeper planting reduced the carbohydrate remaining in the original couch-grass
  rhizomes and the dry mass of new rhizomes. At 63 days the 1-inch and 4-inch treatments
  averaged 0.70 and 0.56 g hydrolysable carbohydrate and 2.36 and 1.13 g of new rhizome
  dry matter per harvested box section.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/rhizome.yaml
    sha256: 7a493ea0311ea2801afe718a2e53810e7adb6959ddbe4e2a17d0425082d5e94e
    role: target
  - path: reviews/structured/20261211T123807Z-remaining-host-triad-rebased/review.yaml
    sha256: 66182c1ecccd6f371ff8eb4a1011b71ff56001a9bb9fd6fa26e39e7d4d36bd20
    role: context
targets:
- target_id: BTO:0001181
  label: rhizome
  path: data/habitats/host_associated/rhizome.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
scope:
  description: Excavated couch-grass rhizomes from a British arable field replanted
    into sandy loam in outdoor experimental boxes. The comparison concerns carbohydrate
    in the originally planted stem fragments and dry mass of newly formed rhizomes
    at the final harvest.
  selection: The native GOLD plant-rhizome path grounds exactly to the BTO subterranean
    stem. Original plant material and newly formed rhizomes were separated from roots
    and shoots for measurement. The earlier ginger study concerns a different field
    intervention.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - BTO:0001181
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/rhizome.yaml
  locator: Native identity and source attestation
  summary: The native GOLD plant-rhizome path grounds exactly to the BTO subterranean
    stem. Original plant material and newly formed rhizomes were separated from roots
    and shoots for measurement. The earlier ginger study concerns a different field
    intervention.
  snapshot_sha256: 7a493ea0311ea2801afe718a2e53810e7adb6959ddbe4e2a17d0425082d5e94e
  accessed_at: '2026-12-17T08:18:35.148786Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-3180.1968.tb01434.x
  locator: Materials and methods, pp. 300–301
  summary: Turner collected couch-grass rhizomes from an arable field near Begbroke
    Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy
    loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting
    depths, three fragment lengths and three shoot-removal treatments. Each section
    started with 36 inches of total rhizome length.
  snapshot_sha256: 961819e205b2a7863bc45f8ccd5ee3eb55562afbad9d9676bf64e95964ef9a77
  accessed_at: '2026-12-17T08:18:35.148786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-3180.1968.tb01434.x
  locator: Results, Table 3, pp. 302–303
  summary: At day 63 the planted rhizomes contained 0.70, 0.65 and 0.56 g hydrolysable
    carbohydrate per harvested box section at burial depths of 1, 2 and 4 inches,
    respectively. Table 3 gives these depth means across fragment lengths and shoot-removal
    regimes, with SE 0.02 g.
  snapshot_sha256: 961819e205b2a7863bc45f8ccd5ee3eb55562afbad9d9676bf64e95964ef9a77
  accessed_at: '2026-12-17T08:18:35.148786Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-3180.1968.tb01434.x
  locator: Table 5 and discussion of establishment and new growth, pp. 303–307
  summary: At day 63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and
    1.13 g per harvested section at burial depths of 1, 2 and 4 inches, respectively
    (Table 5, SE 0.11 g). Differences in initial establishment and subsequent growth
    both contributed to this endpoint.
  snapshot_sha256: 961819e205b2a7863bc45f8ccd5ee3eb55562afbad9d9676bf64e95964ef9a77
  accessed_at: '2026-12-17T08:18:35.148786Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/rhizome.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/turner-couch-grass-rhizome-burial/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/turner-couch-grass-rhizome-burial/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/turner-couch-grass-rhizome-burial/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - BTO:0001181
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of soil burial on the carbohydrate content and growth of underground
    couch-grass stems
  outcome: supported
  summary: Turner collected couch-grass rhizomes from an arable field near Begbroke
    Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy
    loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting
    depths, three fragment lengths and three shoot-removal treatments. Each section
    started with 36 inches of total rhizome length. At day 63 the planted rhizomes
    contained 0.70, 0.65 and 0.56 g hydrolysable carbohydrate per harvested box section
    at burial depths of 1, 2 and 4 inches, respectively. Table 3 gives these depth
    means across fragment lengths and shoot-removal regimes, with SE 0.02 g. At day
    63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and 1.13 g per harvested
    section at burial depths of 1, 2 and 4 inches, respectively (Table 5, SE 0.11
    g). Differences in initial establishment and subsequent growth both contributed
    to this endpoint.
  target_ids:
  - BTO:0001181
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: turner-couch-grass-rhizome-burial
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The depth experiment measures reserve loss and new growth in separately recovered
    rhizome tissue
  description: Turner collected couch-grass rhizomes from an arable field near Begbroke
    Hill, England. In June 1966 the pieces were planted 1, 2 or 4 inches deep in sandy
    loam in outdoor boxes. Two blocks each contained 27 boxes for the three planting
    depths, three fragment lengths and three shoot-removal treatments. Each section
    started with 36 inches of total rhizome length. At day 63 the planted rhizomes
    contained 0.70, 0.65 and 0.56 g hydrolysable carbohydrate per harvested box section
    at burial depths of 1, 2 and 4 inches, respectively. Table 3 gives these depth
    means across fragment lengths and shoot-removal regimes, with SE 0.02 g. At day
    63 the dry mass of newly formed rhizomes averaged 2.36, 2.11 and 1.13 g per harvested
    section at burial depths of 1, 2 and 4 inches, respectively (Table 5, SE 0.11
    g). Differences in initial establishment and subsequent growth both contributed
    to this endpoint.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - BTO:0001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the depth comparison for carbohydrate remaining in planted couch-grass
    rhizomes and dry mass of newly formed rhizomes at day 63.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing ginger study and the native rhizome attestation.
  - Document the section denominator, three burial depths, two blocks and distinction
    between original and new rhizome tissue.
  target_ids:
  - BTO:0001181
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rhizome.yaml
    role: Authoritative study graph
limitations:
- The design had two independently treated boxes per complete treatment combination.
  One section from each box was harvested at each of three dates. Each day-63 depth
  mean includes 18 boxes across nine length-by-shoot-removal combinations.
- The two tables report main treatment means and standard errors. The paper describes
  interactions among the factors. It supplies no pairwise P value for these depth
  means.
- Table 1 scored a segment as established if an aerial shoot emerged. Survival language
  in the abstract and discussion does not establish a tissue-viability assay.
- The experiment used soil-filled boxes at one site. The depth comparisons describe
  the tested fragment lengths and shoot-removal regimes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123807Z-remaining-host-triad-rebased
  relationship: follows_up
```
