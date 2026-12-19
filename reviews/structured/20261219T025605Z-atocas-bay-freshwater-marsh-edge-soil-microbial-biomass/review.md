# Review Atocas Bay microbial biomass and soil hydrolysis at the freshwater marsh boundary

- Review: 20261219T025605Z-atocas-bay-freshwater-marsh-edge-soil-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:53:42.416339Z
- Finished UTC: 2026-12-19T02:56:05.699793Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The intermittently inundated soil carried greater microbial biomass N and potential β-glucosidase activity than permanently flooded soil. The wet-meadow biomass C group overlapped the other two zones.

## Scope And Provenance

Community biomass C and N, potential β-glucosidase activity and water content in four wet-meadow plots at the freshwater marsh–upland boundary.

Selection: The mapped wet meadows surround the freshwater marsh centers and grade into never-inundated uplands.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7c07ade4f142f53ccdaffca728efbae92cede7bf.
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

### Microbial biomass and potential hydrolysis in freshwater marsh-edge soils

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

Dong et al., section 2.5 and Figure 2, first row. Estimated microbial biomass C in intact sedge, intact reed canary grass, restored reed canary grass and restored bulrush soil was approximately 895, 1,275, 980 and 825 mg C kg⁻¹ soil, respectively (plotted means ± SE, three cores per plot). Biomass was estimated from the difference between paired extracts. Center, wet-meadow and upland soil had hydroperiod letters B, AB and A. The wet meadow shared a letter with each adjoining zone at the corrected α = 0.017. Individual wet-meadow plots had letters ab, a, ab and ab (corrected α = 0.0014). Dong et al., section 3.3 and Figure 2, second and third rows. In the same wet-meadow plots, microbial biomass N was approximately 163, 177, 207 and 116 mg N kg⁻¹ soil (figure means ± SE, three cores per plot; letters ab, a, a and ab). The restored reed canary grass bar near 207 exceeds the 185 mg kg⁻¹ upper value stated in section 3.3. Wet-meadow and upland N were both higher than in the permanently flooded center (hydroperiod groups B, A and A). The microbial C:N ratio shared letter A across all three zones.

## Findings

### F1: The freshwater marsh–upland soil record lacks a measured wet-meadow microbial biomass comparison

minor / open / confirmed; issue key: atocas-bay-freshwater-marsh-edge-soil-microbial-biomass.

Previous graphs measured physical and chemical soil properties or net gases. This study measured biomass and hydrolytic potential in directly sampled, intermittently flooded wet-meadow soils.

## Recommended Actions And Acceptance Checks

### ACT1

Append the observed hydroperiod comparisons of soil community biomass, soil water and β-glucosidase potential in Atocas Bay wet meadows.

- Retain all four earlier graphs and the GOLD 8260 source row.
- Read the wet-meadow bars separately from the two adjacent zones and preserve the significance groups for microbial C and N.
- Bind the potential soil hydrolysis denominator, nested sampling and measured soil moisture.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.04d1069c2d; GOLD 8260 wetland–upland transition freshwater marsh soil and four existing graphs | supports | The sampled wet-meadow soils occur between permanent marsh and upland. |
| E2 | DOI:10.1111/fwb.70313; Sections 2.1–2.6, Figure 1, Table 2 and Figures 2–3 | supports | Dong et al., sections 2.1–2.3 and 2.6, Figure 1. In July 2022 the authors sampled 0–10 cm soil in the wet meadows between the inundated centers and uplands of two freshwater marshes 350 m apart at Atocas Bay Reserve, Ontario. They distinguished inundation classes using six plot visits in 2021–2022. Four 10 × 10 m wet-meadow plots comprised intact sedge, intact reed canary grass, restored reed canary grass and restored bulrush. Three soil cores per plot supplied 12 wet-meadow observations. Two center plots and three upland plots supplied six and nine observations, respectively. Continuous water levels were available only for the centers. There was one intact and one restored marsh. |
| E3 | DOI:10.1111/fwb.70313; Table 2, soil gravimetric moisture in all four intermittently inundated plots | supports | Dong et al., Table 2. Soil gravimetric moisture averaged 65.9%, 88.5%, 59.7% and 55.6% in the intact sedge, intact reed canary grass, restored reed canary grass and restored bulrush plots, respectively. Pooled center, wet-meadow and upland means were 89.4%, 67.4% and 36.9% (groups A, A and B, omnibus P &lt; 0.001). The wet-meadow soils were wetter than the upland soils at this sampling. The field moisture values describe the material used in the biomass comparisons. Vegetation, drainage history and inundation varied together. |
| E4 | DOI:10.1111/fwb.70313; Figure 2, first through third rows, and section 3.3 | supports | Dong et al., section 2.5 and Figure 2, first row. Estimated microbial biomass C in intact sedge, intact reed canary grass, restored reed canary grass and restored bulrush soil was approximately 895, 1,275, 980 and 825 mg C kg⁻¹ soil, respectively (plotted means ± SE, three cores per plot). Biomass was estimated from the difference between paired extracts. Center, wet-meadow and upland soil had hydroperiod letters B, AB and A. The wet meadow shared a letter with each adjoining zone at the corrected α = 0.017. Individual wet-meadow plots had letters ab, a, ab and ab (corrected α = 0.0014). Dong et al., section 3.3 and Figure 2, second and third rows. In the same wet-meadow plots, microbial biomass N was approximately 163, 177, 207 and 116 mg N kg⁻¹ soil (figure means ± SE, three cores per plot; letters ab, a, a and ab). The restored reed canary grass bar near 207 exceeds the 185 mg kg⁻¹ upper value stated in section 3.3. Wet-meadow and upland N were both higher than in the permanently flooded center (hydroperiod groups B, A and A). The microbial C:N ratio shared letter A across all three zones. |
| E5 | DOI:10.1111/fwb.70313; Figure 3, first row, and section 2.5 | supports | Dong et al., sections 2.5 and 3.4 and Figure 3, first row. In the four wet-meadow plots, potential soil β-glucosidase activity averaged approximately 236, 215, 251 and 192 nmol h⁻¹ g⁻¹ dry soil, respectively (figure means ± SE, three cores per plot). All four vegetation plots had letter a. Across hydrological groups the wet meadow and upland had higher potential activity than the permanently inundated center (B, A and A in center, wet meadow and upland order). The assay measures potential hydrolysis in field-collected soil. The field survey did not independently vary inundation or measure a field decomposition rate. |

## Limits And Additional Notes

- The natural transect comparison has one marsh of each restoration history.
- Soil cores are nested within vegetation plots. A field hydroperiod response cannot be causally separated from vegetation or history.
- Figure 2 and section 3.3 disagree on the upper microbial biomass N mean.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T025605Z-atocas-bay-freshwater-marsh-edge-soil-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Review Atocas Bay microbial biomass and soil hydrolysis at the freshwater marsh
  boundary
started_at: '2026-12-19T02:53:42.416339Z'
finished_at: '2026-12-19T02:56:05.699793Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Reopened the original plot map, field methods, Table 2 and Figures
    2–3 and independently checked the estimates and hydroperiod test families.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The intermittently inundated soil carried greater microbial biomass N and
  potential β-glucosidase activity than permanently flooded soil. The wet-meadow biomass
  C group overlapped the other two zones.
source:
  git_revision: 7c07ade4f142f53ccdaffca728efbae92cede7bf
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 68d09ee6da0172f7f56ca22339b5503cdbf871ddc0b6b5db5bb159872930ef3f
    role: target
  - path: reviews/structured/20261218T090228Z-old-woman-creek-transition-soil-and-net-gas-carbon/review.yaml
    sha256: ddae82fcff9ce4db6792078f7581583f2ad8f6125f1a0a10299765b49da9a0b2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Community biomass C and N, potential β-glucosidase activity and water
    content in four wet-meadow plots at the freshwater marsh–upland boundary.
  selection: The mapped wet meadows surround the freshwater marsh centers and grade
    into never-inundated uplands.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.04d1069c2d
  locator: GOLD 8260 wetland–upland transition freshwater marsh soil and four existing
    graphs
  summary: The sampled wet-meadow soils occur between permanent marsh and upland.
  snapshot_sha256: 68d09ee6da0172f7f56ca22339b5503cdbf871ddc0b6b5db5bb159872930ef3f
  accessed_at: '2026-12-19T02:56:05.699793Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/fwb.70313
  locator: Sections 2.1–2.6, Figure 1, Table 2 and Figures 2–3
  summary: Dong et al., sections 2.1–2.3 and 2.6, Figure 1. In July 2022 the authors
    sampled 0–10 cm soil in the wet meadows between the inundated centers and uplands
    of two freshwater marshes 350 m apart at Atocas Bay Reserve, Ontario. They distinguished
    inundation classes using six plot visits in 2021–2022. Four 10 × 10 m wet-meadow
    plots comprised intact sedge, intact reed canary grass, restored reed canary grass
    and restored bulrush. Three soil cores per plot supplied 12 wet-meadow observations.
    Two center plots and three upland plots supplied six and nine observations, respectively.
    Continuous water levels were available only for the centers. There was one intact
    and one restored marsh.
  snapshot_sha256: 071ac6c4e28674511d6d4c6df73a411dd64cd5a8a127b47fa51e67ab1062c3f7
  accessed_at: '2026-12-19T02:56:05.699793Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/fwb.70313
  locator: Table 2, soil gravimetric moisture in all four intermittently inundated
    plots
  summary: Dong et al., Table 2. Soil gravimetric moisture averaged 65.9%, 88.5%,
    59.7% and 55.6% in the intact sedge, intact reed canary grass, restored reed canary
    grass and restored bulrush plots, respectively. Pooled center, wet-meadow and
    upland means were 89.4%, 67.4% and 36.9% (groups A, A and B, omnibus P < 0.001).
    The wet-meadow soils were wetter than the upland soils at this sampling. The field
    moisture values describe the material used in the biomass comparisons. Vegetation,
    drainage history and inundation varied together.
  snapshot_sha256: 071ac6c4e28674511d6d4c6df73a411dd64cd5a8a127b47fa51e67ab1062c3f7
  accessed_at: '2026-12-19T02:56:05.699793Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1111/fwb.70313
  locator: Figure 2, first through third rows, and section 3.3
  summary: Dong et al., section 2.5 and Figure 2, first row. Estimated microbial biomass
    C in intact sedge, intact reed canary grass, restored reed canary grass and restored
    bulrush soil was approximately 895, 1,275, 980 and 825 mg C kg⁻¹ soil, respectively
    (plotted means ± SE, three cores per plot). Biomass was estimated from the difference
    between paired extracts. Center, wet-meadow and upland soil had hydroperiod letters
    B, AB and A. The wet meadow shared a letter with each adjoining zone at the corrected
    α = 0.017. Individual wet-meadow plots had letters ab, a, ab and ab (corrected
    α = 0.0014). Dong et al., section 3.3 and Figure 2, second and third rows. In
    the same wet-meadow plots, microbial biomass N was approximately 163, 177, 207
    and 116 mg N kg⁻¹ soil (figure means ± SE, three cores per plot; letters ab, a,
    a and ab). The restored reed canary grass bar near 207 exceeds the 185 mg kg⁻¹
    upper value stated in section 3.3. Wet-meadow and upland N were both higher than
    in the permanently flooded center (hydroperiod groups B, A and A). The microbial
    C:N ratio shared letter A across all three zones.
  snapshot_sha256: 3258658ad236b8c51e91228aa9baf300e22d5acf0dc1f66eec2b867ffc7110ec
  accessed_at: '2026-12-19T02:56:05.699793Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1111/fwb.70313
  locator: Figure 3, first row, and section 2.5
  summary: Dong et al., sections 2.5 and 3.4 and Figure 3, first row. In the four
    wet-meadow plots, potential soil β-glucosidase activity averaged approximately
    236, 215, 251 and 192 nmol h⁻¹ g⁻¹ dry soil, respectively (figure means ± SE,
    three cores per plot). All four vegetation plots had letter a. Across hydrological
    groups the wet meadow and upland had higher potential activity than the permanently
    inundated center (B, A and A in center, wet meadow and upland order). The assay
    measures potential hydrolysis in field-collected soil. The field survey did not
    independently vary inundation or measure a field decomposition rate.
  snapshot_sha256: ca0418b19f4e073eb280aca65dda125cf13f54c9ecedd6ee3e6769566e0d8859
  accessed_at: '2026-12-19T02:56:05.699793Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/atocas-bay-freshwater-marsh-edge-soil-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/atocas-bay-freshwater-marsh-edge-soil-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/atocas-bay-freshwater-marsh-edge-soil-microbial-biomass/projected.tsv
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
  topic: Microbial biomass and potential hydrolysis in freshwater marsh-edge soils
  outcome: supported
  summary: Dong et al., section 2.5 and Figure 2, first row. Estimated microbial biomass
    C in intact sedge, intact reed canary grass, restored reed canary grass and restored
    bulrush soil was approximately 895, 1,275, 980 and 825 mg C kg⁻¹ soil, respectively
    (plotted means ± SE, three cores per plot). Biomass was estimated from the difference
    between paired extracts. Center, wet-meadow and upland soil had hydroperiod letters
    B, AB and A. The wet meadow shared a letter with each adjoining zone at the corrected
    α = 0.017. Individual wet-meadow plots had letters ab, a, ab and ab (corrected
    α = 0.0014). Dong et al., section 3.3 and Figure 2, second and third rows. In
    the same wet-meadow plots, microbial biomass N was approximately 163, 177, 207
    and 116 mg N kg⁻¹ soil (figure means ± SE, three cores per plot; letters ab, a,
    a and ab). The restored reed canary grass bar near 207 exceeds the 185 mg kg⁻¹
    upper value stated in section 3.3. Wet-meadow and upland N were both higher than
    in the permanently flooded center (hydroperiod groups B, A and A). The microbial
    C:N ratio shared letter A across all three zones.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: atocas-bay-freshwater-marsh-edge-soil-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The freshwater marsh–upland soil record lacks a measured wet-meadow microbial
    biomass comparison
  description: Previous graphs measured physical and chemical soil properties or net
    gases. This study measured biomass and hydrolytic potential in directly sampled,
    intermittently flooded wet-meadow soils.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the observed hydroperiod comparisons of soil community biomass,
    soil water and β-glucosidase potential in Atocas Bay wet meadows.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all four earlier graphs and the GOLD 8260 source row.
  - Read the wet-meadow bars separately from the two adjacent zones and preserve the
    significance groups for microbial C and N.
  - Bind the potential soil hydrolysis denominator, nested sampling and measured soil
    moisture.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- The natural transect comparison has one marsh of each restoration history.
- Soil cores are nested within vegetation plots. A field hydroperiod response cannot
  be causally separated from vegetation or history.
- Figure 2 and section 3.3 disagree on the upper microbial biomass N mean.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T090228Z-old-woman-creek-transition-soil-and-net-gas-carbon
  relationship: The previous Old Woman Creek study quantified unpartitioned respiration
    and methane in different transition soil.
```
