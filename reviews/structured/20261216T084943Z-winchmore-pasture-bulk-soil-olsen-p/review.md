# Long-term pasture management and topsoil Olsen phosphorus at Winchmore

- Review: 20261216T084943Z-winchmore-pasture-bulk-soil-olsen-p
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T08:35:46.100936Z
- Finished UTC: 2026-12-16T08:49:43.705188Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75, 21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes, respectively. These are arithmetic means of four plot composites per regime, calculated from the authors’ archived measurements.

## Scope And Provenance

The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore stony silt loam (Orthic Brown soil). The trial used randomized blocks with four fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores per plot to 75 mm.

Selection: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore stony silt loam (Orthic Brown soil).
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3f7014837a | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml | generated | pasture bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.3f7014837a | The native baseline passed. |
| Strict baseline | passed | True | habitatmech:GOLD.3f7014837a | The original record passed strict validation. |
| Native overlay | passed | True | habitatmech:GOLD.3f7014837a | The two-study overlay passed validation. |
| Projected record | passed | True | habitatmech:GOLD.3f7014837a | The projection preserved the carbon-tracer graph and changed only this owner. |

## Scientific And Domain Assessments

### Pasture topsoil source

identity: supported. Targets: habitatmech:GOLD.3f7014837a.

The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore stony silt loam (Orthic Brown soil).

### Randomized field plots and management regimes

scope: supported. Targets: habitatmech:GOLD.3f7014837a.

The trial used randomized blocks with four fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores per plot to 75 mm.

### Plot-level Olsen phosphorus

quantity: supported. Targets: habitatmech:GOLD.3f7014837a.

On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75, 21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes, respectively. These are arithmetic means of four plot composites per regime, calculated from the authors’ archived measurements.

### Depth, measurement basis and replication

evidence: supported. Targets: habitatmech:GOLD.3f7014837a.

The fertiliser rates are masses of commercial single superphosphate. The pasture trial also used treatment-specific stocking rates. The comparison measures the assigned management regimes together. The workbook reports mg/kg and documents originally volumetric mg/L values treated as numerically equal on the basis of measured mean soil bulk density, 0.995 g/cm³. Olsen P is an extractable concentration. Total P inventory, runoff and leaching were outside this comparison. Ten core subsamples support one composite plot observation. Four blocks supply four field replicates per regime. The computed means describe a single date, without an additional pairwise test. The source does not identify Winchmore as a frozen GOLD occurrence. The previous laboratory necromass-carbon finding and its resolved scientific follow-up are independent.

## Findings

### F1: Long-term pasture management and topsoil Olsen phosphorus at Winchmore

minor / open / confirmed; issue key: winchmore-pasture-bulk-topsoil-olsen-phosphorus.

The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore stony silt loam (Orthic Brown soil). The trial used randomized blocks with four fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores per plot to 75 mm.

## Recommended Actions And Acceptance Checks

### A1

Add the field regime comparison and plot-level concentration readback.

- Preserve the separate carbon-tracer graph, cumulative history, source identity and prior finding lineage.
- Verify original plot-level values, native forced canary, strict record, evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml; Native pasture bulk soil and prior graph | supports | The native pasture bulk soil already has a laboratory carbon-tracer graph. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Frozen GOLD 8078 | supports | Environmental &gt; Terrestrial &gt; Soil &gt; Pasture &gt; Bulk soil, zero counted assertions. |
| E3 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; Applied review, F4 | supports | The separate necromass-carbon follow-up resolved the original F3 finding. |
| E4 | https://doi.org/10.1038/s41597-021-00841-x; Experimental design, Fig. 1 and Step 1, soil sampling | supports | The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore stony silt loam (Orthic Brown soil). The trial used randomized blocks with four fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores per plot to 75 mm. |
| E5 | https://doi.org/10.6084/m9.figshare.13530209.v1; Winchmore Database v1, Fertiliser trial soil chemistry data.xlsx, Soil chemistry data, rows 4337–4356, Metadata B15 and A26 | supports | On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75, 21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes, respectively. These are arithmetic means of four plot composites per regime, calculated from the authors’ archived measurements. The workbook reports mg/kg and documents originally volumetric mg/L values treated as numerically equal on the basis of measured mean soil bulk density, 0.995 g/cm³. Olsen P is an extractable concentration. Total P inventory, runoff and leaching were outside this comparison. |

## Limits And Additional Notes

- The fertiliser rates are masses of commercial single superphosphate. The pasture trial also used treatment-specific stocking rates. The comparison measures the assigned management regimes together.
- The workbook reports mg/kg and documents originally volumetric mg/L values treated as numerically equal on the basis of measured mean soil bulk density, 0.995 g/cm³. Olsen P is an extractable concentration. Total P inventory, runoff and leaching were outside this comparison.
- Ten core subsamples support one composite plot observation. Four blocks supply four field replicates per regime. The computed means describe a single date, without an additional pairwise test.
- The source does not identify Winchmore as a frozen GOLD occurrence. The previous laboratory necromass-carbon finding and its resolved scientific follow-up are independent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T084943Z-winchmore-pasture-bulk-soil-olsen-p
kind: record
repository: CultureBotAI/HabitatMech
title: Long-term pasture management and topsoil Olsen phosphorus at Winchmore
started_at: '2026-12-16T08:35:46.100936Z'
finished_at: '2026-12-16T08:49:43.705188Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    sha256: dc84bf64457a4ab78d895cb3a92f4bd243c29d01e0b1bc7c474af9c080b343d9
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
  - path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
    sha256: 030440d5cf1f3d1a1b2c5b55b571b658fb316b118ff7c2efe0481461dae39124
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T123149Z-pasture-bulk-soil-graph-rebased/review.yaml
    sha256: 2860a95c7ea479d9b961e24f23a6e16762174535778c0e7674fbfc05a87ad5ec
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.3f7014837a
  path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  kind: generated
  label: pasture bulk soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative overlay for pasture bulk soil
scope:
  description: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled
    bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore
    stony silt loam (Orthic Brown soil). The trial used randomized blocks with four
    fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep
    mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single
    superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores
    per plot to 75 mm.
  selection: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk
    topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore
    stony silt loam (Orthic Brown soil).
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3f7014837a
summary: On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75,
  21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹
  regimes, respectively. These are arithmetic means of four plot composites per regime,
  calculated from the authors’ archived measurements.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The native baseline passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The original record passed strict validation.
- check_id: C3
  name: Native overlay
  command: just validate-causal .temp/winchmore-pasture-bulk-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The two-study overlay passed validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/winchmore-pasture-bulk-phosphorus/bulk_soil__a7f51ed8.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The projection preserved the carbon-tracer graph and changed only this
    owner.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  locator: Native pasture bulk soil and prior graph
  summary: The native pasture bulk soil already has a laboratory carbon-tracer graph.
  support: supports
  accessed_at: '2026-12-16T08:49:43.681163Z'
  snapshot_sha256: 030440d5cf1f3d1a1b2c5b55b571b658fb316b118ff7c2efe0481461dae39124
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Frozen GOLD 8078
  summary: Environmental > Terrestrial > Soil > Pasture > Bulk soil, zero counted
    assertions.
  support: supports
  accessed_at: '2026-12-16T08:49:43.681163Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: Applied review, F4
  summary: The separate necromass-carbon follow-up resolved the original F3 finding.
  support: supports
  accessed_at: '2026-12-16T08:49:43.681163Z'
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41597-021-00841-x
  locator: Experimental design, Fig. 1 and Step 1, soil sampling
  summary: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk
    topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore
    stony silt loam (Orthic Brown soil). The trial used randomized blocks with four
    fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep
    mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single
    superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores
    per plot to 75 mm.
  support: supports
  accessed_at: '2026-12-16T08:49:43.681163Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.13530209.v1
  locator: Winchmore Database v1, Fertiliser trial soil chemistry data.xlsx, Soil
    chemistry data, rows 4337–4356, Metadata B15 and A26
  summary: On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75,
    21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹
    regimes, respectively. These are arithmetic means of four plot composites per
    regime, calculated from the authors’ archived measurements. The workbook reports
    mg/kg and documents originally volumetric mg/L values treated as numerically equal
    on the basis of measured mean soil bulk density, 0.995 g/cm³. Olsen P is an extractable
    concentration. Total P inventory, runoff and leaching were outside this comparison.
  support: supports
  accessed_at: '2026-12-16T08:49:43.681163Z'
assessments:
- assessment_id: A1
  area: identity
  topic: Pasture topsoil source
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled bulk
    topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore
    stony silt loam (Orthic Brown soil).
- assessment_id: A2
  area: scope
  topic: Randomized field plots and management regimes
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E3
  - E4
  summary: The trial used randomized blocks with four fenced 0.09-ha irrigation bays
    per treatment. The study describes separate sheep mobs at 6, 11 and 17 stock units
    per replicate for the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹ regimes.
    The standard soil sample composited ten cores per plot to 75 mm.
- assessment_id: A3
  area: quantity
  topic: Plot-level Olsen phosphorus
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E4
  - E5
  summary: On 28 May 2019, mean Olsen-extractable P in the 0–75 mm bulk soil was 4.75,
    21.0 and 70.25 mg/kg in the nil, 188 and 376 kg single superphosphate ha⁻¹ yr⁻¹
    regimes, respectively. These are arithmetic means of four plot composites per
    regime, calculated from the authors’ archived measurements.
- assessment_id: A4
  area: evidence
  topic: Depth, measurement basis and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E4
  - E5
  summary: The fertiliser rates are masses of commercial single superphosphate. The
    pasture trial also used treatment-specific stocking rates. The comparison measures
    the assigned management regimes together. The workbook reports mg/kg and documents
    originally volumetric mg/L values treated as numerically equal on the basis of
    measured mean soil bulk density, 0.995 g/cm³. Olsen P is an extractable concentration.
    Total P inventory, runoff and leaching were outside this comparison. Ten core
    subsamples support one composite plot observation. Four blocks supply four field
    replicates per regime. The computed means describe a single date, without an additional
    pairwise test. The source does not identify Winchmore as a frozen GOLD occurrence.
    The previous laboratory necromass-carbon finding and its resolved scientific follow-up
    are independent.
findings:
- finding_id: F1
  issue_key: winchmore-pasture-bulk-topsoil-olsen-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Long-term pasture management and topsoil Olsen phosphorus at Winchmore
  description: The Winchmore fertiliser trial in Canterbury, New Zealand, sampled
    bulk topsoil from grazed, irrigated ryegrass and white-clover pasture on a Lismore
    stony silt loam (Orthic Brown soil). The trial used randomized blocks with four
    fenced 0.09-ha irrigation bays per treatment. The study describes separate sheep
    mobs at 6, 11 and 17 stock units per replicate for the nil, 188 and 376 kg single
    superphosphate ha⁻¹ yr⁻¹ regimes. The standard soil sample composited ten cores
    per plot to 75 mm.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative overlay for pasture bulk soil
actions:
- action_id: A1
  description: Add the field regime comparison and plot-level concentration readback.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Authoritative overlay for pasture bulk soil
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve the separate carbon-tracer graph, cumulative history, source identity
    and prior finding lineage.
  - Verify original plot-level values, native forced canary, strict record, evidence
    and history.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123149Z-pasture-bulk-soil-graph-rebased
  relationship: Prior study of laboratory necromass carbon.
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: Follow-up resolved the original laboratory carbon-tracer finding.
    The present field comparison concerns topsoil phosphorus.
limitations:
- The fertiliser rates are masses of commercial single superphosphate. The pasture
  trial also used treatment-specific stocking rates. The comparison measures the assigned
  management regimes together.
- The workbook reports mg/kg and documents originally volumetric mg/L values treated
  as numerically equal on the basis of measured mean soil bulk density, 0.995 g/cm³.
  Olsen P is an extractable concentration. Total P inventory, runoff and leaching
  were outside this comparison.
- Ten core subsamples support one composite plot observation. Four blocks supply four
  field replicates per regime. The computed means describe a single date, without
  an additional pairwise test.
- The source does not identify Winchmore as a frozen GOLD occurrence. The previous
  laboratory necromass-carbon finding and its resolved scientific follow-up are independent.
```
