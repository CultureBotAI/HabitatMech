# Litter leachate, warming and respiratory activity of upland soil at Thomsons Lake

- Review: 20261219T025421Z-thomsons-lake-upland-soil-respiratory-activity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:50:56.838650Z
- Finished UTC: 2026-12-19T02:54:21.685402Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two never-inundated upland soils along a Thomsons Lake transect, carbon dioxide efflux rose after litter leachate was added to partly dried cores and again after rainwater addition and warming. A separate assay on dryland soil estimated contributions to respiration from the bacterial and fungal communities.

## Scope And Provenance

Qiu et al. distinguish woodland at the margin of the terrestrial catchment (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western Australia. Table 1 describes both sites as never inundated. The lakebed and periodically flooded fringe were different sampling sites. This case is independent of the native GOLD source. Litter leachate changed moisture and supplied dissolved constituents together. Subsequent rainwater and warming followed a common sequence without parallel dry controls. Net core gas flux did not isolate bacterial versus fungal respiration. The separate substrate-induced soil assay estimates group contributions through selective inhibition, for which the authors acknowledge imperfect specificity.

Selection: Qiu et al. distinguish woodland at the margin of the terrestrial catchment (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western Australia. Table 1 describes both sites as never inundated. The lakebed and periodically flooded fringe were different sampling sites. This case is independent of the native GOLD source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd2d3565ea294a64e51aaabea1f5ea9639cc174d.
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

### Litter leachate, warming and respiratory activity of upland soil at Thomsons Lake

evidence: supported. Targets: habitatmech:GOLD.16ef0500e1.

Table 1 and Figure 1 identify Th5 as a sandy terrestrial woodland-margin site and Th6 as elevated sandy dryland along the eastern Thomsons Lake transect. Neither site was seasonally inundated. The two sites represent different positions along one lakeshore. Table 4 reports substrate-induced respiration in the elevated Th6 soil. The investigators compared matched control and selectively inhibited portions and expressed their estimates per gram of soil per hour. Three field positions at each site supplied the separate sampling series. The table gives no arm-specific standard error. The separate intact-core experiment used two cores per site. Figure 5 and Results. At 21 °C, adding litter leachate after 30 days increased CO₂ efflux relative to the immediately preceding drier state, including at Th5 and Th6 (reported P &lt; 0.05). Following the leachate with water increased efflux further at both upland sites. This repeated core comparison combines rewetting and dissolved litter constituents. Figure 4 and Discussion. Following the leachate and rainwater treatments, raising the temperature from 21 to 31 °C was accompanied by 1.5-fold and 2.5-fold higher CO₂ efflux at Th5 and Th6, respectively. The separate 2.6-fold and 3.3-fold values compare the warmed cores with their initial day-3 rates. Total core flux includes unpartitioned sources. Table 4, Th6 soil. The authors estimated bacterial respiration as the difference between a control aliquot and a selectively inhibited aliquot. The reported bacterial component was 14 µg CO₂ g⁻¹ h⁻¹ against 27 µg CO₂ g⁻¹ h⁻¹ total in this substrate-induced assay. The paper reports rounded values and provides no standard error in the table. The bacterial inhibitor therefore lowered measured respiration relative to the uninhibited, substrate-amended aliquot. Table 4 gives an estimated fungal component of 14 µg CO₂ g⁻¹ h⁻¹ in Th6 soil. The rounded fungal-to-bacterial ratio was 1.0, the reported residual was zero and the additivity ratio was 1.02. These are operational respiratory estimates in soil. The separate ratios of 2.9 and 3.2 apply to leaf litter. The fungal-inhibitor contrast is a measured decrease from the uninhibited soil assay, subject to inhibitor specificity.

## Findings

### F1: The upland soil graphs omit microbial activity measured directly in the environmental soil

minor / open / confirmed; issue key: thomsons-lake-upland-soil-respiratory-activity.

The chamber oxygen-decline measurement includes abiotic demand. Qiu et al. separately measured substrate-induced respiration in dryland soil and estimated bacterial and fungal contributions.

## Recommended Actions And Acceptance Checks

### ACT1

Add matched soil respiratory assays and net flux responses from never-inundated upland positions.

- Preserve the previous five native graphs and GOLD attestation.
- Retain the exact soil positions, core-level repeated sequence and distinct fold-change denominators.
- Distinguish net core flux from inhibitor-estimated bacterial and fungal activity in the separate soil assay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.16ef0500e1; Native upland soils of lakeshore landscapes. | supports | Qiu et al. distinguish woodland at the margin of the terrestrial catchment (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western Australia. Table 1 describes both sites as never inundated. The lakebed and periodically flooded fringe were different sampling sites. This case is independent of the native GOLD source. |
| E2 | DOI:10.1007/s11273-003-3054-y; Qiu et al., Tables 1–4, Figures 1 and 3–5, Results and Discussion. | supports | In two never-inundated upland soils along a Thomsons Lake transect, carbon dioxide efflux rose after litter leachate was added to partly dried cores and again after rainwater addition and warming. A separate assay on dryland soil estimated contributions to respiration from the bacterial and fungal communities. |
| E3 | DOI:10.1007/s11273-003-3054-y; Author table and prose contrast readback, pp. 46–52. | supports | Table 4, Th6 soil. The authors estimated bacterial respiration as the difference between a control aliquot and a selectively inhibited aliquot. The reported bacterial component was 14 µg CO₂ g⁻¹ h⁻¹ against 27 µg CO₂ g⁻¹ h⁻¹ total in this substrate-induced assay. The paper reports rounded values and provides no standard error in the table. The bacterial inhibitor therefore lowered measured respiration relative to the uninhibited, substrate-amended aliquot. Table 4 gives an estimated fungal component of 14 µg CO₂ g⁻¹ h⁻¹ in Th6 soil. The rounded fungal-to-bacterial ratio was 1.0, the reported residual was zero and the additivity ratio was 1.02. These are operational respiratory estimates in soil. The separate ratios of 2.9 and 3.2 apply to leaf litter. The fungal-inhibitor contrast is a measured decrease from the uninhibited soil assay, subject to inhibitor specificity. |
| E4 | reviews/structured/20261218T114105Z-lake-erie-upland-forest-soil-drying-curves/review.yaml; Lake Erie upland forest-soil retention review. | supports | The previous study measured a physical drying curve, and the present study measured soil respiratory activity at a different lake. |

## Limits And Additional Notes

- Litter leachate changed moisture and supplied dissolved constituents together. Subsequent rainwater and warming followed a common sequence without parallel dry controls. Net core gas flux did not isolate bacterial versus fungal respiration. The separate substrate-induced soil assay estimates group contributions through selective inhibition, for which the authors acknowledge imperfect specificity.
- Three field chambers per location and two intact 10-cm cores per location in the laboratory, with successive measurements on the same cores. A separate soil assay compared aliquots from Th6. Its published table gives no treatment-specific uncertainty. Each position was represented by one location along a single lake transect.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T025421Z-thomsons-lake-upland-soil-respiratory-activity
kind: record
repository: CultureBotAI/HabitatMech
title: Litter leachate, warming and respiratory activity of upland soil at Thomsons
  Lake
started_at: '2026-12-19T02:50:56.838650Z'
finished_at: '2026-12-19T02:54:21.685402Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the soil positions, sequential
    laboratory contrast denominators and rounded Table 4 estimates against the published
    original.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two never-inundated upland soils along a Thomsons Lake transect, carbon
  dioxide efflux rose after litter leachate was added to partly dried cores and again
  after rainwater addition and warming. A separate assay on dryland soil estimated
  contributions to respiration from the bacterial and fungal communities.
source:
  git_revision: cd2d3565ea294a64e51aaabea1f5ea9639cc174d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: b4fc7d71333bebf45c78c3ed3fbc5be5c08c8b7d68fb8e2a3c0d2dbecb00c6af
    role: target
  - path: reviews/structured/20261218T114105Z-lake-erie-upland-forest-soil-drying-curves/review.yaml
    sha256: 64e22736cbb7441f19d333d190e1491887f9fdcc63c90d8653cfed4fd1b34d68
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
  description: Qiu et al. distinguish woodland at the margin of the terrestrial catchment
    (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western
    Australia. Table 1 describes both sites as never inundated. The lakebed and periodically
    flooded fringe were different sampling sites. This case is independent of the
    native GOLD source. Litter leachate changed moisture and supplied dissolved constituents
    together. Subsequent rainwater and warming followed a common sequence without
    parallel dry controls. Net core gas flux did not isolate bacterial versus fungal
    respiration. The separate substrate-induced soil assay estimates group contributions
    through selective inhibition, for which the authors acknowledge imperfect specificity.
  selection: Qiu et al. distinguish woodland at the margin of the terrestrial catchment
    (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western
    Australia. Table 1 describes both sites as never inundated. The lakebed and periodically
    flooded fringe were different sampling sites. This case is independent of the
    native GOLD source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.16ef0500e1
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.16ef0500e1
  locator: Native upland soils of lakeshore landscapes.
  summary: Qiu et al. distinguish woodland at the margin of the terrestrial catchment
    (Th5) from elevated dryland (Th6) on the eastern side of Thomsons Lake, Western
    Australia. Table 1 describes both sites as never inundated. The lakebed and periodically
    flooded fringe were different sampling sites. This case is independent of the
    native GOLD source.
  snapshot_sha256: b4fc7d71333bebf45c78c3ed3fbc5be5c08c8b7d68fb8e2a3c0d2dbecb00c6af
  accessed_at: '2026-12-19T02:54:21.685402Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s11273-003-3054-y
  locator: Qiu et al., Tables 1–4, Figures 1 and 3–5, Results and Discussion.
  summary: In two never-inundated upland soils along a Thomsons Lake transect, carbon
    dioxide efflux rose after litter leachate was added to partly dried cores and
    again after rainwater addition and warming. A separate assay on dryland soil estimated
    contributions to respiration from the bacterial and fungal communities.
  snapshot_sha256: 2aa3facd221dac3b6359ba12728566741d517a1a3fc1d836d2f1d80654804502
  accessed_at: '2026-12-19T02:54:21.685402Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s11273-003-3054-y
  locator: Author table and prose contrast readback, pp. 46–52.
  summary: Table 4, Th6 soil. The authors estimated bacterial respiration as the difference
    between a control aliquot and a selectively inhibited aliquot. The reported bacterial
    component was 14 µg CO₂ g⁻¹ h⁻¹ against 27 µg CO₂ g⁻¹ h⁻¹ total in this substrate-induced
    assay. The paper reports rounded values and provides no standard error in the
    table. The bacterial inhibitor therefore lowered measured respiration relative
    to the uninhibited, substrate-amended aliquot. Table 4 gives an estimated fungal
    component of 14 µg CO₂ g⁻¹ h⁻¹ in Th6 soil. The rounded fungal-to-bacterial ratio
    was 1.0, the reported residual was zero and the additivity ratio was 1.02. These
    are operational respiratory estimates in soil. The separate ratios of 2.9 and
    3.2 apply to leaf litter. The fungal-inhibitor contrast is a measured decrease
    from the uninhibited soil assay, subject to inhibitor specificity.
  snapshot_sha256: f16f43f33cafcbef31f8e184de6b8352bcc809ef9430fdf51777fca7d3ca0bb3
  accessed_at: '2026-12-19T02:54:21.685402Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261218T114105Z-lake-erie-upland-forest-soil-drying-curves/review.yaml
  locator: Lake Erie upland forest-soil retention review.
  summary: The previous study measured a physical drying curve, and the present study
    measured soil respiratory activity at a different lake.
  snapshot_sha256: 64e22736cbb7441f19d333d190e1491887f9fdcc63c90d8653cfed4fd1b34d68
  accessed_at: '2026-12-19T02:54:21.685402Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/thomsons-lake-upland-soil-respiratory-activity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/thomsons-lake-upland-soil-respiratory-activity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-meat-processing-wastewater-note-repair/.temp/thomsons-lake-upland-soil-respiratory-activity/projected.tsv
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
  topic: Litter leachate, warming and respiratory activity of upland soil at Thomsons
    Lake
  outcome: supported
  summary: Table 1 and Figure 1 identify Th5 as a sandy terrestrial woodland-margin
    site and Th6 as elevated sandy dryland along the eastern Thomsons Lake transect.
    Neither site was seasonally inundated. The two sites represent different positions
    along one lakeshore. Table 4 reports substrate-induced respiration in the elevated
    Th6 soil. The investigators compared matched control and selectively inhibited
    portions and expressed their estimates per gram of soil per hour. Three field
    positions at each site supplied the separate sampling series. The table gives
    no arm-specific standard error. The separate intact-core experiment used two cores
    per site. Figure 5 and Results. At 21 °C, adding litter leachate after 30 days
    increased CO₂ efflux relative to the immediately preceding drier state, including
    at Th5 and Th6 (reported P < 0.05). Following the leachate with water increased
    efflux further at both upland sites. This repeated core comparison combines rewetting
    and dissolved litter constituents. Figure 4 and Discussion. Following the leachate
    and rainwater treatments, raising the temperature from 21 to 31 °C was accompanied
    by 1.5-fold and 2.5-fold higher CO₂ efflux at Th5 and Th6, respectively. The separate
    2.6-fold and 3.3-fold values compare the warmed cores with their initial day-3
    rates. Total core flux includes unpartitioned sources. Table 4, Th6 soil. The
    authors estimated bacterial respiration as the difference between a control aliquot
    and a selectively inhibited aliquot. The reported bacterial component was 14 µg
    CO₂ g⁻¹ h⁻¹ against 27 µg CO₂ g⁻¹ h⁻¹ total in this substrate-induced assay. The
    paper reports rounded values and provides no standard error in the table. The
    bacterial inhibitor therefore lowered measured respiration relative to the uninhibited,
    substrate-amended aliquot. Table 4 gives an estimated fungal component of 14 µg
    CO₂ g⁻¹ h⁻¹ in Th6 soil. The rounded fungal-to-bacterial ratio was 1.0, the reported
    residual was zero and the additivity ratio was 1.02. These are operational respiratory
    estimates in soil. The separate ratios of 2.9 and 3.2 apply to leaf litter. The
    fungal-inhibitor contrast is a measured decrease from the uninhibited soil assay,
    subject to inhibitor specificity.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: thomsons-lake-upland-soil-respiratory-activity
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The upland soil graphs omit microbial activity measured directly in the environmental
    soil
  description: The chamber oxygen-decline measurement includes abiotic demand. Qiu
    et al. separately measured substrate-induced respiration in dryland soil and estimated
    bacterial and fungal contributions.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add matched soil respiratory assays and net flux responses from never-inundated
    upland positions.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the previous five native graphs and GOLD attestation.
  - Retain the exact soil positions, core-level repeated sequence and distinct fold-change
    denominators.
  - Distinguish net core flux from inhibitor-estimated bacterial and fungal activity
    in the separate soil assay.
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/upland_zone.yaml
    role: Authoritative study graph
limitations:
- Litter leachate changed moisture and supplied dissolved constituents together. Subsequent
  rainwater and warming followed a common sequence without parallel dry controls.
  Net core gas flux did not isolate bacterial versus fungal respiration. The separate
  substrate-induced soil assay estimates group contributions through selective inhibition,
  for which the authors acknowledge imperfect specificity.
- Three field chambers per location and two intact 10-cm cores per location in the
  laboratory, with successive measurements on the same cores. A separate soil assay
  compared aliquots from Th6. Its published table gives no treatment-specific uncertainty.
  Each position was represented by one location along a single lake transect.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T114105Z-lake-erie-upland-forest-soil-drying-curves
  relationship: The previous upland soil review concerns water retention. The Thomsons
    Lake comparison reports microbial respiratory measurements at different, directly
    identified upland sites.
```
