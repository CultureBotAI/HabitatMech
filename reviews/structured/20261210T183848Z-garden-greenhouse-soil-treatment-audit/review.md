# Garden and greenhouse soils: scoped field-treatment graph candidates

- Review: 20261210T183848Z-garden-greenhouse-soil-treatment-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T18:36:40Z
- Finished UTC: 2026-12-10T18:38:48Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two private candidates have support for seven context and treatment-response edges. Native identities and source associations remain intact. No confirmed existing record defect was found within this assessment, but full publication QC is unavailable and candidates are not yet applied.

## Scope And Provenance

Both complete native records, source projections and all seven private graph edges.

Selection: Next two soil-priority records lacking maintained causal graphs.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base ef3679f1d8411190bb2e9d3a6f651951f7a6b6a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002263 | data/habitats/terrestrial/garden_soil.yaml | generated | garden soil |
| ENVO:00005780 | data/habitats/terrestrial/greenhouse_soil.yaml | generated | greenhouse soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete current target validation | passed | True | ENVO:00002263, ENVO:00005780 | Both whole records scanned with zero closed-schema errors. |
| Private graph and owner validation | passed | True | ENVO:00002263, ENVO:00005780 | Two private graphs and seven edges validated. An initial FIELD enum typo was corrected to FIELD_STUDY before application; the failed draft log is retained privately. |
| Source and record inspection | passed | True | ENVO:00002263, ENVO:00005780 | Whole records, exact native source rows, original methods/results and endpoint figures were inspected. Publisher DOI/title identity and original CC BY 4.0 notices agree. Valency title queries returned weak semantic alternatives rather than exact selected papers; those alternatives are not treated as identifier matches. Tavily and web searches supplied discovery context, while original PDFs support the claims. |
| Complete publication QC | unavailable | True | ENVO:00002263, ENVO:00005780 | The earlier retained-base publication block remains unresolved. No complete-QC or whole-corpus scientific pass is claimed. |

## Scientific And Domain Assessments

### Soil-material scope and native source projections

identity: supported. Targets: ENVO:00002263, ENVO:00005780.

Garden trial and plastic-shed soil are compatible scoped examples of the two material definitions. The records remain distinct; existing score/count units and strain associations do not become causal observations.

### Randomized garden-compost soil-property responses

graph: supported. Targets: ENVO:00002263.

One context edge and two parallel soil-property directions are supported. The graph makes no unreported P-value, yield-mediation, mineralization or microorganism-specific claim.

### Combined greenhouse intervention and immediate measured endpoints

graph: supported. Targets: ENVO:00005780.

One context edge and three immediate treatment responses retain the compound intervention, three plot replicates and qPCR operational scope. Later crop-stage responses, network correlations and predicted functions are not used as causal mechanisms.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/garden_soil.yaml; data/habitats/terrestrial/greenhouse_soil.yaml; Whole records; PREGO habitat rows 711/714, taxon rows 6458/6997; ontology rows 7333/7466 and subclass rows 5455/5594; PATHS rows 688/730; ingest_prego source projection | supports | Both records are EXACT/SEEDED, directly grounded to their active ENVO soil-material identities, each with soil ENVO:00001998 as broader parent. Each has one PREGO TAXON assertion, score 3 and annotated_genomes_isolates channel. Garden soil projects Clostridium beijerinckii NCIMB 8052; greenhouse soil projects Flavobacterium suncheonense GH29-5 = DSM 17707. These source associations are retained without asserting prevalence or experimental mediation. Complete maintained decision and term-request tables contain no matching target/source-mint rows. Ignored-inclusive exact owner and structured-review-target searches found no existing graph or directly targeted native predecessor bundle in those searched directories. |
| E2 | https://doi.org/10.3390/horticulturae7100371; Original Duddigan et al. 2021 17-page publisher PDF; Methods 2.1-2.5, Results 3.2-3.3 and original Figure 2 on page 8 visually inspected; Figure 3 also inspected but not included in graph | supports | Randomized eight-block horticultural trial at RHS Wisley compared annual full-rate garden-compost incorporation with planted unamended plots. A 5-cm compost layer was incorporated into the upper 15 cm. The selected graph retains higher extractable P and lower dry bulk density as treatment-mean responses shown with standard errors for eight replicates; no individual pairwise significance or microbial mediation is inferred. The garden soil contains compost but is not itself the compost material, and the flower trial does not justify a vegetable-garden-specific application. |
| E3 | https://doi.org/10.3390/horticulturae8060476; Original Yan et al. 2022 13-page publisher PDF; Methods 2.1-2.6, Results 3.1-3.3, original page 4/Figure 1 and page 5 visually inspected | supports | Three 80-square-metre plots per treatment in a repeatedly cropped Suzhou greenhouse compared the combined molasses/saturation/covering treatment with an unamended moisture-maintained control. At the immediate sampling after three weeks, extractable NH4-N and bacterial qPCR marker abundance were higher, and fungal marker abundance lower (reported P&lt;0.05). Random allocation was not stated. No isolated component effect, viable-cell count, expression, particular taxon mediator, pathogen suppression or predicted metabolic function is adopted. The published bacterial percentage is arithmetically inconsistent with the displayed means; the graph retains direction only. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- Private candidates have not yet changed maintained graph coverage.
- One site per study; greenhouse random allocation was not described, and plot replication does not establish cross-site generality.
- The garden physical/chemical response directions are reported treatment means; individual pairwise P values are not asserted.
- Greenhouse DNA-marker abundance is neither viable-cell abundance nor gene expression; no functional mediation is demonstrated.
- Full exact PDF bytes are preserved privately, with CC BY 4.0 identity/rights validation. Both originals have verified durable local library imports with Drive publication pending. Initial CLI rights-argument and query-containing-URL failures were corrected; exact download URLs remain in private acquisition receipts. Neither source is reported shared.
- No direct predecessor bundle was found in the bounded ignored-inclusive structured-review-target search; this is not a claim that no discussion exists elsewhere.
- The committed inventories support source-projection fidelity; original PREGO genome annotations were not independently reanalyzed.
- Historical source hashes were verified against exact committed blobs at ef3679f1d8411190bb2e9d3a6f651951f7a6b6a9. Required publication QC remains unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T183848Z-garden-greenhouse-soil-treatment-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Garden and greenhouse soils: scoped field-treatment graph candidates'
started_at: '2026-12-10T18:36:40Z'
finished_at: '2026-12-10T18:38:48Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial source assessment by the curation agent;
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Two private candidates have support for seven context and treatment-response
  edges. Native identities and source associations remain intact. No confirmed existing
  record defect was found within this assessment, but full publication QC is unavailable
  and candidates are not yet applied.
source:
  git_revision: ef3679f1d8411190bb2e9d3a6f651951f7a6b6a9
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 5ae802439d3af412623856d615a8f6e1b2b9ace9d9db7801f8aed65901038ce3
    role: context
  - path: curation/term_requests.tsv
    sha256: f9bcb7c07250a1f218d9e27644bd9a67545d532d17d822e15dc33737d262d2d8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/garden_soil.yaml
    sha256: 60ebf46400fd83e4b93c5755a814d42a2698cbdff107f33bd81e876425b65294
    role: target
  - path: data/habitats/terrestrial/greenhouse_soil.yaml
    sha256: 4eeaa7c2c8a39c160fc581e393a9167c892c032ded61e1a14e3b85d599ce37bc
    role: target
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00002263
  path: data/habitats/terrestrial/garden_soil.yaml
  label: garden soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/garden_soil.yaml
    role: Prospective mechanism overlay
- target_id: ENVO:00005780
  path: data/habitats/terrestrial/greenhouse_soil.yaml
  label: greenhouse soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/greenhouse_soil.yaml
    role: Prospective mechanism overlay
scope:
  description: Both complete native records, source projections and all seven private
    graph edges.
  selection: Next two soil-priority records lacking maintained causal graphs.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00002263
  - ENVO:00005780
  exclusions:
  - target: Exhaustive mechanisms, PREGO upstream genome reanalysis and broader vegetable-garden
      applications
    reason: This batch adds bounded experimental examples while preserving the committed
      source inventory and declared habitat identities.
checks:
- check_id: C1
  name: Complete current target validation
  command: just validate-strict data/habitats/terrestrial/garden_soil.yaml data/habitats/terrestrial/greenhouse_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: Both whole records scanned with zero closed-schema errors.
- check_id: C2
  name: Private graph and owner validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/garden-greenhouse-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: Two private graphs and seven edges validated. An initial FIELD enum typo
    was corrected to FIELD_STUDY before application; the failed draft log is retained
    privately.
- check_id: C3
  name: Source and record inspection
  status: passed
  required: true
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: Whole records, exact native source rows, original methods/results and endpoint
    figures were inspected. Publisher DOI/title identity and original CC BY 4.0 notices
    agree. Valency title queries returned weak semantic alternatives rather than exact
    selected papers; those alternatives are not treated as identifier matches. Tavily
    and web searches supplied discovery context, while original PDFs support the claims.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  summary: The earlier retained-base publication block remains unresolved. No complete-QC
    or whole-corpus scientific pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/garden_soil.yaml; data/habitats/terrestrial/greenhouse_soil.yaml
  locator: Whole records; PREGO habitat rows 711/714, taxon rows 6458/6997; ontology
    rows 7333/7466 and subclass rows 5455/5594; PATHS rows 688/730; ingest_prego source
    projection
  summary: Both records are EXACT/SEEDED, directly grounded to their active ENVO soil-material
    identities, each with soil ENVO:00001998 as broader parent. Each has one PREGO
    TAXON assertion, score 3 and annotated_genomes_isolates channel. Garden soil projects
    Clostridium beijerinckii NCIMB 8052; greenhouse soil projects Flavobacterium suncheonense
    GH29-5 = DSM 17707. These source associations are retained without asserting prevalence
    or experimental mediation. Complete maintained decision and term-request tables
    contain no matching target/source-mint rows. Ignored-inclusive exact owner and
    structured-review-target searches found no existing graph or directly targeted
    native predecessor bundle in those searched directories.
  accessed_at: '2026-12-10T18:38:48Z'
  support: supports
  snapshot_sha256: 21c134cbfbcea8f51caa550ee0aba6b1ca8be2cdb0a3d155c65280ba57a83561
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae7100371
  locator: Original Duddigan et al. 2021 17-page publisher PDF; Methods 2.1-2.5, Results
    3.2-3.3 and original Figure 2 on page 8 visually inspected; Figure 3 also inspected
    but not included in graph
  summary: Randomized eight-block horticultural trial at RHS Wisley compared annual
    full-rate garden-compost incorporation with planted unamended plots. A 5-cm compost
    layer was incorporated into the upper 15 cm. The selected graph retains higher
    extractable P and lower dry bulk density as treatment-mean responses shown with
    standard errors for eight replicates; no individual pairwise significance or microbial
    mediation is inferred. The garden soil contains compost but is not itself the
    compost material, and the flower trial does not justify a vegetable-garden-specific
    application.
  accessed_at: '2026-12-10T18:38:48Z'
  support: supports
  snapshot_sha256: 0e1589053431b2f14c6448f8cf68c935b0ac8a4923972da0d86936e6e92e5315
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/horticulturae8060476
  locator: Original Yan et al. 2022 13-page publisher PDF; Methods 2.1-2.6, Results
    3.1-3.3, original page 4/Figure 1 and page 5 visually inspected
  summary: Three 80-square-metre plots per treatment in a repeatedly cropped Suzhou
    greenhouse compared the combined molasses/saturation/covering treatment with an
    unamended moisture-maintained control. At the immediate sampling after three weeks,
    extractable NH4-N and bacterial qPCR marker abundance were higher, and fungal
    marker abundance lower (reported P<0.05). Random allocation was not stated. No
    isolated component effect, viable-cell count, expression, particular taxon mediator,
    pathogen suppression or predicted metabolic function is adopted. The published
    bacterial percentage is arithmetically inconsistent with the displayed means;
    the graph retains direction only.
  accessed_at: '2026-12-10T18:38:48Z'
  support: supports
  snapshot_sha256: ce31fadc51e72b9ae9462f73c134b4e7b7632bcc1a57f3a43abd17944a6422d0
assessments:
- assessment_id: A1
  area: identity
  topic: Soil-material scope and native source projections
  outcome: supported
  target_ids:
  - ENVO:00002263
  - ENVO:00005780
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Garden trial and plastic-shed soil are compatible scoped examples of the
    two material definitions. The records remain distinct; existing score/count units
    and strain associations do not become causal observations.
- assessment_id: A2
  area: graph
  topic: Randomized garden-compost soil-property responses
  outcome: supported
  target_ids:
  - ENVO:00002263
  evidence_ids:
  - E2
  summary: One context edge and two parallel soil-property directions are supported.
    The graph makes no unreported P-value, yield-mediation, mineralization or microorganism-specific
    claim.
- assessment_id: A3
  area: graph
  topic: Combined greenhouse intervention and immediate measured endpoints
  outcome: supported
  target_ids:
  - ENVO:00005780
  evidence_ids:
  - E3
  summary: One context edge and three immediate treatment responses retain the compound
    intervention, three plot replicates and qPCR operational scope. Later crop-stage
    responses, network correlations and predicted functions are not used as causal
    mechanisms.
findings: []
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- Private candidates have not yet changed maintained graph coverage.
- One site per study; greenhouse random allocation was not described, and plot replication
  does not establish cross-site generality.
- The garden physical/chemical response directions are reported treatment means; individual
  pairwise P values are not asserted.
- Greenhouse DNA-marker abundance is neither viable-cell abundance nor gene expression;
  no functional mediation is demonstrated.
- Full exact PDF bytes are preserved privately, with CC BY 4.0 identity/rights validation.
  Both originals have verified durable local library imports with Drive publication
  pending. Initial CLI rights-argument and query-containing-URL failures were corrected;
  exact download URLs remain in private acquisition receipts. Neither source is reported
  shared.
- No direct predecessor bundle was found in the bounded ignored-inclusive structured-review-target
  search; this is not a claim that no discussion exists elsewhere.
- The committed inventories support source-projection fidelity; original PREGO genome
  annotations were not independently reanalyzed.
- Historical source hashes were verified against exact committed blobs at ef3679f1d8411190bb2e9d3a6f651951f7a6b6a9.
  Required publication QC remains unavailable.
```
