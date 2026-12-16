# Watershed-scale calcium silicate addition and soil chemistry in a northern hardwood forest

- Review: 20261216T000248Z-hubbard-brook-forest-soil-calcium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:01:14.593794Z
- Finished UTC: 2026-12-16T00:02:48.423928Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After treatment the combined upper organic horizons had higher pH and larger exchangeable calcium pools. The upper mineral soil initially became more acidic and eventually exceeded its initial pH.

## Scope And Provenance

Hubbard Brook Watershed 1, New Hampshire, with observations in 1998 before addition and in four later years through 2010.

Selection: The mixed northern hardwood forest provides a temperate forest-soil site with a full-profile survey that complements the existing plantation-gap experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |

## Scientific And Domain Assessments

### Forest-floor calcium and depth-specific pH responses to whole-watershed wollastonite application

evidence: supported. Targets: habitatmech:GOLD.fa541933af.

Table 2 and the original sampling methods specify the sampled horizons, the pH medium and calcium pool units, with pre-treatment and post-treatment values. The survey repeatedly sampled one treated watershed.

## Findings

### F1: A long-running field study supplies independent evidence on temperate forest soil chemistry

minor / open / confirmed; issue key: hubbard-brook-forest-soil-calcium.

The soil material was sampled directly at multiple depths before and after the calcium silicate treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Hubbard Brook soil pH and exchangeable calcium comparisons by horizon.

- Keep the experimental unit at the watershed level and identify the sampling years.
- Report calcium as a pool per area and soil pH as measured in water.
- Retain the early mineral-soil pH decline and its later rise.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil.yaml; Temperate forest soil definition and environmental soil source paths | supports | The northern hardwood forest soil is within the record definition. |
| E2 | https://doi.org/10.2136/sssaj2014.03.0114; Johnson et al. (2014), soil sampling and analysis and Table 2, p. 1463 | supports | The study reports pH and exchangeable calcium pool by soil horizon across five sampling years. |

## Limits And Additional Notes

- The Table 2 time series is from one treated watershed. Random points within it provide spatial coverage.
- The upper organic sample combines the Oi and Oe horizons. The mineral sample covers the top 10 cm.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T000248Z-hubbard-brook-forest-soil-calcium
kind: record
repository: CultureBotAI/HabitatMech
title: Watershed-scale calcium silicate addition and soil chemistry in a northern
  hardwood forest
started_at: '2026-12-16T00:01:14.593794Z'
finished_at: '2026-12-16T00:02:48.423928Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published article, including the forest and soil description,
    field sampling and analytical methods, Table 2 values and treatment discussion.
    Checked the non-monotonic mineral soil response across all five years.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After treatment the combined upper organic horizons had higher pH and larger
  exchangeable calcium pools. The upper mineral soil initially became more acidic
  and eventually exceeded its initial pH.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: b838a1d8e3d92fe848fbff4125f3b36d3526f2c2efe16eb6b15a44af30e63867
    role: target
  - path: reviews/structured/20261211T145825Z-climate-qualified-forest-soil-experiments/review.yaml
    sha256: 75f623e173593dbbb30b178071e01fd7fd5568c1855dfb88660d4beb8c53a388
    role: context
targets:
- target_id: habitatmech:GOLD.fa541933af
  label: temperate forest soil
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Hubbard Brook Watershed 1, New Hampshire, with observations in 1998
    before addition and in four later years through 2010.
  selection: The mixed northern hardwood forest provides a temperate forest-soil site
    with a full-profile survey that complements the existing plantation-gap experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa541933af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil.yaml
  locator: Temperate forest soil definition and environmental soil source paths
  summary: The northern hardwood forest soil is within the record definition.
  snapshot_sha256: b838a1d8e3d92fe848fbff4125f3b36d3526f2c2efe16eb6b15a44af30e63867
  accessed_at: '2026-12-16T00:02:48.423928Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2014.03.0114
  locator: Johnson et al. (2014), soil sampling and analysis and Table 2, p. 1463
  summary: The study reports pH and exchangeable calcium pool by soil horizon across
    five sampling years.
  snapshot_sha256: 86418c035aa2d089f29474e917e4bd9994c81f77d89f1629680bbc571132853e
  accessed_at: '2026-12-16T00:02:48.423928Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-forest-soil-calcium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-forest-soil-calcium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-forest-soil-calcium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Forest-floor calcium and depth-specific pH responses to whole-watershed wollastonite
    application
  outcome: supported
  summary: Table 2 and the original sampling methods specify the sampled horizons,
    the pH medium and calcium pool units, with pre-treatment and post-treatment values.
    The survey repeatedly sampled one treated watershed.
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: hubbard-brook-forest-soil-calcium
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A long-running field study supplies independent evidence on temperate forest
    soil chemistry
  description: The soil material was sampled directly at multiple depths before and
    after the calcium silicate treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Hubbard Brook soil pH and exchangeable calcium comparisons
    by horizon.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the experimental unit at the watershed level and identify the sampling years.
  - Report calcium as a pool per area and soil pH as measured in water.
  - Retain the early mineral-soil pH decline and its later rise.
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The Table 2 time series is from one treated watershed. Random points within it provide
  spatial coverage.
- The upper organic sample combines the Oi and Oe horizons. The mineral sample covers
  the top 10 cm.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T145825Z-climate-qualified-forest-soil-experiments
  relationship: The earlier review covers canopy-gap treatments in climate-qualified
    forest soils.
```
