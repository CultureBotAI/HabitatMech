# Visible reduced-iron mineral material in palsa soil enrichment wells

- Review: 20261215T115035Z-palsa-mineral-visible-iron-product
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T11:48:31Z
- Finished UTC: 2026-12-15T11:50:35.088147Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The enrichment study scored a visible black Fe(II)-bearing mineral product. The existing endpoint uses a community-process class. The authors interpreted the well score as evidence of culturable iron-reducing ability.

## Scope And Provenance

Representation of the visual iron product in the palsa enrichment graph, with a check of the separate chemical carbon extraction graph.

Selection: Selected from a bounded four-owner soil geochemistry and water-response screen.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.d732aac660 | Current record passes strict validation. |
| current-overlay | passed | True | habitatmech:GOLD.d732aac660 | The baseline overlay passes. |
| candidate-schema | passed | True | habitatmech:GOLD.d732aac660 | The node now represents the measured mineral material; graph and node identifiers are preserved. |
| projected-strict | passed | True | habitatmech:GOLD.d732aac660 | The native seed changes one of 3,218 owner concepts and the complete proposed record passes strict validation. |

## Scientific And Domain Assessments

### Positive wells and counted cells

evidence: supported. Targets: habitatmech:GOLD.d732aac660.

Formation of black material distinguished positive wells from control medium and provided the visual criterion used in calculating the most-probable count.

### Source measurement and encoded endpoint class

graph: concern. Targets: habitatmech:GOLD.d732aac660.

The experiment produced an observed mineral material. The source permits an inference of microbial iron-reducing capacity while leaving the product phase and the level of community organization unspecified.

## Findings

### F1: The visible mineral product is classified as a community process

major / open / confirmed; issue key: palsa-mineral-soil-visual-iron-product.

The terminal node names a visually scored mineral endpoint, whereas its type asserts a process at community scale. The primary source directly identifies a black reduced-iron mineral product in positive wells.

## Recommended Actions And Acceptance Checks

### A1

Represent the black Fe(II)-bearing mineral material as CHEMICAL and connect it to the experimental factor with a product relation qualified to positive wells.

- Preserve all graph, node and edge identifiers, the visual comparator and the source of the most-probable-cell estimate.
- Verify that the separate carbon-extraction graph remains byte-identical in both the overlay and generated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/mineral_soil_core.yaml; Second graph, terminal node and the incoming experimental edge | supports | The endpoint is described as a visibly reduced-iron mineral product. Its structured class is COMMUNITY_PROCESS. |
| E2 | https://doi.org/10.1038/s41467-020-20102-6; Patzner et al. (2020), Methods, MPN counts | supports | The investigators counted wells with visible black reduced-iron mineral material. Uninoculated amended-medium controls retained the rusty-orange appearance. Counting positive wells supported an estimate of culturable iron-reducing cells. The method assigned no distinct mineral phase to that product. |
| E3 | https://doi.org/10.1038/s41467-020-20102-6; Figure 2b, mineral horizon, and Results on culturable iron reducers | supports | Figure 2b displays most-probable counts per gram across the three horizons and thaw stages. The mineral-horizon estimates were similar across sites. The figure does not supply an iron-reduction rate or establish an interaction among microbial populations. |
| E4 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum, CHEMICAL and COMMUNITY_PROCESS | supports | The product is an iron-bearing material. COMMUNITY_PROCESS classifies processes at community scale and is not a class for the material observed in a well. |
| E5 | https://doi.org/10.1038/s41467-020-20102-6; Figure 4a, Palsa A, and selective extractions Methods | context_only | The separate graph describes release of extractable organic carbon at the two Palsa A mineral-horizon intervals relative to a sodium-chloride control and a citrate blank. That evidence remains applicable to its own graph. |
| E6 | reviews/structured/20261211T013649Z-palsa-mineral-soil-applied-iron-assays/review.yaml; 20261211T013649Z-palsa-mineral-soil-applied-iron-assays F1 | context_only | The earlier applied review recognized a visual enrichment endpoint and resolved an unrelated definition-citation finding. |

## Limits And Additional Notes

- The visual endpoint leaves the crystalline phase, species identity and field iron-reduction rate undetermined. The uninoculated-medium control does not rule out delivery of abiotic material in the inoculum.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T115035Z-palsa-mineral-visible-iron-product
kind: record
repository: CultureBotAI/HabitatMech
title: Visible reduced-iron mineral material in palsa soil enrichment wells
started_at: '2026-12-15T11:48:31Z'
finished_at: '2026-12-15T11:50:35.088147Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator re-read the retained primary publication and inspected
    Figures 2b and 4a, the owner and the two existing reviews before preparing this
    change.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil_core.yaml
    sha256: 1f3d3a7d974be800ec4d2ca2f6e05f2e1b9f932d803c0bac49c4934f59f89d9f
    role: context
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: 639dccccbe11ae7c3ffc31c701fa4fe6ff8a3939a164ee585819e396b177818f
    role: target
  - path: reviews/structured/20261211T012312Z-palsa-mineral-soil-iron-assay-audit/review.yaml
    sha256: f791c8362d1bcb2445746a6130a6cc18de586c60c2a54749ae0b5c7c485dec8e
    role: context
  - path: reviews/structured/20261211T013649Z-palsa-mineral-soil-applied-iron-assays/review.yaml
    sha256: 929628b3743eddd3a47ab0805d89de22b96b35b406b54b7c9fc975ea91fa1339
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  label: palsa mineral soil core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative palsa mineral-soil graph overlay
summary: The enrichment study scored a visible black Fe(II)-bearing mineral product.
  The existing endpoint uses a community-process class. The authors interpreted the
  well score as evidence of culturable iron-reducing ability.
scope:
  description: Representation of the visual iron product in the palsa enrichment graph,
    with a check of the separate chemical carbon extraction graph.
  selection: Selected from a bounded four-owner soil geochemistry and water-response
    screen.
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
  summary: Current record passes strict validation.
- check_id: C2
  name: current-overlay
  command: just validate-causal curation/causal_graphs/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The baseline overlay passes.
- check_id: C3
  name: candidate-schema
  command: just validate-causal .temp/palsa-product/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The node now represents the measured mineral material; graph and node identifiers
    are preserved.
- check_id: C4
  name: projected-strict
  command: just validate-strict .temp/palsa-product/candidate-record.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native seed changes one of 3,218 owner concepts and the complete proposed
    record passes strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/mineral_soil_core.yaml
  locator: Second graph, terminal node and the incoming experimental edge
  summary: The endpoint is described as a visibly reduced-iron mineral product. Its
    structured class is COMMUNITY_PROCESS.
  support: supports
  accessed_at: '2026-12-15T11:50:35.077875Z'
  snapshot_sha256: 1f3d3a7d974be800ec4d2ca2f6e05f2e1b9f932d803c0bac49c4934f59f89d9f
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Patzner et al. (2020), Methods, MPN counts
  summary: The investigators counted wells with visible black reduced-iron mineral
    material. Uninoculated amended-medium controls retained the rusty-orange appearance.
    Counting positive wells supported an estimate of culturable iron-reducing cells.
    The method assigned no distinct mineral phase to that product.
  support: supports
  accessed_at: '2026-12-15T11:50:35.078340Z'
  snapshot_sha256: c25af384eb25afaa733e7900600cf015c03cd676551eaefb3c86a64ad4c2ddee
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Figure 2b, mineral horizon, and Results on culturable iron reducers
  summary: Figure 2b displays most-probable counts per gram across the three horizons
    and thaw stages. The mineral-horizon estimates were similar across sites. The
    figure does not supply an iron-reduction rate or establish an interaction among
    microbial populations.
  support: supports
  accessed_at: '2026-12-15T11:50:35.079800Z'
  snapshot_sha256: 007bca1c4b6f71807efb163b32ac19aaf6442ee219474b47144de38e31158a87
- evidence_id: E4
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum, CHEMICAL and COMMUNITY_PROCESS
  summary: The product is an iron-bearing material. COMMUNITY_PROCESS classifies processes
    at community scale and is not a class for the material observed in a well.
  support: supports
  accessed_at: '2026-12-15T11:50:35.082490Z'
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-020-20102-6
  locator: Figure 4a, Palsa A, and selective extractions Methods
  summary: The separate graph describes release of extractable organic carbon at the
    two Palsa A mineral-horizon intervals relative to a sodium-chloride control and
    a citrate blank. That evidence remains applicable to its own graph.
  support: context_only
  accessed_at: '2026-12-15T11:50:35.083017Z'
  snapshot_sha256: 4eb0994fa9ab4718ceda02f3d94f3d255b38da37b45e8ab2f8dc3632587b3954
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261211T013649Z-palsa-mineral-soil-applied-iron-assays/review.yaml
  locator: 20261211T013649Z-palsa-mineral-soil-applied-iron-assays F1
  summary: The earlier applied review recognized a visual enrichment endpoint and
    resolved an unrelated definition-citation finding.
  support: context_only
  accessed_at: '2026-12-15T11:50:35.086806Z'
  snapshot_sha256: 929628b3743eddd3a47ab0805d89de22b96b35b406b54b7c9fc975ea91fa1339
assessments:
- assessment_id: A1
  area: evidence
  topic: Positive wells and counted cells
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E2
  - E3
  summary: Formation of black material distinguished positive wells from control medium
    and provided the visual criterion used in calculating the most-probable count.
- assessment_id: A2
  area: graph
  topic: Source measurement and encoded endpoint class
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The experiment produced an observed mineral material. The source permits
    an inference of microbial iron-reducing capacity while leaving the product phase
    and the level of community organization unspecified.
findings:
- finding_id: F1
  issue_key: palsa-mineral-soil-visual-iron-product
  category: graph
  severity: major
  certainty: confirmed
  status: open
  title: The visible mineral product is classified as a community process
  description: The terminal node names a visually scored mineral endpoint, whereas
    its type asserts a process at community scale. The primary source directly identifies
    a black reduced-iron mineral product in positive wells.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative palsa mineral-soil graph overlay
  field_paths:
  - causal_graphs[1].nodes[2]
  - causal_graphs[1].edges[1].predicate
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: A1
  description: Represent the black Fe(II)-bearing mineral material as CHEMICAL and
    connect it to the experimental factor with a product relation qualified to positive
    wells.
  target_ids:
  - habitatmech:GOLD.d732aac660
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative palsa mineral-soil graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Preserve all graph, node and edge identifiers, the visual comparator and the source
    of the most-probable-cell estimate.
  - Verify that the separate carbon-extraction graph remains byte-identical in both
    the overlay and generated record.
limitations:
- The visual endpoint leaves the crystalline phase, species identity and field iron-reduction
  rate undetermined. The uninoculated-medium control does not rule out delivery of
  abiotic material in the inoculum.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T012312Z-palsa-mineral-soil-iron-assay-audit
  relationship: Earlier review of citation fit and measured enrichment outcomes on
    this owner.
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T013649Z-palsa-mineral-soil-applied-iron-assays
  relationship: Earlier review of citation fit and measured enrichment outcomes on
    this owner.
```
