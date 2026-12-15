# Phosphate fertilizer comparisons in uranium-contaminated farmland soil

- Review: 20261215T212847Z-ili-uranium-agricultural-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:27:36.913366Z
- Finished UTC: 2026-12-15T21:28:47.810254Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two water-soluble phosphate fertilizers lowered extractable uranium in a laboratory comparison using topsoil collected from an agricultural field in Xinjiang.

## Scope And Provenance

The experiment measured uranium extractability in collected alkaline agricultural soil seven days after treatment.

Selection: The native record covers uranium-contaminated soil. Its current graph concerns a cultured isolate obtained from another soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d722422e31 | data/habitats/terrestrial/uranium_contaminated.yaml | generated | uranium-contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d722422e31 | The native validation passed. |

## Scientific And Domain Assessments

### Change in extractable soil uranium following separate fertilizer treatments

evidence: supported. Targets: habitatmech:GOLD.d722422e31.

The authors compared treated soil with a control. Their results give a 70.5% decrease for potassium dihydrogen phosphate and a 68.2% decrease for calcium dihydrogen phosphate after seven days.

## Findings

### F1: The record lacks a treatment response measured directly in uranium-contaminated soil

minor / open / confirmed; issue key: ili-uranium-agricultural-soil.

The current graph accurately describes a culture assay. The Ili experiment adds direct evidence for the response of a soil uranium fraction to fertilizer.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two seven-day fertilizer comparisons for extractable uranium in collected Ili topsoil.

- Preserve the existing isolate graph and its evidence.
- Identify the two phosphate compounds and record the control comparison for each.
- Confine the measured outcome to uranium extractability in the sampled soil.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/uranium_contaminated.yaml; Native habitat definition, GOLD source path and existing isolate graph | supports | The record identifies soil with elevated uranium and already represents a culture comparison using a soil-derived isolate. |
| E2 | https://doi.org/10.1016/j.envres.2022.115172; Dong et al. (2023), abstract, PMID 36584849 | supports | The authors identify the sampled tillage layer and the two water-soluble phosphate fertilizers and report the decrease in the exchangeable fraction for each. |
| E3 | https://www.sciencedirect.com/science/article/abs/pii/S0013935122024999; Study area and results accompanying Figure 1a. Snapshot is the curator's transcription of numerical comparisons from the publisher's text. | supports | The published results specify the control, the seven-day endpoint and the extractable uranium responses for the individual treatment arms. |

## Limits And Additional Notes

- The sample came from one alkaline agricultural field.
- The soil assay measures an operationally defined extractable fraction. The authors investigated plant uptake in a separate experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T212847Z-ili-uranium-agricultural-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Phosphate fertilizer comparisons in uranium-contaminated farmland soil
started_at: '2026-12-15T21:27:36.913366Z'
finished_at: '2026-12-15T21:28:47.810254Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the existing overlay and its prior review
    with the study abstract, the publisher's study-area description and the results
    for Figure 1a.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two water-soluble phosphate fertilizers lowered extractable uranium in a
  laboratory comparison using topsoil collected from an agricultural field in Xinjiang.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/uranium_contaminated.yaml
    sha256: 772c3501b2586cddd73d0a6d5a05a0ea3b0e75ec468f9aed085b9d3ed0e99400
    role: target
  - path: reviews/structured/20261214T051206Z-uranium-soil-zj3-repair-proposal/review.yaml
    sha256: 9bca01b3491aa465b0b6513d783c3e6eb2543283f02c8b6b151d130e4a843769
    role: context
targets:
- target_id: habitatmech:GOLD.d722422e31
  label: uranium-contaminated soil
  path: data/habitats/terrestrial/uranium_contaminated.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
scope:
  description: The experiment measured uranium extractability in collected alkaline
    agricultural soil seven days after treatment.
  selection: The native record covers uranium-contaminated soil. Its current graph
    concerns a cultured isolate obtained from another soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d722422e31
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/uranium_contaminated.yaml
  locator: Native habitat definition, GOLD source path and existing isolate graph
  summary: The record identifies soil with elevated uranium and already represents
    a culture comparison using a soil-derived isolate.
  snapshot_sha256: 772c3501b2586cddd73d0a6d5a05a0ea3b0e75ec468f9aed085b9d3ed0e99400
  accessed_at: '2026-12-15T21:28:47.810254Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.envres.2022.115172
  locator: Dong et al. (2023), abstract, PMID 36584849
  summary: The authors identify the sampled tillage layer and the two water-soluble
    phosphate fertilizers and report the decrease in the exchangeable fraction for
    each.
  snapshot_sha256: bcaf4e5403c7f33de9483c785f2a0a32ebd45647274c905ea52cdb7eeb68596f
  accessed_at: '2026-12-15T21:28:47.810254Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.sciencedirect.com/science/article/abs/pii/S0013935122024999
  locator: Study area and results accompanying Figure 1a. Snapshot is the curator's
    transcription of numerical comparisons from the publisher's text.
  summary: The published results specify the control, the seven-day endpoint and the
    extractable uranium responses for the individual treatment arms.
  snapshot_sha256: 3344ee2418890e7d5c637bde682b1c38c6288dad22b423899c410a69a9d89886
  accessed_at: '2026-12-15T21:28:47.810254Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/uranium_contaminated.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/ili-uranium-agricultural-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/ili-uranium-agricultural-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/ili-uranium-agricultural-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d722422e31
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Change in extractable soil uranium following separate fertilizer treatments
  outcome: supported
  summary: The authors compared treated soil with a control. Their results give a
    70.5% decrease for potassium dihydrogen phosphate and a 68.2% decrease for calcium
    dihydrogen phosphate after seven days.
  target_ids:
  - habitatmech:GOLD.d722422e31
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: ili-uranium-agricultural-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks a treatment response measured directly in uranium-contaminated
    soil
  description: The current graph accurately describes a culture assay. The Ili experiment
    adds direct evidence for the response of a soil uranium fraction to fertilizer.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.d722422e31
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two seven-day fertilizer comparisons for extractable uranium
    in collected Ili topsoil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing isolate graph and its evidence.
  - Identify the two phosphate compounds and record the control comparison for each.
  - Confine the measured outcome to uranium extractability in the sampled soil.
  target_ids:
  - habitatmech:GOLD.d722422e31
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Authoritative study graph
limitations:
- The sample came from one alkaline agricultural field.
- The soil assay measures an operationally defined extractable fraction. The authors
  investigated plant uptake in a separate experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261214T051206Z-uranium-soil-zj3-repair-proposal
  relationship: The earlier review established what the isolate culture comparison
    supports. The new study uses a different site and tests the collected soil.
```
