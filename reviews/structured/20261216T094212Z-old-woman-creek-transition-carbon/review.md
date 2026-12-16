# Soil water and extractable organic carbon across the Old Woman Creek freshwater marsh boundary

- Review: 20261216T094212Z-old-woman-creek-transition-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:40:05.457497Z
- Finished UTC: 2026-12-16T09:42:12.450197Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The same surface soils contained 51.20 ± 2.73, 83.33 ± 4.90 and 146.19 ± 9.04 g water per 100 g oven-dry soil in upland, transition and marsh, respectively (mean ± SE calculated from the authors’ field-sample data). Mean water-extractable organic carbon was 69.42 ± 4.88 µg C/g soil in upland, 78.73 ± 7.29 in transition and 49.48 ± 2.69 in marsh (mean ± SE). The authors grouped transition and upland together and distinguished both from the marsh in their within-site comparison.

## Scope And Provenance

In December 2021 Patel and colleagues collected surface A-horizon soil from the upland forest, transitional forest and adjacent emergent freshwater marsh at Old Woman Creek on Lake Erie, Ohio. Their reported elevations were 179.7, 175.2 and 174.8 m, respectively. The study sampled the upper 5–10 cm at spatially separated positions within each zone. The source data contain nine upland, nine transition and eight marsh samples with both measurements. These are samples within one transect. The extra database category labeled wte was excluded from this three-zone comparison.

Selection: The reviewed GOLD source names soil at a wetland–upland transition adjoining a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study and BioSample assertions. The studied transition soil is an independent example; the upland and marsh interiors are local reference positions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Colocated soil water and water-extractable organic carbon across a freshwater marsh boundary

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

The laboratory measured non-purgeable organic carbon in filtered water extracts of soil. Gravimetric water content was calculated from the mass lost when field-moist soil was dried, expressed on a dry-soil basis. The two assays used material from the same field sample identifiers. Separate 10 cm moisture sensors in 2023 gave mean volumetric water contents of 34.01%, 44.08% and 49.25% in upland, transition and marsh. Appendix A1 lists no upland water-level sensor and no complete annual transition water-level record. These later readings provide hydrologic context only. The spatial comparison covers one sampling campaign along one natural gradient. Elevation, vegetation, drainage and soil properties covary. The measurements do not establish a flooding effect on organic carbon, redox state at collection, carbon release rate or carbon stock.

## Findings

### F1: The transition-soil record lacks a measured field comparison across an identified freshwater marsh boundary

minor / open / confirmed; issue key: old-woman-creek-transition-carbon.

The reviewed GOLD source names soil at a wetland–upland transition adjoining a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study and BioSample assertions. The studied transition soil is an independent example; the upland and marsh interiors are local reference positions. Ward et al. measured gas accumulation in a separate laboratory incubation of homogenized material from one Old Woman Creek edge pit at about 30 cm. The Patel field data describe other samples and physical and chemical endpoints. The prior applied finding on the Ward graph is preserved.

## Recommended Actions And Acceptance Checks

### ACT1

Add the December 2021 Old Woman Creek surface-soil comparison of water-extractable organic carbon and water content, using the adjacent upland and marsh as local references.

- Match the native transition position, original A-horizon and sample identities, assay units and carbon significance groups. Reproduce the dry-weight water content and carbon means and standard errors from the field data.
- Preserve all prior graph, history, reviewed identity and hierarchy content. Keep the 2023 volumetric measurements separate from December 2021 soil assays.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml; Reviewed GOLD source path, definition, parents, historical Ward incubation and prior events and findings | supports | The reviewed GOLD source names soil at a wetland–upland transition adjoining a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study and BioSample assertions. The studied transition soil is an independent example; the upland and marsh interiors are local reference positions. Ward et al. measured gas accumulation in a separate laboratory incubation of homogenized material from one Old Woman Creek edge pit at about 30 cm. The Patel field data describe other samples and physical and chemical endpoints. The prior applied finding on the Ward graph is preserved. |
| E2 | reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml; Applied follow-up for the separate Ward laboratory graph | supports | Ward et al. measured gas accumulation in a separate laboratory incubation of homogenized material from one Old Woman Creek edge pit at about 30 cm. The Patel field data describe other samples and physical and chemical endpoints. The prior applied finding on the Ward graph is preserved. |
| E3 | https://doi.org/10.1029/2025JG008978; Patel et al., Table 1 and the water-extractable forms of carbon table in Appendix A7, Appendix A1, sections 2.2–2.4 | supports | In December 2021 Patel and colleagues collected surface A-horizon soil from the upland forest, transitional forest and adjacent emergent freshwater marsh at Old Woman Creek on Lake Erie, Ohio. Their reported elevations were 179.7, 175.2 and 174.8 m, respectively. Mean water-extractable organic carbon was 69.42 ± 4.88 µg C/g soil in upland, 78.73 ± 7.29 in transition and 49.48 ± 2.69 in marsh (mean ± SE). The authors grouped transition and upland together and distinguished both from the marsh in their within-site comparison. The laboratory measured non-purgeable organic carbon in filtered water extracts of soil. Gravimetric water content was calculated from the mass lost when field-moist soil was dried, expressed on a dry-soil basis. The two assays used material from the same field sample identifiers. Separate 10 cm moisture sensors in 2023 gave mean volumetric water contents of 34.01%, 44.08% and 49.25% in upland, transition and marsh. Appendix A1 lists no upland water-level sensor and no complete annual transition water-level record. These later readings provide hydrologic context only. |
| E4 | https://doi.org/10.15485/2583150; COMPASS-FME Synoptic Site Characterization. Author-archived chemistry_combined_wide.csv, 26 OWC surface A-horizon rows from the three plotted transect positions | supports | The study sampled the upper 5–10 cm at spatially separated positions within each zone. The source data contain nine upland, nine transition and eight marsh samples with both measurements. These are samples within one transect. The extra database category labeled wte was excluded from this three-zone comparison. The same surface soils contained 51.20 ± 2.73, 83.33 ± 4.90 and 146.19 ± 9.04 g water per 100 g oven-dry soil in upland, transition and marsh, respectively (mean ± SE calculated from the authors’ field-sample data). The sample-level data reproduce all carbon means and standard errors in the cited table. |

## Limits And Additional Notes

- The spatial comparison covers one sampling campaign along one natural gradient. Elevation, vegetation, drainage and soil properties covary. The measurements do not establish a flooding effect on organic carbon, redox state at collection, carbon release rate or carbon stock.
- Separate 10 cm moisture sensors in 2023 gave mean volumetric water contents of 34.01%, 44.08% and 49.25% in upland, transition and marsh. Appendix A1 lists no upland water-level sensor and no complete annual transition water-level record. These later readings provide hydrologic context only.
- The study sampled the upper 5–10 cm at spatially separated positions within each zone. The source data contain nine upland, nine transition and eight marsh samples with both measurements. These are samples within one transect. The extra database category labeled wte was excluded from this three-zone comparison.
- The reviewed GOLD source names soil at a wetland–upland transition adjoining a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study and BioSample assertions. The studied transition soil is an independent example; the upland and marsh interiors are local reference positions.
- Ward et al. measured gas accumulation in a separate laboratory incubation of homogenized material from one Old Woman Creek edge pit at about 30 cm. The Patel field data describe other samples and physical and chemical endpoints. The prior applied finding on the Ward graph is preserved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T094212Z-old-woman-creek-transition-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Soil water and extractable organic carbon across the Old Woman Creek freshwater
  marsh boundary
started_at: '2026-12-16T09:40:05.457497Z'
finished_at: '2026-12-16T09:42:12.450197Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the published Methods and appendix, compared
    two official copies, and reproduced the OWC means and standard errors from the
    authors’ sample-level data in wide and long formats. A second curator independently
    checked the statistical group letters and hydroperiod qualifications.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The same surface soils contained 51.20 ± 2.73, 83.33 ± 4.90 and 146.19 ±
  9.04 g water per 100 g oven-dry soil in upland, transition and marsh, respectively
  (mean ± SE calculated from the authors’ field-sample data). Mean water-extractable
  organic carbon was 69.42 ± 4.88 µg C/g soil in upland, 78.73 ± 7.29 in transition
  and 49.48 ± 2.69 in marsh (mean ± SE). The authors grouped transition and upland
  together and distinguished both from the marsh in their within-site comparison.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 4650c71e4cc7311d7d17700c5ff781d0f682044f3ce6b0edfcacdbe3640c1935
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T194040Z-freshwater-transition-current-proposal/review.yaml
    sha256: cdd9f9a88c91c05612d290fbeb2245703a94ead5f4b3a970ab7586aa068d9965
    role: context
  - path: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
    sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: In December 2021 Patel and colleagues collected surface A-horizon soil
    from the upland forest, transitional forest and adjacent emergent freshwater marsh
    at Old Woman Creek on Lake Erie, Ohio. Their reported elevations were 179.7, 175.2
    and 174.8 m, respectively. The study sampled the upper 5–10 cm at spatially separated
    positions within each zone. The source data contain nine upland, nine transition
    and eight marsh samples with both measurements. These are samples within one transect.
    The extra database category labeled wte was excluded from this three-zone comparison.
  selection: The reviewed GOLD source names soil at a wetland–upland transition adjoining
    a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study
    and BioSample assertions. The studied transition soil is an independent example;
    the upland and marsh interiors are local reference positions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  locator: Reviewed GOLD source path, definition, parents, historical Ward incubation
    and prior events and findings
  summary: The reviewed GOLD source names soil at a wetland–upland transition adjoining
    a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism, study
    and BioSample assertions. The studied transition soil is an independent example;
    the upland and marsh interiors are local reference positions. Ward et al. measured
    gas accumulation in a separate laboratory incubation of homogenized material from
    one Old Woman Creek edge pit at about 30 cm. The Patel field data describe other
    samples and physical and chemical endpoints. The prior applied finding on the
    Ward graph is preserved.
  snapshot_sha256: 4650c71e4cc7311d7d17700c5ff781d0f682044f3ce6b0edfcacdbe3640c1935
  accessed_at: '2026-12-16T09:42:12.450197Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261213T121918Z-twenty-four-owners-applied-followup/review.yaml
  locator: Applied follow-up for the separate Ward laboratory graph
  summary: Ward et al. measured gas accumulation in a separate laboratory incubation
    of homogenized material from one Old Woman Creek edge pit at about 30 cm. The
    Patel field data describe other samples and physical and chemical endpoints. The
    prior applied finding on the Ward graph is preserved.
  snapshot_sha256: 2272cf4e4def1862037293692c02a2a9f8423010a5b15ce7af985592f9cba600
  accessed_at: '2026-12-16T09:42:12.450197Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2025JG008978
  locator: Patel et al., Table 1 and the water-extractable forms of carbon table in
    Appendix A7, Appendix A1, sections 2.2–2.4
  summary: In December 2021 Patel and colleagues collected surface A-horizon soil
    from the upland forest, transitional forest and adjacent emergent freshwater marsh
    at Old Woman Creek on Lake Erie, Ohio. Their reported elevations were 179.7, 175.2
    and 174.8 m, respectively. Mean water-extractable organic carbon was 69.42 ± 4.88
    µg C/g soil in upland, 78.73 ± 7.29 in transition and 49.48 ± 2.69 in marsh (mean
    ± SE). The authors grouped transition and upland together and distinguished both
    from the marsh in their within-site comparison. The laboratory measured non-purgeable
    organic carbon in filtered water extracts of soil. Gravimetric water content was
    calculated from the mass lost when field-moist soil was dried, expressed on a
    dry-soil basis. The two assays used material from the same field sample identifiers.
    Separate 10 cm moisture sensors in 2023 gave mean volumetric water contents of
    34.01%, 44.08% and 49.25% in upland, transition and marsh. Appendix A1 lists no
    upland water-level sensor and no complete annual transition water-level record.
    These later readings provide hydrologic context only.
  snapshot_sha256: 152961385401c913636acda7c0e4efdefb3eff909a706813de9387dfd15deab1
  accessed_at: '2026-12-16T09:42:12.450197Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15485/2583150
  locator: COMPASS-FME Synoptic Site Characterization. Author-archived chemistry_combined_wide.csv,
    26 OWC surface A-horizon rows from the three plotted transect positions
  summary: The study sampled the upper 5–10 cm at spatially separated positions within
    each zone. The source data contain nine upland, nine transition and eight marsh
    samples with both measurements. These are samples within one transect. The extra
    database category labeled wte was excluded from this three-zone comparison. The
    same surface soils contained 51.20 ± 2.73, 83.33 ± 4.90 and 146.19 ± 9.04 g water
    per 100 g oven-dry soil in upland, transition and marsh, respectively (mean ±
    SE calculated from the authors’ field-sample data). The sample-level data reproduce
    all carbon means and standard errors in the cited table.
  snapshot_sha256: e06fe1e42ee1e100cb644c6837f5aec465aac0f2836bcc33bdbc34653bc803d7
  accessed_at: '2026-12-16T09:42:12.450197Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-transition-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-transition-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/old-woman-creek-transition-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Colocated soil water and water-extractable organic carbon across a freshwater
    marsh boundary
  outcome: supported
  summary: The laboratory measured non-purgeable organic carbon in filtered water
    extracts of soil. Gravimetric water content was calculated from the mass lost
    when field-moist soil was dried, expressed on a dry-soil basis. The two assays
    used material from the same field sample identifiers. Separate 10 cm moisture
    sensors in 2023 gave mean volumetric water contents of 34.01%, 44.08% and 49.25%
    in upland, transition and marsh. Appendix A1 lists no upland water-level sensor
    and no complete annual transition water-level record. These later readings provide
    hydrologic context only. The spatial comparison covers one sampling campaign along
    one natural gradient. Elevation, vegetation, drainage and soil properties covary.
    The measurements do not establish a flooding effect on organic carbon, redox state
    at collection, carbon release rate or carbon stock.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: old-woman-creek-transition-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The transition-soil record lacks a measured field comparison across an identified
    freshwater marsh boundary
  description: The reviewed GOLD source names soil at a wetland–upland transition
    adjoining a freshwater marsh (gold.ecosystem:8260). The frozen path has zero organism,
    study and BioSample assertions. The studied transition soil is an independent
    example; the upland and marsh interiors are local reference positions. Ward et
    al. measured gas accumulation in a separate laboratory incubation of homogenized
    material from one Old Woman Creek edge pit at about 30 cm. The Patel field data
    describe other samples and physical and chemical endpoints. The prior applied
    finding on the Ward graph is preserved.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the December 2021 Old Woman Creek surface-soil comparison of water-extractable
    organic carbon and water content, using the adjacent upland and marsh as local
    references.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the native transition position, original A-horizon and sample identities,
    assay units and carbon significance groups. Reproduce the dry-weight water content
    and carbon means and standard errors from the field data.
  - Preserve all prior graph, history, reviewed identity and hierarchy content. Keep
    the 2023 volumetric measurements separate from December 2021 soil assays.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- The spatial comparison covers one sampling campaign along one natural gradient.
  Elevation, vegetation, drainage and soil properties covary. The measurements do
  not establish a flooding effect on organic carbon, redox state at collection, carbon
  release rate or carbon stock.
- Separate 10 cm moisture sensors in 2023 gave mean volumetric water contents of 34.01%,
  44.08% and 49.25% in upland, transition and marsh. Appendix A1 lists no upland water-level
  sensor and no complete annual transition water-level record. These later readings
  provide hydrologic context only.
- The study sampled the upper 5–10 cm at spatially separated positions within each
  zone. The source data contain nine upland, nine transition and eight marsh samples
  with both measurements. These are samples within one transect. The extra database
  category labeled wte was excluded from this three-zone comparison.
- The reviewed GOLD source names soil at a wetland–upland transition adjoining a freshwater
  marsh (gold.ecosystem:8260). The frozen path has zero organism, study and BioSample
  assertions. The studied transition soil is an independent example; the upland and
  marsh interiors are local reference positions.
- Ward et al. measured gas accumulation in a separate laboratory incubation of homogenized
  material from one Old Woman Creek edge pit at about 30 cm. The Patel field data
  describe other samples and physical and chemical endpoints. The prior applied finding
  on the Ward graph is preserved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261213T121918Z-twenty-four-owners-applied-followup
  relationship: Ward et al. measured gas accumulation in a separate laboratory incubation
    of homogenized material from one Old Woman Creek edge pit at about 30 cm. The
    Patel field data describe other samples and physical and chemical endpoints. The
    prior applied finding on the Ward graph is preserved.
```
