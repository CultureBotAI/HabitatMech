# Soil density, ignition loss and particle size along a coal-spoil hillside in Ohio

- Review: 20261217T033752Z-huff-run-mine-soil-spoil-chronosequence
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:35:40.589176Z
- Finished UTC: 2026-12-17T03:37:52.949366Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soils on younger uphill spoil were denser and lost less mass on ignition than those on older downhill spoil. Particle diameter within the clay-sized fraction also increased uphill.

## Scope And Provenance

Mine soils sampled beneath the surface organic layer of spoil piles in the Huff Run watershed.

Selection: The soils occur on waste material deposited during surface coal mining.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8e81eddf69d53a98884698fd73d9ce9298e61e4b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.17a7055549 | data/habitats/terrestrial/mine__d26624ca.yaml | generated | mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.17a7055549 | The native validation passed. |

## Scientific And Domain Assessments

### Physical soil properties along an unreclaimed mine-spoil transect

evidence: supported. Targets: habitatmech:GOLD.17a7055549.

Eleven soils on unreclaimed coal-spoil piles were sampled along one hillside in the Huff Run watershed, Ohio. Historical mining progressed uphill, placing the older spoil downslope. Bulk dry density ranged from 0.96 to 1.50 g/cm³ and increased toward the higher, younger piles (Spearman ρ = 0.864, P = 0.0006). The authors noted that the core at pile 9 did not retain its integrity. Loss on ignition ranged from 5.93% to 21.55% by mass and decreased toward the higher, younger piles (ρ = −0.809, P = 0.003). This measure approximates organic matter and can include mass lost from minerals during heating. Mean diameter within the clay-sized particle mode increased uphill (ρ = 0.845, P = 0.001). The clay-sized proportion of the sample showed no significant overall trend (P = 0.5892).

## Findings

### F1: Younger uphill spoil had denser soil and lower ignition loss than older downhill spoil

minor / open / confirmed; issue key: huff-run-mine-soil-spoil-chronosequence.

Eleven soils on unreclaimed coal-spoil piles were sampled along one hillside in the Huff Run watershed, Ohio. Historical mining progressed uphill, placing the older spoil downslope. Bulk dry density ranged from 0.96 to 1.50 g/cm³ and increased toward the higher, younger piles (Spearman ρ = 0.864, P = 0.0006). The authors noted that the core at pile 9 did not retain its integrity. Loss on ignition ranged from 5.93% to 21.55% by mass and decreased toward the higher, younger piles (ρ = −0.809, P = 0.003). This measure approximates organic matter and can include mass lost from minerals during heating. Mean diameter within the clay-sized particle mode increased uphill (ρ = 0.845, P = 0.001). The clay-sized proportion of the sample showed no significant overall trend (P = 0.5892).

## Recommended Actions And Acceptance Checks

### ACT1

Add field measurements of bulk density, loss on ignition and clay-mode particle diameter.

- Retain the elevation-based inference of spoil age.
- Separate clay-sized particle diameter from the proportion of clay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mine__d26624ca.yaml; Native identity and source attestation | supports | The soils occur on waste material deposited during surface coal mining. |
| E2 | https://doi.org/10.3390/soilsystems7020059; Methods 2.1 and Figure 1. | supports | Eleven soils on unreclaimed coal-spoil piles were sampled along one hillside in the Huff Run watershed, Ohio. Historical mining progressed uphill, placing the older spoil downslope. |
| E3 | https://doi.org/10.3390/soilsystems7020059; Results 3.1, Figure 2A. | supports | Bulk dry density ranged from 0.96 to 1.50 g/cm³ and increased toward the higher, younger piles (Spearman ρ = 0.864, P = 0.0006). The authors noted that the core at pile 9 did not retain its integrity. |
| E4 | https://doi.org/10.3390/soilsystems7020059; Methods 2.2.1 and Results 3.1, Figure 2B. | supports | Loss on ignition ranged from 5.93% to 21.55% by mass and decreased toward the higher, younger piles (ρ = −0.809, P = 0.003). This measure approximates organic matter and can include mass lost from minerals during heating. |
| E5 | https://doi.org/10.3390/soilsystems7020059; Results 3.2 and Figure S3. | supports | Mean diameter within the clay-sized particle mode increased uphill (ρ = 0.845, P = 0.001). The clay-sized proportion of the sample showed no significant overall trend (P = 0.5892). |

## Limits And Additional Notes

- Depositional history, elevation and spoil composition can covary.
- The measurements compare distinct spoil piles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T033752Z-huff-run-mine-soil-spoil-chronosequence
kind: record
repository: CultureBotAI/HabitatMech
title: Soil density, ignition loss and particle size along a coal-spoil hillside in
  Ohio
started_at: '2026-12-17T03:35:40.589176Z'
finished_at: '2026-12-17T03:37:52.949366Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the order of emplacement and the density, loss-on-ignition
    and particle-size results in the original field study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soils on younger uphill spoil were denser and lost less mass on ignition
  than those on older downhill spoil. Particle diameter within the clay-sized fraction
  also increased uphill.
source:
  git_revision: 8e81eddf69d53a98884698fd73d9ce9298e61e4b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mine__d26624ca.yaml
    sha256: 48a74414f03a44b3d51652be1109b23b6a9fd3e11653eb2532759d5aa3f880a1
    role: target
  - path: reviews/structured/20261216T031625Z-schuylkill-mine-soil/review.yaml
    sha256: 752939b13fd1f2ca815102855bf497eb65f4fe036f704c8b443c063771c97ffe
    role: context
targets:
- target_id: habitatmech:GOLD.17a7055549
  label: mine soil
  path: data/habitats/terrestrial/mine__d26624ca.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
scope:
  description: Mine soils sampled beneath the surface organic layer of spoil piles
    in the Huff Run watershed.
  selection: The soils occur on waste material deposited during surface coal mining.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.17a7055549
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mine__d26624ca.yaml
  locator: Native identity and source attestation
  summary: The soils occur on waste material deposited during surface coal mining.
  snapshot_sha256: 48a74414f03a44b3d51652be1109b23b6a9fd3e11653eb2532759d5aa3f880a1
  accessed_at: '2026-12-17T03:37:52.949366Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/soilsystems7020059
  locator: Methods 2.1 and Figure 1.
  summary: Eleven soils on unreclaimed coal-spoil piles were sampled along one hillside
    in the Huff Run watershed, Ohio. Historical mining progressed uphill, placing
    the older spoil downslope.
  snapshot_sha256: 1afc4e44ae677a77fffb2e9a2a7632645d8a0ca9aa5c2d61c9074f4ec1d11c1a
  accessed_at: '2026-12-17T03:37:52.949366Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/soilsystems7020059
  locator: Results 3.1, Figure 2A.
  summary: Bulk dry density ranged from 0.96 to 1.50 g/cm³ and increased toward the
    higher, younger piles (Spearman ρ = 0.864, P = 0.0006). The authors noted that
    the core at pile 9 did not retain its integrity.
  snapshot_sha256: 1afc4e44ae677a77fffb2e9a2a7632645d8a0ca9aa5c2d61c9074f4ec1d11c1a
  accessed_at: '2026-12-17T03:37:52.949366Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/soilsystems7020059
  locator: Methods 2.2.1 and Results 3.1, Figure 2B.
  summary: Loss on ignition ranged from 5.93% to 21.55% by mass and decreased toward
    the higher, younger piles (ρ = −0.809, P = 0.003). This measure approximates organic
    matter and can include mass lost from minerals during heating.
  snapshot_sha256: 1afc4e44ae677a77fffb2e9a2a7632645d8a0ca9aa5c2d61c9074f4ec1d11c1a
  accessed_at: '2026-12-17T03:37:52.949366Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/soilsystems7020059
  locator: Results 3.2 and Figure S3.
  summary: Mean diameter within the clay-sized particle mode increased uphill (ρ =
    0.845, P = 0.001). The clay-sized proportion of the sample showed no significant
    overall trend (P = 0.5892).
  snapshot_sha256: 1afc4e44ae677a77fffb2e9a2a7632645d8a0ca9aa5c2d61c9074f4ec1d11c1a
  accessed_at: '2026-12-17T03:37:52.949366Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mine__d26624ca.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/huff-run-mine-soil-spoil-chronosequence/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/huff-run-mine-soil-spoil-chronosequence/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/huff-run-mine-soil-spoil-chronosequence/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.17a7055549
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical soil properties along an unreclaimed mine-spoil transect
  outcome: supported
  summary: Eleven soils on unreclaimed coal-spoil piles were sampled along one hillside
    in the Huff Run watershed, Ohio. Historical mining progressed uphill, placing
    the older spoil downslope. Bulk dry density ranged from 0.96 to 1.50 g/cm³ and
    increased toward the higher, younger piles (Spearman ρ = 0.864, P = 0.0006). The
    authors noted that the core at pile 9 did not retain its integrity. Loss on ignition
    ranged from 5.93% to 21.55% by mass and decreased toward the higher, younger piles
    (ρ = −0.809, P = 0.003). This measure approximates organic matter and can include
    mass lost from minerals during heating. Mean diameter within the clay-sized particle
    mode increased uphill (ρ = 0.845, P = 0.001). The clay-sized proportion of the
    sample showed no significant overall trend (P = 0.5892).
  target_ids:
  - habitatmech:GOLD.17a7055549
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: huff-run-mine-soil-spoil-chronosequence
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Younger uphill spoil had denser soil and lower ignition loss than older downhill
    spoil
  description: Eleven soils on unreclaimed coal-spoil piles were sampled along one
    hillside in the Huff Run watershed, Ohio. Historical mining progressed uphill,
    placing the older spoil downslope. Bulk dry density ranged from 0.96 to 1.50 g/cm³
    and increased toward the higher, younger piles (Spearman ρ = 0.864, P = 0.0006).
    The authors noted that the core at pile 9 did not retain its integrity. Loss on
    ignition ranged from 5.93% to 21.55% by mass and decreased toward the higher,
    younger piles (ρ = −0.809, P = 0.003). This measure approximates organic matter
    and can include mass lost from minerals during heating. Mean diameter within the
    clay-sized particle mode increased uphill (ρ = 0.845, P = 0.001). The clay-sized
    proportion of the sample showed no significant overall trend (P = 0.5892).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field measurements of bulk density, loss on ignition and clay-mode
    particle diameter.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the elevation-based inference of spoil age.
  - Separate clay-sized particle diameter from the proportion of clay.
  target_ids:
  - habitatmech:GOLD.17a7055549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine__d26624ca.yaml
    role: Authoritative study graph
limitations:
- Depositional history, elevation and spoil composition can covary.
- The measurements compare distinct spoil piles.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T031625Z-schuylkill-mine-soil
  relationship: The Pennsylvania study tested soil amendments. The Ohio study compares
    soils developing on untreated spoil.
```
