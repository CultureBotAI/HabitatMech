# Review the Donghu lakeshore soil temperature and microbial biomass measurements

- Review: 20261217T101758Z-donghu-lakeshore-soil-temperature-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T10:13:32.313311Z
- Finished UTC: 2026-12-17T10:17:58.353030Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Laboratory warming from 10 to 30 °C increased CO₂ release from surface soil collected in the Donghu reed belt. At 30 °C, deeper soil released less CO₂. A separate substrate-induced respiration assay indicated less microbial biomass carbon in deeper soil.

## Scope And Provenance

Assess laboratory decomposition response to temperature in root-removed reed soil and microbial biomass estimates from three field depths.

Selection: The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Lakeshore groups two nodes, 7284 and 7285, with zero direct organism assignments. Its native definition covers soil along a lake shore. Liu et al. identify shore-parallel soil transects in the exposed Donghu wetland during the low-water season. This example selects the soil beneath rooted reeds. The resolved definition also cites independently sampled soil profiles at Erhai Lake (PMID 34525740). The separately classified lakeshore wetland and upland soil owners retain their own identities. The comparison here concerns the rooted shore soil at Donghu.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3d3ed06da2c431263fd2b25d6c5acf273b81171d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |

## Scientific And Domain Assessments

### Temperature response of decomposing soil on the Donghu shoreline of Lake Poyang

evidence: supported. Targets: habitatmech:GOLD.64aa5bc441.

In November 2020, during low water at Donghu in southwestern Lake Poyang, China, Liu and colleagues sampled a reed belt on a transect parallel to the shore. The transect contained eight 1-m² quadrats. Three cores per quadrat were composited by depth. Roots and stones were removed. Investigators measured soil CO₂ release in the laboratory at five temperatures from 10 to 30 °C and a common moisture content of 55% saturation. For reed-zone soil from 0–10 cm, the gray bars in Figure 2 indicate approximately 60 µg g⁻¹ day⁻¹ at 10 °C and 380 µg g⁻¹ day⁻¹ at 30 °C. The reported decomposition rate derives from measured CO₂ exchange per gram of dry soil. The article does not state a conversion to carbon mass in Equation 1. Each panel tests vegetation zone, depth and their interaction at its own temperature. In the 30 °C assay, Figure 2 shows approximately 380, 55 and 30 µg g⁻¹ day⁻¹ from reed soil sampled at 0–10, 10–20 and 20–30 cm, respectively. The overall depth effect across vegetation zones was significant (P &lt; 0.001), with a depth-by-zone interaction (P = 0.004). The figure gives no separate significance test for these three reed-zone values. Using substrate-induced respiration, the authors estimated microbial biomass carbon in the reed-zone soil. Figure 3 shows approximately 1,200, 600 and 440 mg C kg⁻¹ at 0–10, 10–20 and 20–30 cm, respectively. The overall depth and vegetation-zone effects each had P &lt; 0.001. Their interaction had P = 0.058. The plotted bars do not identify SD or SE. The temperature manipulation was performed on processed field soil. Field depths represent observational comparisons within one reed belt. Eight quadrats provide spatial replication and the three cores are subsamples. Soil CO₂ exchange measures potential decomposition under the assay conditions. It does not assign production to individual microbial groups or establish an in situ annual carbon loss. Q₁₀ was fitted separately. The full-study means pool three zones and three depths.

## Findings

### F1: Lakeshore soil lacks measured temperature response of soil decomposition

minor / open / confirmed; issue key: donghu-lakeshore-soil-temperature-respiration.

Laboratory warming from 10 to 30 °C increased CO₂ release from surface soil collected in the Donghu reed belt. At 30 °C, deeper soil released less CO₂. A separate substrate-induced respiration assay indicated less microbial biomass carbon in deeper soil.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Donghu lakeshore soil decomposition and microbial biomass comparison.

- Retain both existing graphs, their evidence and source attestations.
- Use the same reed-zone soil compartment for all numeric comparisons.
- Distinguish the controlled laboratory temperature effect from field depth relationships.
- Assign each test and unit to its original panel.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.64aa5bc441; Native soil definition and GOLD grouping. | supports | The frozen GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Lakeshore groups two nodes, 7284 and 7285, with zero direct organism assignments. Its native definition covers soil along a lake shore. Liu et al. identify shore-parallel soil transects in the exposed Donghu wetland during the low-water season. This example selects the soil beneath rooted reeds. The resolved definition also cites independently sampled soil profiles at Erhai Lake (PMID 34525740). The separately classified lakeshore wetland and upland soil owners retain their own identities. The comparison here concerns the rooted shore soil at Donghu. |
| E2 | https://doi.org/10.18307/2024.0523; Figure 2 and §§1.1–1.3, 2.1. | supports | In November 2020, during low water at Donghu in southwestern Lake Poyang, China, Liu and colleagues sampled a reed belt on a transect parallel to the shore. The transect contained eight 1-m² quadrats. Three cores per quadrat were composited by depth. Roots and stones were removed. Investigators measured soil CO₂ release in the laboratory at five temperatures from 10 to 30 °C and a common moisture content of 55% saturation. For reed-zone soil from 0–10 cm, the gray bars in Figure 2 indicate approximately 60 µg g⁻¹ day⁻¹ at 10 °C and 380 µg g⁻¹ day⁻¹ at 30 °C. The reported decomposition rate derives from measured CO₂ exchange per gram of dry soil. The article does not state a conversion to carbon mass in Equation 1. Each panel tests vegetation zone, depth and their interaction at its own temperature. In the 30 °C assay, Figure 2 shows approximately 380, 55 and 30 µg g⁻¹ day⁻¹ from reed soil sampled at 0–10, 10–20 and 20–30 cm, respectively. The overall depth effect across vegetation zones was significant (P &lt; 0.001), with a depth-by-zone interaction (P = 0.004). The figure gives no separate significance test for these three reed-zone values. |
| E3 | https://doi.org/10.18307/2024.0523; Figure 3 and §§1.4, 2.2. | supports | Using substrate-induced respiration, the authors estimated microbial biomass carbon in the reed-zone soil. Figure 3 shows approximately 1,200, 600 and 440 mg C kg⁻¹ at 0–10, 10–20 and 20–30 cm, respectively. The overall depth and vegetation-zone effects each had P &lt; 0.001. Their interaction had P = 0.058. The plotted bars do not identify SD or SE. |
| E4 | 20261216T100424Z-wisconsin-lakeshore-soil-moisture; Previous Wisconsin record review. | supports | The Wisconsin field study followed soil moisture under lawn and woodland. The earlier Daihai nitrogen experiment measured soil nitrous oxide flux. The Donghu study instead tested temperature-dependent CO₂ release from root-removed shoreline soil and estimated microbial biomass across soil depths. Retain both earlier graphs. |

## Limits And Additional Notes

- The temperature manipulation was performed on processed field soil. Field depths represent observational comparisons within one reed belt. Eight quadrats provide spatial replication and the three cores are subsamples. Soil CO₂ exchange measures potential decomposition under the assay conditions. It does not assign production to individual microbial groups or establish an in situ annual carbon loss. Q₁₀ was fitted separately. The full-study means pool three zones and three depths.
- The Wisconsin field study followed soil moisture under lawn and woodland. The earlier Daihai nitrogen experiment measured soil nitrous oxide flux. The Donghu study instead tested temperature-dependent CO₂ release from root-removed shoreline soil and estimated microbial biomass across soil depths. Retain both earlier graphs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T101758Z-donghu-lakeshore-soil-temperature-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Donghu lakeshore soil temperature and microbial biomass measurements
started_at: '2026-12-17T10:13:32.313311Z'
finished_at: '2026-12-17T10:17:58.353030Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original sampling methods, rate equation, Figure
    2 assay temperatures and Figure 3 biomass estimates against the investigators’
    published Chinese article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Laboratory warming from 10 to 30 °C increased CO₂ release from surface soil
  collected in the Donghu reed belt. At 30 °C, deeper soil released less CO₂. A separate
  substrate-induced respiration assay indicated less microbial biomass carbon in deeper
  soil.
source:
  git_revision: 3d3ed06da2c431263fd2b25d6c5acf273b81171d
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: ba88d7a9d624b21fc64348cc90b64e15a9c915689e5f9f0977dabc02f55f974a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: reviews/structured/20261216T100424Z-wisconsin-lakeshore-soil-moisture/review.yaml
    sha256: ebeca99896aebf3459b53dea041889c6fb1d9cd19fb7a4098d054d71527cd837
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  label: lakeshore soil
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
scope:
  description: Assess laboratory decomposition response to temperature in root-removed
    reed soil and microbial biomass estimates from three field depths.
  selection: The frozen GOLD path Environmental > Terrestrial > Soil > Lakeshore groups
    two nodes, 7284 and 7285, with zero direct organism assignments. Its native definition
    covers soil along a lake shore. Liu et al. identify shore-parallel soil transects
    in the exposed Donghu wetland during the low-water season. This example selects
    the soil beneath rooted reeds. The resolved definition also cites independently
    sampled soil profiles at Erhai Lake (PMID 34525740). The separately classified
    lakeshore wetland and upland soil owners retain their own identities. The comparison
    here concerns the rooted shore soil at Donghu.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.64aa5bc441
  locator: Native soil definition and GOLD grouping.
  summary: The frozen GOLD path Environmental > Terrestrial > Soil > Lakeshore groups
    two nodes, 7284 and 7285, with zero direct organism assignments. Its native definition
    covers soil along a lake shore. Liu et al. identify shore-parallel soil transects
    in the exposed Donghu wetland during the low-water season. This example selects
    the soil beneath rooted reeds. The resolved definition also cites independently
    sampled soil profiles at Erhai Lake (PMID 34525740). The separately classified
    lakeshore wetland and upland soil owners retain their own identities. The comparison
    here concerns the rooted shore soil at Donghu.
  snapshot_sha256: ba88d7a9d624b21fc64348cc90b64e15a9c915689e5f9f0977dabc02f55f974a
  accessed_at: '2026-12-17T10:17:58.353030Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.18307/2024.0523
  locator: Figure 2 and §§1.1–1.3, 2.1.
  summary: In November 2020, during low water at Donghu in southwestern Lake Poyang,
    China, Liu and colleagues sampled a reed belt on a transect parallel to the shore.
    The transect contained eight 1-m² quadrats. Three cores per quadrat were composited
    by depth. Roots and stones were removed. Investigators measured soil CO₂ release
    in the laboratory at five temperatures from 10 to 30 °C and a common moisture
    content of 55% saturation. For reed-zone soil from 0–10 cm, the gray bars in Figure
    2 indicate approximately 60 µg g⁻¹ day⁻¹ at 10 °C and 380 µg g⁻¹ day⁻¹ at 30 °C.
    The reported decomposition rate derives from measured CO₂ exchange per gram of
    dry soil. The article does not state a conversion to carbon mass in Equation 1.
    Each panel tests vegetation zone, depth and their interaction at its own temperature.
    In the 30 °C assay, Figure 2 shows approximately 380, 55 and 30 µg g⁻¹ day⁻¹ from
    reed soil sampled at 0–10, 10–20 and 20–30 cm, respectively. The overall depth
    effect across vegetation zones was significant (P < 0.001), with a depth-by-zone
    interaction (P = 0.004). The figure gives no separate significance test for these
    three reed-zone values.
  snapshot_sha256: 22aa334857fce6203354a6f8754a18bc13ce5eec9fd98aa5692309ed11f419b1
  accessed_at: '2026-12-17T10:17:58.353030Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.18307/2024.0523
  locator: Figure 3 and §§1.4, 2.2.
  summary: Using substrate-induced respiration, the authors estimated microbial biomass
    carbon in the reed-zone soil. Figure 3 shows approximately 1,200, 600 and 440
    mg C kg⁻¹ at 0–10, 10–20 and 20–30 cm, respectively. The overall depth and vegetation-zone
    effects each had P < 0.001. Their interaction had P = 0.058. The plotted bars
    do not identify SD or SE.
  snapshot_sha256: 7207e3c14a9859b565fb28c0d114e8d0d036d63036f81acb5ed609be9fe3a1a8
  accessed_at: '2026-12-17T10:17:58.353030Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T100424Z-wisconsin-lakeshore-soil-moisture
  locator: Previous Wisconsin record review.
  summary: The Wisconsin field study followed soil moisture under lawn and woodland.
    The earlier Daihai nitrogen experiment measured soil nitrous oxide flux. The Donghu
    study instead tested temperature-dependent CO₂ release from root-removed shoreline
    soil and estimated microbial biomass across soil depths. Retain both earlier graphs.
  snapshot_sha256: ebeca99896aebf3459b53dea041889c6fb1d9cd19fb7a4098d054d71527cd837
  accessed_at: '2026-12-17T10:17:58.353030Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lakeshore_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/donghu-lakeshore-soil-temperature-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/donghu-lakeshore-soil-temperature-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/donghu-lakeshore-soil-temperature-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Temperature response of decomposing soil on the Donghu shoreline of Lake
    Poyang
  outcome: supported
  summary: In November 2020, during low water at Donghu in southwestern Lake Poyang,
    China, Liu and colleagues sampled a reed belt on a transect parallel to the shore.
    The transect contained eight 1-m² quadrats. Three cores per quadrat were composited
    by depth. Roots and stones were removed. Investigators measured soil CO₂ release
    in the laboratory at five temperatures from 10 to 30 °C and a common moisture
    content of 55% saturation. For reed-zone soil from 0–10 cm, the gray bars in Figure
    2 indicate approximately 60 µg g⁻¹ day⁻¹ at 10 °C and 380 µg g⁻¹ day⁻¹ at 30 °C.
    The reported decomposition rate derives from measured CO₂ exchange per gram of
    dry soil. The article does not state a conversion to carbon mass in Equation 1.
    Each panel tests vegetation zone, depth and their interaction at its own temperature.
    In the 30 °C assay, Figure 2 shows approximately 380, 55 and 30 µg g⁻¹ day⁻¹ from
    reed soil sampled at 0–10, 10–20 and 20–30 cm, respectively. The overall depth
    effect across vegetation zones was significant (P < 0.001), with a depth-by-zone
    interaction (P = 0.004). The figure gives no separate significance test for these
    three reed-zone values. Using substrate-induced respiration, the authors estimated
    microbial biomass carbon in the reed-zone soil. Figure 3 shows approximately 1,200,
    600 and 440 mg C kg⁻¹ at 0–10, 10–20 and 20–30 cm, respectively. The overall depth
    and vegetation-zone effects each had P < 0.001. Their interaction had P = 0.058.
    The plotted bars do not identify SD or SE. The temperature manipulation was performed
    on processed field soil. Field depths represent observational comparisons within
    one reed belt. Eight quadrats provide spatial replication and the three cores
    are subsamples. Soil CO₂ exchange measures potential decomposition under the assay
    conditions. It does not assign production to individual microbial groups or establish
    an in situ annual carbon loss. Q₁₀ was fitted separately. The full-study means
    pool three zones and three depths.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: donghu-lakeshore-soil-temperature-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Lakeshore soil lacks measured temperature response of soil decomposition
  description: Laboratory warming from 10 to 30 °C increased CO₂ release from surface
    soil collected in the Donghu reed belt. At 30 °C, deeper soil released less CO₂.
    A separate substrate-induced respiration assay indicated less microbial biomass
    carbon in deeper soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Donghu lakeshore soil decomposition and microbial biomass
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both existing graphs, their evidence and source attestations.
  - Use the same reed-zone soil compartment for all numeric comparisons.
  - Distinguish the controlled laboratory temperature effect from field depth relationships.
  - Assign each test and unit to its original panel.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
limitations:
- The temperature manipulation was performed on processed field soil. Field depths
  represent observational comparisons within one reed belt. Eight quadrats provide
  spatial replication and the three cores are subsamples. Soil CO₂ exchange measures
  potential decomposition under the assay conditions. It does not assign production
  to individual microbial groups or establish an in situ annual carbon loss. Q₁₀ was
  fitted separately. The full-study means pool three zones and three depths.
- The Wisconsin field study followed soil moisture under lawn and woodland. The earlier
  Daihai nitrogen experiment measured soil nitrous oxide flux. The Donghu study instead
  tested temperature-dependent CO₂ release from root-removed shoreline soil and estimated
  microbial biomass across soil depths. Retain both earlier graphs.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T100424Z-wisconsin-lakeshore-soil-moisture
  relationship: The Wisconsin field study followed soil moisture under lawn and woodland.
    The earlier Daihai nitrogen experiment measured soil nitrous oxide flux. The Donghu
    study instead tested temperature-dependent CO₂ release from root-removed shoreline
    soil and estimated microbial biomass across soil depths. Retain both earlier graphs.
```
