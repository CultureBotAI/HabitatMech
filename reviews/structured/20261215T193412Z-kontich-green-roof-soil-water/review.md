# Field wetting of the growing substrate on a green roof in Kontich

- Review: 20261215T193412Z-kontich-green-roof-soil-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T19:32:12.317052Z
- Finished UTC: 2026-12-15T19:34:12.248962Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During applied wetting on the Kontich roof, sensor 1 recorded 0.10, 0.19, 0.24 and 0.33 m³/m³ in the growing substrate. The source identifies 0.33 m³/m³ as near saturation.

## Scope And Provenance

Applied water and a directly measured soil moisture response on one planted building roof in Kontich, Belgium.

Selection: This native owner represents the growing soil on vegetation-covered roofs and already has an independent Chicago study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5d6193a7b8 | data/habitats/terrestrial/green_roof.yaml | generated | green roof soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | habitatmech:GOLD.5d6193a7b8 | The original record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.5d6193a7b8 | The original record passed strict validation. |
| Proposed native overlay | passed | True | habitatmech:GOLD.5d6193a7b8 | The existing and added graphs passed native validation. |
| Native prospective record | passed | True | habitatmech:GOLD.5d6193a7b8 | Only the selected owner changed among 3,218. Its existing graph was preserved byte for byte in the overlay. |

## Scientific And Domain Assessments

### Vegetated roof growing medium

identity: supported. Targets: habitatmech:GOLD.5d6193a7b8.

The field experiment measured the mineral-rich substrate used as growing soil on a planted building roof.

### Applied surface wetting and substrate water content

graph: supported. Targets: habitatmech:GOLD.5d6193a7b8.

One experiment applied water over a real roof area and followed sensor 1 from its dry baseline as the water content increased.

### Measurement unit and scope

evidence: supported. Targets: habitatmech:GOLD.5d6193a7b8.

The observation reports water volume per unit substrate volume at one location. The source gives the measured values directly in Figure 8.

## Findings

### F1: A separate rooftop field experiment directly measures substrate wetting

minor / open / confirmed; issue key: green-roof-soil-kontich-field-wetting.

The green roof soil owner can represent the measured moisture response of the growing substrate during deliberately applied watering at Kontich.

## Recommended Actions And Acceptance Checks

### A1

Append the Kontich wetting comparison while preserving the existing graph and historical evidence.

- Confirm the unit, probe position and four sensor 1 readings against the Methods, section 5 and Figure 8.
- Run a forced canary, check the prior overlay bytes and validate the resulting record and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/green_roof.yaml; Complete native green roof soil owner and existing graph | supports | The roof growing medium is the native subject. Its previous graph measures fungal community response in a separate Chicago rooftop experiment. |
| E2 | https://doi.org/10.1016/j.buildenv.2014.07.025; Sections 2.1, 2.3, 2.5; Figure 1, pp. 2–4 | supports | The Kontich building has a 7 cm predominantly mineral substrate planted with Sedum. Water was applied to about 90 m². Sensors were placed within the growing substrate at about 3.5 cm depth. |
| E3 | https://doi.org/10.1016/j.buildenv.2014.07.025; Section 5 and Figure 8, pp. 6–7, especially the legend and caption | supports | The initial sensor 1 reading was 0.10 m³/m³. The later wetting stages reached 0.19, 0.24 and 0.33 m³/m³. The authors identify the last value as close to saturation. |
| E4 | reviews/structured/20261212T125641Z-green-roof-current-applied-followup/review.yaml; Findings F1 and F2 with their linked predecessors | supports | Citation-note and garden context-parent repairs were previously verified and resolved. |
| E5 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD soil-path row for green roof | supports | The terminal GOLD path and single node identify the rooftop growing medium in a soil context. The generated attestation omits a count and unit. |

## Limits And Additional Notes

- This experiment followed one wetted area of one roof. The dry reading at the same probe is its baseline. Sensor 1 readings are successive local observations, with no independently treated roof or concurrent dry plot.
- The final value was described as near saturation. The source reports volumetric water content at a probe, without measuring the amount of water retained by the whole roof or a runoff effect in this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T193412Z-kontich-green-roof-soil-water
kind: record
repository: CultureBotAI/HabitatMech
title: Field wetting of the growing substrate on a green roof in Kontich
started_at: '2026-12-15T19:32:12.317052Z'
finished_at: '2026-12-15T19:34:12.248962Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the original journal-layout PDF, including
    the Figure 8 caption and legend. An independent reader checked site identity,
    probe depth, wetting area and water-content readings.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/green_roof.yaml
    sha256: 8f4c1814c52436b32470c3298407bf6f817a63315565e329618bc84653478fa9
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/green_roof.yaml
    sha256: 079f04ea5075aa7e33bcaed94fc4d8754a7518c7ee117d8f434be42bdefa1fde
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261210T205406Z-green-roof-soil-inoculation-and-owner-audit/review.yaml
    sha256: 8dab1a910be7dd3f3650d37c0e9879df37f918283ebdd6ba6777976dd383fdc5
    role: context
  - path: reviews/structured/20261210T210102Z-green-roof-soil-applied-inoculation-and-repairs/review.yaml
    sha256: 15e7ea78e6e45f3f461bfa57deceba1bff8795aedfe0e9c37221789ef149eacd
    role: context
  - path: reviews/structured/20261212T125641Z-green-roof-current-applied-followup/review.yaml
    sha256: d94f692b4b07745b3fef4ee259473ef2583ae2ae07f977cfca0a6685a451c1af
    role: context
targets:
- target_id: habitatmech:GOLD.5d6193a7b8
  path: data/habitats/terrestrial/green_roof.yaml
  kind: generated
  label: green roof soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative green roof soil graph overlay
scope:
  description: Applied water and a directly measured soil moisture response on one
    planted building roof in Kontich, Belgium.
  selection: This native owner represents the growing soil on vegetation-covered roofs
    and already has an independent Chicago study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5d6193a7b8
summary: During applied wetting on the Kontich roof, sensor 1 recorded 0.10, 0.19,
  0.24 and 0.33 m³/m³ in the growing substrate. The source identifies 0.33 m³/m³ as
  near saturation.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The original record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The original record passed strict validation.
- check_id: C3
  name: Proposed native overlay
  command: just validate-causal .temp/kontich-roof-wetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: The existing and added graphs passed native validation.
- check_id: C4
  name: Native prospective record
  command: just validate-strict .temp/kontich-roof-wetting/green_roof.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  summary: Only the selected owner changed among 3,218. Its existing graph was preserved
    byte for byte in the overlay.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/green_roof.yaml
  locator: Complete native green roof soil owner and existing graph
  summary: The roof growing medium is the native subject. Its previous graph measures
    fungal community response in a separate Chicago rooftop experiment.
  support: supports
  accessed_at: '2026-12-15T19:34:12.223777Z'
  snapshot_sha256: 079f04ea5075aa7e33bcaed94fc4d8754a7518c7ee117d8f434be42bdefa1fde
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.buildenv.2014.07.025
  locator: Sections 2.1, 2.3, 2.5; Figure 1, pp. 2–4
  summary: The Kontich building has a 7 cm predominantly mineral substrate planted
    with Sedum. Water was applied to about 90 m². Sensors were placed within the growing
    substrate at about 3.5 cm depth.
  support: supports
  accessed_at: '2026-12-15T19:34:12.223777Z'
  snapshot_sha256: 2afe5e2dbde024eff42af71cd71405d1114ae32ae5ad7691e4a04df2044f5218
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.buildenv.2014.07.025
  locator: Section 5 and Figure 8, pp. 6–7, especially the legend and caption
  summary: The initial sensor 1 reading was 0.10 m³/m³. The later wetting stages reached
    0.19, 0.24 and 0.33 m³/m³. The authors identify the last value as close to saturation.
  support: supports
  accessed_at: '2026-12-15T19:34:12.223777Z'
  snapshot_sha256: 2afe5e2dbde024eff42af71cd71405d1114ae32ae5ad7691e4a04df2044f5218
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261212T125641Z-green-roof-current-applied-followup/review.yaml
  locator: Findings F1 and F2 with their linked predecessors
  summary: Citation-note and garden context-parent repairs were previously verified
    and resolved.
  support: supports
  accessed_at: '2026-12-15T19:34:12.223777Z'
  snapshot_sha256: d94f692b4b07745b3fef4ee259473ef2583ae2ae07f977cfca0a6685a451c1af
- evidence_id: E5
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD soil-path row for green roof
  summary: The terminal GOLD path and single node identify the rooftop growing medium
    in a soil context. The generated attestation omits a count and unit.
  support: supports
  accessed_at: '2026-12-15T19:34:12.223777Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
assessments:
- assessment_id: A1
  area: identity
  topic: Vegetated roof growing medium
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The field experiment measured the mineral-rich substrate used as growing
    soil on a planted building roof.
- assessment_id: A2
  area: graph
  topic: Applied surface wetting and substrate water content
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E2
  - E3
  summary: One experiment applied water over a real roof area and followed sensor
    1 from its dry baseline as the water content increased.
- assessment_id: A3
  area: evidence
  topic: Measurement unit and scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  evidence_ids:
  - E2
  - E3
  summary: The observation reports water volume per unit substrate volume at one location.
    The source gives the measured values directly in Figure 8.
findings:
- finding_id: F1
  issue_key: green-roof-soil-kontich-field-wetting
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A separate rooftop field experiment directly measures substrate wetting
  description: The green roof soil owner can represent the measured moisture response
    of the growing substrate during deliberately applied watering at Kontich.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative green roof soil graph overlay
actions:
- action_id: A1
  description: Append the Kontich wetting comparison while preserving the existing
    graph and historical evidence.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.5d6193a7b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/green_roof.yaml
    role: Authoritative green roof soil graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Confirm the unit, probe position and four sensor 1 readings against the Methods,
    section 5 and Figure 8.
  - Run a forced canary, check the prior overlay bytes and validate the resulting
    record and history.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T125641Z-green-roof-current-applied-followup
  relationship: The prior follow-up resolved the two citation and parent families.
    Its Chicago response graph is retained.
limitations:
- This experiment followed one wetted area of one roof. The dry reading at the same
  probe is its baseline. Sensor 1 readings are successive local observations, with
  no independently treated roof or concurrent dry plot.
- The final value was described as near saturation. The source reports volumetric
  water content at a probe, without measuring the amount of water retained by the
  whole roof or a runoff effect in this comparison.
```
