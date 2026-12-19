# Soil shading, microbial biomass carbon and inorganic nitrogen at Big Bend

- Review: 20261219T135646Z-big-bend-desert-soil-shading-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T13:51:53.517547Z
- Finished UTC: 2026-12-19T13:56:46.386680Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Surface shading of a Chihuahuan Desert soil increased estimated microbial biomass carbon, narrowed the daily soil temperature range and increased water content. Extractable nitrate decreased, while ammonium varied by year.

## Scope And Provenance

Van Gestel and colleagues compared exposed ground with a wood-fiber covering on desert soil in a creosote bajada at Big Bend National Park, Texas. In June 2006 each arm had four 4 × 3 m plots. In April 2008 the authors added one plot per arm. They took two upper 0–15 cm soil samples per plot on each of seven dates. Duplicate laboratory determinations were subsamples. The mixed model treated plot identity as a random factor across dates.

Selection: Both frozen GOLD paths identify desert soil. The source describes a field trial on upper soil in a Chihuahuan Desert bajada under creosote shrubs. Each archive attestation retains its original count and unit.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da3a2433f31b4cd2d6679a3d7c6acffa7c20cda9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2cd238930 | The native validation passed. |

## Scientific And Domain Assessments

### Soil shading, microbial biomass carbon and inorganic nitrogen at Big Bend

evidence: supported. Targets: habitatmech:GOLD.e2cd238930.

Van Gestel and colleagues compared exposed ground with a wood-fiber covering on desert soil in a creosote bajada at Big Bend National Park, Texas. In June 2006 each arm had four 4 × 3 m plots. In April 2008 the authors added one plot per arm. They took two upper 0–15 cm soil samples per plot on each of seven dates. Duplicate laboratory determinations were subsamples. The mixed model treated plot identity as a random factor across dates. In covered plots the mean daily range of soil temperature at 15 cm declined to 7.5 °C from 9.5 °C in exposed plots. Mean daytime maxima were 1.4 °C lower and mean nighttime minima 0.6 °C higher. Figure 3 plots five-day averages through December 2008. Mean daily soil temperature differed by only −0.3 °C. The covered soil retained more water. Table 1 gives 5.24 ± 0.73% volumetric water content in exposed plots and 6.01 ± 0.77% in covered plots (mean ± SE, treatment F = 18.6, P &lt; .001). Figure 4 distinguishes values calculated from soil samples from 15 cm sensor readings that began in April 2008 in two plots per arm. Field shading changed both moisture and temperature variability. Table 1 gives 46.3 ± 4.3 and 98.8 ± 10.0 µg microbial biomass C per g soil in exposed and covered plots, respectively (means ± SE). The fumigation–extraction estimate was higher under shade (treatment F = 14.3, P &lt; .001). Date also had an effect. The date-by-treatment interaction was nonsignificant (F = 1.80). Figure 5a shows the seven visits from September 2006 to August 2008. In the four May–August 2008 visits, surface CO₂ efflux from exposed and covered soil averaged 0.87 ± 0.27 and 1.31 ± 0.40 µmol CO₂ m⁻² s⁻¹ (means ± SE, Table 1). The treatment effect had F = 6.09, P &lt; .05. Each plot value averaged three collar readings. Soil efflux includes roots and soil organisms. The two tabulated means imply a 51% increase, while the Results report 42%. Table 1 reports exchangeable nitrate-N of 6.55 ± 0.39 µg/g soil in exposed plots and 5.43 ± 0.32 µg/g in covered plots (means ± SE). Both treatment (F = 14.2, P &lt; .001) and its interaction with date (F = 2.66, P &lt; .05) were significant. These concentrations measure an extractable pool. Nitrogen transformation rates were not assayed. Exchangeable ammonium-N was 2.78 ± 0.33 µg/g soil in exposed plots and 2.46 ± 0.24 µg/g in covered plots (means ± SE). The overall treatment effect was nonsignificant (F = 0.30), whereas the date-by-treatment interaction had F = 6.52, P &lt; .001. The Results report an 18% reduction in the third year and no consistent difference in the first two years (Table 1 and Fig. 5c).

## Findings

### F1: The desert soil record lacks the Big Bend field trial of shade and microbial biomass

minor / open / confirmed; issue key: big-bend-desert-soil-shading-and-microbial-biomass.

Surface shading of a Chihuahuan Desert soil increased estimated microbial biomass carbon, narrowed the daily soil temperature range and increased water content. Extractable nitrate decreased, while ammonium varied by year.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field shade comparison, measured soil microclimate and microbial biomass, and the separate efflux and extractable nitrogen responses.

- Retain the four earlier studies, both frozen source attestations and their counts.
- Identify the assigned field covering and its simultaneous effects on soil moisture and temperature.
- Check the experimental units, the Table 1 means and standard errors, and the ammonium treatment null against the original.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert__f8795d72.yaml; GOLD desert soil definition and four prior graphs | supports | Both frozen GOLD paths identify desert soil. The source describes a field trial on upper soil in a Chihuahuan Desert bajada under creosote shrubs. Each archive attestation retains its original count and unit. |
| E2 | DOI:10.1111/j.1365-2486.2011.02479.x; Materials and Methods, pp. 3566–3567 | supports | Van Gestel and colleagues compared exposed ground with a wood-fiber covering on desert soil in a creosote bajada at Big Bend National Park, Texas. In June 2006 each arm had four 4 × 3 m plots. In April 2008 the authors added one plot per arm. They took two upper 0–15 cm soil samples per plot on each of seven dates. Duplicate laboratory determinations were subsamples. The mixed model treated plot identity as a random factor across dates. |
| E3 | DOI:10.1111/j.1365-2486.2011.02479.x; Fig. 3c,d and Results, p. 3568 | supports | In covered plots the mean daily range of soil temperature at 15 cm declined to 7.5 °C from 9.5 °C in exposed plots. Mean daytime maxima were 1.4 °C lower and mean nighttime minima 0.6 °C higher. Figure 3 plots five-day averages through December 2008. Mean daily soil temperature differed by only −0.3 °C. |
| E4 | DOI:10.1111/j.1365-2486.2011.02479.x; Fig. 4 and Table 1, p. 3569 | supports | The covered soil retained more water. Table 1 gives 5.24 ± 0.73% volumetric water content in exposed plots and 6.01 ± 0.77% in covered plots (mean ± SE, treatment F = 18.6, P &lt; .001). Figure 4 distinguishes values calculated from soil samples from 15 cm sensor readings that began in April 2008 in two plots per arm. Field shading changed both moisture and temperature variability. |
| E5 | DOI:10.1111/j.1365-2486.2011.02479.x; Table 1, biomass, efflux, nitrate and ammonium rows | supports | Table 1 gives 46.3 ± 4.3 and 98.8 ± 10.0 µg microbial biomass C per g soil in exposed and covered plots, respectively (means ± SE). The fumigation–extraction estimate was higher under shade (treatment F = 14.3, P &lt; .001). Date also had an effect. The date-by-treatment interaction was nonsignificant (F = 1.80). Figure 5a shows the seven visits from September 2006 to August 2008. In the four May–August 2008 visits, surface CO₂ efflux from exposed and covered soil averaged 0.87 ± 0.27 and 1.31 ± 0.40 µmol CO₂ m⁻² s⁻¹ (means ± SE, Table 1). The treatment effect had F = 6.09, P &lt; .05. Each plot value averaged three collar readings. Soil efflux includes roots and soil organisms. The two tabulated means imply a 51% increase, while the Results report 42%. Table 1 reports exchangeable nitrate-N of 6.55 ± 0.39 µg/g soil in exposed plots and 5.43 ± 0.32 µg/g in covered plots (means ± SE). Both treatment (F = 14.2, P &lt; .001) and its interaction with date (F = 2.66, P &lt; .05) were significant. These concentrations measure an extractable pool. Nitrogen transformation rates were not assayed. Exchangeable ammonium-N was 2.78 ± 0.33 µg/g soil in exposed plots and 2.46 ± 0.24 µg/g in covered plots (means ± SE). The overall treatment effect was nonsignificant (F = 0.30), whereas the date-by-treatment interaction had F = 6.52, P &lt; .001. The Results report an 18% reduction in the third year and no consistent difference in the first two years (Table 1 and Fig. 5c). |
| E6 | DOI:10.1111/j.1365-2486.2011.02479.x; Figure 5a–d and Results, p. 3570 | supports | Exchangeable ammonium-N was 2.78 ± 0.33 µg/g soil in exposed plots and 2.46 ± 0.24 µg/g in covered plots (means ± SE). The overall treatment effect was nonsignificant (F = 0.30), whereas the date-by-treatment interaction had F = 6.52, P &lt; .001. The Results report an 18% reduction in the third year and no consistent difference in the first two years (Table 1 and Fig. 5c). |
| E7 | reviews/structured/20261217T111446Z-avdat-soil-node-types/review.yaml; Avdat comparison | supports | The preceding review corrected the water and community node types for the Avdat rainfall experiment. |

## Limits And Additional Notes

- The field comparison involved one desert bajada and repeated plot visits. The two soil samples per plot and repeated analytical measurements cannot be counted as additional treatment plots.
- The covering altered temperature variability and moisture together. Their relationships to the measured endpoints remain associations.
- Surface carbon dioxide measurements combine sources. Neither the gas measurements nor the extractable nitrogen concentrations distinguish individual microbial processes.
- The ratio of mean CO₂ efflux in Table 1 differs from the authors’ reported average percentage difference. The paper does not give an averaging rule that reconciles the two.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T135646Z-big-bend-desert-soil-shading-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Soil shading, microbial biomass carbon and inorganic nitrogen at Big Bend
started_at: '2026-12-19T13:51:53.517547Z'
finished_at: '2026-12-19T13:56:46.386680Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The authors’ field design and published Table 1 were independently
    checked against Figures 3–5 and the seven sampling dates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Surface shading of a Chihuahuan Desert soil increased estimated microbial
  biomass carbon, narrowed the daily soil temperature range and increased water content.
  Extractable nitrate decreased, while ammonium varied by year.
source:
  git_revision: da3a2433f31b4cd2d6679a3d7c6acffa7c20cda9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: ad4666a8a8d4b8185e58107048295147cc158ff1d32b4a7734b22d841e555dc4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T111446Z-avdat-soil-node-types/review.yaml
    sha256: b06022390d1da5a55f6e085bb393af54f77b06fe2757f65b6be32f38a7be822e
    role: context
targets:
- target_id: habitatmech:GOLD.e2cd238930
  label: desert soil
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
scope:
  description: Van Gestel and colleagues compared exposed ground with a wood-fiber
    covering on desert soil in a creosote bajada at Big Bend National Park, Texas.
    In June 2006 each arm had four 4 × 3 m plots. In April 2008 the authors added
    one plot per arm. They took two upper 0–15 cm soil samples per plot on each of
    seven dates. Duplicate laboratory determinations were subsamples. The mixed model
    treated plot identity as a random factor across dates.
  selection: Both frozen GOLD paths identify desert soil. The source describes a field
    trial on upper soil in a Chihuahuan Desert bajada under creosote shrubs. Each
    archive attestation retains its original count and unit.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2cd238930
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert__f8795d72.yaml
  locator: GOLD desert soil definition and four prior graphs
  summary: Both frozen GOLD paths identify desert soil. The source describes a field
    trial on upper soil in a Chihuahuan Desert bajada under creosote shrubs. Each
    archive attestation retains its original count and unit.
  snapshot_sha256: ad4666a8a8d4b8185e58107048295147cc158ff1d32b4a7734b22d841e555dc4
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/j.1365-2486.2011.02479.x
  locator: Materials and Methods, pp. 3566–3567
  summary: Van Gestel and colleagues compared exposed ground with a wood-fiber covering
    on desert soil in a creosote bajada at Big Bend National Park, Texas. In June
    2006 each arm had four 4 × 3 m plots. In April 2008 the authors added one plot
    per arm. They took two upper 0–15 cm soil samples per plot on each of seven dates.
    Duplicate laboratory determinations were subsamples. The mixed model treated plot
    identity as a random factor across dates.
  snapshot_sha256: c54d32b1d987aeef94df5a5e7464e9839b7847ecd4df7474dcc0549f83e32493
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/j.1365-2486.2011.02479.x
  locator: Fig. 3c,d and Results, p. 3568
  summary: In covered plots the mean daily range of soil temperature at 15 cm declined
    to 7.5 °C from 9.5 °C in exposed plots. Mean daytime maxima were 1.4 °C lower
    and mean nighttime minima 0.6 °C higher. Figure 3 plots five-day averages through
    December 2008. Mean daily soil temperature differed by only −0.3 °C.
  snapshot_sha256: c8443ece17bd42bd620b1ac7025cf146402987144c88a4d0e192d43635bfafc4
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1111/j.1365-2486.2011.02479.x
  locator: Fig. 4 and Table 1, p. 3569
  summary: The covered soil retained more water. Table 1 gives 5.24 ± 0.73% volumetric
    water content in exposed plots and 6.01 ± 0.77% in covered plots (mean ± SE, treatment
    F = 18.6, P < .001). Figure 4 distinguishes values calculated from soil samples
    from 15 cm sensor readings that began in April 2008 in two plots per arm. Field
    shading changed both moisture and temperature variability.
  snapshot_sha256: 799f9e2dcf994b4f55c3cb11e990567991b5ec21830a4a0a150e5f051c0ddeb0
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1111/j.1365-2486.2011.02479.x
  locator: Table 1, biomass, efflux, nitrate and ammonium rows
  summary: Table 1 gives 46.3 ± 4.3 and 98.8 ± 10.0 µg microbial biomass C per g soil
    in exposed and covered plots, respectively (means ± SE). The fumigation–extraction
    estimate was higher under shade (treatment F = 14.3, P < .001). Date also had
    an effect. The date-by-treatment interaction was nonsignificant (F = 1.80). Figure
    5a shows the seven visits from September 2006 to August 2008. In the four May–August
    2008 visits, surface CO₂ efflux from exposed and covered soil averaged 0.87 ±
    0.27 and 1.31 ± 0.40 µmol CO₂ m⁻² s⁻¹ (means ± SE, Table 1). The treatment effect
    had F = 6.09, P < .05. Each plot value averaged three collar readings. Soil efflux
    includes roots and soil organisms. The two tabulated means imply a 51% increase,
    while the Results report 42%. Table 1 reports exchangeable nitrate-N of 6.55 ±
    0.39 µg/g soil in exposed plots and 5.43 ± 0.32 µg/g in covered plots (means ±
    SE). Both treatment (F = 14.2, P < .001) and its interaction with date (F = 2.66,
    P < .05) were significant. These concentrations measure an extractable pool. Nitrogen
    transformation rates were not assayed. Exchangeable ammonium-N was 2.78 ± 0.33
    µg/g soil in exposed plots and 2.46 ± 0.24 µg/g in covered plots (means ± SE).
    The overall treatment effect was nonsignificant (F = 0.30), whereas the date-by-treatment
    interaction had F = 6.52, P < .001. The Results report an 18% reduction in the
    third year and no consistent difference in the first two years (Table 1 and Fig.
    5c).
  snapshot_sha256: 799f9e2dcf994b4f55c3cb11e990567991b5ec21830a4a0a150e5f051c0ddeb0
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1111/j.1365-2486.2011.02479.x
  locator: Figure 5a–d and Results, p. 3570
  summary: Exchangeable ammonium-N was 2.78 ± 0.33 µg/g soil in exposed plots and
    2.46 ± 0.24 µg/g in covered plots (means ± SE). The overall treatment effect was
    nonsignificant (F = 0.30), whereas the date-by-treatment interaction had F = 6.52,
    P < .001. The Results report an 18% reduction in the third year and no consistent
    difference in the first two years (Table 1 and Fig. 5c).
  snapshot_sha256: 7a09013f527b4396e3e915b73514cbe422f242618f5b2ee067558b0e0af1d688
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261217T111446Z-avdat-soil-node-types/review.yaml
  locator: Avdat comparison
  summary: The preceding review corrected the water and community node types for the
    Avdat rainfall experiment.
  snapshot_sha256: b06022390d1da5a55f6e085bb393af54f77b06fe2757f65b6be32f38a7be822e
  accessed_at: '2026-12-19T13:56:46.386680Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/desert__f8795d72.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/big-bend-desert-soil-shading-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/big-bend-desert-soil-shading-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/big-bend-desert-soil-shading-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2cd238930
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil shading, microbial biomass carbon and inorganic nitrogen at Big Bend
  outcome: supported
  summary: Van Gestel and colleagues compared exposed ground with a wood-fiber covering
    on desert soil in a creosote bajada at Big Bend National Park, Texas. In June
    2006 each arm had four 4 × 3 m plots. In April 2008 the authors added one plot
    per arm. They took two upper 0–15 cm soil samples per plot on each of seven dates.
    Duplicate laboratory determinations were subsamples. The mixed model treated plot
    identity as a random factor across dates. In covered plots the mean daily range
    of soil temperature at 15 cm declined to 7.5 °C from 9.5 °C in exposed plots.
    Mean daytime maxima were 1.4 °C lower and mean nighttime minima 0.6 °C higher.
    Figure 3 plots five-day averages through December 2008. Mean daily soil temperature
    differed by only −0.3 °C. The covered soil retained more water. Table 1 gives
    5.24 ± 0.73% volumetric water content in exposed plots and 6.01 ± 0.77% in covered
    plots (mean ± SE, treatment F = 18.6, P < .001). Figure 4 distinguishes values
    calculated from soil samples from 15 cm sensor readings that began in April 2008
    in two plots per arm. Field shading changed both moisture and temperature variability.
    Table 1 gives 46.3 ± 4.3 and 98.8 ± 10.0 µg microbial biomass C per g soil in
    exposed and covered plots, respectively (means ± SE). The fumigation–extraction
    estimate was higher under shade (treatment F = 14.3, P < .001). Date also had
    an effect. The date-by-treatment interaction was nonsignificant (F = 1.80). Figure
    5a shows the seven visits from September 2006 to August 2008. In the four May–August
    2008 visits, surface CO₂ efflux from exposed and covered soil averaged 0.87 ±
    0.27 and 1.31 ± 0.40 µmol CO₂ m⁻² s⁻¹ (means ± SE, Table 1). The treatment effect
    had F = 6.09, P < .05. Each plot value averaged three collar readings. Soil efflux
    includes roots and soil organisms. The two tabulated means imply a 51% increase,
    while the Results report 42%. Table 1 reports exchangeable nitrate-N of 6.55 ±
    0.39 µg/g soil in exposed plots and 5.43 ± 0.32 µg/g in covered plots (means ±
    SE). Both treatment (F = 14.2, P < .001) and its interaction with date (F = 2.66,
    P < .05) were significant. These concentrations measure an extractable pool. Nitrogen
    transformation rates were not assayed. Exchangeable ammonium-N was 2.78 ± 0.33
    µg/g soil in exposed plots and 2.46 ± 0.24 µg/g in covered plots (means ± SE).
    The overall treatment effect was nonsignificant (F = 0.30), whereas the date-by-treatment
    interaction had F = 6.52, P < .001. The Results report an 18% reduction in the
    third year and no consistent difference in the first two years (Table 1 and Fig.
    5c).
  target_ids:
  - habitatmech:GOLD.e2cd238930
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
  issue_key: big-bend-desert-soil-shading-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The desert soil record lacks the Big Bend field trial of shade and microbial
    biomass
  description: Surface shading of a Chihuahuan Desert soil increased estimated microbial
    biomass carbon, narrowed the daily soil temperature range and increased water
    content. Extractable nitrate decreased, while ammonium varied by year.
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
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field shade comparison, measured soil microclimate and microbial
    biomass, and the separate efflux and extractable nitrogen responses.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the four earlier studies, both frozen source attestations and their counts.
  - Identify the assigned field covering and its simultaneous effects on soil moisture
    and temperature.
  - Check the experimental units, the Table 1 means and standard errors, and the ammonium
    treatment null against the original.
  target_ids:
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Authoritative study graph
limitations:
- The field comparison involved one desert bajada and repeated plot visits. The two
  soil samples per plot and repeated analytical measurements cannot be counted as
  additional treatment plots.
- The covering altered temperature variability and moisture together. Their relationships
  to the measured endpoints remain associations.
- Surface carbon dioxide measurements combine sources. Neither the gas measurements
  nor the extractable nitrogen concentrations distinguish individual microbial processes.
- The ratio of mean CO₂ efflux in Table 1 differs from the authors’ reported average
  percentage difference. The paper does not give an averaging rule that reconciles
  the two.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111446Z-avdat-soil-node-types
  relationship: The preceding review corrected the water and community node types
    for the Avdat rainfall experiment.
```
