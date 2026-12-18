# Review surface CO₂ exchange and mineral-soil microbial biomass in the Gigante litter experiment

- Review: 20261218T063559Z-gigante-litter-transfer-soil-flux-and-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:34:08.536335Z
- Finished UTC: 2026-12-18T06:35:59.057855Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors detected no litter-treatment response during 2003. From May 2004 through July 2007, litter addition plots averaged 43% above ambient controls. In May 2004 the addition and control flux means were approximately 340 and 200 mg CO₂–C m⁻² h⁻¹; in May 2007 they were approximately 343 and 210. In Figure 2 each month uses its own mean control flux. The authors reported increases of 69% and 64%, both marked P &lt; 0.05 in those two months. In ambient, added and removed litter treatments, Figure 4a shows approximately 910, 840 and 700 µg microbial biomass C per g dry soil in August 2004. The removal treatment has a different letter from the two other groups (a, a, b), and Results report P = 0.011. In June 2006 the same order gives approximately 1,240, 1,260 and 1,120 µg C/g. Figure 4b shows no significance letters for microbial C at that visit. The authors found no significant addition effect on C in either year.

## Scope And Provenance

At one old-growth tropical forest on the Gigante Peninsula in Panama, 15 plots measuring 45 × 45 m were allocated by stratified randomization to litter addition, removal or ambient control. Each treatment had five plots. Starting in January 2003, the investigators raked and transferred litter monthly from removal plots to addition plots. The forest floor retained its assigned treatment between measurement visits.

Selection: The original GOLD material is tropical forest soil. The field plots were in old-growth tropical forest on the Gigante Peninsula in Panama.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c26e291c5dfcc73f19892d777acf2af9987ea49c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.afbd4f90f7 | data/habitats/terrestrial/tropical_forest_soil.yaml | generated | tropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |

## Scientific And Domain Assessments

### Surface CO₂ efflux and separately assayed mineral-soil biomass C and N

graph: concern. Targets: habitatmech:GOLD.afbd4f90f7.

Four collars per plot measured surface CO₂ efflux over exposed mineral soil; leaf litter was briefly lifted and replaced. The measurements retained respiration from roots and microorganisms and exchange of CO₂ from the soil profile. The first series used one chamber system and the later series used larger adjacent collars and another chamber system. Visits took place during the day on 1–3 days in selected months. The plot mean is the replicate. The graph reports the measured flux in mg CO₂–C m⁻² h⁻¹. Annual seasonal extrapolations and proposed priming of older soil carbon are separate calculations. The right-hand axis of Figure 4 gives approximately 182, 164 and 128 µg microbial biomass N per g dry soil in August 2004, and 185, 181 and 164 in June 2006, in ambient, addition and removal order. In both years the letters are a, a, b and the addition treatment had no detected effect. Results report removal P = 0.003 in 2004 and P = 0.006 in 2006. The printed percentage decreases for removal, 23% and 18%, differ from the roughly 30% and 11% calculated from the plotted N means.

## Findings

### F1: A surface gas flux is represented as a biological process and the separately measured soil biomass responses are absent

minor / open / confirmed; issue key: gigante-litter-transfer-soil-flux-and-biomass.

The chamber cannot allocate the observed surface flux to roots, microbial respiration, the applied litter or an individual native soil carbon pool. The gas visits and the separate biomass collections cannot establish microbial biomass as the mediator of a treatment response. Figure 4 provides two date-specific mineral-soil measurements with distinct tests.

## Recommended Actions And Acceptance Checks

### ACT1

Represent total chamber CO₂–C efflux as a measured soil-surface flux and add the directly supported responses of August 2004 biomass C and both dates of biomass N to litter removal.

- Check the plot allocation, units, temporal controls and significance marks of Figures 1 and 2.
- Compare each biomass endpoint with its same-date control and distinguish the June 2006 biomass C null.
- Verify that the Qiao and Cordillera studies, frozen inputs and prior history persist.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | PMID:18074023; Materials and Methods and Results, Gigante Peninsula litter manipulation | supports | At one old-growth tropical forest on the Gigante Peninsula in Panama, 15 plots measuring 45 × 45 m were allocated by stratified randomization to litter addition, removal or ambient control. Each treatment had five plots. Starting in January 2003, the investigators raked and transferred litter monthly from removal plots to addition plots. The forest floor retained its assigned treatment between measurement visits. Four additional 0–10 cm cores were combined per plot at each sampling date. The authors estimated microbial biomass C and N from the difference between fumigated and unfumigated extracts and reported the concentrations per gram of oven-dry mineral soil. The two soil collections were August 2004 and June 2006. Figure 4 bars are means ± SE from five plots per treatment. The authors applied one-way ANOVA separately by year and used Fisher’s LSD for treatment comparisons. |
| E2 | PMID:18074023; Figure 1, chamber flux time series | supports | Four collars per plot measured surface CO₂ efflux over exposed mineral soil; leaf litter was briefly lifted and replaced. The measurements retained respiration from roots and microorganisms and exchange of CO₂ from the soil profile. The first series used one chamber system and the later series used larger adjacent collars and another chamber system. Visits took place during the day on 1–3 days in selected months. The plot mean is the replicate. The graph reports the measured flux in mg CO₂–C m⁻² h⁻¹. Annual seasonal extrapolations and proposed priming of older soil carbon are separate calculations. |
| E3 | PMID:18074023; Figure 2, month-matched addition and removal contrasts | supports | The authors detected no litter-treatment response during 2003. From May 2004 through July 2007, litter addition plots averaged 43% above ambient controls. In May 2004 the addition and control flux means were approximately 340 and 200 mg CO₂–C m⁻² h⁻¹; in May 2007 they were approximately 343 and 210. In Figure 2 each month uses its own mean control flux. The authors reported increases of 69% and 64%, both marked P &lt; 0.05 in those two months. The removal treatment averaged 20% below the controls from May 2004 through July 2007. In May 2004 the removal and control means were approximately 169 and 200 mg CO₂–C m⁻² h⁻¹. In May 2007 they were approximately 151 and 210. Figure 2 marks the removal difference in May 2007 and June 2006 (P &lt; 0.05). The May 2004 removal contrast has no significance mark. |
| E4 | PMID:18074023; Figure 4a–b, mineral-soil microbial biomass C and N | supports | In ambient, added and removed litter treatments, Figure 4a shows approximately 910, 840 and 700 µg microbial biomass C per g dry soil in August 2004. The removal treatment has a different letter from the two other groups (a, a, b), and Results report P = 0.011. In June 2006 the same order gives approximately 1,240, 1,260 and 1,120 µg C/g. Figure 4b shows no significance letters for microbial C at that visit. The authors found no significant addition effect on C in either year. The right-hand axis of Figure 4 gives approximately 182, 164 and 128 µg microbial biomass N per g dry soil in August 2004, and 185, 181 and 164 in June 2006, in ambient, addition and removal order. In both years the letters are a, a, b and the addition treatment had no detected effect. Results report removal P = 0.003 in 2004 and P = 0.006 in 2006. The printed percentage decreases for removal, 23% and 18%, differ from the roughly 30% and 11% calculated from the plotted N means. |

## Limits And Additional Notes

- The chamber cannot allocate the observed surface flux to roots, microbial respiration, the applied litter or an individual native soil carbon pool. The gas visits and the separate biomass collections cannot establish microbial biomass as the mediator of a treatment response.
- The nitrogen percentages in the written Results differ from ratios of the Figure 4 means. Approximate values and the authors’ significance letters are retained separately.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T063559Z-gigante-litter-transfer-soil-flux-and-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Review surface CO₂ exchange and mineral-soil microbial biomass in the Gigante
  litter experiment
started_at: '2026-12-18T06:34:08.536335Z'
finished_at: '2026-12-18T06:35:59.057855Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the authors’ field design and original figures and independently
    checked the plotted axes, comparisons and treatment letters with a second reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The authors detected no litter-treatment response during 2003. From May 2004
  through July 2007, litter addition plots averaged 43% above ambient controls. In
  May 2004 the addition and control flux means were approximately 340 and 200 mg CO₂–C
  m⁻² h⁻¹; in May 2007 they were approximately 343 and 210. In Figure 2 each month
  uses its own mean control flux. The authors reported increases of 69% and 64%, both
  marked P < 0.05 in those two months. In ambient, added and removed litter treatments,
  Figure 4a shows approximately 910, 840 and 700 µg microbial biomass C per g dry
  soil in August 2004. The removal treatment has a different letter from the two other
  groups (a, a, b), and Results report P = 0.011. In June 2006 the same order gives
  approximately 1,240, 1,260 and 1,120 µg C/g. Figure 4b shows no significance letters
  for microbial C at that visit. The authors found no significant addition effect
  on C in either year.
source:
  git_revision: c26e291c5dfcc73f19892d777acf2af9987ea49c
  state: git_commit
  inputs:
  - path: curation/causal_graphs/tropical_forest_soil.yaml
    sha256: eb98c493c1dcd227faf31f5f5d4303b19eaba835c232cb00b095cb29ba39f5ef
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
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: 950bce554f0bc764909346fd06409aa6c7636c211270fc82c53048f089e05149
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
  - path: reviews/structured/20261215T224000Z-gigante-tropical-soil-litter/review.yaml
    sha256: 5a332ccf603bf0b662962dd0af1dbd7f693582e943a23502d47c254e327bd30b
    role: context
  - path: reviews/structured/20261217T111726Z-cordillera-field-measurement-types/review.yaml
    sha256: 5aa5140d5fe6b66b5838b00ec43c02c8abd4cce142add2cc6e257adce6f641a8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.afbd4f90f7
  label: tropical forest soil
  path: data/habitats/terrestrial/tropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: At one old-growth tropical forest on the Gigante Peninsula in Panama,
    15 plots measuring 45 × 45 m were allocated by stratified randomization to litter
    addition, removal or ambient control. Each treatment had five plots. Starting
    in January 2003, the investigators raked and transferred litter monthly from removal
    plots to addition plots. The forest floor retained its assigned treatment between
    measurement visits.
  selection: The original GOLD material is tropical forest soil. The field plots were
    in old-growth tropical forest on the Gigante Peninsula in Panama.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.afbd4f90f7
evidence:
- evidence_id: E1
  kind: primary_source
  reference: PMID:18074023
  locator: Materials and Methods and Results, Gigante Peninsula litter manipulation
  summary: At one old-growth tropical forest on the Gigante Peninsula in Panama, 15
    plots measuring 45 × 45 m were allocated by stratified randomization to litter
    addition, removal or ambient control. Each treatment had five plots. Starting
    in January 2003, the investigators raked and transferred litter monthly from removal
    plots to addition plots. The forest floor retained its assigned treatment between
    measurement visits. Four additional 0–10 cm cores were combined per plot at each
    sampling date. The authors estimated microbial biomass C and N from the difference
    between fumigated and unfumigated extracts and reported the concentrations per
    gram of oven-dry mineral soil. The two soil collections were August 2004 and June
    2006. Figure 4 bars are means ± SE from five plots per treatment. The authors
    applied one-way ANOVA separately by year and used Fisher’s LSD for treatment comparisons.
  snapshot_sha256: 287e195423cb8322c679907da8237c22e79c126bffb1be24c35bb3c92a28efa9
  accessed_at: '2026-12-18T06:35:59.057855Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:18074023
  locator: Figure 1, chamber flux time series
  summary: Four collars per plot measured surface CO₂ efflux over exposed mineral
    soil; leaf litter was briefly lifted and replaced. The measurements retained respiration
    from roots and microorganisms and exchange of CO₂ from the soil profile. The first
    series used one chamber system and the later series used larger adjacent collars
    and another chamber system. Visits took place during the day on 1–3 days in selected
    months. The plot mean is the replicate. The graph reports the measured flux in
    mg CO₂–C m⁻² h⁻¹. Annual seasonal extrapolations and proposed priming of older
    soil carbon are separate calculations.
  snapshot_sha256: 90c002fa582480a9b1c8abc3da8c0a3025be9ccbfa08cf2842eb35f55fa18d72
  accessed_at: '2026-12-18T06:35:59.057855Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:18074023
  locator: Figure 2, month-matched addition and removal contrasts
  summary: The authors detected no litter-treatment response during 2003. From May
    2004 through July 2007, litter addition plots averaged 43% above ambient controls.
    In May 2004 the addition and control flux means were approximately 340 and 200
    mg CO₂–C m⁻² h⁻¹; in May 2007 they were approximately 343 and 210. In Figure 2
    each month uses its own mean control flux. The authors reported increases of 69%
    and 64%, both marked P < 0.05 in those two months. The removal treatment averaged
    20% below the controls from May 2004 through July 2007. In May 2004 the removal
    and control means were approximately 169 and 200 mg CO₂–C m⁻² h⁻¹. In May 2007
    they were approximately 151 and 210. Figure 2 marks the removal difference in
    May 2007 and June 2006 (P < 0.05). The May 2004 removal contrast has no significance
    mark.
  snapshot_sha256: 6a218904e988f3571dc3cd20b1ac26733d5e254e6d637b6007456a3ae9563245
  accessed_at: '2026-12-18T06:35:59.057855Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: PMID:18074023
  locator: Figure 4a–b, mineral-soil microbial biomass C and N
  summary: In ambient, added and removed litter treatments, Figure 4a shows approximately
    910, 840 and 700 µg microbial biomass C per g dry soil in August 2004. The removal
    treatment has a different letter from the two other groups (a, a, b), and Results
    report P = 0.011. In June 2006 the same order gives approximately 1,240, 1,260
    and 1,120 µg C/g. Figure 4b shows no significance letters for microbial C at that
    visit. The authors found no significant addition effect on C in either year. The
    right-hand axis of Figure 4 gives approximately 182, 164 and 128 µg microbial
    biomass N per g dry soil in August 2004, and 185, 181 and 164 in June 2006, in
    ambient, addition and removal order. In both years the letters are a, a, b and
    the addition treatment had no detected effect. Results report removal P = 0.003
    in 2004 and P = 0.006 in 2006. The printed percentage decreases for removal, 23%
    and 18%, differ from the roughly 30% and 11% calculated from the plotted N means.
  snapshot_sha256: 0ef4da3a944859ef7aafb0257fab19e9c79d7db391ecf29d85106605face463d
  accessed_at: '2026-12-18T06:35:59.057855Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/gigante-litter-transfer-soil-flux-and-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/gigante-litter-transfer-soil-flux-and-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/gigante-litter-transfer-soil-flux-and-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Surface CO₂ efflux and separately assayed mineral-soil biomass C and N
  outcome: concern
  summary: Four collars per plot measured surface CO₂ efflux over exposed mineral
    soil; leaf litter was briefly lifted and replaced. The measurements retained respiration
    from roots and microorganisms and exchange of CO₂ from the soil profile. The first
    series used one chamber system and the later series used larger adjacent collars
    and another chamber system. Visits took place during the day on 1–3 days in selected
    months. The plot mean is the replicate. The graph reports the measured flux in
    mg CO₂–C m⁻² h⁻¹. Annual seasonal extrapolations and proposed priming of older
    soil carbon are separate calculations. The right-hand axis of Figure 4 gives approximately
    182, 164 and 128 µg microbial biomass N per g dry soil in August 2004, and 185,
    181 and 164 in June 2006, in ambient, addition and removal order. In both years
    the letters are a, a, b and the addition treatment had no detected effect. Results
    report removal P = 0.003 in 2004 and P = 0.006 in 2006. The printed percentage
    decreases for removal, 23% and 18%, differ from the roughly 30% and 11% calculated
    from the plotted N means.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: gigante-litter-transfer-soil-flux-and-biomass
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: A surface gas flux is represented as a biological process and the separately
    measured soil biomass responses are absent
  description: The chamber cannot allocate the observed surface flux to roots, microbial
    respiration, the applied litter or an individual native soil carbon pool. The
    gas visits and the separate biomass collections cannot establish microbial biomass
    as the mediator of a treatment response. Figure 4 provides two date-specific mineral-soil
    measurements with distinct tests.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent total chamber CO₂–C efflux as a measured soil-surface flux
    and add the directly supported responses of August 2004 biomass C and both dates
    of biomass N to litter removal.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the plot allocation, units, temporal controls and significance marks of
    Figures 1 and 2.
  - Compare each biomass endpoint with its same-date control and distinguish the June
    2006 biomass C null.
  - Verify that the Qiao and Cordillera studies, frozen inputs and prior history persist.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The chamber cannot allocate the observed surface flux to roots, microbial respiration,
  the applied litter or an individual native soil carbon pool. The gas visits and
  the separate biomass collections cannot establish microbial biomass as the mediator
  of a treatment response.
- The nitrogen percentages in the written Results differ from ratios of the Figure
  4 means. Approximate values and the authors’ significance letters are retained separately.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T224000Z-gigante-tropical-soil-litter
  relationship: Revisits the same field experiment, its chamber flux and additional
    mineral-soil measurements.
```
