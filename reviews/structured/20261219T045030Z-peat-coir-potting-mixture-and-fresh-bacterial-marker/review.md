# Respiration and total bacterial marker abundance in a fresh peat–coir potting mixture

- Review: 20261219T045030Z-peat-coir-potting-mixture-and-fresh-bacterial-marker
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:46:17.415199Z
- Finished UTC: 2026-12-19T04:50:30.790069Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The peat and coir potting mixture released more carbon dioxide per unit mass than either peat and less than coconut fibre alone. The measured mixture rate was 45.86 mg CO₂-C per kilogram per day. In a separate assay of the fresh mixture, bacterial 16S rRNA genes were detectable, with the mineral rock-wool comparison below the reporting limit. Whole-material carbon dioxide release includes possible nonmicrobial contributions.

## Scope And Provenance

GOLD 5778 is a single organism assertion for potting soil. The independent authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20% coconut fibre by volume. Rock wool was the mineral comparator. The published number is gene copies per gram of mixture, with no fresh-to-dry mass conversion specified. Triplicate assay samples do not establish independent commercial lots. The below-limit comparison cannot support a precise fold ratio. Carbon dioxide evolution and marker abundance were separate measurements.

Selection: GOLD 5778 is a single organism assertion for potting soil. The independent authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20% coconut fibre by volume. Rock wool was the mineral comparator.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5adbd50d1a8ac6eb9e8e5a0a0fddce7bb4835fc1.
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

### Respiration and total bacterial marker abundance in a fresh peat–coir potting mixture

evidence: supported. Targets: ENVO:03000133.

Grunert et al., Results accompanying Fig. 2. The fresh blend contained 1.5 × 10⁵ ± 2.3 × 10⁴ total bacterial 16S rRNA gene copies per gram of mixture. The mineral rock-wool reference was below 10³ copies per gram of growing medium. Fig. 2 identifies its error bars as SD of triplicate samples. The qPCR Methods describe triplicate measurements of diluted DNA and give no independent batch count for the fresh blend. These are marker copies per unit mass. The material contrast has no reported pairwise P value.

## Findings

### F1: The growing mixture has an unrepresented direct total bacterial marker measurement

minor / open / confirmed; issue key: peat-coir-potting-mixture-and-fresh-bacterial-marker.

The four previous edges summarize whole-material respiration. The same investigators also measured the fresh materials’ total bacterial marker before the nutrient comparisons.

## Recommended Actions And Acceptance Checks

### ACT1

Report the initial whole-bacterial marker measurement and its rock-wool reference alongside the existing respiration results. Clarify that whole-material respiration does not partition microbial, faunal or abiotic contributions.

- Preserve the four original edges and three sibling graphs.
- Keep the mass denominator, detection threshold and technical replication.
- Distinguish fresh total marker counts from later functional-gene proportions and from whole-material respiration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:03000133; Agricultural potting mixture and its four existing study graphs. | supports | GOLD 5778 is a single organism assertion for potting soil. The independent authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20% coconut fibre by volume. Rock wool was the mineral comparator. |
| E2 | DOI:10.1111/1751-7915.12354; Results accompanying Fig. 2, fresh materials, and quantitative PCR Methods. | supports | Grunert et al., Results accompanying Fig. 2. The fresh blend contained 1.5 × 10⁵ ± 2.3 × 10⁴ total bacterial 16S rRNA gene copies per gram of mixture. The mineral rock-wool reference was below 10³ copies per gram of growing medium. Fig. 2 identifies its error bars as SD of triplicate samples. The qPCR Methods describe triplicate measurements of diluted DNA and give no independent batch count for the fresh blend. These are marker copies per unit mass. The material contrast has no reported pairwise P value. |
| E3 | DOI:10.1111/1751-7915.12354; Full original Results on fresh blend and rock wool, Fig. 2 caption and respiration Discussion. | supports | The published number is gene copies per gram of mixture, with no fresh-to-dry mass conversion specified. Triplicate assay samples do not establish independent commercial lots. The below-limit comparison cannot support a precise fold ratio. Carbon dioxide evolution and marker abundance were separate measurements. |
| E4 | reviews/structured/20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration/review.yaml; Previous graph for the same peat and coir materials. | supports | The investigators tested a horticultural potting material made from sod peat, Irish peat and coconut fibre, alongside the constituents of the mixture. The mixture was defined by volume. The reported respiration rate uses the mass of material as its denominator. The mixture released 45.86 ± 5.58 mg CO₂-C per kg per day (mean ± SD). The authors derived the endpoint from carbon dioxide evolution. The blend is group c in the table. The individual sod peat and Irish peat means were 25.18 ± 1.46 and 16.05 ± 3.13 mg CO₂-C per kg per day, respectively. Both were below the mixture mean of 45.86. Their letter groups b and a differ from mixture group c (P ≤ 0.05). Coconut fibre alone had a mean respiration rate of 82.55 ± 3.96 mg CO₂-C per kg per day. Its letter group d differs from group c for the mixed substrate (P ≤ 0.05). |

## Limits And Additional Notes

- The published number is gene copies per gram of mixture, with no fresh-to-dry mass conversion specified. Triplicate assay samples do not establish independent commercial lots. The below-limit comparison cannot support a precise fold ratio. Carbon dioxide evolution and marker abundance were separate measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T045030Z-peat-coir-potting-mixture-and-fresh-bacterial-marker
kind: record
repository: CultureBotAI/HabitatMech
title: Respiration and total bacterial marker abundance in a fresh peat–coir potting
  mixture
started_at: '2026-12-19T04:46:17.415199Z'
finished_at: '2026-12-19T04:50:30.790069Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Re-read the original study in its published PDF and full XML.
    Checked the fresh total bacterial marker separately from the plotted 55-day marker
    comparisons and from Table 1 carbon dioxide.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The peat and coir potting mixture released more carbon dioxide per unit mass
  than either peat and less than coconut fibre alone. The measured mixture rate was
  45.86 mg CO₂-C per kilogram per day. In a separate assay of the fresh mixture, bacterial
  16S rRNA genes were detectable, with the mineral rock-wool comparison below the
  reporting limit. Whole-material carbon dioxide release includes possible nonmicrobial
  contributions.
source:
  git_revision: 5adbd50d1a8ac6eb9e8e5a0a0fddce7bb4835fc1
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_potting_mixture.yaml
    sha256: 4c03630a4074acc0d098679635d24dc3d92bdb7eb6c2cda55ac149e004b1f5e2
    role: target
  - path: reviews/structured/20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration/review.yaml
    sha256: a23774426a47be327ce03b77e585a57d53a3d41650cde04a13a21f0bb5061f67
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
  description: GOLD 5778 is a single organism assertion for potting soil. The independent
    authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20%
    coconut fibre by volume. Rock wool was the mineral comparator. The published number
    is gene copies per gram of mixture, with no fresh-to-dry mass conversion specified.
    Triplicate assay samples do not establish independent commercial lots. The below-limit
    comparison cannot support a precise fold ratio. Carbon dioxide evolution and marker
    abundance were separate measurements.
  selection: GOLD 5778 is a single organism assertion for potting soil. The independent
    authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20%
    coconut fibre by volume. Rock wool was the mineral comparator.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000133
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:03000133
  locator: Agricultural potting mixture and its four existing study graphs.
  summary: GOLD 5778 is a single organism assertion for potting soil. The independent
    authors’ fresh growing blend consisted of 40% sod peat, 40% Irish peat and 20%
    coconut fibre by volume. Rock wool was the mineral comparator.
  snapshot_sha256: 4c03630a4074acc0d098679635d24dc3d92bdb7eb6c2cda55ac149e004b1f5e2
  accessed_at: '2026-12-19T04:50:30.790069Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1111/1751-7915.12354
  locator: Results accompanying Fig. 2, fresh materials, and quantitative PCR Methods.
  summary: Grunert et al., Results accompanying Fig. 2. The fresh blend contained
    1.5 × 10⁵ ± 2.3 × 10⁴ total bacterial 16S rRNA gene copies per gram of mixture.
    The mineral rock-wool reference was below 10³ copies per gram of growing medium.
    Fig. 2 identifies its error bars as SD of triplicate samples. The qPCR Methods
    describe triplicate measurements of diluted DNA and give no independent batch
    count for the fresh blend. These are marker copies per unit mass. The material
    contrast has no reported pairwise P value.
  snapshot_sha256: 402367645d5da6771aded1ec653e0ce66c50c2392e055f3257bed6913c4c4f2e
  accessed_at: '2026-12-19T04:50:30.790069Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1111/1751-7915.12354
  locator: Full original Results on fresh blend and rock wool, Fig. 2 caption and
    respiration Discussion.
  summary: The published number is gene copies per gram of mixture, with no fresh-to-dry
    mass conversion specified. Triplicate assay samples do not establish independent
    commercial lots. The below-limit comparison cannot support a precise fold ratio.
    Carbon dioxide evolution and marker abundance were separate measurements.
  snapshot_sha256: d4e439f18c18a27a9c32e5407a6ff5b4d25a2583e919148575498baada559c6b
  accessed_at: '2026-12-19T04:50:30.790069Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration/review.yaml
  locator: Previous graph for the same peat and coir materials.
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
  snapshot_sha256: a23774426a47be327ce03b77e585a57d53a3d41650cde04a13a21f0bb5061f67
  accessed_at: '2026-12-19T04:50:30.790069Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/peat-coir-potting-mixture-and-fresh-bacterial-marker/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000133
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/peat-coir-potting-mixture-and-fresh-bacterial-marker/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/peat-coir-potting-mixture-and-fresh-bacterial-marker/projected.tsv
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
  topic: Respiration and total bacterial marker abundance in a fresh peat–coir potting
    mixture
  outcome: supported
  summary: Grunert et al., Results accompanying Fig. 2. The fresh blend contained
    1.5 × 10⁵ ± 2.3 × 10⁴ total bacterial 16S rRNA gene copies per gram of mixture.
    The mineral rock-wool reference was below 10³ copies per gram of growing medium.
    Fig. 2 identifies its error bars as SD of triplicate samples. The qPCR Methods
    describe triplicate measurements of diluted DNA and give no independent batch
    count for the fresh blend. These are marker copies per unit mass. The material
    contrast has no reported pairwise P value.
  target_ids:
  - ENVO:03000133
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: peat-coir-potting-mixture-and-fresh-bacterial-marker
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The growing mixture has an unrepresented direct total bacterial marker measurement
  description: The four previous edges summarize whole-material respiration. The same
    investigators also measured the fresh materials’ total bacterial marker before
    the nutrient comparisons.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Report the initial whole-bacterial marker measurement and its rock-wool
    reference alongside the existing respiration results. Clarify that whole-material
    respiration does not partition microbial, faunal or abiotic contributions.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four original edges and three sibling graphs.
  - Keep the mass denominator, detection threshold and technical replication.
  - Distinguish fresh total marker counts from later functional-gene proportions and
    from whole-material respiration.
  target_ids:
  - ENVO:03000133
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_potting_mixture.yaml
    role: Authoritative study graph
limitations:
- The published number is gene copies per gram of mixture, with no fresh-to-dry mass
  conversion specified. Triplicate assay samples do not establish independent commercial
  lots. The below-limit comparison cannot support a precise fold ratio. Carbon dioxide
  evolution and marker abundance were separate measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T041427Z-peat-reduced-potting-mixtures-and-community-respiration
  relationship: Revises the existing Grunert study with an additional endpoint from
    the same sampled material.
```
