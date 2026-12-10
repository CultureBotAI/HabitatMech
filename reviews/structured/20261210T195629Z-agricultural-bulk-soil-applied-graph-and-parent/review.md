# Agricultural bulk soil: applied fertilizer responses and corrected context parent

- Review: 20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T19:51:23Z
- Finished UTC: 2026-12-10T19:56:29Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

The applied three-edge graph preserves the field-management comparison and its parallel ammonium and relative nirK DNA-marker responses. One guarded source-parent exclusion resolves the predecessor finding locally. Identity and source assertions are preserved; complete publication QC remains unavailable.

## Scope And Provenance

Complete applied agricultural bulk-soil record, all three graph edges and exact source-parent correction.

Selection: Application of the candidate and correction from the preceding native assessment.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ca58cca669d0e7180cbc7b6957ec5c1dd97318a0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.041f853bab | data/habitats/terrestrial/bulk_soil__e5568696.yaml | generated | Bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native affected checks and full generation | passed | True | habitatmech:GOLD.041f853bab | Forced canary, strict target, exact 3210-record reproduction, 170 overlays/184 graphs, 1058 histories, 45 affected tests, ontology, evidence with unchanged exception ledger, lint, floor, complete semantic bundle and native generated-site check passed. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.041f853bab | The earlier retained-base publication block remains unresolved. No full-QC or whole-corpus scientific pass is claimed. |
| affected-tests | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 d46847ec38a664b8456c704cb2a9e154a8948de20e6965cdb26b66b619dd932d. |
| history-final | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 b0dd66489cd09c4011f366a28d8fee6130ea7b0be31ef515dee81e7f704479b8. |
| overlays-final | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 a4f4ae022512f8844f095009fea86183ccaee83caed1a45a74728fa53a124510. |
| lint | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 0096708f2113617e95e763c948ad370476c0feafe1b923b3e05334718232360a. |
| evidence | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 58ce7038ddca50e9f11cac7953473814d8619c3bb3c5581ab2fca46c6832d357. |
| generated-site | passed | True | habitatmech:GOLD.041f853bab | Terminal exit 0 verified; command log SHA256 609a40116abf88ee613627b4957fd00e1a179194d01ef15d6ffdff4d7eb499f5. |
| Trusted-base whitespace diagnostic | failed | True | habitatmech:GOLD.041f853bab | Trusted-base check reports original empty terminal category/relation columns in earlier citation-repair rows 889, 1339 and 1371. This batch does not change decisions.tsv. Current-batch default diff check passes; no clean branch-wide claim is made. |

## Scientific And Domain Assessments

### Source-qualified bulk-soil material

identity: supported. Targets: habitatmech:GOLD.041f853bab.

Retain the source mint, NARROW/SEEDED lifecycle, source label and 96 ORGANISM assertions. The experimental source explicitly calls the compartment bulk soil; its operational beneath-beet sampling is retained without inventing a root-distance definition.

### Ecosystem context versus strict material parent

grounding: supported. Targets: habitatmech:GOLD.041f853bab.

One exact guarded GOLD contribution of ENVO:00000077 is excluded. The independent ENVO:00005802 parent, 96 ORGANISM assertions, the source node ID and NARROW/SEEDED identity remain intact.

### Parallel ammonium and relative DNA-marker responses

graph: supported. Targets: habitatmech:GOLD.041f853bab.

The three-edge applied graph describes N versus 0 with P/K matched and no manure. Four replicate plots per treatment remain distinct from pooled subsamples and soil compartments. The nirK node denotes the assayed gene family; calibration-standard identity is not promoted to native taxon or protein evidence.

## Findings

### F1: Agricultural bulk soil inherits ecosystem context as a strict material superclass

major / resolved / confirmed; issue key: gold-041f853bab-agricultural-ecosystem-context-parent.

Predecessor finding: The record lists agricultural ecosystem ENVO:00000077 as a parent alongside bulk soil ENVO:00005802. Native source-path resolution identifies the ecosystem contribution as GOLD landscape context. Agricultural bulk soil is material within an ecosystem, not a subtype of the whole ecosystem.

Disposition: The exact GOLD.041f853bab agricultural-ecosystem parent contribution is excluded for the only affected predecessor target. ENVO:00005802 and all identity/source fields remain intact. Native canary, reproduction and affected checks passed. This local resolution does not close issue #2408 or waive publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e5568696.yaml; Complete actual forced-canary record, maintained graph, exact guarded exclusion, two native histories and full-regeneration diff | supports | All three edges and the complete regenerated record were inspected. Full 3210-record regeneration changed only the target and preserved canary bytes. Only causal_graphs, curation_history and the unsupported source-derived agricultural-ecosystem parent changed. The ENVO:00005802 parent, 96 ORGANISM assertions, source node ID, identity and NARROW/SEEDED status remain intact. |
| E2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/fullTextXML; Cardinale et al., DOI 10.3390/genes11040456, PMID 32331348; original Methods 2.1, 2.5, 2.6, Results 3.3-3.4, Table 4 and visually inspected publisher Figure 3 | supports | The randomized four-block experiment explicitly distinguishes bulk soil beneath sugar beet from root-adhering rhizosphere soil. N and 0 both receive P/K and neither receives manure. Bulk-soil ammonium-N is higher in N than 0, with distinct Tukey groups; nirK/16S DNA-marker ratios are lower, also with distinct groups. The graph retains these parallel responses and does not assert mediation, pH change, significant pairwise bulk nitrate increase, enzyme activity or a named taxon. |
| E3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/supplementaryFiles; Original supplementary ZIP, member genes-11-00456-s001.pdf; Tables S1 and S2 on pages 5 and 6, visually inspected | supports | Table S1 confirms the selected fertilizer contrast. Table S2 identifies nirK876/nirK5R qPCR primers and Bradyrhizobium japonicum standard DNA. A calibration organism does not establish that organism in the soil; the native gene node represents the assayed marker family without an exact protein reference. |
| E4 | src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; data/raw/ontology_terms.tsv; Native source path and private ingest_gold counterfactual at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2 | supports | The GOLD parent path resolves to ENVO:00000077, agricultural ecosystem. A guarded source-specific exclusion removes this context contribution while preserving ENVO:00005802, bulk soil, supplied independently by the ambiguous-leaf route. Only parents and applied-exclusion bookkeeping change in the counterfactual; source attestations, category and NARROW grounding remain identical. |
| E5 | https://github.com/CultureBotAI/HabitatMech/issues/2408; New issue body and OPEN-state readback, with analogous issue #2400 reviewed separately | supports | Issue #2408 records the exact agricultural bulk-soil parent finding. The earlier forest bulk-soil issue covers different targets and remains separate. No existing exact-target issue was found in the bounded open/closed searches. |
| E6 | reviews/structured/20261210T194834Z-agricultural-bulk-soil-causal-audit/review.yaml; Immediate predecessor F1, exact target habitatmech:GOLD.041f853bab | supports | The exact source-parent finding is resolved by one guarded exclusion; its GitHub issue remains open. The assessed graph is applied without expanding its experimental scope. |

## Limits And Additional Notes

- Same-agent assessment, not independent peer review.
- The source names the bulk compartment beneath sugar beet but does not report an exact root distance. Its operational sampling context remains explicit.
- Four plot replicates per treatment are not multiplied by four pooled positions or the paired soil compartments.
- The nirK DNA-marker ratio is not gene expression, protein identity, enzyme activity, nitrogen flux or absolute cell abundance. The assay standard does not establish Bradyrhizobium in the field samples.
- Source Table 4 does not specify whether its error terms are SD or SE. The graph does not assign either.
- Bulk nitrate N-versus-0 means share a Tukey group; the significant mineral-N main effect is not treated as proof of that pairwise contrast.
- No significant pH difference was detected; no acidification or correlation-network mediator is asserted.
- Selected original JATS, publisher Figure 3 and supplementary ZIP carry CC BY 4.0 and have durable local literature imports with Drive publication pending. No shared status is claimed.
- Context7 returned no matching Europe PMC library. Public API endpoint documentation and original-byte validation supported supplementary acquisition after publisher access failed; no access control was bypassed.
- The source count and triad assessment does not reanalyze underlying GOLD genomes or establish characteristic taxa. No new definition is invented for this scoped parent repair.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier citation-repair rows. No clean branch-wide result or complete publication QC is claimed.
- The supported experimental graph is applied; exhaustive mechanisms and whole-corpus scientific completion are not established.
- Issue #2408 remains open; this append-only observation resolves its scientific finding locally.
- Exact working-tree input hashes attest the applied bytes at base ca58cca669d0e7180cbc7b6957ec5c1dd97318a0; these bytes were not committed at this observation. Full publication QC remains unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T195629Z-agricultural-bulk-soil-applied-graph-and-parent
kind: record
repository: CultureBotAI/HabitatMech
title: 'Agricultural bulk soil: applied fertilizer responses and corrected context
  parent'
started_at: '2026-12-10T19:51:23Z'
finished_at: '2026-12-10T19:56:29Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial scientific assessment by the curation agent,
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: The applied three-edge graph preserves the field-management comparison and
  its parallel ammonium and relative nirK DNA-marker responses. One guarded source-parent
  exclusion resolves the predecessor finding locally. Identity and source assertions
  are preserved; complete publication QC remains unavailable.
source:
  git_revision: ca58cca669d0e7180cbc7b6957ec5c1dd97318a0
  state: working_tree
  inputs:
  - path: curation/causal_graphs/bulk_soil__e5568696.yaml
    sha256: dd4d0d88b51162e1b3069c0c5d8259a3ee2c0e2043089ab9884b1051f18544d4
    role: context
  - path: curation/decisions.tsv
    sha256: 9de09f1d82f7ec6ab09d102d3a33889be5434307155e375da68a2a97dfc9d111
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: e068e392064bd68cef72fbbdce2246f07cac8417b28ff3438862bd0828cca15b
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
    sha256: 83d48a72b944122f08c32ba16ea1b3479355d735440cc5c84994c89591232b50
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261210T194834Z-agricultural-bulk-soil-causal-audit/review.yaml
    sha256: aeab4a6bebe5f44e54b17b0074b47b9b893e08b559b4b9878a0aa085e184c3d6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.041f853bab
  path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  label: Bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native identity, source or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Maintained mechanism overlay
scope:
  description: Complete applied agricultural bulk-soil record, all three graph edges
    and exact source-parent correction.
  selection: Application of the candidate and correction from the preceding native
    assessment.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.041f853bab
  exclusions:
  - target: Rhizosphere response, all agricultural ecosystems, universal nitrogen
      effects, protein identities and biochemical mediation
    reason: The selected compartment and intervention support the stated pool and
      marker responses only.
checks:
- check_id: C1
  name: Native affected checks and full generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Forced canary, strict target, exact 3210-record reproduction, 170 overlays/184
    graphs, 1058 histories, 45 affected tests, ontology, evidence with unchanged exception
    ledger, lint, floor, complete semantic bundle and native generated-site check
    passed.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The earlier retained-base publication block remains unresolved. No full-QC
    or whole-corpus scientific pass is claimed.
- check_id: C3
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_gold_parent_exclusions.py::test_only_source_contribution_is_excluded
    tests/test_gold_parent_exclusions.py::test_independent_curator_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_independent_gold_source_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_stale_or_unmatched_exclusion_stops_ingest
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 d46847ec38a664b8456c704cb2a9e154a8948de20e6965cdb26b66b619dd932d.
- check_id: C4
  name: history-final
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 b0dd66489cd09c4011f366a28d8fee6130ea7b0be31ef515dee81e7f704479b8.
- check_id: C5
  name: overlays-final
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 a4f4ae022512f8844f095009fea86183ccaee83caed1a45a74728fa53a124510.
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 0096708f2113617e95e763c948ad370476c0feafe1b923b3e05334718232360a.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/agricultural-bulk-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 58ce7038ddca50e9f11cac7953473814d8619c3bb3c5581ab2fca46c6832d357.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Terminal exit 0 verified; command log SHA256 609a40116abf88ee613627b4957fd00e1a179194d01ef15d6ffdff4d7eb499f5.
- check_id: C11
  name: Trusted-base whitespace diagnostic
  command: git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: Trusted-base check reports original empty terminal category/relation columns
    in earlier citation-repair rows 889, 1339 and 1371. This batch does not change
    decisions.tsv. Current-batch default diff check passes; no clean branch-wide claim
    is made.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  locator: Complete actual forced-canary record, maintained graph, exact guarded exclusion,
    two native histories and full-regeneration diff
  summary: All three edges and the complete regenerated record were inspected. Full
    3210-record regeneration changed only the target and preserved canary bytes. Only
    causal_graphs, curation_history and the unsupported source-derived agricultural-ecosystem
    parent changed. The ENVO:00005802 parent, 96 ORGANISM assertions, source node
    ID, identity and NARROW/SEEDED status remain intact.
  accessed_at: '2026-12-10T19:56:29Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/fullTextXML
  locator: Cardinale et al., DOI 10.3390/genes11040456, PMID 32331348; original Methods
    2.1, 2.5, 2.6, Results 3.3-3.4, Table 4 and visually inspected publisher Figure
    3
  summary: The randomized four-block experiment explicitly distinguishes bulk soil
    beneath sugar beet from root-adhering rhizosphere soil. N and 0 both receive P/K
    and neither receives manure. Bulk-soil ammonium-N is higher in N than 0, with
    distinct Tukey groups; nirK/16S DNA-marker ratios are lower, also with distinct
    groups. The graph retains these parallel responses and does not assert mediation,
    pH change, significant pairwise bulk nitrate increase, enzyme activity or a named
    taxon.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: 1be39246d6a64f76812acf6171c7d8025e4cda351925c0bb6a3e77ac9186c08a
- evidence_id: E3
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7230438/supplementaryFiles
  locator: Original supplementary ZIP, member genes-11-00456-s001.pdf; Tables S1 and
    S2 on pages 5 and 6, visually inspected
  summary: Table S1 confirms the selected fertilizer contrast. Table S2 identifies
    nirK876/nirK5R qPCR primers and Bradyrhizobium japonicum standard DNA. A calibration
    organism does not establish that organism in the soil; the native gene node represents
    the assayed marker family without an exact protein reference.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: 6fc0b269c130e8c196603a2483389de4956b83bd5d48ae53801bc50319239391
- evidence_id: E4
  kind: record_content
  reference: src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; data/raw/ontology_terms.tsv
  locator: Native source path and private ingest_gold counterfactual at 4e39afbb511b8a77a1ddc13532f5c081321fbdf2
  summary: The GOLD parent path resolves to ENVO:00000077, agricultural ecosystem.
    A guarded source-specific exclusion removes this context contribution while preserving
    ENVO:00005802, bulk soil, supplied independently by the ambiguous-leaf route.
    Only parents and applied-exclusion bookkeeping change in the counterfactual; source
    attestations, category and NARROW grounding remain identical.
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
  snapshot_sha256: daaa9e1de6a1047a918ee2901c06762b89aba0c43dad16c59250c60939b1494b
- evidence_id: E5
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2408
  locator: 'New issue body and OPEN-state readback, with analogous issue #2400 reviewed
    separately'
  summary: 'Issue #2408 records the exact agricultural bulk-soil parent finding. The
    earlier forest bulk-soil issue covers different targets and remains separate.
    No existing exact-target issue was found in the bounded open/closed searches.'
  accessed_at: '2026-12-10T19:48:34Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T194834Z-agricultural-bulk-soil-causal-audit/review.yaml
  locator: Immediate predecessor F1, exact target habitatmech:GOLD.041f853bab
  summary: The exact source-parent finding is resolved by one guarded exclusion; its
    GitHub issue remains open. The assessed graph is applied without expanding its
    experimental scope.
  accessed_at: '2026-12-10T19:56:29Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified bulk-soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E2
  summary: Retain the source mint, NARROW/SEEDED lifecycle, source label and 96 ORGANISM
    assertions. The experimental source explicitly calls the compartment bulk soil;
    its operational beneath-beet sampling is retained without inventing a root-distance
    definition.
- assessment_id: A2
  area: grounding
  topic: Ecosystem context versus strict material parent
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E4
  - E5
  summary: One exact guarded GOLD contribution of ENVO:00000077 is excluded. The independent
    ENVO:00005802 parent, 96 ORGANISM assertions, the source node ID and NARROW/SEEDED
    identity remain intact.
- assessment_id: A3
  area: graph
  topic: Parallel ammonium and relative DNA-marker responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E2
  - E3
  summary: The three-edge applied graph describes N versus 0 with P/K matched and
    no manure. Four replicate plots per treatment remain distinct from pooled subsamples
    and soil compartments. The nirK node denotes the assayed gene family; calibration-standard
    identity is not promoted to native taxon or protein evidence.
findings:
- finding_id: F1
  issue_key: gold-041f853bab-agricultural-ecosystem-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Agricultural bulk soil inherits ecosystem context as a strict material superclass
  description: 'Predecessor finding: The record lists agricultural ecosystem ENVO:00000077
    as a parent alongside bulk soil ENVO:00005802. Native source-path resolution identifies
    the ecosystem contribution as GOLD landscape context. Agricultural bulk soil is
    material within an ecosystem, not a subtype of the whole ecosystem.'
  target_ids:
  - habitatmech:GOLD.041f853bab
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded source-specific parent exclusion
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: A contextual ecosystem is incorrectly represented as a strict
    material superclass.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2408
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T194834Z-agricultural-bulk-soil-causal-audit
    finding_id: F1
  disposition_reason: 'The exact GOLD.041f853bab agricultural-ecosystem parent contribution
    is excluded for the only affected predecessor target. ENVO:00005802 and all identity/source
    fields remain intact. Native canary, reproduction and affected checks passed.
    This local resolution does not close issue #2408 or waive publication prerequisites.'
actions: []
limitations:
- Same-agent assessment, not independent peer review.
- The source names the bulk compartment beneath sugar beet but does not report an
  exact root distance. Its operational sampling context remains explicit.
- Four plot replicates per treatment are not multiplied by four pooled positions or
  the paired soil compartments.
- The nirK DNA-marker ratio is not gene expression, protein identity, enzyme activity,
  nitrogen flux or absolute cell abundance. The assay standard does not establish
  Bradyrhizobium in the field samples.
- Source Table 4 does not specify whether its error terms are SD or SE. The graph
  does not assign either.
- Bulk nitrate N-versus-0 means share a Tukey group; the significant mineral-N main
  effect is not treated as proof of that pairwise contrast.
- No significant pH difference was detected; no acidification or correlation-network
  mediator is asserted.
- Selected original JATS, publisher Figure 3 and supplementary ZIP carry CC BY 4.0
  and have durable local literature imports with Drive publication pending. No shared
  status is claimed.
- Context7 returned no matching Europe PMC library. Public API endpoint documentation
  and original-byte validation supported supplementary acquisition after publisher
  access failed; no access control was bypassed.
- The source count and triad assessment does not reanalyze underlying GOLD genomes
  or establish characteristic taxa. No new definition is invented for this scoped
  parent repair.
- Trusted-base whitespace checks report preserved empty terminal fields in earlier
  citation-repair rows. No clean branch-wide result or complete publication QC is
  claimed.
- The supported experimental graph is applied; exhaustive mechanisms and whole-corpus
  scientific completion are not established.
- 'Issue #2408 remains open; this append-only observation resolves its scientific
  finding locally.'
- Exact working-tree input hashes attest the applied bytes at base ca58cca669d0e7180cbc7b6957ec5c1dd97318a0;
  these bytes were not committed at this observation. Full publication QC remains
  unavailable.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2408
- https://github.com/CultureBotAI/HabitatMech/issues/2400
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T194834Z-agricultural-bulk-soil-causal-audit
  relationship: Applies the candidate and resolves F1 for its complete predecessor
    target set
```
