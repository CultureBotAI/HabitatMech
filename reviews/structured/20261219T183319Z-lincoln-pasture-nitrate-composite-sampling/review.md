# Lincoln pasture nitrate sampling units on 2 March 2020

- Review: 20261219T183319Z-lincoln-pasture-nitrate-composite-sampling
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T18:31:41.837111Z
- Finished UTC: 2026-12-19T18:33:19.780308Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 2 March nitrate values were concentrations of individual two-core composites from one spare plot per arm. The randomized chamber experiment had four plots per arm. Those plots supplied cumulative gas measurements and the final soil comparison.

## Scope And Provenance

The nitrate evidence in the Lincoln pasture soil graph.

Selection: The 2 March row has different sampling units from the final soil sampling and the cumulative gas comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7ddd3954d4ca8ff5437ec61935c7f5625c45d70a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b43776b642 | The native validation passed. |

## Scientific And Domain Assessments

### Field replication and soil nitrate concentration

evidence: concern. Targets: habitatmech:GOLD.b43776b642.

The 2 March nitrate values were concentrations of individual two-core composites from one spare plot per arm. The randomized chamber experiment had four plots per arm. Those plots supplied cumulative gas measurements and the final soil comparison.

## Findings

### F1: Two nitrate composite samples described as treatment means

minor / open / confirmed; issue key: lincoln-pasture-nitrate-composite-sampling.

The 2 March nitrate values were concentrations of individual two-core composites from one spare plot per arm. The randomized chamber experiment had four plots per arm. Those plots supplied cumulative gas measurements and the final soil comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Identify the 2 March nitrate concentrations as two-core composites from one spare plot per treatment and identify the four-plot endpoint.

- The treated and untreated concentrations retain their treatment order, depth, units and date.
- The separately replicated gas edge and the other four graphs retain all prior data.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.b43776b642; lincoln_pasture_bovine_urine_nitrous_oxide_and_soil_nitrate/lincoln_pasture_nitrate_edge | supports | The old 2 March wording calls the nitrate values means. |
| E2 | DOI:10.3390/agriculture11050443; Table 1 (p.3), pink 2 March row and white 24 March row, and Fig. 1 (p.4), colors and unnumbered chambers. | supports | The 2 March nitrate values were concentrations of individual two-core composites from one spare plot per arm. The randomized chamber experiment had four plots per arm. Those plots supplied cumulative gas measurements and the final soil comparison. |
| E3 | DOI:10.3390/agriculture11050443; Results §3.2, Fig.7 and Table 1. | supports | The 2 March nitrate-N values were 218.7, 133.8 and 3.0 µg N/g; the chamber plots support the separate cumulative N₂O-N contrast (P=.002). |

## Limits And Additional Notes

- One spare sampling plot per arm on 2 March. The source provides no between-plot uncertainty for these three concentrations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T183319Z-lincoln-pasture-nitrate-composite-sampling
kind: record
repository: CultureBotAI/HabitatMech
title: Lincoln pasture nitrate sampling units on 2 March 2020
started_at: '2026-12-19T18:31:41.837111Z'
finished_at: '2026-12-19T18:33:19.780308Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original table’s shaded rows and Figure 1 plot
    layout with the published treatment and results text and the projected native
    record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The 2 March nitrate values were concentrations of individual two-core composites
  from one spare plot per arm. The randomized chamber experiment had four plots per
  arm. Those plots supplied cumulative gas measurements and the final soil comparison.
source:
  git_revision: 7ddd3954d4ca8ff5437ec61935c7f5625c45d70a
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    sha256: e510187a2a011e1d6c26e6a7485ea32890f2cc6e7ae2ff416950459bd2be28e1
    role: context
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 9a09f77f575f12b33e66ac067e0b4bb10e5b2f8a1def700f67abb2540496a867
    role: target
  - path: reviews/structured/20261216T050005Z-lincoln-pasture-irrigation/review.yaml
    sha256: 771726347b2e1a12debc1a354ed0b8f28013427ed38621869ad4958afdd48e14
    role: context
targets:
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
scope:
  description: The nitrate evidence in the Lincoln pasture soil graph.
  selection: The 2 March row has different sampling units from the final soil sampling
    and the cumulative gas comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b43776b642
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.b43776b642
  locator: lincoln_pasture_bovine_urine_nitrous_oxide_and_soil_nitrate/lincoln_pasture_nitrate_edge
  summary: The old 2 March wording calls the nitrate values means.
  snapshot_sha256: e510187a2a011e1d6c26e6a7485ea32890f2cc6e7ae2ff416950459bd2be28e1
  accessed_at: '2026-12-19T18:33:19.780308Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/agriculture11050443
  locator: Table 1 (p.3), pink 2 March row and white 24 March row, and Fig. 1 (p.4),
    colors and unnumbered chambers.
  summary: The 2 March nitrate values were concentrations of individual two-core composites
    from one spare plot per arm. The randomized chamber experiment had four plots
    per arm. Those plots supplied cumulative gas measurements and the final soil comparison.
  snapshot_sha256: e7afca117c7d0886c4f2254c553e4b264bbbb40d3545e04f13547285462b3c54
  accessed_at: '2026-12-19T18:33:19.780308Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/agriculture11050443
  locator: Results §3.2, Fig.7 and Table 1.
  summary: The 2 March nitrate-N values were 218.7, 133.8 and 3.0 µg N/g; the chamber
    plots support the separate cumulative N₂O-N contrast (P=.002).
  snapshot_sha256: e7afca117c7d0886c4f2254c553e4b264bbbb40d3545e04f13547285462b3c54
  accessed_at: '2026-12-19T18:33:19.780308Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lincoln-pasture-nitrate-composite-sampling/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lincoln-pasture-nitrate-composite-sampling/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/lincoln-pasture-nitrate-composite-sampling/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field replication and soil nitrate concentration
  outcome: concern
  summary: The 2 March nitrate values were concentrations of individual two-core composites
    from one spare plot per arm. The randomized chamber experiment had four plots
    per arm. Those plots supplied cumulative gas measurements and the final soil comparison.
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: lincoln-pasture-nitrate-composite-sampling
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two nitrate composite samples described as treatment means
  description: The 2 March nitrate values were concentrations of individual two-core
    composites from one spare plot per arm. The randomized chamber experiment had
    four plots per arm. Those plots supplied cumulative gas measurements and the final
    soil comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify the 2 March nitrate concentrations as two-core composites
    from one spare plot per treatment and identify the four-plot endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - The treated and untreated concentrations retain their treatment order, depth,
    units and date.
  - The separately replicated gas edge and the other four graphs retain all prior
    data.
  target_ids:
  - habitatmech:GOLD.b43776b642
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative study graph
limitations:
- One spare sampling plot per arm on 2 March. The source provides no between-plot
  uncertainty for these three concentrations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050005Z-lincoln-pasture-irrigation
  relationship: follows_up
```
