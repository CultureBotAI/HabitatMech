# Radiocarbon distinguishes respired carbon from bulk soil carbon in Kohala B horizons

- Review: 20261216T021713Z-hawaiian-tropical-b-horizon-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:15:24.309633Z
- Finished UTC: 2026-12-16T02:17:13.354277Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Root-removed soils from all three B horizons released CO₂ with modern radiocarbon in laboratory incubations. Bulk soil from Bhsg and Bw/Bs had conventional radiocarbon ages of 1,200 and 7,025 years before present, respectively.

## Scope And Provenance

Bh, Bhsg and Bw/Bs material sampled beneath native rain forest on Kohala Mountain, Hawai‘i. Bulk horizon samples and CO₂ collected from prepared soil were analyzed separately.

Selection: The original study identifies the tropical rain forest and designates the deeper mineral samples by pedogenic horizon. The comparison uses the authors’ horizon assignments.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d97b60653f6d47ad805c511f9ee18eedbf275570.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8f75400740 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml | generated | tropical forest soil B horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8f75400740 | The native validation passed. |

## Scientific And Domain Assessments

### Radiocarbon evidence for the carbon used during respiration in tropical forest B horizons

evidence: supported. Targets: habitatmech:GOLD.8f75400740.

The gas released from the incubated deep mineral soil was younger than its bulk carbon pool. The measurements distinguish these pools without quantifying the fraction of field respiration supplied by each.

## Findings

### F1: Bulk and respired carbon in Kohala B horizons have distinguishable radiocarbon signatures

minor / open / confirmed; issue key: hawaiian-tropical-b-horizon-carbon.

The gas released from the incubated deep mineral soil was younger than its bulk carbon pool. The measurements distinguish these pools without quantifying the fraction of field respiration supplied by each.

## Recommended Actions And Acceptance Checks

### ACT1

Add the horizon-specific comparison of bulk soil and respired carbon to the tropical forest B-horizon record.

- Keep the bulk-soil ages separate from the modern radiocarbon classification of the incubation gas.
- Use analytical uncertainties as reported in Table 3 and identify the laboratory setting of the respiratory measurement.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml; Native identity and source attestation | supports | The original study identifies the tropical rain forest and designates the deeper mineral samples by pedogenic horizon. The comparison uses the authors’ horizon assignments. |
| E2 | https://doi.org/10.1029/2010JG001587; Marin-Spiotta et al. (2011), sections 2.7–2.8 and 3.5, Figure 7 and Table 3. | supports | Paired radiocarbon measurements distinguish the carbon released as CO₂ in incubations from bulk carbon in the same named B horizons from a native Hawaiian rain forest. |

## Limits And Additional Notes

- Conventional radiocarbon age characterizes the carbon mixture in a sample. It does not date the horizon.
- Roots, coarse organic debris and rocks were removed before incubation. The result concerns substrate use in those samples.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T021713Z-hawaiian-tropical-b-horizon-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Radiocarbon distinguishes respired carbon from bulk soil carbon in Kohala B
  horizons
started_at: '2026-12-16T02:15:24.309633Z'
finished_at: '2026-12-16T02:17:13.354277Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Root-removed soils from all three B horizons released CO₂ with modern radiocarbon
  in laboratory incubations. Bulk soil from Bhsg and Bw/Bs had conventional radiocarbon
  ages of 1,200 and 7,025 years before present, respectively.
source:
  git_revision: d97b60653f6d47ad805c511f9ee18eedbf275570
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
    sha256: 88e2b0b11f211ec17d5f75c5e46647bc3f6daf8a0d95c13bb6dbf6cba6c5ae70
    role: target
  - path: reviews/structured/20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons/review.yaml
    sha256: 195a34060a0f534b25e929842502d28212edcd24b83e1edca70e300923d33750
    role: context
targets:
- target_id: habitatmech:GOLD.8f75400740
  label: tropical forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
scope:
  description: Bh, Bhsg and Bw/Bs material sampled beneath native rain forest on Kohala
    Mountain, Hawai‘i. Bulk horizon samples and CO₂ collected from prepared soil were
    analyzed separately.
  selection: The original study identifies the tropical rain forest and designates
    the deeper mineral samples by pedogenic horizon. The comparison uses the authors’
    horizon assignments.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8f75400740
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  locator: Native identity and source attestation
  summary: The original study identifies the tropical rain forest and designates the
    deeper mineral samples by pedogenic horizon. The comparison uses the authors’
    horizon assignments.
  snapshot_sha256: 88e2b0b11f211ec17d5f75c5e46647bc3f6daf8a0d95c13bb6dbf6cba6c5ae70
  accessed_at: '2026-12-16T02:17:13.354277Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2010JG001587
  locator: Marin-Spiotta et al. (2011), sections 2.7–2.8 and 3.5, Figure 7 and Table
    3.
  summary: Paired radiocarbon measurements distinguish the carbon released as CO₂
    in incubations from bulk carbon in the same named B horizons from a native Hawaiian
    rain forest.
  snapshot_sha256: 654c711b16c17b967002663add294c5dda167122c96b4fa0e3374fd3694684a6
  accessed_at: '2026-12-16T02:17:13.354277Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/b_horizon_subsoil__3269183d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hawaiian-tropical-b-horizon-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hawaiian-tropical-b-horizon-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/hawaiian-tropical-b-horizon-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8f75400740
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Radiocarbon evidence for the carbon used during respiration in tropical forest
    B horizons
  outcome: supported
  summary: The gas released from the incubated deep mineral soil was younger than
    its bulk carbon pool. The measurements distinguish these pools without quantifying
    the fraction of field respiration supplied by each.
  target_ids:
  - habitatmech:GOLD.8f75400740
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: hawaiian-tropical-b-horizon-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Bulk and respired carbon in Kohala B horizons have distinguishable radiocarbon
    signatures
  description: The gas released from the incubated deep mineral soil was younger than
    its bulk carbon pool. The measurements distinguish these pools without quantifying
    the fraction of field respiration supplied by each.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the horizon-specific comparison of bulk soil and respired carbon
    to the tropical forest B-horizon record.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the bulk-soil ages separate from the modern radiocarbon classification of
    the incubation gas.
  - Use analytical uncertainties as reported in Table 3 and identify the laboratory
    setting of the respiratory measurement.
  target_ids:
  - habitatmech:GOLD.8f75400740
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative study graph
limitations:
- Conventional radiocarbon age characterizes the carbon mixture in a sample. It does
  not date the horizon.
- Roots, coarse organic debris and rocks were removed before incubation. The result
  concerns substrate use in those samples.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002502Z-uniao-bandeirantes-tropical-forest-soil-horizons
  relationship: The prior review documents the source identity and its existing qualifications.
```
