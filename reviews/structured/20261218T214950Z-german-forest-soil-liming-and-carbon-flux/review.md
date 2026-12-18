# Forest-floor carbon stocks and soil gas exchange under long-term liming and re-liming in German forests

- Review: 20261218T214950Z-german-forest-soil-liming-and-carbon-flux
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:48:20.623918Z
- Finished UTC: 2026-12-18T21:49:50.976081Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The long-term plot pairs differed in forest-floor carbon stocks. At three beech sites, renewed liming was followed by higher CO₂ efflux at two sites, and Dassel already showed stronger net methane uptake before the new application.

## Scope And Provenance

Organic carbon in the forest floor and mineral soil, measured chamber exchange of CO₂ and CH₄, and isotope-estimated lime-derived CO₂.

Selection: Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest sites in Germany had one control plot adjoining one plot that had received lime. The cumulative application ranged from 2 to 9 metric tons per hectare. At most sites 20–30 years had elapsed since the last application. Two spruce sites lacked bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At each of four locations per plot the authors combined three nearby samples per depth. These are within-plot subsamples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8a6b80bc9a8defd1bbe540ce39fbd5e2f9720a25.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002261 | The native validation passed. |
| overlay | passed | True | ENVO:00002261 | The native validation passed. |
| strict | passed | True | ENVO:00002261 | The native validation passed. |

## Scientific And Domain Assessments

### Organic-layer stock differences and soil CO₂ and CH₄ exchange in paired limed and control plots

evidence: supported. Targets: ENVO:00002261.

Fig. 3a and §3.3. Relative to their paired controls, limed forest floors held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126 ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction. The historical series was a subset of these sites. Fig. 5a–c. Dassel CO₂ flux was similar in the two plots during the three visits before re-liming (P = 0.49). At the last autumn visit the limed and control means were approximately 158 and 112 mg CO₂-C/m²/h. The site comparison after re-liming gave P &lt; 0.01. At 6–10 months the three-site mean difference was +23 ± 7% in the limed plots. The figure gives site tests of P &lt; 0.01 at Dassel, P = 0.23 at Sellhorn and P = 0.02 at Göhrde. Each site contributed one limed and one control plot. Chambers measured net surface efflux including multiple carbon sources. Fig. 5a–c and §2.4. After a rewetting event five days after re-liming at Dassel, the investigators estimated a short peak of 23% of total CO₂ originating from lime. The estimated share averaged 2.7% across the first two months at Dassel and 0.7 ± 0.5% across the three sites the following spring. Chamber CO₂ and lime were analyzed for carbon isotopes. The source shares were calculated with a two-pool isotope model that assumes a common biological isotope signature in each pair and isotopic equilibrium. The spring 23% increase of total efflux is a separate comparison.

## Findings

### F1: The forest soil record lacks the measured response to field re-liming and the paired forest-floor carbon assessment

minor / open / confirmed; issue key: german-forest-soil-liming-and-carbon-flux.

Fig. 3a and §3.3. Relative to their paired controls, limed forest floors held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126 ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction. The historical series was a subset of these sites. Fig. 5a–c. Dassel CO₂ flux was similar in the two plots during the three visits before re-liming (P = 0.49). At the last autumn visit the limed and control means were approximately 158 and 112 mg CO₂-C/m²/h. The site comparison after re-liming gave P &lt; 0.01. At 6–10 months the three-site mean difference was +23 ± 7% in the limed plots. The figure gives site tests of P &lt; 0.01 at Dassel, P = 0.23 at Sellhorn and P = 0.02 at Göhrde. Each site contributed one limed and one control plot. Chambers measured net surface efflux including multiple carbon sources. Fig. 5a–c and §2.4. After a rewetting event five days after re-liming at Dassel, the investigators estimated a short peak of 23% of total CO₂ originating from lime. The estimated share averaged 2.7% across the first two months at Dassel and 0.7 ± 0.5% across the three sites the following spring. Chamber CO₂ and lime were analyzed for carbon isotopes. The source shares were calculated with a two-pool isotope model that assumes a common biological isotope signature in each pair and isotopic equilibrium. The spring 23% increase of total efflux is a separate comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured paired soil-stock and net chamber-gas contrasts, the pre-existing methane difference, and the limits of the isotope-derived lime share.

- Confirm which treatments, sites and layers contributed stocks and trace gas observations.
- Check the sign, timing and site-specific P values against Fig. 5 and preserve the two distinct 23% results.
- Distinguish paired plots from chamber subsamples and model-estimated source shares.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil.yaml; Native identity and source attestation | supports | Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest sites in Germany had one control plot adjoining one plot that had received lime. The cumulative application ranged from 2 to 9 metric tons per hectare. At most sites 20–30 years had elapsed since the last application. Two spruce sites lacked bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At each of four locations per plot the authors combined three nearby samples per depth. These are within-plot subsamples. |
| E2 | https://doi.org/10.5194/soil-9-39-2023; Methods §§2.1–2.2, Table 1 and supplemental Table S1 | supports | Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest sites in Germany had one control plot adjoining one plot that had received lime. The cumulative application ranged from 2 to 9 metric tons per hectare. At most sites 20–30 years had elapsed since the last application. Two spruce sites lacked bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At each of four locations per plot the authors combined three nearby samples per depth. These are within-plot subsamples. |
| E3 | https://doi.org/10.5194/soil-9-39-2023; Fig. 3a, abstract and §3.3 on forest-floor and mineral carbon | supports | Fig. 3a and §3.3. Relative to their paired controls, limed forest floors held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126 ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction. The historical series was a subset of these sites. |
| E4 | https://doi.org/10.5194/soil-9-39-2023; Fig. 5 caption and §§2.3–2.5, site and plot design | supports | Fig. 5 and §§2.3–2.5. In August–September 2020 researchers reapplied 3 Mg CaCO₃ equivalent/ha to the previously limed plots at Dassel 4227, Sellhorn 34 and Göhrde 157. Four permanent chamber positions per plot supplied repeated measurements of total surface CO₂ and CH₄ flux. The plot pairs were each at a different beech forest. At Dassel, three visits before the 7 September application and subsequent visits through 3 November captured the immediate contrast. All three sites were visited in spring and early summer 2021. Site-specific tests used date as a random effect. |
| E5 | https://doi.org/10.5194/soil-9-39-2023; Fig. 5a–c and §3.4, surface CO₂ and site tests | supports | Fig. 5a–c. Dassel CO₂ flux was similar in the two plots during the three visits before re-liming (P = 0.49). At the last autumn visit the limed and control means were approximately 158 and 112 mg CO₂-C/m²/h. The site comparison after re-liming gave P &lt; 0.01. At 6–10 months the three-site mean difference was +23 ± 7% in the limed plots. The figure gives site tests of P &lt; 0.01 at Dassel, P = 0.23 at Sellhorn and P = 0.02 at Göhrde. Each site contributed one limed and one control plot. Chambers measured net surface efflux including multiple carbon sources. |
| E6 | https://doi.org/10.5194/soil-9-39-2023; Fig. 5d–f, sign of CH₄ exchange before and after re-liming | supports | Fig. 5d–f. Negative CH₄ flux signifies consumption. In the three Dassel visits before re-liming, limed-plot means were roughly −105 to −130 µg CH₄-C/m²/h and control means roughly −55 to −70 (P &lt; 0.01). At the last autumn visit values were about −69 and −30, respectively. Flux remained more negative in the limed plot, with stronger net uptake. This separation already existed before the fresh application. Results describe the signed flux as lower in one passage and report approximately twice the uptake across the spring series. Each site panel reports P &lt; 0.01. |
| E7 | https://doi.org/10.5194/soil-9-39-2023; Fig. 5a–c, §2.4 and §3.4, estimated lime-derived fraction | supports | Fig. 5a–c and §2.4. After a rewetting event five days after re-liming at Dassel, the investigators estimated a short peak of 23% of total CO₂ originating from lime. The estimated share averaged 2.7% across the first two months at Dassel and 0.7 ± 0.5% across the three sites the following spring. Chamber CO₂ and lime were analyzed for carbon isotopes. The source shares were calculated with a two-pool isotope model that assumes a common biological isotope signature in each pair and isotopic equilibrium. The spring 23% increase of total efflux is a separate comparison. |

## Limits And Additional Notes

- Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest sites in Germany had one control plot adjoining one plot that had received lime. The cumulative application ranged from 2 to 9 metric tons per hectare. At most sites 20–30 years had elapsed since the last application. Two spruce sites lacked bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At each of four locations per plot the authors combined three nearby samples per depth. These are within-plot subsamples.
- Fig. 5 and §§2.3–2.5. In August–September 2020 researchers reapplied 3 Mg CaCO₃ equivalent/ha to the previously limed plots at Dassel 4227, Sellhorn 34 and Göhrde 157. Four permanent chamber positions per plot supplied repeated measurements of total surface CO₂ and CH₄ flux. The plot pairs were each at a different beech forest. At Dassel, three visits before the 7 September application and subsequent visits through 3 November captured the immediate contrast. All three sites were visited in spring and early summer 2021. Site-specific tests used date as a random effect.
- The sites differed in original lime dose and application years. The three gas sites sampled after re-liming had different prior histories. The two reported uncertainties for the forest-floor loss differ between the abstract and Results.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T214950Z-german-forest-soil-liming-and-carbon-flux
kind: record
repository: CultureBotAI/HabitatMech
title: Forest-floor carbon stocks and soil gas exchange under long-term liming and
  re-liming in German forests
started_at: '2026-12-18T21:48:20.623918Z'
finished_at: '2026-12-18T21:49:50.976081Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The journal original and supplement were checked for independent
    sites, time intervals, the sign of methane exchange, precision of carbon stocks
    and the fitted isotope source estimate. A second reader independently checked
    the three site tests and signed methane points.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The long-term plot pairs differed in forest-floor carbon stocks. At three
  beech sites, renewed liming was followed by higher CO₂ efflux at two sites, and
  Dassel already showed stronger net methane uptake before the new application.
source:
  git_revision: 8a6b80bc9a8defd1bbe540ce39fbd5e2f9720a25
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: 817c798cf007b1c16ea7bdc8f7fdc30652c21c90c783a72afda4aeb22c2cc60f
    role: target
  - path: reviews/structured/20261218T071620Z-sala-forest-soil-litter-and-mor-measurements/review.yaml
    sha256: 0fc7aa7d7b34728607cc6e22e206a2ed783b3bd845a84c1d910955027ce92ff5
    role: context
targets:
- target_id: ENVO:00002261
  label: forest soil
  path: data/habitats/terrestrial/forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Organic carbon in the forest floor and mineral soil, measured chamber
    exchange of CO₂ and CH₄, and isotope-estimated lime-derived CO₂.
  selection: Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest
    sites in Germany had one control plot adjoining one plot that had received lime.
    The cumulative application ranged from 2 to 9 metric tons per hectare. At most
    sites 20–30 years had elapsed since the last application. Two spruce sites lacked
    bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At
    each of four locations per plot the authors combined three nearby samples per
    depth. These are within-plot subsamples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002261
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil.yaml
  locator: Native identity and source attestation
  summary: Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest
    sites in Germany had one control plot adjoining one plot that had received lime.
    The cumulative application ranged from 2 to 9 metric tons per hectare. At most
    sites 20–30 years had elapsed since the last application. Two spruce sites lacked
    bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At
    each of four locations per plot the authors combined three nearby samples per
    depth. These are within-plot subsamples.
  snapshot_sha256: 817c798cf007b1c16ea7bdc8f7fdc30652c21c90c783a72afda4aeb22c2cc60f
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Methods §§2.1–2.2, Table 1 and supplemental Table S1
  summary: Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest
    sites in Germany had one control plot adjoining one plot that had received lime.
    The cumulative application ranged from 2 to 9 metric tons per hectare. At most
    sites 20–30 years had elapsed since the last application. Two spruce sites lacked
    bulk density for mineral soil, leaving 26 paired profiles at mineral depths. At
    each of four locations per plot the authors combined three nearby samples per
    depth. These are within-plot subsamples.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Fig. 3a, abstract and §3.3 on forest-floor and mineral carbon
  summary: Fig. 3a and §3.3. Relative to their paired controls, limed forest floors
    held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg
    C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured
    carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The
    pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from
    forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126
    ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction.
    The historical series was a subset of these sites.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Fig. 5 caption and §§2.3–2.5, site and plot design
  summary: Fig. 5 and §§2.3–2.5. In August–September 2020 researchers reapplied 3
    Mg CaCO₃ equivalent/ha to the previously limed plots at Dassel 4227, Sellhorn
    34 and Göhrde 157. Four permanent chamber positions per plot supplied repeated
    measurements of total surface CO₂ and CH₄ flux. The plot pairs were each at a
    different beech forest. At Dassel, three visits before the 7 September application
    and subsequent visits through 3 November captured the immediate contrast. All
    three sites were visited in spring and early summer 2021. Site-specific tests
    used date as a random effect.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Fig. 5a–c and §3.4, surface CO₂ and site tests
  summary: Fig. 5a–c. Dassel CO₂ flux was similar in the two plots during the three
    visits before re-liming (P = 0.49). At the last autumn visit the limed and control
    means were approximately 158 and 112 mg CO₂-C/m²/h. The site comparison after
    re-liming gave P < 0.01. At 6–10 months the three-site mean difference was +23
    ± 7% in the limed plots. The figure gives site tests of P < 0.01 at Dassel, P
    = 0.23 at Sellhorn and P = 0.02 at Göhrde. Each site contributed one limed and
    one control plot. Chambers measured net surface efflux including multiple carbon
    sources.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Fig. 5d–f, sign of CH₄ exchange before and after re-liming
  summary: Fig. 5d–f. Negative CH₄ flux signifies consumption. In the three Dassel
    visits before re-liming, limed-plot means were roughly −105 to −130 µg CH₄-C/m²/h
    and control means roughly −55 to −70 (P < 0.01). At the last autumn visit values
    were about −69 and −30, respectively. Flux remained more negative in the limed
    plot, with stronger net uptake. This separation already existed before the fresh
    application. Results describe the signed flux as lower in one passage and report
    approximately twice the uptake across the spring series. Each site panel reports
    P < 0.01.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.5194/soil-9-39-2023
  locator: Fig. 5a–c, §2.4 and §3.4, estimated lime-derived fraction
  summary: Fig. 5a–c and §2.4. After a rewetting event five days after re-liming at
    Dassel, the investigators estimated a short peak of 23% of total CO₂ originating
    from lime. The estimated share averaged 2.7% across the first two months at Dassel
    and 0.7 ± 0.5% across the three sites the following spring. Chamber CO₂ and lime
    were analyzed for carbon isotopes. The source shares were calculated with a two-pool
    isotope model that assumes a common biological isotope signature in each pair
    and isotopic equilibrium. The spring 23% increase of total efflux is a separate
    comparison.
  snapshot_sha256: 3edc3ef10012320fe410196e7f11f86e6eb0075bf20d3c710e10cd2f9803c6c6
  accessed_at: '2026-12-18T21:49:50.976081Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/german-forest-soil-liming-and-carbon-flux/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/german-forest-soil-liming-and-carbon-flux/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/german-forest-soil-liming-and-carbon-flux/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002261
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Organic-layer stock differences and soil CO₂ and CH₄ exchange in paired limed
    and control plots
  outcome: supported
  summary: Fig. 3a and §3.3. Relative to their paired controls, limed forest floors
    held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg
    C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured
    carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The
    pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from
    forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126
    ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction.
    The historical series was a subset of these sites. Fig. 5a–c. Dassel CO₂ flux
    was similar in the two plots during the three visits before re-liming (P = 0.49).
    At the last autumn visit the limed and control means were approximately 158 and
    112 mg CO₂-C/m²/h. The site comparison after re-liming gave P < 0.01. At 6–10
    months the three-site mean difference was +23 ± 7% in the limed plots. The figure
    gives site tests of P < 0.01 at Dassel, P = 0.23 at Sellhorn and P = 0.02 at Göhrde.
    Each site contributed one limed and one control plot. Chambers measured net surface
    efflux including multiple carbon sources. Fig. 5a–c and §2.4. After a rewetting
    event five days after re-liming at Dassel, the investigators estimated a short
    peak of 23% of total CO₂ originating from lime. The estimated share averaged 2.7%
    across the first two months at Dassel and 0.7 ± 0.5% across the three sites the
    following spring. Chamber CO₂ and lime were analyzed for carbon isotopes. The
    source shares were calculated with a two-pool isotope model that assumes a common
    biological isotope signature in each pair and isotopic equilibrium. The spring
    23% increase of total efflux is a separate comparison.
  target_ids:
  - ENVO:00002261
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
  issue_key: german-forest-soil-liming-and-carbon-flux
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The forest soil record lacks the measured response to field re-liming and
    the paired forest-floor carbon assessment
  description: Fig. 3a and §3.3. Relative to their paired controls, limed forest floors
    held 34 ± 12% less organic carbon. The Results give a deficit of 8.4 ± 3.6 Mg
    C/ha while the abstract gives 8.4 ± 1.7 Mg C/ha. The mean differences in measured
    carbon content and forest-floor dry mass were −8.8 ± 2.4% and −26.1 ± 6.7%. The
    pooled mineral-soil stock difference was nonsignificant. Whole-profile stock from
    forest floor through 60 cm averaged 132 ± 12 Mg C/ha in control plots and 126
    ± 12 Mg C/ha in limed plots. Mineral stocks used an equivalent soil mass correction.
    The historical series was a subset of these sites. Fig. 5a–c. Dassel CO₂ flux
    was similar in the two plots during the three visits before re-liming (P = 0.49).
    At the last autumn visit the limed and control means were approximately 158 and
    112 mg CO₂-C/m²/h. The site comparison after re-liming gave P < 0.01. At 6–10
    months the three-site mean difference was +23 ± 7% in the limed plots. The figure
    gives site tests of P < 0.01 at Dassel, P = 0.23 at Sellhorn and P = 0.02 at Göhrde.
    Each site contributed one limed and one control plot. Chambers measured net surface
    efflux including multiple carbon sources. Fig. 5a–c and §2.4. After a rewetting
    event five days after re-liming at Dassel, the investigators estimated a short
    peak of 23% of total CO₂ originating from lime. The estimated share averaged 2.7%
    across the first two months at Dassel and 0.7 ± 0.5% across the three sites the
    following spring. Chamber CO₂ and lime were analyzed for carbon isotopes. The
    source shares were calculated with a two-pool isotope model that assumes a common
    biological isotope signature in each pair and isotopic equilibrium. The spring
    23% increase of total efflux is a separate comparison.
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
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured paired soil-stock and net chamber-gas contrasts, the
    pre-existing methane difference, and the limits of the isotope-derived lime share.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm which treatments, sites and layers contributed stocks and trace gas observations.
  - Check the sign, timing and site-specific P values against Fig. 5 and preserve
    the two distinct 23% results.
  - Distinguish paired plots from chamber subsamples and model-estimated source shares.
  target_ids:
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative study graph
limitations:
- Van Straaten et al., Methods §2.1 and Table 1. Each of 28 mature forest sites in
  Germany had one control plot adjoining one plot that had received lime. The cumulative
  application ranged from 2 to 9 metric tons per hectare. At most sites 20–30 years
  had elapsed since the last application. Two spruce sites lacked bulk density for
  mineral soil, leaving 26 paired profiles at mineral depths. At each of four locations
  per plot the authors combined three nearby samples per depth. These are within-plot
  subsamples.
- Fig. 5 and §§2.3–2.5. In August–September 2020 researchers reapplied 3 Mg CaCO₃
  equivalent/ha to the previously limed plots at Dassel 4227, Sellhorn 34 and Göhrde
  157. Four permanent chamber positions per plot supplied repeated measurements of
  total surface CO₂ and CH₄ flux. The plot pairs were each at a different beech forest.
  At Dassel, three visits before the 7 September application and subsequent visits
  through 3 November captured the immediate contrast. All three sites were visited
  in spring and early summer 2021. Site-specific tests used date as a random effect.
- The sites differed in original lime dose and application years. The three gas sites
  sampled after re-liming had different prior histories. The two reported uncertainties
  for the forest-floor loss differ between the abstract and Results.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T071620Z-sala-forest-soil-litter-and-mor-measurements
  relationship: The earlier Sala graph records a distinct trenched–control forest
    intervention.
```
