# Flooding increased carbon dioxide release from Peera palsa peat cores

- Review: 20261219T123940Z-peera-palsa-peat-cores-flooding-and-carbon-dioxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T12:38:00.007190Z
- Finished UTC: 2026-12-19T12:39:40.601473Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Flooding increased whole-core CO₂ release in a controlled sequential thaw of field-collected palsa peat. Water type showed no significant effect on CO₂ release. Net methane uptake persisted in the four groups, with no significant treatment or thaw-stage effect.

## Scope And Provenance

Laurent et al. collected twelve 1 m peat cores from one palsa at Peera, Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active layer at the October 2022 survey. Three other cores from the adjacent fen formed a separate experiment.

Selection: The measured material matches GOLD 5816, Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Palsa. All twelve cores came from peat in the palsa dome. The three thermokarst fen cores constitute a different material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4b443ececeeef3a9a561c0223b4289e676db7a7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4ea90c256b | data/habitats/terrestrial/palsa__47f5bccc.yaml | generated | peat palsa soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4ea90c256b | The native validation passed. |

## Scientific And Domain Assessments

### Flooding increased carbon dioxide release from Peera palsa peat cores

evidence: supported. Targets: habitatmech:GOLD.4ea90c256b.

Laurent et al. collected twelve 1 m peat cores from one palsa at Peera, Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active layer at the October 2022 survey. Three other cores from the adjacent fen formed a separate experiment. Nine palsa cores were flooded to the soil surface, with three cores each receiving tap water, unfiltered pond water or filtered pond water. Three control cores remained at approximately 60% volumetric water content. All twelve followed the same sequential thaw at 0–60, 0–80 and 0–100 cm over twelve weeks. The three stages repeatedly measured each core. Table 1 reports mean CO₂ flux in mg CO₂ m⁻² h⁻¹ at 0–60, 0–80 and 0–100 cm thaw. Control values were 56.6, 32.8 and 98.3. Tap water gave 155.8, 52.9 and 144.1, unfiltered pond water 178.8, 96.1 and 171.1, and filtered pond water 191.7, 120.8 and 163.5. Across the experiment the three flooded treatments combined exceeded the control (Tukey P=0.005). The comparisons among water types were nonsignificant (P&gt;0.05). All four final-stage cells share the letter group ab. Table 1 gives signed mean CH₄ flux in µg CH₄ m⁻² h⁻¹ across the same three thaw stages. Control values were −10.8, −3.2 and −15.5. Tap water gave −25.6, −7.3 and −20.9, unfiltered pond water −18.1, −27.9 and −34.6, and filtered pond water −33.0, −31.1 and −25.1. Negative means indicate net uptake by the cores. Section 3.4 reports no significant difference with water treatment or thaw stage (P&gt;0.05). After normalization to thawed soil volume, Table 2 gives mean flooded rates of 292.4, 112.4 and 159.6 mg CO₂ m⁻³ h⁻¹ versus 94.3, 40.9 and 98.3 in controls, in order of increasing thaw depth. Results §3.3.2 reports elevated volume-normalized release in the initial flooded stage (Tukey P=0.02). The same gas measurements underlie the area- and volume-normalized results. Of 31,811 hourly entries in PANGAEA.974302, 25,449 belong to the twelve palsa cores. Equal-weighting the three core means per arm gives initial-stage CO₂ fluxes of 56.88, 155.98, 178.89 and 191.67 mg CO₂ m⁻² h⁻¹ in control, tap, unfiltered and filtered water, respectively. At 0–100 cm the same calculation gives 82.77, 120.15, 146.31 and 209.52. The original Table 1 uses a different final-stage summary. The cause of that difference is unresolved.

## Findings

### F1: Whole-core gas exchange during an imposed rising water table is absent from the existing graphs

minor / open / confirmed; issue key: peera-palsa-peat-cores-flooding-and-carbon-dioxide.

Laurent et al. measured simultaneous CO₂ release and CH₄ uptake after flooding intact palsa peat. Their article and archived time series distinguish unequal study summaries.

## Recommended Actions And Acceptance Checks

### ACT1

Append measured Peera palsa core CO₂ and CH₄ fluxes across flooding treatments and thaw stages, their tested contrasts and the archived hourly series.

- Retain the five prior graphs, their events and the single GOLD source path.
- Verify the four palsa arms, three cores per arm, their repeated stages and the separate fen.
- Retain the separate treatment and thaw-stage methane null results, both CO₂ denominators and the documented final-stage aggregation discrepancy.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/palsa__47f5bccc.yaml; GOLD 5816 and native definition | supports | The measured material matches GOLD 5816, Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Palsa. All twelve cores came from peat in the palsa dome. The three thermokarst fen cores constitute a different material. |
| E2 | doi:10.5194/bg-22-7881-2025; Methods §§2.2–2.3 and 2.6, Results §§3.3–3.4, Tables 1–2 and Figures 5–6 | supports | Laurent et al. collected twelve 1 m peat cores from one palsa at Peera, Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active layer at the October 2022 survey. Three other cores from the adjacent fen formed a separate experiment. Nine palsa cores were flooded to the soil surface, with three cores each receiving tap water, unfiltered pond water or filtered pond water. Three control cores remained at approximately 60% volumetric water content. All twelve followed the same sequential thaw at 0–60, 0–80 and 0–100 cm over twelve weeks. The three stages repeatedly measured each core. Table 1 reports mean CO₂ flux in mg CO₂ m⁻² h⁻¹ at 0–60, 0–80 and 0–100 cm thaw. Control values were 56.6, 32.8 and 98.3. Tap water gave 155.8, 52.9 and 144.1, unfiltered pond water 178.8, 96.1 and 171.1, and filtered pond water 191.7, 120.8 and 163.5. Across the experiment the three flooded treatments combined exceeded the control (Tukey P=0.005). The comparisons among water types were nonsignificant (P&gt;0.05). All four final-stage cells share the letter group ab. Table 1 gives signed mean CH₄ flux in µg CH₄ m⁻² h⁻¹ across the same three thaw stages. Control values were −10.8, −3.2 and −15.5. Tap water gave −25.6, −7.3 and −20.9, unfiltered pond water −18.1, −27.9 and −34.6, and filtered pond water −33.0, −31.1 and −25.1. Negative means indicate net uptake by the cores. Section 3.4 reports no significant difference with water treatment or thaw stage (P&gt;0.05). After normalization to thawed soil volume, Table 2 gives mean flooded rates of 292.4, 112.4 and 159.6 mg CO₂ m⁻³ h⁻¹ versus 94.3, 40.9 and 98.3 in controls, in order of increasing thaw depth. Results §3.3.2 reports elevated volume-normalized release in the initial flooded stage (Tukey P=0.02). The same gas measurements underlie the area- and volume-normalized results. |
| E3 | doi:10.1594/PANGAEA.974302; PANGAEA original time series, Site=Palsa, T:H2O and Thaw depth columns | supports | Of 31,811 hourly entries in PANGAEA.974302, 25,449 belong to the twelve palsa cores. Equal-weighting the three core means per arm gives initial-stage CO₂ fluxes of 56.88, 155.98, 178.89 and 191.67 mg CO₂ m⁻² h⁻¹ in control, tap, unfiltered and filtered water, respectively. At 0–100 cm the same calculation gives 82.77, 120.15, 146.31 and 209.52. The original Table 1 uses a different final-stage summary. The cause of that difference is unresolved. |
| E4 | reviews/structured/20261219T010929Z-kautokeino-palsa-peat-water-retention/review.yaml; Kautokeino water retention and conductivity | supports | The Kautokeino study measured water retention and conductivity in distinct palsa peat horizons. |

## Limits And Additional Notes

- The twelve cores are separate experimental units from one palsa. Repeated measurements of the same core and the sequential depths do not replicate mounds or isolate one horizon’s contribution.
- The gases describe net whole-core exchange. Neither a particular microbial pathway nor the proportion of flux derived from formerly frozen peat was determined.
- Table 1 prints a ± term without naming its dispersion statistic. The text gives rounded overall fluxes of about 150 versus 70 mg CO₂ m⁻² h⁻¹ in the abstract and a 55% increase in the discussion. These descriptions use incompletely specified summaries.
- The archived variables use mg for both gases. Comparison with Table 1 methane requires conversion to micrograms. Figure 5 marks an instrument failure. An equal-core mean of all archived hours does not reproduce the final-stage table, and its exact calculation window was not established.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T123940Z-peera-palsa-peat-cores-flooding-and-carbon-dioxide
kind: record
repository: CultureBotAI/HabitatMech
title: Flooding increased carbon dioxide release from Peera palsa peat cores
started_at: '2026-12-19T12:38:00.007190Z'
finished_at: '2026-12-19T12:39:40.601473Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher tables, institutional original, core-level
    deposit and independent readings of both. Verified the target and all five existing
    graphs.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Flooding increased whole-core CO₂ release in a controlled sequential thaw
  of field-collected palsa peat. Water type showed no significant effect on CO₂ release.
  Net methane uptake persisted in the four groups, with no significant treatment or
  thaw-stage effect.
source:
  git_revision: 4b443ececeeef3a9a561c0223b4289e676db7a7e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/palsa__47f5bccc.yaml
    sha256: f5b26cea103af485d34d40f5ca28d164cfd239a9b595820989eb0134d4416159
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261219T010929Z-kautokeino-palsa-peat-water-retention/review.yaml
    sha256: e8a46a7edd6f9820310f7f3e8e60141d2225b7dec6ddce78a8e0a4a3f4ac2a52
    role: context
targets:
- target_id: habitatmech:GOLD.4ea90c256b
  label: peat palsa soil
  path: data/habitats/terrestrial/palsa__47f5bccc.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
scope:
  description: Laurent et al. collected twelve 1 m peat cores from one palsa at Peera,
    Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active
    layer at the October 2022 survey. Three other cores from the adjacent fen formed
    a separate experiment.
  selection: The measured material matches GOLD 5816, Environmental > Terrestrial
    > Soil > Peat > Palsa. All twelve cores came from peat in the palsa dome. The
    three thermokarst fen cores constitute a different material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4ea90c256b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/palsa__47f5bccc.yaml
  locator: GOLD 5816 and native definition
  summary: The measured material matches GOLD 5816, Environmental > Terrestrial >
    Soil > Peat > Palsa. All twelve cores came from peat in the palsa dome. The three
    thermokarst fen cores constitute a different material.
  snapshot_sha256: f5b26cea103af485d34d40f5ca28d164cfd239a9b595820989eb0134d4416159
  accessed_at: '2026-12-19T12:39:40.601473Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.5194/bg-22-7881-2025
  locator: Methods §§2.2–2.3 and 2.6, Results §§3.3–3.4, Tables 1–2 and Figures 5–6
  summary: Laurent et al. collected twelve 1 m peat cores from one palsa at Peera,
    Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active
    layer at the October 2022 survey. Three other cores from the adjacent fen formed
    a separate experiment. Nine palsa cores were flooded to the soil surface, with
    three cores each receiving tap water, unfiltered pond water or filtered pond water.
    Three control cores remained at approximately 60% volumetric water content. All
    twelve followed the same sequential thaw at 0–60, 0–80 and 0–100 cm over twelve
    weeks. The three stages repeatedly measured each core. Table 1 reports mean CO₂
    flux in mg CO₂ m⁻² h⁻¹ at 0–60, 0–80 and 0–100 cm thaw. Control values were 56.6,
    32.8 and 98.3. Tap water gave 155.8, 52.9 and 144.1, unfiltered pond water 178.8,
    96.1 and 171.1, and filtered pond water 191.7, 120.8 and 163.5. Across the experiment
    the three flooded treatments combined exceeded the control (Tukey P=0.005). The
    comparisons among water types were nonsignificant (P>0.05). All four final-stage
    cells share the letter group ab. Table 1 gives signed mean CH₄ flux in µg CH₄
    m⁻² h⁻¹ across the same three thaw stages. Control values were −10.8, −3.2 and
    −15.5. Tap water gave −25.6, −7.3 and −20.9, unfiltered pond water −18.1, −27.9
    and −34.6, and filtered pond water −33.0, −31.1 and −25.1. Negative means indicate
    net uptake by the cores. Section 3.4 reports no significant difference with water
    treatment or thaw stage (P>0.05). After normalization to thawed soil volume, Table
    2 gives mean flooded rates of 292.4, 112.4 and 159.6 mg CO₂ m⁻³ h⁻¹ versus 94.3,
    40.9 and 98.3 in controls, in order of increasing thaw depth. Results §3.3.2 reports
    elevated volume-normalized release in the initial flooded stage (Tukey P=0.02).
    The same gas measurements underlie the area- and volume-normalized results.
  snapshot_sha256: 3efec62a706e9f448d8f91279768c8af7b3c03a1f1a463ba582c0a56f09b08e3
  accessed_at: '2026-12-19T12:39:40.601473Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1594/PANGAEA.974302
  locator: PANGAEA original time series, Site=Palsa, T:H2O and Thaw depth columns
  summary: Of 31,811 hourly entries in PANGAEA.974302, 25,449 belong to the twelve
    palsa cores. Equal-weighting the three core means per arm gives initial-stage
    CO₂ fluxes of 56.88, 155.98, 178.89 and 191.67 mg CO₂ m⁻² h⁻¹ in control, tap,
    unfiltered and filtered water, respectively. At 0–100 cm the same calculation
    gives 82.77, 120.15, 146.31 and 209.52. The original Table 1 uses a different
    final-stage summary. The cause of that difference is unresolved.
  snapshot_sha256: fd4b1c5ecdba45f2babc61a9f4c70555afcab2d3d0cea66b6afc0e4ec5397f42
  accessed_at: '2026-12-19T12:39:40.601473Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261219T010929Z-kautokeino-palsa-peat-water-retention/review.yaml
  locator: Kautokeino water retention and conductivity
  summary: The Kautokeino study measured water retention and conductivity in distinct
    palsa peat horizons.
  snapshot_sha256: e8a46a7edd6f9820310f7f3e8e60141d2225b7dec6ddce78a8e0a4a3f4ac2a52
  accessed_at: '2026-12-19T12:39:40.601473Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/palsa__47f5bccc.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peera-palsa-peat-cores-flooding-and-carbon-dioxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peera-palsa-peat-cores-flooding-and-carbon-dioxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peera-palsa-peat-cores-flooding-and-carbon-dioxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Flooding increased carbon dioxide release from Peera palsa peat cores
  outcome: supported
  summary: Laurent et al. collected twelve 1 m peat cores from one palsa at Peera,
    Finnish Lapland, in March 2023. The mound had 1.7 m of peat and a 60 cm active
    layer at the October 2022 survey. Three other cores from the adjacent fen formed
    a separate experiment. Nine palsa cores were flooded to the soil surface, with
    three cores each receiving tap water, unfiltered pond water or filtered pond water.
    Three control cores remained at approximately 60% volumetric water content. All
    twelve followed the same sequential thaw at 0–60, 0–80 and 0–100 cm over twelve
    weeks. The three stages repeatedly measured each core. Table 1 reports mean CO₂
    flux in mg CO₂ m⁻² h⁻¹ at 0–60, 0–80 and 0–100 cm thaw. Control values were 56.6,
    32.8 and 98.3. Tap water gave 155.8, 52.9 and 144.1, unfiltered pond water 178.8,
    96.1 and 171.1, and filtered pond water 191.7, 120.8 and 163.5. Across the experiment
    the three flooded treatments combined exceeded the control (Tukey P=0.005). The
    comparisons among water types were nonsignificant (P>0.05). All four final-stage
    cells share the letter group ab. Table 1 gives signed mean CH₄ flux in µg CH₄
    m⁻² h⁻¹ across the same three thaw stages. Control values were −10.8, −3.2 and
    −15.5. Tap water gave −25.6, −7.3 and −20.9, unfiltered pond water −18.1, −27.9
    and −34.6, and filtered pond water −33.0, −31.1 and −25.1. Negative means indicate
    net uptake by the cores. Section 3.4 reports no significant difference with water
    treatment or thaw stage (P>0.05). After normalization to thawed soil volume, Table
    2 gives mean flooded rates of 292.4, 112.4 and 159.6 mg CO₂ m⁻³ h⁻¹ versus 94.3,
    40.9 and 98.3 in controls, in order of increasing thaw depth. Results §3.3.2 reports
    elevated volume-normalized release in the initial flooded stage (Tukey P=0.02).
    The same gas measurements underlie the area- and volume-normalized results. Of
    31,811 hourly entries in PANGAEA.974302, 25,449 belong to the twelve palsa cores.
    Equal-weighting the three core means per arm gives initial-stage CO₂ fluxes of
    56.88, 155.98, 178.89 and 191.67 mg CO₂ m⁻² h⁻¹ in control, tap, unfiltered and
    filtered water, respectively. At 0–100 cm the same calculation gives 82.77, 120.15,
    146.31 and 209.52. The original Table 1 uses a different final-stage summary.
    The cause of that difference is unresolved.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: peera-palsa-peat-cores-flooding-and-carbon-dioxide
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Whole-core gas exchange during an imposed rising water table is absent from
    the existing graphs
  description: Laurent et al. measured simultaneous CO₂ release and CH₄ uptake after
    flooding intact palsa peat. Their article and archived time series distinguish
    unequal study summaries.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append measured Peera palsa core CO₂ and CH₄ fluxes across flooding
    treatments and thaw stages, their tested contrasts and the archived hourly series.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the five prior graphs, their events and the single GOLD source path.
  - Verify the four palsa arms, three cores per arm, their repeated stages and the
    separate fen.
  - Retain the separate treatment and thaw-stage methane null results, both CO₂ denominators
    and the documented final-stage aggregation discrepancy.
  target_ids:
  - habitatmech:GOLD.4ea90c256b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa__47f5bccc.yaml
    role: Authoritative study graph
limitations:
- The twelve cores are separate experimental units from one palsa. Repeated measurements
  of the same core and the sequential depths do not replicate mounds or isolate one
  horizon’s contribution.
- The gases describe net whole-core exchange. Neither a particular microbial pathway
  nor the proportion of flux derived from formerly frozen peat was determined.
- Table 1 prints a ± term without naming its dispersion statistic. The text gives
  rounded overall fluxes of about 150 versus 70 mg CO₂ m⁻² h⁻¹ in the abstract and
  a 55% increase in the discussion. These descriptions use incompletely specified
  summaries.
- The archived variables use mg for both gases. Comparison with Table 1 methane requires
  conversion to micrograms. Figure 5 marks an instrument failure. An equal-core mean
  of all archived hours does not reproduce the final-stage table, and its exact calculation
  window was not established.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T010929Z-kautokeino-palsa-peat-water-retention
  relationship: The Kautokeino study measured water retention and conductivity in
    distinct palsa peat horizons.
```
