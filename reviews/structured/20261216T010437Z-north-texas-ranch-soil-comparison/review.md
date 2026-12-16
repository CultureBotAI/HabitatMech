# Add field evidence on North Texas ranch soil aggregate stability and sediment loss

- Review: 20261216T010437Z-north-texas-ranch-soil-comparison
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:58:48Z
- Finished UTC: 2026-12-16T01:04:37.180986Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Long-managed commercial ranches differed in aggregate stability and simulated-rain sediment loss. The existing record covers a laboratory wetting test.

## Scope And Provenance

An additional field graph is supported for the selected heavy-continuous and multipaddock ranches. The existing soil wetting graph remains independently assessed.

Selection: One GOLD ranch soil record and one physical field comparison of commercial cattle-ranch soils in North Texas.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b102e734ce | data/habitats/terrestrial/ranch_soil.yaml | generated | ranch soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current closed schema | passed | True | habitatmech:GOLD.b102e734ce | The full original ranch soil record passed closed-schema validation. |
| Strict baseline | passed | True | habitatmech:GOLD.b102e734ce | The existing scientific record passed strict validation. |
| Proposed causal graph | passed | True | habitatmech:GOLD.b102e734ce | The full two-graph candidate passed native causal validation. |
| Strict proposed record | passed | True | habitatmech:GOLD.b102e734ce | The sole changed record passed strict validation after the native dry projection, with the Ryals graph and its history preserved. |

## Scientific And Domain Assessments

### Studied ranch soils

identity: supported. Targets: habitatmech:GOLD.b102e734ce.

The authors sampled soils on working commercial cattle ranches across three Texas counties. These sites provide independent examples of the exact livestock-ranch soil habitat.

### Field aggregate stability and plot sediment loss

graph: supported. Targets: habitatmech:GOLD.b102e734ce.

Table 4 supports two field contrasts between pre-existing management groups. The standardized rainfall exposure yielded a plot-scale sediment-loss estimate. Cross-site observations cannot isolate a management effect.

### Earlier evidence and its working scope

evidence: supported. Targets: habitatmech:GOLD.b102e734ce.

The former wetting response concerns a separate laboratory study and has its own resolved, four-owner finding. The field comparison can be added alongside it.

## Findings

### F1: Add field evidence on North Texas ranch soil aggregate stability and sediment loss

minor / open / confirmed; issue key: gold-b102e734ce-north-texas-ranch-soil-field-comparison.

An additional field graph is supported for the selected heavy-continuous and multipaddock ranches. The existing soil wetting graph remains independently assessed.

## Recommended Actions And Acceptance Checks

### A1

Append the North Texas comparison using the measured stability and simulated-rain loss values.

- Confirm the original field design, sample timing, units and Table 4 group letters.
- Reproduce the record from authoritative inputs and retain the original Ryals graph, event, identity and other fields.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/ranch_soil.yaml; Complete generated record and frozen ranch soil attestation | supports | The livestock ranch soil record contains the Ryals and Silver laboratory wetting graph. Its source is GOLD node 5726 and its parents are soil and farm soil. |
| E2 | https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf; Teague et al. (2011), sections 2.1–2.4 and Tables 1 and 12 | supports | North Texas commercial cattle ranches in Cooke, Parker and Jack counties were selected across grazing practices. Sampling included upland and footslope soils. The authors document a replacement heavy-continuous site and its later sampling in Parker County. |
| E3 | https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf; Sections 2.4–2.5, Results 3.1 and Table 4, printed page 313 | supports | Mean aggregate stability was 81% on heavy-continuous ranches and 93% on multipaddock ranches. The measurements covered 5, 10 and 15 cm. Table 4 reports a single percentage per management group. |
| E4 | https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf; Sections 2.4–2.7 and 3.1, Table 4 and its within-row significance footnote | supports | Sediment loss under imposed rainfall was 18.0 and 4.0 g/m² in heavy continuous and multipaddock groups. Three plots per grazing treatment at each site supplied plot-scale observations. Different letters identify the two within-row groups at p &lt; 0.05. |
| E5 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Prior joint wetting finding F32 and its predecessor | supports | The four-owner wetting finding has an existing resolved occurrence. Its earlier experiment and all four original targets are preserved. |

## Limits And Additional Notes

- Grazing regimes were existing management categories in selected commercial ranches. The sampling and statistical blocking by county did not randomize management. Rainfall was experimentally imposed on small plots; there was no before/after grazing intervention.
- Site and timing can covary with grazing practice. Rainfall-simulation plots were within-site samples. The per-area sediment-loss estimates apply to the standardized field event and give no annual or watershed export. The contrast in aggregate stability does not establish it caused the sediment-loss contrast.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T010437Z-north-texas-ranch-soil-comparison
kind: record
repository: CultureBotAI/HabitatMech
title: Add field evidence on North Texas ranch soil aggregate stability and sediment
  loss
started_at: '2026-12-16T00:58:48Z'
finished_at: '2026-12-16T01:04:37.180986Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/ranch_soil.yaml
    sha256: 7b6c9455ba72ea3762949a18cafb437096d10ff89f7ede6ae4b9bddf91b384f4
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/ranch_soil.yaml
    sha256: 5bbfd807bad5025a45917538d737d4e09b60afacea7b0f775c43dfcc71e6efa0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T140627Z-pasture-ranch-soil-wetting-responses/review.yaml
    sha256: 753e024459678e8b81ba05dcdefb08ec50af3987eabc04d2dd613c301c1f74cc
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.b102e734ce
  path: data/habitats/terrestrial/ranch_soil.yaml
  kind: generated
  label: ranch soil
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native causal overlay for the ranch soil record
scope:
  description: An additional field graph is supported for the selected heavy-continuous
    and multipaddock ranches. The existing soil wetting graph remains independently
    assessed.
  selection: One GOLD ranch soil record and one physical field comparison of commercial
    cattle-ranch soils in North Texas.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b102e734ce
summary: Long-managed commercial ranches differed in aggregate stability and simulated-rain
  sediment loss. The existing record covers a laboratory wetting test.
checks:
- check_id: C1
  name: Current closed schema
  command: just validate data/habitats/terrestrial/ranch_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The full original ranch soil record passed closed-schema validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/terrestrial/ranch_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The existing scientific record passed strict validation.
- check_id: C3
  name: Proposed causal graph
  command: just validate-causal .temp/north-texas-ranch-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The full two-graph candidate passed native causal validation.
- check_id: C4
  name: Strict proposed record
  command: just validate-strict .temp/north-texas-ranch-soil/ranch_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The sole changed record passed strict validation after the native dry projection,
    with the Ryals graph and its history preserved.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/ranch_soil.yaml
  locator: Complete generated record and frozen ranch soil attestation
  summary: The livestock ranch soil record contains the Ryals and Silver laboratory
    wetting graph. Its source is GOLD node 5726 and its parents are soil and farm
    soil.
  support: supports
  accessed_at: '2026-12-16T01:04:37.169539Z'
  snapshot_sha256: 5bbfd807bad5025a45917538d737d4e09b60afacea7b0f775c43dfcc71e6efa0
- evidence_id: E2
  kind: primary_source
  reference: https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf
  locator: Teague et al. (2011), sections 2.1–2.4 and Tables 1 and 12
  summary: North Texas commercial cattle ranches in Cooke, Parker and Jack counties
    were selected across grazing practices. Sampling included upland and footslope
    soils. The authors document a replacement heavy-continuous site and its later
    sampling in Parker County.
  support: supports
  accessed_at: '2026-12-16T01:04:37.169539Z'
  snapshot_sha256: c9981938ae4e2635eda0290a91f7d2e2263eea4f05703091780937cd4b7f4c2f
- evidence_id: E3
  kind: primary_source
  reference: https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf
  locator: Sections 2.4–2.5, Results 3.1 and Table 4, printed page 313
  summary: Mean aggregate stability was 81% on heavy-continuous ranches and 93% on
    multipaddock ranches. The measurements covered 5, 10 and 15 cm. Table 4 reports
    a single percentage per management group.
  support: supports
  accessed_at: '2026-12-16T01:04:37.169539Z'
  snapshot_sha256: c9981938ae4e2635eda0290a91f7d2e2263eea4f05703091780937cd4b7f4c2f
- evidence_id: E4
  kind: primary_source
  reference: https://ovis21.com/wp-content/uploads/2021/02/Ovis21_1.-Grazing-management-impacts-in-north-Texas-2011-copy.pdf
  locator: Sections 2.4–2.7 and 3.1, Table 4 and its within-row significance footnote
  summary: Sediment loss under imposed rainfall was 18.0 and 4.0 g/m² in heavy continuous
    and multipaddock groups. Three plots per grazing treatment at each site supplied
    plot-scale observations. Different letters identify the two within-row groups
    at p < 0.05.
  support: supports
  accessed_at: '2026-12-16T01:04:37.169539Z'
  snapshot_sha256: c9981938ae4e2635eda0290a91f7d2e2263eea4f05703091780937cd4b7f4c2f
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Prior joint wetting finding F32 and its predecessor
  summary: The four-owner wetting finding has an existing resolved occurrence. Its
    earlier experiment and all four original targets are preserved.
  support: supports
  accessed_at: '2026-12-16T01:04:37.169539Z'
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
assessments:
- assessment_id: A1
  area: identity
  topic: Studied ranch soils
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b102e734ce
  evidence_ids:
  - E1
  - E2
  summary: The authors sampled soils on working commercial cattle ranches across three
    Texas counties. These sites provide independent examples of the exact livestock-ranch
    soil habitat.
- assessment_id: A2
  area: graph
  topic: Field aggregate stability and plot sediment loss
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b102e734ce
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Table 4 supports two field contrasts between pre-existing management groups.
    The standardized rainfall exposure yielded a plot-scale sediment-loss estimate.
    Cross-site observations cannot isolate a management effect.
- assessment_id: A3
  area: evidence
  topic: Earlier evidence and its working scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b102e734ce
  evidence_ids:
  - E1
  - E5
  summary: The former wetting response concerns a separate laboratory study and has
    its own resolved, four-owner finding. The field comparison can be added alongside
    it.
findings:
- finding_id: F1
  issue_key: gold-b102e734ce-north-texas-ranch-soil-field-comparison
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Add field evidence on North Texas ranch soil aggregate stability and sediment
    loss
  description: An additional field graph is supported for the selected heavy-continuous
    and multipaddock ranches. The existing soil wetting graph remains independently
    assessed.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native causal overlay for the ranch soil record
actions:
- action_id: A1
  description: Append the North Texas comparison using the measured stability and
    simulated-rain loss values.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native causal overlay for the ranch soil record
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Confirm the original field design, sample timing, units and Table 4 group letters.
  - Reproduce the record from authoritative inputs and retain the original Ryals graph,
    event, identity and other fields.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The prior joint laboratory-wetting finding was resolved for its complete
    original target scope. This review concerns a separate field comparison.
limitations:
- Grazing regimes were existing management categories in selected commercial ranches.
  The sampling and statistical blocking by county did not randomize management. Rainfall
  was experimentally imposed on small plots; there was no before/after grazing intervention.
- Site and timing can covary with grazing practice. Rainfall-simulation plots were
  within-site samples. The per-area sediment-loss estimates apply to the standardized
  field event and give no annual or watershed export. The contrast in aggregate stability
  does not establish it caused the sediment-loss contrast.
```
