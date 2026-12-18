# Whole-animal cadmium and zinc retention in Xiamen lancelets

- Review: 20261218T044950Z-xiamen-lancelet-whole-body-metal-uptake
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:47:44.129820Z
- Finished UTC: 2026-12-18T04:49:50.378961Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Dissolved exposure increased whole-animal metal influx. Food identity altered cadmium and zinc retention, with different algal foods giving the highest mean retention for the two metals.

## Scope And Provenance

Whole-animal metal influx, dietary retention and elimination in field-collected Branchiostoma belcheri.

Selection: GOLD nodes 8468–8470 name lancelets as hosts and carry zero counted assignments. The primary study sampled intact animals, providing a bounded example of metal exposure in this host-associated environment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f04cb169a1 | data/habitats/host_associated/lancelets.yaml | generated | lancelet-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f04cb169a1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f04cb169a1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f04cb169a1 | The native validation passed. |

## Scientific And Domain Assessments

### Cadmium and zinc retention by a lancelet under dietary and dissolved exposure

evidence: supported. Targets: habitatmech:GOLD.f04cb169a1.

The investigators measured intact Branchiostoma belcheri collected in coastal Xiamen in May 2010. Whole animals were counted after rinsing, then dry mass was determined. Increasing dissolved cadmium and zinc concentrations increased measured influx. The slope on the untransformed concentration scale gave 0.107 L g⁻¹ d⁻¹ for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass. Twenty hours after feeding, mean cadmium retention across five algal diets ranged from 7.6% for Chlorella autotrophica to 34.3% for Skeletonema costatum. Each diet had six replicates. Mean zinc retention after 20 hours ranged from 8.4% for Chlorella autotrophica to 42.9% for Chaetoceros gracilis in the same five-diet comparison. Across the four increasing Thalassiosira pseudonana food concentrations, mean zinc assimilation was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third groups had non-overlapping significance letters. The estimated cadmium loss constants after dissolved and dietary uptake were 0.012 and 0.033 d⁻¹. For zinc the corresponding estimates were 0.031 and 0.040 d⁻¹.

## Findings

### F1: The lancelet record lacks a measured example of host metal exposure

minor / open / confirmed; issue key: xiamen-lancelet-whole-body-metal-uptake.

The investigators measured intact Branchiostoma belcheri collected in coastal Xiamen in May 2010. Whole animals were counted after rinsing, then dry mass was determined. Increasing dissolved cadmium and zinc concentrations increased measured influx. The slope on the untransformed concentration scale gave 0.107 L g⁻¹ d⁻¹ for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass. Twenty hours after feeding, mean cadmium retention across five algal diets ranged from 7.6% for Chlorella autotrophica to 34.3% for Skeletonema costatum. Each diet had six replicates. Mean zinc retention after 20 hours ranged from 8.4% for Chlorella autotrophica to 42.9% for Chaetoceros gracilis in the same five-diet comparison. Across the four increasing Thalassiosira pseudonana food concentrations, mean zinc assimilation was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third groups had non-overlapping significance letters. The estimated cadmium loss constants after dissolved and dietary uptake were 0.012 and 0.033 d⁻¹. For zinc the corresponding estimates were 0.031 and 0.040 d⁻¹.

## Recommended Actions And Acceptance Checks

### ACT1

Add the whole-animal metal observations and retain the distinction between measured influx and modeled field contributions.

- Read the units and exposure routes against Figure 1 and Table 2.
- Verify the diets and concentration groups against Table 1 and report the nonlinear zinc response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/lancelets.yaml; Native identity and source attestation | supports | GOLD nodes 8468–8470 name lancelets as hosts and carry zero counted assignments. The primary study sampled intact animals, providing a bounded example of metal exposure in this host-associated environment. |
| E2 | https://doi.org/10.3354/ab00447; Collection and methods, pp. 138–139 | supports | The investigators measured intact Branchiostoma belcheri collected in coastal Xiamen in May 2010. Whole animals were counted after rinsing, then dry mass was determined. |
| E3 | https://doi.org/10.3354/ab00447; Fig. 1, Table 2 and dissolved uptake calculations, pp. 139–141, 143 | supports | Increasing dissolved cadmium and zinc concentrations increased measured influx. The slope on the untransformed concentration scale gave 0.107 L g⁻¹ d⁻¹ for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass. |
| E4 | https://doi.org/10.3354/ab00447; Table 1, comparison of five algal foods, p. 141 | supports | Twenty hours after feeding, mean cadmium retention across five algal diets ranged from 7.6% for Chlorella autotrophica to 34.3% for Skeletonema costatum. Each diet had six replicates. |
| E5 | https://doi.org/10.3354/ab00447; Table 1, comparison of five algal foods, p. 141 | supports | Mean zinc retention after 20 hours ranged from 8.4% for Chlorella autotrophica to 42.9% for Chaetoceros gracilis in the same five-diet comparison. |
| E6 | https://doi.org/10.3354/ab00447; Table 1, four food concentrations, p. 141 | supports | Across the four increasing Thalassiosira pseudonana food concentrations, mean zinc assimilation was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third groups had non-overlapping significance letters. |
| E7 | https://doi.org/10.3354/ab00447; Figure 5 and Table 2, p. 143 | supports | The estimated cadmium loss constants after dissolved and dietary uptake were 0.012 and 0.033 d⁻¹. For zinc the corresponding estimates were 0.031 and 0.040 d⁻¹. |

## Limits And Additional Notes

- Radioactivity was measured for intact animals and can include surface sorption. These measurements do not localize metals to particular tissues.
- The experiment does not measure trace-metal contributions under natural field exposure or document a microbial response. The sampled animals are independent of the GOLD rows.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T044950Z-xiamen-lancelet-whole-body-metal-uptake
kind: record
repository: CultureBotAI/HabitatMech
title: Whole-animal cadmium and zinc retention in Xiamen lancelets
started_at: '2026-12-18T04:47:44.129820Z'
finished_at: '2026-12-18T04:49:50.378961Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the primary article, including its definitions of retention
    and uptake rate, the five diets in Table 1, the significance groups, and the four
    loss constants in Table 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Dissolved exposure increased whole-animal metal influx. Food identity altered
  cadmium and zinc retention, with different algal foods giving the highest mean retention
  for the two metals.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/host_associated/lancelets.yaml
    sha256: 80c48371df7349bb1af0b818e1fd7f7ad2c18adf1bc5e651aedcd06b6c1095f9
    role: target
targets:
- target_id: habitatmech:GOLD.f04cb169a1
  label: lancelet-associated environment
  path: data/habitats/host_associated/lancelets.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lancelets.yaml
    role: Authoritative study graph
scope:
  description: Whole-animal metal influx, dietary retention and elimination in field-collected
    Branchiostoma belcheri.
  selection: GOLD nodes 8468–8470 name lancelets as hosts and carry zero counted assignments.
    The primary study sampled intact animals, providing a bounded example of metal
    exposure in this host-associated environment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f04cb169a1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/lancelets.yaml
  locator: Native identity and source attestation
  summary: GOLD nodes 8468–8470 name lancelets as hosts and carry zero counted assignments.
    The primary study sampled intact animals, providing a bounded example of metal
    exposure in this host-associated environment.
  snapshot_sha256: 80c48371df7349bb1af0b818e1fd7f7ad2c18adf1bc5e651aedcd06b6c1095f9
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Collection and methods, pp. 138–139
  summary: The investigators measured intact Branchiostoma belcheri collected in coastal
    Xiamen in May 2010. Whole animals were counted after rinsing, then dry mass was
    determined.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Fig. 1, Table 2 and dissolved uptake calculations, pp. 139–141, 143
  summary: Increasing dissolved cadmium and zinc concentrations increased measured
    influx. The slope on the untransformed concentration scale gave 0.107 L g⁻¹ d⁻¹
    for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Table 1, comparison of five algal foods, p. 141
  summary: Twenty hours after feeding, mean cadmium retention across five algal diets
    ranged from 7.6% for Chlorella autotrophica to 34.3% for Skeletonema costatum.
    Each diet had six replicates.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Table 1, comparison of five algal foods, p. 141
  summary: Mean zinc retention after 20 hours ranged from 8.4% for Chlorella autotrophica
    to 42.9% for Chaetoceros gracilis in the same five-diet comparison.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Table 1, four food concentrations, p. 141
  summary: Across the four increasing Thalassiosira pseudonana food concentrations,
    mean zinc assimilation was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third
    groups had non-overlapping significance letters.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3354/ab00447
  locator: Figure 5 and Table 2, p. 143
  summary: The estimated cadmium loss constants after dissolved and dietary uptake
    were 0.012 and 0.033 d⁻¹. For zinc the corresponding estimates were 0.031 and
    0.040 d⁻¹.
  snapshot_sha256: 41e494b75d62004241763aed91e6ef51404f7637cb5edbf996bc6248bf185329
  accessed_at: '2026-12-18T04:49:50.378961Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/host_associated/lancelets.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f04cb169a1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/xiamen-lancelet-whole-body-metal-uptake/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f04cb169a1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/xiamen-lancelet-whole-body-metal-uptake/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/xiamen-lancelet-whole-body-metal-uptake/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f04cb169a1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cadmium and zinc retention by a lancelet under dietary and dissolved exposure
  outcome: supported
  summary: The investigators measured intact Branchiostoma belcheri collected in coastal
    Xiamen in May 2010. Whole animals were counted after rinsing, then dry mass was
    determined. Increasing dissolved cadmium and zinc concentrations increased measured
    influx. The slope on the untransformed concentration scale gave 0.107 L g⁻¹ d⁻¹
    for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass. Twenty hours after
    feeding, mean cadmium retention across five algal diets ranged from 7.6% for Chlorella
    autotrophica to 34.3% for Skeletonema costatum. Each diet had six replicates.
    Mean zinc retention after 20 hours ranged from 8.4% for Chlorella autotrophica
    to 42.9% for Chaetoceros gracilis in the same five-diet comparison. Across the
    four increasing Thalassiosira pseudonana food concentrations, mean zinc assimilation
    was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third groups had non-overlapping
    significance letters. The estimated cadmium loss constants after dissolved and
    dietary uptake were 0.012 and 0.033 d⁻¹. For zinc the corresponding estimates
    were 0.031 and 0.040 d⁻¹.
  target_ids:
  - habitatmech:GOLD.f04cb169a1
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
  issue_key: xiamen-lancelet-whole-body-metal-uptake
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The lancelet record lacks a measured example of host metal exposure
  description: The investigators measured intact Branchiostoma belcheri collected
    in coastal Xiamen in May 2010. Whole animals were counted after rinsing, then
    dry mass was determined. Increasing dissolved cadmium and zinc concentrations
    increased measured influx. The slope on the untransformed concentration scale
    gave 0.107 L g⁻¹ d⁻¹ for cadmium and 0.061 L g⁻¹ d⁻¹ for zinc, on animal dry mass.
    Twenty hours after feeding, mean cadmium retention across five algal diets ranged
    from 7.6% for Chlorella autotrophica to 34.3% for Skeletonema costatum. Each diet
    had six replicates. Mean zinc retention after 20 hours ranged from 8.4% for Chlorella
    autotrophica to 42.9% for Chaetoceros gracilis in the same five-diet comparison.
    Across the four increasing Thalassiosira pseudonana food concentrations, mean
    zinc assimilation was 46.9%, 36.3%, 27.7% and 36.2%. Only the first and third
    groups had non-overlapping significance letters. The estimated cadmium loss constants
    after dissolved and dietary uptake were 0.012 and 0.033 d⁻¹. For zinc the corresponding
    estimates were 0.031 and 0.040 d⁻¹.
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
  - habitatmech:GOLD.f04cb169a1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lancelets.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the whole-animal metal observations and retain the distinction
    between measured influx and modeled field contributions.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the units and exposure routes against Figure 1 and Table 2.
  - Verify the diets and concentration groups against Table 1 and report the nonlinear
    zinc response.
  target_ids:
  - habitatmech:GOLD.f04cb169a1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lancelets.yaml
    role: Authoritative study graph
limitations:
- Radioactivity was measured for intact animals and can include surface sorption.
  These measurements do not localize metals to particular tissues.
- The experiment does not measure trace-metal contributions under natural field exposure
  or document a microbial response. The sampled animals are independent of the GOLD
  rows.
related_reviews: []
```
