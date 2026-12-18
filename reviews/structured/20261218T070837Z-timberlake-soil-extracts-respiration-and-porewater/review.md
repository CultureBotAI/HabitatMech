# Review nitrate treatment contrasts and the sampled gas-flux denominator in Timberlake coastal soil

- Review: 20261218T070837Z-timberlake-soil-extracts-respiration-and-porewater
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:06:25.449789Z
- Finished UTC: 2026-12-18T07:08:37.111710Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 2b gives extractable nitrate-N in the upper 0–5 cm after 112 days. DI cores averaged about 168 mg N per kg soil when drained and 9 when flooded (Tukey a, c). Under complete artificial seawater, the corresponding means were about 96 and 73 (ab, bc), with a shared letter. Thus the printed more-than-tenfold hydrology contrast does not apply to the complete artificial seawater pair. Among the four flooded chemistry arms, the means were about 9, 1, 6 and 73 mg N per kg soil (c, c, c, bc). The investigators estimated each core flux from gas concentrations at the start and end of a one-hour closure. After a baseline visit they sampled on days 7, 14, 21, 28, 42, 56, 70, 82, 100 and 112. The Methods define Figure 4 totals as the sum of emissions across sampled visits. They provide no duration weights for the days between observations. These sums of sampled emissions cannot establish a 112-day mass balance.

## Scope And Provenance

On 26 July 2010, Ardón and colleagues collected fifty 30-cm organic-soil cores from a single restored coastal wetland in North Carolina. Ten cores supplied the initial soil measurements. Each of the remaining forty cores received one water chemistry treatment and one water level, with five cores per combination. Treatments were deionized water (DI), sulfate alone, sulfate-free artificial seawater and complete artificial seawater. Flooded cores had water at or above the soil surface. The drained water table was 20 cm below it. The cores shared a controlled chamber.

Selection: The source path is coastal soil and the investigators directly collected organic soil from the Timberlake Observatory for Wetland Restoration in coastal North Carolina.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 76a986b7e20819f2a357e439675edc83cbb5c710.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b7fb94216a | data/habitats/terrestrial/coastal_soil.yaml | generated | coastal soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b7fb94216a | The native validation passed. |

## Scientific And Domain Assessments

### Hydrology and water chemistry in coastal wetland soil cores, harvested soil, porewater and one-hour closure measurements

graph: concern. Targets: habitatmech:GOLD.b7fb94216a.

After 112 days, the authors measured substrate-induced respiration as CO₂-C released over four hours from a top 0–5 cm soil subsample. Under flooding, DI, sulfate alone, sulfate-free artificial seawater and complete artificial seawater gave approximately 7.3, 8.2, 2.4 and 4.6 µg CO₂-C per g soil per hour (Figure 2c, means ± SE, letters a, a, b, b). Active microbial biomass was an interpretation of this assay. The figure reports CO₂ release per mass of soil and time. In flooded cores Figure 4b shows summed methane emissions of approximately 45, 5, 520 and 175 mg CH₄ per m² under DI, sulfate alone, sulfate-free artificial seawater and complete artificial seawater (letters bc, c, a, ab). The Results give an 88% lower value under sulfate alone and a 300% higher value under complete artificial seawater than under DI. Both groups share a letter with DI. Only sulfate-free artificial seawater differs from DI in this set. The overall hydrology × salt interaction had P = 0.005 (Table 3).

## Findings

### F1: A more-than-tenfold nitrate contrast is generalized across water chemistries and summed gas visits are described as cumulative flux

minor / open / confirmed; issue key: timberlake-soil-extracts-respiration-and-porewater.

Figure 2b shows more than a tenfold drained versus flooded contrast with DI water, but a small difference under complete artificial seawater with overlapping significance letters. Figure 4 uses sums of sampled headspace flux observations and the paper supplies no time weights for the unsampled intervals. Figure 2c directly measures substrate-induced CO₂-C release.

## Recommended Actions And Acceptance Checks

### ACT1

Qualify the nitrate drainage comparison by water chemistry and replace cumulative-gas wording with the measured visit sums. Record the ammonium extract, separate porewater nitrate and measured CO₂-C assay with their original units.

- Inspect native source scope, site and allocation to eight treatments.
- Compare the topsoil and solution measurements, treatment means and figure letters.
- Check the gas closure duration, schedule and sum. Preserve all prior studies and their history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1007/s10533-018-0486-2; Methods, Field site and microcosm set up, Greenhouse gases measurements and Statistical analyses | supports | On 26 July 2010, Ardón and colleagues collected fifty 30-cm organic-soil cores from a single restored coastal wetland in North Carolina. Ten cores supplied the initial soil measurements. Each of the remaining forty cores received one water chemistry treatment and one water level, with five cores per combination. Treatments were deionized water (DI), sulfate alone, sulfate-free artificial seawater and complete artificial seawater. Flooded cores had water at or above the soil surface. The drained water table was 20 cm below it. The cores shared a controlled chamber. The investigators estimated each core flux from gas concentrations at the start and end of a one-hour closure. After a baseline visit they sampled on days 7, 14, 21, 28, 42, 56, 70, 82, 100 and 112. The Methods define Figure 4 totals as the sum of emissions across sampled visits. They provide no duration weights for the days between observations. These sums of sampled emissions cannot establish a 112-day mass balance. |
| E2 | DOI:10.1007/s10533-018-0486-2; Figure 2a–c and caption, solid-soil extracts and respiration assay at 112 days | supports | Figure 2b gives extractable nitrate-N in the upper 0–5 cm after 112 days. DI cores averaged about 168 mg N per kg soil when drained and 9 when flooded (Tukey a, c). Under complete artificial seawater, the corresponding means were about 96 and 73 (ab, bc), with a shared letter. Thus the printed more-than-tenfold hydrology contrast does not apply to the complete artificial seawater pair. Among the four flooded chemistry arms, the means were about 9, 1, 6 and 73 mg N per kg soil (c, c, c, bc). After 112 days, the authors measured substrate-induced respiration as CO₂-C released over four hours from a top 0–5 cm soil subsample. Under flooding, DI, sulfate alone, sulfate-free artificial seawater and complete artificial seawater gave approximately 7.3, 8.2, 2.4 and 4.6 µg CO₂-C per g soil per hour (Figure 2c, means ± SE, letters a, a, b, b). Active microbial biomass was an interpretation of this assay. The figure reports CO₂ release per mass of soil and time. |
| E3 | DOI:10.1007/s10533-018-0486-2; Tables 1 and 2 with Results, Soil solution responses; dissolved and solid phases | supports | The investigators sampled soil solution from 15-cm piezometers repeatedly. Across the flooded series, the Results give a mean of 5.28 mg nitrate-N per L for complete artificial seawater versus 0.16 mg per L for the other three water chemistries combined. Among drained cores, the two sulfate-containing water treatments averaged 20.0 versus 1.79 mg nitrate-N per L for the two treatments without sulfate. Table 1 gives P = 0.03 for the full hydrology × salt × sulfate interaction. The concentrations refer to porewater and have a volume denominator. |
| E4 | DOI:10.1007/s10533-018-0486-2; Figure 4 and Table 3, gases, Tukey groups and hydrology × salt interaction | supports | In flooded cores Figure 4b shows summed methane emissions of approximately 45, 5, 520 and 175 mg CH₄ per m² under DI, sulfate alone, sulfate-free artificial seawater and complete artificial seawater (letters bc, c, a, ab). The Results give an 88% lower value under sulfate alone and a 300% higher value under complete artificial seawater than under DI. Both groups share a letter with DI. Only sulfate-free artificial seawater differs from DI in this set. The overall hydrology × salt interaction had P = 0.005 (Table 3). Table 3 reports a hydrology × salt interaction for the sums of one-hour nitrous oxide measurements (P = 0.01). Figure 4c shows increases from about 2.6 to 6.85 mg N₂O per m² in drained DI versus complete artificial seawater and decreases from about 5.7 to 1.6 in the flooded pair. Both pairs share a Tukey letter. The authors report +160% and −72%, respectively, and identify both within-water-level comparisons as nonsignificant. |

## Limits And Additional Notes

- The intact cores came from one coastal wetland. Chamber headspace, 15-cm porewater and harvested topsoil were measured separately. Substrate-induced CO₂ release estimates an assay response. Extrapolation of gas emissions between sampling dates requires a time-integration rule.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T070837Z-timberlake-soil-extracts-respiration-and-porewater
kind: record
repository: CultureBotAI/HabitatMech
title: Review nitrate treatment contrasts and the sampled gas-flux denominator in
  Timberlake coastal soil
started_at: '2026-12-18T07:06:25.449789Z'
finished_at: '2026-12-18T07:08:37.111710Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original field and laboratory design, figure axes
    and Tukey letters, measured media and sums of closure observations. A second reader
    verified the soil extracts, porewater distinction and flooded methane contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 2b gives extractable nitrate-N in the upper 0–5 cm after 112 days.
  DI cores averaged about 168 mg N per kg soil when drained and 9 when flooded (Tukey
  a, c). Under complete artificial seawater, the corresponding means were about 96
  and 73 (ab, bc), with a shared letter. Thus the printed more-than-tenfold hydrology
  contrast does not apply to the complete artificial seawater pair. Among the four
  flooded chemistry arms, the means were about 9, 1, 6 and 73 mg N per kg soil (c,
  c, c, bc). The investigators estimated each core flux from gas concentrations at
  the start and end of a one-hour closure. After a baseline visit they sampled on
  days 7, 14, 21, 28, 42, 56, 70, 82, 100 and 112. The Methods define Figure 4 totals
  as the sum of emissions across sampled visits. They provide no duration weights
  for the days between observations. These sums of sampled emissions cannot establish
  a 112-day mass balance.
source:
  git_revision: 76a986b7e20819f2a357e439675edc83cbb5c710
  state: git_commit
  inputs:
  - path: curation/causal_graphs/coastal_soil.yaml
    sha256: 3a220e49ffb5efe267c065e6dbab4a8962650da121d5d0b41ea5a3b908ea4521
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
  - path: data/habitats/terrestrial/coastal_soil.yaml
    sha256: fe890555a3282e039859c3ed9f573059e3aa9a2bcd7fc2e21ffc419670818fa2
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
  - path: reviews/structured/20261217T224846Z-timberlake-coastal-soil-hydrology-and-saltwater-gas-flux/review.yaml
    sha256: a506f8c430f89cbafde117658949bf4e0e4838dd6593aab126581876715be861
    role: context
  - path: reviews/structured/20261218T003135Z-muddy-creek-coastal-soil-efflux-original-data/review.yaml
    sha256: 127c649bd0d8de3074894eea65483803e40d9bdc6b8f38db239509b5a6b43bc8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b7fb94216a
  label: coastal soil
  path: data/habitats/terrestrial/coastal_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
scope:
  description: On 26 July 2010, Ardón and colleagues collected fifty 30-cm organic-soil
    cores from a single restored coastal wetland in North Carolina. Ten cores supplied
    the initial soil measurements. Each of the remaining forty cores received one
    water chemistry treatment and one water level, with five cores per combination.
    Treatments were deionized water (DI), sulfate alone, sulfate-free artificial seawater
    and complete artificial seawater. Flooded cores had water at or above the soil
    surface. The drained water table was 20 cm below it. The cores shared a controlled
    chamber.
  selection: The source path is coastal soil and the investigators directly collected
    organic soil from the Timberlake Observatory for Wetland Restoration in coastal
    North Carolina.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b7fb94216a
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1007/s10533-018-0486-2
  locator: Methods, Field site and microcosm set up, Greenhouse gases measurements
    and Statistical analyses
  summary: On 26 July 2010, Ardón and colleagues collected fifty 30-cm organic-soil
    cores from a single restored coastal wetland in North Carolina. Ten cores supplied
    the initial soil measurements. Each of the remaining forty cores received one
    water chemistry treatment and one water level, with five cores per combination.
    Treatments were deionized water (DI), sulfate alone, sulfate-free artificial seawater
    and complete artificial seawater. Flooded cores had water at or above the soil
    surface. The drained water table was 20 cm below it. The cores shared a controlled
    chamber. The investigators estimated each core flux from gas concentrations at
    the start and end of a one-hour closure. After a baseline visit they sampled on
    days 7, 14, 21, 28, 42, 56, 70, 82, 100 and 112. The Methods define Figure 4 totals
    as the sum of emissions across sampled visits. They provide no duration weights
    for the days between observations. These sums of sampled emissions cannot establish
    a 112-day mass balance.
  snapshot_sha256: 0c99ce275b3117d943698bc8dafccf95ee161c94beec0c451ccf1c2d06e04e30
  accessed_at: '2026-12-18T07:08:37.111710Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s10533-018-0486-2
  locator: Figure 2a–c and caption, solid-soil extracts and respiration assay at 112
    days
  summary: Figure 2b gives extractable nitrate-N in the upper 0–5 cm after 112 days.
    DI cores averaged about 168 mg N per kg soil when drained and 9 when flooded (Tukey
    a, c). Under complete artificial seawater, the corresponding means were about
    96 and 73 (ab, bc), with a shared letter. Thus the printed more-than-tenfold hydrology
    contrast does not apply to the complete artificial seawater pair. Among the four
    flooded chemistry arms, the means were about 9, 1, 6 and 73 mg N per kg soil (c,
    c, c, bc). After 112 days, the authors measured substrate-induced respiration
    as CO₂-C released over four hours from a top 0–5 cm soil subsample. Under flooding,
    DI, sulfate alone, sulfate-free artificial seawater and complete artificial seawater
    gave approximately 7.3, 8.2, 2.4 and 4.6 µg CO₂-C per g soil per hour (Figure
    2c, means ± SE, letters a, a, b, b). Active microbial biomass was an interpretation
    of this assay. The figure reports CO₂ release per mass of soil and time.
  snapshot_sha256: 9ffe18ff01d8c10cb33825fb8daff79bd755aa1e918e1744049460e99bcecb5b
  accessed_at: '2026-12-18T07:08:37.111710Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s10533-018-0486-2
  locator: Tables 1 and 2 with Results, Soil solution responses; dissolved and solid
    phases
  summary: The investigators sampled soil solution from 15-cm piezometers repeatedly.
    Across the flooded series, the Results give a mean of 5.28 mg nitrate-N per L
    for complete artificial seawater versus 0.16 mg per L for the other three water
    chemistries combined. Among drained cores, the two sulfate-containing water treatments
    averaged 20.0 versus 1.79 mg nitrate-N per L for the two treatments without sulfate.
    Table 1 gives P = 0.03 for the full hydrology × salt × sulfate interaction. The
    concentrations refer to porewater and have a volume denominator.
  snapshot_sha256: 2ad4aacb4d7fa1f9b03e79a5bf340be3bd676f5b7b7234514425ea286f9de283
  accessed_at: '2026-12-18T07:08:37.111710Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s10533-018-0486-2
  locator: Figure 4 and Table 3, gases, Tukey groups and hydrology × salt interaction
  summary: In flooded cores Figure 4b shows summed methane emissions of approximately
    45, 5, 520 and 175 mg CH₄ per m² under DI, sulfate alone, sulfate-free artificial
    seawater and complete artificial seawater (letters bc, c, a, ab). The Results
    give an 88% lower value under sulfate alone and a 300% higher value under complete
    artificial seawater than under DI. Both groups share a letter with DI. Only sulfate-free
    artificial seawater differs from DI in this set. The overall hydrology × salt
    interaction had P = 0.005 (Table 3). Table 3 reports a hydrology × salt interaction
    for the sums of one-hour nitrous oxide measurements (P = 0.01). Figure 4c shows
    increases from about 2.6 to 6.85 mg N₂O per m² in drained DI versus complete artificial
    seawater and decreases from about 5.7 to 1.6 in the flooded pair. Both pairs share
    a Tukey letter. The authors report +160% and −72%, respectively, and identify
    both within-water-level comparisons as nonsignificant.
  snapshot_sha256: d278b5b591099f424f76aa572c2c58ccb39bfca450168b7128e5fef416085305
  accessed_at: '2026-12-18T07:08:37.111710Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/coastal_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/timberlake-soil-extracts-respiration-and-porewater/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/timberlake-soil-extracts-respiration-and-porewater/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/timberlake-soil-extracts-respiration-and-porewater/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Hydrology and water chemistry in coastal wetland soil cores, harvested soil,
    porewater and one-hour closure measurements
  outcome: concern
  summary: After 112 days, the authors measured substrate-induced respiration as CO₂-C
    released over four hours from a top 0–5 cm soil subsample. Under flooding, DI,
    sulfate alone, sulfate-free artificial seawater and complete artificial seawater
    gave approximately 7.3, 8.2, 2.4 and 4.6 µg CO₂-C per g soil per hour (Figure
    2c, means ± SE, letters a, a, b, b). Active microbial biomass was an interpretation
    of this assay. The figure reports CO₂ release per mass of soil and time. In flooded
    cores Figure 4b shows summed methane emissions of approximately 45, 5, 520 and
    175 mg CH₄ per m² under DI, sulfate alone, sulfate-free artificial seawater and
    complete artificial seawater (letters bc, c, a, ab). The Results give an 88% lower
    value under sulfate alone and a 300% higher value under complete artificial seawater
    than under DI. Both groups share a letter with DI. Only sulfate-free artificial
    seawater differs from DI in this set. The overall hydrology × salt interaction
    had P = 0.005 (Table 3).
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: timberlake-soil-extracts-respiration-and-porewater
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A more-than-tenfold nitrate contrast is generalized across water chemistries
    and summed gas visits are described as cumulative flux
  description: Figure 2b shows more than a tenfold drained versus flooded contrast
    with DI water, but a small difference under complete artificial seawater with
    overlapping significance letters. Figure 4 uses sums of sampled headspace flux
    observations and the paper supplies no time weights for the unsampled intervals.
    Figure 2c directly measures substrate-induced CO₂-C release.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Qualify the nitrate drainage comparison by water chemistry and replace
    cumulative-gas wording with the measured visit sums. Record the ammonium extract,
    separate porewater nitrate and measured CO₂-C assay with their original units.
  finding_ids:
  - F1
  acceptance_checks:
  - Inspect native source scope, site and allocation to eight treatments.
  - Compare the topsoil and solution measurements, treatment means and figure letters.
  - Check the gas closure duration, schedule and sum. Preserve all prior studies and
    their history.
  target_ids:
  - habitatmech:GOLD.b7fb94216a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coastal_soil.yaml
    role: Authoritative study graph
limitations:
- The intact cores came from one coastal wetland. Chamber headspace, 15-cm porewater
  and harvested topsoil were measured separately. Substrate-induced CO₂ release estimates
  an assay response. Extrapolation of gas emissions between sampling dates requires
  a time-integration rule.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T224846Z-timberlake-coastal-soil-hydrology-and-saltwater-gas-flux
  relationship: Checks water-chemistry specificity, gas sums and material denominators
    in the same Timberlake core experiment.
```
