# Resolve the organic carbon mass and within-layer fractions in the 2018 Stordalen mineral core

- Review: 20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:05:47.777664Z
- Finished UTC: 2026-12-18T02:11:30.634215Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original graph leaves the concentrations and percentages unresolved and types a measured quantity as a chemical. Its directional predicate can be read as a change in the soil carbon pool.

## Scope And Provenance

One active-layer soil core, Palsa A, collected at Stordalen mire, Sweden, in July 2018. Two mineral layers, 13–17 cm and 17–23 cm, were sampled from that core and analyzed separately. The investigators extracted duplicate dried-soil aliquots per layer and measured total organic carbon on separate subsamples.

Selection: The original chemical extraction is the first of four studies on the frozen GOLD palsa mineral-core owner. The 2019 hillslope series and other studies are distinct.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 54a880eeda0761d335665b6c306a89dba8982f9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |

## Scientific And Domain Assessments

### Measured carbon pool, its within-layer denominator and uncertainty for a single palsa

graph: concern. Targets: habitatmech:GOLD.d732aac660.

Figure 4a and Main text workbook 6 report 27.39 ± 1.61 and 13.58 ± 0.42 mg extracted organic C per g dry soil at 13–17 and 17–23 cm, respectively, after subtracting the citrate blank and the sodium chloride/bicarbonate control. The errors combine the standard deviations of blank, control and uncorrected extraction. Two layers from one core supply the depth comparison. Main text workbooks 6 and 7 give total organic C of 136.11 and 72.71 mg C per g soil at 13–17 and 17–23 cm, respectively. Corrected extracted C divided by the total C of the corresponding layer gives 20.1% and 18.7%. Figure 4a describes the total-C error bars as the range of duplicate combustion analyses. The text reports both percentages but gives the extracted concentration only for the deeper layer. Supplementary Table 1 reports the respective fractions as 20.13% and 18.67%.

## Findings

### F1: The corrected extract needs a measured quantity and an explicit layer-specific denominator

minor / open / confirmed; issue key: stordalen-2018-palsa-mineral-carbon-extraction.

The archived workbooks resolve both depth rows, including the shallower concentration absent from the main Results. The previous graph treated the corrected amount as a chemical and recorded only an increase.

## Recommended Actions And Acceptance Checks

### ACT1

Type the extractable mass as a quantitative response, encode its laboratory recovery, and add the layer-specific share of total organic carbon.

- Check both mineral-depth rows and their workbook unit and uncertainty labels.
- Divide extracted organic carbon by the matching total organic carbon in the same depth row.
- Preserve the three neighboring graphs, the source attestation and all previous history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1038/s41467-020-20102-6; Methods, core splitting, selective extractions and Figure 4a caption | supports | One active-layer soil core, Palsa A, collected at Stordalen mire, Sweden, in July 2018. Two mineral layers, 13–17 cm and 17–23 cm, were sampled from that core and analyzed separately. The investigators extracted duplicate dried-soil aliquots per layer and measured total organic carbon on separate subsamples. |
| E2 | https://doi.org/10.5281/zenodo.4106312; Main text 6, rows 12–13, Palsa A, columns B–D | supports | Figure 4a and Main text workbook 6 report 27.39 ± 1.61 and 13.58 ± 0.42 mg extracted organic C per g dry soil at 13–17 and 17–23 cm, respectively, after subtracting the citrate blank and the sodium chloride/bicarbonate control. The errors combine the standard deviations of blank, control and uncorrected extraction. Two layers from one core supply the depth comparison. |
| E3 | https://doi.org/10.5281/zenodo.4106312; Main text 7, rows 12–13, Palsa A, columns B, E and F | supports | Main text workbooks 6 and 7 give total organic C of 136.11 and 72.71 mg C per g soil at 13–17 and 17–23 cm, respectively. Corrected extracted C divided by the total C of the corresponding layer gives 20.1% and 18.7%. Figure 4a describes the total-C error bars as the range of duplicate combustion analyses. The text reports both percentages but gives the extracted concentration only for the deeper layer. |
| E4 | https://doi.org/10.1038/s41467-020-20102-6; Supplementary Table 1, p. 10, two Palsa A mineral-horizon rows | supports | The two rows report 27.39 ± 1.61 and 13.58 ± 0.42 mg corrected organic C/g soil, equal to 20.13% and 18.67% of layer total organic C. Salt-control carbon was 2.88 ± 0.08 and 1.39 ± 0.10 mg/g. The caption defines the combined extraction standard deviation and the duplicate range for the controls and total organic C. |

## Limits And Additional Notes

- The fractions quantify organic C mobilized under the laboratory extraction conditions. They give no field flux or microbial rate. The microscopy observations that localized iron with organic carbon in the transition zone concerned a different horizon.
- The two intervals are nested within Palsa A. Duplicate analyses give the variability indicated for the laboratory measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction
kind: record
repository: CultureBotAI/HabitatMech
title: Resolve the organic carbon mass and within-layer fractions in the 2018 Stordalen
  mineral core
started_at: '2026-12-18T02:05:47.777664Z'
finished_at: '2026-12-18T02:11:30.634215Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared Figure 4a and the original Methods and Results with
    the archived extraction and combustion data for the same two intervals. An independent
    reader checked each depth and the normalization against the source workbooks.
    I read the mineral-layer rows in the original Supplementary Table 1 and checked
    their printed fractions.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The original graph leaves the concentrations and percentages unresolved and
  types a measured quantity as a chemical. Its directional predicate can be read as
  a change in the soil carbon pool.
source:
  git_revision: 54a880eeda0761d335665b6c306a89dba8982f9b
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil_core.yaml
    sha256: aa9104eaae5b058d7acacc32dd9f5a380f7b575985200f4dfbfc5cbbae33791d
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
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: bee500292f60ed704f1988d2d4746df9a4e044c6db481888f824ced806365dd5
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
  - path: reviews/structured/20261211T013649Z-palsa-mineral-soil-applied-iron-assays/review.yaml
    sha256: 929628b3743eddd3a47ab0805d89de22b96b35b406b54b7c9fc975ea91fa1339
    role: context
  - path: reviews/structured/20261217T231428Z-stordalen-palsa-mineral-core-hillslope-iron-carbon/review.yaml
    sha256: 03f9a739ca88f67d7652f77e369d31b96ba659ec6b05e99bf6010e9f1f95a800
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  label: palsa mineral soil core
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
scope:
  description: One active-layer soil core, Palsa A, collected at Stordalen mire, Sweden,
    in July 2018. Two mineral layers, 13–17 cm and 17–23 cm, were sampled from that
    core and analyzed separately. The investigators extracted duplicate dried-soil
    aliquots per layer and measured total organic carbon on separate subsamples.
  selection: The original chemical extraction is the first of four studies on the
    frozen GOLD palsa mineral-core owner. The 2019 hillslope series and other studies
    are distinct.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Methods, core splitting, selective extractions and Figure 4a caption
  summary: One active-layer soil core, Palsa A, collected at Stordalen mire, Sweden,
    in July 2018. Two mineral layers, 13–17 cm and 17–23 cm, were sampled from that
    core and analyzed separately. The investigators extracted duplicate dried-soil
    aliquots per layer and measured total organic carbon on separate subsamples.
  snapshot_sha256: c25af384eb25afaa733e7900600cf015c03cd676551eaefb3c86a64ad4c2ddee
  accessed_at: '2026-12-18T02:11:30.634215Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.4106312
  locator: Main text 6, rows 12–13, Palsa A, columns B–D
  summary: Figure 4a and Main text workbook 6 report 27.39 ± 1.61 and 13.58 ± 0.42
    mg extracted organic C per g dry soil at 13–17 and 17–23 cm, respectively, after
    subtracting the citrate blank and the sodium chloride/bicarbonate control. The
    errors combine the standard deviations of blank, control and uncorrected extraction.
    Two layers from one core supply the depth comparison.
  snapshot_sha256: 2502587465f3defcf4203f38e8b2f05b0d4c50f95879c5148e5bf5e14cea61a3
  accessed_at: '2026-12-18T02:11:30.634215Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.4106312
  locator: Main text 7, rows 12–13, Palsa A, columns B, E and F
  summary: Main text workbooks 6 and 7 give total organic C of 136.11 and 72.71 mg
    C per g soil at 13–17 and 17–23 cm, respectively. Corrected extracted C divided
    by the total C of the corresponding layer gives 20.1% and 18.7%. Figure 4a describes
    the total-C error bars as the range of duplicate combustion analyses. The text
    reports both percentages but gives the extracted concentration only for the deeper
    layer.
  snapshot_sha256: 9b8677f74efc552f6db9354b6bfac42282b6407dbc8667847172b8800a433c92
  accessed_at: '2026-12-18T02:11:30.634215Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Supplementary Table 1, p. 10, two Palsa A mineral-horizon rows
  summary: The two rows report 27.39 ± 1.61 and 13.58 ± 0.42 mg corrected organic
    C/g soil, equal to 20.13% and 18.67% of layer total organic C. Salt-control carbon
    was 2.88 ± 0.08 and 1.39 ± 0.10 mg/g. The caption defines the combined extraction
    standard deviation and the duplicate range for the controls and total organic
    C.
  snapshot_sha256: 05cbe353b8040dbe873aebdae8bf7d65caeef4fd3fbcc9219f29f05a7e317720
  accessed_at: '2026-12-18T02:11:30.634215Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-2018-palsa-mineral-carbon-extraction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-2018-palsa-mineral-carbon-extraction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-2018-palsa-mineral-carbon-extraction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Measured carbon pool, its within-layer denominator and uncertainty for a
    single palsa
  outcome: concern
  summary: Figure 4a and Main text workbook 6 report 27.39 ± 1.61 and 13.58 ± 0.42
    mg extracted organic C per g dry soil at 13–17 and 17–23 cm, respectively, after
    subtracting the citrate blank and the sodium chloride/bicarbonate control. The
    errors combine the standard deviations of blank, control and uncorrected extraction.
    Two layers from one core supply the depth comparison. Main text workbooks 6 and
    7 give total organic C of 136.11 and 72.71 mg C per g soil at 13–17 and 17–23
    cm, respectively. Corrected extracted C divided by the total C of the corresponding
    layer gives 20.1% and 18.7%. Figure 4a describes the total-C error bars as the
    range of duplicate combustion analyses. The text reports both percentages but
    gives the extracted concentration only for the deeper layer. Supplementary Table
    1 reports the respective fractions as 20.13% and 18.67%.
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: stordalen-2018-palsa-mineral-carbon-extraction
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The corrected extract needs a measured quantity and an explicit layer-specific
    denominator
  description: The archived workbooks resolve both depth rows, including the shallower
    concentration absent from the main Results. The previous graph treated the corrected
    amount as a chemical and recorded only an increase.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Type the extractable mass as a quantitative response, encode its laboratory
    recovery, and add the layer-specific share of total organic carbon.
  finding_ids:
  - F1
  acceptance_checks:
  - Check both mineral-depth rows and their workbook unit and uncertainty labels.
  - Divide extracted organic carbon by the matching total organic carbon in the same
    depth row.
  - Preserve the three neighboring graphs, the source attestation and all previous
    history.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
limitations:
- The fractions quantify organic C mobilized under the laboratory extraction conditions.
  They give no field flux or microbial rate. The microscopy observations that localized
  iron with organic carbon in the transition zone concerned a different horizon.
- The two intervals are nested within Palsa A. Duplicate analyses give the variability
  indicated for the laboratory measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T013649Z-palsa-mineral-soil-applied-iron-assays
  relationship: Revisits the original extraction graph using its archived depth-resolved
    carbon data.
```
