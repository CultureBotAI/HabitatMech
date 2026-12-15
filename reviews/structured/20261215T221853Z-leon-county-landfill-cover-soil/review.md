# Field isotope evidence for methane oxidation in Florida landfill cover soil

- Review: 20261215T221853Z-leon-county-landfill-cover-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:17:39.973684Z
- Finished UTC: 2026-12-15T22:18:53.865291Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Methane emitted through the landfill cover was isotopically heavier in summer. The authors inferred a higher fraction oxidized where mulch and topsoil remained than where erosion exposed underlying clay.

## Scope And Provenance

Surface methane isotope measurements and cover-specific oxidation estimates at the Leon County landfill.

Selection: The native owner is a soil cap applied over solid waste. The study followed two surface conditions of the same final landfill cover.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9585ae445d | data/habitats/terrestrial/cover_soil.yaml | generated | landfill cover soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9585ae445d | The native validation passed. |

## Scientific And Domain Assessments

### Methane isotopes and the estimated fraction oxidized in an operating soil cover

evidence: supported. Targets: habitatmech:GOLD.9585ae445d.

The authors report a winter-to-summer range of about −54 to −40‰ in emitted methane δ¹³C and estimate 55% summertime oxidation under mulch and topsoil versus 33% under exposed clay.

## Findings

### F1: The record lacks a field study distinguishing observed emissions chemistry from inferred methane oxidation

minor / open / confirmed; issue key: leon-county-landfill-cover-soil.

Its original temperature-cycling graph concerns prepared cover soils. Chanton and Liptay measured gas in place over more than one calendar year.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field isotope observations and separately identify the isotope-based estimates of methane oxidation.

- Identify the six mulch and topsoil sites and four exposed clay sites.
- Distinguish the measured isotope composition of emitted gas from the estimated fraction oxidized.
- Retain the seasonal direction, the summertime cover-specific estimates and the observational design.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cover_soil.yaml; Native GOLD soil path, definition and existing temperature-cycling graph | supports | The owner denotes soil used as landfill cover. |
| E2 | https://doi.org/10.1029/1999GB900087; Site and chamber methods, Figure 3, abstract and results comparing oxidation by cover type | supports | Ten fixed sites represented intact mulch and topsoil or exposed clay, and emitted methane isotopes varied over the sampling year. |
| E3 | https://doi.org/10.1029/1999GB900087; Curator reading of chamber placement, seasonal isotope observations and the published oxidation estimates | supports | The isotope-model estimates in summer were 55% under mulch and topsoil and 33% on exposed clay. |

## Limits And Additional Notes

- Surface cover type was observed after erosion. No randomized assignment of cover material was reported.
- Oxidation fractions depend on fractionation estimates used in the isotope model.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T221853Z-leon-county-landfill-cover-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Field isotope evidence for methane oxidation in Florida landfill cover soil
started_at: '2026-12-15T22:17:39.973684Z'
finished_at: '2026-12-15T22:18:53.865291Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the fixed chamber placements, the origin of the exposed
    clay areas, the measured isotope trend and the isotope-model comparison in the
    original field paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Methane emitted through the landfill cover was isotopically heavier in summer.
  The authors inferred a higher fraction oxidized where mulch and topsoil remained
  than where erosion exposed underlying clay.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/cover_soil.yaml
    sha256: 347895597efc147f562d030ed44772d72e9df5f458f139f26fab4daa5b486392
    role: target
  - path: reviews/structured/20261210T193243Z-landfill-cover-applied-graph-and-citations/review.yaml
    sha256: 77c4ed3f6baaaa5aa021fb415f5ab3842c1689c0a302705a50802b4e05e0c124
    role: context
targets:
- target_id: habitatmech:GOLD.9585ae445d
  label: landfill cover soil
  path: data/habitats/terrestrial/cover_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
scope:
  description: Surface methane isotope measurements and cover-specific oxidation estimates
    at the Leon County landfill.
  selection: The native owner is a soil cap applied over solid waste. The study followed
    two surface conditions of the same final landfill cover.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9585ae445d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cover_soil.yaml
  locator: Native GOLD soil path, definition and existing temperature-cycling graph
  summary: The owner denotes soil used as landfill cover.
  snapshot_sha256: 347895597efc147f562d030ed44772d72e9df5f458f139f26fab4daa5b486392
  accessed_at: '2026-12-15T22:18:53.865291Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/1999GB900087
  locator: Site and chamber methods, Figure 3, abstract and results comparing oxidation
    by cover type
  summary: Ten fixed sites represented intact mulch and topsoil or exposed clay, and
    emitted methane isotopes varied over the sampling year.
  snapshot_sha256: e0e6182dbc35bff4d2b198a8d4a0ff7230227af8c37c2dda58e78ea4d9a1c4a5
  accessed_at: '2026-12-15T22:18:53.865291Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/1999GB900087
  locator: Curator reading of chamber placement, seasonal isotope observations and
    the published oxidation estimates
  summary: The isotope-model estimates in summer were 55% under mulch and topsoil
    and 33% on exposed clay.
  snapshot_sha256: 11c848689b8c7ee576413f0d230fee805848eeca02e74e889671eccd1090597c
  accessed_at: '2026-12-15T22:18:53.865291Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cover_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/leon-county-landfill-cover-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/leon-county-landfill-cover-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/leon-county-landfill-cover-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9585ae445d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Methane isotopes and the estimated fraction oxidized in an operating soil
    cover
  outcome: supported
  summary: The authors report a winter-to-summer range of about −54 to −40‰ in emitted
    methane δ¹³C and estimate 55% summertime oxidation under mulch and topsoil versus
    33% under exposed clay.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: leon-county-landfill-cover-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks a field study distinguishing observed emissions chemistry
    from inferred methane oxidation
  description: Its original temperature-cycling graph concerns prepared cover soils.
    Chanton and Liptay measured gas in place over more than one calendar year.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field isotope observations and separately identify the isotope-based
    estimates of methane oxidation.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the six mulch and topsoil sites and four exposed clay sites.
  - Distinguish the measured isotope composition of emitted gas from the estimated
    fraction oxidized.
  - Retain the seasonal direction, the summertime cover-specific estimates and the
    observational design.
  target_ids:
  - habitatmech:GOLD.9585ae445d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cover_soil.yaml
    role: Authoritative study graph
limitations:
- Surface cover type was observed after erosion. No randomized assignment of cover
  material was reported.
- Oxidation fractions depend on fractionation estimates used in the isotope model.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T193243Z-landfill-cover-applied-graph-and-citations
  relationship: The earlier review checked a prepared-soil temperature experiment.
    This paper provides evidence from gas sampled at the surface in the field.
```
