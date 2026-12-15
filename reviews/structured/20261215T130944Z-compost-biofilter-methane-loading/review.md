# Methane mass balance across two loading phases in a compost biofilter column

- Review: 20261215T130944Z-compost-biofilter-methane-loading
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:05:52.590814Z
- Finished UTC: 2026-12-15T13:09:44.324879Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The measured fraction of methane removed fell at the higher load, while the amount removed per area rose. One experimental column supplied both observations.

## Scope And Provenance

Compost biofilter packing, applied methane load and whole-column gas balance.

Selection: The existing compost biofilter record and an original study using packing obtained from a full-scale filter.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002153 | data/habitats/engineered/compost_biofilter.yaml | generated | compost biofilter |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline | passed | True | ENVO:00002153 | The current record passed native schema validation. |
| Overlay | passed | True | ENVO:00002153 | The candidate overlay passed native validation. |
| Projection | passed | True | ENVO:00002153 | The projected owner passed strict validation. |
| Whole corpus | passed | True | ENVO:00002153 | One of 3,218 concepts changed and all assigned paths were retained. |

## Scientific And Domain Assessments

### Experimental unit and endpoint

evidence: supported. Targets: ENVO:00002153.

The authors collected inlet and outlet flows repeatedly within the same column. Their reported area-normalized rate and percentage removal answer different questions.

## Findings

### F1: The whole-column methane response is absent

minor / open / confirmed; issue key: compost-biofilter-column-b-methane-load-response.

The measured net methane balance changed across load phases in the same compost biofilter column. The owner can carry a graph for this experiment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the column-B loading comparison while preserving the separate PREGO association.

- Reproduce the cited phase-specific means and document the repeated-measure design.
- Inspect the native forced canary and validate the overlay, record and curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/compost_biofilter.yaml; Definition and PREGO association | supports | The record represents a compost-containing biofilter. Its single PREGO taxon association concerns Methylibium petroleiphilum PM1. |
| E2 | https://doi.org/10.3390/en13112872; Sections 2.1, 2.3 and 2.4, Table 1 and Equation 1 | supports | The authors obtained compost and sand material from a full-scale filter. The moisture target for column B was 30% by wet mass, with 32.60 ± 0.52% reported for the packing in Table 1. They ran successive methane load phases in the same three columns. Global efficiency is the fraction of inlet methane missing from the outlet gas flow. |
| E3 | https://doi.org/10.3390/en13112872; Table 2, column B, 100–200 and above-300 rows; Section 3.4 | supports | At the earlier and later loads, mean fractional removal was 95.82% and 59.30%. Absolute area-normalized removal was 149.15 and 237.11 g methane per square metre per day. The authors monitored the final configuration twice. |
| E4 | reviews/structured/20261011T071206Z-compost_biofilter/review.yaml; October 2026 scientific review, assessments and findings | supports | The prior review considered the PM1 association and optional fields. It recorded no open findings. The present review addresses the whole-column loading experiment. |

## Limits And Additional Notes

- Loading phases followed a fixed order. Inlet flow, gas composition and retention time changed between the selected phases. The highest load was sampled twice.
- The mass-balance experiment did not identify which organisms accounted for net removal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
kind: record
review_id: 20261215T130944Z-compost-biofilter-methane-loading
repository: CultureBotAI/HabitatMech
title: Methane mass balance across two loading phases in a compost biofilter column
started_at: '2026-12-15T13:05:52.590814Z'
finished_at: '2026-12-15T13:09:44.324879Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the primary experiment, its inlet and outlet
    mass-balance equation and the column B rows of Table 2.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The measured fraction of methane removed fell at the higher load, while the
  amount removed per area rose. One experimental column supplied both observations.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/compost_biofilter.yaml
    sha256: 86c54ddd9179b0a7742a5a3cddba10a406a33731ddb426fdb42f11bd8ad3f386
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261011T071206Z-compost_biofilter/review.yaml
    sha256: adbf3258d371e192e9ee87e25ca6a7ab6fc1544687ba648cead47bdfed8d733a
    role: context
targets:
- target_id: ENVO:00002153
  kind: generated
  label: compost biofilter
  path: data/habitats/engineered/compost_biofilter.yaml
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative mechanism overlay
scope:
  description: Compost biofilter packing, applied methane load and whole-column gas
    balance.
  selection: The existing compost biofilter record and an original study using packing
    obtained from a full-scale filter.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002153
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/compost_biofilter.yaml
  locator: Definition and PREGO association
  summary: The record represents a compost-containing biofilter. Its single PREGO
    taxon association concerns Methylibium petroleiphilum PM1.
  accessed_at: '2026-12-15T13:09:44.324879Z'
  support: supports
  snapshot_sha256: 86c54ddd9179b0a7742a5a3cddba10a406a33731ddb426fdb42f11bd8ad3f386
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/en13112872
  locator: Sections 2.1, 2.3 and 2.4, Table 1 and Equation 1
  summary: The authors obtained compost and sand material from a full-scale filter.
    The moisture target for column B was 30% by wet mass, with 32.60 ± 0.52% reported
    for the packing in Table 1. They ran successive methane load phases in the same
    three columns. Global efficiency is the fraction of inlet methane missing from
    the outlet gas flow.
  accessed_at: '2026-12-15T13:09:44.324879Z'
  support: supports
  snapshot_sha256: c0943a56e4c9e4bc9db8071c09ed7fec57d71ee4e665ce6bb1eb4ecb1ecbecdf
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/en13112872
  locator: Table 2, column B, 100–200 and above-300 rows; Section 3.4
  summary: At the earlier and later loads, mean fractional removal was 95.82% and
    59.30%. Absolute area-normalized removal was 149.15 and 237.11 g methane per square
    metre per day. The authors monitored the final configuration twice.
  accessed_at: '2026-12-15T13:09:44.324879Z'
  support: supports
  snapshot_sha256: c0943a56e4c9e4bc9db8071c09ed7fec57d71ee4e665ce6bb1eb4ecb1ecbecdf
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261011T071206Z-compost_biofilter/review.yaml
  locator: October 2026 scientific review, assessments and findings
  summary: The prior review considered the PM1 association and optional fields. It
    recorded no open findings. The present review addresses the whole-column loading
    experiment.
  accessed_at: '2026-12-15T13:09:44.324879Z'
  support: supports
  snapshot_sha256: adbf3258d371e192e9ee87e25ca6a7ab6fc1544687ba648cead47bdfed8d733a
checks:
- check_id: C1
  name: Baseline
  command: just validate data/habitats/engineered/compost_biofilter.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The current record passed native schema validation.
- check_id: C2
  name: Overlay
  command: just validate-causal .temp/biofilter-efficiency/candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The candidate overlay passed native validation.
- check_id: C3
  name: Projection
  command: just validate-strict .temp/biofilter-efficiency/projected.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: The projected owner passed strict validation.
- check_id: C4
  name: Whole corpus
  command: python .temp/biofilter-efficiency/project.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002153
  summary: One of 3,218 concepts changed and all assigned paths were retained.
assessments:
- assessment_id: A1
  area: evidence
  topic: Experimental unit and endpoint
  outcome: supported
  summary: The authors collected inlet and outlet flows repeatedly within the same
    column. Their reported area-normalized rate and percentage removal answer different
    questions.
  target_ids:
  - ENVO:00002153
  evidence_ids:
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: compost-biofilter-column-b-methane-load-response
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The whole-column methane response is absent
  description: The measured net methane balance changed across load phases in the
    same compost biofilter column. The owner can carry a graph for this experiment.
  target_ids:
  - ENVO:00002153
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative mechanism overlay
actions:
- action_id: ACT1
  description: Add the column-B loading comparison while preserving the separate PREGO
    association.
  target_ids:
  - ENVO:00002153
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_biofilter.yaml
    role: Authoritative mechanism overlay
  acceptance_checks:
  - Reproduce the cited phase-specific means and document the repeated-measure design.
  - Inspect the native forced canary and validate the overlay, record and curation
    history.
limitations:
- Loading phases followed a fixed order. Inlet flow, gas composition and retention
  time changed between the selected phases. The highest load was sampled twice.
- The mass-balance experiment did not identify which organisms accounted for net removal.
```
