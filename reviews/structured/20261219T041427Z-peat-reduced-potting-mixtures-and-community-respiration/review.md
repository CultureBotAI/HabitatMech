# Respiration of a horticultural potting mixture and its peat and coir constituents

- Review: 20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:12:29.470543Z
- Finished UTC: 2026-12-19T04:14:27.842522Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The peat and coir potting mixture released more carbon dioxide per unit mass than either peat and less than coconut fibre alone. The measured mixture rate was 45.86 mg CO₂-C per kilogram per day.

## Scope And Provenance

Laboratory comparison of fresh potting materials and the peat and coir growing mixture GB in Grunert et al.

Selection: The native material is a mixture used to grow plants, attested in a GOLD potting-soil path. Grunert and colleagues measured a horticultural mixture made from two peats and coconut fibre, alongside its separate constituents. The laboratory samples are independent of the native source assertion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a6e79401082ffa4936115b55c7bc6b2465d0148e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000133 | data/habitats/terrestrial/agricultural_potting_mixture.yaml | generated | agricultural potting mixture |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:03000133 | The native validation passed. |
| overlay | passed | True | ENVO:03000133 | The native validation passed. |
| strict | passed | True | ENVO:03000133 | The native validation passed. |

## Scientific And Domain Assessments

### Respiration of a horticultural potting mixture and its peat and coir constituents

evidence: supported. Targets: ENVO:03000133.

The investigators tested a horticultural potting material made from sod peat, Irish peat and coconut fibre, alongside the constituents of the mixture. The mixture was defined by volume. The reported respiration rate uses the mass of material as its denominator. The mixture released 45.86 ± 5.58 mg CO₂-C per kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution. The blend is group c in the table. The individual sod peat and Irish peat means were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both were below the mixture mean of 45.86. Their letter groups b and a differ from mixture group c (P ≤ 0.05). Coconut fibre alone had a mean respiration rate of 82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c for the mixed substrate (P ≤ 0.05).

## Findings

### F1: The agricultural_potting_mixture record lacks a microbial measurement from this field comparison

minor / open / confirmed; issue key: peat-reduced-potting-mixtures-and-community-respiration.

The investigators tested a horticultural potting material made from sod peat, Irish peat and coconut fibre, alongside the constituents of the mixture. The mixture was defined by volume. The reported respiration rate uses the mass of material as its denominator. The mixture released 45.86 ± 5.58 mg CO₂-C per kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution. The blend is group c in the table. The individual sod peat and Irish peat means were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both were below the mixture mean of 45.86. Their letter groups b and a differ from mixture group c (P ≤ 0.05). Coconut fibre alone had a mean respiration rate of 82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c for the mixed substrate (P ≤ 0.05).

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured field comparison from Grunert et al. and preserve its sample-level limits.

- Verify the measurement units, sample or site pairing and evidence on each new edge.
- Preserve the original curation history and previous graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_potting_mixture.yaml; Native identity and source attestation | supports | The native material is a mixture used to grow plants, attested in a GOLD potting-soil path. Grunert and colleagues measured a horticultural mixture made from two peats and coconut fibre, alongside its separate constituents. The laboratory samples are independent of the native source assertion. |
| E2 | https://doi.org/10.1111/1751-7915.12354; Materials and Methods and Table 1, mixture GB. | supports | The investigators tested a horticultural potting material made from sod peat, Irish peat and coconut fibre, alongside the constituents of the mixture. The mixture was defined by volume. The reported respiration rate uses the mass of material as its denominator. |
| E3 | https://doi.org/10.1111/1751-7915.12354; Table 1, Mixture GB row. | supports | The mixture released 45.86 ± 5.58 mg CO₂-C per kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution. The blend is group c in the table. |
| E4 | https://doi.org/10.1111/1751-7915.12354; Table 1, sod peat, Irish peat and mixture rows. | supports | The individual sod peat and Irish peat means were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both were below the mixture mean of 45.86. Their letter groups b and a differ from mixture group c (P ≤ 0.05). |
| E5 | https://doi.org/10.1111/1751-7915.12354; Table 1, coconut fibre and mixture rows. | supports | Coconut fibre alone had a mean respiration rate of 82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c for the mixed substrate (P ≤ 0.05). |

## Limits And Additional Notes

- The study measured carbon dioxide evolution from the whole material. These measurements do not identify the organisms or carbon substrate responsible.
- The mixture proportions are expressed by volume and rates are expressed per unit mass. A volume-weighted average of the ingredient rates is not a mass-balanced prediction.
- The reported calculated reference of 29.4 differs from the 33.0 obtained by directly volume-weighting the rounded Table 1 constituent rates. The graph compares the measured materials only.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration of a horticultural potting mixture and its peat and coir constituents
started_at: '2026-12-19T04:12:29.470543Z'
finished_at: '2026-12-19T04:14:27.842522Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Verified the measured material, the original Results and sampling
    design, the existing source attestations and all prior graphs. Checked group letters,
    units and the mass denominator in Table 1, and recalculated the simple volume-weighted
    reference before restricting the graph to directly observed rates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The peat and coir potting mixture released more carbon dioxide per unit mass
  than either peat and less than coconut fibre alone. The measured mixture rate was
  45.86 mg CO₂-C per kilogram per day.
source:
  git_revision: a6e79401082ffa4936115b55c7bc6b2465d0148e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: 0ffdad56c2e00ea3c3a3392c4a5fab69be6bf92ef197e2beb83dc40b5e4cea1c
    role: target
  - path: reviews/structured/20261216T092710Z-pine-bark-coir-potting-mixture/review.yaml
    sha256: f6530693617f0db17530f3c8506fcc10dd45ccc0a1577f6ddd9a1aa433009d6f
    role: context
targets:
- target_id: ENVO:03000133
  label: agricultural potting mixture
  path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
scope:
  description: Laboratory comparison of fresh potting materials and the peat and coir
    growing mixture GB in Grunert et al.
  selection: The native material is a mixture used to grow plants, attested in a GOLD
    potting-soil path. Grunert and colleagues measured a horticultural mixture made
    from two peats and coconut fibre, alongside its separate constituents. The laboratory
    samples are independent of the native source assertion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000133
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_potting_mixture.yaml
  locator: Native identity and source attestation
  summary: The native material is a mixture used to grow plants, attested in a GOLD
    potting-soil path. Grunert and colleagues measured a horticultural mixture made
    from two peats and coconut fibre, alongside its separate constituents. The laboratory
    samples are independent of the native source assertion.
  snapshot_sha256: 0ffdad56c2e00ea3c3a3392c4a5fab69be6bf92ef197e2beb83dc40b5e4cea1c
  accessed_at: '2026-12-19T04:14:27.842522Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1751-7915.12354
  locator: Materials and Methods and Table 1, mixture GB.
  summary: The investigators tested a horticultural potting material made from sod
    peat, Irish peat and coconut fibre, alongside the constituents of the mixture.
    The mixture was defined by volume. The reported respiration rate uses the mass
    of material as its denominator.
  snapshot_sha256: 402367645d5da6771aded1ec653e0ce66c50c2392e055f3257bed6913c4c4f2e
  accessed_at: '2026-12-19T04:14:27.842522Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/1751-7915.12354
  locator: Table 1, Mixture GB row.
  summary: The mixture released 45.86 ± 5.58 mg CO₂-C per kg per day (mean ± SD).
    The authors derived the endpoint from carbon dioxide evolution. The blend is group
    c in the table.
  snapshot_sha256: 402367645d5da6771aded1ec653e0ce66c50c2392e055f3257bed6913c4c4f2e
  accessed_at: '2026-12-19T04:14:27.842522Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/1751-7915.12354
  locator: Table 1, sod peat, Irish peat and mixture rows.
  summary: The individual sod peat and Irish peat means were 25.18 ± 1.46 and 16.05
    ± 3.13 mg CO₂-C per kg per day, respectively. Both were below the mixture mean
    of 45.86. Their letter groups b and a differ from mixture group c (P ≤ 0.05).
  snapshot_sha256: 402367645d5da6771aded1ec653e0ce66c50c2392e055f3257bed6913c4c4f2e
  accessed_at: '2026-12-19T04:14:27.842522Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/1751-7915.12354
  locator: Table 1, coconut fibre and mixture rows.
  summary: Coconut fibre alone had a mean respiration rate of 82.55 ± 3.96 mg CO₂-C
    per kg per day. Its letter group d differs from group c for the mixed substrate
    (P ≤ 0.05).
  snapshot_sha256: 402367645d5da6771aded1ec653e0ce66c50c2392e055f3257bed6913c4c4f2e
  accessed_at: '2026-12-19T04:14:27.842522Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_potting_mixture.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/peat-reduced-potting-mixtures-and-community-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/peat-reduced-potting-mixtures-and-community-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-mine-spoil-community-assay/.temp/peat-reduced-potting-mixtures-and-community-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Respiration of a horticultural potting mixture and its peat and coir constituents
  outcome: supported
  summary: The investigators tested a horticultural potting material made from sod
    peat, Irish peat and coconut fibre, alongside the constituents of the mixture.
    The mixture was defined by volume. The reported respiration rate uses the mass
    of material as its denominator. The mixture released 45.86 ± 5.58 mg CO₂-C per
    kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution.
    The blend is group c in the table. The individual sod peat and Irish peat means
    were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both
    were below the mixture mean of 45.86. Their letter groups b and a differ from
    mixture group c (P ≤ 0.05). Coconut fibre alone had a mean respiration rate of
    82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c
    for the mixed substrate (P ≤ 0.05).
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: peat-reduced-potting-mixtures-and-community-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The agricultural_potting_mixture record lacks a microbial measurement from
    this field comparison
  description: The investigators tested a horticultural potting material made from
    sod peat, Irish peat and coconut fibre, alongside the constituents of the mixture.
    The mixture was defined by volume. The reported respiration rate uses the mass
    of material as its denominator. The mixture released 45.86 ± 5.58 mg CO₂-C per
    kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution.
    The blend is group c in the table. The individual sod peat and Irish peat means
    were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both
    were below the mixture mean of 45.86. Their letter groups b and a differ from
    mixture group c (P ≤ 0.05). Coconut fibre alone had a mean respiration rate of
    82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c
    for the mixed substrate (P ≤ 0.05).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured field comparison from Grunert et al. and preserve
    its sample-level limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the measurement units, sample or site pairing and evidence on each new
    edge.
  - Preserve the original curation history and previous graphs.
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
limitations:
- The study measured carbon dioxide evolution from the whole material. These measurements
  do not identify the organisms or carbon substrate responsible.
- The mixture proportions are expressed by volume and rates are expressed per unit
  mass. A volume-weighted average of the ingredient rates is not a mass-balanced prediction.
- The reported calculated reference of 29.4 differs from the 33.0 obtained by directly
  volume-weighting the rounded Table 1 constituent rates. The graph compares the measured
  materials only.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T092710Z-pine-bark-coir-potting-mixture
  relationship: The preceding pine-bark study measures pore space and water retention.
    This study measures respiratory carbon release in a different horticultural mixture.
```
