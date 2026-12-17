# Peat warming and depth-specific methane production in the Marcell S1 bog

- Review: 20261217T222943Z-spruce-bog-peat-warming-and-methane-production
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:27:42.501226Z
- Finished UTC: 2026-12-17T22:29:43.279406Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots had each target temperature increment, from ambient to +9 °C in 2.25 °C steps. The reported phase applied heat below ground. Methane flux measured over the bog surface rose exponentially with deep peat temperature in the snow- and ice-free season. Winter chamber measurements under snow and ice showed no detectable methane flux response to warming.

## Scope And Provenance

First 13 months of belowground warming at the Marcell Experimental Forest S1 bog in Minnesota, including flux measurements in plots and gas production in peat samples.

Selection: A peat soil in an ombrotrophic bog supplied primarily by precipitation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b035dfd025a22fc54e0c527c1d9e6bf41f4b4612.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |

## Scientific And Domain Assessments

### Warm-season methane emissions and microbial production in surface bog peat

evidence: supported. Targets: habitatmech:GOLD.cdd860b392.

Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots had each target temperature increment, from ambient to +9 °C in 2.25 °C steps. The reported phase applied heat below ground. Methane flux measured over the bog surface rose exponentially with deep peat temperature in the snow- and ice-free season. Winter chamber measurements under snow and ice showed no detectable methane flux response to warming. During dark chamber measurements, surface carbon dioxide flux showed no detectable relationship to deep peat temperature at any measurement time. In anaerobic incubations near the field temperature, methane and carbon dioxide production increased with temperature in peat from 20–30 cm below hollows (P &lt; 0.001). The two campaigns followed about four and thirteen months of warming. Across the four deeper sampled intervals, spanning 50–200 cm below hollows with gaps, neither methane nor carbon dioxide production showed a temperature response in the near-field-temperature incubations (P ≥ 0.97). After thirteen months of field treatment, samples incubated at a common 20 °C showed no correlation between their previous treatment temperature and production rates of methane or carbon dioxide.

## Findings

### F1: Warm-season methane emissions and microbial production in surface bog peat

minor / open / confirmed; issue key: spruce-bog-peat-warming-and-methane-production.

Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots had each target temperature increment, from ambient to +9 °C in 2.25 °C steps. The reported phase applied heat below ground. Methane flux measured over the bog surface rose exponentially with deep peat temperature in the snow- and ice-free season. Winter chamber measurements under snow and ice showed no detectable methane flux response to warming. During dark chamber measurements, surface carbon dioxide flux showed no detectable relationship to deep peat temperature at any measurement time. In anaerobic incubations near the field temperature, methane and carbon dioxide production increased with temperature in peat from 20–30 cm below hollows (P &lt; 0.001). The two campaigns followed about four and thirteen months of warming. Across the four deeper sampled intervals, spanning 50–200 cm below hollows with gaps, neither methane nor carbon dioxide production showed a temperature response in the near-field-temperature incubations (P ≥ 0.97). After thirteen months of field treatment, samples incubated at a common 20 °C showed no correlation between their previous treatment temperature and production rates of methane or carbon dioxide.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured responses and retain the explicit depth, treatment and seasonal comparisons.

- Distinguish plot-scale flux from production measured in anaerobic peat samples.
- Keep sampling depth, season, incubation temperature and duration on the corresponding comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bog_peat_soil.yaml; Native identity and source attestation | supports | A peat soil in an ombrotrophic bog supplied primarily by precipitation. |
| E2 | https://doi.org/10.1038/ncomms13723; Methods, experimental warming and Figure 2 | supports | Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots had each target temperature increment, from ambient to +9 °C in 2.25 °C steps. The reported phase applied heat below ground. |
| E3 | https://doi.org/10.1038/ncomms13723; Figure 3a,c and field flux results | supports | Methane flux measured over the bog surface rose exponentially with deep peat temperature in the snow- and ice-free season. |
| E4 | https://doi.org/10.1038/ncomms13723; Figure 3b, winter flux measurements | supports | Winter chamber measurements under snow and ice showed no detectable methane flux response to warming. |
| E5 | https://doi.org/10.1038/ncomms13723; Supplementary Figure 1 and field flux results | supports | During dark chamber measurements, surface carbon dioxide flux showed no detectable relationship to deep peat temperature at any measurement time. |
| E6 | https://doi.org/10.1038/ncomms13723; Figure 4a, Supplementary Figure 2a and incubation methods | supports | In anaerobic incubations near the field temperature, methane and carbon dioxide production increased with temperature in peat from 20–30 cm below hollows (P &lt; 0.001). The two campaigns followed about four and thirteen months of warming. |
| E7 | https://doi.org/10.1038/ncomms13723; Figure 4b, Supplementary Figure 2b and collection depths | supports | Across the four deeper sampled intervals, spanning 50–200 cm below hollows with gaps, neither methane nor carbon dioxide production showed a temperature response in the near-field-temperature incubations (P ≥ 0.97). |
| E8 | https://doi.org/10.1038/ncomms13723; Supplementary Figure 3 and common-temperature results | supports | After thirteen months of field treatment, samples incubated at a common 20 °C showed no correlation between their previous treatment temperature and production rates of methane or carbon dioxide. |

## Limits And Additional Notes

- The measurements cover the first thirteen months of belowground warming. Longer-term deep-peat carbon loss is a different question.
- Surface chamber flux includes transport and oxidation as well as production. The incubations quantify production under their own measurement conditions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T222943Z-spruce-bog-peat-warming-and-methane-production
kind: record
repository: CultureBotAI/HabitatMech
title: Peat warming and depth-specific methane production in the Marcell S1 bog
started_at: '2026-12-17T22:27:42.501226Z'
finished_at: '2026-12-17T22:29:43.279406Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the article, methods, sample identities, treatment
    comparisons and figure captions against the scope of the soil owner.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots had
  each target temperature increment, from ambient to +9 °C in 2.25 °C steps. The reported
  phase applied heat below ground. Methane flux measured over the bog surface rose
  exponentially with deep peat temperature in the snow- and ice-free season. Winter
  chamber measurements under snow and ice showed no detectable methane flux response
  to warming.
source:
  git_revision: b035dfd025a22fc54e0c527c1d9e6bf41f4b4612
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: 009cca889278c5b6c955b0b31f3015f5b2179260905983e916b69c9db74f969d
    role: target
  - path: reviews/structured/20261217T205555Z-bois-des-bel-bog-peat-microbial-biomass/review.yaml
    sha256: 3d4662a861213159146a98ee0f33694806efa897ea453d5ad3334e078d28791c
    role: context
targets:
- target_id: habitatmech:GOLD.cdd860b392
  label: bog peat soil
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: First 13 months of belowground warming at the Marcell Experimental
    Forest S1 bog in Minnesota, including flux measurements in plots and gas production
    in peat samples.
  selection: A peat soil in an ombrotrophic bog supplied primarily by precipitation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdd860b392
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bog_peat_soil.yaml
  locator: Native identity and source attestation
  summary: A peat soil in an ombrotrophic bog supplied primarily by precipitation.
  snapshot_sha256: 009cca889278c5b6c955b0b31f3015f5b2179260905983e916b69c9db74f969d
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Methods, experimental warming and Figure 2
  summary: Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots
    had each target temperature increment, from ambient to +9 °C in 2.25 °C steps.
    The reported phase applied heat below ground.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Figure 3a,c and field flux results
  summary: Methane flux measured over the bog surface rose exponentially with deep
    peat temperature in the snow- and ice-free season.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Figure 3b, winter flux measurements
  summary: Winter chamber measurements under snow and ice showed no detectable methane
    flux response to warming.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Supplementary Figure 1 and field flux results
  summary: During dark chamber measurements, surface carbon dioxide flux showed no
    detectable relationship to deep peat temperature at any measurement time.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Figure 4a, Supplementary Figure 2a and incubation methods
  summary: In anaerobic incubations near the field temperature, methane and carbon
    dioxide production increased with temperature in peat from 20–30 cm below hollows
    (P < 0.001). The two campaigns followed about four and thirteen months of warming.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Figure 4b, Supplementary Figure 2b and collection depths
  summary: Across the four deeper sampled intervals, spanning 50–200 cm below hollows
    with gaps, neither methane nor carbon dioxide production showed a temperature
    response in the near-field-temperature incubations (P ≥ 0.97).
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms13723
  locator: Supplementary Figure 3 and common-temperature results
  summary: After thirteen months of field treatment, samples incubated at a common
    20 °C showed no correlation between their previous treatment temperature and production
    rates of methane or carbon dioxide.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-17T22:29:43.279406Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bog_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/spruce-bog-peat-warming-and-methane-production/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/spruce-bog-peat-warming-and-methane-production/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/spruce-bog-peat-warming-and-methane-production/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Warm-season methane emissions and microbial production in surface bog peat
  outcome: supported
  summary: Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots
    had each target temperature increment, from ambient to +9 °C in 2.25 °C steps.
    The reported phase applied heat below ground. Methane flux measured over the bog
    surface rose exponentially with deep peat temperature in the snow- and ice-free
    season. Winter chamber measurements under snow and ice showed no detectable methane
    flux response to warming. During dark chamber measurements, surface carbon dioxide
    flux showed no detectable relationship to deep peat temperature at any measurement
    time. In anaerobic incubations near the field temperature, methane and carbon
    dioxide production increased with temperature in peat from 20–30 cm below hollows
    (P < 0.001). The two campaigns followed about four and thirteen months of warming.
    Across the four deeper sampled intervals, spanning 50–200 cm below hollows with
    gaps, neither methane nor carbon dioxide production showed a temperature response
    in the near-field-temperature incubations (P ≥ 0.97). After thirteen months of
    field treatment, samples incubated at a common 20 °C showed no correlation between
    their previous treatment temperature and production rates of methane or carbon
    dioxide.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: spruce-bog-peat-warming-and-methane-production
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Warm-season methane emissions and microbial production in surface bog peat
  description: Wilson and colleagues warmed peat in ten plots at the S1 bog. Two plots
    had each target temperature increment, from ambient to +9 °C in 2.25 °C steps.
    The reported phase applied heat below ground. Methane flux measured over the bog
    surface rose exponentially with deep peat temperature in the snow- and ice-free
    season. Winter chamber measurements under snow and ice showed no detectable methane
    flux response to warming. During dark chamber measurements, surface carbon dioxide
    flux showed no detectable relationship to deep peat temperature at any measurement
    time. In anaerobic incubations near the field temperature, methane and carbon
    dioxide production increased with temperature in peat from 20–30 cm below hollows
    (P < 0.001). The two campaigns followed about four and thirteen months of warming.
    Across the four deeper sampled intervals, spanning 50–200 cm below hollows with
    gaps, neither methane nor carbon dioxide production showed a temperature response
    in the near-field-temperature incubations (P ≥ 0.97). After thirteen months of
    field treatment, samples incubated at a common 20 °C showed no correlation between
    their previous treatment temperature and production rates of methane or carbon
    dioxide.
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
  - E8
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured responses and retain the explicit depth, treatment
    and seasonal comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Distinguish plot-scale flux from production measured in anaerobic peat samples.
  - Keep sampling depth, season, incubation temperature and duration on the corresponding
    comparison.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
limitations:
- The measurements cover the first thirteen months of belowground warming. Longer-term
  deep-peat carbon loss is a different question.
- Surface chamber flux includes transport and oxidation as well as production. The
  incubations quantify production under their own measurement conditions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T205555Z-bois-des-bel-bog-peat-microbial-biomass
  relationship: The previous studies cover rainfall, restoration and longer-term porewater
    carbon age. This experiment measured surface methane flux and depth-specific anaerobic
    gas production during the first heating phase.
```
