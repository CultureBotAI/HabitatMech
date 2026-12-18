# Rainfall partitioning and subsurface flow through proglacial moraine soils at Sustenpass and Klausenpass

- Review: 20261218T094854Z-sustenpass-and-klausenpass-proglacial-soil-water-flow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T09:46:08.579416Z
- Finished UTC: 2026-12-18T09:48:54.074822Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface hydraulic conductivity declined with moraine age along two Swiss sequences. Applied rainfall produced different subsurface flow responses across plots. Two Sustenpass plots already receiving groundwater accounted for much of the difference between sites.

## Scope And Provenance

Vertical hydraulic conductivity and lateral shallow subsurface flow in soils of two Swiss glacier forefields.

Selection: The GOLD path specifies soil at a proglacial site. These authors sampled soil profiles and instrumented soil plots on two glacier forefields in the Swiss Alps.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c31972dd48327f18e01333b50a2c635d401ad212.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a3ca3bd7a0 | data/habitats/terrestrial/proglacial_area.yaml | generated | proglacial soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.a3ca3bd7a0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.a3ca3bd7a0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.a3ca3bd7a0 | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall partitioning and subsurface flow through proglacial moraine soils at Sustenpass and Klausenpass

evidence: supported. Targets: habitatmech:GOLD.a3ca3bd7a0.

Three plots represented each of four moraines per forefield. Ages ranged from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years at Klausenpass. At Sustenpass the youngest and oldest surface medians were 4,320 and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1. At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191 and 20 mm/h at Klausenpass. At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass medians were 9, 69 and 60 mm/h. The authors applied low, medium and high intensity rainfall to each of three 4 × 6 m plots on each moraine. Each forefield had 36 plot experiments. Table 2 lists 13 experiments producing subsurface flow at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine and one response on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses. Two plots on the 30-year Sustenpass moraine received continuous groundwater flow. The third produced no measurable shallow subsurface flow during sprinkling. Including all plots, subsurface runoff averaged 13% of applied water at Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots reduced the Sustenpass average to 2%. Groundwater supplied an estimated 40 ± 5% and 58 ± 7% of shallow subsurface flow in the two groundwater-fed plots. The estimated soil-water contributions on older Sustenpass moraines were 48 ± 5% for one 160-year plot and 42 ± 15% for two 10,000-year plots.

## Findings

### F1: The proglacial soil graphs lack the measured subsurface hydrology of the Swiss moraine sequences

minor / open / confirmed; issue key: sustenpass-and-klausenpass-proglacial-soil-water-flow.

Three plots represented each of four moraines per forefield. Ages ranged from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years at Klausenpass. At Sustenpass the youngest and oldest surface medians were 4,320 and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1. At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191 and 20 mm/h at Klausenpass. At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass medians were 9, 69 and 60 mm/h. The authors applied low, medium and high intensity rainfall to each of three 4 × 6 m plots on each moraine. Each forefield had 36 plot experiments. Table 2 lists 13 experiments producing subsurface flow at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine and one response on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses. Two plots on the 30-year Sustenpass moraine received continuous groundwater flow. The third produced no measurable shallow subsurface flow during sprinkling. Including all plots, subsurface runoff averaged 13% of applied water at Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots reduced the Sustenpass average to 2%. Groundwater supplied an estimated 40 ± 5% and 58 ± 7% of shallow subsurface flow in the two groundwater-fed plots. The estimated soil-water contributions on older Sustenpass moraines were 48 ± 5% for one 160-year plot and 42 ± 15% for two 10,000-year plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add measured soil conductivity and the shallow subsurface response to rainfall, including the contribution of groundwater-fed plots.

- Recalculate surface and subsurface conductivity medians from the original GFZ tables.
- Count positive event rows independently by moraine and site and compare against Table 2 and section 4.2.
- Distinguish the previously curated overland sediment transport study from these subsurface measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/proglacial_area.yaml; Native identity and source attestation | supports | The GOLD path specifies soil at a proglacial site. These authors sampled soil profiles and instrumented soil plots on two glacier forefields in the Swiss Alps. |
| E2 | https://doi.org/10.1029/2021WR030223; Table 1, Figure 2 and section 3.2 | supports | Three plots represented each of four moraines per forefield. Ages ranged from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years at Klausenpass. |
| E3 | https://doi.org/10.1029/2021WR030223; Figure 4 and sections 3.1 and 4.1 | supports | At Sustenpass the youngest and oldest surface medians were 4,320 and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1. |
| E4 | https://doi.org/10.1029/2021WR030223; Figure 4 and section 4.1 | supports | At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191 and 20 mm/h at Klausenpass. |
| E5 | https://doi.org/10.1029/2021WR030223; Figure 4 and section 4.1 | supports | At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass medians were 9, 69 and 60 mm/h. |
| E6 | https://doi.org/10.1029/2021WR030223; Methods 3.2.1 and Table 2 | supports | The authors applied low, medium and high intensity rainfall to each of three 4 × 6 m plots on each moraine. Each forefield had 36 plot experiments. |
| E7 | https://doi.org/10.1029/2021WR030223; Table 2 and section 4.2 | supports | Table 2 lists 13 experiments producing subsurface flow at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine and one response on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses. |
| E8 | https://doi.org/10.1029/2021WR030223; Results 4.2–4.3 and discussion 5.1 | supports | Two plots on the 30-year Sustenpass moraine received continuous groundwater flow. The third produced no measurable shallow subsurface flow during sprinkling. |
| E9 | https://doi.org/10.1029/2021WR030223; Section 4.2 and Figure 6 | supports | Including all plots, subsurface runoff averaged 13% of applied water at Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots reduced the Sustenpass average to 2%. |
| E10 | https://doi.org/10.1029/2021WR030223; Section 4.3, medium-intensity experiments and Figure S7 | supports | Groundwater supplied an estimated 40 ± 5% and 58 ± 7% of shallow subsurface flow in the two groundwater-fed plots. The estimated soil-water contributions on older Sustenpass moraines were 48 ± 5% for one 160-year plot and 42 ± 15% for two 10,000-year plots. |
| E11 | https://doi.org/10.5880/fidgeo.2021.011; HILLSCAPE data table 2 | supports | At Sustenpass the youngest and oldest surface medians were 4,320 and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1. |
| E12 | https://doi.org/10.5880/fidgeo.2021.011; HILLSCAPE data table 5 | supports | At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191 and 20 mm/h at Klausenpass. |
| E13 | https://doi.org/10.5880/fidgeo.2021.011; HILLSCAPE data table 6 | supports | At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass medians were 9, 69 and 60 mm/h. |
| E14 | https://doi.org/10.5880/fidgeo.2021.011; HILLSCAPE data table 7 | supports | Table 2 lists 13 experiments producing subsurface flow at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine and one response on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses. |

## Limits And Additional Notes

- The moraine sequences compare different locations. Soil texture, underlying geology, groundwater supply and vegetation vary with moraine age. Each plot received repeated rainfall treatments.
- Results section 4.2 gives four Klausenpass events with subsurface flow. Table 2 lists five, and the frequencies by moraine imply five. The event counts here are attributed to Table 2.
- Earlier Steigletscher moraine surface-transport experiments overlap this study setting. The present observations describe shallow subsurface flow and conductivity.
- GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1. Both sources support the direction of the surface contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T094854Z-sustenpass-and-klausenpass-proglacial-soil-water-flow
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall partitioning and subsurface flow through proglacial moraine soils
  at Sustenpass and Klausenpass
started_at: '2026-12-18T09:46:08.579416Z'
finished_at: '2026-12-18T09:48:54.074822Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the original article with the archived HILLSCAPE
    data, recalculated depth-specific medians, indexed all positive events, and checked
    the source habitat and its preceding studies.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface hydraulic conductivity declined with moraine age along two Swiss
  sequences. Applied rainfall produced different subsurface flow responses across
  plots. Two Sustenpass plots already receiving groundwater accounted for much of
  the difference between sites.
source:
  git_revision: c31972dd48327f18e01333b50a2c635d401ad212
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/proglacial_area.yaml
    sha256: f7b36cadfcad49bc557c4a2a8fd374057293683d6f741a17bedf07de15c262fe
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T121257Z-hailuogou-proglacial-soil-nutrient-addition/review.yaml
    sha256: 287d54d0a674a47307a23811a79e8d908a8c249f251b1a199462a28cdea0a4f0
    role: context
targets:
- target_id: habitatmech:GOLD.a3ca3bd7a0
  label: proglacial soil
  path: data/habitats/terrestrial/proglacial_area.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/proglacial_area.yaml
    role: Authoritative study graph
scope:
  description: Vertical hydraulic conductivity and lateral shallow subsurface flow
    in soils of two Swiss glacier forefields.
  selection: The GOLD path specifies soil at a proglacial site. These authors sampled
    soil profiles and instrumented soil plots on two glacier forefields in the Swiss
    Alps.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/proglacial_area.yaml
  locator: Native identity and source attestation
  summary: The GOLD path specifies soil at a proglacial site. These authors sampled
    soil profiles and instrumented soil plots on two glacier forefields in the Swiss
    Alps.
  snapshot_sha256: f7b36cadfcad49bc557c4a2a8fd374057293683d6f741a17bedf07de15c262fe
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Table 1, Figure 2 and section 3.2
  summary: Three plots represented each of four moraines per forefield. Ages ranged
    from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years
    at Klausenpass.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Figure 4 and sections 3.1 and 4.1
  summary: At Sustenpass the youngest and oldest surface medians were 4,320 and 540
    mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median
    of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The
    article reports 6,140 mm/h for this median in section 4.1.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Figure 4 and section 4.1
  summary: At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h
    at Sustenpass and 191 and 20 mm/h at Klausenpass.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Figure 4 and section 4.1
  summary: At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on
    the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass
    medians were 9, 69 and 60 mm/h.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Methods 3.2.1 and Table 2
  summary: The authors applied low, medium and high intensity rainfall to each of
    three 4 × 6 m plots on each moraine. Each forefield had 36 plot experiments.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Table 2 and section 4.2
  summary: Table 2 lists 13 experiments producing subsurface flow at Sustenpass and
    five at Klausenpass. It lists no flow on the 13,500-year moraine and one response
    on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Results 4.2–4.3 and discussion 5.1
  summary: Two plots on the 30-year Sustenpass moraine received continuous groundwater
    flow. The third produced no measurable shallow subsurface flow during sprinkling.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Section 4.2 and Figure 6
  summary: Including all plots, subsurface runoff averaged 13% of applied water at
    Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots
    reduced the Sustenpass average to 2%.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.1029/2021WR030223
  locator: Section 4.3, medium-intensity experiments and Figure S7
  summary: Groundwater supplied an estimated 40 ± 5% and 58 ± 7% of shallow subsurface
    flow in the two groundwater-fed plots. The estimated soil-water contributions
    on older Sustenpass moraines were 48 ± 5% for one 160-year plot and 42 ± 15% for
    two 10,000-year plots.
  snapshot_sha256: bcad43f30b40b6a9742f327df608501d6be5891f2cad9a8f4922c07cb7867498
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E11
  kind: primary_source
  reference: https://doi.org/10.5880/fidgeo.2021.011
  locator: HILLSCAPE data table 2
  summary: At Sustenpass the youngest and oldest surface medians were 4,320 and 540
    mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives a median
    of 5,940 mm/h from nine observations for the youngest Klausenpass moraine. The
    article reports 6,140 mm/h for this median in section 4.1.
  snapshot_sha256: 19cefa1e35d52771f10954d07cc21520b437d5cd05379eaaec637158fbae1a5c
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E12
  kind: primary_source
  reference: https://doi.org/10.5880/fidgeo.2021.011
  locator: HILLSCAPE data table 5
  summary: At 5–20 cm the youngest and oldest moraine medians were 194 and 8 mm/h
    at Sustenpass and 191 and 20 mm/h at Klausenpass.
  snapshot_sha256: 19cefa1e35d52771f10954d07cc21520b437d5cd05379eaaec637158fbae1a5c
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E13
  kind: primary_source
  reference: https://doi.org/10.5880/fidgeo.2021.011
  locator: HILLSCAPE data table 6
  summary: At 20–40 cm, medians at Sustenpass were 4 mm/h on the oldest, 75 mm/h on
    the 160-year and 27 mm/h on the youngest moraine. The corresponding Klausenpass
    medians were 9, 69 and 60 mm/h.
  snapshot_sha256: 19cefa1e35d52771f10954d07cc21520b437d5cd05379eaaec637158fbae1a5c
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
- evidence_id: E14
  kind: primary_source
  reference: https://doi.org/10.5880/fidgeo.2021.011
  locator: HILLSCAPE data table 7
  summary: Table 2 lists 13 experiments producing subsurface flow at Sustenpass and
    five at Klausenpass. It lists no flow on the 13,500-year moraine and one response
    on the 4,900-year moraine. GFZ Table 7 independently lists the same 18 responses.
  snapshot_sha256: 19cefa1e35d52771f10954d07cc21520b437d5cd05379eaaec637158fbae1a5c
  accessed_at: '2026-12-18T09:48:54.074822Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/proglacial_area.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/sustenpass-and-klausenpass-proglacial-soil-water-flow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/sustenpass-and-klausenpass-proglacial-soil-water-flow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-egg-newport-c384/.temp/sustenpass-and-klausenpass-proglacial-soil-water-flow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall partitioning and subsurface flow through proglacial moraine soils
    at Sustenpass and Klausenpass
  outcome: supported
  summary: Three plots represented each of four moraines per forefield. Ages ranged
    from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years
    at Klausenpass. At Sustenpass the youngest and oldest surface medians were 4,320
    and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives
    a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine.
    The article reports 6,140 mm/h for this median in section 4.1. At 5–20 cm the
    youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191
    and 20 mm/h at Klausenpass. At 20–40 cm, medians at Sustenpass were 4 mm/h on
    the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding
    Klausenpass medians were 9, 69 and 60 mm/h. The authors applied low, medium and
    high intensity rainfall to each of three 4 × 6 m plots on each moraine. Each forefield
    had 36 plot experiments. Table 2 lists 13 experiments producing subsurface flow
    at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine
    and one response on the 4,900-year moraine. GFZ Table 7 independently lists the
    same 18 responses. Two plots on the 30-year Sustenpass moraine received continuous
    groundwater flow. The third produced no measurable shallow subsurface flow during
    sprinkling. Including all plots, subsurface runoff averaged 13% of applied water
    at Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots
    reduced the Sustenpass average to 2%. Groundwater supplied an estimated 40 ± 5%
    and 58 ± 7% of shallow subsurface flow in the two groundwater-fed plots. The estimated
    soil-water contributions on older Sustenpass moraines were 48 ± 5% for one 160-year
    plot and 42 ± 15% for two 10,000-year plots.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
  - E11
  - E12
  - E13
  - E14
findings:
- finding_id: F1
  issue_key: sustenpass-and-klausenpass-proglacial-soil-water-flow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The proglacial soil graphs lack the measured subsurface hydrology of the
    Swiss moraine sequences
  description: Three plots represented each of four moraines per forefield. Ages ranged
    from 30 to about 10,000 years at Sustenpass and from 80 to about 13,500 years
    at Klausenpass. At Sustenpass the youngest and oldest surface medians were 4,320
    and 540 mm/h. At Klausenpass the oldest median was 900 mm/h. GFZ Table 2 gives
    a median of 5,940 mm/h from nine observations for the youngest Klausenpass moraine.
    The article reports 6,140 mm/h for this median in section 4.1. At 5–20 cm the
    youngest and oldest moraine medians were 194 and 8 mm/h at Sustenpass and 191
    and 20 mm/h at Klausenpass. At 20–40 cm, medians at Sustenpass were 4 mm/h on
    the oldest, 75 mm/h on the 160-year and 27 mm/h on the youngest moraine. The corresponding
    Klausenpass medians were 9, 69 and 60 mm/h. The authors applied low, medium and
    high intensity rainfall to each of three 4 × 6 m plots on each moraine. Each forefield
    had 36 plot experiments. Table 2 lists 13 experiments producing subsurface flow
    at Sustenpass and five at Klausenpass. It lists no flow on the 13,500-year moraine
    and one response on the 4,900-year moraine. GFZ Table 7 independently lists the
    same 18 responses. Two plots on the 30-year Sustenpass moraine received continuous
    groundwater flow. The third produced no measurable shallow subsurface flow during
    sprinkling. Including all plots, subsurface runoff averaged 13% of applied water
    at Sustenpass and below 1% at Klausenpass. Omitting the two groundwater-fed plots
    reduced the Sustenpass average to 2%. Groundwater supplied an estimated 40 ± 5%
    and 58 ± 7% of shallow subsurface flow in the two groundwater-fed plots. The estimated
    soil-water contributions on older Sustenpass moraines were 48 ± 5% for one 160-year
    plot and 42 ± 15% for two 10,000-year plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
  - E11
  - E12
  - E13
  - E14
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/proglacial_area.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measured soil conductivity and the shallow subsurface response
    to rainfall, including the contribution of groundwater-fed plots.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate surface and subsurface conductivity medians from the original GFZ
    tables.
  - Count positive event rows independently by moraine and site and compare against
    Table 2 and section 4.2.
  - Distinguish the previously curated overland sediment transport study from these
    subsurface measurements.
  target_ids:
  - habitatmech:GOLD.a3ca3bd7a0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/proglacial_area.yaml
    role: Authoritative study graph
limitations:
- The moraine sequences compare different locations. Soil texture, underlying geology,
  groundwater supply and vegetation vary with moraine age. Each plot received repeated
  rainfall treatments.
- Results section 4.2 gives four Klausenpass events with subsurface flow. Table 2
  lists five, and the frequencies by moraine imply five. The event counts here are
  attributed to Table 2.
- Earlier Steigletscher moraine surface-transport experiments overlap this study setting.
  The present observations describe shallow subsurface flow and conductivity.
- GFZ Table 2 gives a median of 5,940 mm/h from nine observations for the youngest
  Klausenpass moraine. The article reports 6,140 mm/h for this median in section 4.1.
  Both sources support the direction of the surface contrast.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T121257Z-hailuogou-proglacial-soil-nutrient-addition
  relationship: follows_up
```
