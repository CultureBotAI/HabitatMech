# Agricultural soil bulk density and porosity after wheel compaction

- Review: 20261216T014636Z-reckenholz-agricultural-soil-compaction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:44:37.387875Z
- Finished UTC: 2026-12-16T01:46:36.696723Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Wheel compaction raised bulk density at both 0.1 and 0.3 m depth and reduced total pore space. The total porosity decrease was about 15%, with little subsequent change during the two-year observation period.

## Scope And Provenance

The Reckenholz Soil Structure Observatory near Zürich, Switzerland, in the two years following the March 2014 soil compaction event.

Selection: The plots occupy a conventionally managed arable field sown with a grass–legume ley before experimental traffic. The published time series covers ley and bare plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Field compaction effects on agricultural soil density and pore volume

evidence: supported. Targets: ENVO:00002259.

The study reports significant increases in bulk density and decreases in total porosity at both measured depths. Figure 3 distinguishes compacted and control plots under each vegetation treatment.

## Findings

### F1: Field compaction effects on agricultural soil density and pore volume has direct field evidence

minor / open / confirmed; issue key: reckenholz-agricultural-soil-compaction.

The study reports significant increases in bulk density and decreases in total porosity at both measured depths. Figure 3 distinguishes compacted and control plots under each vegetation treatment.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured bulk density and total porosity responses to wheel compaction in agricultural soil.

- Preserve both measurement depths and the compacted versus noncompacted comparison.
- Use the reported relative reduction in porosity and limit follow-up to the observed two years.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_soil.yaml; Native identity and source attestation | supports | The plots occupy a conventionally managed arable field sown with a grass–legume ley before experimental traffic. The published time series covers ley and bare plots. |
| E2 | https://doi.org/10.1002/saj2.20240; Keller et al. (2021), sections 2.1, 3 and 4.1 and Figures 3–5. | supports | The Reckenholz experiment compared compacted and untrafficked plots in three replicated blocks in a formerly ploughed arable field. The study followed the soil under ley and bare management for two years. |

## Limits And Additional Notes

- These observations come from one Swiss arable field on a gleyic Cambisol.
- Two years of follow-up do not establish the time required for complete recovery. Different physical soil properties recovered at different rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T014636Z-reckenholz-agricultural-soil-compaction
kind: record
repository: CultureBotAI/HabitatMech
title: Agricultural soil bulk density and porosity after wheel compaction
started_at: '2026-12-16T01:44:37.387875Z'
finished_at: '2026-12-16T01:46:36.696723Z'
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
summary: Wheel compaction raised bulk density at both 0.1 and 0.3 m depth and reduced
  total pore space. The total porosity decrease was about 15%, with little subsequent
  change during the two-year observation period.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: 32d295be0c237d74c2dfb26711ea83769ab634a19ea7e1b6b8dd7ebc49ad223d
    role: target
  - path: reviews/structured/20261212T091050Z-agricultural-soil-applied-assessment/review.yaml
    sha256: c39a8b6602815ca1e0ab9f4f82d2a673e5b4b3cfa8461a39ccbc242f736aa29b
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: The Reckenholz Soil Structure Observatory near Zürich, Switzerland,
    in the two years following the March 2014 soil compaction event.
  selection: The plots occupy a conventionally managed arable field sown with a grass–legume
    ley before experimental traffic. The published time series covers ley and bare
    plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_soil.yaml
  locator: Native identity and source attestation
  summary: The plots occupy a conventionally managed arable field sown with a grass–legume
    ley before experimental traffic. The published time series covers ley and bare
    plots.
  snapshot_sha256: 32d295be0c237d74c2dfb26711ea83769ab634a19ea7e1b6b8dd7ebc49ad223d
  accessed_at: '2026-12-16T01:46:36.696723Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/saj2.20240
  locator: Keller et al. (2021), sections 2.1, 3 and 4.1 and Figures 3–5.
  summary: The Reckenholz experiment compared compacted and untrafficked plots in
    three replicated blocks in a formerly ploughed arable field. The study followed
    the soil under ley and bare management for two years.
  snapshot_sha256: 9cc68f8170ef70119a10166cfe3b871a2c936cc3831c32ddb107798b688cc772
  accessed_at: '2026-12-16T01:46:36.696723Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/reckenholz-agricultural-soil-compaction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/reckenholz-agricultural-soil-compaction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/reckenholz-agricultural-soil-compaction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Field compaction effects on agricultural soil density and pore volume
  outcome: supported
  summary: The study reports significant increases in bulk density and decreases in
    total porosity at both measured depths. Figure 3 distinguishes compacted and control
    plots under each vegetation treatment.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: reckenholz-agricultural-soil-compaction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field compaction effects on agricultural soil density and pore volume has
    direct field evidence
  description: The study reports significant increases in bulk density and decreases
    in total porosity at both measured depths. Figure 3 distinguishes compacted and
    control plots under each vegetation treatment.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured bulk density and total porosity responses to wheel
    compaction in agricultural soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both measurement depths and the compacted versus noncompacted comparison.
  - Use the reported relative reduction in porosity and limit follow-up to the observed
    two years.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- These observations come from one Swiss arable field on a gleyic Cambisol.
- Two years of follow-up do not establish the time required for complete recovery.
  Different physical soil properties recovered at different rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T091050Z-agricultural-soil-applied-assessment
  relationship: The prior review documents the source identity and its existing qualifications.
```
