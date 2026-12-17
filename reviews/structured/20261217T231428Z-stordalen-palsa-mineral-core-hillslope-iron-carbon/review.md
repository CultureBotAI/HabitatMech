# Review Stordalen field-core mineral iron and associated organic carbon

- Review: 20261217T231428Z-stordalen-palsa-mineral-core-hillslope-iron-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:07:57.098197Z
- Finished UTC: 2026-12-17T23:14:28.419377Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In July 2019, the mineral soil of the principal transect had 47.21 mg iron-associated organic C/g at the intact mound and 11.60 at the collapsing front. Two of three further intact-to-front pairs increased. Reactive iron was lower at the front than at the intact mound in all four paired comparisons.

## Scope And Provenance

Field contrasts among mineral horizons beneath palsa peat at Stordalen Mire.

Selection: In July 2019 Patzner and colleagues collected active-layer cores along three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished the mineral horizon beneath the peat and its transition zone by colour and texture. The comparison uses that mineral material from the intact mound (A), downslope (B, where available) and the collapsing front.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8a7e1930f43ffb681a837c394e4da99b7b9226ed.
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

### Reactive iron and associated organic carbon in mineral soil on collapsing Stordalen palsa hillslopes

evidence: supported. Targets: habitatmech:GOLD.d732aac660.

In July 2019 Patzner and colleagues collected active-layer cores along three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished the mineral horizon beneath the peat and its transition zone by colour and texture. The comparison uses that mineral material from the intact mound (A), downslope (B, where available) and the collapsing front. Figure S7 reports ten field cores, including five from transect 3. Figure 3A shows the principal series. Figure S13 assigns its first and second additional comparisons to transect 3 and the third to transect 2. These observations span three field transects. Each reported concentration represents duplicate extractions of the sampled material. The plotted errors combine the analytical standard deviations associated with the extraction and corrections. In the principal A, B and front mineral horizons, reactive iron was 3.76, 4.22 and 3.46 mg Fe/g soil, respectively (combined analytical SD 0.48, 0.09 and 1.40). In the additional three A-to-front pairs the concentrations were 9.74 to 1.82, 4.16 to 3.42 and 3.40 to 1.07 mg Fe/g. The extractable iron pool was corrected for salt-leachable iron. The principal series contained 47.21, 25.08 and 11.60 mg iron-associated organic C/g soil at A, B and the front, respectively. At A and the front, the combined analytical SDs were 14.30 and 8.54 mg C/g. The mineral A and front carbon bars carry different letters in the lower Fig. 3a comparison (Tukey P&lt;0.05). The authors quantified this operational pool from carbon in the iron-dissolving extract after subtraction of the citrate blank and salt-leachable carbon. The additional mineral-horizon A-to-front pairs were 2.48 to 19.20, 29.50 to 20.64 and 11.62 to 13.19 mg associated organic C/g soil in the order of Figure S13a–c. Two pairs increased toward the front. Only the principal series and S13b decreased. The intermediate B sample was present in the principal series and S13a. In the upper part of Figure 3a, the lettered iron bars are the transition-zone samples. In its lower part, different letters mark the two mineral-horizon carbon bars at A and the front (one-way ANOVA with Tukey comparison, P&lt;0.05). The intermediate B carbon bar has no letter. This comparison applies to the illustrated principal series with analytical duplicates. The field positions were sampled along a spatial gradient. These values do not establish the history of an individual core, a carbon loss rate or a microbial cause. Porewater concentrations and surface gas emissions were measured separately.

## Findings

### F1: The principal carbon decrease reverses in two further intact-to-front comparisons, while extractable iron is lower at each paired front

minor / open / confirmed; issue key: stordalen-palsa-mineral-core-hillslope-iron-carbon.

In July 2019, the mineral soil of the principal transect had 47.21 mg iron-associated organic C/g at the intact mound and 11.60 at the collapsing front. Two of three further intact-to-front pairs increased. Reactive iron was lower at the front than at the intact mound in all four paired comparisons.

## Recommended Actions And Acceptance Checks

### ACT1

Record measured mineral-horizon chemistry for all four intact-to-front pairs with their sampling and analytical limits.

- Preserve the three earlier graphs, source note and event history.
- Check field transects and positions, chemical units and individual paired endpoints against both archived workbooks.
- Retain propagated analytical errors and distinguish spatial observations from temporal carbon release.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.d732aac660; Native palsa mineral core definition, single GOLD path and three previous graphs. | supports | In July 2019 Patzner and colleagues collected active-layer cores along three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished the mineral horizon beneath the peat and its transition zone by colour and texture. The comparison uses that mineral material from the intact mound (A), downslope (B, where available) and the collapsing front. |
| E2 | DOI:10.1038/s43247-022-00407-8; Field sampling and Fig. 3; supplement Figs. S1, S7, S13. | supports | Figure S7 reports ten field cores, including five from transect 3. Figure 3A shows the principal series. Figure S13 assigns its first and second additional comparisons to transect 3 and the third to transect 2. These observations span three field transects. Each reported concentration represents duplicate extractions of the sampled material. The plotted errors combine the analytical standard deviations associated with the extraction and corrections. |
| E3 | DOI:10.5281/zenodo.5914518; Main text_5, Reactive Fe_ass OC, mineral rows 7, 13, 19; journal Fig. 3A and caption. | supports | In the principal A, B and front mineral horizons, reactive iron was 3.76, 4.22 and 3.46 mg Fe/g soil, respectively (combined analytical SD 0.48, 0.09 and 1.40). In the additional three A-to-front pairs the concentrations were 9.74 to 1.82, 4.16 to 3.42 and 3.40 to 1.07 mg Fe/g. The extractable iron pool was corrected for salt-leachable iron. The principal series contained 47.21, 25.08 and 11.60 mg iron-associated organic C/g soil at A, B and the front, respectively. At A and the front, the combined analytical SDs were 14.30 and 8.54 mg C/g. The mineral A and front carbon bars carry different letters in the lower Fig. 3a comparison (Tukey P&lt;0.05). The authors quantified this operational pool from carbon in the iron-dissolving extract after subtraction of the citrate blank and salt-leachable carbon. |
| E4 | DOI:10.5281/zenodo.5914518; SI_9, first three sheets, rows identified as mineral horizon; journal Fig. S13a–c. | supports | The additional mineral-horizon A-to-front pairs were 2.48 to 19.20, 29.50 to 20.64 and 11.62 to 13.19 mg associated organic C/g soil in the order of Figure S13a–c. Two pairs increased toward the front. Only the principal series and S13b decreased. The intermediate B sample was present in the principal series and S13a. In the upper part of Figure 3a, the lettered iron bars are the transition-zone samples. In its lower part, different letters mark the two mineral-horizon carbon bars at A and the front (one-way ANOVA with Tukey comparison, P&lt;0.05). The intermediate B carbon bar has no letter. This comparison applies to the illustrated principal series with analytical duplicates. The field positions were sampled along a spatial gradient. These values do not establish the history of an individual core, a carbon loss rate or a microbial cause. Porewater concentrations and surface gas emissions were measured separately. |

## Limits And Additional Notes

- In the upper part of Figure 3a, the lettered iron bars are the transition-zone samples. In its lower part, different letters mark the two mineral-horizon carbon bars at A and the front (one-way ANOVA with Tukey comparison, P&lt;0.05). The intermediate B carbon bar has no letter. This comparison applies to the illustrated principal series with analytical duplicates. The field positions were sampled along a spatial gradient. These values do not establish the history of an individual core, a carbon loss rate or a microbial cause. Porewater concentrations and surface gas emissions were measured separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T231428Z-stordalen-palsa-mineral-core-hillslope-iron-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Review Stordalen field-core mineral iron and associated organic carbon
started_at: '2026-12-17T23:07:57.098197Z'
finished_at: '2026-12-17T23:14:28.419377Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the original field design and supplemental transect
    identities, recomputed all mineral-horizon pairs from the archived chemistry worksheets
    and compared the principal figure with an independent reading.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In July 2019, the mineral soil of the principal transect had 47.21 mg iron-associated
  organic C/g at the intact mound and 11.60 at the collapsing front. Two of three
  further intact-to-front pairs increased. Reactive iron was lower at the front than
  at the intact mound in all four paired comparisons.
source:
  git_revision: 8a7e1930f43ffb681a837c394e4da99b7b9226ed
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil_core.yaml
    sha256: 27b62d459ada8936583ab5f87693f207b0ef32abb3cf79496a4abf0ad8412235
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: c405c643d778b94877cc43ac0c1aa57efaf992ceed3bb9d2a8d4d24172120d19
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T200115Z-wolf-creek-palsa-mineral-core/review.yaml
    sha256: 39f38c97c44f6635907e79a26b0ef83fb7f9c01bbf264e0fa90757423d0ffd58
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
  description: Field contrasts among mineral horizons beneath palsa peat at Stordalen
    Mire.
  selection: In July 2019 Patzner and colleagues collected active-layer cores along
    three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished
    the mineral horizon beneath the peat and its transition zone by colour and texture.
    The comparison uses that mineral material from the intact mound (A), downslope
    (B, where available) and the collapsing front.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.d732aac660
  locator: Native palsa mineral core definition, single GOLD path and three previous
    graphs.
  summary: In July 2019 Patzner and colleagues collected active-layer cores along
    three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished
    the mineral horizon beneath the peat and its transition zone by colour and texture.
    The comparison uses that mineral material from the intact mound (A), downslope
    (B, where available) and the collapsing front.
  snapshot_sha256: c405c643d778b94877cc43ac0c1aa57efaf992ceed3bb9d2a8d4d24172120d19
  accessed_at: '2026-12-17T23:14:28.419377Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s43247-022-00407-8
  locator: Field sampling and Fig. 3; supplement Figs. S1, S7, S13.
  summary: Figure S7 reports ten field cores, including five from transect 3. Figure
    3A shows the principal series. Figure S13 assigns its first and second additional
    comparisons to transect 3 and the third to transect 2. These observations span
    three field transects. Each reported concentration represents duplicate extractions
    of the sampled material. The plotted errors combine the analytical standard deviations
    associated with the extraction and corrections.
  snapshot_sha256: 23680a31d02d8818b3d28134a6db2112a19f6dd6cfdd060d366947857ff04ab1
  accessed_at: '2026-12-17T23:14:28.419377Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.5281/zenodo.5914518
  locator: Main text_5, Reactive Fe_ass OC, mineral rows 7, 13, 19; journal Fig. 3A
    and caption.
  summary: In the principal A, B and front mineral horizons, reactive iron was 3.76,
    4.22 and 3.46 mg Fe/g soil, respectively (combined analytical SD 0.48, 0.09 and
    1.40). In the additional three A-to-front pairs the concentrations were 9.74 to
    1.82, 4.16 to 3.42 and 3.40 to 1.07 mg Fe/g. The extractable iron pool was corrected
    for salt-leachable iron. The principal series contained 47.21, 25.08 and 11.60
    mg iron-associated organic C/g soil at A, B and the front, respectively. At A
    and the front, the combined analytical SDs were 14.30 and 8.54 mg C/g. The mineral
    A and front carbon bars carry different letters in the lower Fig. 3a comparison
    (Tukey P<0.05). The authors quantified this operational pool from carbon in the
    iron-dissolving extract after subtraction of the citrate blank and salt-leachable
    carbon.
  snapshot_sha256: e92bb3cdad2ad2a5521bc3231007cafbf04182b2161db84b4c955304b27b83a7
  accessed_at: '2026-12-17T23:14:28.419377Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5281/zenodo.5914518
  locator: SI_9, first three sheets, rows identified as mineral horizon; journal Fig.
    S13a–c.
  summary: The additional mineral-horizon A-to-front pairs were 2.48 to 19.20, 29.50
    to 20.64 and 11.62 to 13.19 mg associated organic C/g soil in the order of Figure
    S13a–c. Two pairs increased toward the front. Only the principal series and S13b
    decreased. The intermediate B sample was present in the principal series and S13a.
    In the upper part of Figure 3a, the lettered iron bars are the transition-zone
    samples. In its lower part, different letters mark the two mineral-horizon carbon
    bars at A and the front (one-way ANOVA with Tukey comparison, P<0.05). The intermediate
    B carbon bar has no letter. This comparison applies to the illustrated principal
    series with analytical duplicates. The field positions were sampled along a spatial
    gradient. These values do not establish the history of an individual core, a carbon
    loss rate or a microbial cause. Porewater concentrations and surface gas emissions
    were measured separately.
  snapshot_sha256: 63541152b93d8e44dc66e8c5c0504da90b5b2fb4d0eddb75c1c3405b4d24a4a2
  accessed_at: '2026-12-17T23:14:28.419377Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-palsa-mineral-core-hillslope-iron-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-palsa-mineral-core-hillslope-iron-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/stordalen-palsa-mineral-core-hillslope-iron-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Reactive iron and associated organic carbon in mineral soil on collapsing
    Stordalen palsa hillslopes
  outcome: supported
  summary: In July 2019 Patzner and colleagues collected active-layer cores along
    three collapsing palsa hillslopes at Stordalen Mire, Sweden. They distinguished
    the mineral horizon beneath the peat and its transition zone by colour and texture.
    The comparison uses that mineral material from the intact mound (A), downslope
    (B, where available) and the collapsing front. Figure S7 reports ten field cores,
    including five from transect 3. Figure 3A shows the principal series. Figure S13
    assigns its first and second additional comparisons to transect 3 and the third
    to transect 2. These observations span three field transects. Each reported concentration
    represents duplicate extractions of the sampled material. The plotted errors combine
    the analytical standard deviations associated with the extraction and corrections.
    In the principal A, B and front mineral horizons, reactive iron was 3.76, 4.22
    and 3.46 mg Fe/g soil, respectively (combined analytical SD 0.48, 0.09 and 1.40).
    In the additional three A-to-front pairs the concentrations were 9.74 to 1.82,
    4.16 to 3.42 and 3.40 to 1.07 mg Fe/g. The extractable iron pool was corrected
    for salt-leachable iron. The principal series contained 47.21, 25.08 and 11.60
    mg iron-associated organic C/g soil at A, B and the front, respectively. At A
    and the front, the combined analytical SDs were 14.30 and 8.54 mg C/g. The mineral
    A and front carbon bars carry different letters in the lower Fig. 3a comparison
    (Tukey P<0.05). The authors quantified this operational pool from carbon in the
    iron-dissolving extract after subtraction of the citrate blank and salt-leachable
    carbon. The additional mineral-horizon A-to-front pairs were 2.48 to 19.20, 29.50
    to 20.64 and 11.62 to 13.19 mg associated organic C/g soil in the order of Figure
    S13a–c. Two pairs increased toward the front. Only the principal series and S13b
    decreased. The intermediate B sample was present in the principal series and S13a.
    In the upper part of Figure 3a, the lettered iron bars are the transition-zone
    samples. In its lower part, different letters mark the two mineral-horizon carbon
    bars at A and the front (one-way ANOVA with Tukey comparison, P<0.05). The intermediate
    B carbon bar has no letter. This comparison applies to the illustrated principal
    series with analytical duplicates. The field positions were sampled along a spatial
    gradient. These values do not establish the history of an individual core, a carbon
    loss rate or a microbial cause. Porewater concentrations and surface gas emissions
    were measured separately.
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: stordalen-palsa-mineral-core-hillslope-iron-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The principal carbon decrease reverses in two further intact-to-front comparisons,
    while extractable iron is lower at each paired front
  description: In July 2019, the mineral soil of the principal transect had 47.21
    mg iron-associated organic C/g at the intact mound and 11.60 at the collapsing
    front. Two of three further intact-to-front pairs increased. Reactive iron was
    lower at the front than at the intact mound in all four paired comparisons.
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
  description: Record measured mineral-horizon chemistry for all four intact-to-front
    pairs with their sampling and analytical limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the three earlier graphs, source note and event history.
  - Check field transects and positions, chemical units and individual paired endpoints
    against both archived workbooks.
  - Retain propagated analytical errors and distinguish spatial observations from
    temporal carbon release.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
limitations:
- In the upper part of Figure 3a, the lettered iron bars are the transition-zone samples.
  In its lower part, different letters mark the two mineral-horizon carbon bars at
  A and the front (one-way ANOVA with Tukey comparison, P<0.05). The intermediate
  B carbon bar has no letter. This comparison applies to the illustrated principal
  series with analytical duplicates. The field positions were sampled along a spatial
  gradient. These values do not establish the history of an individual core, a carbon
  loss rate or a microbial cause. Porewater concentrations and surface gas emissions
  were measured separately.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T200115Z-wolf-creek-palsa-mineral-core
  relationship: follows_up
```
