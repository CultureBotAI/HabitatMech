# Water retention in living Sphagnum shoot tips during water-table drawdown

- Review: 20261216T155243Z-peat-moss-capitulum-drawdown
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:47:54.645718Z
- Finished UTC: 2026-12-16T15:52:43.013735Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Lowering the water table dried the living shoot tips of Sphagnum at rates that differed among species. At the lowest water level, larger hyaline-cell pores and greater total pore area were associated with wetter capitula.

## Scope And Provenance

Water content of the whole capitulum during drawdown and the observed association between leaf pore traits and moisture at low water level.

Selection: The record includes the surfaces and water-holding spaces of living Sphagnum shoots. The study measured water retained by living shoot apices and characterized the hyaline-cell pores of moss leaves.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7f57b82cab | data/habitats/host_associated/peat_moss.yaml | generated | peat moss-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7f57b82cab | The native validation passed. |

## Scientific And Domain Assessments

### Water availability in living Sphagnum shoot tips under water-table drawdown

evidence: supported. Targets: habitatmech:GOLD.7f57b82cab.

The researchers lowered the water table in steps from 20 to 200 mm below the shoot tips in field-collected cores of 13 Sphagnum species. They measured water content in the living shoot apices. Capitulum water content declined as the water table dropped, and the slope of that decline differed among the species tested. The researchers measured pore traits in the water-storing hyaline cells of Sphagnum leaves and compared these measurements with water retained in the shoot tips. At 200 mm below the moss tips, species with larger hyaline-cell pores or greater summed pore area retained more water in their capitula in the authors’ trait analysis.

## Findings

### F1: Lower water levels reduced capitulum moisture, with species-specific differences in water retention

minor / open / confirmed; issue key: peat-moss-capitulum-drawdown.

The researchers lowered the water table in steps from 20 to 200 mm below the shoot tips in field-collected cores of 13 Sphagnum species. They measured water content in the living shoot apices. Capitulum water content declined as the water table dropped, and the slope of that decline differed among the species tested. The researchers measured pore traits in the water-storing hyaline cells of Sphagnum leaves and compared these measurements with water retained in the shoot tips. At 200 mm below the moss tips, species with larger hyaline-cell pores or greater summed pore area retained more water in their capitula in the authors’ trait analysis.

## Recommended Actions And Acceptance Checks

### ACT1

Add the water-table experiment and the leaf-trait comparison to the peat moss-associated habitat.

- Limit the water-content endpoint to the capitulum.
- Distinguish the manipulated water level from the among-species pore-trait association.
- Keep the existing light and isotope study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/peat_moss.yaml; Native identity and source attestation | supports | The record includes the surfaces and water-holding spaces of living Sphagnum shoots. The study measured water retained by living shoot apices and characterized the hyaline-cell pores of moss leaves. |
| E2 | https://doi.org/10.1093/aob/mcaa033; Original abstract and Figures 2–3. | supports | Lowering the water table dried the living shoot tips of Sphagnum at rates that differed among species. At the lowest water level, larger hyaline-cell pores and greater total pore area were associated with wetter capitula. |
| E3 | https://doi.org/10.1093/aob/mcaa033; Materials and Methods, water-level drawdown experiment; Figure 2. | supports | The researchers lowered the water table in steps from 20 to 200 mm below the shoot tips in field-collected cores of 13 Sphagnum species. They measured water content in the living shoot apices. |
| E4 | https://doi.org/10.1093/aob/mcaa033; Figures 2 and 3, capitulum moisture across water levels. | supports | Capitulum water content declined as the water table dropped, and the slope of that decline differed among the species tested. |
| E5 | https://doi.org/10.1093/aob/mcaa033; Leaf trait measurements and model comparison in Table 1. | supports | The researchers measured pore traits in the water-storing hyaline cells of Sphagnum leaves and compared these measurements with water retained in the shoot tips. |
| E6 | https://doi.org/10.1093/aob/mcaa033; Abstract and Results, hydrological traits under drawdown. | supports | At 200 mm below the moss tips, species with larger hyaline-cell pores or greater summed pore area retained more water in their capitula in the authors’ trait analysis. |

## Limits And Additional Notes

- Whole-capitulum water content includes water held among leaves and shoots as well as inside water-storing cells. The experiment did not measure moisture in individual pores.
- The investigators manipulated water-table depth. Pore dimensions were compared among taxa.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T155243Z-peat-moss-capitulum-drawdown
kind: record
repository: CultureBotAI/HabitatMech
title: Water retention in living Sphagnum shoot tips during water-table drawdown
started_at: '2026-12-16T15:47:54.645718Z'
finished_at: '2026-12-16T15:52:43.013735Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original open-access article and checked the water-table
    sequence, location of the water measurement and leaf-anatomical comparison against
    the methods and results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Lowering the water table dried the living shoot tips of Sphagnum at rates
  that differed among species. At the lowest water level, larger hyaline-cell pores
  and greater total pore area were associated with wetter capitula.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/peat_moss.yaml
    sha256: 17b11d5412c36f34150c3cc061004c2e5ef5714dc2e46a94dbafc2d9b4ad9f51
    role: target
  - path: reviews/structured/20261211T123819Z-peat-moss-rebased/review.yaml
    sha256: 2ca45c43beafad6e9add58df9875ad3b0e3283f2ebfc59519995b72b60e92a55
    role: context
targets:
- target_id: habitatmech:GOLD.7f57b82cab
  label: peat moss-associated environment
  path: data/habitats/host_associated/peat_moss.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
scope:
  description: Water content of the whole capitulum during drawdown and the observed
    association between leaf pore traits and moisture at low water level.
  selection: The record includes the surfaces and water-holding spaces of living Sphagnum
    shoots. The study measured water retained by living shoot apices and characterized
    the hyaline-cell pores of moss leaves.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7f57b82cab
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/peat_moss.yaml
  locator: Native identity and source attestation
  summary: The record includes the surfaces and water-holding spaces of living Sphagnum
    shoots. The study measured water retained by living shoot apices and characterized
    the hyaline-cell pores of moss leaves.
  snapshot_sha256: 17b11d5412c36f34150c3cc061004c2e5ef5714dc2e46a94dbafc2d9b4ad9f51
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mcaa033
  locator: Original abstract and Figures 2–3.
  summary: Lowering the water table dried the living shoot tips of Sphagnum at rates
    that differed among species. At the lowest water level, larger hyaline-cell pores
    and greater total pore area were associated with wetter capitula.
  snapshot_sha256: e2bdc40d851da01af67e5fc6f7930e70bccdf6b48fade02e5789c124e69a1e19
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mcaa033
  locator: Materials and Methods, water-level drawdown experiment; Figure 2.
  summary: The researchers lowered the water table in steps from 20 to 200 mm below
    the shoot tips in field-collected cores of 13 Sphagnum species. They measured
    water content in the living shoot apices.
  snapshot_sha256: e2bdc40d851da01af67e5fc6f7930e70bccdf6b48fade02e5789c124e69a1e19
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mcaa033
  locator: Figures 2 and 3, capitulum moisture across water levels.
  summary: Capitulum water content declined as the water table dropped, and the slope
    of that decline differed among the species tested.
  snapshot_sha256: e2bdc40d851da01af67e5fc6f7930e70bccdf6b48fade02e5789c124e69a1e19
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mcaa033
  locator: Leaf trait measurements and model comparison in Table 1.
  summary: The researchers measured pore traits in the water-storing hyaline cells
    of Sphagnum leaves and compared these measurements with water retained in the
    shoot tips.
  snapshot_sha256: e2bdc40d851da01af67e5fc6f7930e70bccdf6b48fade02e5789c124e69a1e19
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1093/aob/mcaa033
  locator: Abstract and Results, hydrological traits under drawdown.
  summary: At 200 mm below the moss tips, species with larger hyaline-cell pores or
    greater summed pore area retained more water in their capitula in the authors’
    trait analysis.
  snapshot_sha256: e2bdc40d851da01af67e5fc6f7930e70bccdf6b48fade02e5789c124e69a1e19
  accessed_at: '2026-12-16T15:52:43.013735Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/peat_moss.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/peat-moss-capitulum-drawdown/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/peat-moss-capitulum-drawdown/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/peat-moss-capitulum-drawdown/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water availability in living Sphagnum shoot tips under water-table drawdown
  outcome: supported
  summary: The researchers lowered the water table in steps from 20 to 200 mm below
    the shoot tips in field-collected cores of 13 Sphagnum species. They measured
    water content in the living shoot apices. Capitulum water content declined as
    the water table dropped, and the slope of that decline differed among the species
    tested. The researchers measured pore traits in the water-storing hyaline cells
    of Sphagnum leaves and compared these measurements with water retained in the
    shoot tips. At 200 mm below the moss tips, species with larger hyaline-cell pores
    or greater summed pore area retained more water in their capitula in the authors’
    trait analysis.
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: peat-moss-capitulum-drawdown
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Lower water levels reduced capitulum moisture, with species-specific differences
    in water retention
  description: The researchers lowered the water table in steps from 20 to 200 mm
    below the shoot tips in field-collected cores of 13 Sphagnum species. They measured
    water content in the living shoot apices. Capitulum water content declined as
    the water table dropped, and the slope of that decline differed among the species
    tested. The researchers measured pore traits in the water-storing hyaline cells
    of Sphagnum leaves and compared these measurements with water retained in the
    shoot tips. At 200 mm below the moss tips, species with larger hyaline-cell pores
    or greater summed pore area retained more water in their capitula in the authors’
    trait analysis.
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
  - habitatmech:GOLD.7f57b82cab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the water-table experiment and the leaf-trait comparison to the
    peat moss-associated habitat.
  finding_ids:
  - F1
  acceptance_checks:
  - Limit the water-content endpoint to the capitulum.
  - Distinguish the manipulated water level from the among-species pore-trait association.
  - Keep the existing light and isotope study.
  target_ids:
  - habitatmech:GOLD.7f57b82cab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat_moss.yaml
    role: Authoritative study graph
limitations:
- Whole-capitulum water content includes water held among leaves and shoots as well
  as inside water-storing cells. The experiment did not measure moisture in individual
  pores.
- The investigators manipulated water-table depth. Pore dimensions were compared among
  taxa.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123819Z-peat-moss-rebased
  relationship: The previous review covers light and isotope assays in peat moss.
    The new study tests an independent physical control on water availability in the
    living moss.
```
