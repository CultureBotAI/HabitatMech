# Microbial lipid concentrations in the Buor Khaya permafrost profile

- Review: 20261219T050731Z-buor-khaya-permafrost-sediment-microbial-lipid-profiles
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T05:05:51.889037Z
- Finished UTC: 2026-12-19T05:07:31.304979Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Membrane phospholipid and fatty acid concentrations varied across sampled frozen sediment depths. The higher fatty acid concentration in the active layer is recorded separately.

## Scope And Provenance

Frozen sediment intervals of the BK-8 Buor Khaya core and an explicitly separate active-layer comparison.

Selection: The record denotes material that remains frozen for at least two consecutive years. The study distinguished the permanently frozen material and a surficial seasonally thawed sample from one permafrost profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000134 | data/habitats/terrestrial/permafrost.yaml | generated | permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000134 | The native validation passed. |
| overlay | passed | True | ENVO:00000134 | The native validation passed. |
| strict | passed | True | ENVO:00000134 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial lipid concentrations in the Buor Khaya permafrost profile

evidence: supported. Targets: ENVO:00000134.

Stapel and colleagues studied one 18.9 m terrestrial core on the Buor Khaya Peninsula. The reported profile distinguishes the seasonally thawed surface horizon from the underlying permafrost. The sediment sampling excludes the interior of an ice wedge between about 3.2 and 8.7 m. Observations from different depths are subsamples of one core. The 19 sediment samples below the active-layer sample span 0.70–18.10 m. Identified phospholipids ranged from 0.67 to 4.99 µg/g dry sediment. The maximum among these samples was at 11.20 m. Phospholipid fatty acids ranged from 2.74 to 12.10 µg/g in the 19 deeper samples. Concentrations varied within the profile, including 11.98 µg/g at 11.20 m and 7.05 µg/g at 18.10 m. The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty acids. It is the surface comparator and is excluded from the reported permafrost range.

## Findings

### F1: The permafrost record lacks a field lipid profile for its frozen sediment

minor / open / confirmed; issue key: buor-khaya-permafrost-sediment-microbial-lipid-profiles.

Stapel and colleagues studied one 18.9 m terrestrial core on the Buor Khaya Peninsula. The reported profile distinguishes the seasonally thawed surface horizon from the underlying permafrost. The sediment sampling excludes the interior of an ice wedge between about 3.2 and 8.7 m. Observations from different depths are subsamples of one core. The 19 sediment samples below the active-layer sample span 0.70–18.10 m. Identified phospholipids ranged from 0.67 to 4.99 µg/g dry sediment. The maximum among these samples was at 11.20 m. Phospholipid fatty acids ranged from 2.74 to 12.10 µg/g in the 19 deeper samples. Concentrations varied within the profile, including 11.98 µg/g at 11.20 m and 7.05 µg/g at 18.10 m. The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty acids. It is the surface comparator and is excluded from the reported permafrost range.

## Recommended Actions And Acceptance Checks

### ACT1

Add depth-specific field lipid concentrations with the two sampling intervals and the active-layer comparator.

- Recompute the concentration ranges from the 19 deeper rows.
- Verify the exclusion of the active-layer row and the gap across the ice wedge.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost.yaml; Native identity and source attestation | supports | The record denotes material that remains frozen for at least two consecutive years. The study distinguished the permanently frozen material and a surficial seasonally thawed sample from one permafrost profile. |
| E2 | https://doi.org/10.1002/2016JG003483; Sampling and sediment stratigraphy, Figures 2 and 5. | supports | Stapel and colleagues studied one 18.9 m terrestrial core on the Buor Khaya Peninsula. The reported profile distinguishes the seasonally thawed surface horizon from the underlying permafrost. |
| E3 | https://doi.org/10.1002/2016JG003483; Sampling and sediment stratigraphy, interval II. | supports | The sediment sampling excludes the interior of an ice wedge between about 3.2 and 8.7 m. Observations from different depths are subsamples of one core. |
| E4 | https://doi.org/10.1594/PANGAEA.867979; Geochemistry of sediment core BK-8, depth and PL/sed dm columns. | supports | The 19 sediment samples below the active-layer sample span 0.70–18.10 m. Identified phospholipids ranged from 0.67 to 4.99 µg/g dry sediment. The maximum among these samples was at 11.20 m. |
| E5 | https://doi.org/10.1594/PANGAEA.867979; BK-8 table, depth and PLFA columns. | supports | Phospholipid fatty acids ranged from 2.74 to 12.10 µg/g in the 19 deeper samples. Concentrations varied within the profile, including 11.98 µg/g at 11.20 m and 7.05 µg/g at 18.10 m. |
| E6 | https://doi.org/10.1594/PANGAEA.867979; BK-8 table, sample G013527 and PLFA column. | supports | The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty acids. It is the surface comparator and is excluded from the reported permafrost range. |

## Limits And Additional Notes

- Membrane lipids are biomarkers. Concentrations do not establish a cell count, in situ metabolic rate, or the age of living organisms.
- The profile represents one core. Ice-wedge material did not supply sediment observations between the two sampled sections.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050731Z-buor-khaya-permafrost-sediment-microbial-lipid-profiles
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial lipid concentrations in the Buor Khaya permafrost profile
started_at: '2026-12-19T05:05:51.889037Z'
finished_at: '2026-12-19T05:07:31.304979Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the source paper, the tabulated sample identifiers,
    both lipid columns and the frozen versus active-layer boundary.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Membrane phospholipid and fatty acid concentrations varied across sampled
  frozen sediment depths. The higher fatty acid concentration in the active layer
  is recorded separately.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost.yaml
    sha256: 978f131324e43435fe964b83591e1ab4e8315462d250ef40250de373fede392d
    role: target
  - path: reviews/structured/20261210T112838Z-permafrost-causal-audit/review.yaml
    sha256: d2ba6c77f74c4536066951aadbb447ab3194dee8486a48808594cfdc6a8fb81d
    role: context
targets:
- target_id: ENVO:00000134
  label: permafrost
  path: data/habitats/terrestrial/permafrost.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative study graph
scope:
  description: Frozen sediment intervals of the BK-8 Buor Khaya core and an explicitly
    separate active-layer comparison.
  selection: The record denotes material that remains frozen for at least two consecutive
    years. The study distinguished the permanently frozen material and a surficial
    seasonally thawed sample from one permafrost profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000134
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost.yaml
  locator: Native identity and source attestation
  summary: The record denotes material that remains frozen for at least two consecutive
    years. The study distinguished the permanently frozen material and a surficial
    seasonally thawed sample from one permafrost profile.
  snapshot_sha256: 978f131324e43435fe964b83591e1ab4e8315462d250ef40250de373fede392d
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/2016JG003483
  locator: Sampling and sediment stratigraphy, Figures 2 and 5.
  summary: Stapel and colleagues studied one 18.9 m terrestrial core on the Buor Khaya
    Peninsula. The reported profile distinguishes the seasonally thawed surface horizon
    from the underlying permafrost.
  snapshot_sha256: 0ddd722cf54262d69cb90e865f40dc8861a13f0008a75937714bd2e962d91993
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/2016JG003483
  locator: Sampling and sediment stratigraphy, interval II.
  summary: The sediment sampling excludes the interior of an ice wedge between about
    3.2 and 8.7 m. Observations from different depths are subsamples of one core.
  snapshot_sha256: 0ddd722cf54262d69cb90e865f40dc8861a13f0008a75937714bd2e962d91993
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.867979
  locator: Geochemistry of sediment core BK-8, depth and PL/sed dm columns.
  summary: The 19 sediment samples below the active-layer sample span 0.70–18.10 m.
    Identified phospholipids ranged from 0.67 to 4.99 µg/g dry sediment. The maximum
    among these samples was at 11.20 m.
  snapshot_sha256: b7a6a0d60f8139aa80dd80d385f157274b673e5a437760b0aeeae01b8111f699
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.867979
  locator: BK-8 table, depth and PLFA columns.
  summary: Phospholipid fatty acids ranged from 2.74 to 12.10 µg/g in the 19 deeper
    samples. Concentrations varied within the profile, including 11.98 µg/g at 11.20
    m and 7.05 µg/g at 18.10 m.
  snapshot_sha256: b7a6a0d60f8139aa80dd80d385f157274b673e5a437760b0aeeae01b8111f699
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.867979
  locator: BK-8 table, sample G013527 and PLFA column.
  summary: The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty
    acids. It is the surface comparator and is excluded from the reported permafrost
    range.
  snapshot_sha256: b7a6a0d60f8139aa80dd80d385f157274b673e5a437760b0aeeae01b8111f699
  accessed_at: '2026-12-19T05:07:31.304979Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000134
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/buor-khaya-permafrost-sediment-microbial-lipid-profiles/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000134
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/buor-khaya-permafrost-sediment-microbial-lipid-profiles/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/buor-khaya-permafrost-sediment-microbial-lipid-profiles/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000134
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial lipid concentrations in the Buor Khaya permafrost profile
  outcome: supported
  summary: Stapel and colleagues studied one 18.9 m terrestrial core on the Buor Khaya
    Peninsula. The reported profile distinguishes the seasonally thawed surface horizon
    from the underlying permafrost. The sediment sampling excludes the interior of
    an ice wedge between about 3.2 and 8.7 m. Observations from different depths are
    subsamples of one core. The 19 sediment samples below the active-layer sample
    span 0.70–18.10 m. Identified phospholipids ranged from 0.67 to 4.99 µg/g dry
    sediment. The maximum among these samples was at 11.20 m. Phospholipid fatty acids
    ranged from 2.74 to 12.10 µg/g in the 19 deeper samples. Concentrations varied
    within the profile, including 11.98 µg/g at 11.20 m and 7.05 µg/g at 18.10 m.
    The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty acids.
    It is the surface comparator and is excluded from the reported permafrost range.
  target_ids:
  - ENVO:00000134
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: buor-khaya-permafrost-sediment-microbial-lipid-profiles
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The permafrost record lacks a field lipid profile for its frozen sediment
  description: Stapel and colleagues studied one 18.9 m terrestrial core on the Buor
    Khaya Peninsula. The reported profile distinguishes the seasonally thawed surface
    horizon from the underlying permafrost. The sediment sampling excludes the interior
    of an ice wedge between about 3.2 and 8.7 m. Observations from different depths
    are subsamples of one core. The 19 sediment samples below the active-layer sample
    span 0.70–18.10 m. Identified phospholipids ranged from 0.67 to 4.99 µg/g dry
    sediment. The maximum among these samples was at 11.20 m. Phospholipid fatty acids
    ranged from 2.74 to 12.10 µg/g in the 19 deeper samples. Concentrations varied
    within the profile, including 11.98 µg/g at 11.20 m and 7.05 µg/g at 18.10 m.
    The 0.29 m active-layer sample contained 96.76 µg/g of phospholipid fatty acids.
    It is the surface comparator and is excluded from the reported permafrost range.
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
  - ENVO:00000134
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add depth-specific field lipid concentrations with the two sampling
    intervals and the active-layer comparator.
  finding_ids:
  - F1
  acceptance_checks:
  - Recompute the concentration ranges from the 19 deeper rows.
  - Verify the exclusion of the active-layer row and the gap across the ice wedge.
  target_ids:
  - ENVO:00000134
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative study graph
limitations:
- Membrane lipids are biomarkers. Concentrations do not establish a cell count, in
  situ metabolic rate, or the age of living organisms.
- The profile represents one core. Ice-wedge material did not supply sediment observations
  between the two sampled sections.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T112838Z-permafrost-causal-audit
  relationship: The previous native review covers incubation evidence. This field
    core adds a sediment lipid profile and preserves both prior graphs.
```
