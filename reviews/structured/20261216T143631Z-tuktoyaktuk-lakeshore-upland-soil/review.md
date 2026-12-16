# Soil moisture, frost-table depth and temperature across three western Arctic lakeshore uplands

- Review: 20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T14:35:07.535198Z
- Finished UTC: 2026-12-16T14:36:31.629694Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Canadian western Arctic, eroding tundra slopes beside three lakes had wetter soil and a deeper frost table on average than adjacent stable upland tundra. The reported mean near-surface soil temperatures were 14.1 and 13.3 °C, respectively.

## Scope And Provenance

Measurements in the stable and visibly eroding terrestrial soil zones at Big Bear, Little Bear and Kigiaq in 2022–2023.

Selection: Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore landscape and reports no organism count. Bennett et al. explicitly classify the sampled terrestrial upland, map its position on each lakeshore and place the wet shoreline and water sampling stations in separate zones. The three Canadian transects add external study examples to this owner.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df76a587499428a498472f1c2031943b51676a1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.16ef0500e1 | The native validation passed. |

## Scientific And Domain Assessments

### Direct measurements of Arctic lakeshore upland soil across naturally different erosion states

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran from stable mineral upland tundra across a slope with visible thermokarst erosion to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones. The following comparisons concern the soil of those zones during the 2022 and 2023 growing-season campaigns. Field-probe measurements showed higher volumetric soil water content in the naturally eroding tundra than in the stable upslope tundra (Results §3.2, P &lt; 0.001). Three probe readings around each terrestrial microsite were averaged at a visit. Locations with an organic surface layer were calibrated for tundra soils. The probed frost table deepened earlier in the growing season on the eroding tundra slopes and was deeper on average than in the stable upslope tundra (Results §3.2, P = 0.03 for the average-depth comparison). The investigators averaged three probe depths to mechanical resistance around each terrestrial microsite. The authors report mean near-surface soil temperatures of 14.1 °C in eroding tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures came from continuous measurements in the upper approximately 2.5 cm, with handheld measurements at 2.5 cm used to fill gaps. The two means describe the monitored terrestrial zones.

## Findings

### F1: Arctic lakeshore transects directly establish upland context and field comparisons of soil physical properties

minor / open / confirmed; issue key: tuktoyaktuk-lakeshore-upland-soil.

Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran from stable mineral upland tundra across a slope with visible thermokarst erosion to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones. The following comparisons concern the soil of those zones during the 2022 and 2023 growing-season campaigns. Field-probe measurements showed higher volumetric soil water content in the naturally eroding tundra than in the stable upslope tundra (Results §3.2, P &lt; 0.001). Three probe readings around each terrestrial microsite were averaged at a visit. Locations with an organic surface layer were calibrated for tundra soils. The probed frost table deepened earlier in the growing season on the eroding tundra slopes and was deeper on average than in the stable upslope tundra (Results §3.2, P = 0.03 for the average-depth comparison). The investigators averaged three probe depths to mechanical resistance around each terrestrial microsite. The authors report mean near-surface soil temperatures of 14.1 °C in eroding tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures came from continuous measurements in the upper approximately 2.5 cm, with handheld measurements at 2.5 cm used to fill gaps. The two means describe the monitored terrestrial zones.

## Recommended Actions And Acceptance Checks

### ACT1

Append the independently documented lakeshore-upland soil moisture, frost-table and near-surface temperature comparisons at three named western Arctic lakes.

- Read the site map, field photographs and terrestrial zone assignments against Fig. 1 and §2.2.
- Match field probe methods to water content, average frost-table depth and near-surface soil temperature results.
- Preserve the three earlier graph IDs, all older edge ratings, source scope, previous findings and event content.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/upland_zone.yaml; Native identity and source attestation | supports | Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore landscape and reports no organism count. Bennett et al. explicitly classify the sampled terrestrial upland, map its position on each lakeshore and place the wet shoreline and water sampling stations in separate zones. The three Canadian transects add external study examples to this owner. |
| E2 | https://doi.org/10.1029/2026JG009893; Bennett et al. (2026), Fig. 1 and §§2.1–2.5. Named lake transects, terrestrial sampling positions, dates and design. | supports | Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran from stable mineral upland tundra across a slope with visible thermokarst erosion to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones. The following comparisons concern the soil of those zones during the 2022 and 2023 growing-season campaigns. |
| E3 | https://doi.org/10.1029/2026JG009893; §§2.5 and 3.2, field probe and reported water-content contrast. | supports | Field-probe measurements showed higher volumetric soil water content in the naturally eroding tundra than in the stable upslope tundra (Results §3.2, P &lt; 0.001). Three probe readings around each terrestrial microsite were averaged at a visit. Locations with an organic surface layer were calibrated for tundra soils. |
| E4 | https://doi.org/10.1029/2026JG009893; §§2.5 and 3.2, frost-depth probe and comparison of seasonal change and average depth. | supports | The probed frost table deepened earlier in the growing season on the eroding tundra slopes and was deeper on average than in the stable upslope tundra (Results §3.2, P = 0.03 for the average-depth comparison). The investigators averaged three probe depths to mechanical resistance around each terrestrial microsite. |
| E5 | https://doi.org/10.1029/2026JG009893; §§2.5 and 4.2, near-surface soil temperature acquisition, gap filling and reported zone-specific means. | supports | The authors report mean near-surface soil temperatures of 14.1 °C in eroding tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures came from continuous measurements in the upper approximately 2.5 cm, with handheld measurements at 2.5 cm used to fill gaps. The two means describe the monitored terrestrial zones. |

## Limits And Additional Notes

- The comparison used existing site conditions. The three lake transects were selected, and erosion, slope position, surface material and vegetation covaried. Site contrasts cannot isolate a causal contribution of erosion or quantify an ice-loss rate.
- Four microsites per zone were usual and eight were designated in the Kigiaq eroding zone. The authors report 27 terrestrial microsites, including 22 vegetated and five bare microsites, all five in eroding terrain. Their sampling-unit accounting is retained as reported. Repeated dates and three within-microsite probe readings do not represent separate lake sites.
- Big Bear and Little Bear were sampled weekly during 9 June–24 August 2022 and 29 June–31 July 2023. Kigiaq was visited on 26 August 2022 and 1 and 19 July 2023. These are growing-season, unevenly sampled comparisons, with no annual means.
- Section 4.2 gives temperature values of 14.1 ± 4.2 and 13.3 ± 4.6 °C for the eroding and stable zones. The paragraph supplies no temperature-specific inferential test or definition of its dispersion values. Only the means are used in the graph. The two p-values are reported for water content and average frost-table depth.
- The 2024 surface-soil sampling, water-column measurements, gas fluxes and trench-free explanations of ice loss are outside this field comparison. The study did not manipulate a lake level or assign erosion treatments.
- The Fig. 1f scale is schematic. No distance from shore for a particular soil microsite was inferred from that figure.
- Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore landscape and reports no organism count. Bennett et al. explicitly classify the sampled terrestrial upland, map its position on each lakeshore and place the wet shoreline and water sampling stations in separate zones. The three Canadian transects add external study examples to this owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T143631Z-tuktoyaktuk-lakeshore-upland-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Soil moisture, frost-table depth and temperature across three western Arctic
  lakeshore uplands
started_at: '2026-12-16T14:35:07.535198Z'
finished_at: '2026-12-16T14:36:31.629694Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the original publisher paper, inspected Figure 1 and
    its landward sampling stations, and independently cross-checked the repeated soil
    measurements, numerical results and study limits.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Canadian western Arctic, eroding tundra slopes beside three lakes
  had wetter soil and a deeper frost table on average than adjacent stable upland
  tundra. The reported mean near-surface soil temperatures were 14.1 and 13.3 °C,
  respectively.
source:
  git_revision: 2df76a587499428a498472f1c2031943b51676a1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: 7fcd426c681f2de4bdbf5cdb6970c63d03d856ca69293752b23f2a02fbadebcd
    role: target
  - path: reviews/structured/20261215T102509Z-upland-zone-source-review/review.yaml
    sha256: 036d5f06281074dff79e7db5b2e40e8c2219f09c9ccb65ff3bcaeb88df39d270
    role: context
  - path: reviews/structured/20261215T111028Z-lakeshore-upland-evidence-scope/review.yaml
    sha256: 041e949b19d8d73fbde6d74efa7b6b328e2f3d19a69780d5385cba488841d01b
    role: context
  - path: reviews/structured/20261215T130702Z-lakeshore-upland-geneva-soil-wetting/review.yaml
    sha256: c63d4bcfadb664aed206ef718eb9d4fa0be946e3c3a1b4bb50d0c852f3e411b2
    role: context
  - path: reviews/structured/20261215T132158Z-lakeshore-upland-old-woman-creek-optodes/review.yaml
    sha256: c3beeade1e8daa98966e847eba83892a6bf46ba7bd90a96f378e14495be7e244
    role: context
targets:
- target_id: habitatmech:GOLD.16ef0500e1
  label: lakeshore upland zone soil
  path: data/habitats/terrestrial/upland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
scope:
  description: Measurements in the stable and visibly eroding terrestrial soil zones
    at Big Bear, Little Bear and Kigiaq in 2022–2023.
  selection: Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore
    landscape and reports no organism count. Bennett et al. explicitly classify the
    sampled terrestrial upland, map its position on each lakeshore and place the wet
    shoreline and water sampling stations in separate zones. The three Canadian transects
    add external study examples to this owner.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/upland_zone.yaml
  locator: Native identity and source attestation
  summary: Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore
    landscape and reports no organism count. Bennett et al. explicitly classify the
    sampled terrestrial upland, map its position on each lakeshore and place the wet
    shoreline and water sampling stations in separate zones. The three Canadian transects
    add external study examples to this owner.
  snapshot_sha256: 7fcd426c681f2de4bdbf5cdb6970c63d03d856ca69293752b23f2a02fbadebcd
  accessed_at: '2026-12-16T14:36:31.629694Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2026JG009893
  locator: Bennett et al. (2026), Fig. 1 and §§2.1–2.5. Named lake transects, terrestrial
    sampling positions, dates and design.
  summary: Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little
    Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran
    from stable mineral upland tundra across a slope with visible thermokarst erosion
    to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones.
    The following comparisons concern the soil of those zones during the 2022 and
    2023 growing-season campaigns.
  snapshot_sha256: b19f54dde0c2dd6e8a5e8e581ee7dba694b4de7a51caaa11d9182101dff0e740
  accessed_at: '2026-12-16T14:36:31.629694Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2026JG009893
  locator: §§2.5 and 3.2, field probe and reported water-content contrast.
  summary: Field-probe measurements showed higher volumetric soil water content in
    the naturally eroding tundra than in the stable upslope tundra (Results §3.2,
    P < 0.001). Three probe readings around each terrestrial microsite were averaged
    at a visit. Locations with an organic surface layer were calibrated for tundra
    soils.
  snapshot_sha256: b19f54dde0c2dd6e8a5e8e581ee7dba694b4de7a51caaa11d9182101dff0e740
  accessed_at: '2026-12-16T14:36:31.629694Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1029/2026JG009893
  locator: §§2.5 and 3.2, frost-depth probe and comparison of seasonal change and
    average depth.
  summary: The probed frost table deepened earlier in the growing season on the eroding
    tundra slopes and was deeper on average than in the stable upslope tundra (Results
    §3.2, P = 0.03 for the average-depth comparison). The investigators averaged three
    probe depths to mechanical resistance around each terrestrial microsite.
  snapshot_sha256: b19f54dde0c2dd6e8a5e8e581ee7dba694b4de7a51caaa11d9182101dff0e740
  accessed_at: '2026-12-16T14:36:31.629694Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1029/2026JG009893
  locator: §§2.5 and 4.2, near-surface soil temperature acquisition, gap filling and
    reported zone-specific means.
  summary: The authors report mean near-surface soil temperatures of 14.1 °C in eroding
    tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures came from continuous
    measurements in the upper approximately 2.5 cm, with handheld measurements at
    2.5 cm used to fill gaps. The two means describe the monitored terrestrial zones.
  snapshot_sha256: b19f54dde0c2dd6e8a5e8e581ee7dba694b4de7a51caaa11d9182101dff0e740
  accessed_at: '2026-12-16T14:36:31.629694Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/upland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tuktoyaktuk-lakeshore-upland-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tuktoyaktuk-lakeshore-upland-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tuktoyaktuk-lakeshore-upland-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct measurements of Arctic lakeshore upland soil across naturally different
    erosion states
  outcome: supported
  summary: Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little
    Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran
    from stable mineral upland tundra across a slope with visible thermokarst erosion
    to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones.
    The following comparisons concern the soil of those zones during the 2022 and
    2023 growing-season campaigns. Field-probe measurements showed higher volumetric
    soil water content in the naturally eroding tundra than in the stable upslope
    tundra (Results §3.2, P < 0.001). Three probe readings around each terrestrial
    microsite were averaged at a visit. Locations with an organic surface layer were
    calibrated for tundra soils. The probed frost table deepened earlier in the growing
    season on the eroding tundra slopes and was deeper on average than in the stable
    upslope tundra (Results §3.2, P = 0.03 for the average-depth comparison). The
    investigators averaged three probe depths to mechanical resistance around each
    terrestrial microsite. The authors report mean near-surface soil temperatures
    of 14.1 °C in eroding tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures
    came from continuous measurements in the upper approximately 2.5 cm, with handheld
    measurements at 2.5 cm used to fill gaps. The two means describe the monitored
    terrestrial zones.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: tuktoyaktuk-lakeshore-upland-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Arctic lakeshore transects directly establish upland context and field comparisons
    of soil physical properties
  description: Bennett et al. mapped three tundra-to-lake transects at Big Bear, Little
    Bear and Kigiaq near Trail Valley Creek, Northwest Territories, Canada. Each ran
    from stable mineral upland tundra across a slope with visible thermokarst erosion
    to its adjoining lake. Figure 1f identifies the two terrestrial sampling zones.
    The following comparisons concern the soil of those zones during the 2022 and
    2023 growing-season campaigns. Field-probe measurements showed higher volumetric
    soil water content in the naturally eroding tundra than in the stable upslope
    tundra (Results §3.2, P < 0.001). Three probe readings around each terrestrial
    microsite were averaged at a visit. Locations with an organic surface layer were
    calibrated for tundra soils. The probed frost table deepened earlier in the growing
    season on the eroding tundra slopes and was deeper on average than in the stable
    upslope tundra (Results §3.2, P = 0.03 for the average-depth comparison). The
    investigators averaged three probe depths to mechanical resistance around each
    terrestrial microsite. The authors report mean near-surface soil temperatures
    of 14.1 °C in eroding tundra and 13.3 °C in stable upland tundra (§4.2). Temperatures
    came from continuous measurements in the upper approximately 2.5 cm, with handheld
    measurements at 2.5 cm used to fill gaps. The two means describe the monitored
    terrestrial zones.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the independently documented lakeshore-upland soil moisture,
    frost-table and near-surface temperature comparisons at three named western Arctic
    lakes.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the site map, field photographs and terrestrial zone assignments against
    Fig. 1 and §2.2.
  - Match field probe methods to water content, average frost-table depth and near-surface
    soil temperature results.
  - Preserve the three earlier graph IDs, all older edge ratings, source scope, previous
    findings and event content.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
limitations:
- The comparison used existing site conditions. The three lake transects were selected,
  and erosion, slope position, surface material and vegetation covaried. Site contrasts
  cannot isolate a causal contribution of erosion or quantify an ice-loss rate.
- Four microsites per zone were usual and eight were designated in the Kigiaq eroding
  zone. The authors report 27 terrestrial microsites, including 22 vegetated and five
  bare microsites, all five in eroding terrain. Their sampling-unit accounting is
  retained as reported. Repeated dates and three within-microsite probe readings do
  not represent separate lake sites.
- Big Bear and Little Bear were sampled weekly during 9 June–24 August 2022 and 29
  June–31 July 2023. Kigiaq was visited on 26 August 2022 and 1 and 19 July 2023.
  These are growing-season, unevenly sampled comparisons, with no annual means.
- Section 4.2 gives temperature values of 14.1 ± 4.2 and 13.3 ± 4.6 °C for the eroding
  and stable zones. The paragraph supplies no temperature-specific inferential test
  or definition of its dispersion values. Only the means are used in the graph. The
  two p-values are reported for water content and average frost-table depth.
- The 2024 surface-soil sampling, water-column measurements, gas fluxes and trench-free
  explanations of ice loss are outside this field comparison. The study did not manipulate
  a lake level or assign erosion treatments.
- The Fig. 1f scale is schematic. No distance from shore for a particular soil microsite
  was inferred from that figure.
- Native GOLD ecosystem 7287 names the upland soil portion of the lakeshore landscape
  and reports no organism count. Bennett et al. explicitly classify the sampled terrestrial
  upland, map its position on each lakeshore and place the wet shoreline and water
  sampling stations in separate zones. The three Canadian transects add external study
  examples to this owner.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T132158Z-lakeshore-upland-old-woman-creek-optodes
  relationship: The Romanenko and Geneva studies retain their PARTIAL habitat-context
    edges. The Patel oxygen study retains direct support on its two edges. The Canadian
    transects supply an independent, explicitly classified terrestrial upland field
    comparison.
```
