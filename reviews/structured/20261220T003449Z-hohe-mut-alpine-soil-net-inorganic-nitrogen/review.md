# Seasonal net ammonium and nitrate changes in incubated Hohe Mut soil

- Review: 20261220T003449Z-hohe-mut-alpine-soil-net-inorganic-nitrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T00:32:34.536791Z
- Finished UTC: 2026-12-20T00:34:49.021610Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During a common incubation, March soil lost extractable ammonium and accumulated nitrate on average. July soil showed a small mean ammonium gain and nitrate loss.

## Scope And Provenance

Two net inorganic nitrogen rates measured during incubation of soil from the Hohe Mut snow experiment, compared by collection date across all 15 field plots.

Selection: Two net inorganic nitrogen rates measured during incubation of soil from the Hohe Mut snow experiment, compared by collection date across all 15 field plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 81d5a8eefa2775fc9fe3a6db6faf6dbcf430fc9f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005741 | The native validation passed. |
| overlay | passed | True | ENVO:00005741 | The native validation passed. |
| strict | passed | True | ENVO:00005741 | The native validation passed. |

## Scientific And Domain Assessments

### Net extractable nitrogen changes in incubated alpine soil

graph: concern. Targets: ENVO:00005741.

During a common incubation, March soil lost extractable ammonium and accumulated nitrate on average. July soil showed a small mean ammonium gain and nitrate loss. The repeated visits sample the same fifteen plots at one alpine site. A date mean pools all five plots in each of the three assigned snow regimes. This comparison does not isolate a snow-treatment effect.

## Findings

### F1: The Hohe Mut graph omits the archived measurements of net nitrogen changes

minor / open / confirmed; issue key: hohe-mut-alpine-soil-net-inorganic-nitrogen.

The existing graph describes extractable ammonium, but its seven edges omit the paired ammonium and nitrate rate columns measured during the 14-day incubation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the common soil incubation and its two seasonal net nitrogen-pool measurements to the Hohe Mut graph.

- Verify the sign, dry-soil and time denominators for both rate columns.
- Verify 15 plot composites on each complete date with all snow treatments pooled; retain the all-missing visit.
- Preserve the seven original edges, the other four study graphs and all historical events.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005741; Existing Hohe Mut graph and scope | supports | The seven prior edges cover lipid and nitrogen concentrations, field snow treatments and plot melt timing. |
| E2 | 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium; Previous scientific review of the soil lipid and ammonium measurements | supports | The earlier assessment treated measured extractable ammonium concentration as distinct from nitrogen cycling rates. |
| E3 | DOI:10.1038/s41396-021-00922-0; Methods, Field sampling and Soil chemical analysis | supports | Broadbent and colleagues collected alpine grassland soil at Hohe Mut on six visits in 2017. Each visit sampled the same 15 plots, five per snow regime. They pooled five cores per plot and compared changes in the two extractable nitrogen pools during a 14-day laboratory incubation at 25 °C. The archive has both rates for 75 plot-visits and neither for the 15 plots on 18 June. |
| E4 | DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8; Original data guide, NH4inc and NO3inc variable descriptions and units | supports | The two archive variables express changes in the extractable ion per gram dry soil per day across a common 14-day incubation. Negative values indicate net disappearance, and positives net accumulation. The data do not distinguish gross production, microbial immobilization or other loss processes. |
| E5 | DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8; Deposited plot CSV, NH4inc, 28 March and 8 July 2017, 15 plots each. Unit in study RTF data guide. | supports | Across all 15 plots, archived net NH₄⁺-N accumulation averaged −22.29 ± 3.76 on 28 March and +1.689 ± 0.185 µg N per g dry soil per day on 8 July (mean ± SE across plots). Negative values indicate net ammonium loss during incubation. The dates pool the three snow treatments and do not estimate gross ammonification. |
| E6 | DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8; Deposited plot CSV, NO3inc, 28 March and 8 July 2017, 15 plots each. Unit in study RTF data guide. | supports | Across the same 15 plots, net NO₃⁻-N accumulation averaged +60.60 ± 6.74 on 28 March and −0.390 ± 0.116 µg N per g dry soil per day on 8 July (mean ± SE across plots). The rates summarize the balance of nitrate production and loss during incubation. They do not measure gross nitrification or field leaching. |

## Limits And Additional Notes

- The repeated visits sample the same fifteen plots at one alpine site. A date mean pools all five plots in each of the three assigned snow regimes. This comparison does not isolate a snow-treatment effect.
- The two archive variables express changes in the extractable ion per gram dry soil per day across a common 14-day incubation. Negative values indicate net disappearance, and positives net accumulation. The data do not distinguish gross production, microbial immobilization or other loss processes.
- Both rate columns are missing for all fifteen plots sampled on 18 June.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T003449Z-hohe-mut-alpine-soil-net-inorganic-nitrogen
kind: record
repository: CultureBotAI/HabitatMech
title: Seasonal net ammonium and nitrate changes in incubated Hohe Mut soil
started_at: '2026-12-20T00:32:34.536791Z'
finished_at: '2026-12-20T00:34:49.021610Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Recalculated all date means from the original CSV, checked units
    in the source data guide, read the sampling and incubation methods and compared
    with a separate reader’s reduction.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: During a common incubation, March soil lost extractable ammonium and accumulated
  nitrate on average. July soil showed a small mean ammonium gain and nitrate loss.
source:
  git_revision: 81d5a8eefa2775fc9fe3a6db6faf6dbcf430fc9f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 4143f387a8c2cc791bd6cdb12fdacb76a7141ce2f874f2794090172aef04edc3
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium/review.yaml
    sha256: 20c6ba85aa9f40a37eba457d59162360535cb7305c2a5e0ff4a06fcb4b1e32e3
    role: context
  - path: reviews/structured/20261218T150918Z-beiluhe-alpine-meadow-soil-rainfall-and-sediment/review.yaml
    sha256: 672d00730cb258e7d021f0dd0bbaafc0c01a2c1fec1759018d47fe7ae0992f6a
    role: context
targets:
- target_id: ENVO:00005741
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
scope:
  description: Two net inorganic nitrogen rates measured during incubation of soil
    from the Hohe Mut snow experiment, compared by collection date across all 15 field
    plots.
  selection: Two net inorganic nitrogen rates measured during incubation of soil from
    the Hohe Mut snow experiment, compared by collection date across all 15 field
    plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005741
  locator: Existing Hohe Mut graph and scope
  summary: The seven prior edges cover lipid and nitrogen concentrations, field snow
    treatments and plot melt timing.
  snapshot_sha256: 4143f387a8c2cc791bd6cdb12fdacb76a7141ce2f874f2794090172aef04edc3
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium
  locator: Previous scientific review of the soil lipid and ammonium measurements
  summary: The earlier assessment treated measured extractable ammonium concentration
    as distinct from nitrogen cycling rates.
  snapshot_sha256: 20c6ba85aa9f40a37eba457d59162360535cb7305c2a5e0ff4a06fcb4b1e32e3
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1038/s41396-021-00922-0
  locator: Methods, Field sampling and Soil chemical analysis
  summary: Broadbent and colleagues collected alpine grassland soil at Hohe Mut on
    six visits in 2017. Each visit sampled the same 15 plots, five per snow regime.
    They pooled five cores per plot and compared changes in the two extractable nitrogen
    pools during a 14-day laboratory incubation at 25 °C. The archive has both rates
    for 75 plot-visits and neither for the 15 plots on 18 June.
  snapshot_sha256: 4225776df8256c3d345d8794783a622dde87adfb3810c98d88f814ebabb5bb5e
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8
  locator: Original data guide, NH4inc and NO3inc variable descriptions and units
  summary: The two archive variables express changes in the extractable ion per gram
    dry soil per day across a common 14-day incubation. Negative values indicate net
    disappearance, and positives net accumulation. The data do not distinguish gross
    production, microbial immobilization or other loss processes.
  snapshot_sha256: 51f2c96712532d00bb28f98898d7265ad81a5cc543f2c64e70ae377196dea2e4
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8
  locator: Deposited plot CSV, NH4inc, 28 March and 8 July 2017, 15 plots each. Unit
    in study RTF data guide.
  summary: Across all 15 plots, archived net NH₄⁺-N accumulation averaged −22.29 ±
    3.76 on 28 March and +1.689 ± 0.185 µg N per g dry soil per day on 8 July (mean
    ± SE across plots). Negative values indicate net ammonium loss during incubation.
    The dates pool the three snow treatments and do not estimate gross ammonification.
  snapshot_sha256: 6da1eb6dbde5821fc200b860464bd4ba4f3e73cf704588f93c8d5862b9dda4b2
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.5285/255320dd-38ae-4a07-93bb-4f90439309f8
  locator: Deposited plot CSV, NO3inc, 28 March and 8 July 2017, 15 plots each. Unit
    in study RTF data guide.
  summary: Across the same 15 plots, net NO₃⁻-N accumulation averaged +60.60 ± 6.74
    on 28 March and −0.390 ± 0.116 µg N per g dry soil per day on 8 July (mean ± SE
    across plots). The rates summarize the balance of nitrate production and loss
    during incubation. They do not measure gross nitrification or field leaching.
  snapshot_sha256: 6da1eb6dbde5821fc200b860464bd4ba4f3e73cf704588f93c8d5862b9dda4b2
  accessed_at: '2026-12-20T00:34:49.021610Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/hohe-mut-alpine-soil-net-inorganic-nitrogen/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/hohe-mut-alpine-soil-net-inorganic-nitrogen/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-beirolas-calibrated-locators/.temp/hohe-mut-alpine-soil-net-inorganic-nitrogen/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Net extractable nitrogen changes in incubated alpine soil
  outcome: concern
  summary: During a common incubation, March soil lost extractable ammonium and accumulated
    nitrate on average. July soil showed a small mean ammonium gain and nitrate loss.
    The repeated visits sample the same fifteen plots at one alpine site. A date mean
    pools all five plots in each of the three assigned snow regimes. This comparison
    does not isolate a snow-treatment effect.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: hohe-mut-alpine-soil-net-inorganic-nitrogen
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The Hohe Mut graph omits the archived measurements of net nitrogen changes
  description: The existing graph describes extractable ammonium, but its seven edges
    omit the paired ammonium and nitrate rate columns measured during the 14-day incubation.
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
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the common soil incubation and its two seasonal net nitrogen-pool
    measurements to the Hohe Mut graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the sign, dry-soil and time denominators for both rate columns.
  - Verify 15 plot composites on each complete date with all snow treatments pooled;
    retain the all-missing visit.
  - Preserve the seven original edges, the other four study graphs and all historical
    events.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- The repeated visits sample the same fifteen plots at one alpine site. A date mean
  pools all five plots in each of the three assigned snow regimes. This comparison
  does not isolate a snow-treatment effect.
- The two archive variables express changes in the extractable ion per gram dry soil
  per day across a common 14-day incubation. Negative values indicate net disappearance,
  and positives net accumulation. The data do not distinguish gross production, microbial
  immobilization or other loss processes.
- Both rate columns are missing for all fifteen plots sampled on 18 June.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T070301Z-hohe-mut-alpine-field-soil-lipids-and-ammonium
  relationship: follows_up
```
