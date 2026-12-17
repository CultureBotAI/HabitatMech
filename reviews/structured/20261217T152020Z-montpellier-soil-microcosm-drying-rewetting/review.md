# Review the Montpellier soil microcosm drying and rewetting study

- Review: 20261217T152020Z-montpellier-soil-microcosm-drying-rewetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:18:52.645103Z
- Finished UTC: 2026-12-17T15:20:20.312112Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil CO₂ flux was lower than the concurrent control at both drought endpoints and higher seven days after each rewetting. The final microbial biomass estimate showed no detected treatment response.

## Scope And Provenance

Assess repeated soil respiration and final microbial biomass in the Montpellier Ecotron.

Selection: The GOLD path Engineered &gt; Artificial ecosystem &gt; Soil microcosm has three ecosystem node IDs (5847–5849), with 868 BioSamples inventoried separately at 5849 and no organism count on the source attestation. Its curated definition denotes the constructed ecosystem.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e7080e54ba10d7d6511717c99f47004a3f4068d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.853ee40b1d | The native validation passed. |

## Scientific And Domain Assessments

### Repeated drying and rewetting altered CO₂ flux in Montpellier forest-soil microcosms

evidence: supported. Targets: habitatmech:GOLD.853ee40b1d.

Gillespie and colleagues constructed 384 soil microcosms at the Montpellier European Ecotron using 0–10 cm topsoil from 64 mature forest plots in Finland, Poland, Romania and Italy. They removed surface litter before collection. Each forest plot supplied soil for six microcosms. Three vials per source plot underwent two cycles of drying and rewetting and three were held at 80% of water-holding capacity. Each of six growth chambers housed one treatment replicate with soil from all 64 plots, giving three physical chambers per regime. The authors rerandomized vial positions within chambers and measured the same microcosms over five stages. The authors compared fluxes with controls measured at each stage. Figure 1 and Table 1 report a treatment-by-stage interaction in a mixed model accounting for chamber and source plot nested in site. At the initial stage the authors detected no treatment difference. The original workbook gave unadjusted arithmetic means of 1.138 and 1.137 µg CO₂–C g⁻¹ dry soil h⁻¹ across 192 control and 190 future drying-treatment readings. In the worksheet, the first drying endpoint averaged 2.280 in controls and 1.081 in dried soil (187 and 190 observed vials). At the second endpoint the means were 1.883 and 0.656 (190 each), in µg CO₂–C g⁻¹ dry soil h⁻¹. The article reports average reductions of 48% and 61% for the corresponding stages. These reported percentages differ from ratios calculated directly from the pooled, unadjusted means. Seven days after the first rewetting, unadjusted control and rewetted means were 2.249 and 3.199 µg CO₂–C g⁻¹ dry soil h⁻¹ (191 and 188 observed vials). Seven days after the second, means were 1.392 and 1.922 (192 and 190). The article reports increases of 24% and 26%, respectively. The first hours following rewetting were unsampled. After cycle two, the authors estimated microbial biomass from substrate-induced respiration. Supplementary Table 4 omits the drying–rewetting term from the selected biomass model. The same table gives P = 0.020 for the drying–rewetting effect on final basal respiration and P = 0.070 for the tree-species-number term in the separate biomass model. The fluxes concern measured rates in forest-soil microcosms. The authors treated their cumulative carbon estimates as approximate because they lacked readings immediately after rewetting. The forest stands supplied the soils and their species mixtures were observational. Treatment replication came from three growth chambers per regime. The record already contains Craibstone nitrogen-pool and Fairbanks willow-root experiments. A later Fairbanks review corrected two measurement types. The principal-branch follow-up recorded its F4 and F18 findings as resolved. The new study concerns a separate drying–rewetting experiment.

## Findings

### F1: The soil microcosm record lacks the Montpellier drying and rewetting soil flux observations

minor / open / confirmed; issue key: montpellier-soil-microcosm-drying-rewetting.

Soil CO₂ flux was lower than the concurrent control at both drought endpoints and higher seven days after each rewetting. The final microbial biomass estimate showed no detected treatment response.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two drought endpoints, delayed rewetting fluxes and final biomass result alongside both earlier experiments.

- Preserve both earlier experiments and their corrected node properties.
- Distinguish the six physical chambers from the 384 vials and 64 source plots.
- Give raw arithmetic means and denominators separately from the paper’s stage-specific percentage contrasts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.853ee40b1d; Engineered soil microcosm identity and two prior studies. | supports | The GOLD path Engineered &gt; Artificial ecosystem &gt; Soil microcosm has three ecosystem node IDs (5847–5849), with 868 BioSamples inventoried separately at 5849 and no organism count on the source attestation. Its curated definition denotes the constructed ecosystem. The record already contains Craibstone nitrogen-pool and Fairbanks willow-root experiments. A later Fairbanks review corrected two measurement types. The principal-branch follow-up recorded its F4 and F18 findings as resolved. The new study concerns a separate drying–rewetting experiment. |
| E2 | https://doi.org/10.1038/s42003-020-1112-0; Methods, study sites and microcosm experiment, Results, Fig. 1 and Table 1. | supports | Gillespie and colleagues constructed 384 soil microcosms at the Montpellier European Ecotron using 0–10 cm topsoil from 64 mature forest plots in Finland, Poland, Romania and Italy. They removed surface litter before collection. Each forest plot supplied soil for six microcosms. Three vials per source plot underwent two cycles of drying and rewetting and three were held at 80% of water-holding capacity. Each of six growth chambers housed one treatment replicate with soil from all 64 plots, giving three physical chambers per regime. The authors rerandomized vial positions within chambers and measured the same microcosms over five stages. The authors compared fluxes with controls measured at each stage. Figure 1 and Table 1 report a treatment-by-stage interaction in a mixed model accounting for chamber and source plot nested in site. At the initial stage the authors detected no treatment difference. The original workbook gave unadjusted arithmetic means of 1.138 and 1.137 µg CO₂–C g⁻¹ dry soil h⁻¹ across 192 control and 190 future drying-treatment readings. |
| E3 | https://doi.org/10.1038/s42003-020-1112-0; Supplementary Data 1, CO2 and N2O fluxes sheet. Supplementary Fig. 4 and Table 4. | supports | In the worksheet, the first drying endpoint averaged 2.280 in controls and 1.081 in dried soil (187 and 190 observed vials). At the second endpoint the means were 1.883 and 0.656 (190 each), in µg CO₂–C g⁻¹ dry soil h⁻¹. The article reports average reductions of 48% and 61% for the corresponding stages. These reported percentages differ from ratios calculated directly from the pooled, unadjusted means. Seven days after the first rewetting, unadjusted control and rewetted means were 2.249 and 3.199 µg CO₂–C g⁻¹ dry soil h⁻¹ (191 and 188 observed vials). Seven days after the second, means were 1.392 and 1.922 (192 and 190). The article reports increases of 24% and 26%, respectively. The first hours following rewetting were unsampled. After cycle two, the authors estimated microbial biomass from substrate-induced respiration. Supplementary Table 4 omits the drying–rewetting term from the selected biomass model. The same table gives P = 0.020 for the drying–rewetting effect on final basal respiration and P = 0.070 for the tree-species-number term in the separate biomass model. |
| E4 | 20261216T052704Z-soil-study-node-semantics; Fairbanks measured-congener node-type correction, F6. | supports | The record already contains Craibstone nitrogen-pool and Fairbanks willow-root experiments. A later Fairbanks review corrected two measurement types. The principal-branch follow-up recorded its F4 and F18 findings as resolved. The new study concerns a separate drying–rewetting experiment. |

## Limits And Additional Notes

- The fluxes concern measured rates in forest-soil microcosms. The authors treated their cumulative carbon estimates as approximate because they lacked readings immediately after rewetting. The forest stands supplied the soils and their species mixtures were observational. Treatment replication came from three growth chambers per regime.
- The primary mixed-model contrasts and unadjusted means use different summaries. Supplementary Table 4 gives no fitted treatment coefficient for microbial biomass.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T152020Z-montpellier-soil-microcosm-drying-rewetting
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Montpellier soil microcosm drying and rewetting study
started_at: '2026-12-17T15:18:52.645103Z'
finished_at: '2026-12-17T15:20:20.312112Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I verified the experiment against the published Methods, Figure
    1, Table 1 and Supplementary Table 4. I read and reduced all 1,920 rows in Supplementary
    Data 1 and compared the unadjusted means with the published contrasts. An independent
    reader reproduced every stage-specific sample count and arithmetic mean from the
    original workbook and confirmed the field-source and chamber replication, sampling
    times and terminal biomass result.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil CO₂ flux was lower than the concurrent control at both drought endpoints
  and higher seven days after each rewetting. The final microbial biomass estimate
  showed no detected treatment response.
source:
  git_revision: 5e7080e54ba10d7d6511717c99f47004a3f4068d
  state: git_commit
  inputs:
  - path: curation/causal_graphs/soil_microcosm.yaml
    sha256: dd32bb56fb57aeb12bbcd548c14cfd770439e53ea602c440eb7701871cc9071a
    role: context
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
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: f6dc480581e2c7fea167c7a5b0ac5363f148068d7e1ca03dd9fb5df4420768ab
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T035301Z-fairbanks-soil-microcosm-willow/review.yaml
    sha256: 9f248601d4ea51813193e649c3b47813c8cdb306256a508cb50c96d2fe76464a
    role: context
  - path: reviews/structured/20261216T052704Z-soil-study-node-semantics/review.yaml
    sha256: 16117cfc003cd3a5797199c86e7bde7a81a5e4cf1e78fc27cc5b0dc364d88285
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.853ee40b1d
  label: soil microcosm
  path: data/habitats/engineered/soil_microcosm.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
scope:
  description: Assess repeated soil respiration and final microbial biomass in the
    Montpellier Ecotron.
  selection: The GOLD path Engineered > Artificial ecosystem > Soil microcosm has
    three ecosystem node IDs (5847–5849), with 868 BioSamples inventoried separately
    at 5849 and no organism count on the source attestation. Its curated definition
    denotes the constructed ecosystem.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.853ee40b1d
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.853ee40b1d
  locator: Engineered soil microcosm identity and two prior studies.
  summary: The GOLD path Engineered > Artificial ecosystem > Soil microcosm has three
    ecosystem node IDs (5847–5849), with 868 BioSamples inventoried separately at
    5849 and no organism count on the source attestation. Its curated definition denotes
    the constructed ecosystem. The record already contains Craibstone nitrogen-pool
    and Fairbanks willow-root experiments. A later Fairbanks review corrected two
    measurement types. The principal-branch follow-up recorded its F4 and F18 findings
    as resolved. The new study concerns a separate drying–rewetting experiment.
  snapshot_sha256: f6dc480581e2c7fea167c7a5b0ac5363f148068d7e1ca03dd9fb5df4420768ab
  accessed_at: '2026-12-17T15:20:20.312112Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s42003-020-1112-0
  locator: Methods, study sites and microcosm experiment, Results, Fig. 1 and Table
    1.
  summary: Gillespie and colleagues constructed 384 soil microcosms at the Montpellier
    European Ecotron using 0–10 cm topsoil from 64 mature forest plots in Finland,
    Poland, Romania and Italy. They removed surface litter before collection. Each
    forest plot supplied soil for six microcosms. Three vials per source plot underwent
    two cycles of drying and rewetting and three were held at 80% of water-holding
    capacity. Each of six growth chambers housed one treatment replicate with soil
    from all 64 plots, giving three physical chambers per regime. The authors rerandomized
    vial positions within chambers and measured the same microcosms over five stages.
    The authors compared fluxes with controls measured at each stage. Figure 1 and
    Table 1 report a treatment-by-stage interaction in a mixed model accounting for
    chamber and source plot nested in site. At the initial stage the authors detected
    no treatment difference. The original workbook gave unadjusted arithmetic means
    of 1.138 and 1.137 µg CO₂–C g⁻¹ dry soil h⁻¹ across 192 control and 190 future
    drying-treatment readings.
  snapshot_sha256: 48e694811659e347d4e27ce9acd3f7854f7c2d2213abb5963625b881e266c2c1
  accessed_at: '2026-12-17T15:20:20.312112Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s42003-020-1112-0
  locator: Supplementary Data 1, CO2 and N2O fluxes sheet. Supplementary Fig. 4 and
    Table 4.
  summary: In the worksheet, the first drying endpoint averaged 2.280 in controls
    and 1.081 in dried soil (187 and 190 observed vials). At the second endpoint the
    means were 1.883 and 0.656 (190 each), in µg CO₂–C g⁻¹ dry soil h⁻¹. The article
    reports average reductions of 48% and 61% for the corresponding stages. These
    reported percentages differ from ratios calculated directly from the pooled, unadjusted
    means. Seven days after the first rewetting, unadjusted control and rewetted means
    were 2.249 and 3.199 µg CO₂–C g⁻¹ dry soil h⁻¹ (191 and 188 observed vials). Seven
    days after the second, means were 1.392 and 1.922 (192 and 190). The article reports
    increases of 24% and 26%, respectively. The first hours following rewetting were
    unsampled. After cycle two, the authors estimated microbial biomass from substrate-induced
    respiration. Supplementary Table 4 omits the drying–rewetting term from the selected
    biomass model. The same table gives P = 0.020 for the drying–rewetting effect
    on final basal respiration and P = 0.070 for the tree-species-number term in the
    separate biomass model.
  snapshot_sha256: 5609ff255992acf83917af4257b51f1a515f9759d29fd2473dea462a68b93521
  accessed_at: '2026-12-17T15:20:20.312112Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T052704Z-soil-study-node-semantics
  locator: Fairbanks measured-congener node-type correction, F6.
  summary: The record already contains Craibstone nitrogen-pool and Fairbanks willow-root
    experiments. A later Fairbanks review corrected two measurement types. The principal-branch
    follow-up recorded its F4 and F18 findings as resolved. The new study concerns
    a separate drying–rewetting experiment.
  snapshot_sha256: 16117cfc003cd3a5797199c86e7bde7a81a5e4cf1e78fc27cc5b0dc364d88285
  accessed_at: '2026-12-17T15:20:20.312112Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil_microcosm.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/montpellier-soil-microcosm-drying-rewetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/montpellier-soil-microcosm-drying-rewetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/montpellier-soil-microcosm-drying-rewetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Repeated drying and rewetting altered CO₂ flux in Montpellier forest-soil
    microcosms
  outcome: supported
  summary: Gillespie and colleagues constructed 384 soil microcosms at the Montpellier
    European Ecotron using 0–10 cm topsoil from 64 mature forest plots in Finland,
    Poland, Romania and Italy. They removed surface litter before collection. Each
    forest plot supplied soil for six microcosms. Three vials per source plot underwent
    two cycles of drying and rewetting and three were held at 80% of water-holding
    capacity. Each of six growth chambers housed one treatment replicate with soil
    from all 64 plots, giving three physical chambers per regime. The authors rerandomized
    vial positions within chambers and measured the same microcosms over five stages.
    The authors compared fluxes with controls measured at each stage. Figure 1 and
    Table 1 report a treatment-by-stage interaction in a mixed model accounting for
    chamber and source plot nested in site. At the initial stage the authors detected
    no treatment difference. The original workbook gave unadjusted arithmetic means
    of 1.138 and 1.137 µg CO₂–C g⁻¹ dry soil h⁻¹ across 192 control and 190 future
    drying-treatment readings. In the worksheet, the first drying endpoint averaged
    2.280 in controls and 1.081 in dried soil (187 and 190 observed vials). At the
    second endpoint the means were 1.883 and 0.656 (190 each), in µg CO₂–C g⁻¹ dry
    soil h⁻¹. The article reports average reductions of 48% and 61% for the corresponding
    stages. These reported percentages differ from ratios calculated directly from
    the pooled, unadjusted means. Seven days after the first rewetting, unadjusted
    control and rewetted means were 2.249 and 3.199 µg CO₂–C g⁻¹ dry soil h⁻¹ (191
    and 188 observed vials). Seven days after the second, means were 1.392 and 1.922
    (192 and 190). The article reports increases of 24% and 26%, respectively. The
    first hours following rewetting were unsampled. After cycle two, the authors estimated
    microbial biomass from substrate-induced respiration. Supplementary Table 4 omits
    the drying–rewetting term from the selected biomass model. The same table gives
    P = 0.020 for the drying–rewetting effect on final basal respiration and P = 0.070
    for the tree-species-number term in the separate biomass model. The fluxes concern
    measured rates in forest-soil microcosms. The authors treated their cumulative
    carbon estimates as approximate because they lacked readings immediately after
    rewetting. The forest stands supplied the soils and their species mixtures were
    observational. Treatment replication came from three growth chambers per regime.
    The record already contains Craibstone nitrogen-pool and Fairbanks willow-root
    experiments. A later Fairbanks review corrected two measurement types. The principal-branch
    follow-up recorded its F4 and F18 findings as resolved. The new study concerns
    a separate drying–rewetting experiment.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: montpellier-soil-microcosm-drying-rewetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The soil microcosm record lacks the Montpellier drying and rewetting soil
    flux observations
  description: Soil CO₂ flux was lower than the concurrent control at both drought
    endpoints and higher seven days after each rewetting. The final microbial biomass
    estimate showed no detected treatment response.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two drought endpoints, delayed rewetting fluxes and final biomass
    result alongside both earlier experiments.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier experiments and their corrected node properties.
  - Distinguish the six physical chambers from the 384 vials and 64 source plots.
  - Give raw arithmetic means and denominators separately from the paper’s stage-specific
    percentage contrasts.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative study graph
limitations:
- The fluxes concern measured rates in forest-soil microcosms. The authors treated
  their cumulative carbon estimates as approximate because they lacked readings immediately
  after rewetting. The forest stands supplied the soils and their species mixtures
  were observational. Treatment replication came from three growth chambers per regime.
- The primary mixed-model contrasts and unadjusted means use different summaries.
  Supplementary Table 4 gives no fitted treatment coefficient for microbial biomass.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T052704Z-soil-study-node-semantics
  relationship: The record already contains Craibstone nitrogen-pool and Fairbanks
    willow-root experiments. A later Fairbanks review corrected two measurement types.
    The principal-branch follow-up recorded its F4 and F18 findings as resolved. The
    new study concerns a separate drying–rewetting experiment.
```
