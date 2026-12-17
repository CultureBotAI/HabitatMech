# Organic carbon recovery in agricultural soils reconstructed after lignite mining at Inden

- Review: 20261217T033841Z-inden-reclaimed-mine-soil-mineral-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:36:11.098850Z
- Finished UTC: 2026-12-17T03:38:41.955134Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In the Inden reclamation sequence, total and occluded organic carbon stocks were higher in a six-year field than in newly reconstructed soil. Mineral-associated carbon in a 56-year field remained below the unmined reference.

## Scope And Provenance

The upper 30 cm of reconstructed agricultural soil on a former surface lignite mine near Inden.

Selection: The loess soils were reconstructed, planted and returned to agriculture following surface mining.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 047f09dc1c167ad4162382f249e6464016fb19df.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.18caa9152c | data/habitats/terrestrial/reclaimed.yaml | generated | reclaimed surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.18caa9152c | The native validation passed. |

## Scientific And Domain Assessments

### Observed organic carbon stocks in fields of different reclamation ages

evidence: supported. Targets: habitatmech:GOLD.18caa9152c.

Leal and colleagues compared eight fields reclaimed for 0–56 years after open-cast lignite mining near Inden, Germany, with a separate unmined reference. The fields represented different periods since reclamation. In the upper 30 cm, total organic carbon stocks were 13.2 Mg C/ha in the newly reconstructed field and 31.0 Mg C/ha at six years. Management and time since reclamation varied together. In the same layer, the organic carbon stock in the occluded light fraction was 2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years. After 56 years the plough layer contained 27.1 Mg/ha of mineral-associated organic carbon, compared with 37.7 Mg/ha in the unmined reference field. The authors reported a significant 28% difference.

## Findings

### F1: Total and occluded carbon were higher at six years, while mineral-associated carbon remained below the reference at 56 years

minor / open / confirmed; issue key: inden-reclaimed-mine-soil-mineral-carbon.

Leal and colleagues compared eight fields reclaimed for 0–56 years after open-cast lignite mining near Inden, Germany, with a separate unmined reference. The fields represented different periods since reclamation. In the upper 30 cm, total organic carbon stocks were 13.2 Mg C/ha in the newly reconstructed field and 31.0 Mg C/ha at six years. Management and time since reclamation varied together. In the same layer, the organic carbon stock in the occluded light fraction was 2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years. After 56 years the plough layer contained 27.1 Mg/ha of mineral-associated organic carbon, compared with 37.7 Mg/ha in the unmined reference field. The authors reported a significant 28% difference.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed plough-layer carbon stocks and their distinct reference comparisons.

- Identify the 0–30 cm layer and stock units.
- Distinguish the unmined reference from the field at zero years.
- Limit the results to sampled field ages.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/reclaimed.yaml; Native identity and source attestation | supports | The loess soils were reconstructed, planted and returned to agriculture following surface mining. |
| E2 | https://doi.org/10.1016/j.scitotenv.2025.179445; Methods 2.1–2.2 and Figure 1. | supports | Leal and colleagues compared eight fields reclaimed for 0–56 years after open-cast lignite mining near Inden, Germany, with a separate unmined reference. The fields represented different periods since reclamation. |
| E3 | https://doi.org/10.1016/j.scitotenv.2025.179445; Results 3.1, Figure 2a. | supports | In the upper 30 cm, total organic carbon stocks were 13.2 Mg C/ha in the newly reconstructed field and 31.0 Mg C/ha at six years. Management and time since reclamation varied together. |
| E4 | https://doi.org/10.1016/j.scitotenv.2025.179445; Results 3.1, Figure 2e. | supports | In the same layer, the organic carbon stock in the occluded light fraction was 2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years. |
| E5 | https://doi.org/10.1016/j.scitotenv.2025.179445; Results 3.1, Figure 2g. | supports | After 56 years the plough layer contained 27.1 Mg/ha of mineral-associated organic carbon, compared with 37.7 Mg/ha in the unmined reference field. The authors reported a significant 28% difference. |

## Limits And Additional Notes

- The measurements compare fields of different ages with different management histories.
- The 129-year model extrapolation does not describe a sampled field.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T033841Z-inden-reclaimed-mine-soil-mineral-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Organic carbon recovery in agricultural soils reconstructed after lignite mining
  at Inden
started_at: '2026-12-17T03:36:11.098850Z'
finished_at: '2026-12-17T03:38:41.955134Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the eight field ages and reference in Figure 1 with
    the reported stocks for total, occluded-light and mineral-associated carbon in
    section 3.1 and Figure 2. Checked that the reported 129-year recovery time extends
    beyond the sampled records.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In the Inden reclamation sequence, total and occluded organic carbon stocks
  were higher in a six-year field than in newly reconstructed soil. Mineral-associated
  carbon in a 56-year field remained below the unmined reference.
source:
  git_revision: 047f09dc1c167ad4162382f249e6464016fb19df
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/reclaimed.yaml
    sha256: 186b79643711ca2c819ae4a39ae55d4ddeee0299870f11f3d968b9a8f29fd23e
    role: target
  - path: reviews/structured/20261216T011359Z-oak-hill-reclaimed-soil-tillage/review.yaml
    sha256: d8268563f58ae9f43f74b2eafaa876f33163a00752f171cec35a200f770c4cf8
    role: context
targets:
- target_id: habitatmech:GOLD.18caa9152c
  label: reclaimed surface mine soil
  path: data/habitats/terrestrial/reclaimed.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
scope:
  description: The upper 30 cm of reconstructed agricultural soil on a former surface
    lignite mine near Inden.
  selection: The loess soils were reconstructed, planted and returned to agriculture
    following surface mining.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.18caa9152c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/reclaimed.yaml
  locator: Native identity and source attestation
  summary: The loess soils were reconstructed, planted and returned to agriculture
    following surface mining.
  snapshot_sha256: 186b79643711ca2c819ae4a39ae55d4ddeee0299870f11f3d968b9a8f29fd23e
  accessed_at: '2026-12-17T03:38:41.955134Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2025.179445
  locator: Methods 2.1–2.2 and Figure 1.
  summary: Leal and colleagues compared eight fields reclaimed for 0–56 years after
    open-cast lignite mining near Inden, Germany, with a separate unmined reference.
    The fields represented different periods since reclamation.
  snapshot_sha256: 070a30fbd3d6a11d2c09b6b23f580639afd8262fdb22f2b8e5e923ed7eaf2d2c
  accessed_at: '2026-12-17T03:38:41.955134Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2025.179445
  locator: Results 3.1, Figure 2a.
  summary: In the upper 30 cm, total organic carbon stocks were 13.2 Mg C/ha in the
    newly reconstructed field and 31.0 Mg C/ha at six years. Management and time since
    reclamation varied together.
  snapshot_sha256: 070a30fbd3d6a11d2c09b6b23f580639afd8262fdb22f2b8e5e923ed7eaf2d2c
  accessed_at: '2026-12-17T03:38:41.955134Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2025.179445
  locator: Results 3.1, Figure 2e.
  summary: In the same layer, the organic carbon stock in the occluded light fraction
    was 2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years.
  snapshot_sha256: 070a30fbd3d6a11d2c09b6b23f580639afd8262fdb22f2b8e5e923ed7eaf2d2c
  accessed_at: '2026-12-17T03:38:41.955134Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.scitotenv.2025.179445
  locator: Results 3.1, Figure 2g.
  summary: After 56 years the plough layer contained 27.1 Mg/ha of mineral-associated
    organic carbon, compared with 37.7 Mg/ha in the unmined reference field. The authors
    reported a significant 28% difference.
  snapshot_sha256: 070a30fbd3d6a11d2c09b6b23f580639afd8262fdb22f2b8e5e923ed7eaf2d2c
  accessed_at: '2026-12-17T03:38:41.955134Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/reclaimed.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/inden-reclaimed-mine-soil-mineral-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/inden-reclaimed-mine-soil-mineral-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/inden-reclaimed-mine-soil-mineral-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.18caa9152c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed organic carbon stocks in fields of different reclamation ages
  outcome: supported
  summary: Leal and colleagues compared eight fields reclaimed for 0–56 years after
    open-cast lignite mining near Inden, Germany, with a separate unmined reference.
    The fields represented different periods since reclamation. In the upper 30 cm,
    total organic carbon stocks were 13.2 Mg C/ha in the newly reconstructed field
    and 31.0 Mg C/ha at six years. Management and time since reclamation varied together.
    In the same layer, the organic carbon stock in the occluded light fraction was
    2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years. After 56 years the plough
    layer contained 27.1 Mg/ha of mineral-associated organic carbon, compared with
    37.7 Mg/ha in the unmined reference field. The authors reported a significant
    28% difference.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: inden-reclaimed-mine-soil-mineral-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Total and occluded carbon were higher at six years, while mineral-associated
    carbon remained below the reference at 56 years
  description: Leal and colleagues compared eight fields reclaimed for 0–56 years
    after open-cast lignite mining near Inden, Germany, with a separate unmined reference.
    The fields represented different periods since reclamation. In the upper 30 cm,
    total organic carbon stocks were 13.2 Mg C/ha in the newly reconstructed field
    and 31.0 Mg C/ha at six years. Management and time since reclamation varied together.
    In the same layer, the organic carbon stock in the occluded light fraction was
    2.1 Mg C/ha at zero years and 8.9 Mg C/ha at six years. After 56 years the plough
    layer contained 27.1 Mg/ha of mineral-associated organic carbon, compared with
    37.7 Mg/ha in the unmined reference field. The authors reported a significant
    28% difference.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed plough-layer carbon stocks and their distinct reference
    comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the 0–30 cm layer and stock units.
  - Distinguish the unmined reference from the field at zero years.
  - Limit the results to sampled field ages.
  target_ids:
  - habitatmech:GOLD.18caa9152c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/reclaimed.yaml
    role: Authoritative study graph
limitations:
- The measurements compare fields of different ages with different management histories.
- The 129-year model extrapolation does not describe a sampled field.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T011359Z-oak-hill-reclaimed-soil-tillage
  relationship: The Oak Hill study examined tillage and ripping. The German field
    sequence measured carbon storage in physically separated soil fractions over decades
    of agricultural reclamation.
```
