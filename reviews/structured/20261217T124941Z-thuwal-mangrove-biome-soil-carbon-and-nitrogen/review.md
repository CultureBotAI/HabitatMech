# Review carbon and nutrient responses of microbial biomass and respiration in Thuwal mangrove soil

- Review: 20261217T124941Z-thuwal-mangrove-biome-soil-carbon-and-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T12:47:44.644855Z
- Finished UTC: 2026-12-17T12:49:41.500995Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding glucose to the collected Thuwal soil increased cumulative respiration and yielded a higher microbial biomass carbon estimate than the control. Nitrogen plus phosphorus without glucose yielded the same reported cumulative respiration as the control and a higher microbial biomass nitrogen estimate.

## Scope And Provenance

Review three laboratory treatments of upper intertidal mangrove soil from a single Red Sea stand.

Selection: The GOLD path identifies marine intertidal mangrove soil and reports 50 organism assertions. The reviewed local record retains mangrove biome soil as its broader soil class. The western shore of the sampled Red Sea island near Thuwal supported a stand of Avicennia marina accessible to tidal flooding. The authors collected upper soil cores from the stand and describe the exposure and drainage of this layer.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5c4c50ede70fdb3a0582e00bc0db08a30a57ef2c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.abc3a7c55b | data/habitats/aquatic/mangrove_soil.yaml | generated | marine intertidal mangrove soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.abc3a7c55b | The native validation passed. |

## Scientific And Domain Assessments

### Carbon release and microbial biomass in Thuwal intertidal mangrove soil after carbon and nutrient additions

evidence: supported. Targets: habitatmech:GOLD.abc3a7c55b.

In November 2010, investigators sampled the upper 10 cm of soil at nine locations in one Avicennia marina stand on the Red Sea coast of Saudi Arabia. They collected eight cores per location. A Rhizophora stand on another island was sampled a year earlier and supplied a separate comparison. The researchers drained the soil, removed roots and shells, homogenized the material, and divided it among laboratory treatments. We compare the unamended control, addition of readily available carbon as glucose, and addition of nitrogen plus phosphorus without glucose. The statistical analysis included replicate as a random factor for soil heterogeneity. The nine locations are field sampling locations, and the article gives no final vessel count for each Table 4 cell after outlier exclusion. The Table 4 mean fumigation-extraction estimates of microbial biomass carbon were 174 ± 51 µg C per g dry soil in the control, 621 ± 27 after glucose alone and 216 ± 6 after nitrogen plus phosphorus alone. The authors report standard errors. The corresponding microbial biomass nitrogen estimates were 15 ± 5, 24 ± 5 and 68 ± 17 µg N per g dry soil. The table supplies no arm-specific pairwise significance test for these C and N means. Cumulative respiration was calculated by integrating repeated CO₂ measurements. In the Thuwal soil over 150 hours, glucose-only and control means in Table 3 differed by about 3.4-fold (0.61 divided by 0.18 on the authors’ cumulative scale). Control and nitrogen-plus-phosphorus means were equal to the displayed precision, 0.18 in each. The Tukey groups for control and nitrogen plus phosphorus are both a, and for glucose alone bc. The Table 3 caption assigns P &lt; 0.01 to group differences for cumulative respiration. In the deposited manuscript, Table 4 and Figure 3 place the biomass comparison at 80 hours, whereas Methods section 2.4 places soil sampling at 56 hours and describes a subsequent 24-hour fumigation. The comparison is reported as an incubation endpoint with uncertain elapsed time. The 150-hour respiration series has a separate endpoint. The investigators estimated residual mineralization of native soil organic carbon from a carbon budget that incorporated added glucose. Their analysis found no significant glucose effect on net native soil carbon mineralization. The increase in total carbon dioxide release and the biomass estimate therefore cannot establish a positive priming effect or loss of long-stored carbon in the field.

## Findings

### F1: Marine intertidal mangrove soil lacks the Thuwal carbon and nutrient comparison

minor / open / confirmed; issue key: thuwal-mangrove-biome-soil-carbon-and-nitrogen.

Adding glucose to the collected Thuwal soil increased cumulative respiration and yielded a higher microbial biomass carbon estimate than the control. Nitrogen plus phosphorus without glucose yielded the same reported cumulative respiration as the control and a higher microbial biomass nitrogen estimate.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Thuwal soil incubation, cumulative respiration response and the measured microbial biomass carbon and nitrogen concentrations.

- Keep the Florida and Belize graphs, record identity and prior histories.
- Distinguish the 150-hour CO₂ integral from the endpoint microbial-biomass measurements and document the 56/80-hour discrepancy.
- Keep field replication, soil subsampling, laboratory treatments and carbon-budget inference explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.abc3a7c55b; GOLD intertidal material path, parent and 50 assertions. | supports | The GOLD path identifies marine intertidal mangrove soil and reports 50 organism assertions. The reviewed local record retains mangrove biome soil as its broader soil class. The western shore of the sampled Red Sea island near Thuwal supported a stand of Avicennia marina accessible to tidal flooding. The authors collected upper soil cores from the stand and describe the exposure and drainage of this layer. |
| E2 | https://doi.org/10.1016/j.soilbio.2012.08.007; Author manuscript sections 2.1–2.5, Thuwal upper-soil cores. | supports | In November 2010, investigators sampled the upper 10 cm of soil at nine locations in one Avicennia marina stand on the Red Sea coast of Saudi Arabia. They collected eight cores per location. A Rhizophora stand on another island was sampled a year earlier and supplied a separate comparison. The researchers drained the soil, removed roots and shells, homogenized the material, and divided it among laboratory treatments. We compare the unamended control, addition of readily available carbon as glucose, and addition of nitrogen plus phosphorus without glucose. The statistical analysis included replicate as a random factor for soil heterogeneity. The nine locations are field sampling locations, and the article gives no final vessel count for each Table 4 cell after outlier exclusion. |
| E3 | https://doi.org/10.1016/j.soilbio.2012.08.007; Manuscript Tables 3–4 and Figure 3, Results 3.3–3.4 and Methods 2.4. | supports | Cumulative respiration was calculated by integrating repeated CO₂ measurements. In the Thuwal soil over 150 hours, glucose-only and control means in Table 3 differed by about 3.4-fold (0.61 divided by 0.18 on the authors’ cumulative scale). Control and nitrogen-plus-phosphorus means were equal to the displayed precision, 0.18 in each. The Tukey groups for control and nitrogen plus phosphorus are both a, and for glucose alone bc. The Table 3 caption assigns P &lt; 0.01 to group differences for cumulative respiration. The Table 4 mean fumigation-extraction estimates of microbial biomass carbon were 174 ± 51 µg C per g dry soil in the control, 621 ± 27 after glucose alone and 216 ± 6 after nitrogen plus phosphorus alone. The authors report standard errors. The corresponding microbial biomass nitrogen estimates were 15 ± 5, 24 ± 5 and 68 ± 17 µg N per g dry soil. The table supplies no arm-specific pairwise significance test for these C and N means. In the deposited manuscript, Table 4 and Figure 3 place the biomass comparison at 80 hours, whereas Methods section 2.4 places soil sampling at 56 hours and describes a subsequent 24-hour fumigation. The comparison is reported as an incubation endpoint with uncertain elapsed time. The 150-hour respiration series has a separate endpoint. The investigators estimated residual mineralization of native soil organic carbon from a carbon budget that incorporated added glucose. Their analysis found no significant glucose effect on net native soil carbon mineralization. The increase in total carbon dioxide release and the biomass estimate therefore cannot establish a positive priming effect or loss of long-stored carbon in the field. |
| E4 | 20261212T130430Z-thirty-soil-owners-applied-scientific-followup; Scoped reassessment of the existing identity, parent and Craig graph. | supports | The Florida nitrogen study concerns soil from a different coastal ecotone. The Twin Cays field experiment concerns phosphorus in interior mangrove peat. This Saudi Arabian experiment tests whole-soil microbial activity in a third stand. The validated material identity, reviewed hierarchy exclusion and previous ecological measurements apply independently of the new study. |

## Limits And Additional Notes

- The researchers drained the soil, removed roots and shells, homogenized the material, and divided it among laboratory treatments. We compare the unamended control, addition of readily available carbon as glucose, and addition of nitrogen plus phosphorus without glucose. The statistical analysis included replicate as a random factor for soil heterogeneity. The nine locations are field sampling locations, and the article gives no final vessel count for each Table 4 cell after outlier exclusion.
- In the deposited manuscript, Table 4 and Figure 3 place the biomass comparison at 80 hours, whereas Methods section 2.4 places soil sampling at 56 hours and describes a subsequent 24-hour fumigation. The comparison is reported as an incubation endpoint with uncertain elapsed time. The 150-hour respiration series has a separate endpoint.
- The investigators estimated residual mineralization of native soil organic carbon from a carbon budget that incorporated added glucose. Their analysis found no significant glucose effect on net native soil carbon mineralization. The increase in total carbon dioxide release and the biomass estimate therefore cannot establish a positive priming effect or loss of long-stored carbon in the field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T124941Z-thuwal-mangrove-biome-soil-carbon-and-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Review carbon and nutrient responses of microbial biomass and respiration in
  Thuwal mangrove soil
started_at: '2026-12-17T12:47:44.644855Z'
finished_at: '2026-12-17T12:49:41.500995Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field positions, upper-soil collection and three
    matched treatment arms in the investigators’ manuscript. I compared Table 3 group
    letters, Table 4 units and variation, and its stated endpoint time with the Methods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Adding glucose to the collected Thuwal soil increased cumulative respiration
  and yielded a higher microbial biomass carbon estimate than the control. Nitrogen
  plus phosphorus without glucose yielded the same reported cumulative respiration
  as the control and a higher microbial biomass nitrogen estimate.
source:
  git_revision: 5c4c50ede70fdb3a0582e00bc0db08a30a57ef2c
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mangrove_soil.yaml
    sha256: 1f6f4b4487ff78b777719db6be2bb453833dbde0a0fea881f6ecbc5ef5d2fe17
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
  - path: data/habitats/aquatic/mangrove_soil.yaml
    sha256: d6cc325dec2bce3e971a935f74f15f014906ea03a6ca355094306a667eefb5e0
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
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261215T224928Z-twin-cays-mangrove-soil/review.yaml
    sha256: cd5a19d1615f935a0d6452cb9bf60cc4a90a2dfa59a5d4182edbbcaa94b21140
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.abc3a7c55b
  label: marine intertidal mangrove soil
  path: data/habitats/aquatic/mangrove_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
scope:
  description: Review three laboratory treatments of upper intertidal mangrove soil
    from a single Red Sea stand.
  selection: The GOLD path identifies marine intertidal mangrove soil and reports
    50 organism assertions. The reviewed local record retains mangrove biome soil
    as its broader soil class. The western shore of the sampled Red Sea island near
    Thuwal supported a stand of Avicennia marina accessible to tidal flooding. The
    authors collected upper soil cores from the stand and describe the exposure and
    drainage of this layer.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.abc3a7c55b
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.abc3a7c55b
  locator: GOLD intertidal material path, parent and 50 assertions.
  summary: The GOLD path identifies marine intertidal mangrove soil and reports 50
    organism assertions. The reviewed local record retains mangrove biome soil as
    its broader soil class. The western shore of the sampled Red Sea island near Thuwal
    supported a stand of Avicennia marina accessible to tidal flooding. The authors
    collected upper soil cores from the stand and describe the exposure and drainage
    of this layer.
  snapshot_sha256: d6cc325dec2bce3e971a935f74f15f014906ea03a6ca355094306a667eefb5e0
  accessed_at: '2026-12-17T12:49:41.500995Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.08.007
  locator: Author manuscript sections 2.1–2.5, Thuwal upper-soil cores.
  summary: In November 2010, investigators sampled the upper 10 cm of soil at nine
    locations in one Avicennia marina stand on the Red Sea coast of Saudi Arabia.
    They collected eight cores per location. A Rhizophora stand on another island
    was sampled a year earlier and supplied a separate comparison. The researchers
    drained the soil, removed roots and shells, homogenized the material, and divided
    it among laboratory treatments. We compare the unamended control, addition of
    readily available carbon as glucose, and addition of nitrogen plus phosphorus
    without glucose. The statistical analysis included replicate as a random factor
    for soil heterogeneity. The nine locations are field sampling locations, and the
    article gives no final vessel count for each Table 4 cell after outlier exclusion.
  snapshot_sha256: 023c60c30e752402fdd2eab2a407258c2d9c9be8dace181fe7e9bfa52a2dc46c
  accessed_at: '2026-12-17T12:49:41.500995Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2012.08.007
  locator: Manuscript Tables 3–4 and Figure 3, Results 3.3–3.4 and Methods 2.4.
  summary: Cumulative respiration was calculated by integrating repeated CO₂ measurements.
    In the Thuwal soil over 150 hours, glucose-only and control means in Table 3 differed
    by about 3.4-fold (0.61 divided by 0.18 on the authors’ cumulative scale). Control
    and nitrogen-plus-phosphorus means were equal to the displayed precision, 0.18
    in each. The Tukey groups for control and nitrogen plus phosphorus are both a,
    and for glucose alone bc. The Table 3 caption assigns P < 0.01 to group differences
    for cumulative respiration. The Table 4 mean fumigation-extraction estimates of
    microbial biomass carbon were 174 ± 51 µg C per g dry soil in the control, 621
    ± 27 after glucose alone and 216 ± 6 after nitrogen plus phosphorus alone. The
    authors report standard errors. The corresponding microbial biomass nitrogen estimates
    were 15 ± 5, 24 ± 5 and 68 ± 17 µg N per g dry soil. The table supplies no arm-specific
    pairwise significance test for these C and N means. In the deposited manuscript,
    Table 4 and Figure 3 place the biomass comparison at 80 hours, whereas Methods
    section 2.4 places soil sampling at 56 hours and describes a subsequent 24-hour
    fumigation. The comparison is reported as an incubation endpoint with uncertain
    elapsed time. The 150-hour respiration series has a separate endpoint. The investigators
    estimated residual mineralization of native soil organic carbon from a carbon
    budget that incorporated added glucose. Their analysis found no significant glucose
    effect on net native soil carbon mineralization. The increase in total carbon
    dioxide release and the biomass estimate therefore cannot establish a positive
    priming effect or loss of long-stored carbon in the field.
  snapshot_sha256: aeee1f70ff25afdd32d1955be013624f790c751c19bc6f7caac3fe8db1cc7f46
  accessed_at: '2026-12-17T12:49:41.500995Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  locator: Scoped reassessment of the existing identity, parent and Craig graph.
  summary: The Florida nitrogen study concerns soil from a different coastal ecotone.
    The Twin Cays field experiment concerns phosphorus in interior mangrove peat.
    This Saudi Arabian experiment tests whole-soil microbial activity in a third stand.
    The validated material identity, reviewed hierarchy exclusion and previous ecological
    measurements apply independently of the new study.
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
  accessed_at: '2026-12-17T12:49:41.500995Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/mangrove_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thuwal-mangrove-biome-soil-carbon-and-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thuwal-mangrove-biome-soil-carbon-and-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/thuwal-mangrove-biome-soil-carbon-and-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon release and microbial biomass in Thuwal intertidal mangrove soil after
    carbon and nutrient additions
  outcome: supported
  summary: In November 2010, investigators sampled the upper 10 cm of soil at nine
    locations in one Avicennia marina stand on the Red Sea coast of Saudi Arabia.
    They collected eight cores per location. A Rhizophora stand on another island
    was sampled a year earlier and supplied a separate comparison. The researchers
    drained the soil, removed roots and shells, homogenized the material, and divided
    it among laboratory treatments. We compare the unamended control, addition of
    readily available carbon as glucose, and addition of nitrogen plus phosphorus
    without glucose. The statistical analysis included replicate as a random factor
    for soil heterogeneity. The nine locations are field sampling locations, and the
    article gives no final vessel count for each Table 4 cell after outlier exclusion.
    The Table 4 mean fumigation-extraction estimates of microbial biomass carbon were
    174 ± 51 µg C per g dry soil in the control, 621 ± 27 after glucose alone and
    216 ± 6 after nitrogen plus phosphorus alone. The authors report standard errors.
    The corresponding microbial biomass nitrogen estimates were 15 ± 5, 24 ± 5 and
    68 ± 17 µg N per g dry soil. The table supplies no arm-specific pairwise significance
    test for these C and N means. Cumulative respiration was calculated by integrating
    repeated CO₂ measurements. In the Thuwal soil over 150 hours, glucose-only and
    control means in Table 3 differed by about 3.4-fold (0.61 divided by 0.18 on the
    authors’ cumulative scale). Control and nitrogen-plus-phosphorus means were equal
    to the displayed precision, 0.18 in each. The Tukey groups for control and nitrogen
    plus phosphorus are both a, and for glucose alone bc. The Table 3 caption assigns
    P < 0.01 to group differences for cumulative respiration. In the deposited manuscript,
    Table 4 and Figure 3 place the biomass comparison at 80 hours, whereas Methods
    section 2.4 places soil sampling at 56 hours and describes a subsequent 24-hour
    fumigation. The comparison is reported as an incubation endpoint with uncertain
    elapsed time. The 150-hour respiration series has a separate endpoint. The investigators
    estimated residual mineralization of native soil organic carbon from a carbon
    budget that incorporated added glucose. Their analysis found no significant glucose
    effect on net native soil carbon mineralization. The increase in total carbon
    dioxide release and the biomass estimate therefore cannot establish a positive
    priming effect or loss of long-stored carbon in the field.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: thuwal-mangrove-biome-soil-carbon-and-nitrogen
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Marine intertidal mangrove soil lacks the Thuwal carbon and nutrient comparison
  description: Adding glucose to the collected Thuwal soil increased cumulative respiration
    and yielded a higher microbial biomass carbon estimate than the control. Nitrogen
    plus phosphorus without glucose yielded the same reported cumulative respiration
    as the control and a higher microbial biomass nitrogen estimate.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Thuwal soil incubation, cumulative respiration response and
    the measured microbial biomass carbon and nitrogen concentrations.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the Florida and Belize graphs, record identity and prior histories.
  - Distinguish the 150-hour CO₂ integral from the endpoint microbial-biomass measurements
    and document the 56/80-hour discrepancy.
  - Keep field replication, soil subsampling, laboratory treatments and carbon-budget
    inference explicit.
  target_ids:
  - habitatmech:GOLD.abc3a7c55b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_soil.yaml
    role: Authoritative study graph
limitations:
- The researchers drained the soil, removed roots and shells, homogenized the material,
  and divided it among laboratory treatments. We compare the unamended control, addition
  of readily available carbon as glucose, and addition of nitrogen plus phosphorus
  without glucose. The statistical analysis included replicate as a random factor
  for soil heterogeneity. The nine locations are field sampling locations, and the
  article gives no final vessel count for each Table 4 cell after outlier exclusion.
- In the deposited manuscript, Table 4 and Figure 3 place the biomass comparison at
  80 hours, whereas Methods section 2.4 places soil sampling at 56 hours and describes
  a subsequent 24-hour fumigation. The comparison is reported as an incubation endpoint
  with uncertain elapsed time. The 150-hour respiration series has a separate endpoint.
- The investigators estimated residual mineralization of native soil organic carbon
  from a carbon budget that incorporated added glucose. Their analysis found no significant
  glucose effect on net native soil carbon mineralization. The increase in total carbon
  dioxide release and the biomass estimate therefore cannot establish a positive priming
  effect or loss of long-stored carbon in the field.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224928Z-twin-cays-mangrove-soil
  relationship: The Florida nitrogen study concerns soil from a different coastal
    ecotone. The Twin Cays field experiment concerns phosphorus in interior mangrove
    peat. This Saudi Arabian experiment tests whole-soil microbial activity in a third
    stand. The validated material identity, reviewed hierarchy exclusion and previous
    ecological measurements apply independently of the new study.
```
