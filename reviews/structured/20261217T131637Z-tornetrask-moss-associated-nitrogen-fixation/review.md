# Warming and precipitation alter moss-associated nitrogen fixation at Torneträsk

- Review: 20261217T131637Z-tornetrask-moss-associated-nitrogen-fixation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:14:32.237849Z
- Finished UTC: 2026-12-17T13:16:37.565484Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A seasonal warming experiment in northern Sweden found different nitrogen-fixation responses across moss groups and the natural precipitation gradient. Eight pairs per moss group also preserve the directly measured ethylene-production contrast for early August.

## Scope And Provenance

Field acetylene reduction and calibrated nitrogen fixation in three tundra moss groups along a precipitation gradient.

Selection: GOLD identifies a plant-associated environment determined by bryophytes, with three ecosystem nodes sharing the source path. The field colonies supply identified moss hosts. The earlier Ruby Range moss-removal and Antarctic turf-topography studies retain separate evidence.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 11553f1d9353d199a82a039706ab6dafb1e18d88.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35beb98884 | data/habitats/host_associated/bryophytes.yaml | generated | bryophyte-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.35beb98884 | The native validation passed. |

## Scientific And Domain Assessments

### Moss-associated nitrogen fixation under warming at sites with differing precipitation

evidence: supported. Targets: habitatmech:GOLD.35beb98884.

Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at their base. Sphagnum cores generally contained living moss throughout. At each site, each moss group had one plot under seasonal open-top warming and one ambient plot. Five field campaigns in 2018 sampled the intact moss halves after eight years of seasonal treatment. Gridded mean annual precipitation ranged from 571 to 1,155 mm across the sites. For 4–8 August, the archive contains eight complete ambient–warmed site pairs per moss group. Mean background-corrected ethylene production in µmol m⁻² h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium, and 34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed measurements. No date-specific treatment test was reported. The authors estimated field nitrogen fixation from ethylene production with a separate laboratory ¹⁵N uptake calibration (R² = 0.75). In the seasonal mixed model, the warming response became negative toward the wet end of the precipitation gradient for the feather mosses and slightly positive for Sphagnum. Table 4 gives χ² = 6.3, df = 2, P = 0.044 for the warming × precipitation × moss interaction and P = 0.41 for the warming main effect.

## Findings

### F1: Field measurements link warming, site precipitation and moss-associated nitrogen fixation

minor / open / confirmed; issue key: tornetrask-moss-associated-nitrogen-fixation.

Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at their base. Sphagnum cores generally contained living moss throughout. At each site, each moss group had one plot under seasonal open-top warming and one ambient plot. Five field campaigns in 2018 sampled the intact moss halves after eight years of seasonal treatment. Gridded mean annual precipitation ranged from 571 to 1,155 mm across the sites. For 4–8 August, the archive contains eight complete ambient–warmed site pairs per moss group. Mean background-corrected ethylene production in µmol m⁻² h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium, and 34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed measurements. No date-specific treatment test was reported. The authors estimated field nitrogen fixation from ethylene production with a separate laboratory ¹⁵N uptake calibration (R² = 0.75). In the seasonal mixed model, the warming response became negative toward the wet end of the precipitation gradient for the feather mosses and slightly positive for Sphagnum. Table 4 gives χ² = 6.3, df = 2, P = 0.044 for the warming × precipitation × moss interaction and P = 0.41 for the warming main effect.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field assay comparison and the seasonal response of estimated nitrogen fixation.

- Verify the tissue and soil content of the cores, site-level replication and field-treatment assignment.
- Recalculate observed gas rates for 4–8 August from the investigators’ dataset, then check the separate calibration, whole-series interaction and main-effect test.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/bryophytes.yaml; Native identity and source attestation | supports | GOLD identifies a plant-associated environment determined by bryophytes, with three ecosystem nodes sharing the source path. The field colonies supply identified moss hosts. The earlier Ruby Range moss-removal and Antarctic turf-topography studies retain separate evidence. |
| E2 | https://doi.org/10.1111/gcb.17401; Field sites and experimental design, §§2.1–2.3 | supports | Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at their base. Sphagnum cores generally contained living moss throughout. |
| E3 | https://doi.org/10.1111/gcb.17401; Methods §§2.1–2.3 and Table 1, climate gradient and paired plots | supports | At each site, each moss group had one plot under seasonal open-top warming and one ambient plot. Five field campaigns in 2018 sampled the intact moss halves after eight years of seasonal treatment. Gridded mean annual precipitation ranged from 571 to 1,155 mm across the sites. |
| E4 | https://doi.org/10.5061/dryad.6wwpzgn6m; N2_ARA_d13C_density_incubation_T_moist.rds, serie C, site × moss × otc, etylen_korr_um_pr_hr_m2 | supports | For 4–8 August, the archive contains eight complete ambient–warmed site pairs per moss group. Mean background-corrected ethylene production in µmol m⁻² h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium, and 34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed measurements. No date-specific treatment test was reported. |
| E5 | https://doi.org/10.1111/gcb.17401; Results §§3.3–3.5, Table 4 and Figure 3, calibration and mixed model | supports | The authors estimated field nitrogen fixation from ethylene production with a separate laboratory ¹⁵N uptake calibration (R² = 0.75). In the seasonal mixed model, the warming response became negative toward the wet end of the precipitation gradient for the feather mosses and slightly positive for Sphagnum. Table 4 gives χ² = 6.3, df = 2, P = 0.044 for the warming × precipitation × moss interaction and P = 0.41 for the warming main effect. |

## Limits And Additional Notes

- The 48 experimental plots span eight sites and three moss groups. Each site supplied one plot per treatment and moss group. Site precipitation was a climate normal, and treatment allocation was not reported as randomized. Samples across the five field campaigns revisit the same plots.
- The 4–8 August means use the eight site pairs in each moss group, weighted equally. Individual core responses were variable, and signed rates can be negative after background correction. These descriptive means are independent of the paper’s tests across the whole field series.
- The field gas measurements reflect whole moss cores. Organic soil included with feather-moss cores limits tissue-specific attribution. Laboratory isotope uptake provided the calibration for estimated field nitrogen fixation. The experiment did not determine the contribution of any particular microbial taxon; the separate landscape input estimates also incorporate vegetation cover and modelling.
- June has dated field records for six sites in the archive. The Figure 3 caption says one of eight sites was unmeasured. The August comparison has complete support in the archived data.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T131637Z-tornetrask-moss-associated-nitrogen-fixation
kind: record
repository: CultureBotAI/HabitatMech
title: Warming and precipitation alter moss-associated nitrogen fixation at Torneträsk
started_at: '2026-12-17T13:14:32.237849Z'
finished_at: '2026-12-17T13:16:37.565484Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the materials, field allocation,
    isotope calibration and raw eight-site arithmetic. The model test, directly observed
    gas response and natural precipitation gradient were assessed separately.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A seasonal warming experiment in northern Sweden found different nitrogen-fixation
  responses across moss groups and the natural precipitation gradient. Eight pairs
  per moss group also preserve the directly measured ethylene-production contrast
  for early August.
source:
  git_revision: 11553f1d9353d199a82a039706ab6dafb1e18d88
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/bryophytes.yaml
    sha256: e1c290223d415ca1766fdabf0cf3e00a7e85f95bc8848d5519bcb1a46e3ed8f1
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T033110Z-antarctic-moss-bed-canopy-microclimates/review.yaml
    sha256: 4ecb77acac6c5d7a80cd0dbd3216334718588d3fe3f15cecbf49eba0a8fa97cd
    role: context
targets:
- target_id: habitatmech:GOLD.35beb98884
  label: bryophyte-associated environment
  path: data/habitats/host_associated/bryophytes.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
scope:
  description: Field acetylene reduction and calibrated nitrogen fixation in three
    tundra moss groups along a precipitation gradient.
  selection: GOLD identifies a plant-associated environment determined by bryophytes,
    with three ecosystem nodes sharing the source path. The field colonies supply
    identified moss hosts. The earlier Ruby Range moss-removal and Antarctic turf-topography
    studies retain separate evidence.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35beb98884
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/bryophytes.yaml
  locator: Native identity and source attestation
  summary: GOLD identifies a plant-associated environment determined by bryophytes,
    with three ecosystem nodes sharing the source path. The field colonies supply
    identified moss hosts. The earlier Ruby Range moss-removal and Antarctic turf-topography
    studies retain separate evidence.
  snapshot_sha256: e1c290223d415ca1766fdabf0cf3e00a7e85f95bc8848d5519bcb1a46e3ed8f1
  accessed_at: '2026-12-17T13:16:37.565484Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17401
  locator: Field sites and experimental design, §§2.1–2.3
  summary: Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi
    and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern
    Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at
    their base. Sphagnum cores generally contained living moss throughout.
  snapshot_sha256: 6480a83ff6f77933e56691c64753f87e2df631b23f03a32440d8d9a05b422447
  accessed_at: '2026-12-17T13:16:37.565484Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17401
  locator: Methods §§2.1–2.3 and Table 1, climate gradient and paired plots
  summary: At each site, each moss group had one plot under seasonal open-top warming
    and one ambient plot. Five field campaigns in 2018 sampled the intact moss halves
    after eight years of seasonal treatment. Gridded mean annual precipitation ranged
    from 571 to 1,155 mm across the sites.
  snapshot_sha256: 6480a83ff6f77933e56691c64753f87e2df631b23f03a32440d8d9a05b422447
  accessed_at: '2026-12-17T13:16:37.565484Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5061/dryad.6wwpzgn6m
  locator: N2_ARA_d13C_density_incubation_T_moist.rds, serie C, site × moss × otc,
    etylen_korr_um_pr_hr_m2
  summary: For 4–8 August, the archive contains eight complete ambient–warmed site
    pairs per moss group. Mean background-corrected ethylene production in µmol m⁻²
    h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium, and
    34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed measurements.
    No date-specific treatment test was reported.
  snapshot_sha256: ae995a0564b77166fead93afa80238433a4592a7db2d3007dc5d6718a0388ffa
  accessed_at: '2026-12-17T13:16:37.565484Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.17401
  locator: Results §§3.3–3.5, Table 4 and Figure 3, calibration and mixed model
  summary: The authors estimated field nitrogen fixation from ethylene production
    with a separate laboratory ¹⁵N uptake calibration (R² = 0.75). In the seasonal
    mixed model, the warming response became negative toward the wet end of the precipitation
    gradient for the feather mosses and slightly positive for Sphagnum. Table 4 gives
    χ² = 6.3, df = 2, P = 0.044 for the warming × precipitation × moss interaction
    and P = 0.41 for the warming main effect.
  snapshot_sha256: 6480a83ff6f77933e56691c64753f87e2df631b23f03a32440d8d9a05b422447
  accessed_at: '2026-12-17T13:16:37.565484Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/bryophytes.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/tornetrask-moss-associated-nitrogen-fixation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/tornetrask-moss-associated-nitrogen-fixation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/tornetrask-moss-associated-nitrogen-fixation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35beb98884
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Moss-associated nitrogen fixation under warming at sites with differing precipitation
  outcome: supported
  summary: Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi
    and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern
    Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at
    their base. Sphagnum cores generally contained living moss throughout. At each
    site, each moss group had one plot under seasonal open-top warming and one ambient
    plot. Five field campaigns in 2018 sampled the intact moss halves after eight
    years of seasonal treatment. Gridded mean annual precipitation ranged from 571
    to 1,155 mm across the sites. For 4–8 August, the archive contains eight complete
    ambient–warmed site pairs per moss group. Mean background-corrected ethylene production
    in µmol m⁻² h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium,
    and 34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed
    measurements. No date-specific treatment test was reported. The authors estimated
    field nitrogen fixation from ethylene production with a separate laboratory ¹⁵N
    uptake calibration (R² = 0.75). In the seasonal mixed model, the warming response
    became negative toward the wet end of the precipitation gradient for the feather
    mosses and slightly positive for Sphagnum. Table 4 gives χ² = 6.3, df = 2, P =
    0.044 for the warming × precipitation × moss interaction and P = 0.41 for the
    warming main effect.
  target_ids:
  - habitatmech:GOLD.35beb98884
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tornetrask-moss-associated-nitrogen-fixation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field measurements link warming, site precipitation and moss-associated nitrogen
    fixation
  description: Lett and colleagues studied Hylocomium splendens, Pleurozium schreberi
    and Sphagnum colonies at eight tundra sites in the Torneträsk catchment, northern
    Sweden. Whole feather-moss cores generally contained 1–2 cm of organic soil at
    their base. Sphagnum cores generally contained living moss throughout. At each
    site, each moss group had one plot under seasonal open-top warming and one ambient
    plot. Five field campaigns in 2018 sampled the intact moss halves after eight
    years of seasonal treatment. Gridded mean annual precipitation ranged from 571
    to 1,155 mm across the sites. For 4–8 August, the archive contains eight complete
    ambient–warmed site pairs per moss group. Mean background-corrected ethylene production
    in µmol m⁻² h⁻¹ was 11.32 versus 3.69 for Hylocomium, 8.58 versus 8.22 for Pleurozium,
    and 34.53 versus 29.05 for Sphagnum. These descriptive means retain all signed
    measurements. No date-specific treatment test was reported. The authors estimated
    field nitrogen fixation from ethylene production with a separate laboratory ¹⁵N
    uptake calibration (R² = 0.75). In the seasonal mixed model, the warming response
    became negative toward the wet end of the precipitation gradient for the feather
    mosses and slightly positive for Sphagnum. Table 4 gives χ² = 6.3, df = 2, P =
    0.044 for the warming × precipitation × moss interaction and P = 0.41 for the
    warming main effect.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.35beb98884
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field assay comparison and the seasonal response of estimated
    nitrogen fixation.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the tissue and soil content of the cores, site-level replication and field-treatment
    assignment.
  - Recalculate observed gas rates for 4–8 August from the investigators’ dataset,
    then check the separate calibration, whole-series interaction and main-effect
    test.
  target_ids:
  - habitatmech:GOLD.35beb98884
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bryophytes.yaml
    role: Authoritative study graph
limitations:
- The 48 experimental plots span eight sites and three moss groups. Each site supplied
  one plot per treatment and moss group. Site precipitation was a climate normal,
  and treatment allocation was not reported as randomized. Samples across the five
  field campaigns revisit the same plots.
- The 4–8 August means use the eight site pairs in each moss group, weighted equally.
  Individual core responses were variable, and signed rates can be negative after
  background correction. These descriptive means are independent of the paper’s tests
  across the whole field series.
- The field gas measurements reflect whole moss cores. Organic soil included with
  feather-moss cores limits tissue-specific attribution. Laboratory isotope uptake
  provided the calibration for estimated field nitrogen fixation. The experiment did
  not determine the contribution of any particular microbial taxon; the separate landscape
  input estimates also incorporate vegetation cover and modelling.
- June has dated field records for six sites in the archive. The Figure 3 caption
  says one of eight sites was unmeasured. The August comparison has complete support
  in the archived data.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T033110Z-antarctic-moss-bed-canopy-microclimates
  relationship: follows_up
```
