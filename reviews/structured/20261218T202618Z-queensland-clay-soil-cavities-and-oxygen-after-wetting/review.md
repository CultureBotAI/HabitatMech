# Oxygen in artificial cavities during wetting and drying of Queensland clay soil

- Review: 20261218T202618Z-queensland-clay-soil-cavities-and-oxygen-after-wetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T20:25:07.336661Z
- Finished UTC: 2026-12-18T20:26:18.131649Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Oxygen partial pressure in three artificial cavities declined after clay soil was saturated. It increased as the soil dried and cracked over the following days.

## Scope And Provenance

Three artificial underground cavities in separate containers of clay soil from a Queensland field site.

Selection: The paper explicitly identifies clay soil collected at the field site. The experiment tests an air space within that material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8474c9b1817c419032cddd0387673c6f90792532.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002262 | data/habitats/terrestrial/clay_soil.yaml | generated | clay soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002262 | The native validation passed. |
| overlay | passed | True | ENVO:00002262 | The native validation passed. |
| strict | passed | True | ENVO:00002262 | The native validation passed. |

## Scientific And Domain Assessments

### Oxygen in artificial cavities during wetting and drying of Queensland clay soil

evidence: supported. Targets: ENVO:00002262.

The researchers collected clay soil from the frog collection site near Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation of underground air spaces. Three separate soil-filled containers each held a perforated hollow cavity around 10 cm deep. The team monitored oxygen partial pressure in the cavity air over two weeks. Frogs were studied in separate experiments. Wetting the soil to saturation was followed by declines from the initial cavity oxygen partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum was 8.9 kPa. The three time courses varied. Several days after saturation the clay dried, cracks appeared, and oxygen partial pressure rose in the artificial cavities. Values approached normoxia but remained below the initial level during the two-week observation. The study did not isolate cracking as a causal treatment.

## Findings

### F1: A clay-soil saturation experiment directly measured oxygen loss and recovery in subsurface cavities

minor / open / confirmed; issue key: queensland-clay-soil-cavities-and-oxygen-after-wetting.

The researchers collected clay soil from the frog collection site near Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation of underground air spaces. Three separate soil-filled containers each held a perforated hollow cavity around 10 cm deep. The team monitored oxygen partial pressure in the cavity air over two weeks. Frogs were studied in separate experiments. Wetting the soil to saturation was followed by declines from the initial cavity oxygen partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum was 8.9 kPa. The three time courses varied. Several days after saturation the clay dried, cracks appeared, and oxygen partial pressure rose in the artificial cavities. Values approached normoxia but remained below the initial level during the two-week observation. The study did not isolate cracking as a causal treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured response of cavity air oxygen to saturation and subsequent drying of field-collected clay soil.

- Keep soil and cavity air distinct, and separate frog measurements from the soil experiment.
- Verify the minimum, starting pressure, and temporal comparison from Figure 2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/clay_soil.yaml; Native identity and source attestation | supports | The paper explicitly identifies clay soil collected at the field site. The experiment tests an air space within that material. |
| E2 | https://doi.org/10.1242/jeb.218743; Methods, Animals and Microhabitat O₂ levels | supports | The researchers collected clay soil from the frog collection site near Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation of underground air spaces. |
| E3 | https://doi.org/10.1242/jeb.218743; Methods, Microhabitat O₂ levels, and Figure 2 | supports | Three separate soil-filled containers each held a perforated hollow cavity around 10 cm deep. The team monitored oxygen partial pressure in the cavity air over two weeks. Frogs were studied in separate experiments. |
| E4 | https://doi.org/10.1242/jeb.218743; Results, Microhabitat O₂ levels, and Figure 2 | supports | Wetting the soil to saturation was followed by declines from the initial cavity oxygen partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum was 8.9 kPa. The three time courses varied. |
| E5 | https://doi.org/10.1242/jeb.218743; Figure 2 and discussion of soil cracking | supports | Several days after saturation the clay dried, cracks appeared, and oxygen partial pressure rose in the artificial cavities. Values approached normoxia but remained below the initial level during the two-week observation. The study did not isolate cracking as a causal treatment. |

## Limits And Additional Notes

- The oxygen sensor measured air in an artificial cavity embedded in the soil, not bulk-soil oxygen or occupied natural burrows.
- The authors did not separately measure microbial oxygen demand or gas diffusion through cracks.
- The independent sampling units were three containers. Daily readings are repeated observations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T202618Z-queensland-clay-soil-cavities-and-oxygen-after-wetting
kind: record
repository: CultureBotAI/HabitatMech
title: Oxygen in artificial cavities during wetting and drying of Queensland clay
  soil
started_at: '2026-12-18T20:25:07.336661Z'
finished_at: '2026-12-18T20:26:18.131649Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the soil source, the three independent containers, the
    cavity sensor location and the wetting and drying time courses in the original
    Figure 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Oxygen partial pressure in three artificial cavities declined after clay
  soil was saturated. It increased as the soil dried and cracked over the following
  days.
source:
  git_revision: 8474c9b1817c419032cddd0387673c6f90792532
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/clay_soil.yaml
    sha256: 92d7b8d325fef34e7b99429e849e6805138049cad56277c4207c125b7167f485
    role: target
  - path: reviews/structured/20261218T131824Z-nianga-clay-soil-wetting-and-crack-closure/review.yaml
    sha256: cde79528f40faef5342e69abb3ed0f41825e88ec1e73c3f86037a514a9fa50db
    role: context
targets:
- target_id: ENVO:00002262
  label: clay soil
  path: data/habitats/terrestrial/clay_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
scope:
  description: Three artificial underground cavities in separate containers of clay
    soil from a Queensland field site.
  selection: The paper explicitly identifies clay soil collected at the field site.
    The experiment tests an air space within that material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002262
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/clay_soil.yaml
  locator: Native identity and source attestation
  summary: The paper explicitly identifies clay soil collected at the field site.
    The experiment tests an air space within that material.
  snapshot_sha256: 92d7b8d325fef34e7b99429e849e6805138049cad56277c4207c125b7167f485
  accessed_at: '2026-12-18T20:26:18.131649Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1242/jeb.218743
  locator: Methods, Animals and Microhabitat O₂ levels
  summary: The researchers collected clay soil from the frog collection site near
    Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation
    of underground air spaces.
  snapshot_sha256: 26261538abc9c3a32823d01b0eac17d76614ce044b0b077f68d130431a4b7349
  accessed_at: '2026-12-18T20:26:18.131649Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1242/jeb.218743
  locator: Methods, Microhabitat O₂ levels, and Figure 2
  summary: Three separate soil-filled containers each held a perforated hollow cavity
    around 10 cm deep. The team monitored oxygen partial pressure in the cavity air
    over two weeks. Frogs were studied in separate experiments.
  snapshot_sha256: 26261538abc9c3a32823d01b0eac17d76614ce044b0b077f68d130431a4b7349
  accessed_at: '2026-12-18T20:26:18.131649Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1242/jeb.218743
  locator: Results, Microhabitat O₂ levels, and Figure 2
  summary: Wetting the soil to saturation was followed by declines from the initial
    cavity oxygen partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum
    was 8.9 kPa. The three time courses varied.
  snapshot_sha256: 26261538abc9c3a32823d01b0eac17d76614ce044b0b077f68d130431a4b7349
  accessed_at: '2026-12-18T20:26:18.131649Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1242/jeb.218743
  locator: Figure 2 and discussion of soil cracking
  summary: Several days after saturation the clay dried, cracks appeared, and oxygen
    partial pressure rose in the artificial cavities. Values approached normoxia but
    remained below the initial level during the two-week observation. The study did
    not isolate cracking as a causal treatment.
  snapshot_sha256: 26261538abc9c3a32823d01b0eac17d76614ce044b0b077f68d130431a4b7349
  accessed_at: '2026-12-18T20:26:18.131649Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/clay_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/queensland-clay-soil-cavities-and-oxygen-after-wetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/queensland-clay-soil-cavities-and-oxygen-after-wetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/queensland-clay-soil-cavities-and-oxygen-after-wetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002262
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Oxygen in artificial cavities during wetting and drying of Queensland clay
    soil
  outcome: supported
  summary: The researchers collected clay soil from the frog collection site near
    Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation
    of underground air spaces. Three separate soil-filled containers each held a perforated
    hollow cavity around 10 cm deep. The team monitored oxygen partial pressure in
    the cavity air over two weeks. Frogs were studied in separate experiments. Wetting
    the soil to saturation was followed by declines from the initial cavity oxygen
    partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum was 8.9 kPa.
    The three time courses varied. Several days after saturation the clay dried, cracks
    appeared, and oxygen partial pressure rose in the artificial cavities. Values
    approached normoxia but remained below the initial level during the two-week observation.
    The study did not isolate cracking as a causal treatment.
  target_ids:
  - ENVO:00002262
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: queensland-clay-soil-cavities-and-oxygen-after-wetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A clay-soil saturation experiment directly measured oxygen loss and recovery
    in subsurface cavities
  description: The researchers collected clay soil from the frog collection site near
    Lake Broadwater, Dalby, Queensland. They used this material in a laboratory simulation
    of underground air spaces. Three separate soil-filled containers each held a perforated
    hollow cavity around 10 cm deep. The team monitored oxygen partial pressure in
    the cavity air over two weeks. Frogs were studied in separate experiments. Wetting
    the soil to saturation was followed by declines from the initial cavity oxygen
    partial pressure of 20.1 ± 0.3 kPa (Figure 2). The reported minimum was 8.9 kPa.
    The three time courses varied. Several days after saturation the clay dried, cracks
    appeared, and oxygen partial pressure rose in the artificial cavities. Values
    approached normoxia but remained below the initial level during the two-week observation.
    The study did not isolate cracking as a causal treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured response of cavity air oxygen to saturation and subsequent
    drying of field-collected clay soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep soil and cavity air distinct, and separate frog measurements from the soil
    experiment.
  - Verify the minimum, starting pressure, and temporal comparison from Figure 2.
  target_ids:
  - ENVO:00002262
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/clay_soil.yaml
    role: Authoritative study graph
limitations:
- The oxygen sensor measured air in an artificial cavity embedded in the soil, not
  bulk-soil oxygen or occupied natural burrows.
- The authors did not separately measure microbial oxygen demand or gas diffusion
  through cracks.
- The independent sampling units were three containers. Daily readings are repeated
  observations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T131824Z-nianga-clay-soil-wetting-and-crack-closure
  relationship: follows_up
```
