# Rain exclusion in wheat-field soil at Therwil

- Review: 20261215T225418Z-therwil-farm-soil-rainout
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:51:30.538136Z
- Finished UTC: 2026-12-15T22:54:18.343926Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In winter wheat fields, partial rain exclusion reduced soil water at three sampling times. The abundance of neutral lipid 16:1ω5 increased under the shelters relative to open controls. The study uses that soil lipid as an indicator of arbuscular mycorrhizal fungi.

## Scope And Provenance

Sampled farm soil at 0–20 cm under biodynamically and conventionally managed winter wheat at Therwil in 2017.

Selection: This experiment directly manipulated rain reaching farm plots. The existing soil graph represents an acetylene incubation, and the separately curated Therwil fertilizer trial examined another treatment and endpoint.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005749 | The native validation passed. |
| overlay | passed | True | ENVO:00005749 | The native validation passed. |
| strict | passed | True | ENVO:00005749 | The native validation passed. |

## Scientific And Domain Assessments

### Partial rain exclusion and measured responses of farm soil

evidence: supported. Targets: ENVO:00005749.

Four plots in each of two management systems received three subplot treatments. The manipulated factor can be connected to soil water content and the measured lipid marker during this field season.

## Findings

### F1: A field rainfall manipulation supplies soil-water and lipid measurements for farm soil

minor / open / confirmed; issue key: therwil-farm-soil-rainout.

The existing farm-soil graph describes nitrogen pools in a laboratory assay. The replicated winter wheat study examines the soil under an altered supply of rain.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field treatment and its two measured outcomes while preserving the existing nitrogen-pool graph and both independent source attestations.

- Describe the three treatments within each field plot and the repeated sample dates.
- Retain depth, shelter controls and the estimated status of the wilting point.
- Name the lipid marker measured in soil and distinguish that assay from observations of root colonization.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/farm_soil.yaml; ENVO definition, source attestations and acetylene incubation | supports | Farm soil includes soil in cropland. |
| E2 | https://doi.org/10.1093/femsec/fiaa205; Field and laboratory methods, Figures 2 and 3, results for soil water and lipid biomarkers | supports | Partial rain exclusion reduced soil water and increased a fungal lipid marker relative to controls in a replicated field trial. |

## Limits And Additional Notes

- The field study covered one winter wheat growing season. Management-system contrasts include several practices.
- A lipid indicator does not measure the fraction of roots colonized or the amount of water supplied to plants by fungi.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T225418Z-therwil-farm-soil-rainout
kind: record
repository: CultureBotAI/HabitatMech
title: Rain exclusion in wheat-field soil at Therwil
started_at: '2026-12-15T22:51:30.538136Z'
finished_at: '2026-12-15T22:54:18.343926Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the field layout, rain-permeable shelter control, open
    control, soil sampling depth, lipid method and the timing of Figure 2 and Figure
    3 contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In winter wheat fields, partial rain exclusion reduced soil water at three
  sampling times. The abundance of neutral lipid 16:1ω5 increased under the shelters
  relative to open controls. The study uses that soil lipid as an indicator of arbuscular
  mycorrhizal fungi.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: e2c863c5bff8fc44453d2999057ccb49a5cb641f424ee6cf7ae9cfd0056b4fbb
    role: target
  - path: reviews/structured/20261212T205626Z-farm-soil-nitrogen-pool-node-types/review.yaml
    sha256: 6a84d0ffb1c4a92c261092c6190352872ff922d494303f46736096402b6128c9
    role: context
targets:
- target_id: ENVO:00005749
  label: farm soil
  path: data/habitats/terrestrial/farm_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
scope:
  description: Sampled farm soil at 0–20 cm under biodynamically and conventionally
    managed winter wheat at Therwil in 2017.
  selection: This experiment directly manipulated rain reaching farm plots. The existing
    soil graph represents an acetylene incubation, and the separately curated Therwil
    fertilizer trial examined another treatment and endpoint.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005749
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/farm_soil.yaml
  locator: ENVO definition, source attestations and acetylene incubation
  summary: Farm soil includes soil in cropland.
  snapshot_sha256: e2c863c5bff8fc44453d2999057ccb49a5cb641f424ee6cf7ae9cfd0056b4fbb
  accessed_at: '2026-12-15T22:54:18.343926Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiaa205
  locator: Field and laboratory methods, Figures 2 and 3, results for soil water and
    lipid biomarkers
  summary: Partial rain exclusion reduced soil water and increased a fungal lipid
    marker relative to controls in a replicated field trial.
  snapshot_sha256: c75a408ab0bdc03aab13f2aa28cdf4608c46c6e35a97190560d452cf3a48f7a4
  accessed_at: '2026-12-15T22:54:18.343926Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/farm_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/therwil-farm-soil-rainout/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/therwil-farm-soil-rainout/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/therwil-farm-soil-rainout/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Partial rain exclusion and measured responses of farm soil
  outcome: supported
  summary: Four plots in each of two management systems received three subplot treatments.
    The manipulated factor can be connected to soil water content and the measured
    lipid marker during this field season.
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: therwil-farm-soil-rainout
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A field rainfall manipulation supplies soil-water and lipid measurements
    for farm soil
  description: The existing farm-soil graph describes nitrogen pools in a laboratory
    assay. The replicated winter wheat study examines the soil under an altered supply
    of rain.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field treatment and its two measured outcomes while preserving
    the existing nitrogen-pool graph and both independent source attestations.
  finding_ids:
  - F1
  acceptance_checks:
  - Describe the three treatments within each field plot and the repeated sample dates.
  - Retain depth, shelter controls and the estimated status of the wilting point.
  - Name the lipid marker measured in soil and distinguish that assay from observations
    of root colonization.
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
limitations:
- The field study covered one winter wheat growing season. Management-system contrasts
  include several practices.
- A lipid indicator does not measure the fraction of roots colonized or the amount
  of water supplied to plants by fungi.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T205626Z-farm-soil-nitrogen-pool-node-types
  relationship: This review preserves the earlier interpretation of the nitrogen-pool
    nodes in the laboratory graph.
```
