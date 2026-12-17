# Review soil microbial carbon and enzyme activity in a long-term greenhouse fertilizer trial

- Review: 20261217T114638Z-shenyang-greenhouse-soil-fertilization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:43:51.337226Z
- Finished UTC: 2026-12-17T11:46:38.850605Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

High urea reduced microbial biomass carbon and measured soil β-glucosidase activity relative to unfertilized plots at Shenyang. Moderate urea left biomass carbon similar to the control and reduced measured enzyme activity. Compost alone increased biomass carbon.

## Scope And Provenance

Assess the 0–20 cm soil response to randomized fertilizer regimes in a field greenhouse.

Selection: The native GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Greenhouse &gt; Agricultural land denotes greenhouse soil used for agriculture. The Shenyang vegetable rotations took place within a field greenhouse, and researchers sampled its soil directly. The existing studies examined the response to reductive disinfestation at Suzhou and soil temperature under mulch at Santa Maria.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 16df9601a78f0752cb71a22e5b13a7a7cf017cc3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.74d360dcf3 | data/habitats/terrestrial/agricultural_land__3f57770d.yaml | generated | greenhouse agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.74d360dcf3 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.74d360dcf3 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.74d360dcf3 | The native validation passed. |

## Scientific And Domain Assessments

### Long-term fertilization alters microbial biomass carbon and β-glucosidase activity in greenhouse agricultural soil

evidence: supported. Targets: habitatmech:GOLD.74d360dcf3.

At Shenyang Agricultural University, three 1.5 m² plots per treatment were assigned in a randomized block design within one 400 m² greenhouse vegetable field. The same crop rotations were used across all eighteen plots. The study began in 1988 on sandy loam. In January 2008, five cores from the upper 20 cm of each plot were composited into one field sample. The six treatments included an unfertilized control, two urea-only regimes (300 and 600 kg N ha⁻¹), horse manure compost alone (75 Mg ha⁻¹), and compost combined with each urea level. This comparison uses the control, urea-only and compost-only arms. After 20 years, soil microbial biomass C averaged 175 ± 5.5 mg C kg⁻¹ soil in the unfertilized plots, 175 ± 5.1 under moderate urea, 157 ± 10.8 under high urea, and 230 ± 9.2 under compost alone. Table 1 reports means ± SD of three plots per treatment. The control and moderate-urea groups share letter d, while high urea (e) and compost (a) differ from the control at P &lt; 0.05. This extraction-based estimate concerns the aggregate living microbial C pool. In Figure 5D, soil β-glucosidase assay activity averaged approximately 37 in the control, 30 with moderate urea and 11 with high urea, in mg of colorimetric product per kg dry soil per hour. The control is labeled b and both urea-only bars c (P &lt; 0.05). These are activities assayed in the January 2008 soil samples. An in-field carbon decomposition flux or a producing taxon cannot be assigned from the assay. The cropped plots are replicates within one greenhouse. Table 1 sampled three field composites per treatment. The two-way analysis for biomass C found manure and N main effects (both P &lt; 0.01) and no significant interaction. Figure 5D also plots a higher compost-only activity near 131, but the control and compost bars both carry b. The Results narrative describes a significant increase under compost. The curated pairwise activity comparison therefore uses the clearer urea-only contrast. The caption does not identify its error-bar convention or name a pairwise test.

## Findings

### F1: The greenhouse agricultural soil record lacks the Shenyang field response to long-term fertilization

minor / open / confirmed; issue key: shenyang-greenhouse-soil-fertilization.

High urea reduced microbial biomass carbon and measured soil β-glucosidase activity relative to unfertilized plots at Shenyang. Moderate urea left biomass carbon similar to the control and reduced measured enzyme activity. Compost alone increased biomass carbon.

## Recommended Actions And Acceptance Checks

### ACT1

Add Shenyang field measurements of microbial biomass carbon and soil β-glucosidase activity.

- Preserve the existing Suzhou and Santa Maria graphs and native agricultural-soil definition.
- Record the 20-year exposure, 0–20 cm compartment and three plot-level composites per treatment.
- Report the moderate-urea null for biomass C and restrict enzyme significance to the supported pairwise comparison.
- Separate the soil assay from in-field decomposition and note the ambiguous compost-only activity letters.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.74d360dcf3; Native greenhouse agricultural soil definition, source path and prior graphs. | supports | The native GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Greenhouse &gt; Agricultural land denotes greenhouse soil used for agriculture. The Shenyang vegetable rotations took place within a field greenhouse, and researchers sampled its soil directly. The existing studies examined the response to reductive disinfestation at Suzhou and soil temperature under mulch at Santa Maria. |
| E2 | https://doi.org/10.1371/journal.pone.0118371; Methods and Table 1, Shenyang greenhouse plots in January 2008. | supports | At Shenyang Agricultural University, three 1.5 m² plots per treatment were assigned in a randomized block design within one 400 m² greenhouse vegetable field. The same crop rotations were used across all eighteen plots. The study began in 1988 on sandy loam. In January 2008, five cores from the upper 20 cm of each plot were composited into one field sample. After 20 years, soil microbial biomass C averaged 175 ± 5.5 mg C kg⁻¹ soil in the unfertilized plots, 175 ± 5.1 under moderate urea, 157 ± 10.8 under high urea, and 230 ± 9.2 under compost alone. Table 1 reports means ± SD of three plots per treatment. The control and moderate-urea groups share letter d, while high urea (e) and compost (a) differ from the control at P &lt; 0.05. This extraction-based estimate concerns the aggregate living microbial C pool. |
| E3 | https://doi.org/10.1371/journal.pone.0118371; Figure 5D and Table 2, β-glucosidase activity and treatment tests. | supports | In Figure 5D, soil β-glucosidase assay activity averaged approximately 37 in the control, 30 with moderate urea and 11 with high urea, in mg of colorimetric product per kg dry soil per hour. The control is labeled b and both urea-only bars c (P &lt; 0.05). These are activities assayed in the January 2008 soil samples. An in-field carbon decomposition flux or a producing taxon cannot be assigned from the assay. The cropped plots are replicates within one greenhouse. Table 1 sampled three field composites per treatment. The two-way analysis for biomass C found manure and N main effects (both P &lt; 0.01) and no significant interaction. Figure 5D also plots a higher compost-only activity near 131, but the control and compost bars both carry b. The Results narrative describes a significant increase under compost. The curated pairwise activity comparison therefore uses the clearer urea-only contrast. The caption does not identify its error-bar convention or name a pairwise test. |
| E4 | 20261216T084853Z-santa-maria-greenhouse-soil-temperature; Previous Santa Maria soil mulch and temperature review. | supports | The Santa Maria review documents soil temperature under surface covers. Shenyang adds a distinct twenty-year field intervention and whole-soil biological measurements. |

## Limits And Additional Notes

- The cropped plots are replicates within one greenhouse. Table 1 sampled three field composites per treatment. The two-way analysis for biomass C found manure and N main effects (both P &lt; 0.01) and no significant interaction. Figure 5D also plots a higher compost-only activity near 131, but the control and compost bars both carry b. The Results narrative describes a significant increase under compost. The curated pairwise activity comparison therefore uses the clearer urea-only contrast. The caption does not identify its error-bar convention or name a pairwise test.
- The Santa Maria review documents soil temperature under surface covers. Shenyang adds a distinct twenty-year field intervention and whole-soil biological measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T114638Z-shenyang-greenhouse-soil-fertilization
kind: record
repository: CultureBotAI/HabitatMech
title: Review soil microbial carbon and enzyme activity in a long-term greenhouse
  fertilizer trial
started_at: '2026-12-17T11:43:51.337226Z'
finished_at: '2026-12-17T11:46:38.850605Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original design, checked each biomass entry and group
    against Table 1, compared Table 2 with the Figure 5D labels and visually checked
    each selected activity bar.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: High urea reduced microbial biomass carbon and measured soil β-glucosidase
  activity relative to unfertilized plots at Shenyang. Moderate urea left biomass
  carbon similar to the control and reduced measured enzyme activity. Compost alone
  increased biomass carbon.
source:
  git_revision: 16df9601a78f0752cb71a22e5b13a7a7cf017cc3
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    sha256: d777ab663c73434d98e40e3245c033f18edf7eaa71d97052fcb101258bfa08ab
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
  - path: data/habitats/terrestrial/agricultural_land__3f57770d.yaml
    sha256: e68b9986b4d859492ff40d4101b076758c878a18b7615c07740d8da6fb62e321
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
  - path: reviews/structured/20261216T084853Z-santa-maria-greenhouse-soil-temperature/review.yaml
    sha256: 66ae5a05bf7aa5c96e180c163b7fab99b7476dbab6347de871694bcdc04e7fc9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.74d360dcf3
  label: greenhouse agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3f57770d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Authoritative study graph
scope:
  description: Assess the 0–20 cm soil response to randomized fertilizer regimes in
    a field greenhouse.
  selection: The native GOLD leaf Environmental > Terrestrial > Soil > Greenhouse
    > Agricultural land denotes greenhouse soil used for agriculture. The Shenyang
    vegetable rotations took place within a field greenhouse, and researchers sampled
    its soil directly. The existing studies examined the response to reductive disinfestation
    at Suzhou and soil temperature under mulch at Santa Maria.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.74d360dcf3
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.74d360dcf3
  locator: Native greenhouse agricultural soil definition, source path and prior graphs.
  summary: The native GOLD leaf Environmental > Terrestrial > Soil > Greenhouse >
    Agricultural land denotes greenhouse soil used for agriculture. The Shenyang vegetable
    rotations took place within a field greenhouse, and researchers sampled its soil
    directly. The existing studies examined the response to reductive disinfestation
    at Suzhou and soil temperature under mulch at Santa Maria.
  snapshot_sha256: e68b9986b4d859492ff40d4101b076758c878a18b7615c07740d8da6fb62e321
  accessed_at: '2026-12-17T11:46:38.850605Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0118371
  locator: Methods and Table 1, Shenyang greenhouse plots in January 2008.
  summary: At Shenyang Agricultural University, three 1.5 m² plots per treatment were
    assigned in a randomized block design within one 400 m² greenhouse vegetable field.
    The same crop rotations were used across all eighteen plots. The study began in
    1988 on sandy loam. In January 2008, five cores from the upper 20 cm of each plot
    were composited into one field sample. After 20 years, soil microbial biomass
    C averaged 175 ± 5.5 mg C kg⁻¹ soil in the unfertilized plots, 175 ± 5.1 under
    moderate urea, 157 ± 10.8 under high urea, and 230 ± 9.2 under compost alone.
    Table 1 reports means ± SD of three plots per treatment. The control and moderate-urea
    groups share letter d, while high urea (e) and compost (a) differ from the control
    at P < 0.05. This extraction-based estimate concerns the aggregate living microbial
    C pool.
  snapshot_sha256: 35c08f3e515741b3e9cdfba51bd4d546c305e4f612f5ad118bd742d209318db4
  accessed_at: '2026-12-17T11:46:38.850605Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0118371
  locator: Figure 5D and Table 2, β-glucosidase activity and treatment tests.
  summary: In Figure 5D, soil β-glucosidase assay activity averaged approximately
    37 in the control, 30 with moderate urea and 11 with high urea, in mg of colorimetric
    product per kg dry soil per hour. The control is labeled b and both urea-only
    bars c (P < 0.05). These are activities assayed in the January 2008 soil samples.
    An in-field carbon decomposition flux or a producing taxon cannot be assigned
    from the assay. The cropped plots are replicates within one greenhouse. Table
    1 sampled three field composites per treatment. The two-way analysis for biomass
    C found manure and N main effects (both P < 0.01) and no significant interaction.
    Figure 5D also plots a higher compost-only activity near 131, but the control
    and compost bars both carry b. The Results narrative describes a significant increase
    under compost. The curated pairwise activity comparison therefore uses the clearer
    urea-only contrast. The caption does not identify its error-bar convention or
    name a pairwise test.
  snapshot_sha256: 120fb3ad82c1a19fbd7d70c037ae6470d6150d64ead96026ae683273abf9df6f
  accessed_at: '2026-12-17T11:46:38.850605Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T084853Z-santa-maria-greenhouse-soil-temperature
  locator: Previous Santa Maria soil mulch and temperature review.
  summary: The Santa Maria review documents soil temperature under surface covers.
    Shenyang adds a distinct twenty-year field intervention and whole-soil biological
    measurements.
  snapshot_sha256: 66ae5a05bf7aa5c96e180c163b7fab99b7476dbab6347de871694bcdc04e7fc9
  accessed_at: '2026-12-17T11:46:38.850605Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__3f57770d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/shenyang-greenhouse-soil-fertilization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/shenyang-greenhouse-soil-fertilization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/shenyang-greenhouse-soil-fertilization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Long-term fertilization alters microbial biomass carbon and β-glucosidase
    activity in greenhouse agricultural soil
  outcome: supported
  summary: At Shenyang Agricultural University, three 1.5 m² plots per treatment were
    assigned in a randomized block design within one 400 m² greenhouse vegetable field.
    The same crop rotations were used across all eighteen plots. The study began in
    1988 on sandy loam. In January 2008, five cores from the upper 20 cm of each plot
    were composited into one field sample. The six treatments included an unfertilized
    control, two urea-only regimes (300 and 600 kg N ha⁻¹), horse manure compost alone
    (75 Mg ha⁻¹), and compost combined with each urea level. This comparison uses
    the control, urea-only and compost-only arms. After 20 years, soil microbial biomass
    C averaged 175 ± 5.5 mg C kg⁻¹ soil in the unfertilized plots, 175 ± 5.1 under
    moderate urea, 157 ± 10.8 under high urea, and 230 ± 9.2 under compost alone.
    Table 1 reports means ± SD of three plots per treatment. The control and moderate-urea
    groups share letter d, while high urea (e) and compost (a) differ from the control
    at P < 0.05. This extraction-based estimate concerns the aggregate living microbial
    C pool. In Figure 5D, soil β-glucosidase assay activity averaged approximately
    37 in the control, 30 with moderate urea and 11 with high urea, in mg of colorimetric
    product per kg dry soil per hour. The control is labeled b and both urea-only
    bars c (P < 0.05). These are activities assayed in the January 2008 soil samples.
    An in-field carbon decomposition flux or a producing taxon cannot be assigned
    from the assay. The cropped plots are replicates within one greenhouse. Table
    1 sampled three field composites per treatment. The two-way analysis for biomass
    C found manure and N main effects (both P < 0.01) and no significant interaction.
    Figure 5D also plots a higher compost-only activity near 131, but the control
    and compost bars both carry b. The Results narrative describes a significant increase
    under compost. The curated pairwise activity comparison therefore uses the clearer
    urea-only contrast. The caption does not identify its error-bar convention or
    name a pairwise test.
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: shenyang-greenhouse-soil-fertilization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The greenhouse agricultural soil record lacks the Shenyang field response
    to long-term fertilization
  description: High urea reduced microbial biomass carbon and measured soil β-glucosidase
    activity relative to unfertilized plots at Shenyang. Moderate urea left biomass
    carbon similar to the control and reduced measured enzyme activity. Compost alone
    increased biomass carbon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add Shenyang field measurements of microbial biomass carbon and soil
    β-glucosidase activity.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing Suzhou and Santa Maria graphs and native agricultural-soil
    definition.
  - Record the 20-year exposure, 0–20 cm compartment and three plot-level composites
    per treatment.
  - Report the moderate-urea null for biomass C and restrict enzyme significance to
    the supported pairwise comparison.
  - Separate the soil assay from in-field decomposition and note the ambiguous compost-only
    activity letters.
  target_ids:
  - habitatmech:GOLD.74d360dcf3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3f57770d.yaml
    role: Authoritative study graph
limitations:
- The cropped plots are replicates within one greenhouse. Table 1 sampled three field
  composites per treatment. The two-way analysis for biomass C found manure and N
  main effects (both P < 0.01) and no significant interaction. Figure 5D also plots
  a higher compost-only activity near 131, but the control and compost bars both carry
  b. The Results narrative describes a significant increase under compost. The curated
  pairwise activity comparison therefore uses the clearer urea-only contrast. The
  caption does not identify its error-bar convention or name a pairwise test.
- The Santa Maria review documents soil temperature under surface covers. Shenyang
  adds a distinct twenty-year field intervention and whole-soil biological measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T084853Z-santa-maria-greenhouse-soil-temperature
  relationship: The Santa Maria review documents soil temperature under surface covers.
    Shenyang adds a distinct twenty-year field intervention and whole-soil biological
    measurements.
```
