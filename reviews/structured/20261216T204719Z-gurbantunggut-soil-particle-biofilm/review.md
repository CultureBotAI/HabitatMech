# Rewetting expands the visible biomaterial fraction and reduces pore space in Gurbantunggut soil crusts

- Review: 20261216T204719Z-gurbantunggut-soil-particle-biofilm
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T20:45:12.871833Z
- Finished UTC: 2026-12-16T20:47:19.387567Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In three subsamples of field-collected desert crust, laboratory rewetting increased the fraction of the scanned near-surface volume occupied by filaments and their extracellular matrix and decreased its pore fraction. Both quantities were estimated from the same reconstructed images.

## Scope And Provenance

Three fixed and stained crust subsamples from the field material were each scanned dry and again after rewetting in the laboratory. Figure 4 used material collected before the separate wet-incubation experiment. The analysis compared the upper 200 image slices below the surface in each subsample.

Selection: The native definition covers a biofilm on soil particles or aggregates. The two GOLD nodes 5433 and 5434 share Environmental &gt; Terrestrial &gt; Soil &gt; Biofilm and seven organism assertions. The imaged matrix-bearing intergranular material supplies a separate field-collected example. The existing Hu graph describes inoculation, extractable matrix material and water sorption in laboratory soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.331b32cbb4 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml | generated | soil biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.331b32cbb4 | The native validation passed. |

## Scientific And Domain Assessments

### Hydration response of particle-associated matrix and neighboring pore space

evidence: supported. Targets: habitatmech:GOLD.331b32cbb4.

Li et al. collected dry cyanobacterial crusts from leeward dune slopes in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular polymeric matrix among sand grains. Panels P/Q identify the same particle pairs and nearby filament or matrix features in dry and wet sections. The graph concerns this intergranular biofilm. Three fixed and stained crust subsamples from the field material were each scanned dry and again after rewetting in the laboratory. Figure 4 used material collected before the separate wet-incubation experiment. The analysis compared the upper 200 image slices below the surface in each subsample. In the near-surface volumes, the average fraction occupied by imaged biomaterial increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and extracellular polymeric substances. Wet scans resolved them separately. Figure 4G gives means and standard deviations for three subsamples and marks the dry–wet difference at P &lt; 0.05. The fraction of the imaged near-surface crust volume classified as pores decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means and standard deviations for the three subsamples and marks the difference at P &lt; 0.05. The denominator is the analyzed crust volume, including mineral grains.

## Findings

### F1: The soil biofilm record lacks a physical rewetting comparison in field-collected particle-associated matrix

minor / open / confirmed; issue key: gurbantunggut-soil-particle-biofilm.

Li et al. collected dry cyanobacterial crusts from leeward dune slopes in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular polymeric matrix among sand grains. Panels P/Q identify the same particle pairs and nearby filament or matrix features in dry and wet sections. The graph concerns this intergranular biofilm. Three fixed and stained crust subsamples from the field material were each scanned dry and again after rewetting in the laboratory. Figure 4 used material collected before the separate wet-incubation experiment. The analysis compared the upper 200 image slices below the surface in each subsample. In the near-surface volumes, the average fraction occupied by imaged biomaterial increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and extracellular polymeric substances. Wet scans resolved them separately. Figure 4G gives means and standard deviations for three subsamples and marks the dry–wet difference at P &lt; 0.05. The fraction of the imaged near-surface crust volume classified as pores decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means and standard deviations for the three subsamples and marks the difference at P &lt; 0.05. The denominator is the analyzed crust volume, including mineral grains.

## Recommended Actions And Acceptance Checks

### ACT1

Append the ex situ rewetting comparison of intergranular biomaterial and pore fractions in intact Gurbantunggut crust material.

- Verify field material and direct particle–matrix association in Figures 2 and 4.
- Reproduce the two volume-fraction contrasts, the near-surface denominators and the triplicate basis from Figure 4 and Methods.
- Verify the old graph, all earlier events, and frozen soil membership are preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml; Native identity and source attestation | supports | The native definition covers a biofilm on soil particles or aggregates. The two GOLD nodes 5433 and 5434 share Environmental &gt; Terrestrial &gt; Soil &gt; Biofilm and seven organism assertions. The imaged matrix-bearing intergranular material supplies a separate field-collected example. The existing Hu graph describes inoculation, extractable matrix material and water sorption in laboratory soil. |
| E2 | https://doi.org/10.1016/j.xinn.2025.100947; Methods, Sample collection and Image analysis. Figures 2 and 4B/E/P/Q, and Figure 4 caption. | supports | Li et al. collected dry cyanobacterial crusts from leeward dune slopes in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular polymeric matrix among sand grains. Panels P/Q identify the same particle pairs and nearby filament or matrix features in dry and wet sections. The graph concerns this intergranular biofilm. Three fixed and stained crust subsamples from the field material were each scanned dry and again after rewetting in the laboratory. Figure 4 used material collected before the separate wet-incubation experiment. The analysis compared the upper 200 image slices below the surface in each subsample. |
| E3 | https://doi.org/10.1016/j.xinn.2025.100947; Results, Hygroscopic swelling. Figure 4G and Methods, dry versus wet image classification. | supports | In the near-surface volumes, the average fraction occupied by imaged biomaterial increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and extracellular polymeric substances. Wet scans resolved them separately. Figure 4G gives means and standard deviations for three subsamples and marks the dry–wet difference at P &lt; 0.05. |
| E4 | https://doi.org/10.1016/j.xinn.2025.100947; Methods, Image analysis. Figure 4G paired dry and wet pore fractions in the uppermost 200 slices. | supports | The fraction of the imaged near-surface crust volume classified as pores decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means and standard deviations for the three subsamples and marks the difference at P &lt; 0.05. The denominator is the analyzed crust volume, including mineral grains. |

## Limits And Additional Notes

- The dry and wet images are paired scans of the same three prepared subsamples. The article does not identify three independently replicated dunes or map each subsample to a separate field location. The reported P values refer to image-derived fractions in these subsamples.
- Fixation, staining and image resolution affect component boundaries. The dry-state classifier combines filaments and extracellular polymeric substances. The combined fraction cannot quantify an EPS-only change, secretion, dry mass increase or new growth.
- The pore fraction describes near-surface geometry in the sampled crusts. Hydraulic conductivity was calculated in the paper. Bulk flow, infiltration and adhesion forces were outside the measured endpoints.
- The seven GOLD assertions and their organism identities are independent of the Li specimens. The prior Hu study and the two later reviews of that graph retain their original scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T204719Z-gurbantunggut-soil-particle-biofilm
kind: record
repository: CultureBotAI/HabitatMech
title: Rewetting expands the visible biomaterial fraction and reduces pore space in
  Gurbantunggut soil crusts
started_at: '2026-12-16T20:45:12.871833Z'
finished_at: '2026-12-16T20:47:19.387567Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original collection and imaging methods, measured outcomes,
    Figure 4 image and caption. A separate reader checked the physical compartment,
    both endpoints and the three-sample denominator.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In three subsamples of field-collected desert crust, laboratory rewetting
  increased the fraction of the scanned near-surface volume occupied by filaments
  and their extracellular matrix and decreased its pore fraction. Both quantities
  were estimated from the same reconstructed images.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
    sha256: 76c4697a44b3d8b808d53616c83a924dbfd58e35bb61a62aaf65030df19b1540
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T134244Z-soil-biofilm-inoculation-responses/review.yaml
    sha256: 41868393915d377ac370a807db45f15867047f8e62fa5e36c2267be2d7dd2f18
    role: context
  - path: reviews/structured/20261212T210504Z-boreal-biofilm-measured-pool-types/review.yaml
    sha256: d942186a8dc580cff98f257ee3266b97945ed716f0c9675ed393d3bfc6a87f9e
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: habitatmech:GOLD.331b32cbb4
  label: soil biofilm
  path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
scope:
  description: Three fixed and stained crust subsamples from the field material were
    each scanned dry and again after rewetting in the laboratory. Figure 4 used material
    collected before the separate wet-incubation experiment. The analysis compared
    the upper 200 image slices below the surface in each subsample.
  selection: The native definition covers a biofilm on soil particles or aggregates.
    The two GOLD nodes 5433 and 5434 share Environmental > Terrestrial > Soil > Biofilm
    and seven organism assertions. The imaged matrix-bearing intergranular material
    supplies a separate field-collected example. The existing Hu graph describes inoculation,
    extractable matrix material and water sorption in laboratory soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.331b32cbb4
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  locator: Native identity and source attestation
  summary: The native definition covers a biofilm on soil particles or aggregates.
    The two GOLD nodes 5433 and 5434 share Environmental > Terrestrial > Soil > Biofilm
    and seven organism assertions. The imaged matrix-bearing intergranular material
    supplies a separate field-collected example. The existing Hu graph describes inoculation,
    extractable matrix material and water sorption in laboratory soil.
  snapshot_sha256: 76c4697a44b3d8b808d53616c83a924dbfd58e35bb61a62aaf65030df19b1540
  accessed_at: '2026-12-16T20:47:19.387567Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.xinn.2025.100947
  locator: Methods, Sample collection and Image analysis. Figures 2 and 4B/E/P/Q,
    and Figure 4 caption.
  summary: Li et al. collected dry cyanobacterial crusts from leeward dune slopes
    in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular
    polymeric matrix among sand grains. Panels P/Q identify the same particle pairs
    and nearby filament or matrix features in dry and wet sections. The graph concerns
    this intergranular biofilm. Three fixed and stained crust subsamples from the
    field material were each scanned dry and again after rewetting in the laboratory.
    Figure 4 used material collected before the separate wet-incubation experiment.
    The analysis compared the upper 200 image slices below the surface in each subsample.
  snapshot_sha256: 22641944b67cd822a2aa90b785bdd6871a522f9b976849dde330de49f53fe3d2
  accessed_at: '2026-12-16T20:47:19.387567Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.xinn.2025.100947
  locator: Results, Hygroscopic swelling. Figure 4G and Methods, dry versus wet image
    classification.
  summary: In the near-surface volumes, the average fraction occupied by imaged biomaterial
    increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and
    extracellular polymeric substances. Wet scans resolved them separately. Figure
    4G gives means and standard deviations for three subsamples and marks the dry–wet
    difference at P < 0.05.
  snapshot_sha256: 22641944b67cd822a2aa90b785bdd6871a522f9b976849dde330de49f53fe3d2
  accessed_at: '2026-12-16T20:47:19.387567Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.xinn.2025.100947
  locator: Methods, Image analysis. Figure 4G paired dry and wet pore fractions in
    the uppermost 200 slices.
  summary: The fraction of the imaged near-surface crust volume classified as pores
    decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means and standard
    deviations for the three subsamples and marks the difference at P < 0.05. The
    denominator is the analyzed crust volume, including mineral grains.
  snapshot_sha256: 22641944b67cd822a2aa90b785bdd6871a522f9b976849dde330de49f53fe3d2
  accessed_at: '2026-12-16T20:47:19.387567Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gurbantunggut-soil-particle-biofilm/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gurbantunggut-soil-particle-biofilm/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gurbantunggut-soil-particle-biofilm/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Hydration response of particle-associated matrix and neighboring pore space
  outcome: supported
  summary: Li et al. collected dry cyanobacterial crusts from leeward dune slopes
    in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular
    polymeric matrix among sand grains. Panels P/Q identify the same particle pairs
    and nearby filament or matrix features in dry and wet sections. The graph concerns
    this intergranular biofilm. Three fixed and stained crust subsamples from the
    field material were each scanned dry and again after rewetting in the laboratory.
    Figure 4 used material collected before the separate wet-incubation experiment.
    The analysis compared the upper 200 image slices below the surface in each subsample.
    In the near-surface volumes, the average fraction occupied by imaged biomaterial
    increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and
    extracellular polymeric substances. Wet scans resolved them separately. Figure
    4G gives means and standard deviations for three subsamples and marks the dry–wet
    difference at P < 0.05. The fraction of the imaged near-surface crust volume classified
    as pores decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means
    and standard deviations for the three subsamples and marks the difference at P
    < 0.05. The denominator is the analyzed crust volume, including mineral grains.
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: gurbantunggut-soil-particle-biofilm
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil biofilm record lacks a physical rewetting comparison in field-collected
    particle-associated matrix
  description: Li et al. collected dry cyanobacterial crusts from leeward dune slopes
    in the Gurbantunggut Desert in October 2023. Figure 4B/E shows filaments and extracellular
    polymeric matrix among sand grains. Panels P/Q identify the same particle pairs
    and nearby filament or matrix features in dry and wet sections. The graph concerns
    this intergranular biofilm. Three fixed and stained crust subsamples from the
    field material were each scanned dry and again after rewetting in the laboratory.
    Figure 4 used material collected before the separate wet-incubation experiment.
    The analysis compared the upper 200 image slices below the surface in each subsample.
    In the near-surface volumes, the average fraction occupied by imaged biomaterial
    increased from 4.5% dry to 25.0% after rewetting. Dry scans pooled filaments and
    extracellular polymeric substances. Wet scans resolved them separately. Figure
    4G gives means and standard deviations for three subsamples and marks the dry–wet
    difference at P < 0.05. The fraction of the imaged near-surface crust volume classified
    as pores decreased from 37.3% dry to 15.9% after rewetting. Figure 4G gives means
    and standard deviations for the three subsamples and marks the difference at P
    < 0.05. The denominator is the analyzed crust volume, including mineral grains.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the ex situ rewetting comparison of intergranular biomaterial
    and pore fractions in intact Gurbantunggut crust material.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field material and direct particle–matrix association in Figures 2 and
    4.
  - Reproduce the two volume-fraction contrasts, the near-surface denominators and
    the triplicate basis from Figure 4 and Methods.
  - Verify the old graph, all earlier events, and frozen soil membership are preserved.
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Authoritative study graph
limitations:
- The dry and wet images are paired scans of the same three prepared subsamples. The
  article does not identify three independently replicated dunes or map each subsample
  to a separate field location. The reported P values refer to image-derived fractions
  in these subsamples.
- Fixation, staining and image resolution affect component boundaries. The dry-state
  classifier combines filaments and extracellular polymeric substances. The combined
  fraction cannot quantify an EPS-only change, secretion, dry mass increase or new
  growth.
- The pore fraction describes near-surface geometry in the sampled crusts. Hydraulic
  conductivity was calculated in the paper. Bulk flow, infiltration and adhesion forces
  were outside the measured endpoints.
- The seven GOLD assertions and their organism identities are independent of the Li
  specimens. The prior Hu study and the two later reviews of that graph retain their
  original scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T134244Z-soil-biofilm-inoculation-responses
  relationship: The earlier Hu review supplies the existing inoculated-soil study
    and identifies its separate endpoints.
```
