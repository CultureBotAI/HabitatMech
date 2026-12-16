# A single limestone application increased A-horizon thickness, pH and exchangeable calcium in northern hardwood stands

- Review: 20261216T094812Z-allegheny-temperate-a-horizon-liming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:45:38.821952Z
- Finished UTC: 2026-12-16T09:48:12.529512Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In 2016, approximately three decades after plots received dolomitic limestone, their A horizons were thicker and had higher pH and exchangeable calcium than unlimed plots in the same northern hardwood stands.

## Scope And Provenance

Long and colleagues studied four northern hardwood stands on the Allegheny Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic limestone in autumn 1985 and four received no lime. All stands were thinned in winter 1985–1986. In 2016 the researchers separated the mineral A horizon from the overlying organic horizons for sampling.

Selection: The source explicitly sampled the mineral A horizon under northern hardwood forest at four temperate sites. The native GOLD record specifies a temperate forest A horizon.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Thickness and chemistry of the temperate hardwood A horizon after plot-scale liming

evidence: supported. Targets: habitatmech:GOLD.673a4b9b7b.

Long and colleagues studied four northern hardwood stands on the Allegheny Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic limestone in autumn 1985 and four received no lime. All stands were thinned in winter 1985–1986. In 2016 the researchers separated the mineral A horizon from the overlying organic horizons for sampling. Table 1, A columns. The least-squares mean A-horizon thickness in 2016 was 3.13 cm in limed plots and 1.75 cm in unlimed plots (P = 0.005). Genetic horizons were first sampled quantitatively in 2016, so the treatment contrast is between plots at that time. Table 1, A columns. The mean pH was 5.99 on plots that received lime and 3.63 on unlimed plots (P &lt; 0.001). These measurements were taken from separated A horizons. The authors also measured soil by fixed depth, which is a different sample series. Table 1 and its unit footnote. Least-squares mean exchangeable calcium in the A horizon was 18.3 cmol of charge per kg in limed plots and 1.9 in unlimed plots (P &lt; 0.001). These values are concentrations, distinct from the calcium mass per area in Table 2. The 2016 genetic-horizon comparison provides no within-plot pretreatment value for A-horizon thickness, pH or exchangeable calcium. It does not assign the treatment response to a microbial process or to either component of the dolomitic limestone alone.

## Findings

### F1: A replicated forest liming study supplies field evidence for temperate A-horizon thickness and chemistry

minor / open / confirmed; issue key: allegheny-temperate-a-horizon-liming.

Long and colleagues studied four northern hardwood stands on the Allegheny Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic limestone in autumn 1985 and four received no lime. All stands were thinned in winter 1985–1986. In 2016 the researchers separated the mineral A horizon from the overlying organic horizons for sampling. Table 1, A columns. The least-squares mean A-horizon thickness in 2016 was 3.13 cm in limed plots and 1.75 cm in unlimed plots (P = 0.005). Genetic horizons were first sampled quantitatively in 2016, so the treatment contrast is between plots at that time. Table 1, A columns. The mean pH was 5.99 on plots that received lime and 3.63 on unlimed plots (P &lt; 0.001). These measurements were taken from separated A horizons. The authors also measured soil by fixed depth, which is a different sample series. Table 1 and its unit footnote. Least-squares mean exchangeable calcium in the A horizon was 18.3 cmol of charge per kg in limed plots and 1.9 in unlimed plots (P &lt; 0.001). These values are concentrations, distinct from the calcium mass per area in Table 2. The 2016 genetic-horizon comparison provides no within-plot pretreatment value for A-horizon thickness, pH or exchangeable calcium. It does not assign the treatment response to a microbial process or to either component of the dolomitic limestone alone.

## Recommended Actions And Acceptance Checks

### ACT1

Add the long-term A-horizon plot contrasts in thickness, pH and exchangeable calcium at the four Pennsylvania stands.

- Compare all three endpoints to the A columns in Table 1 and verify the footnote giving the unit for exchangeable calcium.
- Verify that limed and unlimed plots shared the thinning treatment and that the existing German forest-soil incubation is preserved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml; Native identity and source attestation | supports | The source explicitly sampled the mineral A horizon under northern hardwood forest at four temperate sites. The native GOLD record specifies a temperate forest A horizon. |
| E2 | https://doi.org/10.1139/cjfr-2021-0246; Methods on the plot design and quantitative genetic-horizon sampling, Results on forest floor and A horizons, and Table 1, A columns. | supports | The primary study gives plot assignments, common thinning history and 2016 horizon-specific means, concentration units and treatment tests. |

## Limits And Additional Notes

- The 2016 genetic-horizon comparison provides no within-plot pretreatment value for A-horizon thickness, pH or exchangeable calcium. It does not assign the treatment response to a microbial process or to either component of the dolomitic limestone alone.
- The forest-floor organic layers, fixed-depth profile series, foliage chemistry and tree growth are outside this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T094812Z-allegheny-temperate-a-horizon-liming
kind: record
repository: CultureBotAI/HabitatMech
title: A single limestone application increased A-horizon thickness, pH and exchangeable
  calcium in northern hardwood stands
started_at: '2026-12-16T09:45:38.821952Z'
finished_at: '2026-12-16T09:48:12.529512Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Forest Service copy, compared genetic-horizon
    sampling with fixed-depth profile sampling, and verified each plotted treatment
    contrast and unit against Table 1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In 2016, approximately three decades after plots received dolomitic limestone,
  their A horizons were thicker and had higher pH and exchangeable calcium than unlimed
  plots in the same northern hardwood stands.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: 6c632ea0ea70fea96b92017f17960599c31add325c2290ae7cc73e288d05ad22
    role: target
  - path: reviews/structured/20261211T151057Z-temperate-tropical-forest-a-horizon-experiments/review.yaml
    sha256: dcc3a6537b4f4993ac47518cac24cbbdc66a76c8c5470a131b206aec00d9c03a
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Long and colleagues studied four northern hardwood stands on the Allegheny
    Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic
    limestone in autumn 1985 and four received no lime. All stands were thinned in
    winter 1985–1986. In 2016 the researchers separated the mineral A horizon from
    the overlying organic horizons for sampling.
  selection: The source explicitly sampled the mineral A horizon under northern hardwood
    forest at four temperate sites. The native GOLD record specifies a temperate forest
    A horizon.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  locator: Native identity and source attestation
  summary: The source explicitly sampled the mineral A horizon under northern hardwood
    forest at four temperate sites. The native GOLD record specifies a temperate forest
    A horizon.
  snapshot_sha256: 6c632ea0ea70fea96b92017f17960599c31add325c2290ae7cc73e288d05ad22
  accessed_at: '2026-12-16T09:48:12.529512Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1139/cjfr-2021-0246
  locator: Methods on the plot design and quantitative genetic-horizon sampling, Results
    on forest floor and A horizons, and Table 1, A columns.
  summary: The primary study gives plot assignments, common thinning history and 2016
    horizon-specific means, concentration units and treatment tests.
  snapshot_sha256: e7182ce99550fe05e8d7793c3773cd833074647516fa89dc51ebfe46a2c6a821
  accessed_at: '2026-12-16T09:48:12.529512Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/allegheny-temperate-a-horizon-liming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/allegheny-temperate-a-horizon-liming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/allegheny-temperate-a-horizon-liming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Thickness and chemistry of the temperate hardwood A horizon after plot-scale
    liming
  outcome: supported
  summary: Long and colleagues studied four northern hardwood stands on the Allegheny
    Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic
    limestone in autumn 1985 and four received no lime. All stands were thinned in
    winter 1985–1986. In 2016 the researchers separated the mineral A horizon from
    the overlying organic horizons for sampling. Table 1, A columns. The least-squares
    mean A-horizon thickness in 2016 was 3.13 cm in limed plots and 1.75 cm in unlimed
    plots (P = 0.005). Genetic horizons were first sampled quantitatively in 2016,
    so the treatment contrast is between plots at that time. Table 1, A columns. The
    mean pH was 5.99 on plots that received lime and 3.63 on unlimed plots (P < 0.001).
    These measurements were taken from separated A horizons. The authors also measured
    soil by fixed depth, which is a different sample series. Table 1 and its unit
    footnote. Least-squares mean exchangeable calcium in the A horizon was 18.3 cmol
    of charge per kg in limed plots and 1.9 in unlimed plots (P < 0.001). These values
    are concentrations, distinct from the calcium mass per area in Table 2. The 2016
    genetic-horizon comparison provides no within-plot pretreatment value for A-horizon
    thickness, pH or exchangeable calcium. It does not assign the treatment response
    to a microbial process or to either component of the dolomitic limestone alone.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: allegheny-temperate-a-horizon-liming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated forest liming study supplies field evidence for temperate A-horizon
    thickness and chemistry
  description: Long and colleagues studied four northern hardwood stands on the Allegheny
    Plateau in Pennsylvania. Each stand contained eight plots. Four received dolomitic
    limestone in autumn 1985 and four received no lime. All stands were thinned in
    winter 1985–1986. In 2016 the researchers separated the mineral A horizon from
    the overlying organic horizons for sampling. Table 1, A columns. The least-squares
    mean A-horizon thickness in 2016 was 3.13 cm in limed plots and 1.75 cm in unlimed
    plots (P = 0.005). Genetic horizons were first sampled quantitatively in 2016,
    so the treatment contrast is between plots at that time. Table 1, A columns. The
    mean pH was 5.99 on plots that received lime and 3.63 on unlimed plots (P < 0.001).
    These measurements were taken from separated A horizons. The authors also measured
    soil by fixed depth, which is a different sample series. Table 1 and its unit
    footnote. Least-squares mean exchangeable calcium in the A horizon was 18.3 cmol
    of charge per kg in limed plots and 1.9 in unlimed plots (P < 0.001). These values
    are concentrations, distinct from the calcium mass per area in Table 2. The 2016
    genetic-horizon comparison provides no within-plot pretreatment value for A-horizon
    thickness, pH or exchangeable calcium. It does not assign the treatment response
    to a microbial process or to either component of the dolomitic limestone alone.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the long-term A-horizon plot contrasts in thickness, pH and exchangeable
    calcium at the four Pennsylvania stands.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare all three endpoints to the A columns in Table 1 and verify the footnote
    giving the unit for exchangeable calcium.
  - Verify that limed and unlimed plots shared the thinning treatment and that the
    existing German forest-soil incubation is preserved.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The 2016 genetic-horizon comparison provides no within-plot pretreatment value for
  A-horizon thickness, pH or exchangeable calcium. It does not assign the treatment
  response to a microbial process or to either component of the dolomitic limestone
  alone.
- The forest-floor organic layers, fixed-depth profile series, foliage chemistry and
  tree growth are outside this graph.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T151057Z-temperate-tropical-forest-a-horizon-experiments
  relationship: The earlier scientific review assessed a chloromethane incubation
    of a German temperate A horizon. The Pennsylvania result independently measures
    the long-term response of this forest soil layer to field liming.
```
