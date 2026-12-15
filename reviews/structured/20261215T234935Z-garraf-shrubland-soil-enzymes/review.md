# Soil moisture and assayed protease under seasonal rain exclusion in a Mediterranean shrubland

- Review: 20261215T234935Z-garraf-shrubland-soil-enzymes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:48:36.376177Z
- Finished UTC: 2026-12-15T23:49:35.068312Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Seasonal rain exclusion reduced autumn topsoil water content and lowered assayed protease activity at two spring samplings.

## Scope And Provenance

The rain-exclusion and control plots at the Garraf shrubland site from April 2004 through May 2005.

Selection: The investigators identify the sampling site as shrubland and the material as topsoil. The existing graph concerns a laboratory rewetting experiment in North America.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d4baa2c1f1 | data/habitats/terrestrial/shrubland_soil.yaml | generated | shrubland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |

## Scientific And Domain Assessments

### Topsoil moisture and potential enzyme activity after repeated field drought

evidence: supported. Targets: habitatmech:GOLD.d4baa2c1f1.

Three plots per treatment support the reported contrasts. Sampling season and the laboratory enzyme assay delimit the inference.

## Findings

### F1: Field rain exclusion supplies independent evidence for shrubland soil

minor / open / confirmed; issue key: garraf-shrubland-soil-enzymes.

The study documents separate soil water and protease responses in the same field experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Garraf shrubland rainfall-exclusion study with its autumn water and spring protease comparisons.

- Identify the topsoil, seasonal timing, and three independent treatment plots per arm.
- Keep protease as the laboratory casein assay and preserve both spring comparisons.
- Represent the autumn moisture difference independently of the spring protease contrast.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/shrubland_soil.yaml; Native definition, GOLD shrubland paths and Salazar study | supports | This habitat includes soil in shrub-dominated vegetation. |
| E2 | https://doi.org/10.1016/j.apsoil.2007.12.011; Sardans et al. (2008), sections 2.1–2.5 and 3, Tables 1 and 2 | supports | Curator reading of the original article records the experimental design, autumn water contrast and seasonal protease measures. |

## Limits And Additional Notes

- This experiment sampled one calcareous shrubland, using three plots per treatment.
- The enzyme assay measures activity under laboratory conditions. The study does not establish that the autumn water contrast mediated spring protease changes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T234935Z-garraf-shrubland-soil-enzymes
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture and assayed protease under seasonal rain exclusion in a Mediterranean
  shrubland
started_at: '2026-12-15T23:48:36.376177Z'
finished_at: '2026-12-15T23:49:35.068312Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study text, including the field design, sample
    preparation, casein assay, repeated-measures test and seasonal values in Tables
    1 and 2. Checked treatment means against the reported percentages.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Seasonal rain exclusion reduced autumn topsoil water content and lowered
  assayed protease activity at two spring samplings.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/shrubland_soil.yaml
    sha256: 59841117c20bf1e57d3f412a96f1f64b3757e12b76a157d3cc7570c163f34216
    role: target
  - path: reviews/structured/20261211T150530Z-reserve-garden-shrubland-soil-experiments/review.yaml
    sha256: ac2cd218eb4863e272196dd1ff5045a33dc9f22a83af633d1cca8e00bdd3182b
    role: context
targets:
- target_id: habitatmech:GOLD.d4baa2c1f1
  label: shrubland soil
  path: data/habitats/terrestrial/shrubland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
scope:
  description: The rain-exclusion and control plots at the Garraf shrubland site from
    April 2004 through May 2005.
  selection: The investigators identify the sampling site as shrubland and the material
    as topsoil. The existing graph concerns a laboratory rewetting experiment in North
    America.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d4baa2c1f1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/shrubland_soil.yaml
  locator: Native definition, GOLD shrubland paths and Salazar study
  summary: This habitat includes soil in shrub-dominated vegetation.
  snapshot_sha256: 59841117c20bf1e57d3f412a96f1f64b3757e12b76a157d3cc7570c163f34216
  accessed_at: '2026-12-15T23:49:35.068312Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.apsoil.2007.12.011
  locator: Sardans et al. (2008), sections 2.1–2.5 and 3, Tables 1 and 2
  summary: Curator reading of the original article records the experimental design,
    autumn water contrast and seasonal protease measures.
  snapshot_sha256: 14c96c5d978d1bbebfad24be65e40071b20826baeadf5197ffa415e146239cb0
  accessed_at: '2026-12-15T23:49:35.068312Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/shrubland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garraf-shrubland-soil-enzymes/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garraf-shrubland-soil-enzymes/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/garraf-shrubland-soil-enzymes/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Topsoil moisture and potential enzyme activity after repeated field drought
  outcome: supported
  summary: Three plots per treatment support the reported contrasts. Sampling season
    and the laboratory enzyme assay delimit the inference.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: garraf-shrubland-soil-enzymes
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field rain exclusion supplies independent evidence for shrubland soil
  description: The study documents separate soil water and protease responses in the
    same field experiment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Garraf shrubland rainfall-exclusion study with its autumn
    water and spring protease comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the topsoil, seasonal timing, and three independent treatment plots per
    arm.
  - Keep protease as the laboratory casein assay and preserve both spring comparisons.
  - Represent the autumn moisture difference independently of the spring protease
    contrast.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
limitations:
- This experiment sampled one calcareous shrubland, using three plots per treatment.
- The enzyme assay measures activity under laboratory conditions. The study does not
  establish that the autumn water contrast mediated spring protease changes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T150530Z-reserve-garden-shrubland-soil-experiments
  relationship: The prior soil review documents the laboratory rewetting experiment
    in shrubland bulk soil.
```
