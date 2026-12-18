# Soil pores and saturated hydraulic conductivity in wheel tracks at two Swedish forest clear-cuts

- Review: 20261218T105940Z-rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T10:57:37.526829Z
- Finished UTC: 2026-12-18T10:59:40.999207Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After six passes by a loaded forestry forwarder, upper mineral soil in the wheel tracks had greater bulk density and lower saturated hydraulic conductivity than soil alongside the tracks. X-ray images showed a smaller and less connected network of large pores. The field team recorded different porosity losses at the two sites.

## Scope And Provenance

Upper mineral soil on recently clear-cut boreal forest hillslopes in northern Sweden. The comparison covers sampled wheel tracks and adjacent soil on stony glacial till.

Selection: The GOLD record denotes mineral soil beneath the organic layer of a boreal forest. This study explicitly compared cores of upper mineral soil from two recently clear-cut boreal stands. The study sites are an independent example of disturbance in this material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4677d7811902e6771e4af4bbb28765472dbf2a17.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cf61f100c6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml | generated | boreal forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |

## Scientific And Domain Assessments

### Mineral soil compaction and water transmission at Rotflakamyran and Trågalidsberget

evidence: supported. Targets: habitatmech:GOLD.cf61f100c6.

The study team sampled mineral soil at two former conifer stands on stony till in northern Sweden. The forest had already been harvested at sampling. The team collected 71 cores from the upper 5 cm of mineral soil after a 34 Mg loaded forwarder made six passes. Samples from alongside the wheel tracks supplied the comparison. Across both sites, bulk density averaged 1.39 g/cm³ under wheel tracks and 1.13 g/cm³ in the adjacent mineral soil. Total porosity in the tracks was 24% lower than in adjacent soil at Rotflakamyran and 12% lower at Trågalidsberget. X-ray tomography showed reduced volume and connectivity of structural pores wider than 60 µm in wheel-track soil. Saturated hydraulic conductivity in track soil was 70% lower than in soil collected alongside the tracks. The authors attributed the lower conductivity to a smaller, less connected large-pore network on the basis of the core measurements and images. Pore connectivity was not manipulated separately.

## Findings

### F1: Boreal mineral soil lacks the field comparison of forestry traffic, pore structure and saturated hydraulic conductivity

minor / open / confirmed; issue key: rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks.

The study team sampled mineral soil at two former conifer stands on stony till in northern Sweden. The forest had already been harvested at sampling. The team collected 71 cores from the upper 5 cm of mineral soil after a 34 Mg loaded forwarder made six passes. Samples from alongside the wheel tracks supplied the comparison. Across both sites, bulk density averaged 1.39 g/cm³ under wheel tracks and 1.13 g/cm³ in the adjacent mineral soil. Total porosity in the tracks was 24% lower than in adjacent soil at Rotflakamyran and 12% lower at Trågalidsberget. X-ray tomography showed reduced volume and connectivity of structural pores wider than 60 µm in wheel-track soil. Saturated hydraulic conductivity in track soil was 70% lower than in soil collected alongside the tracks. The authors attributed the lower conductivity to a smaller, less connected large-pore network on the basis of the core measurements and images. Pore connectivity was not manipulated separately.

## Recommended Actions And Acceptance Checks

### ACT1

Add the wheel-track comparison with sampling depth, site-specific porosity changes and the interpretation supported by the pore images.

- Confirm that cores were from the top 5 cm of mineral soil and that adjacent soil supplies the comparison.
- Verify the assignment of the two porosity changes in the site report and compare the conductivity and density values with poster P.3.10.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml; Native identity and source attestation | supports | The GOLD record denotes mineral soil beneath the organic layer of a boreal forest. This study explicitly compared cores of upper mineral soil from two recently clear-cut boreal stands. The study sites are an independent example of disturbance in this material. |
| E2 | https://www.skogforsk.se/cd_20210204134328/contentassets/da40fbbc7c384f1e9a42e91d8d022eb5/arbetsrapport-1033-2020_.pdf; Site report, pp. 5–8, site descriptions | supports | The study team sampled mineral soil at two former conifer stands on stony till in northern Sweden. The forest had already been harvested at sampling. |
| E3 | https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf; Hansson et al., poster P.3.10, field design | supports | The team collected 71 cores from the upper 5 cm of mineral soil after a 34 Mg loaded forwarder made six passes. Samples from alongside the wheel tracks supplied the comparison. |
| E4 | https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf; Hansson et al., poster P.3.10, bulk density | supports | Across both sites, bulk density averaged 1.39 g/cm³ under wheel tracks and 1.13 g/cm³ in the adjacent mineral soil. |
| E5 | https://www.skogforsk.se/cd_20210204134328/contentassets/da40fbbc7c384f1e9a42e91d8d022eb5/arbetsrapport-1033-2020_.pdf; Site report, p. 5, summary of the soil core analyses | supports | Total porosity in the tracks was 24% lower than in adjacent soil at Rotflakamyran and 12% lower at Trågalidsberget. |
| E6 | https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf; Hansson et al., poster P.3.10, X-ray tomography | supports | X-ray tomography showed reduced volume and connectivity of structural pores wider than 60 µm in wheel-track soil. |
| E7 | https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf; Hansson et al., poster P.3.10, hydraulic conductivity | supports | Saturated hydraulic conductivity in track soil was 70% lower than in soil collected alongside the tracks. |
| E8 | https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf; Hansson et al., poster P.3.10, interpretation of X-ray and hydraulic measurements | supports | The authors attributed the lower conductivity to a smaller, less connected large-pore network on the basis of the core measurements and images. Pore connectivity was not manipulated separately. |

## Limits And Additional Notes

- The observations apply to the upper 5 cm of mineral soil in these two harvested stands. The 71 cores sample two sites.
- The pore images support a physical explanation for the conductivity difference. The design did not vary pore connectivity independently.
- Runoff, nutrient loss and subsequent seedling performance were outside this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T105940Z-rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks
kind: record
repository: CultureBotAI/HabitatMech
title: Soil pores and saturated hydraulic conductivity in wheel tracks at two Swedish
  forest clear-cuts
started_at: '2026-12-18T10:57:37.526829Z'
finished_at: '2026-12-18T10:59:40.999207Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the authors’ description of the sampled mineral material,
    the measurements under and beside the tracks, and the site-specific results against
    the field team’s report.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After six passes by a loaded forestry forwarder, upper mineral soil in the
  wheel tracks had greater bulk density and lower saturated hydraulic conductivity
  than soil alongside the tracks. X-ray images showed a smaller and less connected
  network of large pores. The field team recorded different porosity losses at the
  two sites.
source:
  git_revision: 4677d7811902e6771e4af4bbb28765472dbf2a17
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
  - path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    sha256: 29fe854f95004b81c887b42ad6a5af3c0824372055320741ab03d85a8992f319
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T102457Z-vastmanland-boreal-mineral-soil-fire/review.yaml
    sha256: 62ca5f0e89999971b9b365c7668e394c5ad04fb1576a628e8d5d790c1eb1167e
    role: context
targets:
- target_id: habitatmech:GOLD.cf61f100c6
  label: boreal forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
scope:
  description: Upper mineral soil on recently clear-cut boreal forest hillslopes in
    northern Sweden. The comparison covers sampled wheel tracks and adjacent soil
    on stony glacial till.
  selection: The GOLD record denotes mineral soil beneath the organic layer of a boreal
    forest. This study explicitly compared cores of upper mineral soil from two recently
    clear-cut boreal stands. The study sites are an independent example of disturbance
    in this material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cf61f100c6
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  locator: Native identity and source attestation
  summary: The GOLD record denotes mineral soil beneath the organic layer of a boreal
    forest. This study explicitly compared cores of upper mineral soil from two recently
    clear-cut boreal stands. The study sites are an independent example of disturbance
    in this material.
  snapshot_sha256: 29fe854f95004b81c887b42ad6a5af3c0824372055320741ab03d85a8992f319
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.skogforsk.se/cd_20210204134328/contentassets/da40fbbc7c384f1e9a42e91d8d022eb5/arbetsrapport-1033-2020_.pdf
  locator: Site report, pp. 5–8, site descriptions
  summary: The study team sampled mineral soil at two former conifer stands on stony
    till in northern Sweden. The forest had already been harvested at sampling.
  snapshot_sha256: daba693f24e377f32bb17007b2b871e5a8e84c8c2b11ef77ddef3986b2e132a5
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf
  locator: Hansson et al., poster P.3.10, field design
  summary: The team collected 71 cores from the upper 5 cm of mineral soil after a
    34 Mg loaded forwarder made six passes. Samples from alongside the wheel tracks
    supplied the comparison.
  snapshot_sha256: 6ad911089a8a3a2a0adf8391c70c4ad1f53ff3b52b40a30a118d8aced70987f8
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf
  locator: Hansson et al., poster P.3.10, bulk density
  summary: Across both sites, bulk density averaged 1.39 g/cm³ under wheel tracks
    and 1.13 g/cm³ in the adjacent mineral soil.
  snapshot_sha256: 6ad911089a8a3a2a0adf8391c70c4ad1f53ff3b52b40a30a118d8aced70987f8
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.skogforsk.se/cd_20210204134328/contentassets/da40fbbc7c384f1e9a42e91d8d022eb5/arbetsrapport-1033-2020_.pdf
  locator: Site report, p. 5, summary of the soil core analyses
  summary: Total porosity in the tracks was 24% lower than in adjacent soil at Rotflakamyran
    and 12% lower at Trågalidsberget.
  snapshot_sha256: daba693f24e377f32bb17007b2b871e5a8e84c8c2b11ef77ddef3986b2e132a5
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf
  locator: Hansson et al., poster P.3.10, X-ray tomography
  summary: X-ray tomography showed reduced volume and connectivity of structural pores
    wider than 60 µm in wheel-track soil.
  snapshot_sha256: 6ad911089a8a3a2a0adf8391c70c4ad1f53ff3b52b40a30a118d8aced70987f8
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf
  locator: Hansson et al., poster P.3.10, hydraulic conductivity
  summary: Saturated hydraulic conductivity in track soil was 70% lower than in soil
    collected alongside the tracks.
  snapshot_sha256: 6ad911089a8a3a2a0adf8391c70c4ad1f53ff3b52b40a30a118d8aced70987f8
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://www.cef-cfr.ca/uploads/Colloque/ProgramAndAbstracts-NAFSC_ISFS_2018.pdf
  locator: Hansson et al., poster P.3.10, interpretation of X-ray and hydraulic measurements
  summary: The authors attributed the lower conductivity to a smaller, less connected
    large-pore network on the basis of the core measurements and images. Pore connectivity
    was not manipulated separately.
  snapshot_sha256: 6ad911089a8a3a2a0adf8391c70c4ad1f53ff3b52b40a30a118d8aced70987f8
  accessed_at: '2026-12-18T10:59:40.999207Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-coarse-beach-c384/.temp/rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-coarse-beach-c384/.temp/rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-coarse-beach-c384/.temp/rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Mineral soil compaction and water transmission at Rotflakamyran and Trågalidsberget
  outcome: supported
  summary: The study team sampled mineral soil at two former conifer stands on stony
    till in northern Sweden. The forest had already been harvested at sampling. The
    team collected 71 cores from the upper 5 cm of mineral soil after a 34 Mg loaded
    forwarder made six passes. Samples from alongside the wheel tracks supplied the
    comparison. Across both sites, bulk density averaged 1.39 g/cm³ under wheel tracks
    and 1.13 g/cm³ in the adjacent mineral soil. Total porosity in the tracks was
    24% lower than in adjacent soil at Rotflakamyran and 12% lower at Trågalidsberget.
    X-ray tomography showed reduced volume and connectivity of structural pores wider
    than 60 µm in wheel-track soil. Saturated hydraulic conductivity in track soil
    was 70% lower than in soil collected alongside the tracks. The authors attributed
    the lower conductivity to a smaller, less connected large-pore network on the
    basis of the core measurements and images. Pore connectivity was not manipulated
    separately.
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: rotflakamyran-and-tragalidsberget-mineral-soil-wheel-tracks
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Boreal mineral soil lacks the field comparison of forestry traffic, pore
    structure and saturated hydraulic conductivity
  description: The study team sampled mineral soil at two former conifer stands on
    stony till in northern Sweden. The forest had already been harvested at sampling.
    The team collected 71 cores from the upper 5 cm of mineral soil after a 34 Mg
    loaded forwarder made six passes. Samples from alongside the wheel tracks supplied
    the comparison. Across both sites, bulk density averaged 1.39 g/cm³ under wheel
    tracks and 1.13 g/cm³ in the adjacent mineral soil. Total porosity in the tracks
    was 24% lower than in adjacent soil at Rotflakamyran and 12% lower at Trågalidsberget.
    X-ray tomography showed reduced volume and connectivity of structural pores wider
    than 60 µm in wheel-track soil. Saturated hydraulic conductivity in track soil
    was 70% lower than in soil collected alongside the tracks. The authors attributed
    the lower conductivity to a smaller, less connected large-pore network on the
    basis of the core measurements and images. Pore connectivity was not manipulated
    separately.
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
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the wheel-track comparison with sampling depth, site-specific porosity
    changes and the interpretation supported by the pore images.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm that cores were from the top 5 cm of mineral soil and that adjacent soil
    supplies the comparison.
  - Verify the assignment of the two porosity changes in the site report and compare
    the conductivity and density values with poster P.3.10.
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
limitations:
- The observations apply to the upper 5 cm of mineral soil in these two harvested
  stands. The 71 cores sample two sites.
- The pore images support a physical explanation for the conductivity difference.
  The design did not vary pore connectivity independently.
- Runoff, nutrient loss and subsequent seedling performance were outside this comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T102457Z-vastmanland-boreal-mineral-soil-fire
  relationship: follows_up
```
