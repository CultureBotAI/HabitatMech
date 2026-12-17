# Review a watershed calcium addition and soil microbial biomass at Hubbard Brook

- Review: 20261217T133320Z-hubbard-brook-watershed-soil-calcium
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:29:48.730687Z
- Finished UTC: 2026-12-17T13:33:20.811253Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After calcium silicate addition to one New Hampshire watershed, its upper organic soil had lower microbial biomass nitrogen than the reference catchment in four subsequent years. The carbon difference seen in the first two years had disappeared by 2003. The pH increase in the upper organic horizon was already evident in 2000.

## Scope And Provenance

Evaluate the pre- and post-addition soil comparisons in experimentally treated Watershed 1 and an untreated New Hampshire catchment.

Selection: GOLD node 5879 represents soil in a drainage basin. Groffman and colleagues sampled distinct organic and mineral soil horizons inside the treated and reference drainage basins at Hubbard Brook Experimental Forest, New Hampshire. The selected comparisons concern the upper Oie soil horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cb9dda50869d842d60d0fe3eb8325a664d388494.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f3498a50c0 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass and soil pH after watershed-scale calcium silicate addition at Hubbard Brook

evidence: supported. Targets: habitatmech:GOLD.f3498a50c0.

In October 1999 one 11.8 ha forested catchment, Watershed 1, received 850 kg calcium per hectare as wollastonite. Soil from the nearby untreated Bear Brook catchment at Hubbard Brook supplied the reference. Each catchment had five plots in each of four elevation zones. Two to eight samples per plot were composited by soil horizon at each visit. The twenty plots in each catchment were sampled in May, July and October in 1998, 2000 and 2002, and only in July in 1999, 2001 and 2003. The four elevation zones were used as replicates in the authors’ statistical comparison. There was one catchment per field treatment. Figure 1, Oie horizon. The reference and treated catchments averaged approximately 795 and 740 mg microbial biomass N kg⁻¹ soil before treatment in July 1999. Their July 2003 means were approximately 580 and 445 mg N kg⁻¹. The 2003 pair is marked P &lt; 0.10 by the figure legend. In 2000, averaging three visits, the reference and treated values were about 560 and 320 mg N kg⁻¹ (P &lt; 0.05). The endpoint is the soil fumigation-incubation estimate of aggregate microbial biomass nitrogen. Figure 1, Oie horizon. In July 1999 the reference and treated soil means were approximately 5,650 and 5,450 mg microbial biomass C kg⁻¹. In 2000 they averaged about 4,150 and 3,150 mg C kg⁻¹ over three visits (P &lt; 0.05). By July 2003 they were about 2,660 and 2,770 mg C kg⁻¹, without a significant difference. The paper found no significant microbial biomass C differences in Oa or upper mineral soil. The carbon estimates derive from the soil fumigation-incubation response. Results give a soil pH of 4.29 in the reference Oie horizon and 5.45 in the treated Oie horizon in 2000 (P &lt; 0.001). In the top 10 cm of mineral soil both catchments had pH 4.33 in that year. Soil pH was measured in water with soil-to-water ratios of 1:4 for Oie and 1:2 for mineral soil. Within-horizon pairs share a measurement basis. The experimental unit was the watershed. Repeated years, elevation zones and the twenty sampled plots within a watershed do not independently replicate the calcium application. The authors indicate P &lt; 0.05 with two stars and P &lt; 0.10 with three in Figure 1. The error bars lack a stated dispersion measure in the caption. Reference soil came from Bear Brook at Hubbard Brook, New Hampshire; W6 served as a biogeochemical reference for separate measurements.

## Findings

### F1: Drainage basin soil lacks measured microbial responses to the Hubbard Brook calcium addition

minor / open / confirmed; issue key: hubbard-brook-watershed-soil-calcium.

After calcium silicate addition to one New Hampshire watershed, its upper organic soil had lower microbial biomass nitrogen than the reference catchment in four subsequent years. The carbon difference seen in the first two years had disappeared by 2003. The pH increase in the upper organic horizon was already evident in 2000.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Hubbard Brook whole-watershed calcium addition and upper organic soil microbial N, microbial C and soil pH comparisons.

- Preserve the earlier Indiana and Maine graphs.
- Distinguish the reference catchment in New Hampshire from the Bear Brook study in Maine.
- Retain the single watershed per treatment, time-dependent sampling and horizon-specific null results.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.f3498a50c0; Native drainage basin soil and frozen GOLD node 5879. | supports | GOLD node 5879 represents soil in a drainage basin. Groffman and colleagues sampled distinct organic and mineral soil horizons inside the treated and reference drainage basins at Hubbard Brook Experimental Forest, New Hampshire. The selected comparisons concern the upper Oie soil horizon. |
| E2 | https://doi.org/10.1007/s10021-006-0177-z; Original site description, soil process measurements and statistical analyses, pp. 1290–1293. | supports | In October 1999 one 11.8 ha forested catchment, Watershed 1, received 850 kg calcium per hectare as wollastonite. Soil from the nearby untreated Bear Brook catchment at Hubbard Brook supplied the reference. Each catchment had five plots in each of four elevation zones. Two to eight samples per plot were composited by soil horizon at each visit. The twenty plots in each catchment were sampled in May, July and October in 1998, 2000 and 2002, and only in July in 1999, 2001 and 2003. The four elevation zones were used as replicates in the authors’ statistical comparison. There was one catchment per field treatment. |
| E3 | https://doi.org/10.1007/s10021-006-0177-z; Original Figure 1, adjoining Results and soil pH comparisons. | supports | Figure 1, Oie horizon. The reference and treated catchments averaged approximately 795 and 740 mg microbial biomass N kg⁻¹ soil before treatment in July 1999. Their July 2003 means were approximately 580 and 445 mg N kg⁻¹. The 2003 pair is marked P &lt; 0.10 by the figure legend. In 2000, averaging three visits, the reference and treated values were about 560 and 320 mg N kg⁻¹ (P &lt; 0.05). The endpoint is the soil fumigation-incubation estimate of aggregate microbial biomass nitrogen. Figure 1, Oie horizon. In July 1999 the reference and treated soil means were approximately 5,650 and 5,450 mg microbial biomass C kg⁻¹. In 2000 they averaged about 4,150 and 3,150 mg C kg⁻¹ over three visits (P &lt; 0.05). By July 2003 they were about 2,660 and 2,770 mg C kg⁻¹, without a significant difference. The paper found no significant microbial biomass C differences in Oa or upper mineral soil. The carbon estimates derive from the soil fumigation-incubation response. Results give a soil pH of 4.29 in the reference Oie horizon and 5.45 in the treated Oie horizon in 2000 (P &lt; 0.001). In the top 10 cm of mineral soil both catchments had pH 4.33 in that year. Soil pH was measured in water with soil-to-water ratios of 1:4 for Oie and 1:2 for mineral soil. Within-horizon pairs share a measurement basis. |
| E4 | 20261216T060555Z-bear-brook-drainage-basin-soil; Earlier Bear Brook watershed soil cation study in Maine. | supports | The existing studies describe a stream-water amendment to floodplain soil in Indiana and exchangeable cations in the Bear Brook Watershed in Maine. The reference catchment named Bear Brook in this New Hampshire study is a different location. |

## Limits And Additional Notes

- The experimental unit was the watershed. Repeated years, elevation zones and the twenty sampled plots within a watershed do not independently replicate the calcium application. The authors indicate P &lt; 0.05 with two stars and P &lt; 0.10 with three in Figure 1. The error bars lack a stated dispersion measure in the caption. Reference soil came from Bear Brook at Hubbard Brook, New Hampshire; W6 served as a biogeochemical reference for separate measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T133320Z-hubbard-brook-watershed-soil-calcium
kind: record
repository: CultureBotAI/HabitatMech
title: Review a watershed calcium addition and soil microbial biomass at Hubbard Brook
started_at: '2026-12-17T13:29:48.730687Z'
finished_at: '2026-12-17T13:33:20.811253Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I inspected the original Figure 1, field sampling layout, horizon-specific
    methods, tests and Results. An independent reader checked the two microbial panels
    and soil sampling units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After calcium silicate addition to one New Hampshire watershed, its upper
  organic soil had lower microbial biomass nitrogen than the reference catchment in
  four subsequent years. The carbon difference seen in the first two years had disappeared
  by 2003. The pH increase in the upper organic horizon was already evident in 2000.
source:
  git_revision: cb9dda50869d842d60d0fe3eb8325a664d388494
  state: git_commit
  inputs:
  - path: curation/causal_graphs/drainage_basin_soil.yaml
    sha256: 22e1012a49ec10d147da6f4421469b60d3e929af4c6eaeaea679e519b6f70564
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
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 76154e0fc3b3a4af1f3dce9fee8c5e8d353af853a0ce2306b29be44b086d4da5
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
  - path: reviews/structured/20261216T060555Z-bear-brook-drainage-basin-soil/review.yaml
    sha256: 21a71fadb54a582bef605c5a7e9ee3ba2eb1e9b309dbeb6f496b67ccb67841a7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.f3498a50c0
  label: drainage basin soil
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
scope:
  description: Evaluate the pre- and post-addition soil comparisons in experimentally
    treated Watershed 1 and an untreated New Hampshire catchment.
  selection: GOLD node 5879 represents soil in a drainage basin. Groffman and colleagues
    sampled distinct organic and mineral soil horizons inside the treated and reference
    drainage basins at Hubbard Brook Experimental Forest, New Hampshire. The selected
    comparisons concern the upper Oie soil horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f3498a50c0
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.f3498a50c0
  locator: Native drainage basin soil and frozen GOLD node 5879.
  summary: GOLD node 5879 represents soil in a drainage basin. Groffman and colleagues
    sampled distinct organic and mineral soil horizons inside the treated and reference
    drainage basins at Hubbard Brook Experimental Forest, New Hampshire. The selected
    comparisons concern the upper Oie soil horizon.
  snapshot_sha256: 76154e0fc3b3a4af1f3dce9fee8c5e8d353af853a0ce2306b29be44b086d4da5
  accessed_at: '2026-12-17T13:33:20.811253Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0177-z
  locator: Original site description, soil process measurements and statistical analyses,
    pp. 1290–1293.
  summary: In October 1999 one 11.8 ha forested catchment, Watershed 1, received 850
    kg calcium per hectare as wollastonite. Soil from the nearby untreated Bear Brook
    catchment at Hubbard Brook supplied the reference. Each catchment had five plots
    in each of four elevation zones. Two to eight samples per plot were composited
    by soil horizon at each visit. The twenty plots in each catchment were sampled
    in May, July and October in 1998, 2000 and 2002, and only in July in 1999, 2001
    and 2003. The four elevation zones were used as replicates in the authors’ statistical
    comparison. There was one catchment per field treatment.
  snapshot_sha256: 75e613b28c707376e501f8e8935f073dd2c710f266cb0796a828bee22e43fce1
  accessed_at: '2026-12-17T13:33:20.811253Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-006-0177-z
  locator: Original Figure 1, adjoining Results and soil pH comparisons.
  summary: Figure 1, Oie horizon. The reference and treated catchments averaged approximately
    795 and 740 mg microbial biomass N kg⁻¹ soil before treatment in July 1999. Their
    July 2003 means were approximately 580 and 445 mg N kg⁻¹. The 2003 pair is marked
    P < 0.10 by the figure legend. In 2000, averaging three visits, the reference
    and treated values were about 560 and 320 mg N kg⁻¹ (P < 0.05). The endpoint is
    the soil fumigation-incubation estimate of aggregate microbial biomass nitrogen.
    Figure 1, Oie horizon. In July 1999 the reference and treated soil means were
    approximately 5,650 and 5,450 mg microbial biomass C kg⁻¹. In 2000 they averaged
    about 4,150 and 3,150 mg C kg⁻¹ over three visits (P < 0.05). By July 2003 they
    were about 2,660 and 2,770 mg C kg⁻¹, without a significant difference. The paper
    found no significant microbial biomass C differences in Oa or upper mineral soil.
    The carbon estimates derive from the soil fumigation-incubation response. Results
    give a soil pH of 4.29 in the reference Oie horizon and 5.45 in the treated Oie
    horizon in 2000 (P < 0.001). In the top 10 cm of mineral soil both catchments
    had pH 4.33 in that year. Soil pH was measured in water with soil-to-water ratios
    of 1:4 for Oie and 1:2 for mineral soil. Within-horizon pairs share a measurement
    basis.
  snapshot_sha256: 4a9990e4d78adcffa8be6d7864cbf6443075e60c47f5a43946318a33c7ec9468
  accessed_at: '2026-12-17T13:33:20.811253Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T060555Z-bear-brook-drainage-basin-soil
  locator: Earlier Bear Brook watershed soil cation study in Maine.
  summary: The existing studies describe a stream-water amendment to floodplain soil
    in Indiana and exchangeable cations in the Bear Brook Watershed in Maine. The
    reference catchment named Bear Brook in this New Hampshire study is a different
    location.
  snapshot_sha256: 21a71fadb54a582bef605c5a7e9ee3ba2eb1e9b309dbeb6f496b67ccb67841a7
  accessed_at: '2026-12-17T13:33:20.811253Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/drainage_basin_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hubbard-brook-watershed-soil-calcium/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hubbard-brook-watershed-soil-calcium/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hubbard-brook-watershed-soil-calcium/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass and soil pH after watershed-scale calcium silicate addition
    at Hubbard Brook
  outcome: supported
  summary: In October 1999 one 11.8 ha forested catchment, Watershed 1, received 850
    kg calcium per hectare as wollastonite. Soil from the nearby untreated Bear Brook
    catchment at Hubbard Brook supplied the reference. Each catchment had five plots
    in each of four elevation zones. Two to eight samples per plot were composited
    by soil horizon at each visit. The twenty plots in each catchment were sampled
    in May, July and October in 1998, 2000 and 2002, and only in July in 1999, 2001
    and 2003. The four elevation zones were used as replicates in the authors’ statistical
    comparison. There was one catchment per field treatment. Figure 1, Oie horizon.
    The reference and treated catchments averaged approximately 795 and 740 mg microbial
    biomass N kg⁻¹ soil before treatment in July 1999. Their July 2003 means were
    approximately 580 and 445 mg N kg⁻¹. The 2003 pair is marked P < 0.10 by the figure
    legend. In 2000, averaging three visits, the reference and treated values were
    about 560 and 320 mg N kg⁻¹ (P < 0.05). The endpoint is the soil fumigation-incubation
    estimate of aggregate microbial biomass nitrogen. Figure 1, Oie horizon. In July
    1999 the reference and treated soil means were approximately 5,650 and 5,450 mg
    microbial biomass C kg⁻¹. In 2000 they averaged about 4,150 and 3,150 mg C kg⁻¹
    over three visits (P < 0.05). By July 2003 they were about 2,660 and 2,770 mg
    C kg⁻¹, without a significant difference. The paper found no significant microbial
    biomass C differences in Oa or upper mineral soil. The carbon estimates derive
    from the soil fumigation-incubation response. Results give a soil pH of 4.29 in
    the reference Oie horizon and 5.45 in the treated Oie horizon in 2000 (P < 0.001).
    In the top 10 cm of mineral soil both catchments had pH 4.33 in that year. Soil
    pH was measured in water with soil-to-water ratios of 1:4 for Oie and 1:2 for
    mineral soil. Within-horizon pairs share a measurement basis. The experimental
    unit was the watershed. Repeated years, elevation zones and the twenty sampled
    plots within a watershed do not independently replicate the calcium application.
    The authors indicate P < 0.05 with two stars and P < 0.10 with three in Figure
    1. The error bars lack a stated dispersion measure in the caption. Reference soil
    came from Bear Brook at Hubbard Brook, New Hampshire; W6 served as a biogeochemical
    reference for separate measurements.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hubbard-brook-watershed-soil-calcium
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Drainage basin soil lacks measured microbial responses to the Hubbard Brook
    calcium addition
  description: After calcium silicate addition to one New Hampshire watershed, its
    upper organic soil had lower microbial biomass nitrogen than the reference catchment
    in four subsequent years. The carbon difference seen in the first two years had
    disappeared by 2003. The pH increase in the upper organic horizon was already
    evident in 2000.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Hubbard Brook whole-watershed calcium addition and upper organic
    soil microbial N, microbial C and soil pH comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier Indiana and Maine graphs.
  - Distinguish the reference catchment in New Hampshire from the Bear Brook study
    in Maine.
  - Retain the single watershed per treatment, time-dependent sampling and horizon-specific
    null results.
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Authoritative study graph
limitations:
- The experimental unit was the watershed. Repeated years, elevation zones and the
  twenty sampled plots within a watershed do not independently replicate the calcium
  application. The authors indicate P < 0.05 with two stars and P < 0.10 with three
  in Figure 1. The error bars lack a stated dispersion measure in the caption. Reference
  soil came from Bear Brook at Hubbard Brook, New Hampshire; W6 served as a biogeochemical
  reference for separate measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T060555Z-bear-brook-drainage-basin-soil
  relationship: The existing studies describe a stream-water amendment to floodplain
    soil in Indiana and exchangeable cations in the Bear Brook Watershed in Maine.
    The reference catchment named Bear Brook in this New Hampshire study is a different
    location.
```
