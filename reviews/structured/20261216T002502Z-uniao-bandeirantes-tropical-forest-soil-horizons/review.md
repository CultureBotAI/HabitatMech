# Measured properties of tropical forest A and B horizons in Rondônia

- Review: 20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:20:31.251320Z
- Finished UTC: 2026-12-16T00:25:02.888273Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Lima et al. measured density and carbon in two identified forest A horizons and two distinct clay fractions in successive Bw horizons of one forest profile. Both field comparisons complement the existing Panama incubations.

## Scope And Provenance

Direct measurements on pedologically identified horizons of tropical forest soil in the União Bandeirantes field survey.

Selection: The two selected native records represent mineral soil A and B horizons under tropical forest.
Coverage: partial; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.160a1f9808 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml | generated | tropical forest soil A horizon |
| habitatmech:GOLD.8f75400740 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml | generated | tropical forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline-tropical_forest_soil_a_horizon | passed | True | habitatmech:GOLD.160a1f9808 | Native validation passed for the recorded inputs. |
| baseline-b_horizon_subsoil__3269183d | passed | True | habitatmech:GOLD.8f75400740 | Native validation passed for the recorded inputs. |
| candidate-tropical_forest_soil_a_horizon | passed | True | habitatmech:GOLD.160a1f9808 | Native validation passed for the recorded inputs. |
| candidate-b_horizon_subsoil__3269183d | passed | True | habitatmech:GOLD.8f75400740 | Native validation passed for the recorded inputs. |
| projected-strict | passed | True | habitatmech:GOLD.160a1f9808, habitatmech:GOLD.8f75400740 | Native validation passed for the recorded inputs. |

## Scientific And Domain Assessments

### Field bulk density and organic carbon in forest A horizons

evidence: supported. Targets: habitatmech:GOLD.160a1f9808.

The two forest A horizons had different bulk density and organic carbon concentrations. The two sites also differed in soil class, drainage, position and A-horizon thickness.

### Field horizon comparison of total and water-dispersible clay

evidence: supported. Targets: habitatmech:GOLD.8f75400740.

Adjacent Bw horizons in a single forest Ferralsol contained similar amounts of total clay but contrasting amounts of water-dispersible clay.

## Findings

### F1: Field bulk density and organic carbon in forest A horizons

minor / open / confirmed; issue key: uniao-forest-a-carbon-and-bulk-density.

The two forest A horizons had different bulk density and organic carbon concentrations. The two sites also differed in soil class, drainage, position and A-horizon thickness.

### F2: Field horizon comparison of total and water-dispersible clay

minor / open / confirmed; issue key: uniao-forest-b-dispersible-clay.

Adjacent Bw horizons in a single forest Ferralsol contained similar amounts of total clay but contrasting amounts of water-dispersible clay.

## Recommended Actions And Acceptance Checks

### ACT1

Add the between-profile forest A-horizon comparison.

- Check the field horizon designations, positions, units and original table entries.
- Verify addition of one graph and event by forced canary. Preserve the Panama graph, raw overlay text and all prior history.

### ACT2

Add the within-profile comparison of the two Bw horizons.

- Check the field horizon designations, positions, units and original table entries.
- Verify addition of one graph and event by forced canary. Preserve the Panama graph, raw overlay text and all prior history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml; GOLD ecosystem 6019 and existing Panama incubation | supports | The mineral A horizon is explicitly named, has one frozen organism assertion and already describes carbon mineralization in a laboratory incubation. |
| E2 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml; GOLD ecosystem 6021 and existing Panama incubation | supports | The mineral B horizon is explicitly named. The frozen source attestation supplies no organism count. The current graph concerns a laboratory incubation. |
| E3 | https://doi.org/10.15666/aeer/2105_49574976; Methods pp. 4959–4962, Tables 1–2 | supports | Six profiles were chosen along a toposequence. Profiles P3 and P4 were under forest. The authors identified each genetic horizon before collecting the soil samples. |
| E4 | https://doi.org/10.15666/aeer/2105_49574976; Tables 3–4, P3 and P4 A rows, Sd and TOC | supports | P3 at 0–10 cm had a bulk density of 1.16 Mg/m³ and organic carbon of 16.67 g/kg. P4 at 0–5 cm had a bulk density of 0.90 Mg/m³ and organic carbon of 33.09 g/kg. |
| E5 | https://doi.org/10.15666/aeer/2105_49574976; Table 3, P3 Bw1 and Bw2 rows, total clay and CDW | supports | Bw1 at 25–45 cm had 447 g/kg total clay and 391 g/kg water-dispersible clay. Bw2 at 45–71 cm had 457 g/kg total clay and 0 g/kg reported water-dispersible clay. |

## Limits And Additional Notes

- The survey selected one profile per position. Drainage, topography, soil classification and horizon depths covary across P3 and P4.
- Clay dispersibility was determined on sampled fine earth. The survey did not measure field erosion or test the causal effect of depth. Carbon concentration alone does not establish a stock or turnover rate.
- These field examples add no sample membership to GOLD. The earlier graph, hierarchy and source-citation findings retain their prior dispositions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
kind: batch
review_id: 20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons
repository: CultureBotAI/HabitatMech
title: Measured properties of tropical forest A and B horizons in Rondônia
started_at: '2026-12-16T00:20:31.251320Z'
finished_at: '2026-12-16T00:25:02.888273Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second reader independently checked the original tables, depth
    designations, methods, values and field design.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Lima et al. measured density and carbon in two identified forest A horizons
  and two distinct clay fractions in successive Bw horizons of one forest profile.
  Both field comparisons complement the existing Panama incubations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
    sha256: 3c49681d13918567778e9435a5ed4545725b277e11bde3db61482b6c332db354
    role: target
  - path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
    sha256: 366a6307fc2afb85dd549a2ceb514e4956620836b61f4fc37d4e8553f5f946f5
    role: target
  - path: reviews/structured/20261212T124146Z-forest-subsoils-current-applied-followup/review.yaml
    sha256: 411e4bf96d4bd6b8255e5ec139be47cef8f45acd4272d184aac46e763a410368
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.160a1f9808
  kind: generated
  label: tropical forest soil A horizon
  path: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative habitat mechanism overlay
- target_id: habitatmech:GOLD.8f75400740
  kind: generated
  label: tropical forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative habitat mechanism overlay
scope:
  description: Direct measurements on pedologically identified horizons of tropical
    forest soil in the União Bandeirantes field survey.
  selection: The two selected native records represent mineral soil A and B horizons
    under tropical forest.
  coverage: partial
  population_size: 2
  reviewed_target_ids:
  - habitatmech:GOLD.160a1f9808
  - habitatmech:GOLD.8f75400740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  locator: GOLD ecosystem 6019 and existing Panama incubation
  summary: The mineral A horizon is explicitly named, has one frozen organism assertion
    and already describes carbon mineralization in a laboratory incubation.
  snapshot_sha256: 366a6307fc2afb85dd549a2ceb514e4956620836b61f4fc37d4e8553f5f946f5
  accessed_at: '2026-12-16T00:25:02.888273Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  locator: GOLD ecosystem 6021 and existing Panama incubation
  summary: The mineral B horizon is explicitly named. The frozen source attestation
    supplies no organism count. The current graph concerns a laboratory incubation.
  snapshot_sha256: 3c49681d13918567778e9435a5ed4545725b277e11bde3db61482b6c332db354
  accessed_at: '2026-12-16T00:25:02.888273Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15666/aeer/2105_49574976
  locator: Methods pp. 4959–4962, Tables 1–2
  summary: Six profiles were chosen along a toposequence. Profiles P3 and P4 were
    under forest. The authors identified each genetic horizon before collecting the
    soil samples.
  snapshot_sha256: a47bb0d62609f3b38fa9e6f761be384dedac459c168839a374495007a565f75d
  accessed_at: '2026-12-16T00:25:02.888273Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15666/aeer/2105_49574976
  locator: Tables 3–4, P3 and P4 A rows, Sd and TOC
  summary: P3 at 0–10 cm had a bulk density of 1.16 Mg/m³ and organic carbon of 16.67
    g/kg. P4 at 0–5 cm had a bulk density of 0.90 Mg/m³ and organic carbon of 33.09
    g/kg.
  snapshot_sha256: a47bb0d62609f3b38fa9e6f761be384dedac459c168839a374495007a565f75d
  accessed_at: '2026-12-16T00:25:02.888273Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.15666/aeer/2105_49574976
  locator: Table 3, P3 Bw1 and Bw2 rows, total clay and CDW
  summary: Bw1 at 25–45 cm had 447 g/kg total clay and 391 g/kg water-dispersible
    clay. Bw2 at 45–71 cm had 457 g/kg total clay and 0 g/kg reported water-dispersible
    clay.
  snapshot_sha256: a47bb0d62609f3b38fa9e6f761be384dedac459c168839a374495007a565f75d
  accessed_at: '2026-12-16T00:25:02.888273Z'
  support: supports
checks:
- check_id: C1
  name: baseline-tropical_forest_soil_a_horizon
  command: just validate data/habitats/terrestrial/tropical_forest_soil_a_horizon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: Native validation passed for the recorded inputs.
- check_id: C2
  name: baseline-b_horizon_subsoil__3269183d
  command: just validate data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: Native validation passed for the recorded inputs.
- check_id: C3
  name: candidate-tropical_forest_soil_a_horizon
  command: just validate-causal .temp/uniao-bandeirantes-forest-horizons/tropical_forest_soil_a_horizon-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  summary: Native validation passed for the recorded inputs.
- check_id: C4
  name: candidate-b_horizon_subsoil__3269183d
  command: just validate-causal .temp/uniao-bandeirantes-forest-horizons/b_horizon_subsoil__3269183d-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: Native validation passed for the recorded inputs.
- check_id: C5
  name: projected-strict
  command: just validate-strict .temp/uniao-bandeirantes-forest-horizons/tropical_forest_soil_a_horizon-projected.yaml
    .temp/uniao-bandeirantes-forest-horizons/b_horizon_subsoil__3269183d-projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.160a1f9808
  - habitatmech:GOLD.8f75400740
  summary: Native validation passed for the recorded inputs.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field bulk density and organic carbon in forest A horizons
  outcome: supported
  summary: The two forest A horizons had different bulk density and organic carbon
    concentrations. The two sites also differed in soil class, drainage, position
    and A-horizon thickness.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  evidence_ids:
  - E1
  - E3
  - E4
- assessment_id: A2
  area: evidence
  topic: Field horizon comparison of total and water-dispersible clay
  outcome: supported
  summary: Adjacent Bw horizons in a single forest Ferralsol contained similar amounts
    of total clay but contrasting amounts of water-dispersible clay.
  target_ids:
  - habitatmech:GOLD.8f75400740
  evidence_ids:
  - E2
  - E3
  - E5
findings:
- finding_id: F1
  issue_key: uniao-forest-a-carbon-and-bulk-density
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field bulk density and organic carbon in forest A horizons
  description: The two forest A horizons had different bulk density and organic carbon
    concentrations. The two sites also differed in soil class, drainage, position
    and A-horizon thickness.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative habitat mechanism overlay
- finding_id: F2
  issue_key: uniao-forest-b-dispersible-clay
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field horizon comparison of total and water-dispersible clay
  description: Adjacent Bw horizons in a single forest Ferralsol contained similar
    amounts of total clay but contrasting amounts of water-dispersible clay.
  target_ids:
  - habitatmech:GOLD.8f75400740
  field_paths:
  - causal_graphs
  evidence_ids:
  - E2
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative habitat mechanism overlay
actions:
- action_id: ACT1
  description: Add the between-profile forest A-horizon comparison.
  target_ids:
  - habitatmech:GOLD.160a1f9808
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil_a_horizon.yaml
    role: Authoritative habitat mechanism overlay
  acceptance_checks:
  - Check the field horizon designations, positions, units and original table entries.
  - Verify addition of one graph and event by forced canary. Preserve the Panama graph,
    raw overlay text and all prior history.
- action_id: ACT2
  description: Add the within-profile comparison of the two Bw horizons.
  target_ids:
  - habitatmech:GOLD.8f75400740
  finding_ids:
  - F2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative habitat mechanism overlay
  acceptance_checks:
  - Check the field horizon designations, positions, units and original table entries.
  - Verify addition of one graph and event by forced canary. Preserve the Panama graph,
    raw overlay text and all prior history.
limitations:
- The survey selected one profile per position. Drainage, topography, soil classification
  and horizon depths covary across P3 and P4.
- Clay dispersibility was determined on sampled fine earth. The survey did not measure
  field erosion or test the causal effect of depth. Carbon concentration alone does
  not establish a stock or turnover rate.
- These field examples add no sample membership to GOLD. The earlier graph, hierarchy
  and source-citation findings retain their prior dispositions.
```
