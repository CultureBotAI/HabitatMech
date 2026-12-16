# Corn residue retention delayed runoff and reduced soil loss during simulated rain

- Review: 20261216T211953Z-nebraska-corn-residue-soil-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T21:18:04.749374Z
- Finished UTC: 2026-12-16T21:19:53.873823Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Partial removal of corn harvest residue reduced field cover. Under simulated rainfall, runoff began earlier and more sediment left the plots.

## Scope And Provenance

Postharvest residue retained on or partially removed from an irrigated Nebraska corn field.

Selection: The ENVO definition includes harvest waste. The authors measured the remaining postharvest material as well as the soil and water response to removal.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000371 | data/habitats/engineered/agricultural_waste_material.yaml | generated | agricultural waste material |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000371 | The native validation passed. |
| overlay | passed | True | ENVO:01000371 | The native validation passed. |
| strict | passed | True | ENVO:01000371 | The native validation passed. |

## Scientific And Domain Assessments

### Effects of removing corn harvest residue on soil cover, runoff onset and sediment loss

evidence: supported. Targets: ENVO:01000371.

Wienhold and Gilley compared retained and partially removed corn harvest residue in replicated strips of an irrigated Nebraska field. Rainfall simulations lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture and again 24 hours later. Partial removal left 6.0 Mg/ha of residue and 49.5% cover. The retained strips had 12.9 Mg/ha and 77% cover. Runoff began after 195.9 seconds with partial residue removal and after 239.5 seconds with retention. Sediment loss was 0.36 Mg/ha in the partial-removal treatment and 0.27 Mg/ha in the retained treatment.

## Findings

### F1: A Nebraska field study quantifies the soil protection provided by retained corn harvest residue

minor / open / confirmed; issue key: nebraska-corn-residue-soil-erosion.

Wienhold and Gilley compared retained and partially removed corn harvest residue in replicated strips of an irrigated Nebraska field. Rainfall simulations lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture and again 24 hours later. Partial removal left 6.0 Mg/ha of residue and 49.5% cover. The retained strips had 12.9 Mg/ha and 77% cover. Runoff began after 195.9 seconds with partial residue removal and after 239.5 seconds with retention. Sediment loss was 0.36 Mg/ha in the partial-removal treatment and 0.27 Mg/ha in the retained treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field comparison of corn harvest residue retention, plot cover, runoff onset and sediment export.

- Preserve the mass remaining after partial removal.
- Keep the whole-residue and cob-only contrasts distinct.
- Report seconds to runoff separately from sediment exported per unit area.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/agricultural_waste_material.yaml; Native identity and source attestation | supports | The ENVO definition includes harvest waste. The authors measured the remaining postharvest material as well as the soil and water response to removal. |
| E2 | https://doi.org/10.2134/agronj2010.0202; USDA ARS technical abstract and interpretive summary. | supports | Partial removal of corn harvest residue reduced field cover. Under simulated rainfall, runoff began earlier and more sediment left the plots. |
| E3 | https://doi.org/10.2134/agronj2010.0202; Author-deposited abstract at https://digitalcommons.unl.edu/usdaarsfacpub/1187/; field strips and rainfall methods. | supports | Wienhold and Gilley compared retained and partially removed corn harvest residue in replicated strips of an irrigated Nebraska field. Rainfall simulations lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture and again 24 hours later. |
| E4 | https://doi.org/10.2134/agronj2010.0202; Technical abstract, retained and partially removed strips. | supports | Partial removal left 6.0 Mg/ha of residue and 49.5% cover. The retained strips had 12.9 Mg/ha and 77% cover. |
| E5 | https://doi.org/10.2134/agronj2010.0202; Technical abstract, time to initiate runoff. | supports | Runoff began after 195.9 seconds with partial residue removal and after 239.5 seconds with retention. |
| E6 | https://doi.org/10.2134/agronj2010.0202; Technical abstract, sediment mass per hectare. | supports | Sediment loss was 0.36 Mg/ha in the partial-removal treatment and 0.27 Mg/ha in the retained treatment. |

## Limits And Additional Notes

- The publicly available technical abstracts report the numerical contrasts without the full treatment-by-rainfall table.
- The runoff and sediment values are the reported residue treatment comparisons across the study. Neither is assigned to a single rainfall run.
- Cob removal was a separate treatment within each strip. The authors reported no cob-only effect on sediment loss.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T211953Z-nebraska-corn-residue-soil-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Corn residue retention delayed runoff and reduced soil loss during simulated
  rain
started_at: '2026-12-16T21:18:04.749374Z'
finished_at: '2026-12-16T21:19:53.873823Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the technical abstract deposited by the authors at
    USDA with their University of Nebraska repository copy. Both give the residue
    and cob contrasts separately, the rainfall treatment and the measured rates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Partial removal of corn harvest residue reduced field cover. Under simulated
  rainfall, runoff began earlier and more sediment left the plots.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/agricultural_waste_material.yaml
    sha256: ab70c9e88eeeff125ee8c9cc380afec7a7de52516e3c70a96c90d88aed60b62e
    role: target
  - path: reviews/structured/20261212T004852Z-agricultural-waste-manure-extract-response/review.yaml
    sha256: bb6f7862cbc14628d508b9f0221eed06b5049ae224e2d3b7e23b33e9b6e70c0a
    role: context
targets:
- target_id: ENVO:01000371
  label: agricultural waste material
  path: data/habitats/engineered/agricultural_waste_material.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
scope:
  description: Postharvest residue retained on or partially removed from an irrigated
    Nebraska corn field.
  selection: The ENVO definition includes harvest waste. The authors measured the
    remaining postharvest material as well as the soil and water response to removal.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000371
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/agricultural_waste_material.yaml
  locator: Native identity and source attestation
  summary: The ENVO definition includes harvest waste. The authors measured the remaining
    postharvest material as well as the soil and water response to removal.
  snapshot_sha256: ab70c9e88eeeff125ee8c9cc380afec7a7de52516e3c70a96c90d88aed60b62e
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2010.0202
  locator: USDA ARS technical abstract and interpretive summary.
  summary: Partial removal of corn harvest residue reduced field cover. Under simulated
    rainfall, runoff began earlier and more sediment left the plots.
  snapshot_sha256: 62e18c6ded77d987d6cfc00298d6845f707b751672fd8c0d9c83b7b50832a254
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2010.0202
  locator: Author-deposited abstract at https://digitalcommons.unl.edu/usdaarsfacpub/1187/;
    field strips and rainfall methods.
  summary: Wienhold and Gilley compared retained and partially removed corn harvest
    residue in replicated strips of an irrigated Nebraska field. Rainfall simulations
    lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture
    and again 24 hours later.
  snapshot_sha256: ef3b71a9ac4d19ca9f13724744ca773bf9692bb33c349cbbbfa91814a8af1680
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2010.0202
  locator: Technical abstract, retained and partially removed strips.
  summary: Partial removal left 6.0 Mg/ha of residue and 49.5% cover. The retained
    strips had 12.9 Mg/ha and 77% cover.
  snapshot_sha256: 62e18c6ded77d987d6cfc00298d6845f707b751672fd8c0d9c83b7b50832a254
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2010.0202
  locator: Technical abstract, time to initiate runoff.
  summary: Runoff began after 195.9 seconds with partial residue removal and after
    239.5 seconds with retention.
  snapshot_sha256: 62e18c6ded77d987d6cfc00298d6845f707b751672fd8c0d9c83b7b50832a254
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2010.0202
  locator: Technical abstract, sediment mass per hectare.
  summary: Sediment loss was 0.36 Mg/ha in the partial-removal treatment and 0.27
    Mg/ha in the retained treatment.
  snapshot_sha256: 62e18c6ded77d987d6cfc00298d6845f707b751672fd8c0d9c83b7b50832a254
  accessed_at: '2026-12-16T21:19:53.873823Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/agricultural_waste_material.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/nebraska-corn-residue-soil-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/nebraska-corn-residue-soil-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/nebraska-corn-residue-soil-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000371
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of removing corn harvest residue on soil cover, runoff onset and
    sediment loss
  outcome: supported
  summary: Wienhold and Gilley compared retained and partially removed corn harvest
    residue in replicated strips of an irrigated Nebraska field. Rainfall simulations
    lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture
    and again 24 hours later. Partial removal left 6.0 Mg/ha of residue and 49.5%
    cover. The retained strips had 12.9 Mg/ha and 77% cover. Runoff began after 195.9
    seconds with partial residue removal and after 239.5 seconds with retention. Sediment
    loss was 0.36 Mg/ha in the partial-removal treatment and 0.27 Mg/ha in the retained
    treatment.
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: nebraska-corn-residue-soil-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A Nebraska field study quantifies the soil protection provided by retained
    corn harvest residue
  description: Wienhold and Gilley compared retained and partially removed corn harvest
    residue in replicated strips of an irrigated Nebraska field. Rainfall simulations
    lasted 30 minutes at a mean 83 mm/h. Each plot received rain at antecedent moisture
    and again 24 hours later. Partial removal left 6.0 Mg/ha of residue and 49.5%
    cover. The retained strips had 12.9 Mg/ha and 77% cover. Runoff began after 195.9
    seconds with partial residue removal and after 239.5 seconds with retention. Sediment
    loss was 0.36 Mg/ha in the partial-removal treatment and 0.27 Mg/ha in the retained
    treatment.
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
  - ENVO:01000371
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field comparison of corn harvest residue retention, plot cover,
    runoff onset and sediment export.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the mass remaining after partial removal.
  - Keep the whole-residue and cob-only contrasts distinct.
  - Report seconds to runoff separately from sediment exported per unit area.
  target_ids:
  - ENVO:01000371
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Authoritative study graph
limitations:
- The publicly available technical abstracts report the numerical contrasts without
  the full treatment-by-rainfall table.
- The runoff and sediment values are the reported residue treatment comparisons across
  the study. Neither is assigned to a single rainfall run.
- Cob removal was a separate treatment within each strip. The authors reported no
  cob-only effect on sediment loss.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T004852Z-agricultural-waste-manure-extract-response
  relationship: The previous graph concerns manure treatment. The present study concerns
    crop harvest residue remaining in a field.
```
