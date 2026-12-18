# Review field carbon stocks and chamber flux under separate Daihai nutrient additions

- Review: 20261218T053649Z-daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:35:11.036231Z
- Finished UTC: 2026-12-18T05:36:49.428815Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In May the N-only stock exceeded control by 0.6218 kg C m⁻², approximately 14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b). In August the difference was −0.4340 kg C m⁻² but N and control shared letter b. In October the difference was +0.0038 and all four treatments shared letter a. The sign of a difference is reported separately from its significance. Combined N and P plots exceeded controls by 0.8509 kg C m⁻² in May and 0.5385 in August (Figure 3 letters a/b at each visit). The October contrast was +0.1818 with a/a letters. P alone shared a letter with control at each visit. Table 1 reports a stock treatment-by-stage interaction (F = 2.826, P = 0.023). The within-visit mass differences in Table 3 use the standing stock in the corresponding control. The authors’ separate carbon-benefit calculation combines that difference with an N₂O conversion.

## Scope And Provenance

At one restored lakeshore grassland on former cropland near Daihai Lake, Inner Mongolia, Qi et al. allocated four 3 × 3 m plots per treatment in a randomized block design. From 2019 plots received water, nitrogen, phosphorus or both nutrients. The annual quantities were 100 kg N and 48 kg P per hectare, applied across April to July. Plots received the same volume of water. Soil core and gas sampling took place in 2021.

Selection: Field plots at the Daihai shore were sampled as terrestrial soil in the upper ten centimetres. The native owner has a direct GOLD lakeshore soil attestation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da8e9d3bc7a29c08c7c0e5e8e87c243962252aa9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.64aa5bc441 | data/habitats/terrestrial/lakeshore_soil.yaml | generated | lakeshore soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.64aa5bc441 | The native validation passed. |

## Scientific And Domain Assessments

### Time-matched lakeshore soil carbon-stock contrasts in a field nutrient experiment

graph: concern. Targets: habitatmech:GOLD.64aa5bc441.

Five cores through the upper 10 cm were pooled per plot in May, August and October. The investigators measured soil organic carbon concentration and bulk density and calculated organic carbon stock per unit land area over that fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage LSD comparisons at P &lt; 0.05. Table 3 reports each treatment stock minus its contemporary control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake or the change in stock since 2019. At peak growth the combined N and P plots averaged about +0.024 mg N₂O m⁻² h⁻¹ and the water controls −0.017 (Figure 1, letters a and b). P alone was near −0.016 and shared the control letter. Means ± SE for four plots per treatment. The stage-specific LSD comparison gives no independent evidence for a nonadditive N × P effect.

## Findings

### F1: The field graph represented peak gas flux under N alone but omitted the same plots’ season-specific carbon-stock comparisons

minor / open / confirmed; issue key: daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide.

Five cores through the upper 10 cm were pooled per plot in May, August and October. The investigators measured soil organic carbon concentration and bulk density and calculated organic carbon stock per unit land area over that fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage LSD comparisons at P &lt; 0.05. Table 3 reports each treatment stock minus its contemporary control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake or the change in stock since 2019. In May the N-only stock exceeded control by 0.6218 kg C m⁻², approximately 14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b). In August the difference was −0.4340 kg C m⁻² but N and control shared letter b. In October the difference was +0.0038 and all four treatments shared letter a. The sign of a difference is reported separately from its significance.

## Recommended Actions And Acceptance Checks

### ACT1

Add the calculated stock for the same soil layer, separating the nitrogen and combined treatment contrasts by visit and the physical pool from the gas exchange.

- Verify standing stock by depth, mass units, within-date letters and plot count.
- Check signed N-only and combined-treatment N₂O flux against control at the peak stage.
- Preserve the pre-existing Wisconsin and Donghu studies and their complete histories.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.3390/su17135987; Sections 2.1–2.4 and Tables 1 and 3, pp. 3–6, 9 | supports | At one restored lakeshore grassland on former cropland near Daihai Lake, Inner Mongolia, Qi et al. allocated four 3 × 3 m plots per treatment in a randomized block design. From 2019 plots received water, nitrogen, phosphorus or both nutrients. The annual quantities were 100 kg N and 48 kg P per hectare, applied across April to July. Plots received the same volume of water. Soil core and gas sampling took place in 2021. Five cores through the upper 10 cm were pooled per plot in May, August and October. The investigators measured soil organic carbon concentration and bulk density and calculated organic carbon stock per unit land area over that fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage LSD comparisons at P &lt; 0.05. Table 3 reports each treatment stock minus its contemporary control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake or the change in stock since 2019. |
| E2 | DOI:10.3390/su17135987; Figure 1, p. 6, signed N₂O flux and within-stage tests | supports | The peak-season net N₂O flux was approximately −0.017 mg N₂O m⁻² h⁻¹ in controls and +0.023 under nitrogen alone (Figure 1, July–August 2021, letters b and a). These are field chamber concentration slopes. No difference among treatments was detected during the early or late season. Across all stages, Table 1 gives P = 0.336 for treatment, 0.003 for stage and 0.343 for their interaction. At peak growth the combined N and P plots averaged about +0.024 mg N₂O m⁻² h⁻¹ and the water controls −0.017 (Figure 1, letters a and b). P alone was near −0.016 and shared the control letter. Means ± SE for four plots per treatment. The stage-specific LSD comparison gives no independent evidence for a nonadditive N × P effect. |
| E3 | DOI:10.3390/su17135987; Figure 3, p. 7, stock responses; compare Table 3, p. 9 | supports | In May the N-only stock exceeded control by 0.6218 kg C m⁻², approximately 14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b). In August the difference was −0.4340 kg C m⁻² but N and control shared letter b. In October the difference was +0.0038 and all four treatments shared letter a. The sign of a difference is reported separately from its significance. Combined N and P plots exceeded controls by 0.8509 kg C m⁻² in May and 0.5385 in August (Figure 3 letters a/b at each visit). The October contrast was +0.1818 with a/a letters. P alone shared a letter with control at each visit. Table 1 reports a stock treatment-by-stage interaction (F = 2.826, P = 0.023). The within-visit mass differences in Table 3 use the standing stock in the corresponding control. The authors’ separate carbon-benefit calculation combines that difference with an N₂O conversion. |

## Limits And Additional Notes

- Five cores through the upper 10 cm were pooled per plot in May, August and October. The investigators measured soil organic carbon concentration and bulk density and calculated organic carbon stock per unit land area over that fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage LSD comparisons at P &lt; 0.05. Table 3 reports each treatment stock minus its contemporary control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake or the change in stock since 2019.
- The peak-season net N₂O flux was approximately −0.017 mg N₂O m⁻² h⁻¹ in controls and +0.023 under nitrogen alone (Figure 1, July–August 2021, letters b and a). These are field chamber concentration slopes. No difference among treatments was detected during the early or late season. Across all stages, Table 1 gives P = 0.336 for treatment, 0.003 for stage and 0.343 for their interaction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T053649Z-daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide
kind: record
repository: CultureBotAI/HabitatMech
title: Review field carbon stocks and chamber flux under separate Daihai nutrient
  additions
started_at: '2026-12-18T05:35:11.036231Z'
finished_at: '2026-12-18T05:36:49.428815Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original design, stock calculation, significance letters
    on the seasonal panels and treatment-minus-control column in Table 3. Independently
    compared the peak chamber slopes with the lower or higher stocks in those plots.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In May the N-only stock exceeded control by 0.6218 kg C m⁻², approximately
  14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b). In August the difference was −0.4340
  kg C m⁻² but N and control shared letter b. In October the difference was +0.0038
  and all four treatments shared letter a. The sign of a difference is reported separately
  from its significance. Combined N and P plots exceeded controls by 0.8509 kg C m⁻²
  in May and 0.5385 in August (Figure 3 letters a/b at each visit). The October contrast
  was +0.1818 with a/a letters. P alone shared a letter with control at each visit.
  Table 1 reports a stock treatment-by-stage interaction (F = 2.826, P = 0.023). The
  within-visit mass differences in Table 3 use the standing stock in the corresponding
  control. The authors’ separate carbon-benefit calculation combines that difference
  with an N₂O conversion.
source:
  git_revision: da8e9d3bc7a29c08c7c0e5e8e87c243962252aa9
  state: git_commit
  inputs:
  - path: curation/causal_graphs/lakeshore_soil.yaml
    sha256: ae85c844aa15abe527a475ed8db5f80c010900af561683f497b302e3bb59748a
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
  - path: data/habitats/terrestrial/lakeshore_soil.yaml
    sha256: 64f99f3209ddcf128f7156bac66c1615ff72b37dfe3f815f3f59a6fd02d2c701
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
  - path: reviews/structured/20261217T101758Z-donghu-lakeshore-soil-temperature-respiration/review.yaml
    sha256: 087ebe1d52b34877d042b11d9fe8a09b7789fdf1ae9d1262b6d4a4029b38f6d8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.64aa5bc441
  label: lakeshore soil
  path: data/habitats/terrestrial/lakeshore_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
scope:
  description: At one restored lakeshore grassland on former cropland near Daihai
    Lake, Inner Mongolia, Qi et al. allocated four 3 × 3 m plots per treatment in
    a randomized block design. From 2019 plots received water, nitrogen, phosphorus
    or both nutrients. The annual quantities were 100 kg N and 48 kg P per hectare,
    applied across April to July. Plots received the same volume of water. Soil core
    and gas sampling took place in 2021.
  selection: Field plots at the Daihai shore were sampled as terrestrial soil in the
    upper ten centimetres. The native owner has a direct GOLD lakeshore soil attestation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.64aa5bc441
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.3390/su17135987
  locator: Sections 2.1–2.4 and Tables 1 and 3, pp. 3–6, 9
  summary: At one restored lakeshore grassland on former cropland near Daihai Lake,
    Inner Mongolia, Qi et al. allocated four 3 × 3 m plots per treatment in a randomized
    block design. From 2019 plots received water, nitrogen, phosphorus or both nutrients.
    The annual quantities were 100 kg N and 48 kg P per hectare, applied across April
    to July. Plots received the same volume of water. Soil core and gas sampling took
    place in 2021. Five cores through the upper 10 cm were pooled per plot in May,
    August and October. The investigators measured soil organic carbon concentration
    and bulk density and calculated organic carbon stock per unit land area over that
    fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage
    LSD comparisons at P < 0.05. Table 3 reports each treatment stock minus its contemporary
    control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake
    or the change in stock since 2019.
  snapshot_sha256: b92e1726048812350cb4ff54690bd6c1e7ea0fd699de9fbc4cc60121813ee979
  accessed_at: '2026-12-18T05:36:49.428815Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3390/su17135987
  locator: Figure 1, p. 6, signed N₂O flux and within-stage tests
  summary: The peak-season net N₂O flux was approximately −0.017 mg N₂O m⁻² h⁻¹ in
    controls and +0.023 under nitrogen alone (Figure 1, July–August 2021, letters
    b and a). These are field chamber concentration slopes. No difference among treatments
    was detected during the early or late season. Across all stages, Table 1 gives
    P = 0.336 for treatment, 0.003 for stage and 0.343 for their interaction. At peak
    growth the combined N and P plots averaged about +0.024 mg N₂O m⁻² h⁻¹ and the
    water controls −0.017 (Figure 1, letters a and b). P alone was near −0.016 and
    shared the control letter. Means ± SE for four plots per treatment. The stage-specific
    LSD comparison gives no independent evidence for a nonadditive N × P effect.
  snapshot_sha256: 3d69b92d6932f3b2b61cb228030989b3af56b1c1a88bacb5246c60c12178301a
  accessed_at: '2026-12-18T05:36:49.428815Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3390/su17135987
  locator: Figure 3, p. 7, stock responses; compare Table 3, p. 9
  summary: In May the N-only stock exceeded control by 0.6218 kg C m⁻², approximately
    14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b). In August the difference was
    −0.4340 kg C m⁻² but N and control shared letter b. In October the difference
    was +0.0038 and all four treatments shared letter a. The sign of a difference
    is reported separately from its significance. Combined N and P plots exceeded
    controls by 0.8509 kg C m⁻² in May and 0.5385 in August (Figure 3 letters a/b
    at each visit). The October contrast was +0.1818 with a/a letters. P alone shared
    a letter with control at each visit. Table 1 reports a stock treatment-by-stage
    interaction (F = 2.826, P = 0.023). The within-visit mass differences in Table
    3 use the standing stock in the corresponding control. The authors’ separate carbon-benefit
    calculation combines that difference with an N₂O conversion.
  snapshot_sha256: 272774457e3209a01b89106e68e1bf50509aa5f86d418a068b88d9af5408ba62
  accessed_at: '2026-12-18T05:36:49.428815Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/lakeshore_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Time-matched lakeshore soil carbon-stock contrasts in a field nutrient experiment
  outcome: concern
  summary: Five cores through the upper 10 cm were pooled per plot in May, August
    and October. The investigators measured soil organic carbon concentration and
    bulk density and calculated organic carbon stock per unit land area over that
    fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage
    LSD comparisons at P < 0.05. Table 3 reports each treatment stock minus its contemporary
    control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake
    or the change in stock since 2019. At peak growth the combined N and P plots averaged
    about +0.024 mg N₂O m⁻² h⁻¹ and the water controls −0.017 (Figure 1, letters a
    and b). P alone was near −0.016 and shared the control letter. Means ± SE for
    four plots per treatment. The stage-specific LSD comparison gives no independent
    evidence for a nonadditive N × P effect.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: daihai-lakeshore-soil-carbon-stock-and-nitrous-oxide
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The field graph represented peak gas flux under N alone but omitted the same
    plots’ season-specific carbon-stock comparisons
  description: Five cores through the upper 10 cm were pooled per plot in May, August
    and October. The investigators measured soil organic carbon concentration and
    bulk density and calculated organic carbon stock per unit land area over that
    fixed depth. Figure 3 presents means ± SE for four plots and letters from within-stage
    LSD comparisons at P < 0.05. Table 3 reports each treatment stock minus its contemporary
    control, in kg C m⁻². This comparison does not measure atmospheric carbon uptake
    or the change in stock since 2019. In May the N-only stock exceeded control by
    0.6218 kg C m⁻², approximately 14.8 versus 8.6 t C ha⁻¹ (Figure 3 letters a/b).
    In August the difference was −0.4340 kg C m⁻² but N and control shared letter
    b. In October the difference was +0.0038 and all four treatments shared letter
    a. The sign of a difference is reported separately from its significance.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the calculated stock for the same soil layer, separating the nitrogen
    and combined treatment contrasts by visit and the physical pool from the gas exchange.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify standing stock by depth, mass units, within-date letters and plot count.
  - Check signed N-only and combined-treatment N₂O flux against control at the peak
    stage.
  - Preserve the pre-existing Wisconsin and Donghu studies and their complete histories.
  target_ids:
  - habitatmech:GOLD.64aa5bc441
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lakeshore_soil.yaml
    role: Authoritative study graph
limitations:
- Five cores through the upper 10 cm were pooled per plot in May, August and October.
  The investigators measured soil organic carbon concentration and bulk density and
  calculated organic carbon stock per unit land area over that fixed depth. Figure
  3 presents means ± SE for four plots and letters from within-stage LSD comparisons
  at P < 0.05. Table 3 reports each treatment stock minus its contemporary control,
  in kg C m⁻². This comparison does not measure atmospheric carbon uptake or the change
  in stock since 2019.
- The peak-season net N₂O flux was approximately −0.017 mg N₂O m⁻² h⁻¹ in controls
  and +0.023 under nitrogen alone (Figure 1, July–August 2021, letters b and a). These
  are field chamber concentration slopes. No difference among treatments was detected
  during the early or late season. Across all stages, Table 1 gives P = 0.336 for
  treatment, 0.003 for stage and 0.343 for their interaction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T101758Z-donghu-lakeshore-soil-temperature-respiration
  relationship: Retains the earlier Donghu and Wisconsin measurements in the same
    soil owner.
```
