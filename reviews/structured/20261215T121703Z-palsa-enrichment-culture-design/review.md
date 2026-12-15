# Study design of the palsa mineral-soil enrichment assay

- Review: 20261215T121703Z-palsa-enrichment-culture-design
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:15:58.982076Z
- Finished UTC: 2026-12-15T12:17:03.767100Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The study cultured soil inocula in enrichment plates. Both the record of this assay on the palsa mineral soil and the visible product in positive wells warrant the IN_VITRO design classification.

## Scope And Provenance

Two claim-level design annotations on the palsa mineral-soil iron-reduction enrichment assay.

Selection: Selected after independent checking of twelve environmental records at integrated revision e1dba346623b9f00f5c94d3be07ac713de4fed1b. The baseline contains the same target record and overlay bytes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7d0adee0ac393b4cdf45c4f0509ed0f8d039b95f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.d732aac660 | The baseline record passed strict validation. |
| current-overlay | passed | True | habitatmech:GOLD.d732aac660 | The baseline two-graph overlay parsed. |
| candidate-schema | passed | True | habitatmech:GOLD.d732aac660 | The candidate containing the two culture-design fields parsed. |
| projected-strict | passed | True | habitatmech:GOLD.d732aac660 | The native prospective record passed strict validation. Exactly one of 3,218 owner concepts changed in the native comparison. |

## Scientific And Domain Assessments

### Experimental material and measured endpoint

evidence: supported. Targets: habitatmech:GOLD.d732aac660.

The authors cultured material derived from soil in plates and scored the appearance of black reduced-iron material. The well counts supplied the estimate of culturable iron reducers.

### Design classification of both enrichment evidence items

evidence: concern. Targets: habitatmech:GOLD.d732aac660.

The primary methods specify a culture assay for both evidence items. The stored generic laboratory type loses that distinction.

## Findings

### F1: Two enrichment evidence items omit the specific culture design

minor / open / confirmed; issue key: palsa-enrichment-study-design-specificity.

The primary citation on the sample-to-assay link and the positive-well product link uses LABORATORY. Both items refer to the same microtiter-plate culture and qualify for IN_VITRO.

## Recommended Actions And Acceptance Checks

### A1

Set the evidence-source design to IN_VITRO on the two primary enrichment items.

- Verify both enrichment support classifications, the visual product description and the qualified product predicate against the checked prior input.
- Verify byte identity of the separate chemical extraction graph on both authoring and generated surfaces.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/mineral_soil_core.yaml; Palsa iron-reduction enrichment graph, evidence on its two edges | supports | The soil-to-enrichment and positive-well product assertions both cite the primary paper, both with LABORATORY and SUPPORT. |
| E2 | https://doi.org/10.1038/s41467-020-20102-6; Methods, MPN counts; Figure 2b | supports | The authors estimated culturable iron-reducing cells using serial dilutions in a microtiter-plate culture. Uninoculated controls retained the rusty color. The authors counted the wells that developed black reduced-iron material as positive and used them to estimate most-probable numbers. |
| E3 | docs/EVIDENCE_ASSESSMENT.md; Study and data-source values, LABORATORY and IN_VITRO | supports | The contract assigns culture experiments to IN_VITRO and calls for the most specific defensible category. |
| E4 | https://doi.org/10.1038/s41467-020-20102-6; Figure 2b, mineral horizon | context_only | The panel reports most-probable numbers of culturable iron reducers per gram. It does not identify a crystalline product phase or quantify an in situ activity rate. |
| E5 | reviews/structured/20261215T115035Z-palsa-mineral-visible-iron-product/review.yaml; 20261215T115035Z-palsa-mineral-visible-iron-product F1 | context_only | The prior review identified the observed mineral product and addressed its terminal node type and relation. The present finding addresses the design of the same culture assay. |

## Limits And Additional Notes

- Most-probable-number estimates describe organisms culturable under these assay conditions. The visual scoring supplied neither a mineral-phase identification nor a field reaction rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T121703Z-palsa-enrichment-culture-design
kind: record
repository: CultureBotAI/HabitatMech
title: Study design of the palsa mineral-soil enrichment assay
started_at: '2026-12-15T12:15:58.982076Z'
finished_at: '2026-12-15T12:17:03.767100Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the integrated assessment against the actual
    prior-source branch, re-read the original methods and inspected the prospective
    generated record.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 7d0adee0ac393b4cdf45c4f0509ed0f8d039b95f
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil_core.yaml
    sha256: 5afbd2168ce88a386a2872a8543679a52f54c185486d35db52c51c6d1c475e2d
    role: context
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: 0642694da9afab3b3347e919f04c0933524286ac0eb979315c2c348b56dbfbe2
    role: target
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261211T013649Z-palsa-mineral-soil-applied-iron-assays/review.yaml
    sha256: 929628b3743eddd3a47ab0805d89de22b96b35b406b54b7c9fc975ea91fa1339
    role: context
  - path: reviews/structured/20261215T115035Z-palsa-mineral-visible-iron-product/review.yaml
    sha256: 26d380f582b509f80c51ac290727848699007886e48a43cc31f8a549b24a9b98
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  label: palsa mineral soil core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative causal-graph overlay
summary: The study cultured soil inocula in enrichment plates. Both the record of
  this assay on the palsa mineral soil and the visible product in positive wells warrant
  the IN_VITRO design classification.
scope:
  description: Two claim-level design annotations on the palsa mineral-soil iron-reduction
    enrichment assay.
  selection: Selected after independent checking of twelve environmental records at
    integrated revision e1dba346623b9f00f5c94d3be07ac713de4fed1b. The baseline contains
    the same target record and overlay bytes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The baseline record passed strict validation.
- check_id: C2
  name: current-overlay
  command: just validate-causal curation/causal_graphs/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The baseline two-graph overlay parsed.
- check_id: C3
  name: candidate-schema
  command: just validate-causal .temp/palsa-design/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The candidate containing the two culture-design fields parsed.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/palsa-design/candidate-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native prospective record passed strict validation. Exactly one of
    3,218 owner concepts changed in the native comparison.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/mineral_soil_core.yaml
  locator: Palsa iron-reduction enrichment graph, evidence on its two edges
  summary: The soil-to-enrichment and positive-well product assertions both cite the
    primary paper, both with LABORATORY and SUPPORT.
  support: supports
  accessed_at: '2026-12-15T12:17:03.761506Z'
  snapshot_sha256: 5afbd2168ce88a386a2872a8543679a52f54c185486d35db52c51c6d1c475e2d
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Methods, MPN counts; Figure 2b
  summary: The authors estimated culturable iron-reducing cells using serial dilutions
    in a microtiter-plate culture. Uninoculated controls retained the rusty color.
    The authors counted the wells that developed black reduced-iron material as positive
    and used them to estimate most-probable numbers.
  support: supports
  accessed_at: '2026-12-15T12:17:03.762008Z'
  snapshot_sha256: c25af384eb25afaa733e7900600cf015c03cd676551eaefb3c86a64ad4c2ddee
- evidence_id: E3
  kind: authority
  reference: docs/EVIDENCE_ASSESSMENT.md
  locator: Study and data-source values, LABORATORY and IN_VITRO
  summary: The contract assigns culture experiments to IN_VITRO and calls for the
    most specific defensible category.
  support: supports
  accessed_at: '2026-12-15T12:17:03.763139Z'
  snapshot_sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Figure 2b, mineral horizon
  summary: The panel reports most-probable numbers of culturable iron reducers per
    gram. It does not identify a crystalline product phase or quantify an in situ
    activity rate.
  support: context_only
  accessed_at: '2026-12-15T12:17:03.763351Z'
  snapshot_sha256: 007bca1c4b6f71807efb163b32ac19aaf6442ee219474b47144de38e31158a87
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261215T115035Z-palsa-mineral-visible-iron-product/review.yaml
  locator: 20261215T115035Z-palsa-mineral-visible-iron-product F1
  summary: The prior review identified the observed mineral product and addressed
    its terminal node type and relation. The present finding addresses the design
    of the same culture assay.
  support: context_only
  accessed_at: '2026-12-15T12:17:03.765751Z'
  snapshot_sha256: 26d380f582b509f80c51ac290727848699007886e48a43cc31f8a549b24a9b98
assessments:
- assessment_id: A1
  area: evidence
  topic: Experimental material and measured endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E2
  - E4
  - E5
  summary: The authors cultured material derived from soil in plates and scored the
    appearance of black reduced-iron material. The well counts supplied the estimate
    of culturable iron reducers.
- assessment_id: A2
  area: evidence
  topic: Design classification of both enrichment evidence items
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The primary methods specify a culture assay for both evidence items. The
    stored generic laboratory type loses that distinction.
findings:
- finding_id: F1
  issue_key: palsa-enrichment-study-design-specificity
  category: graph
  severity: minor
  certainty: confirmed
  status: open
  title: Two enrichment evidence items omit the specific culture design
  description: The primary citation on the sample-to-assay link and the positive-well
    product link uses LABORATORY. Both items refer to the same microtiter-plate culture
    and qualify for IN_VITRO.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative causal-graph overlay
  field_paths:
  - causal_graphs[1].edges[0].evidence[0].evidence_source
  - causal_graphs[1].edges[1].evidence[0].evidence_source
  evidence_ids:
  - E1
  - E2
  - E3
actions:
- action_id: A1
  description: Set the evidence-source design to IN_VITRO on the two primary enrichment
    items.
  target_ids:
  - habitatmech:GOLD.d732aac660
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative causal-graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify both enrichment support classifications, the visual product description
    and the qualified product predicate against the checked prior input.
  - Verify byte identity of the separate chemical extraction graph on both authoring
    and generated surfaces.
limitations:
- Most-probable-number estimates describe organisms culturable under these assay conditions.
  The visual scoring supplied neither a mineral-phase identification nor a field reaction
  rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T115035Z-palsa-mineral-visible-iron-product
  relationship: Previous review of the product scored in the same enrichment assay.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T013649Z-palsa-mineral-soil-applied-iron-assays
  relationship: Earlier applied assessment of the evidence used in this record.
```
