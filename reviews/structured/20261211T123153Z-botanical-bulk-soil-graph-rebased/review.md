# Botanical garden bulk soil: scoped graph preparation on the reconciled identity

- Review: 20261211T123153Z-botanical-bulk-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:31:53Z
- Finished UTC: 2026-12-11T12:31:53Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current qualified material identity and broader soil parents are supported. The previously inspected laboratory response is still missing from the graph. Add that bounded experiment while preserving all existing non-graph content and upstream provenance.

## Scope And Provenance

Whole current record, retained native source semantics, compatible material identity, and the previously inspected primary experiment.

Selection: One of six already-defined bulk-soil owners in the proven thirty-record graph batch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4a93adc46e | data/habitats/terrestrial/bulk_soil__72bc946c.yaml | generated | botanical garden bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.4a93adc46e | Terminal exit 0 observed; all thirty affected surviving projections validate, with this target changing only in causal_graphs. |
| Current committed full quality gate | unavailable | True | habitatmech:GOLD.4a93adc46e | The command is running at the captured commit; no terminal result has been observed for this draft. Applied candidate validation remains required after mutation. |

## Scientific And Domain Assessments

### Material genus and location qualifier

identity: supported. Targets: habitatmech:GOLD.4a93adc46e.

Retain the existing qualified material identity, definition and strictly broader soil parents. Preserve the current upstream attribution; no additional identity row or parent exclusion is needed.

### Complete inoculum effect before planting

graph: supported. Targets: habitatmech:GOLD.4a93adc46e.

A treatment-to-community-composition edge is supported for the two complete preparations. Bacterial carryover, unreported first-experiment randomization and unestablished pairwise permutation restrictions limit isolated causal attribution and generalization.

### Original versus later source counts

provenance: supported. Targets: habitatmech:GOLD.4a93adc46e.

Keep the original 1 ORGANISM count and node 5867. Later six-BioSample context does not replace it or identify the study as an original GOLD member.

## Findings

### F3: A supported scoped inoculum comparison is not represented

minor / open / confirmed; issue key: botanical-garden-bulk-soil-inoculum-graph.

Add the reviewed three-node/two-edge laboratory graph for P33 versus P147 complete inoculum preparations and the day 9 community-profile response. Unequal bacterial carryover prevents attributing the effect solely to protist identity or grazing. Do not include plant growth, alpha diversity, absolute bacterial abundance or results from the separate greenhouse experiment.

## Recommended Actions And Acceptance Checks

### A1

Add the previously inspected experimental graph to the current material owner.

- Preserve all current non-graph fields and the complete frozen source observations.
- Record one actual ADD_CAUSAL_GRAPH event and one append-only session history; inspect the complete forced canary.
- Retain every primary-source design, intervention, endpoint and inference limitation stated in this assessment and the candidate graph.
- Apply as part of the proven thirty-record batch; run required strict, causal, ontology, evidence, history, reproduction, site and full quality gates, then save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__72bc946c.yaml; Whole current record and its exact frozen source attestation | supports | The current record is already defined as botanical garden bulk soil. Its broader material parents are ENVO:00005802, habitatmech:GOLD.d47196cd59. The bare Bulk soil alias is absent and the source has an ITEM review. Its experimental graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5867", "source_label": "Bulk soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Botanical garden &gt; Bulk soil", "assertion_count": 1, "assertion_unit": "ORGANISM"}]. No taxon or environmental-parameter list is present. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=botanical%20garden%20bulk%20soil&amp;ontology=envo&amp;rows=100; Whole bounded current ENVO response; native bulk-soil and garden ontology rows | supports | The query returns no results, without proving exhaustive ontology absence. Native bulk soil is soil not penetrated by plant root systems; botanical garden is a place. A garden is context, not a material superclass. Keep the qualified mint under bulk soil. This earlier bounded ontology observation concerns the geographic setting term. Upstream now supplies a material parent for the source path; that current valid soil parent is retained. |
| E3 | https://doi.org/10.1128/aem.00240-25; Amacker et al. 2025 PMID:40162835; original first-experiment Methods and pre-plant pairwise Results; PDF pages 5, 6, 11 and 12 | supports | Garden sandy soil was irradiated and reconstituted with a filtered microbial community. The selected endpoint is nine days after complete P33/P147 inoculum application, before seedlings at day 21. Main Results report a pre-plant Bray-Curtis difference F(1,23)=1.991, BH-adjusted P=0.021. The first experiment distributes thirteen pots per treatment among eight boxes, but does not explicitly report random allocation. Do not transfer harvest diversity or plant endpoints. |
| E4 | https://doi.org/10.1128/aem.00240-25.SuF2; Original supplemental Tables S1 and S5, read completely from DOCX XML | supports | P33 and P147 each have 6.09e3 active individuals/mL and zero cysts, but carry 8.65e5 versus 1.74e6 bacterial CFU/mL. Table S5 reports pre-plant treatment Bray-Curtis F(6,76)=1.213, P=0.014, after box; pre-plant abundance and alpha-diversity treatment tests are not significant. These data support complete-preparation scope and prevent isolated-protist, grazing or diversity-increase claims. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Current graph-only rebase and complete joint native projection | supports | The eight-material proof adds only causal_graphs to this and seven other already-defined records. The joint thirty-record proof also passes. For this target every current non-graph field, including source observations, definition, parents, label, status and history, remains exactly unchanged. The original four-row identity proposal is superseded by compatible upstream curation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier private identity proposal is obsolete because upstream now provides compatible material definitions and parents. Only a graph addition remains; no maintained mutation or completion credit is claimed.
- Complete exact target and selected native rows read; other bulk soils were discovery context only. Exact ignored-inclusive search over structured review YAML found no target-ID match, a bounded database search rather than a whole-repository absence claim.
- Primary PMC Methods, Results and Discussion read. Original PDF identity/license, first-experiment Methods, sampling continuation, first-experiment Results and main Table 1 read; original pages 5 and 12 visually inspected. Full bibliography and all later experimental figures were not reviewed.
- Original supplemental captions and complete Tables S1/S5 read from DOCX XML. Other supplemental table data and figures were not reviewed. Main Figure 1/Table 1 concern harvest and do not supply the selected pre-plant endpoint.
- Thirteen pots per treatment is the reported design count; pairwise analysis degrees of freedom are retained without inventing a final sample count. Random assignment and pairwise permutation restrictions are not established for the first experiment. No dispersion-only explanation was tested here.
- The CC BY 4.0 main PDF is durably registered with an independently verified object; its recorded Drive publication attempt is pending. Supplemental rights are distinct in the publisher notice; the DOCX and archive remain private, with no upload attempted.
- The first native full-text ladder response was challenge HTML and was rejected. The validated original came from the university repository; the supplement came from the Europe PMC supplementary archive. Neither transport success nor abstract phrasing was treated as scientific validation.
- The bounded ontology query does not prove that no exact term exists anywhere. The selected experiment supplies an example-specific graph, not complete mechanistic coverage of every botanical-garden bulk soil.
- Primary source text, figures and acquisition limitations are reused from the earlier inspected evidence with their original access times and hashes; upstream publication notes were not freshly re-reviewed. The full committed baseline quality gate is still running at draft preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123153Z-botanical-bulk-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Botanical garden bulk soil: scoped graph preparation on the reconciled identity'
started_at: '2026-12-11T12:31:53Z'
finished_at: '2026-12-11T12:31:53Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The current qualified material identity and broader soil parents are supported.
  The previously inspected laboratory response is still missing from the graph. Add
  that bounded experiment while preserving all existing non-graph content and upstream
  provenance.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
    sha256: 261146c6354986e0a5785323a7bd96372932cd0ddc14e248a0d64c13d31a3cf4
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.4a93adc46e
  path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  label: botanical garden bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Proposed scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing upstream material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Existing source identity and review
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source observations
scope:
  description: Whole current record, retained native source semantics, compatible
    material identity, and the previously inspected primary experiment.
  selection: One of six already-defined bulk-soil owners in the proven thirty-record
    graph batch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4a93adc46e
  exclusions:
  - target: Other records and upstream publication notes
    reason: The joint proof checks interactions; it does not establish a fresh scientific
      review of their entire content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  locator: Whole current record and its exact frozen source attestation
  summary: 'The current record is already defined as botanical garden bulk soil. Its
    broader material parents are ENVO:00005802, habitatmech:GOLD.d47196cd59. The bare
    Bulk soil alias is absent and the source has an ITEM review. Its experimental
    graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5867",
    "source_label": "Bulk soil", "source_path": "Environmental > Terrestrial > Soil
    > Botanical garden > Bulk soil", "assertion_count": 1, "assertion_unit": "ORGANISM"}].
    No taxon or environmental-parameter list is present.'
  accessed_at: '2026-12-11T12:31:53Z'
  support: supports
  snapshot_sha256: 261146c6354986e0a5785323a7bd96372932cd0ddc14e248a0d64c13d31a3cf4
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=botanical%20garden%20bulk%20soil&ontology=envo&rows=100
  locator: Whole bounded current ENVO response; native bulk-soil and garden ontology
    rows
  summary: The query returns no results, without proving exhaustive ontology absence.
    Native bulk soil is soil not penetrated by plant root systems; botanical garden
    is a place. A garden is context, not a material superclass. Keep the qualified
    mint under bulk soil. This earlier bounded ontology observation concerns the geographic
    setting term. Upstream now supplies a material parent for the source path; that
    current valid soil parent is retained.
  accessed_at: '2026-12-11T08:58:58Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00240-25
  locator: Amacker et al. 2025 PMID:40162835; original first-experiment Methods and
    pre-plant pairwise Results; PDF pages 5, 6, 11 and 12
  summary: Garden sandy soil was irradiated and reconstituted with a filtered microbial
    community. The selected endpoint is nine days after complete P33/P147 inoculum
    application, before seedlings at day 21. Main Results report a pre-plant Bray-Curtis
    difference F(1,23)=1.991, BH-adjusted P=0.021. The first experiment distributes
    thirteen pots per treatment among eight boxes, but does not explicitly report
    random allocation. Do not transfer harvest diversity or plant endpoints.
  accessed_at: '2026-12-11T08:58:58Z'
  support: supports
  snapshot_sha256: 7b1bdf4f4cc18658eb9342250fa66618530e5fcbbba06bcb25622aae60d25fee
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/aem.00240-25.SuF2
  locator: Original supplemental Tables S1 and S5, read completely from DOCX XML
  summary: P33 and P147 each have 6.09e3 active individuals/mL and zero cysts, but
    carry 8.65e5 versus 1.74e6 bacterial CFU/mL. Table S5 reports pre-plant treatment
    Bray-Curtis F(6,76)=1.213, P=0.014, after box; pre-plant abundance and alpha-diversity
    treatment tests are not significant. These data support complete-preparation scope
    and prevent isolated-protist, grazing or diversity-increase claims.
  accessed_at: '2026-12-11T08:58:58Z'
  support: supports
  snapshot_sha256: 7b9742b31d9be0c977b48df95f6c7153098ad751ec14f557e026b8345fb7962b
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Current graph-only rebase and complete joint native projection
  summary: The eight-material proof adds only causal_graphs to this and seven other
    already-defined records. The joint thirty-record proof also passes. For this target
    every current non-graph field, including source observations, definition, parents,
    label, status and history, remains exactly unchanged. The original four-row identity
    proposal is superseded by compatible upstream curation.
  accessed_at: '2026-12-11T12:31:53Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: botanical-garden-bulk-soil-inoculum-graph
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A supported scoped inoculum comparison is not represented
  description: Add the reviewed three-node/two-edge laboratory graph for P33 versus
    P147 complete inoculum preparations and the day 9 community-profile response.
    Unequal bacterial carryover prevents attributing the effect solely to protist
    identity or grazing. Do not include plant growth, alpha diversity, absolute bacterial
    abundance or results from the separate greenhouse experiment.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Identity and non-broader parent assertions are material curation
    concerns. The scoped graph addition is an enrichment required by the active goal,
    not a universal schema requirement.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: Terminal exit 0 observed; all thirty affected surviving projections validate,
    with this target changing only in causal_graphs.
- check_id: C2
  name: Current committed full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The command is running at the captured commit; no terminal result has been
    observed for this draft. Applied candidate validation remains required after mutation.
assessments:
- assessment_id: A1
  area: identity
  topic: Material genus and location qualifier
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified material identity, definition and strictly
    broader soil parents. Preserve the current upstream attribution; no additional
    identity row or parent exclusion is needed.
- assessment_id: A2
  area: graph
  topic: Complete inoculum effect before planting
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E3
  - E4
  - E5
  summary: A treatment-to-community-composition edge is supported for the two complete
    preparations. Bacterial carryover, unreported first-experiment randomization and
    unestablished pairwise permutation restrictions limit isolated causal attribution
    and generalization.
- assessment_id: A3
  area: provenance
  topic: Original versus later source counts
  outcome: supported
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E1
  - E5
  summary: Keep the original 1 ORGANISM count and node 5867. Later six-BioSample context
    does not replace it or identify the study as an original GOLD member.
actions:
- action_id: A1
  description: Add the previously inspected experimental graph to the current material
    owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all current non-graph fields and the complete frozen source observations.
  - Record one actual ADD_CAUSAL_GRAPH event and one append-only session history;
    inspect the complete forced canary.
  - Retain every primary-source design, intervention, endpoint and inference limitation
    stated in this assessment and the candidate graph.
  - Apply as part of the proven thirty-record batch; run required strict, causal,
    ontology, evidence, history, reproduction, site and full quality gates, then save
    a linked applied assessment.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier
  private identity proposal is obsolete because upstream now provides compatible material
  definitions and parents. Only a graph addition remains; no maintained mutation or
  completion credit is claimed.
- Complete exact target and selected native rows read; other bulk soils were discovery
  context only. Exact ignored-inclusive search over structured review YAML found no
  target-ID match, a bounded database search rather than a whole-repository absence
  claim.
- Primary PMC Methods, Results and Discussion read. Original PDF identity/license,
  first-experiment Methods, sampling continuation, first-experiment Results and main
  Table 1 read; original pages 5 and 12 visually inspected. Full bibliography and
  all later experimental figures were not reviewed.
- Original supplemental captions and complete Tables S1/S5 read from DOCX XML. Other
  supplemental table data and figures were not reviewed. Main Figure 1/Table 1 concern
  harvest and do not supply the selected pre-plant endpoint.
- Thirteen pots per treatment is the reported design count; pairwise analysis degrees
  of freedom are retained without inventing a final sample count. Random assignment
  and pairwise permutation restrictions are not established for the first experiment.
  No dispersion-only explanation was tested here.
- The CC BY 4.0 main PDF is durably registered with an independently verified object;
  its recorded Drive publication attempt is pending. Supplemental rights are distinct
  in the publisher notice; the DOCX and archive remain private, with no upload attempted.
- The first native full-text ladder response was challenge HTML and was rejected.
  The validated original came from the university repository; the supplement came
  from the Europe PMC supplementary archive. Neither transport success nor abstract
  phrasing was treated as scientific validation.
- The bounded ontology query does not prove that no exact term exists anywhere. The
  selected experiment supplies an example-specific graph, not complete mechanistic
  coverage of every botanical-garden bulk soil.
- Primary source text, figures and acquisition limitations are reused from the earlier
  inspected evidence with their original access times and hashes; upstream publication
  notes were not freshly re-reviewed. The full committed baseline quality gate is
  still running at draft preparation.
links:
- https://doi.org/10.1128/aem.00240-25
- https://doi.org/10.1128/aem.00240-25.SuF2
```
