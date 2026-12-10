# Tropical soil: bounded glucose input-regime graph opportunity

- Review: 20261210T165157Z-tropical-soil-causal-enrichment-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T16:45:33Z
- Finished UTC: 2026-12-10T16:51:57Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The broad tropical-soil identity and source projection are supported. Inspected original evidence supports a bounded three-contrast laboratory graph. No confirmed defect is identified in the assessed existing fields. Enrichment is still private, and final publication QC remains unavailable under the existing provenance-tag approval block.

## Scope And Provenance

Whole existing record, all source-projected fields, native source identity and bounded mechanism opportunity.

Selection: Exact ENVO:00005778 record from the frozen soil-priority inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1905eace3b714dc89362eed48ec3393f103f7388.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict current record validation | passed | True | ENVO:00005778 | One current generated target scanned with zero errors. |
| Private overlay schema | passed | False | ENVO:00005778 | Private one-graph/six-edge candidate passed closed-schema validation; no application or scientific completeness implied. |
| Native source and owner verification | passed | True | ENVO:00005778 | Complete in-memory corpus and native private-overlay integrity verify the target owner and its one unreviewed source concept. Separate native source inspection captured exact Git-committed input hashes. |
| Complete publication quality gate | unavailable | True | ENVO:00005778 | The existing retained-base tag approval block still prevents a complete publication gate; no full-QC pass is claimed. |

## Scientific And Domain Assessments

### Broad tropical-soil material identity

identity: supported. Targets: ENVO:00005778.

Retain ENVO:00005778, its ENVO definition and strictly broader soil parent. The selected forest material falls within this broad identity without claiming a field bulk-soil compartment.

### Source counts, status and association roles

evidence: supported. Targets: ENVO:00005778.

Preserve the 29-TAXON attestation, top-25 source projection and SEEDED status. Scores and source associations do not prove abundance, residence, protein activity or causal involvement.

### Input-regime contrasts and measured versus calculated endpoints

graph: supported. Targets: ENVO:00005778.

A scoped overlay may encode three inspected treatment contrasts. Retain equal cumulative dose, distinct pulse sizes and timing, four laboratory replicates, isotope-partition assumptions and endpoint-specific comparisons. Calculated net C balance is not stable carbon sequestration.

### Applied enrichment and final review coverage

completeness: unknown. Targets: ENVO:00005778.

The maintained record has no graph. The prepared candidate is not applied or scientifically complete; independent taxon-occurrence review and complete publication checks remain outside this observation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### R1

Add the source-scoped Qiao laboratory overlay through the native curation surface.

- Preserve identity, definition, parent, attestation counts/units, all taxon projections and SEEDED status.
- Keep the three exact treatment contrasts and the prepared-material, dose, isotope-model and time limits.
- Append actual curation history; inspect a forced canary before full regeneration; verify exact generated scope and corpus reproduction.
- Run applicable schema, evidence, ontology, site and affected checks; retain the existing full-publication limitation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_soil.yaml; Whole generated record, all 25 characteristic-taxon projections and curation history | supports | The complete record denotes tropical soil, EXACT/SEEDED, with the ENVO definition and soil parent ENVO:00001998. One PREGO attestation records 29 TAXON assertions and score 4.0. The 25 emitted taxa retain ranks 1-25 and candidate_pool 29. No causal graph or environmental-parameter values are present. |
| E2 | data/raw/prego_habitats.tsv; ENVO:00005778 row 267; corresponding taxa rows 6971-6995, ontology term and subclass rows, native PREGO ingestion | supports | Native PREGO mint habitatmech:PREGO.615238f123 resolves to ENVO:00005778. The full corpus and source-specific ingest both retain one source concept and zero reviewed sources. The raw taxon inventory contains exactly the 25 projected rows from a 29-taxon source pool, with score 4 and direct environmental-sample flags. This is source association, not independent ecological or mechanistic confirmation. Two raw taxon labels are empty; the generated record truthfully preserves those omissions. |
| E3 | https://doi.org/10.1111/gcb.12458; Qiao et al. original institute-hosted advance PDF; Methods pages 3-4, Results pages 5 and 7, original Figure 1 panels c, e and g | supports | The source explicitly samples tropical Xishuangbanna forest mineral soil at 0-10 cm, fitting the broad tropical-soil material definition. Prepared root-picked material was incubated at 20 C for 170 days with equal total glucose-C delivered once, monthly or weekly. Inspected primary results support higher native-C priming after single input, higher final glucose-C respiration fraction after monthly input, and higher calculated final net-C balance after weekly versus single input. The same full input regimes alter pulse size as well as frequency. These are bounded laboratory contrasts, not general tropical-forest behavior. |
| E4 | curation/; Ignored-inclusive searches across curation, research and reviews/structured for ENVO:00005778, native PREGO mint, tropical_soil and tropical soil | supports | No maintained overlay, item-level decision, authored definition or prior structured assessment was found in the specified roots including hidden and ignored content. A private Qiao candidate is separate from maintained curation and is not counted as an applied graph. |

## Limits And Additional Notes

- Partial same-agent scientific assessment; complete publication QC remains unavailable.
- The original Qiao PDF was locally registered with rights unknown and immediate publication deferred; no shared-copy or permanent local-only claim.
- Supplementary Tables S1-S3 and the complete discussion were not inspected. The cited main-text Results and original Figure 1 were inspected.
- The top-25 taxon projection is checked against the raw input, not independently certified as characteristic habitat membership.
- No maintained scientific inputs or generated files are changed by this assessment. No new curation-history event or native status promotion is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T165157Z-tropical-soil-causal-enrichment-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Tropical soil: bounded glucose input-regime graph opportunity'
started_at: '2026-12-10T16:45:33Z'
finished_at: '2026-12-10T16:51:57Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment; no independent peer endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The broad tropical-soil identity and source projection are supported. Inspected
  original evidence supports a bounded three-contrast laboratory graph. No confirmed
  defect is identified in the assessed existing fields. Enrichment is still private,
  and final publication QC remains unavailable under the existing provenance-tag approval
  block.
source:
  git_revision: 1905eace3b714dc89362eed48ec3393f103f7388
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: a3a65ca7721c43bc067f62d8fa4109a7e95ba23f158510c2075e55ba6b10d52b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c1207270bb0ae2031e42de6cb8220b20f98886f65e40d48793bfd7e9d757d83a
    role: context
  - path: curation/term_requests.tsv
    sha256: c20267efc9bc53e816ca13df81c2392f298f78f06c51a92a02a8115e7f023b4a
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: f4d65651a1312f4a243f5dc1342ff89331cc71cb2f43da18238d3cae7c5f4c15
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
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: ENVO:00005778
  path: data/habitats/terrestrial/tropical_soil.yaml
  label: tropical soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: PREGO term attestation keyed by ENVO:00005778; native source mint habitatmech:PREGO.615238f123
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source-associated top-25 taxon projection, not causal mechanism evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Prospective target-specific mechanism overlay
scope:
  description: Whole existing record, all source-projected fields, native source identity
    and bounded mechanism opportunity.
  selection: Exact ENVO:00005778 record from the frozen soil-priority inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005778
  exclusions:
  - target: Independent ecological validity of all PREGO taxon associations
    reason: The source projection is checked; the primary occurrence evidence for
      all 29 source candidates is not independently reassessed.
  - target: Exhaustive tropical-soil mechanism literature
    reason: This observation assesses the specified Qiao experimental opportunity
      only.
checks:
- check_id: C1
  name: Strict current record validation
  command: just validate-strict data/habitats/terrestrial/tropical_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: One current generated target scanned with zero errors.
- check_id: C2
  name: Private overlay schema
  command: just validate-causal .temp/soil-causal-20261210/forest-bulk-drafts/tropical_soil.yaml
  status: passed
  required: false
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: Private one-graph/six-edge candidate passed closed-schema validation; no
    application or scientific completeness implied.
- check_id: C3
  name: Native source and owner verification
  command: uv run python .temp/soil-causal-20261210/prove_forest_bulk_inputs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: Complete in-memory corpus and native private-overlay integrity verify the
    target owner and its one unreviewed source concept. Separate native source inspection
    captured exact Git-committed input hashes.
- check_id: C4
  name: Complete publication quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005778
  summary: The existing retained-base tag approval block still prevents a complete
    publication gate; no full-QC pass is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_soil.yaml
  locator: Whole generated record, all 25 characteristic-taxon projections and curation
    history
  accessed_at: '2026-12-10T16:51:57Z'
  support: supports
  summary: The complete record denotes tropical soil, EXACT/SEEDED, with the ENVO
    definition and soil parent ENVO:00001998. One PREGO attestation records 29 TAXON
    assertions and score 4.0. The 25 emitted taxa retain ranks 1-25 and candidate_pool
    29. No causal graph or environmental-parameter values are present.
- evidence_id: E2
  kind: authority
  reference: data/raw/prego_habitats.tsv
  locator: ENVO:00005778 row 267; corresponding taxa rows 6971-6995, ontology term
    and subclass rows, native PREGO ingestion
  accessed_at: '2026-12-10T16:51:57Z'
  support: supports
  snapshot_sha256: a3cbf21b943a38d2cca2aab68a5fc8e545f6f868763479200ab2a73641373c28
  summary: Native PREGO mint habitatmech:PREGO.615238f123 resolves to ENVO:00005778.
    The full corpus and source-specific ingest both retain one source concept and
    zero reviewed sources. The raw taxon inventory contains exactly the 25 projected
    rows from a 29-taxon source pool, with score 4 and direct environmental-sample
    flags. This is source association, not independent ecological or mechanistic confirmation.
    Two raw taxon labels are empty; the generated record truthfully preserves those
    omissions.
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: Qiao et al. original institute-hosted advance PDF; Methods pages 3-4, Results
    pages 5 and 7, original Figure 1 panels c, e and g
  accessed_at: '2026-12-10T16:51:57Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
  summary: The source explicitly samples tropical Xishuangbanna forest mineral soil
    at 0-10 cm, fitting the broad tropical-soil material definition. Prepared root-picked
    material was incubated at 20 C for 170 days with equal total glucose-C delivered
    once, monthly or weekly. Inspected primary results support higher native-C priming
    after single input, higher final glucose-C respiration fraction after monthly
    input, and higher calculated final net-C balance after weekly versus single input.
    The same full input regimes alter pulse size as well as frequency. These are bounded
    laboratory contrasts, not general tropical-forest behavior.
- evidence_id: E4
  kind: record_content
  reference: curation/
  locator: Ignored-inclusive searches across curation, research and reviews/structured
    for ENVO:00005778, native PREGO mint, tropical_soil and tropical soil
  accessed_at: '2026-12-10T16:51:57Z'
  support: supports
  summary: No maintained overlay, item-level decision, authored definition or prior
    structured assessment was found in the specified roots including hidden and ignored
    content. A private Qiao candidate is separate from maintained curation and is
    not counted as an applied graph.
assessments:
- assessment_id: A1
  area: identity
  topic: Broad tropical-soil material identity
  outcome: supported
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  summary: Retain ENVO:00005778, its ENVO definition and strictly broader soil parent.
    The selected forest material falls within this broad identity without claiming
    a field bulk-soil compartment.
- assessment_id: A2
  area: evidence
  topic: Source counts, status and association roles
  outcome: supported
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  summary: Preserve the 29-TAXON attestation, top-25 source projection and SEEDED
    status. Scores and source associations do not prove abundance, residence, protein
    activity or causal involvement.
- assessment_id: A3
  area: graph
  topic: Input-regime contrasts and measured versus calculated endpoints
  outcome: supported
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E3
  summary: A scoped overlay may encode three inspected treatment contrasts. Retain
    equal cumulative dose, distinct pulse sizes and timing, four laboratory replicates,
    isotope-partition assumptions and endpoint-specific comparisons. Calculated net
    C balance is not stable carbon sequestration.
- assessment_id: A4
  area: completeness
  topic: Applied enrichment and final review coverage
  outcome: unknown
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E4
  summary: The maintained record has no graph. The prepared candidate is not applied
    or scientifically complete; independent taxon-occurrence review and complete publication
    checks remain outside this observation.
findings: []
actions:
- action_id: R1
  finding_ids: []
  description: Add the source-scoped Qiao laboratory overlay through the native curation
    surface.
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Prospective target-specific mechanism overlay
  acceptance_checks:
  - Preserve identity, definition, parent, attestation counts/units, all taxon projections
    and SEEDED status.
  - Keep the three exact treatment contrasts and the prepared-material, dose, isotope-model
    and time limits.
  - Append actual curation history; inspect a forced canary before full regeneration;
    verify exact generated scope and corpus reproduction.
  - Run applicable schema, evidence, ontology, site and affected checks; retain the
    existing full-publication limitation.
limitations:
- Partial same-agent scientific assessment; complete publication QC remains unavailable.
- The original Qiao PDF was locally registered with rights unknown and immediate publication
  deferred; no shared-copy or permanent local-only claim.
- Supplementary Tables S1-S3 and the complete discussion were not inspected. The cited
  main-text Results and original Figure 1 were inspected.
- The top-25 taxon projection is checked against the raw input, not independently
  certified as characteristic habitat membership.
- No maintained scientific inputs or generated files are changed by this assessment.
  No new curation-history event or native status promotion is implied.
```
