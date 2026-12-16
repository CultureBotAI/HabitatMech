# Soil moisture and clay content in relation to soil adhering to harvested potato tubers

- Review: 20261216T141112Z-belgian-potato-tuber-adhering-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:09:30.475416Z
- Finished UTC: 2026-12-16T14:11:12.911837Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across mechanized harvests in Belgian potato fields, wetter ridge soil and greater clay content each predicted a higher dry mass of soil remaining on tubers per unit net potato mass.

## Scope And Provenance

Soil attached to harvested potato stem tubers after loose clods and stones were removed.

Selection: The native record includes soil adhering to an underground stem tuber. The authors measured this fraction separately on field-grown potato tubers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.61fa6361ee | data/habitats/host_associated/soil__ecf8b046.yaml | generated | stem tuber-associated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.61fa6361ee | The native validation passed. |

## Scientific And Domain Assessments

### Physical adhesion of soil to potato stem tubers at harvest

evidence: supported. Targets: habitatmech:GOLD.61fa6361ee.

Ruysschaert and colleagues sampled mechanized potato harvests on 29 field plots in Belgium. They removed loose clods and stones, washed the tubers, and estimated the dry mass of adhering soil per unit net potato mass. They measured gravimetric water content and texture in the ridges. Across 48 sampling observations with the adhering fraction measured, wetter ridge soil was associated with more dry soil attached per unit net potato mass. The simple linear regression gave R² = 0.51 and P &lt; 0.0001. Ridge soil with a higher clay percentage was also associated with more adhering dry soil per unit net potato mass in a separate simple regression (48 observations, R² = 0.15, P = 0.007).

## Findings

### F1: Moisture and clay content each predict the mass of soil retained on field-harvested potato tubers

minor / open / confirmed; issue key: belgian-potato-tuber-adhering-soil.

Ruysschaert and colleagues sampled mechanized potato harvests on 29 field plots in Belgium. They removed loose clods and stones, washed the tubers, and estimated the dry mass of adhering soil per unit net potato mass. They measured gravimetric water content and texture in the ridges. Across 48 sampling observations with the adhering fraction measured, wetter ridge soil was associated with more dry soil attached per unit net potato mass. The simple linear regression gave R² = 0.51 and P &lt; 0.0001. Ridge soil with a higher clay percentage was also associated with more adhering dry soil per unit net potato mass in a separate simple regression (48 observations, R² = 0.15, P = 0.007).

## Recommended Actions And Acceptance Checks

### ACT1

Add the field associations for adhering soil, with the response denominator and regression sample counts.

- Check the dry adhering fraction against equation 5.2 and the sampling methods.
- Verify effect direction, sample count, R² and P in equations 1 and 4 of Table 5.5.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/soil__ecf8b046.yaml; Native identity and source attestation | supports | The native record includes soil adhering to an underground stem tuber. The authors measured this fraction separately on field-grown potato tubers. |
| E2 | https://doi.org/10.1016/j.still.2005.02.016; Chapter 5 reprints the primary article. Section 5.3, Table 5.1 and equation 5.2 distinguish soil on tubers from loose clods. | supports | Ruysschaert and colleagues sampled mechanized potato harvests on 29 field plots in Belgium. They removed loose clods and stones, washed the tubers, and estimated the dry mass of adhering soil per unit net potato mass. They measured gravimetric water content and texture in the ridges. |
| E3 | https://doi.org/10.1016/j.still.2005.02.016; Chapter 5, Table 5.5, regressions 1 and 4. Both responses use dry adhering soil mass divided by net potato mass. | supports | Across 48 sampling observations with the adhering fraction measured, wetter ridge soil was associated with more dry soil attached per unit net potato mass. The simple linear regression gave R² = 0.51 and P &lt; 0.0001. Ridge soil with a higher clay percentage was also associated with more adhering dry soil per unit net potato mass in a separate simple regression (48 observations, R² = 0.15, P = 0.007). |

## Limits And Additional Notes

- The regressions were univariate. Some plots were sampled repeatedly, and the harvest observations do not isolate the independent causal effect of either predictor.
- The endpoint excludes rocks and loose soil clods and refers to mechanically harvested potato tubers in the sampled fields.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T141112Z-belgian-potato-tuber-adhering-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture and clay content in relation to soil adhering to harvested potato
  tubers
started_at: '2026-12-16T14:09:30.475416Z'
finished_at: '2026-12-16T14:11:12.911837Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the operational soil fraction, water correction, crop-mass
    denominator and two regressions to the primary article as reproduced in the lead
    author's doctoral thesis.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across mechanized harvests in Belgian potato fields, wetter ridge soil and
  greater clay content each predicted a higher dry mass of soil remaining on tubers
  per unit net potato mass.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/soil__ecf8b046.yaml
    sha256: d140795893c37b05afaf9c5e5a379d3c298d6135570fd5654b10d04a1abde283
    role: target
  - path: reviews/structured/20261211T123547Z-stem-tuber-soil-graph-rebased/review.yaml
    sha256: aab8d18ff82d222836ec66d8eb387dbaf574b8b6a4aecca54cc12a7d513919fe
    role: context
targets:
- target_id: habitatmech:GOLD.61fa6361ee
  label: stem tuber-associated soil
  path: data/habitats/host_associated/soil__ecf8b046.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
scope:
  description: Soil attached to harvested potato stem tubers after loose clods and
    stones were removed.
  selection: The native record includes soil adhering to an underground stem tuber.
    The authors measured this fraction separately on field-grown potato tubers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.61fa6361ee
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/soil__ecf8b046.yaml
  locator: Native identity and source attestation
  summary: The native record includes soil adhering to an underground stem tuber.
    The authors measured this fraction separately on field-grown potato tubers.
  snapshot_sha256: d140795893c37b05afaf9c5e5a379d3c298d6135570fd5654b10d04a1abde283
  accessed_at: '2026-12-16T14:11:12.911837Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2005.02.016
  locator: Chapter 5 reprints the primary article. Section 5.3, Table 5.1 and equation
    5.2 distinguish soil on tubers from loose clods.
  summary: Ruysschaert and colleagues sampled mechanized potato harvests on 29 field
    plots in Belgium. They removed loose clods and stones, washed the tubers, and
    estimated the dry mass of adhering soil per unit net potato mass. They measured
    gravimetric water content and texture in the ridges.
  snapshot_sha256: 08529a9e6d08a100585dcc75326e62f1f9520d4617f920e15422eb7bfbb99c47
  accessed_at: '2026-12-16T14:11:12.911837Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2005.02.016
  locator: Chapter 5, Table 5.5, regressions 1 and 4. Both responses use dry adhering
    soil mass divided by net potato mass.
  summary: Across 48 sampling observations with the adhering fraction measured, wetter
    ridge soil was associated with more dry soil attached per unit net potato mass.
    The simple linear regression gave R² = 0.51 and P < 0.0001. Ridge soil with a
    higher clay percentage was also associated with more adhering dry soil per unit
    net potato mass in a separate simple regression (48 observations, R² = 0.15, P
    = 0.007).
  snapshot_sha256: 08529a9e6d08a100585dcc75326e62f1f9520d4617f920e15422eb7bfbb99c47
  accessed_at: '2026-12-16T14:11:12.911837Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/soil__ecf8b046.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/belgian-potato-tuber-adhering-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/belgian-potato-tuber-adhering-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/belgian-potato-tuber-adhering-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical adhesion of soil to potato stem tubers at harvest
  outcome: supported
  summary: Ruysschaert and colleagues sampled mechanized potato harvests on 29 field
    plots in Belgium. They removed loose clods and stones, washed the tubers, and
    estimated the dry mass of adhering soil per unit net potato mass. They measured
    gravimetric water content and texture in the ridges. Across 48 sampling observations
    with the adhering fraction measured, wetter ridge soil was associated with more
    dry soil attached per unit net potato mass. The simple linear regression gave
    R² = 0.51 and P < 0.0001. Ridge soil with a higher clay percentage was also associated
    with more adhering dry soil per unit net potato mass in a separate simple regression
    (48 observations, R² = 0.15, P = 0.007).
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: belgian-potato-tuber-adhering-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Moisture and clay content each predict the mass of soil retained on field-harvested
    potato tubers
  description: Ruysschaert and colleagues sampled mechanized potato harvests on 29
    field plots in Belgium. They removed loose clods and stones, washed the tubers,
    and estimated the dry mass of adhering soil per unit net potato mass. They measured
    gravimetric water content and texture in the ridges. Across 48 sampling observations
    with the adhering fraction measured, wetter ridge soil was associated with more
    dry soil attached per unit net potato mass. The simple linear regression gave
    R² = 0.51 and P < 0.0001. Ridge soil with a higher clay percentage was also associated
    with more adhering dry soil per unit net potato mass in a separate simple regression
    (48 observations, R² = 0.15, P = 0.007).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field associations for adhering soil, with the response denominator
    and regression sample counts.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the dry adhering fraction against equation 5.2 and the sampling methods.
  - Verify effect direction, sample count, R² and P in equations 1 and 4 of Table
    5.5.
  target_ids:
  - habitatmech:GOLD.61fa6361ee
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__ecf8b046.yaml
    role: Authoritative study graph
limitations:
- The regressions were univariate. Some plots were sampled repeatedly, and the harvest
  observations do not isolate the independent causal effect of either predictor.
- The endpoint excludes rocks and loose soil clods and refers to mechanically harvested
  potato tubers in the sampled fields.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123547Z-stem-tuber-soil-graph-rebased
  relationship: The existing graph addresses a pot amendment. These measurements document
    soil adhesion during field harvest.
```
