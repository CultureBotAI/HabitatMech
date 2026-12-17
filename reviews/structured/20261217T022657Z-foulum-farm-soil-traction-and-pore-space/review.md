# Tractor traction and repeated trailer traffic compact arable farm soil at Foulum

- Review: 20261217T022657Z-foulum-farm-soil-traction-and-pore-space
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:25:29.647605Z
- Finished UTC: 2026-12-17T02:26:57.677651Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

High tractor drawbar pull reduced air permeability in upper-soil cores. Six passive trailer-wheel passes increased soil bulk density, and repeated passes raised field penetration resistance.

## Scope And Provenance

The June 2018 tractor and trailer experiment on arable sandy loam at Foulum, Denmark.

Selection: The experiment took place in cropland with cereal stubble. The study sampled soil beneath wheel tracks and in untrafficked reference plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79ec40ecdb3497eb3d2be853c684698b57166cfc.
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

### Tractor traction and repeated wheeling alter pore space and soil resistance

evidence: supported. Targets: ENVO:00005749.

At Foulum, Denmark, investigators applied tractor and trailer traffic to an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil moisture was close to field capacity. They measured track penetration resistance in place and took intact cores centred near 16 cm. After one tractor pass at high drawbar pull, cores from the tractor track had lower Darcian air permeability than untrafficked reference soil (1.35 versus 12.9 µm²) and lower effective air-filled porosity (0.10 versus 0.16 m³ m⁻³). These core measurements used a matric potential of −100 hPa. Six passes of a passive trailer wheel increased mean dry bulk density at about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three passes ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass treatment. Mean field penetration resistance over 10–20 cm depth increased with the number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R² = 0.80, P = 0.039).

## Findings

### F1: High tractor traction reduced core permeability and repeated trailer traffic compacted the soil

minor / open / confirmed; issue key: foulum-farm-soil-traction-and-pore-space.

At Foulum, Denmark, investigators applied tractor and trailer traffic to an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil moisture was close to field capacity. They measured track penetration resistance in place and took intact cores centred near 16 cm. After one tractor pass at high drawbar pull, cores from the tractor track had lower Darcian air permeability than untrafficked reference soil (1.35 versus 12.9 µm²) and lower effective air-filled porosity (0.10 versus 0.16 m³ m⁻³). These core measurements used a matric potential of −100 hPa. Six passes of a passive trailer wheel increased mean dry bulk density at about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three passes ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass treatment. Mean field penetration resistance over 10–20 cm depth increased with the number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R² = 0.80, P = 0.039).

## Recommended Actions And Acceptance Checks

### ACT1

Add field traffic comparisons in arable soil, distinguishing intact-core measurements from field penetration tests.

- Check tractor-only and passive-trailer track labels.
- Give the depth and matric potential for core measurements.
- Limit the penetration-resistance slope to the upper 10–20 cm interval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/farm_soil.yaml; Native identity and source attestation | supports | The experiment took place in cropland with cereal stubble. The study sampled soil beneath wheel tracks and in untrafficked reference plots. |
| E2 | https://doi.org/10.1016/j.still.2021.105128; Sections 2.1–2.4 and Figure 1. | supports | At Foulum, Denmark, investigators applied tractor and trailer traffic to an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil moisture was close to field capacity. They measured track penetration resistance in place and took intact cores centred near 16 cm. |
| E3 | https://doi.org/10.1016/j.still.2021.105128; Section 3.2 and Figure 5D–F, high tractor drawbar pull and reference. | supports | After one tractor pass at high drawbar pull, cores from the tractor track had lower Darcian air permeability than untrafficked reference soil (1.35 versus 12.9 µm²) and lower effective air-filled porosity (0.10 versus 0.16 m³ m⁻³). These core measurements used a matric potential of −100 hPa. |
| E4 | https://doi.org/10.1016/j.still.2021.105128; Section 3.2 and Figure 5A, passive trailer-wheel passes. | supports | Six passes of a passive trailer wheel increased mean dry bulk density at about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three passes ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass treatment. |
| E5 | https://doi.org/10.1016/j.still.2021.105128; Table 3 and Figure 4, average resistance at 10–20 cm and number of passes. | supports | Mean field penetration resistance over 10–20 cm depth increased with the number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R² = 0.80, P = 0.039). |

## Limits And Additional Notes

- The study involved a single sandy-loam field close to field capacity. Crop yield was outside the experiment.
- Air permeability and pore space were measured on equilibrated cores and apply to the stated matric potential.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T022657Z-foulum-farm-soil-traction-and-pore-space
kind: record
repository: CultureBotAI/HabitatMech
title: Tractor traction and repeated trailer traffic compact arable farm soil at Foulum
started_at: '2026-12-17T02:25:29.647605Z'
finished_at: '2026-12-17T02:26:57.677651Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the experimental design and checked treatment labels, sampling
    depths, regression and pairwise contrasts against Figures 3–5 and Table 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: High tractor drawbar pull reduced air permeability in upper-soil cores. Six
  passive trailer-wheel passes increased soil bulk density, and repeated passes raised
  field penetration resistance.
source:
  git_revision: 79ec40ecdb3497eb3d2be853c684698b57166cfc
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: 56fa7f0fe2fdc05381319ece1e65ba945255d9d5b603c8b6bbf4e9a073dbdbf5
    role: target
  - path: reviews/structured/20261215T225418Z-therwil-farm-soil-rainout/review.yaml
    sha256: 9ad14e302fc31e2224e440b059b5003e71e7aa4497272282f74bf38e4aed953c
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
  description: The June 2018 tractor and trailer experiment on arable sandy loam at
    Foulum, Denmark.
  selection: The experiment took place in cropland with cereal stubble. The study
    sampled soil beneath wheel tracks and in untrafficked reference plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005749
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/farm_soil.yaml
  locator: Native identity and source attestation
  summary: The experiment took place in cropland with cereal stubble. The study sampled
    soil beneath wheel tracks and in untrafficked reference plots.
  snapshot_sha256: 56fa7f0fe2fdc05381319ece1e65ba945255d9d5b603c8b6bbf4e9a073dbdbf5
  accessed_at: '2026-12-17T02:26:57.677651Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2021.105128
  locator: Sections 2.1–2.4 and Figure 1.
  summary: At Foulum, Denmark, investigators applied tractor and trailer traffic to
    an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil
    moisture was close to field capacity. They measured track penetration resistance
    in place and took intact cores centred near 16 cm.
  snapshot_sha256: 964efa72afb6836d864081026b6bfed4b124681647e639ef393d49f57c594ad7
  accessed_at: '2026-12-17T02:26:57.677651Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2021.105128
  locator: Section 3.2 and Figure 5D–F, high tractor drawbar pull and reference.
  summary: After one tractor pass at high drawbar pull, cores from the tractor track
    had lower Darcian air permeability than untrafficked reference soil (1.35 versus
    12.9 µm²) and lower effective air-filled porosity (0.10 versus 0.16 m³ m⁻³). These
    core measurements used a matric potential of −100 hPa.
  snapshot_sha256: 964efa72afb6836d864081026b6bfed4b124681647e639ef393d49f57c594ad7
  accessed_at: '2026-12-17T02:26:57.677651Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2021.105128
  locator: Section 3.2 and Figure 5A, passive trailer-wheel passes.
  summary: Six passes of a passive trailer wheel increased mean dry bulk density at
    about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three passes
    ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass treatment.
  snapshot_sha256: 964efa72afb6836d864081026b6bfed4b124681647e639ef393d49f57c594ad7
  accessed_at: '2026-12-17T02:26:57.677651Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2021.105128
  locator: Table 3 and Figure 4, average resistance at 10–20 cm and number of passes.
  summary: Mean field penetration resistance over 10–20 cm depth increased with the
    number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R² =
    0.80, P = 0.039).
  snapshot_sha256: 964efa72afb6836d864081026b6bfed4b124681647e639ef393d49f57c594ad7
  accessed_at: '2026-12-17T02:26:57.677651Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/foulum-farm-soil-traction-and-pore-space/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/foulum-farm-soil-traction-and-pore-space/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/foulum-farm-soil-traction-and-pore-space/projected.tsv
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
  topic: Tractor traction and repeated wheeling alter pore space and soil resistance
  outcome: supported
  summary: At Foulum, Denmark, investigators applied tractor and trailer traffic to
    an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil
    moisture was close to field capacity. They measured track penetration resistance
    in place and took intact cores centred near 16 cm. After one tractor pass at high
    drawbar pull, cores from the tractor track had lower Darcian air permeability
    than untrafficked reference soil (1.35 versus 12.9 µm²) and lower effective air-filled
    porosity (0.10 versus 0.16 m³ m⁻³). These core measurements used a matric potential
    of −100 hPa. Six passes of a passive trailer wheel increased mean dry bulk density
    at about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three
    passes ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass
    treatment. Mean field penetration resistance over 10–20 cm depth increased with
    the number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R²
    = 0.80, P = 0.039).
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: foulum-farm-soil-traction-and-pore-space
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: High tractor traction reduced core permeability and repeated trailer traffic
    compacted the soil
  description: At Foulum, Denmark, investigators applied tractor and trailer traffic
    to an arable sandy loam in June 2018. Each of three blocks had eight plots. Soil
    moisture was close to field capacity. They measured track penetration resistance
    in place and took intact cores centred near 16 cm. After one tractor pass at high
    drawbar pull, cores from the tractor track had lower Darcian air permeability
    than untrafficked reference soil (1.35 versus 12.9 µm²) and lower effective air-filled
    porosity (0.10 versus 0.16 m³ m⁻³). These core measurements used a matric potential
    of −100 hPa. Six passes of a passive trailer wheel increased mean dry bulk density
    at about 16 cm to 1.57 Mg m⁻³. Reference soil and soil after one, two or three
    passes ranged from 1.41 to 1.47 Mg m⁻³ and differed significantly from the six-pass
    treatment. Mean field penetration resistance over 10–20 cm depth increased with
    the number of passive wheel passes. The fitted slope was 0.090 MPa per pass (R²
    = 0.80, P = 0.039).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field traffic comparisons in arable soil, distinguishing intact-core
    measurements from field penetration tests.
  finding_ids:
  - F1
  acceptance_checks:
  - Check tractor-only and passive-trailer track labels.
  - Give the depth and matric potential for core measurements.
  - Limit the penetration-resistance slope to the upper 10–20 cm interval.
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
limitations:
- The study involved a single sandy-loam field close to field capacity. Crop yield
  was outside the experiment.
- Air permeability and pore space were measured on equilibrated cores and apply to
  the stated matric potential.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T225418Z-therwil-farm-soil-rainout
  relationship: The Therwil review addressed rain exclusion. This experiment measured
    how field traffic and traction altered soil structure.
```
