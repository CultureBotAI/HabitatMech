# Measured seasonal soil nitrous oxide emissions in the Kingsthorpe clay-soil irrigation experiment

- Review: 20261216T135418Z-kingsthorpe-clay-wheat-irrigation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:53:04.918892Z
- Finished UTC: 2026-12-16T13:54:18.513498Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

High irrigation produced greater seasonal soil nitrous oxide emission than medium or low irrigation in a 2009 wheat trial on clay-textured agricultural land at Kingsthorpe.

## Scope And Provenance

The randomized field trial compared high, medium and low irrigation at one site in 2009. Irrigation was triggered at 50%, 60% and 85% depletion of plant-available water, respectively. The three treatments received the same fertilizer nitrogen input. There were three replicate plots per irrigation schedule, with one chamber observation series per plot. Wheat was planted June 11 and harvested October 26. The authors estimated N₂O flux from the change in chamber gas concentration, calculated daily averages, and integrated the daily fluxes to obtain the seasonal totals. This is a measured soil–atmosphere exchange expressed as the mass of nitrogen in nitrous oxide per unit land area. It includes background emissions.

Selection: The GOLD path specifies agricultural land on clay-textured soil and carries eleven organism assertions. The wheat plots at Kingsthorpe research station in Queensland, Australia, are an independent example of that ecosystem. Table 1 designates the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as printed). The field evidence does not assign any GOLD organism to the site.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9f684e44fb | data/habitats/terrestrial/agricultural_land__d3a12788.yaml | generated | clay-soil agricultural land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |

## Scientific And Domain Assessments

### A managed irrigation contrast and field-measured soil emissions in clay agricultural land

evidence: supported. Targets: habitatmech:GOLD.9f684e44fb.

High, medium and low irrigation plots emitted 0.75, 0.43 and 0.45 kg N₂O-N per hectare over the wheat season, respectively (Table 4). High irrigation produced the highest measured seasonal flux. The authors report the integration over 137 days. Their Wilcoxon group letters are a, b and b (P &lt; 0.05). The medium and low schedules shared a group. The treatment comparisons come from one research station. Samples taken repeatedly at each chamber are time observations within its plot. The paper describes its irrigation treatments as randomized in blocks and its chamber sampling as three subplots per treatment in a split-plot design. The authors do not specify the observations paired for the Wilcoxon tests. One monitoring sentence prints 2010, while the wheat planting and harvest, Table 3, Table 4, and the later paper on this same field experiment identify 2009. The native graph reports the wheat season without inferring a start date for the integrated series. Chamber data do not distinguish the microbial pathways producing the gas or the fraction derived from fertilizer.

## Findings

### F1: The clay-soil agricultural land record lacks a measured field soil gas response to managed irrigation

minor / open / confirmed; issue key: kingsthorpe-clay-wheat-irrigation.

High irrigation produced greater seasonal soil nitrous oxide emission than medium or low irrigation in a 2009 wheat trial on clay-textured agricultural land at Kingsthorpe. The two earlier cohort reviews include the Qujing agricultural-soil incubation with its inferred textural assignment. Neither has a finding head keyed to this owner. Preserve the laboratory graph, original assessments and native history. The new field trial directly documents soil texture and irrigation scheduling.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of irrigation scheduling and seasonal soil nitrous oxide emissions at Kingsthorpe.

- Preserve the Qujing laboratory graph, previous history, eleven GOLD assertions and all independent findings.
- Check the explicitly classified 76% clay soil and field methods against Table 1; verify the seasonal N₂O-N values and Wilcoxon letters in Table 4.
- Require exact forced canary output, a single new history event, and strictly supported field-study edges.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__d3a12788.yaml; Native agricultural ecosystem and soil type | supports | The GOLD path specifies agricultural land on clay-textured soil and carries eleven organism assertions. The wheat plots at Kingsthorpe research station in Queensland, Australia, are an independent example of that ecosystem. Table 1 designates the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as printed). The field evidence does not assign any GOLD organism to the site. |
| E2 | reviews/structured/20261211T192937Z-agricultural-land-sampled-soil-dcd/review.yaml; Original Qujing laboratory study review | supports | The two earlier cohort reviews include the Qujing agricultural-soil incubation with its inferred textural assignment. Neither has a finding head keyed to this owner. Preserve the laboratory graph, original assessments and native history. The new field trial directly documents soil texture and irrigation scheduling. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Applied Qujing laboratory graph and review lineage | supports | The two earlier cohort reviews include the Qujing agricultural-soil incubation with its inferred textural assignment. Neither has a finding head keyed to this owner. Preserve the laboratory graph, original assessments and native history. The new field trial directly documents soil texture and irrigation scheduling. |
| E4 | GOLD:4230; Frozen path and assertion units | supports | The GOLD path specifies agricultural land on clay-textured soil and carries eleven organism assertions. The wheat plots at Kingsthorpe research station in Queensland, Australia, are an independent example of that ecosystem. Table 1 designates the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as printed). The field evidence does not assign any GOLD organism to the site. |
| E5 | https://doi.org/10.1007/s11104-012-1197-4; Site and experimental design; Table 1, wheat plots | supports | The randomized field trial compared high, medium and low irrigation at one site in 2009. Irrigation was triggered at 50%, 60% and 85% depletion of plant-available water, respectively. The three treatments received the same fertilizer nitrogen input. There were three replicate plots per irrigation schedule, with one chamber observation series per plot. Wheat was planted June 11 and harvested October 26. The GOLD path specifies agricultural land on clay-textured soil and carries eleven organism assertions. The wheat plots at Kingsthorpe research station in Queensland, Australia, are an independent example of that ecosystem. Table 1 designates the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as printed). The field evidence does not assign any GOLD organism to the site. |
| E6 | https://doi.org/10.1007/s11104-012-1197-4; Measurements and calculations; Table 4, high / medium / low irrigation | supports | The authors estimated N₂O flux from the change in chamber gas concentration, calculated daily averages, and integrated the daily fluxes to obtain the seasonal totals. This is a measured soil–atmosphere exchange expressed as the mass of nitrogen in nitrous oxide per unit land area. It includes background emissions. High, medium and low irrigation plots emitted 0.75, 0.43 and 0.45 kg N₂O-N per hectare over the wheat season, respectively (Table 4). High irrigation produced the highest measured seasonal flux. The authors report the integration over 137 days. Their Wilcoxon group letters are a, b and b (P &lt; 0.05). The medium and low schedules shared a group. The treatment comparisons come from one research station. Samples taken repeatedly at each chamber are time observations within its plot. The paper describes its irrigation treatments as randomized in blocks and its chamber sampling as three subplots per treatment in a split-plot design. The authors do not specify the observations paired for the Wilcoxon tests. One monitoring sentence prints 2010, while the wheat planting and harvest, Table 3, Table 4, and the later paper on this same field experiment identify 2009. The native graph reports the wheat season without inferring a start date for the integrated series. Chamber data do not distinguish the microbial pathways producing the gas or the fraction derived from fertilizer. |

## Limits And Additional Notes

- The GOLD path specifies agricultural land on clay-textured soil and carries eleven organism assertions. The wheat plots at Kingsthorpe research station in Queensland, Australia, are an independent example of that ecosystem. Table 1 designates the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as printed). The field evidence does not assign any GOLD organism to the site.
- The treatment comparisons come from one research station. Samples taken repeatedly at each chamber are time observations within its plot. The paper describes its irrigation treatments as randomized in blocks and its chamber sampling as three subplots per treatment in a split-plot design. The authors do not specify the observations paired for the Wilcoxon tests. One monitoring sentence prints 2010, while the wheat planting and harvest, Table 3, Table 4, and the later paper on this same field experiment identify 2009. The native graph reports the wheat season without inferring a start date for the integrated series. Chamber data do not distinguish the microbial pathways producing the gas or the fraction derived from fertilizer.
- The two earlier cohort reviews include the Qujing agricultural-soil incubation with its inferred textural assignment. Neither has a finding head keyed to this owner. Preserve the laboratory graph, original assessments and native history. The new field trial directly documents soil texture and irrigation scheduling.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T135418Z-kingsthorpe-clay-wheat-irrigation
kind: record
repository: CultureBotAI/HabitatMech
title: Measured seasonal soil nitrous oxide emissions in the Kingsthorpe clay-soil
  irrigation experiment
started_at: '2026-12-16T13:53:04.918892Z'
finished_at: '2026-12-16T13:54:18.513498Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the native ecosystem path and Qujing incubation, author
    manuscript from Queensland University of Technology, texture, treatment design,
    sampling hierarchy, unit basis and actual tabulated seasonal results. A second
    reader verified the original soil composition, three irrigation-arm means, test
    reporting and date inconsistency.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: High irrigation produced greater seasonal soil nitrous oxide emission than
  medium or low irrigation in a 2009 wheat trial on clay-textured agricultural land
  at Kingsthorpe.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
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
  - path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
    sha256: 2068c94789588fbcdd11708c5d025986ffb934aedcd3b17078a6182676a3f0e9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261211T192937Z-agricultural-land-sampled-soil-dcd/review.yaml
    sha256: 9e10069f64436bd0ca7ad374e1aced4de51fd99fb132990579731ff845049f18
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.9f684e44fb
  label: clay-soil agricultural land
  path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
scope:
  description: The randomized field trial compared high, medium and low irrigation
    at one site in 2009. Irrigation was triggered at 50%, 60% and 85% depletion of
    plant-available water, respectively. The three treatments received the same fertilizer
    nitrogen input. There were three replicate plots per irrigation schedule, with
    one chamber observation series per plot. Wheat was planted June 11 and harvested
    October 26. The authors estimated N₂O flux from the change in chamber gas concentration,
    calculated daily averages, and integrated the daily fluxes to obtain the seasonal
    totals. This is a measured soil–atmosphere exchange expressed as the mass of nitrogen
    in nitrous oxide per unit land area. It includes background emissions.
  selection: The GOLD path specifies agricultural land on clay-textured soil and carries
    eleven organism assertions. The wheat plots at Kingsthorpe research station in
    Queensland, Australia, are an independent example of that ecosystem. Table 1 designates
    the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand
    as printed). The field evidence does not assign any GOLD organism to the site.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9f684e44fb
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  locator: Native agricultural ecosystem and soil type
  summary: The GOLD path specifies agricultural land on clay-textured soil and carries
    eleven organism assertions. The wheat plots at Kingsthorpe research station in
    Queensland, Australia, are an independent example of that ecosystem. Table 1 designates
    the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand
    as printed). The field evidence does not assign any GOLD organism to the site.
  snapshot_sha256: 2068c94789588fbcdd11708c5d025986ffb934aedcd3b17078a6182676a3f0e9
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261211T192937Z-agricultural-land-sampled-soil-dcd/review.yaml
  locator: Original Qujing laboratory study review
  summary: The two earlier cohort reviews include the Qujing agricultural-soil incubation
    with its inferred textural assignment. Neither has a finding head keyed to this
    owner. Preserve the laboratory graph, original assessments and native history.
    The new field trial directly documents soil texture and irrigation scheduling.
  snapshot_sha256: 9e10069f64436bd0ca7ad374e1aced4de51fd99fb132990579731ff845049f18
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Applied Qujing laboratory graph and review lineage
  summary: The two earlier cohort reviews include the Qujing agricultural-soil incubation
    with its inferred textural assignment. Neither has a finding head keyed to this
    owner. Preserve the laboratory graph, original assessments and native history.
    The new field trial directly documents soil texture and irrigation scheduling.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
- evidence_id: E4
  kind: database
  reference: GOLD:4230
  locator: Frozen path and assertion units
  summary: The GOLD path specifies agricultural land on clay-textured soil and carries
    eleven organism assertions. The wheat plots at Kingsthorpe research station in
    Queensland, Australia, are an independent example of that ecosystem. Table 1 designates
    the experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand
    as printed). The field evidence does not assign any GOLD organism to the site.
  snapshot_sha256: 5fb756f569b67d0a981ed4df3e3dc67d8e2964a2e76b299af2cb861abe82bfe9
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-012-1197-4
  locator: Site and experimental design; Table 1, wheat plots
  summary: The randomized field trial compared high, medium and low irrigation at
    one site in 2009. Irrigation was triggered at 50%, 60% and 85% depletion of plant-available
    water, respectively. The three treatments received the same fertilizer nitrogen
    input. There were three replicate plots per irrigation schedule, with one chamber
    observation series per plot. Wheat was planted June 11 and harvested October 26.
    The GOLD path specifies agricultural land on clay-textured soil and carries eleven
    organism assertions. The wheat plots at Kingsthorpe research station in Queensland,
    Australia, are an independent example of that ecosystem. Table 1 designates the
    experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand
    as printed). The field evidence does not assign any GOLD organism to the site.
  snapshot_sha256: e0dee0e1c2707bdd4a65cb9d69c55decbc1300ec98d0a5ea839a4335d1e2aa8c
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s11104-012-1197-4
  locator: Measurements and calculations; Table 4, high / medium / low irrigation
  summary: The authors estimated N₂O flux from the change in chamber gas concentration,
    calculated daily averages, and integrated the daily fluxes to obtain the seasonal
    totals. This is a measured soil–atmosphere exchange expressed as the mass of nitrogen
    in nitrous oxide per unit land area. It includes background emissions. High, medium
    and low irrigation plots emitted 0.75, 0.43 and 0.45 kg N₂O-N per hectare over
    the wheat season, respectively (Table 4). High irrigation produced the highest
    measured seasonal flux. The authors report the integration over 137 days. Their
    Wilcoxon group letters are a, b and b (P < 0.05). The medium and low schedules
    shared a group. The treatment comparisons come from one research station. Samples
    taken repeatedly at each chamber are time observations within its plot. The paper
    describes its irrigation treatments as randomized in blocks and its chamber sampling
    as three subplots per treatment in a split-plot design. The authors do not specify
    the observations paired for the Wilcoxon tests. One monitoring sentence prints
    2010, while the wheat planting and harvest, Table 3, Table 4, and the later paper
    on this same field experiment identify 2009. The native graph reports the wheat
    season without inferring a start date for the integrated series. Chamber data
    do not distinguish the microbial pathways producing the gas or the fraction derived
    from fertilizer.
  snapshot_sha256: e0dee0e1c2707bdd4a65cb9d69c55decbc1300ec98d0a5ea839a4335d1e2aa8c
  accessed_at: '2026-12-16T13:54:18.513498Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kingsthorpe-clay-wheat-irrigation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kingsthorpe-clay-wheat-irrigation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kingsthorpe-clay-wheat-irrigation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: A managed irrigation contrast and field-measured soil emissions in clay agricultural
    land
  outcome: supported
  summary: High, medium and low irrigation plots emitted 0.75, 0.43 and 0.45 kg N₂O-N
    per hectare over the wheat season, respectively (Table 4). High irrigation produced
    the highest measured seasonal flux. The authors report the integration over 137
    days. Their Wilcoxon group letters are a, b and b (P < 0.05). The medium and low
    schedules shared a group. The treatment comparisons come from one research station.
    Samples taken repeatedly at each chamber are time observations within its plot.
    The paper describes its irrigation treatments as randomized in blocks and its
    chamber sampling as three subplots per treatment in a split-plot design. The authors
    do not specify the observations paired for the Wilcoxon tests. One monitoring
    sentence prints 2010, while the wheat planting and harvest, Table 3, Table 4,
    and the later paper on this same field experiment identify 2009. The native graph
    reports the wheat season without inferring a start date for the integrated series.
    Chamber data do not distinguish the microbial pathways producing the gas or the
    fraction derived from fertilizer.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: kingsthorpe-clay-wheat-irrigation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The clay-soil agricultural land record lacks a measured field soil gas response
    to managed irrigation
  description: High irrigation produced greater seasonal soil nitrous oxide emission
    than medium or low irrigation in a 2009 wheat trial on clay-textured agricultural
    land at Kingsthorpe. The two earlier cohort reviews include the Qujing agricultural-soil
    incubation with its inferred textural assignment. Neither has a finding head keyed
    to this owner. Preserve the laboratory graph, original assessments and native
    history. The new field trial directly documents soil texture and irrigation scheduling.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison of irrigation scheduling and seasonal soil
    nitrous oxide emissions at Kingsthorpe.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Qujing laboratory graph, previous history, eleven GOLD assertions
    and all independent findings.
  - Check the explicitly classified 76% clay soil and field methods against Table
    1; verify the seasonal N₂O-N values and Wilcoxon letters in Table 4.
  - Require exact forced canary output, a single new history event, and strictly supported
    field-study edges.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
limitations:
- The GOLD path specifies agricultural land on clay-textured soil and carries eleven
  organism assertions. The wheat plots at Kingsthorpe research station in Queensland,
  Australia, are an independent example of that ecosystem. Table 1 designates the
  experimental soil in all three arms USDA clay (76% clay, 16% silt and 7% sand as
  printed). The field evidence does not assign any GOLD organism to the site.
- The treatment comparisons come from one research station. Samples taken repeatedly
  at each chamber are time observations within its plot. The paper describes its irrigation
  treatments as randomized in blocks and its chamber sampling as three subplots per
  treatment in a split-plot design. The authors do not specify the observations paired
  for the Wilcoxon tests. One monitoring sentence prints 2010, while the wheat planting
  and harvest, Table 3, Table 4, and the later paper on this same field experiment
  identify 2009. The native graph reports the wheat season without inferring a start
  date for the integrated series. Chamber data do not distinguish the microbial pathways
  producing the gas or the fraction derived from fertilizer.
- The two earlier cohort reviews include the Qujing agricultural-soil incubation with
  its inferred textural assignment. Neither has a finding head keyed to this owner.
  Preserve the laboratory graph, original assessments and native history. The new
  field trial directly documents soil texture and irrigation scheduling.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The two earlier cohort reviews include the Qujing agricultural-soil
    incubation with its inferred textural assignment. Neither has a finding head keyed
    to this owner. Preserve the laboratory graph, original assessments and native
    history. The new field trial directly documents soil texture and irrigation scheduling.
```
