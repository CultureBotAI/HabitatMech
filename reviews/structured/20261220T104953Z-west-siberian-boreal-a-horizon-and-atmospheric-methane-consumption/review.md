# Atmospheric methane consumption in boreal forest A-horizon soil near Khanty-Mansiysk

- Review: 20261220T104953Z-west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T10:47:53.922516Z
- Finished UTC: 2026-12-20T10:49:53.604886Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The investigators measured methane loss from the headspace of bottles containing sieved A-horizon soil. The fitted consumption rate was higher in this horizon than in the three deeper intervals and declined as the proportion of water-filled pore space increased.

## Scope And Provenance

The 3–5 cm mineral A-horizon soil beneath Siberian pine, mixed and aspen forest on the second terrace of the Ob River near Khanty-Mansiysk in West Siberia.

Selection: Table 1 identifies the 3–5 cm samples as A horizon in all three stands. The same profiles include a deeper C horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base be135f9f959956dc8f70faca8dba994658a2c303.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.43959eab56 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml | generated | boreal forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.43959eab56 | The native validation passed. |

## Scientific And Domain Assessments

### How rapidly did ambient methane decline over boreal forest A-horizon soil, and how did the rate vary with depth and water-filled pore space?

evidence: supported. Targets: habitatmech:GOLD.43959eab56.

The investigators measured methane loss from the headspace of bottles containing sieved A-horizon soil. The fitted consumption rate was higher in this horizon than in the three deeper intervals and declined as the proportion of water-filled pore space increased.

## Findings

### F1: Three existing A-horizon graphs cover nutrient pools, marker abundance and short-term substrate responses. The Siberian study supplies a separate ambient methane consumption assay.

minor / open / confirmed; issue key: west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption.

The investigators measured methane loss from the headspace of bottles containing sieved A-horizon soil. The fitted consumption rate was higher in this horizon than in the three deeper intervals and declined as the proportion of water-filled pore space increased.

## Recommended Actions And Acceptance Checks

### ACT1

Add measurements of methane consumption in sampled boreal A-horizon soil and their depth and moisture comparisons.

- Verify the named A horizon and its position above the E horizon.
- Check the fitted headspace rate, dry-mass denominator, spatial samples and repeated dates.
- Check the depth-specific predictor comparisons and preserve the three preceding A-horizon graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml; Native identity and source attestation | supports | Table 1 identifies the 3–5 cm samples as A horizon in all three stands. The same profiles include a deeper C horizon. |
| E2 | https://doi.org/10.3390/f12121738; Methods §§2.1 and 2.3, Figure 1 and Table 1. | supports | Table 1 identifies the 3–5 cm samples as A-horizon soil. At each of the three stands, two spatial samples per depth were taken in May, July and September 2018. The A stratum contributed 18 of the 72 sample observations. The investigators averaged two or three bottle incubations per soil sample. Each forest type was represented by one stand. |
| E3 | https://doi.org/10.3390/f12121738; Methods §§2.3 and 2.6 and Results §3.2, first paragraph. | supports | The A-horizon methane-consumption rate averaged 3.21 ± 0.64 ng CH₄ per g dry soil per hour (mean ± SEM). The authors fitted first-order disappearance to four headspace methane measurements per bottle and expressed the rate at 1.33 mg CH₄ per m³. No inactive-soil comparison or isotope-labelled product was reported. |
| E4 | https://doi.org/10.3390/f12121738; §2.1, soil profile, §2.6, Tukey correction, §3.2 and Table 2, depth main effect. | supports | The reported means ± SEM at 3–5, 10–12, 20–22 and 30–32 cm were 3.21 ± 0.64, 1.37 ± 0.35, 0.53 ± 0.23 and 0.15 ± 0.04 ng CH₄ per g dry soil per hour, respectively. The authors report significant differences between all four sampled depths. The 30–32 cm estimate represents the separate C horizon. Table 2 reports a depth effect of ω² = 0.48 (P &lt; 0.001). |
| E5 | https://doi.org/10.3390/f12121738; Figure 4A and §3.2, depth-specific relationships, and §2.5, pore-space estimates. | supports | At 3–5 cm, methane consumption declined as water-filled pore space increased. Water-filled pore space was the only significant predictor examined at this depth in Figure 4. Pore-water occupancy was observed in the field and gas consumption was measured in the soil incubation. |
| E6 | https://doi.org/10.3390/f12121738; Figure 4B, §3.2 and Table 2 footnote a, earlier abundance source. | supports | Figure 4B and its accompanying Results report no significant association between methanotroph abundance and methane consumption at 3–5 cm. At the two deepest intervals there was a positive association. The A-horizon result does not identify the population responsible for the observed gas consumption. |

## Limits And Additional Notes

- Each forest type was represented by one stand. Two spatial samples per depth at each stand and visit supplied the observations. The three visits revisited the same stands.
- Gas disappearance was measured directly. The study did not track oxidation products or carbon incorporation and reported no inactive-soil comparator. The rate was standardized to an atmospheric methane concentration.
- Depth and water-filled pore space varied naturally. The surface chamber series measured exchange across the soil profile. The contribution of individual microbial groups remains unresolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T104953Z-west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption
kind: record
repository: CultureBotAI/HabitatMech
title: Atmospheric methane consumption in boreal forest A-horizon soil near Khanty-Mansiysk
started_at: '2026-12-20T10:47:53.922516Z'
finished_at: '2026-12-20T10:49:53.604886Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Match Table 1 and Methods to the sampled horizon, distinguish
    the soil incubations from field chamber fluxes, and verify the depth-specific
    rate estimates and Figure 4 associations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The investigators measured methane loss from the headspace of bottles containing
  sieved A-horizon soil. The fitted consumption rate was higher in this horizon than
  in the three deeper intervals and declined as the proportion of water-filled pore
  space increased.
source:
  git_revision: be135f9f959956dc8f70faca8dba994658a2c303
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
    sha256: dac40ba0115c9f8b78c767eaaebbd8d20f46292bcc92c7d72176379d60a37363
    role: target
  - path: reviews/structured/20261218T073456Z-oulanka-boreal-mineral-a-horizon-carbon-and-respiration/review.yaml
    sha256: 811f554ea32dacfe6ff203b9a51da499bc356e600abc23e3124528eb4fe57c3b
    role: context
targets:
- target_id: habitatmech:GOLD.43959eab56
  label: boreal forest soil A horizon
  path: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: The 3–5 cm mineral A-horizon soil beneath Siberian pine, mixed and
    aspen forest on the second terrace of the Ob River near Khanty-Mansiysk in West
    Siberia.
  selection: Table 1 identifies the 3–5 cm samples as A horizon in all three stands.
    The same profiles include a deeper C horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.43959eab56
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  locator: Native identity and source attestation
  summary: Table 1 identifies the 3–5 cm samples as A horizon in all three stands.
    The same profiles include a deeper C horizon.
  snapshot_sha256: dac40ba0115c9f8b78c767eaaebbd8d20f46292bcc92c7d72176379d60a37363
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/f12121738
  locator: Methods §§2.1 and 2.3, Figure 1 and Table 1.
  summary: Table 1 identifies the 3–5 cm samples as A-horizon soil. At each of the
    three stands, two spatial samples per depth were taken in May, July and September
    2018. The A stratum contributed 18 of the 72 sample observations. The investigators
    averaged two or three bottle incubations per soil sample. Each forest type was
    represented by one stand.
  snapshot_sha256: 1696f82734deca6f5f097943649cba88b93047c93116245fda6bc2f443b1f70c
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/f12121738
  locator: Methods §§2.3 and 2.6 and Results §3.2, first paragraph.
  summary: The A-horizon methane-consumption rate averaged 3.21 ± 0.64 ng CH₄ per
    g dry soil per hour (mean ± SEM). The authors fitted first-order disappearance
    to four headspace methane measurements per bottle and expressed the rate at 1.33
    mg CH₄ per m³. No inactive-soil comparison or isotope-labelled product was reported.
  snapshot_sha256: 1696f82734deca6f5f097943649cba88b93047c93116245fda6bc2f443b1f70c
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/f12121738
  locator: §2.1, soil profile, §2.6, Tukey correction, §3.2 and Table 2, depth main
    effect.
  summary: The reported means ± SEM at 3–5, 10–12, 20–22 and 30–32 cm were 3.21 ±
    0.64, 1.37 ± 0.35, 0.53 ± 0.23 and 0.15 ± 0.04 ng CH₄ per g dry soil per hour,
    respectively. The authors report significant differences between all four sampled
    depths. The 30–32 cm estimate represents the separate C horizon. Table 2 reports
    a depth effect of ω² = 0.48 (P < 0.001).
  snapshot_sha256: 1696f82734deca6f5f097943649cba88b93047c93116245fda6bc2f443b1f70c
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/f12121738
  locator: Figure 4A and §3.2, depth-specific relationships, and §2.5, pore-space
    estimates.
  summary: At 3–5 cm, methane consumption declined as water-filled pore space increased.
    Water-filled pore space was the only significant predictor examined at this depth
    in Figure 4. Pore-water occupancy was observed in the field and gas consumption
    was measured in the soil incubation.
  snapshot_sha256: 1696f82734deca6f5f097943649cba88b93047c93116245fda6bc2f443b1f70c
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/f12121738
  locator: Figure 4B, §3.2 and Table 2 footnote a, earlier abundance source.
  summary: Figure 4B and its accompanying Results report no significant association
    between methanotroph abundance and methane consumption at 3–5 cm. At the two deepest
    intervals there was a positive association. The A-horizon result does not identify
    the population responsible for the observed gas consumption.
  snapshot_sha256: 1696f82734deca6f5f097943649cba88b93047c93116245fda6bc2f443b1f70c
  accessed_at: '2026-12-20T10:49:53.604886Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/boreal_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elba-seagrass-root-tracer/.temp/west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.43959eab56
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How rapidly did ambient methane decline over boreal forest A-horizon soil,
    and how did the rate vary with depth and water-filled pore space?
  outcome: supported
  summary: The investigators measured methane loss from the headspace of bottles containing
    sieved A-horizon soil. The fitted consumption rate was higher in this horizon
    than in the three deeper intervals and declined as the proportion of water-filled
    pore space increased.
  target_ids:
  - habitatmech:GOLD.43959eab56
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: west-siberian-boreal-a-horizon-and-atmospheric-methane-consumption
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Three existing A-horizon graphs cover nutrient pools, marker abundance and
    short-term substrate responses. The Siberian study supplies a separate ambient
    methane consumption assay.
  description: The investigators measured methane loss from the headspace of bottles
    containing sieved A-horizon soil. The fitted consumption rate was higher in this
    horizon than in the three deeper intervals and declined as the proportion of water-filled
    pore space increased.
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
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add measurements of methane consumption in sampled boreal A-horizon
    soil and their depth and moisture comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the named A horizon and its position above the E horizon.
  - Check the fitted headspace rate, dry-mass denominator, spatial samples and repeated
    dates.
  - Check the depth-specific predictor comparisons and preserve the three preceding
    A-horizon graphs.
  target_ids:
  - habitatmech:GOLD.43959eab56
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- Each forest type was represented by one stand. Two spatial samples per depth at
  each stand and visit supplied the observations. The three visits revisited the same
  stands.
- Gas disappearance was measured directly. The study did not track oxidation products
  or carbon incorporation and reported no inactive-soil comparator. The rate was standardized
  to an atmospheric methane concentration.
- Depth and water-filled pore space varied naturally. The surface chamber series measured
  exchange across the soil profile. The contribution of individual microbial groups
  remains unresolved.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T073456Z-oulanka-boreal-mineral-a-horizon-carbon-and-respiration
  relationship: follows_up
```
