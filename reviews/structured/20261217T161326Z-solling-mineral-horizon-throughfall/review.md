# Review seasonal respiratory activity of Solling mineral horizons

- Review: 20261217T161326Z-solling-mineral-horizon-throughfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:11:46.201501Z
- Finished UTC: 2026-12-17T16:13:26.973113Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Solling the control Ah soil respired less than soil from the partially deionized throughfall plot in April and more in October in the same standardized assay. The study detected a treatment-by-date interaction in Ah and a sampling-date effect in Bw. It followed one plot per roof condition.

## Scope And Provenance

Evaluate the two field plots and the date-dependent laboratory respiration comparison on separated mineral soil.

Selection: The mineral horizon owner is defined by the predominance of mineral material. GOLD records Environmental &gt; Terrestrial &gt; Soil &gt; Mineral horizon, source node 5588, as a vocabulary row with no counted organism, BioSample or study associations. Kandeler et al. physically separated the mineral Ah and Bw horizons from overlying Oe and Oa in this spruce forest. These two mineral layers supply an independent example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 209b59b6a4a5fc84a4b6b046dc7c8d7f1acbe8c0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03600011 | data/habitats/terrestrial/mineral_horizon.yaml | generated | mineral horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03600011 | The native validation passed. |
| overlay | passed | True | ENVO:03600011 | The native validation passed. |
| strict | passed | True | ENVO:03600011 | The native validation passed. |

## Scientific And Domain Assessments

### Seasonal substrate-induced respiration in mineral horizons below two Solling throughfall roofs

evidence: supported. Targets: ENVO:03600011.

At the Solling plateau in central Germany, Kandeler and colleagues sampled mineral soil below a Norway spruce stand. The Ah horizon occupied 5–12 cm and the underlying Bw began at 12 cm; the study gives no lower boundary for that sample. Late April and late October 2006 sampling covered four subplots under each of two 300 m² roofs. Up to five cores per subplot were combined separately by horizon. In one roofed plot, collected throughfall passed through partial deionization before returning to the soil. The control roof returned untreated throughfall. Treatment began in 1991. The investigators reported reductions in inputs of protons, sulfate, ammonium and nitrate and a higher pH of the treated throughfall. The design had one roof per treatment. Multiple cores, subplots and laboratory duplicates measure variation within these two plots. The Ah-soil substrate-induced respiration means were approximately 0.4 and 1.7 mg CO₂ per 100 g soil per hour for the control and partially deionized throughfall plots in April 2006. In October they were about 2.6 and 1.9, respectively. Figure 1 shows means ± SE for four subplot composites per roof and a treatment-by-date interaction of P = 0.015 in the Ah horizon. The two within-date pairs are descriptive. The units are CO₂ mass per soil mass and time for a laboratory assay of the collected soil. In the Bw horizon, substrate-induced respiration increased between the April and October samples in both plots. Figure 1 identifies a sampling-date effect (P = 0.005) and reports no significant treatment-by-date interaction there. The direction of the control-versus-treated comparison in Bw cannot establish an independent replicated roof effect. April soil pH measured in calcium chloride was 2.94 ± 0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and 4.05 ± 0.05 in Bw (control and treated plots, respectively; Table 1, mean ± SE). The authors found a statistically significant within-horizon pH difference only in the separately sampled organic Oa layer. The numerical mineral-soil pH differences are descriptive. Substrate-induced CO₂ release estimates potential activity under the assay conditions. The control roof returned untreated throughfall and partial deionization changed several inputs together in the other plot. Maintaining the subplot grouping and the season-specific results is essential for interpreting the field comparison.

## Findings

### F1: The mineral-horizon record lacks the Solling throughfall comparison

minor / open / confirmed; issue key: solling-mineral-horizon-throughfall.

At Solling the control Ah soil respired less than soil from the partially deionized throughfall plot in April and more in October in the same standardized assay. The study detected a treatment-by-date interaction in Ah and a sampling-date effect in Bw. It followed one plot per roof condition.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two-roof field comparison and the date-dependent laboratory respiration observations from Ah and Bw, with the descriptive mineral-soil pH values.

- Keep the single roof per condition, multiple changed solutes, field exposure and ex situ assays explicit.
- Report the Ah treatment-by-date interaction, the Bw date effect, and the mineral-horizon pH nulls.
- Preserve both earlier studies, field-area limitations and curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:03600011; Native mineral-horizon definition, source path and existing studies. | supports | The mineral horizon owner is defined by the predominance of mineral material. GOLD records Environmental &gt; Terrestrial &gt; Soil &gt; Mineral horizon, source node 5588, as a vocabulary row with no counted organism, BioSample or study associations. Kandeler et al. physically separated the mineral Ah and Bw horizons from overlying Oe and Oa in this spruce forest. These two mineral layers supply an independent example. |
| E2 | https://doi.org/10.1111/j.1574-6941.2008.00632.x; Site, field manipulation and sampling; Table 1 horizon depths and April chemistry. | supports | At the Solling plateau in central Germany, Kandeler and colleagues sampled mineral soil below a Norway spruce stand. The Ah horizon occupied 5–12 cm and the underlying Bw began at 12 cm; the study gives no lower boundary for that sample. Late April and late October 2006 sampling covered four subplots under each of two 300 m² roofs. Up to five cores per subplot were combined separately by horizon. In one roofed plot, collected throughfall passed through partial deionization before returning to the soil. The control roof returned untreated throughfall. Treatment began in 1991. The investigators reported reductions in inputs of protons, sulfate, ammonium and nitrate and a higher pH of the treated throughfall. The design had one roof per treatment. Multiple cores, subplots and laboratory duplicates measure variation within these two plots. April soil pH measured in calcium chloride was 2.94 ± 0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and 4.05 ± 0.05 in Bw (control and treated plots, respectively; Table 1, mean ± SE). The authors found a statistically significant within-horizon pH difference only in the separately sampled organic Oa layer. The numerical mineral-soil pH differences are descriptive. |
| E3 | https://doi.org/10.1111/j.1574-6941.2008.00632.x; Figure 1 and Table 1; the coauthor reproduces both as Figure 5.1 and Table 5.1 in chapter 5 of her 2012 dissertation. | supports | The Ah-soil substrate-induced respiration means were approximately 0.4 and 1.7 mg CO₂ per 100 g soil per hour for the control and partially deionized throughfall plots in April 2006. In October they were about 2.6 and 1.9, respectively. Figure 1 shows means ± SE for four subplot composites per roof and a treatment-by-date interaction of P = 0.015 in the Ah horizon. The two within-date pairs are descriptive. The units are CO₂ mass per soil mass and time for a laboratory assay of the collected soil. In the Bw horizon, substrate-induced respiration increased between the April and October samples in both plots. Figure 1 identifies a sampling-date effect (P = 0.005) and reports no significant treatment-by-date interaction there. The direction of the control-versus-treated comparison in Bw cannot establish an independent replicated roof effect. April soil pH measured in calcium chloride was 2.94 ± 0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and 4.05 ± 0.05 in Bw (control and treated plots, respectively; Table 1, mean ± SE). The authors found a statistically significant within-horizon pH difference only in the separately sampled organic Oa layer. The numerical mineral-soil pH differences are descriptive. |
| E4 | 20261216T154150Z-hasslov-mineral-horizon-liming; Earlier Hasslöv liming study at this native owner. | supports | The Klosterhede field-area comparison and Hasslöv liming experiment describe distinct sites and exposure histories. Their two graphs and all earlier curation events were checked for preservation. |

## Limits And Additional Notes

- In one roofed plot, collected throughfall passed through partial deionization before returning to the soil. The control roof returned untreated throughfall. Treatment began in 1991. The investigators reported reductions in inputs of protons, sulfate, ammonium and nitrate and a higher pH of the treated throughfall. The design had one roof per treatment. Multiple cores, subplots and laboratory duplicates measure variation within these two plots.
- Substrate-induced CO₂ release estimates potential activity under the assay conditions. The control roof returned untreated throughfall and partial deionization changed several inputs together in the other plot. Maintaining the subplot grouping and the season-specific results is essential for interpreting the field comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T161326Z-solling-mineral-horizon-throughfall
kind: record
repository: CultureBotAI/HabitatMech
title: Review seasonal respiratory activity of Solling mineral horizons
started_at: '2026-12-17T16:11:46.201501Z'
finished_at: '2026-12-17T16:13:26.973113Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the published article’s results and the study reproduced
    in its coauthor’s dissertation, comparing the original Figure 1 and Table 1 with
    the corresponding Figure 5.1 and Table 5.1. I verified the horizon depths, flow
    of water beneath each roof, dates, units and subplot nesting. An independent reader
    checked the figures, interaction, nulls and pH means.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Solling the control Ah soil respired less than soil from the partially
  deionized throughfall plot in April and more in October in the same standardized
  assay. The study detected a treatment-by-date interaction in Ah and a sampling-date
  effect in Bw. It followed one plot per roof condition.
source:
  git_revision: 209b59b6a4a5fc84a4b6b046dc7c8d7f1acbe8c0
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_horizon.yaml
    sha256: e87311f691b3189b455d77e44daf7122f8b6302d62963f04e598e35c2df39177
    role: context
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
  - path: data/habitats/terrestrial/mineral_horizon.yaml
    sha256: 4806fce944371d137eb9c7b0a55c45b044f071a0c8871addf47ff9fe7925fe72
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T154150Z-hasslov-mineral-horizon-liming/review.yaml
    sha256: 874fc4a1eb97eed32480eb26637239c90872d9ec8b7a03a860af1ddd6186980d
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03600011
  label: mineral horizon
  path: data/habitats/terrestrial/mineral_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the two field plots and the date-dependent laboratory respiration
    comparison on separated mineral soil.
  selection: The mineral horizon owner is defined by the predominance of mineral material.
    GOLD records Environmental > Terrestrial > Soil > Mineral horizon, source node
    5588, as a vocabulary row with no counted organism, BioSample or study associations.
    Kandeler et al. physically separated the mineral Ah and Bw horizons from overlying
    Oe and Oa in this spruce forest. These two mineral layers supply an independent
    example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03600011
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:03600011
  locator: Native mineral-horizon definition, source path and existing studies.
  summary: The mineral horizon owner is defined by the predominance of mineral material.
    GOLD records Environmental > Terrestrial > Soil > Mineral horizon, source node
    5588, as a vocabulary row with no counted organism, BioSample or study associations.
    Kandeler et al. physically separated the mineral Ah and Bw horizons from overlying
    Oe and Oa in this spruce forest. These two mineral layers supply an independent
    example.
  snapshot_sha256: 4806fce944371d137eb9c7b0a55c45b044f071a0c8871addf47ff9fe7925fe72
  accessed_at: '2026-12-17T16:13:26.973113Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2008.00632.x
  locator: Site, field manipulation and sampling; Table 1 horizon depths and April
    chemistry.
  summary: At the Solling plateau in central Germany, Kandeler and colleagues sampled
    mineral soil below a Norway spruce stand. The Ah horizon occupied 5–12 cm and
    the underlying Bw began at 12 cm; the study gives no lower boundary for that sample.
    Late April and late October 2006 sampling covered four subplots under each of
    two 300 m² roofs. Up to five cores per subplot were combined separately by horizon.
    In one roofed plot, collected throughfall passed through partial deionization
    before returning to the soil. The control roof returned untreated throughfall.
    Treatment began in 1991. The investigators reported reductions in inputs of protons,
    sulfate, ammonium and nitrate and a higher pH of the treated throughfall. The
    design had one roof per treatment. Multiple cores, subplots and laboratory duplicates
    measure variation within these two plots. April soil pH measured in calcium chloride
    was 2.94 ± 0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and 4.05 ± 0.05 in Bw (control
    and treated plots, respectively; Table 1, mean ± SE). The authors found a statistically
    significant within-horizon pH difference only in the separately sampled organic
    Oa layer. The numerical mineral-soil pH differences are descriptive.
  snapshot_sha256: 69a41f1b5a7f937f0168a28e22287b50ff80a388abf24e107c783c661378e1c8
  accessed_at: '2026-12-17T16:13:26.973113Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2008.00632.x
  locator: Figure 1 and Table 1; the coauthor reproduces both as Figure 5.1 and Table
    5.1 in chapter 5 of her 2012 dissertation.
  summary: The Ah-soil substrate-induced respiration means were approximately 0.4
    and 1.7 mg CO₂ per 100 g soil per hour for the control and partially deionized
    throughfall plots in April 2006. In October they were about 2.6 and 1.9, respectively.
    Figure 1 shows means ± SE for four subplot composites per roof and a treatment-by-date
    interaction of P = 0.015 in the Ah horizon. The two within-date pairs are descriptive.
    The units are CO₂ mass per soil mass and time for a laboratory assay of the collected
    soil. In the Bw horizon, substrate-induced respiration increased between the April
    and October samples in both plots. Figure 1 identifies a sampling-date effect
    (P = 0.005) and reports no significant treatment-by-date interaction there. The
    direction of the control-versus-treated comparison in Bw cannot establish an independent
    replicated roof effect. April soil pH measured in calcium chloride was 2.94 ±
    0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and 4.05 ± 0.05 in Bw (control and
    treated plots, respectively; Table 1, mean ± SE). The authors found a statistically
    significant within-horizon pH difference only in the separately sampled organic
    Oa layer. The numerical mineral-soil pH differences are descriptive.
  snapshot_sha256: 1b19d90f49f02a8f26f43e9490548f1733adc2778b1e31958570b67adbb38d1d
  accessed_at: '2026-12-17T16:13:26.973113Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T154150Z-hasslov-mineral-horizon-liming
  locator: Earlier Hasslöv liming study at this native owner.
  summary: The Klosterhede field-area comparison and Hasslöv liming experiment describe
    distinct sites and exposure histories. Their two graphs and all earlier curation
    events were checked for preservation.
  snapshot_sha256: 874fc4a1eb97eed32480eb26637239c90872d9ec8b7a03a860af1ddd6186980d
  accessed_at: '2026-12-17T16:13:26.973113Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/solling-mineral-horizon-throughfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/solling-mineral-horizon-throughfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/solling-mineral-horizon-throughfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03600011
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Seasonal substrate-induced respiration in mineral horizons below two Solling
    throughfall roofs
  outcome: supported
  summary: At the Solling plateau in central Germany, Kandeler and colleagues sampled
    mineral soil below a Norway spruce stand. The Ah horizon occupied 5–12 cm and
    the underlying Bw began at 12 cm; the study gives no lower boundary for that sample.
    Late April and late October 2006 sampling covered four subplots under each of
    two 300 m² roofs. Up to five cores per subplot were combined separately by horizon.
    In one roofed plot, collected throughfall passed through partial deionization
    before returning to the soil. The control roof returned untreated throughfall.
    Treatment began in 1991. The investigators reported reductions in inputs of protons,
    sulfate, ammonium and nitrate and a higher pH of the treated throughfall. The
    design had one roof per treatment. Multiple cores, subplots and laboratory duplicates
    measure variation within these two plots. The Ah-soil substrate-induced respiration
    means were approximately 0.4 and 1.7 mg CO₂ per 100 g soil per hour for the control
    and partially deionized throughfall plots in April 2006. In October they were
    about 2.6 and 1.9, respectively. Figure 1 shows means ± SE for four subplot composites
    per roof and a treatment-by-date interaction of P = 0.015 in the Ah horizon. The
    two within-date pairs are descriptive. The units are CO₂ mass per soil mass and
    time for a laboratory assay of the collected soil. In the Bw horizon, substrate-induced
    respiration increased between the April and October samples in both plots. Figure
    1 identifies a sampling-date effect (P = 0.005) and reports no significant treatment-by-date
    interaction there. The direction of the control-versus-treated comparison in Bw
    cannot establish an independent replicated roof effect. April soil pH measured
    in calcium chloride was 2.94 ± 0.06 and 3.19 ± 0.04 in Ah and 3.80 ± 0.02 and
    4.05 ± 0.05 in Bw (control and treated plots, respectively; Table 1, mean ± SE).
    The authors found a statistically significant within-horizon pH difference only
    in the separately sampled organic Oa layer. The numerical mineral-soil pH differences
    are descriptive. Substrate-induced CO₂ release estimates potential activity under
    the assay conditions. The control roof returned untreated throughfall and partial
    deionization changed several inputs together in the other plot. Maintaining the
    subplot grouping and the season-specific results is essential for interpreting
    the field comparison.
  target_ids:
  - ENVO:03600011
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: solling-mineral-horizon-throughfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mineral-horizon record lacks the Solling throughfall comparison
  description: At Solling the control Ah soil respired less than soil from the partially
    deionized throughfall plot in April and more in October in the same standardized
    assay. The study detected a treatment-by-date interaction in Ah and a sampling-date
    effect in Bw. It followed one plot per roof condition.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:03600011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two-roof field comparison and the date-dependent laboratory
    respiration observations from Ah and Bw, with the descriptive mineral-soil pH
    values.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the single roof per condition, multiple changed solutes, field exposure and
    ex situ assays explicit.
  - Report the Ah treatment-by-date interaction, the Bw date effect, and the mineral-horizon
    pH nulls.
  - Preserve both earlier studies, field-area limitations and curation history.
  target_ids:
  - ENVO:03600011
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_horizon.yaml
    role: Authoritative study graph
limitations:
- In one roofed plot, collected throughfall passed through partial deionization before
  returning to the soil. The control roof returned untreated throughfall. Treatment
  began in 1991. The investigators reported reductions in inputs of protons, sulfate,
  ammonium and nitrate and a higher pH of the treated throughfall. The design had
  one roof per treatment. Multiple cores, subplots and laboratory duplicates measure
  variation within these two plots.
- Substrate-induced CO₂ release estimates potential activity under the assay conditions.
  The control roof returned untreated throughfall and partial deionization changed
  several inputs together in the other plot. Maintaining the subplot grouping and
  the season-specific results is essential for interpreting the field comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T154150Z-hasslov-mineral-horizon-liming
  relationship: The Klosterhede field-area comparison and Hasslöv liming experiment
    describe distinct sites and exposure histories. Their two graphs and all earlier
    curation events were checked for preservation.
```
