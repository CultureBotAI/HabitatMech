# Long-term warming, microbial substrate use and carbon stocks in Harvard Forest soil

- Review: 20261219T200819Z-harvard-forest-soil-warming-and-microbial-carbon-use
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:06:58.800256Z
- Finished UTC: 2026-12-19T20:08:19.823680Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At year 12, field warming reduced the short-term respiratory response to simple carbon substrates per gram of soil. The authors detected no warming effect after normalization to microbial biomass. Separate stock measurements at year 26 detected a decrease in forest-floor carbon.

## Scope And Provenance

Extend the existing Harvard Forest soil-warming graph with the two denominator-specific responses from Frey et al. (2008).

Selection: Warming began in 1991 in the mixed hardwood forest at Prospect Hill. Both studies sampled the experiment, at years 12 and 26 respectively. Frey measured two plot-level soil composites; Melillo measured forest-floor stock and the mineral profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6a87d09e2bc5e11236e03bce2a33c80a555c9d91.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial respiration after simple-substrate additions to warmed field soil

evidence: concern. Targets: ENVO:00001998.

At year 12, field warming reduced the short-term respiratory response to simple carbon substrates per gram of soil. The authors detected no warming effect after normalization to microbial biomass. Separate stock measurements at year 26 detected a decrease in forest-floor carbon.

## Findings

### F1: The 26-year stock graph omits a tested year-12 response of the soil microbial community

minor / open / confirmed; issue key: harvard-forest-soil-warming-and-microbial-carbon-use.

At year 12, field warming reduced the short-term respiratory response to simple carbon substrates per gram of soil. The authors detected no warming effect after normalization to microbial biomass. Separate stock measurements at year 26 detected a decrease in forest-floor carbon.

## Recommended Actions And Acceptance Checks

### ACT1

Add the year-12 respiratory response and its biomass-normalized comparison to the Harvard Forest warming graph.

- Retain year-26 stock comparisons with the unpowered cable controls.
- Identify the group displayed in the year-12 table and the plot-by-horizon composites.
- Keep soil-mass response and microbial-biomass-normalized null on separate edges.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00001998; harvard_forest_soil_warming_horizon_carbon_stock | supports | The current three edges cover plot treatment and stocks at year 26. |
| E2 | DOI:10.1016/j.soilbio.2008.07.020; Investigators’ UNH repository abstract; author-posted original, pp. 2905–2906, Table 1 and Results. The archived repository abstract supports the overall design and direction; the numerical comparison was checked against the complete published original. | supports | At year 12, field warming reduced the short-term respiratory response to simple carbon substrates per gram of soil. The authors detected no warming effect after normalization to microbial biomass. Separate stock measurements at year 26 detected a decrease in forest-floor carbon. |
| E3 | DOI:10.1126/science.aan2874; 2017 primary report, original field design and stock measurements. | supports | The same field experiment supplied the distinct year-26 forest-floor and mineral-soil outcomes. |

## Limits And Additional Notes

- P = 0.4667 is the overall test after normalization. No substrate-class-specific normalized means or cell-specific adaptation were reported.
- The original does not identify a mediator of the stock change. Functional capacity was assayed on recovered soil, not as a field carbon flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T200819Z-harvard-forest-soil-warming-and-microbial-carbon-use
kind: record
repository: CultureBotAI/HabitatMech
title: Long-term warming, microbial substrate use and carbon stocks in Harvard Forest
  soil
started_at: '2026-12-19T20:06:58.800256Z'
finished_at: '2026-12-19T20:08:19.823680Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigator’s publisher-formatted original on pp.
    2905–2906 and checked treatment arms, horizons, soil versus biomass denominators
    and null test independently of the prior stock study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At year 12, field warming reduced the short-term respiratory response to
  simple carbon substrates per gram of soil. The authors detected no warming effect
  after normalization to microbial biomass. Separate stock measurements at year 26
  detected a decrease in forest-floor carbon.
source:
  git_revision: 6a87d09e2bc5e11236e03bce2a33c80a555c9d91
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: f241fd99af60dd03a9c4d51717e129aa97d07461b4fb05be49612b4a2d18bab5
    role: target
  - path: reviews/structured/20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization/review.yaml
    sha256: 09b32225aad17349a36fba1d098a22156c80c85f58346d91051de23ce72ab193
    role: context
  - path: reviews/structured/20261219T001843Z-xian-loess-soil-inundation-and-pressure/review.yaml
    sha256: 85e5bbbea1a66ffbef01a08ffaa3a15e3d8b7ee7f7d32b29b7a54204044f6f01
    role: context
  - path: reviews/structured/20261219T171508Z-austrian-field-soils-and-isotope-traced-growth-after-rewetting/review.yaml
    sha256: ba64258e685c39cf9f2d4aacfced37bc49508eeeaecda63ee8ff111f67d993aa
    role: context
  - path: reviews/structured/20261219T192305Z-la-cage-soil-pore-geometry-and-carbon-mineralization/review.yaml
    sha256: eba45258628b83aa90749f4ddee77b20de5682a98009d003ecc14a64b2885f49
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: Extend the existing Harvard Forest soil-warming graph with the two
    denominator-specific responses from Frey et al. (2008).
  selection: Warming began in 1991 in the mixed hardwood forest at Prospect Hill.
    Both studies sampled the experiment, at years 12 and 26 respectively. Frey measured
    two plot-level soil composites; Melillo measured forest-floor stock and the mineral
    profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00001998
  locator: harvard_forest_soil_warming_horizon_carbon_stock
  summary: The current three edges cover plot treatment and stocks at year 26.
  snapshot_sha256: 9451270e5ea2f279cfbecdc73912a3a931a741fb9a09f77d17ea7dea7cd43c21
  accessed_at: '2026-12-19T20:08:19.823680Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2008.07.020
  locator: Investigators’ UNH repository abstract; author-posted original, pp. 2905–2906,
    Table 1 and Results. The archived repository abstract supports the overall design
    and direction; the numerical comparison was checked against the complete published
    original.
  summary: At year 12, field warming reduced the short-term respiratory response to
    simple carbon substrates per gram of soil. The authors detected no warming effect
    after normalization to microbial biomass. Separate stock measurements at year
    26 detected a decrease in forest-floor carbon.
  snapshot_sha256: 8b8b3f3d20a6c05e557d3999faa5ac88a505ced260d7113f13763f2b48f71230
  accessed_at: '2026-12-19T20:08:19.823680Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1126/science.aan2874
  locator: 2017 primary report, original field design and stock measurements.
  summary: The same field experiment supplied the distinct year-26 forest-floor and
    mineral-soil outcomes.
  snapshot_sha256: 96b9d966509855b51b596e3f350d702578f9f706f4a316f2b42b8db55e3bc62b
  accessed_at: '2026-12-19T20:08:19.823680Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/harvard-forest-soil-warming-and-microbial-carbon-use/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/harvard-forest-soil-warming-and-microbial-carbon-use/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/harvard-forest-soil-warming-and-microbial-carbon-use/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial respiration after simple-substrate additions to warmed field soil
  outcome: concern
  summary: At year 12, field warming reduced the short-term respiratory response to
    simple carbon substrates per gram of soil. The authors detected no warming effect
    after normalization to microbial biomass. Separate stock measurements at year
    26 detected a decrease in forest-floor carbon.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: harvard-forest-soil-warming-and-microbial-carbon-use
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The 26-year stock graph omits a tested year-12 response of the soil microbial
    community
  description: At year 12, field warming reduced the short-term respiratory response
    to simple carbon substrates per gram of soil. The authors detected no warming
    effect after normalization to microbial biomass. Separate stock measurements at
    year 26 detected a decrease in forest-floor carbon.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the year-12 respiratory response and its biomass-normalized comparison
    to the Harvard Forest warming graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain year-26 stock comparisons with the unpowered cable controls.
  - Identify the group displayed in the year-12 table and the plot-by-horizon composites.
  - Keep soil-mass response and microbial-biomass-normalized null on separate edges.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- P = 0.4667 is the overall test after normalization. No substrate-class-specific
  normalized means or cell-specific adaptation were reported.
- The original does not identify a mediator of the stock change. Functional capacity
  was assayed on recovered soil, not as a field carbon flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T192305Z-la-cage-soil-pore-geometry-and-carbon-mineralization
  relationship: follows_up
```
