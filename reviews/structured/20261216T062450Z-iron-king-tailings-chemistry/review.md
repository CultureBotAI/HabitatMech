# Acidity and electrical conductivity in compost-amended Iron King mine tailings

- Review: 20261216T062450Z-iron-king-tailings-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T06:18:52.952765Z
- Finished UTC: 2026-12-16T06:24:50.591519Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding compost raised both pH and electrical conductivity in the tailings. In later samples from the mixed layer, conductivity declined and pH fell in the seeded treatments that received 10% and 15% compost.

## Scope And Provenance

The amended surface layer of the pyritic tailings pile at Iron King Mine, Arizona, with later samples taken in the field plots at 8 cm.

Selection: The trial directly sampled mine tailings. The existing Aguablanca mesocosm graph describes a different material preparation and intervention.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000003 | data/habitats/terrestrial/mine_tailing.yaml | generated | mine tailing |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000003 | The native validation passed. |
| overlay | passed | True | ENVO:00000003 | The native validation passed. |
| strict | passed | True | ENVO:00000003 | The native validation passed. |

## Scientific And Domain Assessments

### Initial chemistry of amended tailings and its change over time

evidence: supported. Targets: ENVO:00000003.

Table 1 reports initial pH and conductivity across the amendment rates. Figures 5A and 6C track the mixed layer over time. Later measurements at greater depths represent different material.

## Findings

### F1: The Iron King field trial measured changes in acidity and electrical conductivity after a tailings amendment

minor / open / confirmed; issue key: iron-king-tailings-chemistry.

Table 1 reports initial pH and conductivity across the amendment rates. Figures 5A and 6C track the mixed layer over time. Later measurements at greater depths represent different material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field measurements of tailings chemistry alongside the existing mesocosm study.

- Compare initial pH and conductivity with Table 1, including the units on conductivity.
- Check the sampling depth and timing in section 3.5 and distinguish the 8 cm series from the deeper samples.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine_tailing.yaml; Native identity and source attestation | supports | The trial directly sampled mine tailings. The existing Aguablanca mesocosm graph describes a different material preparation and intervention. |
| E2 | https://doi.org/10.1016/j.scitotenv.2016.04.168; Sections 2.2–2.4, 3.1 and 3.5, Table 1 and Figures 5A and 6C. | supports | The field trial measured tailings pH and electrical conductivity immediately after amendment and followed the mixed layer through 41 months. |

## Limits And Additional Notes

- The results apply to the amended tailings in this irrigated field trial. Seed mixes and compost proportions varied by treatment.
- The regression significance wording for pH in the article is internally inconsistent. The graph uses the reported measurements and within-treatment time comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T062450Z-iron-king-tailings-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Acidity and electrical conductivity in compost-amended Iron King mine tailings
started_at: '2026-12-16T06:18:52.952765Z'
finished_at: '2026-12-16T06:24:50.591519Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the field methods, Table 1, Figures 5A and 6C and the statistical
    qualifications in the original results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding compost raised both pH and electrical conductivity in the tailings.
  In later samples from the mixed layer, conductivity declined and pH fell in the
  seeded treatments that received 10% and 15% compost.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine_tailing.yaml
    sha256: afd6ffa73888b5057f2f675e622f5c7d7ec25b8eaa15cde126751472703f7eef
    role: target
  - path: reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml
    sha256: 845b675b8b3154134ca10168c5cf5d4055747e710b79fcce9dbeb64cca96b211
    role: context
targets:
- target_id: ENVO:00000003
  label: mine tailing
  path: data/habitats/terrestrial/mine_tailing.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
scope:
  description: The amended surface layer of the pyritic tailings pile at Iron King
    Mine, Arizona, with later samples taken in the field plots at 8 cm.
  selection: The trial directly sampled mine tailings. The existing Aguablanca mesocosm
    graph describes a different material preparation and intervention.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000003
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine_tailing.yaml
  locator: Native identity and source attestation
  summary: The trial directly sampled mine tailings. The existing Aguablanca mesocosm
    graph describes a different material preparation and intervention.
  snapshot_sha256: afd6ffa73888b5057f2f675e622f5c7d7ec25b8eaa15cde126751472703f7eef
  accessed_at: '2026-12-16T06:24:50.591519Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2016.04.168
  locator: Sections 2.2–2.4, 3.1 and 3.5, Table 1 and Figures 5A and 6C.
  summary: The field trial measured tailings pH and electrical conductivity immediately
    after amendment and followed the mixed layer through 41 months.
  snapshot_sha256: db28633fc517a364aee98e5143c75fa1e88d72b486a412357311aab2887bf86b
  accessed_at: '2026-12-16T06:24:50.591519Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine_tailing.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/iron-king-tailings-chemistry/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/iron-king-tailings-chemistry/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/iron-king-tailings-chemistry/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000003
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Initial chemistry of amended tailings and its change over time
  outcome: supported
  summary: Table 1 reports initial pH and conductivity across the amendment rates.
    Figures 5A and 6C track the mixed layer over time. Later measurements at greater
    depths represent different material.
  target_ids:
  - ENVO:00000003
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: iron-king-tailings-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Iron King field trial measured changes in acidity and electrical conductivity
    after a tailings amendment
  description: Table 1 reports initial pH and conductivity across the amendment rates.
    Figures 5A and 6C track the mixed layer over time. Later measurements at greater
    depths represent different material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00000003
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field measurements of tailings chemistry alongside the existing
    mesocosm study.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare initial pH and conductivity with Table 1, including the units on conductivity.
  - Check the sampling depth and timing in section 3.5 and distinguish the 8 cm series
    from the deeper samples.
  target_ids:
  - ENVO:00000003
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_tailing.yaml
    role: Authoritative study graph
limitations:
- The results apply to the amended tailings in this irrigated field trial. Seed mixes
  and compost proportions varied by treatment.
- The regression significance wording for pH in the article is internally inconsistent.
  The graph uses the reported measurements and within-treatment time comparisons.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate
  relationship: The earlier review describes the original Aguablanca study. The Arizona
    field trial supplies independent observations about the tailings material.
```
