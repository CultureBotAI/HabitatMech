# Soil inorganic phosphorus fractions after four years of phosphorus addition in an Everglades slough

- Review: 20261216T005519Z-everglades-wetland-soil-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T00:53:50.039232Z
- Finished UTC: 2026-12-16T00:55:19.401347Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m × 2 m plots in the slough of Water Conservation Area 2B, central Florida Everglades. They compared treated and control plots in a randomized complete-block field experiment. The mean concentration of operationally calcium-bound inorganic P in high-P plots was about 11.7 times the control mean. This fraction constituted 45% of the sum of extracted P fractions in high-P soil and 7% in control soil. The mean concentration of easily exchangeable inorganic P in high-P surface soil was 16 times the control mean, calculated from 32 divided by 2 in the slough rows of Table 2.

## Scope And Provenance

Additional 0–5 cm marl soil was collected in August 1994 for phosphorus fractionation, four years after additions began. The slough had a marl surface over peat. The study compared the plots at harvest.

Selection: The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED status with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM assertion. The Florida slough provides an independent example, with no asserted link to that source organism.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fc35741739 | data/habitats/aquatic/soil__b5a2e0b1.yaml | generated | freshwater wetland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fc35741739 | The native validation passed. |

## Scientific And Domain Assessments

### Phosphorus fractions in freshwater slough soil under field enrichment

evidence: supported. Targets: habitatmech:GOLD.fc35741739.

Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m × 2 m plots in the slough of Water Conservation Area 2B, central Florida Everglades. They compared treated and control plots in a randomized complete-block field experiment. The mean concentration of operationally calcium-bound inorganic P in high-P plots was about 11.7 times the control mean. This fraction constituted 45% of the sum of extracted P fractions in high-P soil and 7% in control soil. The mean concentration of easily exchangeable inorganic P in high-P surface soil was 16 times the control mean, calculated from 32 divided by 2 in the slough rows of Table 2.

## Findings

### F1: The freshwater wetland soil record lacks the observed Everglades surface-soil phosphorus response

minor / open / confirmed; issue key: everglades-wetland-soil-phosphorus.

The native record currently documents a reconstructed nitrate microcosm. A separate replicated field comparison measured phosphorus fractions in the surface soil of a freshwater slough.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Water Conservation Area 2B slough field treatment and the calcium-bound and easily exchangeable inorganic phosphorus contrasts.

- Verify the field plot allocation, four-year sampling interval, material and depth, and the units-independent ratios and percentages against Table 2.
- Preserve the Carrino graph, records, prior events, GOLD provenance and soil parent. Check all-owner projection, new event, history and forced canary.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/soil__b5a2e0b1.yaml; Habitat definition, GOLD source, broader soil parent and existing graph | supports | The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED status with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM assertion. The Florida slough provides an independent example, with no asserted link to that source organism. |
| E2 | reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml; F33–F35, this owner | supports | The December follow-up resolved F33, F34 and F35 for the mapping endpoint, broader soil parent and Carrino vernal-pool assay. That assay measured a nitrogen response under imposed laboratory conditions. The field experiment adds a separate study of slough surface soil. |
| E3 | https://doi.org/10.1016/S0304-3770(00)00098-X; §§2.1, 2.3, 2.4, field plots and surface soil sampling | supports | Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m × 2 m plots in the slough of Water Conservation Area 2B, central Florida Everglades. They compared treated and control plots in a randomized complete-block field experiment. Additional 0–5 cm marl soil was collected in August 1994 for phosphorus fractionation, four years after additions began. The slough had a marl surface over peat. The study compared the plots at harvest. Twenty-seven plots per vegetation community comprised nine treatments with three replicates each. Enclosed and unenclosed controls were compared initially and combined for comparisons with fertilized plots. Table 2 labels its fraction means n = 3. The treatment differences in the two selected concentrations meet the authors’ 0.05 criterion. Parentheses give percentages of the summed P fractions. |
| E4 | https://doi.org/10.1016/S0304-3770(00)00098-X; §3.3.2 and Table 2, slough calcium-bound and easily exchangeable inorganic P, control and high P | supports | The mean concentration of operationally calcium-bound inorganic P in high-P plots was about 11.7 times the control mean. This fraction constituted 45% of the sum of extracted P fractions in high-P soil and 7% in control soil. The mean concentration of easily exchangeable inorganic P in high-P surface soil was 16 times the control mean, calculated from 32 divided by 2 in the slough rows of Table 2. |
| E5 | https://scholars.duke.edu/publication/688051; Duke University bibliographic record and author abstract | supports | The authors identify a four-year field treatment and report enrichment of calcium-bound inorganic P in slough soils and of easily exchangeable fractions in both slough and sawgrass soils. |

## Limits And Additional Notes

- Extractable pools are operational chemical measurements on field-treated soil. Extracted concentrations do not measure an in-situ precipitation rate or identify a mineral or microbial pathway. The ratios use concentrations in common units. They compare randomized plots at the end of four years.
- Twenty-seven plots per vegetation community comprised nine treatments with three replicates each. Enclosed and unenclosed controls were compared initially and combined for comparisons with fertilized plots. Table 2 labels its fraction means n = 3. The treatment differences in the two selected concentrations meet the authors’ 0.05 criterion. Parentheses give percentages of the summed P fractions.
- The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED status with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM assertion. The Florida slough provides an independent example, with no asserted link to that source organism.
- The December follow-up resolved F33, F34 and F35 for the mapping endpoint, broader soil parent and Carrino vernal-pool assay. That assay measured a nitrogen response under imposed laboratory conditions. The field experiment adds a separate study of slough surface soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T005519Z-everglades-wetland-soil-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Soil inorganic phosphorus fractions after four years of phosphorus addition
  in an Everglades slough
started_at: '2026-12-16T00:53:50.039232Z'
finished_at: '2026-12-16T00:55:19.401347Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original methods, results, selected
    rows and footnotes of Table 2. A second reader independently checked the field
    design, denominator of the percentages and calcium-bound contrast.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m × 2
  m plots in the slough of Water Conservation Area 2B, central Florida Everglades.
  They compared treated and control plots in a randomized complete-block field experiment.
  The mean concentration of operationally calcium-bound inorganic P in high-P plots
  was about 11.7 times the control mean. This fraction constituted 45% of the sum
  of extracted P fractions in high-P soil and 7% in control soil. The mean concentration
  of easily exchangeable inorganic P in high-P surface soil was 16 times the control
  mean, calculated from 32 divided by 2 in the slough rows of Table 2.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/soil__b5a2e0b1.yaml
    sha256: cf27f26434fe17b9168241e86e23044c317d6e7aad5f77d03d6ae595071e1c47
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.fc35741739
  label: freshwater wetland soil
  path: data/habitats/aquatic/soil__b5a2e0b1.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
scope:
  description: Additional 0–5 cm marl soil was collected in August 1994 for phosphorus
    fractionation, four years after additions began. The slough had a marl surface
    over peat. The study compared the plots at harvest.
  selection: The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED
    status with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM
    assertion. The Florida slough provides an independent example, with no asserted
    link to that source organism.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fc35741739
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/soil__b5a2e0b1.yaml
  locator: Habitat definition, GOLD source, broader soil parent and existing graph
  summary: The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED
    status with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM
    assertion. The Florida slough provides an independent example, with no asserted
    link to that source organism.
  snapshot_sha256: cf27f26434fe17b9168241e86e23044c317d6e7aad5f77d03d6ae595071e1c47
  accessed_at: '2026-12-16T00:55:19.401347Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
  locator: F33–F35, this owner
  summary: The December follow-up resolved F33, F34 and F35 for the mapping endpoint,
    broader soil parent and Carrino vernal-pool assay. That assay measured a nitrogen
    response under imposed laboratory conditions. The field experiment adds a separate
    study of slough surface soil.
  snapshot_sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
  accessed_at: '2026-12-16T00:55:19.401347Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0304-3770(00)00098-X
  locator: §§2.1, 2.3, 2.4, field plots and surface soil sampling
  summary: Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m ×
    2 m plots in the slough of Water Conservation Area 2B, central Florida Everglades.
    They compared treated and control plots in a randomized complete-block field experiment.
    Additional 0–5 cm marl soil was collected in August 1994 for phosphorus fractionation,
    four years after additions began. The slough had a marl surface over peat. The
    study compared the plots at harvest. Twenty-seven plots per vegetation community
    comprised nine treatments with three replicates each. Enclosed and unenclosed
    controls were compared initially and combined for comparisons with fertilized
    plots. Table 2 labels its fraction means n = 3. The treatment differences in the
    two selected concentrations meet the authors’ 0.05 criterion. Parentheses give
    percentages of the summed P fractions.
  snapshot_sha256: 2d1dc420516a6dbc11d95e1a55200867b6790fe601512ea4b104273d378db720
  accessed_at: '2026-12-16T00:55:19.401347Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0304-3770(00)00098-X
  locator: §3.3.2 and Table 2, slough calcium-bound and easily exchangeable inorganic
    P, control and high P
  summary: The mean concentration of operationally calcium-bound inorganic P in high-P
    plots was about 11.7 times the control mean. This fraction constituted 45% of
    the sum of extracted P fractions in high-P soil and 7% in control soil. The mean
    concentration of easily exchangeable inorganic P in high-P surface soil was 16
    times the control mean, calculated from 32 divided by 2 in the slough rows of
    Table 2.
  snapshot_sha256: 2d1dc420516a6dbc11d95e1a55200867b6790fe601512ea4b104273d378db720
  accessed_at: '2026-12-16T00:55:19.401347Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://scholars.duke.edu/publication/688051
  locator: Duke University bibliographic record and author abstract
  summary: The authors identify a four-year field treatment and report enrichment
    of calcium-bound inorganic P in slough soils and of easily exchangeable fractions
    in both slough and sawgrass soils.
  snapshot_sha256: d7b56b2c45119bccafa6f8ddfd36b8a9c5c32cb5f914cff6d0d6af5f108c918a
  accessed_at: '2026-12-16T00:55:19.401347Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/soil__b5a2e0b1.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/everglades-wetland-soil-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/everglades-wetland-soil-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/everglades-wetland-soil-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fc35741739
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Phosphorus fractions in freshwater slough soil under field enrichment
  outcome: supported
  summary: Chiang et al. applied high phosphorus alone (4.8 g P m⁻² yr⁻¹) to 2 m ×
    2 m plots in the slough of Water Conservation Area 2B, central Florida Everglades.
    They compared treated and control plots in a randomized complete-block field experiment.
    The mean concentration of operationally calcium-bound inorganic P in high-P plots
    was about 11.7 times the control mean. This fraction constituted 45% of the sum
    of extracted P fractions in high-P soil and 7% in control soil. The mean concentration
    of easily exchangeable inorganic P in high-P surface soil was 16 times the control
    mean, calculated from 32 divided by 2 in the slough rows of Table 2.
  target_ids:
  - habitatmech:GOLD.fc35741739
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: everglades-wetland-soil-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The freshwater wetland soil record lacks the observed Everglades surface-soil
    phosphorus response
  description: The native record currently documents a reconstructed nitrate microcosm.
    A separate replicated field comparison measured phosphorus fractions in the surface
    soil of a freshwater slough.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Water Conservation Area 2B slough field treatment and the calcium-bound
    and easily exchangeable inorganic phosphorus contrasts.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the field plot allocation, four-year sampling interval, material and depth,
    and the units-independent ratios and percentages against Table 2.
  - Preserve the Carrino graph, records, prior events, GOLD provenance and soil parent.
    Check all-owner projection, new event, history and forced canary.
  target_ids:
  - habitatmech:GOLD.fc35741739
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__b5a2e0b1.yaml
    role: Authoritative study graph
limitations:
- Extractable pools are operational chemical measurements on field-treated soil. Extracted
  concentrations do not measure an in-situ precipitation rate or identify a mineral
  or microbial pathway. The ratios use concentrations in common units. They compare
  randomized plots at the end of four years.
- Twenty-seven plots per vegetation community comprised nine treatments with three
  replicates each. Enclosed and unenclosed controls were compared initially and combined
  for comparisons with fertilized plots. Table 2 labels its fraction means n = 3.
  The treatment differences in the two selected concentrations meet the authors’ 0.05
  criterion. Parentheses give percentages of the summed P fractions.
- The native freshwater wetland soil has a minted GOLD identifier and UNGROUNDED status
  with soil as its broader parent. GOLD node 5376 carries one frozen ORGANISM assertion.
  The Florida slough provides an independent example, with no asserted link to that
  source organism.
- The December follow-up resolved F33, F34 and F35 for the mapping endpoint, broader
  soil parent and Carrino vernal-pool assay. That assay measured a nitrogen response
  under imposed laboratory conditions. The field experiment adds a separate study
  of slough surface soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The December follow-up resolved F33, F34 and F35 for the mapping endpoint,
    broader soil parent and Carrino vernal-pool assay. That assay measured a nitrogen
    response under imposed laboratory conditions. The field experiment adds a separate
    study of slough surface soil.
```
