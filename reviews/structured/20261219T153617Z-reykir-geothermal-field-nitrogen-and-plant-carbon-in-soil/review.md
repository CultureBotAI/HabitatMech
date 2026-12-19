# Plant-derived carbon in grassland soil microbial biomass across geothermal warming at Reykir

- Review: 20261219T153617Z-reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T15:34:09.241552Z
- Finished UTC: 2026-12-19T15:36:17.603173Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Excess carbon-13 in soil microbial biomass increased along the natural geothermal warming gradient at Reykir. Nitrogen addition had no detected effect on microbial tracer recovery. The observations follow recent plant carbon in the upper 7 cm of grassland soil.

## Scope And Provenance

Follow recent plant carbon into the measured microbial biomass pool in Reykir grassland soil. Compare the natural thermal gradient with the assigned nitrogen addition.

Selection: The primary study identifies the Reykir geothermal warming site, its grassland Brown Andosol and the sampled soil horizon. PREGO supplies a broader source mapping with one taxon association; it does not identify a plot or an organism in this tracer experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9fd5395b85dc732655ab938301f2967075e90a7a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001851 | data/habitats/other/geothermally_active_field.yaml | generated | geothermally active field |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001851 | The native validation passed. |
| overlay | passed | True | ENVO:01001851 | The native validation passed. |
| strict | passed | True | ENVO:01001851 | The native validation passed. |

## Scientific And Domain Assessments

### Recent plant carbon in microbial biomass of geothermal field soil

evidence: supported. Targets: ENVO:01001851.

At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received added nitrogen since 2017 and seven remained unfertilized. The researchers selected plots with similar temperatures for the two groups. They lacked measurements from before the earthquake. The investigators traced carbon recently fixed by the vegetation into microbial biomass in the upper 7 cm of field soil. They measured natural isotope abundance before labeling and sampled the same plots immediately after labeling and on days 1, 3, 6 and 10. The biomass estimate used the difference between fumigated and unfumigated soil extracts. Absolute recovery was expressed in mg excess ¹³C per square metre and relative recovery as a percentage of the excess initially incorporated into shoots. Figure 2 and the Results report higher absolute and relative excess ¹³C in microbial biomass along the natural warming gradient (t = 2.9, df = 50, P &lt; 0.05). Individual plot observations and smoothed curves summarize repeated dates. The 50 degrees of freedom do not represent 50 independent geothermal fields. The tracer measures incorporation of recently fixed plant carbon into a soil microbial pool. The deposited 13C_allocation worksheet reports relative microbial-biomass recovery in column Rel_Cmic. On day 1, unfertilized plots 1 and 7 at ambient and +6.1 °C had 0.00014% and 0.10716% of the initial shoot label in microbial biomass. On day 10 the same plots had 0.01514% and 0.06758%. These individual observations illustrate within-site variation; the reported warming test uses the broader plot series. Adding nitrogen to seven plots had no detected main effect on microbial-biomass ¹³C recovery and no detected interaction with the warming gradient. Both absolute and relative excess were considered. In fine roots the increase under added nitrogen had t = 2.3, df = 49, P &lt; 0.05. Root recovery and soil microbial recovery were measured in distinct pools. Recoveries of excess ¹³C in the separately measured soil extractable organic-carbon pool showed no detected effect of warming and nitrogen together. The relative denominator was again the initial shoot tracer. The structural equation model considered additional indirect paths among measured pools; the time series does not directly establish those transfers.

## Findings

### F1: The Reykir graph measures soil water and lacks the field microbial tracer comparison

minor / open / confirmed; issue key: reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil.

At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received added nitrogen since 2017 and seven remained unfertilized. The researchers selected plots with similar temperatures for the two groups. They lacked measurements from before the earthquake. The investigators traced carbon recently fixed by the vegetation into microbial biomass in the upper 7 cm of field soil. They measured natural isotope abundance before labeling and sampled the same plots immediately after labeling and on days 1, 3, 6 and 10. The biomass estimate used the difference between fumigated and unfumigated soil extracts. Absolute recovery was expressed in mg excess ¹³C per square metre and relative recovery as a percentage of the excess initially incorporated into shoots. Figure 2 and the Results report higher absolute and relative excess ¹³C in microbial biomass along the natural warming gradient (t = 2.9, df = 50, P &lt; 0.05). Individual plot observations and smoothed curves summarize repeated dates. The 50 degrees of freedom do not represent 50 independent geothermal fields. The tracer measures incorporation of recently fixed plant carbon into a soil microbial pool. The deposited 13C_allocation worksheet reports relative microbial-biomass recovery in column Rel_Cmic. On day 1, unfertilized plots 1 and 7 at ambient and +6.1 °C had 0.00014% and 0.10716% of the initial shoot label in microbial biomass. On day 10 the same plots had 0.01514% and 0.06758%. These individual observations illustrate within-site variation; the reported warming test uses the broader plot series. Adding nitrogen to seven plots had no detected main effect on microbial-biomass ¹³C recovery and no detected interaction with the warming gradient. Both absolute and relative excess were considered. In fine roots the increase under added nitrogen had t = 2.3, df = 49, P &lt; 0.05. Root recovery and soil microbial recovery were measured in distinct pools. Recoveries of excess ¹³C in the separately measured soil extractable organic-carbon pool showed no detected effect of warming and nitrogen together. The relative denominator was again the initial shoot tracer. The structural equation model considered additional indirect paths among measured pools; the time series does not directly establish those transfers.

## Recommended Actions And Acceptance Checks

### ACT1

Add the direct field tracer measurements in Reykir grassland soil with the nitrogen treatment results and the plot-specific source data.

- Compare the two sets of seven field plots and the five repeated dates with the original Methods.
- Read Figure 2 and Table S figures for the soil layer, isotope denominators and nitrogen result.
- Verify individual plot observations against the original allocation worksheet.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/geothermally_active_field.yaml; Native identity and source attestation | supports | The primary study identifies the Reykir geothermal warming site, its grassland Brown Andosol and the sampled soil horizon. PREGO supplies a broader source mapping with one taxon association; it does not identify a plot or an organism in this tracer experiment. |
| E2 | https://doi.org/10.1111/gcb.16851; Methods §2.1, experimental site and plots, and Fig. S2 | supports | At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received added nitrogen since 2017 and seven remained unfertilized. The researchers selected plots with similar temperatures for the two groups. They lacked measurements from before the earthquake. |
| E3 | https://doi.org/10.1111/gcb.16851; Methods §§2.2–2.5 and Figure 2 | supports | The investigators traced carbon recently fixed by the vegetation into microbial biomass in the upper 7 cm of field soil. They measured natural isotope abundance before labeling and sampled the same plots immediately after labeling and on days 1, 3, 6 and 10. The biomass estimate used the difference between fumigated and unfumigated soil extracts. Absolute recovery was expressed in mg excess ¹³C per square metre and relative recovery as a percentage of the excess initially incorporated into shoots. |
| E4 | https://doi.org/10.1111/gcb.16851; Results §3.2, Figure 2a–b fourth row | supports | Figure 2 and the Results report higher absolute and relative excess ¹³C in microbial biomass along the natural warming gradient (t = 2.9, df = 50, P &lt; 0.05). Individual plot observations and smoothed curves summarize repeated dates. The 50 degrees of freedom do not represent 50 independent geothermal fields. The tracer measures incorporation of recently fixed plant carbon into a soil microbial pool. |
| E5 | https://doi.org/10.5281/zenodo.8026985; Data_all.xlsx, 13C_allocation, plot, warming_temperature, N.addition, Day and Rel_Cmic columns, and Fig. 2b in Meeran et al. | supports | The deposited 13C_allocation worksheet reports relative microbial-biomass recovery in column Rel_Cmic. On day 1, unfertilized plots 1 and 7 at ambient and +6.1 °C had 0.00014% and 0.10716% of the initial shoot label in microbial biomass. On day 10 the same plots had 0.01514% and 0.06758%. These individual observations illustrate within-site variation; the reported warming test uses the broader plot series. |
| E6 | https://doi.org/10.1111/gcb.16851; Results §3.2 and Fig. 2, roots and microbes, compared with the N group assignments in Methods | supports | Adding nitrogen to seven plots had no detected main effect on microbial-biomass ¹³C recovery and no detected interaction with the warming gradient. Both absolute and relative excess were considered. In fine roots the increase under added nitrogen had t = 2.3, df = 49, P &lt; 0.05. Root recovery and soil microbial recovery were measured in distinct pools. |
| E7 | https://doi.org/10.1111/gcb.16851; Results §3.2 and Figure 2a–b third row; separately Figure 4 | supports | Recoveries of excess ¹³C in the separately measured soil extractable organic-carbon pool showed no detected effect of warming and nitrogen together. The relative denominator was again the initial shoot tracer. The structural equation model considered additional indirect paths among measured pools; the time series does not directly establish those transfers. |

## Limits And Additional Notes

- One geothermal grassland sampled across a natural gradient. The plots were selected for similar warming in each N arm. No pre-2008 baseline.
- The microbial measurement is a fumigation-extraction estimate of carbon-13 excess and does not identify particular taxa, count cells or directly measure total microbial growth.
- The deposited table contains relative recovery. Absolute excess, root recovery, respiratory carbon and fitted path coefficients use distinct measurements and denominators.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T153617Z-reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Plant-derived carbon in grassland soil microbial biomass across geothermal
  warming at Reykir
started_at: '2026-12-19T15:34:09.241552Z'
finished_at: '2026-12-19T15:36:17.603173Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the original field study, checked the two figure axes
    and single-plot values in the associated workbook, and obtained an independent
    reading of the microbial biomass, design and nitrogen null.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Excess carbon-13 in soil microbial biomass increased along the natural geothermal
  warming gradient at Reykir. Nitrogen addition had no detected effect on microbial
  tracer recovery. The observations follow recent plant carbon in the upper 7 cm of
  grassland soil.
source:
  git_revision: 9fd5395b85dc732655ab938301f2967075e90a7a
  state: git_commit
  inputs:
  - path: data/habitats/other/geothermally_active_field.yaml
    sha256: 4f45f1035352e2f62e5dcf9f78b9082015532b15f941d0138c571f9049094b41
    role: target
  - path: reviews/structured/20261215T152010Z-geothermal-field-surface-water/review.yaml
    sha256: 48b8efd048a76043dfd0116d594de3e09e8131eadae0749c4b364d7bf6be097f
    role: context
targets:
- target_id: ENVO:01001851
  label: geothermally active field
  path: data/habitats/other/geothermally_active_field.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative study graph
scope:
  description: Follow recent plant carbon into the measured microbial biomass pool
    in Reykir grassland soil. Compare the natural thermal gradient with the assigned
    nitrogen addition.
  selection: The primary study identifies the Reykir geothermal warming site, its
    grassland Brown Andosol and the sampled soil horizon. PREGO supplies a broader
    source mapping with one taxon association; it does not identify a plot or an organism
    in this tracer experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001851
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/geothermally_active_field.yaml
  locator: Native identity and source attestation
  summary: The primary study identifies the Reykir geothermal warming site, its grassland
    Brown Andosol and the sampled soil horizon. PREGO supplies a broader source mapping
    with one taxon association; it does not identify a plot or an organism in this
    tracer experiment.
  snapshot_sha256: 4f45f1035352e2f62e5dcf9f78b9082015532b15f941d0138c571f9049094b41
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.16851
  locator: Methods §2.1, experimental site and plots, and Fig. S2
  summary: At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath
    grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned
    a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received
    added nitrogen since 2017 and seven remained unfertilized. The researchers selected
    plots with similar temperatures for the two groups. They lacked measurements from
    before the earthquake.
  snapshot_sha256: 262a7fba2095ab54e40e485869d24dc211da502ae6c401a62344efe4e00ac86b
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.16851
  locator: Methods §§2.2–2.5 and Figure 2
  summary: The investigators traced carbon recently fixed by the vegetation into microbial
    biomass in the upper 7 cm of field soil. They measured natural isotope abundance
    before labeling and sampled the same plots immediately after labeling and on days
    1, 3, 6 and 10. The biomass estimate used the difference between fumigated and
    unfumigated soil extracts. Absolute recovery was expressed in mg excess ¹³C per
    square metre and relative recovery as a percentage of the excess initially incorporated
    into shoots.
  snapshot_sha256: 262a7fba2095ab54e40e485869d24dc211da502ae6c401a62344efe4e00ac86b
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.16851
  locator: Results §3.2, Figure 2a–b fourth row
  summary: Figure 2 and the Results report higher absolute and relative excess ¹³C
    in microbial biomass along the natural warming gradient (t = 2.9, df = 50, P <
    0.05). Individual plot observations and smoothed curves summarize repeated dates.
    The 50 degrees of freedom do not represent 50 independent geothermal fields. The
    tracer measures incorporation of recently fixed plant carbon into a soil microbial
    pool.
  snapshot_sha256: 262a7fba2095ab54e40e485869d24dc211da502ae6c401a62344efe4e00ac86b
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.8026985
  locator: Data_all.xlsx, 13C_allocation, plot, warming_temperature, N.addition, Day
    and Rel_Cmic columns, and Fig. 2b in Meeran et al.
  summary: The deposited 13C_allocation worksheet reports relative microbial-biomass
    recovery in column Rel_Cmic. On day 1, unfertilized plots 1 and 7 at ambient and
    +6.1 °C had 0.00014% and 0.10716% of the initial shoot label in microbial biomass.
    On day 10 the same plots had 0.01514% and 0.06758%. These individual observations
    illustrate within-site variation; the reported warming test uses the broader plot
    series.
  snapshot_sha256: 2afc9e19c4a3404b1f1bc805a8624dce1c4db334bcc7539367d0254005cf161f
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.16851
  locator: Results §3.2 and Fig. 2, roots and microbes, compared with the N group
    assignments in Methods
  summary: Adding nitrogen to seven plots had no detected main effect on microbial-biomass
    ¹³C recovery and no detected interaction with the warming gradient. Both absolute
    and relative excess were considered. In fine roots the increase under added nitrogen
    had t = 2.3, df = 49, P < 0.05. Root recovery and soil microbial recovery were
    measured in distinct pools.
  snapshot_sha256: 262a7fba2095ab54e40e485869d24dc211da502ae6c401a62344efe4e00ac86b
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.16851
  locator: Results §3.2 and Figure 2a–b third row; separately Figure 4
  summary: Recoveries of excess ¹³C in the separately measured soil extractable organic-carbon
    pool showed no detected effect of warming and nitrogen together. The relative
    denominator was again the initial shoot tracer. The structural equation model
    considered additional indirect paths among measured pools; the time series does
    not directly establish those transfers.
  snapshot_sha256: 262a7fba2095ab54e40e485869d24dc211da502ae6c401a62344efe4e00ac86b
  accessed_at: '2026-12-19T15:36:17.603173Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/geothermally_active_field.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-dutch-clay-phosphatase/.temp/reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001851
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Recent plant carbon in microbial biomass of geothermal field soil
  outcome: supported
  summary: At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath
    grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned
    a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received
    added nitrogen since 2017 and seven remained unfertilized. The researchers selected
    plots with similar temperatures for the two groups. They lacked measurements from
    before the earthquake. The investigators traced carbon recently fixed by the vegetation
    into microbial biomass in the upper 7 cm of field soil. They measured natural
    isotope abundance before labeling and sampled the same plots immediately after
    labeling and on days 1, 3, 6 and 10. The biomass estimate used the difference
    between fumigated and unfumigated soil extracts. Absolute recovery was expressed
    in mg excess ¹³C per square metre and relative recovery as a percentage of the
    excess initially incorporated into shoots. Figure 2 and the Results report higher
    absolute and relative excess ¹³C in microbial biomass along the natural warming
    gradient (t = 2.9, df = 50, P < 0.05). Individual plot observations and smoothed
    curves summarize repeated dates. The 50 degrees of freedom do not represent 50
    independent geothermal fields. The tracer measures incorporation of recently fixed
    plant carbon into a soil microbial pool. The deposited 13C_allocation worksheet
    reports relative microbial-biomass recovery in column Rel_Cmic. On day 1, unfertilized
    plots 1 and 7 at ambient and +6.1 °C had 0.00014% and 0.10716% of the initial
    shoot label in microbial biomass. On day 10 the same plots had 0.01514% and 0.06758%.
    These individual observations illustrate within-site variation; the reported warming
    test uses the broader plot series. Adding nitrogen to seven plots had no detected
    main effect on microbial-biomass ¹³C recovery and no detected interaction with
    the warming gradient. Both absolute and relative excess were considered. In fine
    roots the increase under added nitrogen had t = 2.3, df = 49, P < 0.05. Root recovery
    and soil microbial recovery were measured in distinct pools. Recoveries of excess
    ¹³C in the separately measured soil extractable organic-carbon pool showed no
    detected effect of warming and nitrogen together. The relative denominator was
    again the initial shoot tracer. The structural equation model considered additional
    indirect paths among measured pools; the time series does not directly establish
    those transfers.
  target_ids:
  - ENVO:01001851
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: reykir-geothermal-field-nitrogen-and-plant-carbon-in-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Reykir graph measures soil water and lacks the field microbial tracer
    comparison
  description: At Reykir, Iceland, a 2008 earthquake shifted a geothermal system beneath
    grassland on Brown Andosol. In July 2018 the 14 plots on two transects spanned
    a natural soil warming gradient of 0–8.7 °C above ambient. Seven plots had received
    added nitrogen since 2017 and seven remained unfertilized. The researchers selected
    plots with similar temperatures for the two groups. They lacked measurements from
    before the earthquake. The investigators traced carbon recently fixed by the vegetation
    into microbial biomass in the upper 7 cm of field soil. They measured natural
    isotope abundance before labeling and sampled the same plots immediately after
    labeling and on days 1, 3, 6 and 10. The biomass estimate used the difference
    between fumigated and unfumigated soil extracts. Absolute recovery was expressed
    in mg excess ¹³C per square metre and relative recovery as a percentage of the
    excess initially incorporated into shoots. Figure 2 and the Results report higher
    absolute and relative excess ¹³C in microbial biomass along the natural warming
    gradient (t = 2.9, df = 50, P < 0.05). Individual plot observations and smoothed
    curves summarize repeated dates. The 50 degrees of freedom do not represent 50
    independent geothermal fields. The tracer measures incorporation of recently fixed
    plant carbon into a soil microbial pool. The deposited 13C_allocation worksheet
    reports relative microbial-biomass recovery in column Rel_Cmic. On day 1, unfertilized
    plots 1 and 7 at ambient and +6.1 °C had 0.00014% and 0.10716% of the initial
    shoot label in microbial biomass. On day 10 the same plots had 0.01514% and 0.06758%.
    These individual observations illustrate within-site variation; the reported warming
    test uses the broader plot series. Adding nitrogen to seven plots had no detected
    main effect on microbial-biomass ¹³C recovery and no detected interaction with
    the warming gradient. Both absolute and relative excess were considered. In fine
    roots the increase under added nitrogen had t = 2.3, df = 49, P < 0.05. Root recovery
    and soil microbial recovery were measured in distinct pools. Recoveries of excess
    ¹³C in the separately measured soil extractable organic-carbon pool showed no
    detected effect of warming and nitrogen together. The relative denominator was
    again the initial shoot tracer. The structural equation model considered additional
    indirect paths among measured pools; the time series does not directly establish
    those transfers.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:01001851
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the direct field tracer measurements in Reykir grassland soil with
    the nitrogen treatment results and the plot-specific source data.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the two sets of seven field plots and the five repeated dates with the
    original Methods.
  - Read Figure 2 and Table S figures for the soil layer, isotope denominators and
    nitrogen result.
  - Verify individual plot observations against the original allocation worksheet.
  target_ids:
  - ENVO:01001851
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geothermally_active_field.yaml
    role: Authoritative study graph
limitations:
- One geothermal grassland sampled across a natural gradient. The plots were selected
  for similar warming in each N arm. No pre-2008 baseline.
- The microbial measurement is a fumigation-extraction estimate of carbon-13 excess
  and does not identify particular taxa, count cells or directly measure total microbial
  growth.
- The deposited table contains relative recovery. Absolute excess, root recovery,
  respiratory carbon and fitted path coefficients use distinct measurements and denominators.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T152010Z-geothermal-field-surface-water
  relationship: The earlier review covers the field temperature gradient and soil
    water.
```
