# Cellulose-derived carbon dioxide in microcosms of live- and dead-piñon root-zone soils

- Review: 20261219T143844Z-los-alamos-soil-microcosms-and-labelled-cellulose-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T14:36:13.550596Z
- Finished UTC: 2026-12-19T14:38:44.849637Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding labelled cellulose changed headspace carbon dioxide in laboratory microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented 38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons and 42.3% in those from beneath live piñons.

## Scope And Provenance

Laboratory microcosms containing soil from beneath live or dead piñons at Los Alamos.

Selection: The native habitat is the constructed microcosm containing soil. The two root-zone source soils were tested in separate vessels.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d754c0532a4eccee73cd90d9dd883fe45c811d66.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |

## Scientific And Domain Assessments

### Cellulose-derived carbon dioxide in microcosms of live- and dead-piñon root-zone soils

evidence: supported. Targets: habitatmech:GOLD.853ee40b1d.

Adding labelled cellulose changed headspace carbon dioxide in laboratory microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented 38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons and 42.3% in those from beneath live piñons.

## Findings

### F1: Labelled carbon dioxide was measured separately in both piñon soil microcosms

minor / open / confirmed; issue key: los-alamos-soil-microcosms-and-labelled-cellulose-respiration.

Adding labelled cellulose changed headspace carbon dioxide in laboratory microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented 38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons and 42.3% in those from beneath live piñons.

## Recommended Actions And Acceptance Checks

### ACT1

Add gas-production and isotope results under the conditions tested.

- Retain the distinction between replicate vessels and field sites.
- Distinguish the day-20 isotope fraction from cumulative carbon dioxide and substrate recovery.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil_microcosm.yaml; Native identity and source attestation | supports | The native habitat is the constructed microcosm containing soil. The two root-zone source soils were tested in separate vessels. |
| E2 | https://doi.org/10.1128/AEM.07313-11; Methods, soil sampling and microcosm design, Table 1 | supports | In February 2009 the authors sampled beneath live and dead piñon pines near Los Alamos. Both soils were Hackroy sandy loam. They combined five to seven cores per source and compared three cellulose-amended vessels with three unamended vessels per soil. These were laboratory replicates. |
| E3 | https://doi.org/10.1128/AEM.07313-11; Results and Figure 1, cumulative carbon dioxide | supports | At five days total headspace carbon dioxide differed between cellulose-amended and unamended vessels for both source soils. The reported P values were below 0.008 for dead-piñon soil and below 0.002 for live-piñon soil. The headspace was sampled before venting. |
| E4 | https://doi.org/10.1128/AEM.07313-11; Results, mass spectrometry of headspace carbon dioxide | supports | In the amended dead-piñon soil microcosms, ¹³CO₂ represented 38.5 ± 1.4% of headspace carbon dioxide at day 20 (mean ± SD of three replicate vessels). This is a gas isotope fraction at one time. |
| E5 | https://doi.org/10.1128/AEM.07313-11; Results, mass spectrometry of headspace carbon dioxide | supports | In the amended live-piñon soil microcosms, ¹³CO₂ represented 42.3 ± 2.6% of headspace carbon dioxide at day 20 (mean ± SD of three replicate vessels). The paper reports no statistical test comparing this fraction with the dead-piñon value. |
| E6 | https://doi.org/10.1128/AEM.07313-11; Results and Figure 1, 30-day cumulative headspace measurements | supports | The reported 30-day totals across the two piñon soils and their treatments spanned 1.4–2.4 mmol CO₂ per approximately 5 g of soil. For dead-piñon soil, cumulative CO₂ in amended vessels was 1.3 times that in unamended vessels. Total CO₂ includes carbon from more than one possible source. |

## Limits And Additional Notes

- The two field source conditions were observational.
- The authors tested amendment effects separately for each soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T143844Z-los-alamos-soil-microcosms-and-labelled-cellulose-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Cellulose-derived carbon dioxide in microcosms of live- and dead-piñon root-zone
  soils
started_at: '2026-12-19T14:36:13.550596Z'
finished_at: '2026-12-19T14:38:44.849637Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the local primary article and verified Table 1 soil identity
    and the day-five, day-20 isotope and 30-day gas measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding labelled cellulose changed headspace carbon dioxide in laboratory
  microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented
  38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons and
  42.3% in those from beneath live piñons.
source:
  git_revision: d754c0532a4eccee73cd90d9dd883fe45c811d66
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: aad0e239e1f2d3bd347ea325bc6e0f10aa159ef42281322c6ac46b65c4a980f6
    role: target
  - path: reviews/structured/20261217T152020Z-montpellier-soil-microcosm-drying-rewetting/review.yaml
    sha256: 8c1717c1f4fc8f1669e1d807ef5fd864987580254402c341e7a4502d46a6f08f
    role: context
targets:
- target_id: habitatmech:GOLD.853ee40b1d
  label: soil microcosm
  path: data/habitats/engineered/soil_microcosm.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
scope:
  description: Laboratory microcosms containing soil from beneath live or dead piñons
    at Los Alamos.
  selection: The native habitat is the constructed microcosm containing soil. The
    two root-zone source soils were tested in separate vessels.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.853ee40b1d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil_microcosm.yaml
  locator: Native identity and source attestation
  summary: The native habitat is the constructed microcosm containing soil. The two
    root-zone source soils were tested in separate vessels.
  snapshot_sha256: aad0e239e1f2d3bd347ea325bc6e0f10aa159ef42281322c6ac46b65c4a980f6
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Methods, soil sampling and microcosm design, Table 1
  summary: In February 2009 the authors sampled beneath live and dead piñon pines
    near Los Alamos. Both soils were Hackroy sandy loam. They combined five to seven
    cores per source and compared three cellulose-amended vessels with three unamended
    vessels per soil. These were laboratory replicates.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Results and Figure 1, cumulative carbon dioxide
  summary: At five days total headspace carbon dioxide differed between cellulose-amended
    and unamended vessels for both source soils. The reported P values were below
    0.008 for dead-piñon soil and below 0.002 for live-piñon soil. The headspace was
    sampled before venting.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Results, mass spectrometry of headspace carbon dioxide
  summary: In the amended dead-piñon soil microcosms, ¹³CO₂ represented 38.5 ± 1.4%
    of headspace carbon dioxide at day 20 (mean ± SD of three replicate vessels).
    This is a gas isotope fraction at one time.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Results, mass spectrometry of headspace carbon dioxide
  summary: In the amended live-piñon soil microcosms, ¹³CO₂ represented 42.3 ± 2.6%
    of headspace carbon dioxide at day 20 (mean ± SD of three replicate vessels).
    The paper reports no statistical test comparing this fraction with the dead-piñon
    value.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.07313-11
  locator: Results and Figure 1, 30-day cumulative headspace measurements
  summary: The reported 30-day totals across the two piñon soils and their treatments
    spanned 1.4–2.4 mmol CO₂ per approximately 5 g of soil. For dead-piñon soil, cumulative
    CO₂ in amended vessels was 1.3 times that in unamended vessels. Total CO₂ includes
    carbon from more than one possible source.
  snapshot_sha256: ca19f1333270f1e0bdad660a9d2367005aa9b5b5cff45156f93d216b51cd0e0f
  accessed_at: '2026-12-19T14:38:44.849637Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil_microcosm.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/los-alamos-soil-microcosms-and-labelled-cellulose-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/los-alamos-soil-microcosms-and-labelled-cellulose-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/los-alamos-soil-microcosms-and-labelled-cellulose-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cellulose-derived carbon dioxide in microcosms of live- and dead-piñon root-zone
    soils
  outcome: supported
  summary: Adding labelled cellulose changed headspace carbon dioxide in laboratory
    microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented
    38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons
    and 42.3% in those from beneath live piñons.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: los-alamos-soil-microcosms-and-labelled-cellulose-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Labelled carbon dioxide was measured separately in both piñon soil microcosms
  description: Adding labelled cellulose changed headspace carbon dioxide in laboratory
    microcosms of New Mexico woodland soil. At day 20, labelled carbon dioxide represented
    38.5% of headspace carbon dioxide in amended vessels from beneath dead piñons
    and 42.3% in those from beneath live piñons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add gas-production and isotope results under the conditions tested.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the distinction between replicate vessels and field sites.
  - Distinguish the day-20 isotope fraction from cumulative carbon dioxide and substrate
    recovery.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
limitations:
- The two field source conditions were observational.
- The authors tested amendment effects separately for each soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T152020Z-montpellier-soil-microcosm-drying-rewetting
  relationship: The earlier Montpellier study used a different soil and treatment.
    The sandy longleaf forest study concerns a distinct source soil without gas isotope
    measurements.
```
