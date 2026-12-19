# Microbial biomass in the mineral A horizon through a natural drought in East Kalimantan

- Review: 20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:48:21.404588Z
- Finished UTC: 2026-12-19T05:49:35.141534Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In a lowland dipterocarp forest, the A horizon contained less microbial biomass carbon, nitrogen and phosphorus during a 2014 drought than in June. The first post-drought date showed partial recovery of biomass carbon and a return of the nitrogen and phosphorus means to their pre-drought statistical groups.

## Scope And Provenance

One Indonesian dipterocarp forest, the 0–5 cm identified A horizon, and four repeated field dates across one natural drought.

Selection: The prior graphs concern Amazonian soil carbon, Hawaiian active-carbon estimates and Panamanian soil respiration. The East Kalimantan study measured microbial biomass C, N and P in an explicitly named tropical forest A horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 729ea0e458f000ce85e4f18336028ace484ff22d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.160a1f9808 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass in the mineral A horizon through a natural drought in East Kalimantan

evidence: supported. Targets: habitatmech:GOLD.160a1f9808.

Fujii and colleagues followed a naturally occurring drought in the Bukit Soeharto experimental forest, East Kalimantan. Table 1 identifies the surface mineral soil at 0–5 cm as the A horizon. Soil water at 5 cm fell below the study threshold of 0.17 L/L in September 2014. Three pits per plot, spaced 10 m apart, supplied three composite samples per plot and date. The four observation dates were June 25, September 20 and December 30, 2014, and April 30, 2015. The study describes the site as 9 ha with 100 × 100 m plots, without giving an unambiguous number of independent plots in the biomass comparison. Mean microbial biomass C in the A horizon was 283.6±9.1, 166.9±10.9, 214.9±4.2 and 259.5±12.9 mg C/kg soil on the four dates, respectively (SE). The published groups were A, C, B and A. Biomass C was lowest during the September drought and remained below its June group in December. The authors estimated the microbial pool from the fumigation-extraction difference, with triplicate determinations. These repeated field dates span one drought. Mean A-horizon microbial biomass N was 34.4±1.5, 22.1±1.6, 28.2±1.0 and 29.5±0.8 mg N/kg soil on the four dates (SE). September formed a separate group (b); June, December and April shared group a. The September-to-December increase accompanied rewetting at the forest site. The field design does not isolate water availability from other seasonal changes. Mean A-horizon microbial biomass P was 9.2±0.3, 5.6±0.5, 8.0±0.6 and 9.1±0.1 mg P/kg soil (SE). The published groups were A, B, A and A. The authors compared sampling dates by ANOVA, although the Table 2 footnote describes soil texture classes. The 30 cm lysimeter supplied soil solution. Microbial P was assessed in the 0–5 cm mineral A horizon, and neither transfer to trees nor a B-horizon microbial pool was measured.

## Findings

### F1: Prior tropical forest A-horizon graphs lack field microbial biomass measurements

minor / open / confirmed; issue key: kalimantan-tropical-forest-a-horizon-and-microbial-biomass.

In a lowland dipterocarp forest, the A horizon contained less microbial biomass carbon, nitrogen and phosphorus during a 2014 drought than in June. The first post-drought date showed partial recovery of biomass carbon and a return of the nitrogen and phosphorus means to their pre-drought statistical groups.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three microbial biomass-element series and their reported statistical groups.

- Bind all concentrations and their uncertainty to each of four field dates.
- Preserve the different recovery patterns and exact printed groups for carbon, nitrogen and phosphorus.
- Keep the lysimeter at subsoil depth separate from the A-horizon biomass samples.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml; GOLD ecosystem 6019; tropical forest A horizon and four prior graphs | supports | The native record already describes soil carbon, bulk density and potential soil-respiration measurements from other sites. |
| E2 | https://doi.org/10.1007/s10533-024-01137-z; Methods, study plots, soil moisture and soil physicochemical properties; Table 1 A-horizon row; Fig. 1a | supports | Fujii and colleagues followed a naturally occurring drought in the Bukit Soeharto experimental forest, East Kalimantan. Table 1 identifies the surface mineral soil at 0–5 cm as the A horizon. Soil water at 5 cm fell below the study threshold of 0.17 L/L in September 2014. Three pits per plot, spaced 10 m apart, supplied three composite samples per plot and date. The four observation dates were June 25, September 20 and December 30, 2014, and April 30, 2015. The study describes the site as 9 ha with 100 × 100 m plots, without giving an unambiguous number of independent plots in the biomass comparison. |
| E3 | https://doi.org/10.1007/s10533-024-01137-z; Table 2 MBC row and Fig. 1b; Results, Physicochemical properties and microbial biomass in soil | supports | Mean microbial biomass C in the A horizon was 283.6±9.1, 166.9±10.9, 214.9±4.2 and 259.5±12.9 mg C/kg soil on the four dates, respectively (SE). The published groups were A, C, B and A. Biomass C was lowest during the September drought and remained below its June group in December. The authors estimated the microbial pool from the fumigation-extraction difference, with triplicate determinations. These repeated field dates span one drought. |
| E4 | https://doi.org/10.1007/s10533-024-01137-z; Table 2 MBN row, mg N per kg soil; Fig. 1b and Results, Physicochemical properties and microbial biomass in soil | supports | Mean A-horizon microbial biomass N was 34.4±1.5, 22.1±1.6, 28.2±1.0 and 29.5±0.8 mg N/kg soil on the four dates (SE). September formed a separate group (b); June, December and April shared group a. The September-to-December increase accompanied rewetting at the forest site. The field design does not isolate water availability from other seasonal changes. |
| E5 | https://doi.org/10.1007/s10533-024-01137-z; Table 2 MBP row and footnote; Fig. 1a; Methods, Statistical analysis and Soil solution sampling | supports | Mean A-horizon microbial biomass P was 9.2±0.3, 5.6±0.5, 8.0±0.6 and 9.1±0.1 mg P/kg soil (SE). The published groups were A, B, A and A. The authors compared sampling dates by ANOVA, although the Table 2 footnote describes soil texture classes. The 30 cm lysimeter supplied soil solution. Microbial P was assessed in the 0–5 cm mineral A horizon, and neither transfer to trees nor a B-horizon microbial pool was measured. |

## Limits And Additional Notes

- A single natural drought was followed across four visits. The three soil composites per plot and triplicate determinations do not establish a corresponding number of independent plots or drought events.
- The printed Table 2 footnote describes texture classes, but its columns are sampling dates, the Methods describe temporal ANOVA and the Results compare dates. The letter groups are retained as printed.
- Measured soil solution and area-based nutrient-loss estimates use different denominators. Transfer into plants was inferred, and B-horizon microbial biomass was not measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T054935Z-kalimantan-tropical-forest-a-horizon-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial biomass in the mineral A horizon through a natural drought in East
  Kalimantan
started_at: '2026-12-19T05:48:21.404588Z'
finished_at: '2026-12-19T05:49:35.141534Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original Tables 1 and 2, dates and Fig.
    1; the study distinguishes physical field samples, repeated dates and triplicate
    determinations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In a lowland dipterocarp forest, the A horizon contained less microbial biomass
  carbon, nitrogen and phosphorus during a 2014 drought than in June. The first post-drought
  date showed partial recovery of biomass carbon and a return of the nitrogen and
  phosphorus means to their pre-drought statistical groups.
source:
  git_revision: 729ea0e458f000ce85e4f18336028ace484ff22d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 1af4a0fe21dfe752dab0af6c3f587bf8ad416e8d1d6aef4ee599cff0199ab64b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T041548Z-barro-colorado-a-horizon-cumulative-carbon-dioxide/review.yaml
    sha256: 274b02a56002fa5bd69ccb90087f2880fa3403f848f98775600838a7cb7ea240
    role: context
targets:
- target_id: habitatmech:GOLD.160a1f9808
  label: tropical forest soil A horizon
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: One Indonesian dipterocarp forest, the 0–5 cm identified A horizon,
    and four repeated field dates across one natural drought.
  selection: The prior graphs concern Amazonian soil carbon, Hawaiian active-carbon
    estimates and Panamanian soil respiration. The East Kalimantan study measured
    microbial biomass C, N and P in an explicitly named tropical forest A horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.160a1f9808
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  locator: GOLD ecosystem 6019; tropical forest A horizon and four prior graphs
  summary: The native record already describes soil carbon, bulk density and potential
    soil-respiration measurements from other sites.
  snapshot_sha256: 1af4a0fe21dfe752dab0af6c3f587bf8ad416e8d1d6aef4ee599cff0199ab64b
  accessed_at: '2026-12-19T05:49:35.141534Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-024-01137-z
  locator: Methods, study plots, soil moisture and soil physicochemical properties;
    Table 1 A-horizon row; Fig. 1a
  summary: Fujii and colleagues followed a naturally occurring drought in the Bukit
    Soeharto experimental forest, East Kalimantan. Table 1 identifies the surface
    mineral soil at 0–5 cm as the A horizon. Soil water at 5 cm fell below the study
    threshold of 0.17 L/L in September 2014. Three pits per plot, spaced 10 m apart,
    supplied three composite samples per plot and date. The four observation dates
    were June 25, September 20 and December 30, 2014, and April 30, 2015. The study
    describes the site as 9 ha with 100 × 100 m plots, without giving an unambiguous
    number of independent plots in the biomass comparison.
  snapshot_sha256: 1c361f113f51575d2e3ef6b3cc5e3833cf12e971bda50920f6756c65c820727c
  accessed_at: '2026-12-19T05:49:35.141534Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-024-01137-z
  locator: Table 2 MBC row and Fig. 1b; Results, Physicochemical properties and microbial
    biomass in soil
  summary: Mean microbial biomass C in the A horizon was 283.6±9.1, 166.9±10.9, 214.9±4.2
    and 259.5±12.9 mg C/kg soil on the four dates, respectively (SE). The published
    groups were A, C, B and A. Biomass C was lowest during the September drought and
    remained below its June group in December. The authors estimated the microbial
    pool from the fumigation-extraction difference, with triplicate determinations.
    These repeated field dates span one drought.
  snapshot_sha256: 1c361f113f51575d2e3ef6b3cc5e3833cf12e971bda50920f6756c65c820727c
  accessed_at: '2026-12-19T05:49:35.141534Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-024-01137-z
  locator: Table 2 MBN row, mg N per kg soil; Fig. 1b and Results, Physicochemical
    properties and microbial biomass in soil
  summary: Mean A-horizon microbial biomass N was 34.4±1.5, 22.1±1.6, 28.2±1.0 and
    29.5±0.8 mg N/kg soil on the four dates (SE). September formed a separate group
    (b); June, December and April shared group a. The September-to-December increase
    accompanied rewetting at the forest site. The field design does not isolate water
    availability from other seasonal changes.
  snapshot_sha256: 1c361f113f51575d2e3ef6b3cc5e3833cf12e971bda50920f6756c65c820727c
  accessed_at: '2026-12-19T05:49:35.141534Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-024-01137-z
  locator: Table 2 MBP row and footnote; Fig. 1a; Methods, Statistical analysis and
    Soil solution sampling
  summary: Mean A-horizon microbial biomass P was 9.2±0.3, 5.6±0.5, 8.0±0.6 and 9.1±0.1
    mg P/kg soil (SE). The published groups were A, B, A and A. The authors compared
    sampling dates by ANOVA, although the Table 2 footnote describes soil texture
    classes. The 30 cm lysimeter supplied soil solution. Microbial P was assessed
    in the 0–5 cm mineral A horizon, and neither transfer to trees nor a B-horizon
    microbial pool was measured.
  snapshot_sha256: 1c361f113f51575d2e3ef6b3cc5e3833cf12e971bda50920f6756c65c820727c
  accessed_at: '2026-12-19T05:49:35.141534Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kalimantan-tropical-forest-a-horizon-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kalimantan-tropical-forest-a-horizon-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kalimantan-tropical-forest-a-horizon-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass in the mineral A horizon through a natural drought in East
    Kalimantan
  outcome: supported
  summary: Fujii and colleagues followed a naturally occurring drought in the Bukit
    Soeharto experimental forest, East Kalimantan. Table 1 identifies the surface
    mineral soil at 0–5 cm as the A horizon. Soil water at 5 cm fell below the study
    threshold of 0.17 L/L in September 2014. Three pits per plot, spaced 10 m apart,
    supplied three composite samples per plot and date. The four observation dates
    were June 25, September 20 and December 30, 2014, and April 30, 2015. The study
    describes the site as 9 ha with 100 × 100 m plots, without giving an unambiguous
    number of independent plots in the biomass comparison. Mean microbial biomass
    C in the A horizon was 283.6±9.1, 166.9±10.9, 214.9±4.2 and 259.5±12.9 mg C/kg
    soil on the four dates, respectively (SE). The published groups were A, C, B and
    A. Biomass C was lowest during the September drought and remained below its June
    group in December. The authors estimated the microbial pool from the fumigation-extraction
    difference, with triplicate determinations. These repeated field dates span one
    drought. Mean A-horizon microbial biomass N was 34.4±1.5, 22.1±1.6, 28.2±1.0 and
    29.5±0.8 mg N/kg soil on the four dates (SE). September formed a separate group
    (b); June, December and April shared group a. The September-to-December increase
    accompanied rewetting at the forest site. The field design does not isolate water
    availability from other seasonal changes. Mean A-horizon microbial biomass P was
    9.2±0.3, 5.6±0.5, 8.0±0.6 and 9.1±0.1 mg P/kg soil (SE). The published groups
    were A, B, A and A. The authors compared sampling dates by ANOVA, although the
    Table 2 footnote describes soil texture classes. The 30 cm lysimeter supplied
    soil solution. Microbial P was assessed in the 0–5 cm mineral A horizon, and neither
    transfer to trees nor a B-horizon microbial pool was measured.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kalimantan-tropical-forest-a-horizon-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Prior tropical forest A-horizon graphs lack field microbial biomass measurements
  description: In a lowland dipterocarp forest, the A horizon contained less microbial
    biomass carbon, nitrogen and phosphorus during a 2014 drought than in June. The
    first post-drought date showed partial recovery of biomass carbon and a return
    of the nitrogen and phosphorus means to their pre-drought statistical groups.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three microbial biomass-element series and their reported statistical
    groups.
  finding_ids:
  - F1
  acceptance_checks:
  - Bind all concentrations and their uncertainty to each of four field dates.
  - Preserve the different recovery patterns and exact printed groups for carbon,
    nitrogen and phosphorus.
  - Keep the lysimeter at subsoil depth separate from the A-horizon biomass samples.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- A single natural drought was followed across four visits. The three soil composites
  per plot and triplicate determinations do not establish a corresponding number of
  independent plots or drought events.
- The printed Table 2 footnote describes texture classes, but its columns are sampling
  dates, the Methods describe temporal ANOVA and the Results compare dates. The letter
  groups are retained as printed.
- Measured soil solution and area-based nutrient-loss estimates use different denominators.
  Transfer into plants was inferred, and B-horizon microbial biomass was not measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T041548Z-barro-colorado-a-horizon-cumulative-carbon-dioxide
  relationship: follows_up
```
