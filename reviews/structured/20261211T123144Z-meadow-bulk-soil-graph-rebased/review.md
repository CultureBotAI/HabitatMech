# Meadow bulk soil: scoped graph preparation on the reconciled identity

- Review: 20261211T123144Z-meadow-bulk-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:31:44Z
- Finished UTC: 2026-12-11T12:31:44Z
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
| habitatmech:GOLD.0ecf3c076e | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml | generated | meadow bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.0ecf3c076e | Terminal exit 0 observed; all thirty affected surviving projections validate, with this target changing only in causal_graphs. |
| Current committed full quality gate | unavailable | True | habitatmech:GOLD.0ecf3c076e | The command is running at the captured commit; no terminal result has been observed for this draft. Applied candidate validation remains required after mutation. |

## Scientific And Domain Assessments

### Qualified bulk-soil material

identity: supported. Targets: habitatmech:GOLD.0ecf3c076e.

Retain the existing qualified material identity, definition and strictly broader soil parents. Preserve the current upstream attribution; no additional identity row or parent exclusion is needed.

### Fourth-week net nitrate-pool response

graph: supported. Targets: habitatmech:GOLD.0ecf3c076e.

The within-size NH4Cl comparison is supported. Root removal precedes the intervention; the graph concerns this laboratory fraction. Earlier periods and unmeasured microbial mechanisms remain outside the edge.

### Source count omission

provenance: supported. Targets: habitatmech:GOLD.0ecf3c076e.

Preserve original node 5871 with count/unit absent. Later 11 BioSamples and study contexts are not substituted or summed.

## Findings

### F3: A supported laboratory response is unrepresented

minor / open / confirmed; issue key: meadow-bulk-soil-ammonium-chloride-response.

Add only the selected ammonium-chloride effect on fourth-week net nitrate accumulation in root-removed 2-4 mm meadow-soil aggregates. Do not infer gross nitrification, microbial identity, porosity mediation or a universal temporal response.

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
| E1 | data/habitats/terrestrial/bulk_soil__ab3524d2.yaml; Whole current record and its exact frozen source attestation | supports | The current record is already defined as meadow bulk soil. Its broader material parents are ENVO:00005761, ENVO:00005802. The bare Bulk soil alias is absent and the source has an ITEM review. Its experimental graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5871", "source_label": "Bulk soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Meadow &gt; Bulk soil"}]. No taxon or environmental-parameter list is present. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=meadow%20bulk%20soil&amp;ontology=envo&amp;rows=100; Whole bounded ENVO query and native ontology terms | supports | No query results were returned; this is not exhaustive ontology absence. Bulk soil is soil not penetrated by plant root systems. Meadow ecosystem is location context rather than a broader material class; retain the qualified source mint. This earlier bounded ontology observation concerns the geographic setting term. Upstream now supplies a material parent for the source path; that current valid soil parent is retained. |
| E3 | https://doi.org/10.7717/peerj.8230; Li et al. 2020 PMID:31938575; original JATS Methods and selected Results | supports | Plant roots were removed before dry sieving and incubation. The selected 2-4 mm fraction received NH4Cl supplying 10 mg N/kg or no N addition. Three field points corresponded to laboratory replicates. Net nitrate-N concentration change over the fourth week was higher under NH4Cl. The experiment did not characterize the microbial community. |
| E4 | https://doi.org/10.7717/peerj.8230/fig-2; Original publisher Figure 2 visually inspected, especially panel H | supports | At 2-4 mm in the fourth week, NH4Cl treatment has uppercase A and the no-N control B, supporting the within-size Tukey difference at P&lt;0.05 with n=3 and SE bars. Lowercase letters compare sizes. Earlier panels do not establish a uniformly positive treatment response. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Current graph-only rebase and complete joint native projection | supports | The eight-material proof adds only causal_graphs to this and seven other already-defined records. The joint thirty-record proof also passes. For this target every current non-graph field, including source observations, definition, parents, label, status and history, remains exactly unchanged. The original four-row identity proposal is superseded by compatible upstream curation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier private identity proposal is obsolete because upstream now provides compatible material definitions and parents. Only a graph addition remains; no maintained mutation or completion credit is claimed.
- Whole target record and selected native rows read. The ignored-inclusive exact-ID search covered structured review YAML and was not a whole-repository absence claim.
- Primary publisher complete Methods, Results, Discussion and Conclusions read via Tavily. Original JATS identifiers, CC BY 4.0 permissions, complete Methods and nitrate/net-rate Results read. Original Figure 2 visually inspected. Supplementary tables and raw data were not inspected.
- Roots and stones were removed before laboratory treatment. This root-free prepared fraction is not proof that the field cores had never been penetrated by roots. No untouched-field bulk-soil mechanism is claimed.
- Three sampling points in one meadow correspond to laboratory replicates. Random soil-core collection is stated, but treatment randomization is not. Repeated weekly sampling is not independent meadow replication.
- The selected fourth-week response is not uniform across earlier intervals or every aggregate fraction. It is a net concentration-change assay, not a gross nitrification rate or direct protein activity.
- The complete NH4Cl treatment does not isolate ammonium from chloride. Porosity and oxygen explanations, microbial distributions and product-inhibition pathways remain hypotheses or associations.
- Main XML, original publisher Figure 2 and bounded OLS response have independently verified durable local library imports, each exit2/Drive pending; no source is claimed shared.
- The native fulltext ladder returned CAPTCHA HTML rather than a PDF; it was rejected without executing the challenge. Publisher PDF and inferred EuropePMC image transfers failed. Valid JATS and publisher-linked CDN image were acquired separately.
- Han2024 PMID38703845 was verified by Valency and primary publisher snippets, but the configured ladder did not obtain full text; no Elsevier key was loaded from the designated local configuration. No graph follows from that abstract.
- Yang2021 PMID34682742 was read for primary Methods and selected Results. Its bulk compartment is soil shaken from roots, and sampling retained three of four plots according to vegetation condition and rodent disturbance. It was not selected for a causal graph; no original full text was acquired.
- The bounded OLS search is not proof of exhaustive ontology absence, and one supported experiment does not complete all mechanisms of this material.
- Primary source text, figures and acquisition limitations are reused from the earlier inspected evidence with their original access times and hashes; upstream publication notes were not freshly re-reviewed. The full committed baseline quality gate is still running at draft preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123144Z-meadow-bulk-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Meadow bulk soil: scoped graph preparation on the reconciled identity'
started_at: '2026-12-11T12:31:44Z'
finished_at: '2026-12-11T12:31:44Z'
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
  - path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
    sha256: a3bec9437bc39957632d072f897e66191f135b080ba73396e51d3c795ff5f36a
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
- target_id: habitatmech:GOLD.0ecf3c076e
  path: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  label: meadow bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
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
  - habitatmech:GOLD.0ecf3c076e
  exclusions:
  - target: Other records and upstream publication notes
    reason: The joint proof checks interactions; it does not establish a fresh scientific
      review of their entire content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__ab3524d2.yaml
  locator: Whole current record and its exact frozen source attestation
  summary: 'The current record is already defined as meadow bulk soil. Its broader
    material parents are ENVO:00005761, ENVO:00005802. The bare Bulk soil alias is
    absent and the source has an ITEM review. Its experimental graph is still absent.
    Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:5871", "source_label":
    "Bulk soil", "source_path": "Environmental > Terrestrial > Soil > Meadow > Bulk
    soil"}]. No taxon or environmental-parameter list is present.'
  accessed_at: '2026-12-11T12:31:44Z'
  support: supports
  snapshot_sha256: a3bec9437bc39957632d072f897e66191f135b080ba73396e51d3c795ff5f36a
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=meadow%20bulk%20soil&ontology=envo&rows=100
  locator: Whole bounded ENVO query and native ontology terms
  summary: No query results were returned; this is not exhaustive ontology absence.
    Bulk soil is soil not penetrated by plant root systems. Meadow ecosystem is location
    context rather than a broader material class; retain the qualified source mint.
    This earlier bounded ontology observation concerns the geographic setting term.
    Upstream now supplies a material parent for the source path; that current valid
    soil parent is retained.
  accessed_at: '2026-12-11T09:17:04Z'
  support: supports
  snapshot_sha256: c4cfacca0f55d1c70d5fc2a40bdd47f4282fe05b1bd4bcb48dd0754615548f87
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.8230
  locator: Li et al. 2020 PMID:31938575; original JATS Methods and selected Results
  summary: Plant roots were removed before dry sieving and incubation. The selected
    2-4 mm fraction received NH4Cl supplying 10 mg N/kg or no N addition. Three field
    points corresponded to laboratory replicates. Net nitrate-N concentration change
    over the fourth week was higher under NH4Cl. The experiment did not characterize
    the microbial community.
  accessed_at: '2026-12-11T09:17:04Z'
  support: supports
  snapshot_sha256: e7a4079c45a74dcd7c5020cb202b2c37dbadaa2bb286172575405d077d8119a8
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.8230/fig-2
  locator: Original publisher Figure 2 visually inspected, especially panel H
  summary: At 2-4 mm in the fourth week, NH4Cl treatment has uppercase A and the no-N
    control B, supporting the within-size Tukey difference at P<0.05 with n=3 and
    SE bars. Lowercase letters compare sizes. Earlier panels do not establish a uniformly
    positive treatment response.
  accessed_at: '2026-12-11T09:17:04Z'
  support: supports
  snapshot_sha256: cd1895d4b0ff75679c28a1ccaf9a14762eb91728570cbf0ec6bde805b2f6d888
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Current graph-only rebase and complete joint native projection
  summary: The eight-material proof adds only causal_graphs to this and seven other
    already-defined records. The joint thirty-record proof also passes. For this target
    every current non-graph field, including source observations, definition, parents,
    label, status and history, remains exactly unchanged. The original four-row identity
    proposal is superseded by compatible upstream curation.
  accessed_at: '2026-12-11T12:31:44Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: meadow-bulk-soil-ammonium-chloride-response
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A supported laboratory response is unrepresented
  description: Add only the selected ammonium-chloride effect on fourth-week net nitrate
    accumulation in root-removed 2-4 mm meadow-soil aggregates. Do not infer gross
    nitrification, microbial identity, porosity mediation or a universal temporal
    response.
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Qualified identity and invalid material hierarchy are substantive
    concerns. Graph enrichment is authorized by the active goal, not a universal schema
    requirement.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: Terminal exit 0 observed; all thirty affected surviving projections validate,
    with this target changing only in causal_graphs.
- check_id: C2
  name: Current committed full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  summary: The command is running at the captured commit; no terminal result has been
    observed for this draft. Applied candidate validation remains required after mutation.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified bulk-soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified material identity, definition and strictly
    broader soil parents. Preserve the current upstream attribution; no additional
    identity row or parent exclusion is needed.
- assessment_id: A2
  area: graph
  topic: Fourth-week net nitrate-pool response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The within-size NH4Cl comparison is supported. Root removal precedes the
    intervention; the graph concerns this laboratory fraction. Earlier periods and
    unmeasured microbial mechanisms remain outside the edge.
- assessment_id: A3
  area: provenance
  topic: Source count omission
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  evidence_ids:
  - E1
  - E5
  summary: Preserve original node 5871 with count/unit absent. Later 11 BioSamples
    and study contexts are not substituted or summed.
actions:
- action_id: A1
  description: Add the previously inspected experimental graph to the current material
    owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.0ecf3c076e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__ab3524d2.yaml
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
- Whole target record and selected native rows read. The ignored-inclusive exact-ID
  search covered structured review YAML and was not a whole-repository absence claim.
- Primary publisher complete Methods, Results, Discussion and Conclusions read via
  Tavily. Original JATS identifiers, CC BY 4.0 permissions, complete Methods and nitrate/net-rate
  Results read. Original Figure 2 visually inspected. Supplementary tables and raw
  data were not inspected.
- Roots and stones were removed before laboratory treatment. This root-free prepared
  fraction is not proof that the field cores had never been penetrated by roots. No
  untouched-field bulk-soil mechanism is claimed.
- Three sampling points in one meadow correspond to laboratory replicates. Random
  soil-core collection is stated, but treatment randomization is not. Repeated weekly
  sampling is not independent meadow replication.
- The selected fourth-week response is not uniform across earlier intervals or every
  aggregate fraction. It is a net concentration-change assay, not a gross nitrification
  rate or direct protein activity.
- The complete NH4Cl treatment does not isolate ammonium from chloride. Porosity and
  oxygen explanations, microbial distributions and product-inhibition pathways remain
  hypotheses or associations.
- Main XML, original publisher Figure 2 and bounded OLS response have independently
  verified durable local library imports, each exit2/Drive pending; no source is claimed
  shared.
- The native fulltext ladder returned CAPTCHA HTML rather than a PDF; it was rejected
  without executing the challenge. Publisher PDF and inferred EuropePMC image transfers
  failed. Valid JATS and publisher-linked CDN image were acquired separately.
- Han2024 PMID38703845 was verified by Valency and primary publisher snippets, but
  the configured ladder did not obtain full text; no Elsevier key was loaded from
  the designated local configuration. No graph follows from that abstract.
- Yang2021 PMID34682742 was read for primary Methods and selected Results. Its bulk
  compartment is soil shaken from roots, and sampling retained three of four plots
  according to vegetation condition and rodent disturbance. It was not selected for
  a causal graph; no original full text was acquired.
- The bounded OLS search is not proof of exhaustive ontology absence, and one supported
  experiment does not complete all mechanisms of this material.
- Primary source text, figures and acquisition limitations are reused from the earlier
  inspected evidence with their original access times and hashes; upstream publication
  notes were not freshly re-reviewed. The full committed baseline quality gate is
  still running at draft preparation.
links:
- https://doi.org/10.7717/peerj.8230
- https://doi.org/10.7717/peerj.8230/fig-2
```
