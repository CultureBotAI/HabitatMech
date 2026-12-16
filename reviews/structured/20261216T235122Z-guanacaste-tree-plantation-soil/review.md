# Field soil water and extractable phosphorus in the Guanacaste plantation experiment

- Review: 20261216T235122Z-guanacaste-tree-plantation-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T23:49:57.954774Z
- Finished UTC: 2026-12-16T23:51:22.397968Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the wet season at 40 cm the authors report that volumetric soil moisture fell by about 13% relative to pretreatment under the exclusion structures and about 4% in the plots without them. At 10 cm the wet-season changes were −15% and −9.43%, respectively, with no statistically detected difference between the two groups. In 2021, extractable phosphorus in the upper 10 cm averaged 2.28, 3.95, 9.50 and 9.73 mg/kg in control, exclusion-only, exclusion-plus-fertilizer and fertilizer-only plots, respectively. These values are arithmetic means of the four plot composites per group in supplemental Table S2.

## Scope And Provenance

At the Horizontes forestry research station in Guanacaste, Costa Rica, Vargas Gutiérrez and colleagues imposed partial throughfall exclusion and repeated complete-fertilizer additions in mixed stands of native tropical dry-forest trees planted in 1991.

Selection: The frozen GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tree plantation. It combines two GOLD ecosystem node IDs and 159 organism assignments. The native decision identifies the soil beneath managed stands; its source assertions do not identify the Horizontes trial plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd196479de0181a3f6df7fce338326b59c259e78.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ef5c9d42f2 | data/habitats/terrestrial/tree_plantation.yaml | generated | tree plantation soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ef5c9d42f2 | The native validation passed. |

## Scientific And Domain Assessments

### Throughfall exclusion and fertilizer effects in planted forest soil

evidence: supported. Targets: habitatmech:GOLD.ef5c9d42f2.

Sixteen plots formed four treatment groups with four plots each: unmanipulated, fertilized, partial throughfall exclusion, and exclusion plus fertilizer. Investigators selected plot locations for their tree composition and separated fertilized plots from other plots by distance or slope position. The exclusion treatment combined partial overhead cover with a trench and root barrier. Two probes at 10 cm and two at 40 cm in each plot recorded volumetric water content every 30 minutes. The study compared weekly summaries from January 2017 through December 2020 with each probe’s median in the May–August 2016 pretreatment period. In 2021, seven to ten cores from the upper 10 cm of each plot were pooled for the extractable-phosphorus assay. Supplemental Fig. S8 reports an omnibus four-group phosphorus test (F = 4.73, P &lt; 0.05). The main text calls this exhibit Fig. S7. The individual Table S2 values permit direct comparison of the treatment groups. Soil texture alone was reported for the 2016 baseline in that table.

## Findings

### F1: Plantation soil lacks a field comparison of water exclusion and mineral nutrient addition

minor / open / confirmed; issue key: guanacaste-tree-plantation-soil.

The prior studies characterize gap creation and geothermal warming in planted stands. At the Horizontes forestry research station in Guanacaste, Costa Rica, Vargas Gutiérrez and colleagues imposed partial throughfall exclusion and repeated complete-fertilizer additions in mixed stands of native tropical dry-forest trees planted in 1991.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Horizontes field soil moisture and phosphorus observations, retaining the sampling depth and experimental controls for each.

- Retain both existing graphs and their histories and keep the GOLD source identity.
- Distinguish the depth-specific soil-water comparison relative to pretreatment from the four-arm post-treatment phosphorus result.
- Retain plot counts, spatial allocation criteria and the nested soil samples.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; Tree plantation soil GOLD path, nodes 7705 and 7706 | supports | The frozen GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tree plantation. It combines two GOLD ecosystem node IDs and 159 organism assignments. The native decision identifies the soil beneath managed stands; its source assertions do not identify the Horizontes trial plots. |
| E2 | reviews/structured/20261216T005029Z-hengill-spruce-plantation-soil/review.yaml; Prior Hengill field study | supports | The previous study concerns geothermal warming and aggregation in soil under planted Sitka spruce. |
| E3 | https://doi.org/10.5194/bg-20-2143-2023; Field Methods §§2.1–2.2 and statistical analysis §2.6 | supports | At the Horizontes forestry research station in Guanacaste, Costa Rica, Vargas Gutiérrez and colleagues imposed partial throughfall exclusion and repeated complete-fertilizer additions in mixed stands of native tropical dry-forest trees planted in 1991. Sixteen plots formed four treatment groups with four plots each: unmanipulated, fertilized, partial throughfall exclusion, and exclusion plus fertilizer. Investigators selected plot locations for their tree composition and separated fertilized plots from other plots by distance or slope position. The exclusion treatment combined partial overhead cover with a trench and root barrier. Two probes at 10 cm and two at 40 cm in each plot recorded volumetric water content every 30 minutes. The study compared weekly summaries from January 2017 through December 2020 with each probe’s median in the May–August 2016 pretreatment period. In 2021, seven to ten cores from the upper 10 cm of each plot were pooled for the extractable-phosphorus assay. |
| E4 | https://doi.org/10.5194/bg-20-2143-2023; Figure 2b and Results §3.1 | supports | In the wet season at 40 cm the authors report that volumetric soil moisture fell by about 13% relative to pretreatment under the exclusion structures and about 4% in the plots without them. At 10 cm the wet-season changes were −15% and −9.43%, respectively, with no statistically detected difference between the two groups. The wet-season 40-cm model reports F = 7.3615, P &lt; 0.05. |
| E5 | https://doi.org/10.5194/bg-20-2143-2023-supplement; Table S2 and Figure S8 | supports | In 2021, extractable phosphorus in the upper 10 cm averaged 2.28, 3.95, 9.50 and 9.73 mg/kg in control, exclusion-only, exclusion-plus-fertilizer and fertilizer-only plots, respectively. These values are arithmetic means of the four plot composites per group in supplemental Table S2. Supplemental Fig. S8 reports an omnibus four-group phosphorus test (F = 4.73, P &lt; 0.05). The main text calls this exhibit Fig. S7. The individual Table S2 values permit direct comparison of the treatment groups. Soil texture alone was reported for the 2016 baseline in that table. |

## Limits And Additional Notes

- Figure 2b marks the exclusion comparison significant only at 40 cm in the wet season (F = 7.3615, P &lt; 0.05). Both dry-season depth comparisons and the 10-cm wet-season comparison were nonsignificant. Repeated probe readings describe each plot through time. The changes are percentages of each probe’s pretreatment median. The fertilizer supplied several macro- and micronutrients, and the soil phosphorus assay was measured after the treatment period. The experiment did not measure a pretreatment phosphorus concentration in these plot samples.
- Supplemental Fig. S8 reports an omnibus four-group phosphorus test (F = 4.73, P &lt; 0.05). The main text calls this exhibit Fig. S7. The individual Table S2 values permit direct comparison of the treatment groups. Soil texture alone was reported for the 2016 baseline in that table.
- The frozen GOLD path is Environmental &gt; Terrestrial &gt; Soil &gt; Tree plantation. It combines two GOLD ecosystem node IDs and 159 organism assignments. The native decision identifies the soil beneath managed stands; its source assertions do not identify the Horizontes trial plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T235122Z-guanacaste-tree-plantation-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil water and extractable phosphorus in the Guanacaste plantation experiment
started_at: '2026-12-16T23:49:57.954774Z'
finished_at: '2026-12-16T23:51:22.397968Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the field plot allocation, the depth-specific moisture
    responses, original supplementary per-plot data and the source record. A second
    reader independently recalculated the four treatment means and checked the soil
    depths and statistics.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the wet season at 40 cm the authors report that volumetric soil moisture
  fell by about 13% relative to pretreatment under the exclusion structures and about
  4% in the plots without them. At 10 cm the wet-season changes were −15% and −9.43%,
  respectively, with no statistically detected difference between the two groups.
  In 2021, extractable phosphorus in the upper 10 cm averaged 2.28, 3.95, 9.50 and
  9.73 mg/kg in control, exclusion-only, exclusion-plus-fertilizer and fertilizer-only
  plots, respectively. These values are arithmetic means of the four plot composites
  per group in supplemental Table S2.
source:
  git_revision: dd196479de0181a3f6df7fce338326b59c259e78
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tree_plantation.yaml
    sha256: 20b04c18faa2330dbcbdceb774be6ade4d19e8ad4b030edd80a8c3dc54ae39bb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T005029Z-hengill-spruce-plantation-soil/review.yaml
    sha256: 610748929b891055ac54ce0d0077def8f9c7e0e44e4b706aa6dbeba584e8b664
    role: context
targets:
- target_id: habitatmech:GOLD.ef5c9d42f2
  label: tree plantation soil
  path: data/habitats/terrestrial/tree_plantation.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
scope:
  description: At the Horizontes forestry research station in Guanacaste, Costa Rica,
    Vargas Gutiérrez and colleagues imposed partial throughfall exclusion and repeated
    complete-fertilizer additions in mixed stands of native tropical dry-forest trees
    planted in 1991.
  selection: The frozen GOLD path is Environmental > Terrestrial > Soil > Tree plantation.
    It combines two GOLD ecosystem node IDs and 159 organism assignments. The native
    decision identifies the soil beneath managed stands; its source assertions do
    not identify the Horizontes trial plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ef5c9d42f2
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Tree plantation soil GOLD path, nodes 7705 and 7706
  summary: The frozen GOLD path is Environmental > Terrestrial > Soil > Tree plantation.
    It combines two GOLD ecosystem node IDs and 159 organism assignments. The native
    decision identifies the soil beneath managed stands; its source assertions do
    not identify the Horizontes trial plots.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-16T23:51:22.397968Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261216T005029Z-hengill-spruce-plantation-soil/review.yaml
  locator: Prior Hengill field study
  summary: The previous study concerns geothermal warming and aggregation in soil
    under planted Sitka spruce.
  snapshot_sha256: 610748929b891055ac54ce0d0077def8f9c7e0e44e4b706aa6dbeba584e8b664
  accessed_at: '2026-12-16T23:51:22.397968Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-2143-2023
  locator: Field Methods §§2.1–2.2 and statistical analysis §2.6
  summary: 'At the Horizontes forestry research station in Guanacaste, Costa Rica,
    Vargas Gutiérrez and colleagues imposed partial throughfall exclusion and repeated
    complete-fertilizer additions in mixed stands of native tropical dry-forest trees
    planted in 1991. Sixteen plots formed four treatment groups with four plots each:
    unmanipulated, fertilized, partial throughfall exclusion, and exclusion plus fertilizer.
    Investigators selected plot locations for their tree composition and separated
    fertilized plots from other plots by distance or slope position. The exclusion
    treatment combined partial overhead cover with a trench and root barrier. Two
    probes at 10 cm and two at 40 cm in each plot recorded volumetric water content
    every 30 minutes. The study compared weekly summaries from January 2017 through
    December 2020 with each probe’s median in the May–August 2016 pretreatment period.
    In 2021, seven to ten cores from the upper 10 cm of each plot were pooled for
    the extractable-phosphorus assay.'
  snapshot_sha256: 2a9893a61da6d7c470faa049f53dd4e4b8ed03d0d74d94948fa2508df8433968
  accessed_at: '2026-12-16T23:51:22.397968Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-2143-2023
  locator: Figure 2b and Results §3.1
  summary: In the wet season at 40 cm the authors report that volumetric soil moisture
    fell by about 13% relative to pretreatment under the exclusion structures and
    about 4% in the plots without them. At 10 cm the wet-season changes were −15%
    and −9.43%, respectively, with no statistically detected difference between the
    two groups. The wet-season 40-cm model reports F = 7.3615, P < 0.05.
  snapshot_sha256: 2a9893a61da6d7c470faa049f53dd4e4b8ed03d0d74d94948fa2508df8433968
  accessed_at: '2026-12-16T23:51:22.397968Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/bg-20-2143-2023-supplement
  locator: Table S2 and Figure S8
  summary: In 2021, extractable phosphorus in the upper 10 cm averaged 2.28, 3.95,
    9.50 and 9.73 mg/kg in control, exclusion-only, exclusion-plus-fertilizer and
    fertilizer-only plots, respectively. These values are arithmetic means of the
    four plot composites per group in supplemental Table S2. Supplemental Fig. S8
    reports an omnibus four-group phosphorus test (F = 4.73, P < 0.05). The main text
    calls this exhibit Fig. S7. The individual Table S2 values permit direct comparison
    of the treatment groups. Soil texture alone was reported for the 2016 baseline
    in that table.
  snapshot_sha256: 0f35c400013e97ce3d362b57fce1cf2949848b44413122882ee4007331745f8b
  accessed_at: '2026-12-16T23:51:22.397968Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tree_plantation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/guanacaste-tree-plantation-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/guanacaste-tree-plantation-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/guanacaste-tree-plantation-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Throughfall exclusion and fertilizer effects in planted forest soil
  outcome: supported
  summary: 'Sixteen plots formed four treatment groups with four plots each: unmanipulated,
    fertilized, partial throughfall exclusion, and exclusion plus fertilizer. Investigators
    selected plot locations for their tree composition and separated fertilized plots
    from other plots by distance or slope position. The exclusion treatment combined
    partial overhead cover with a trench and root barrier. Two probes at 10 cm and
    two at 40 cm in each plot recorded volumetric water content every 30 minutes.
    The study compared weekly summaries from January 2017 through December 2020 with
    each probe’s median in the May–August 2016 pretreatment period. In 2021, seven
    to ten cores from the upper 10 cm of each plot were pooled for the extractable-phosphorus
    assay. Supplemental Fig. S8 reports an omnibus four-group phosphorus test (F =
    4.73, P < 0.05). The main text calls this exhibit Fig. S7. The individual Table
    S2 values permit direct comparison of the treatment groups. Soil texture alone
    was reported for the 2016 baseline in that table.'
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: guanacaste-tree-plantation-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Plantation soil lacks a field comparison of water exclusion and mineral nutrient
    addition
  description: The prior studies characterize gap creation and geothermal warming
    in planted stands. At the Horizontes forestry research station in Guanacaste,
    Costa Rica, Vargas Gutiérrez and colleagues imposed partial throughfall exclusion
    and repeated complete-fertilizer additions in mixed stands of native tropical
    dry-forest trees planted in 1991.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Horizontes field soil moisture and phosphorus observations,
    retaining the sampling depth and experimental controls for each.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain both existing graphs and their histories and keep the GOLD source identity.
  - Distinguish the depth-specific soil-water comparison relative to pretreatment
    from the four-arm post-treatment phosphorus result.
  - Retain plot counts, spatial allocation criteria and the nested soil samples.
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Authoritative study graph
limitations:
- Figure 2b marks the exclusion comparison significant only at 40 cm in the wet season
  (F = 7.3615, P < 0.05). Both dry-season depth comparisons and the 10-cm wet-season
  comparison were nonsignificant. Repeated probe readings describe each plot through
  time. The changes are percentages of each probe’s pretreatment median. The fertilizer
  supplied several macro- and micronutrients, and the soil phosphorus assay was measured
  after the treatment period. The experiment did not measure a pretreatment phosphorus
  concentration in these plot samples.
- Supplemental Fig. S8 reports an omnibus four-group phosphorus test (F = 4.73, P
  < 0.05). The main text calls this exhibit Fig. S7. The individual Table S2 values
  permit direct comparison of the treatment groups. Soil texture alone was reported
  for the 2016 baseline in that table.
- The frozen GOLD path is Environmental > Terrestrial > Soil > Tree plantation. It
  combines two GOLD ecosystem node IDs and 159 organism assignments. The native decision
  identifies the soil beneath managed stands; its source assertions do not identify
  the Horizontes trial plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T005029Z-hengill-spruce-plantation-soil
  relationship: follows_up
```
