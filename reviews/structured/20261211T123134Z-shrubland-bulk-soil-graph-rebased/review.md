# Shrubland bulk soil: scoped graph preparation on the reconciled identity

- Review: 20261211T123134Z-shrubland-bulk-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:31:34Z
- Finished UTC: 2026-12-11T12:31:34Z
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
| habitatmech:GOLD.e7de4a8838 | data/habitats/terrestrial/bulk_soil__10935218.yaml | generated | shrubland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.e7de4a8838 | Terminal exit 0 observed; all thirty affected surviving projections validate, with this target changing only in causal_graphs. |
| Current committed full quality gate | unavailable | True | habitatmech:GOLD.e7de4a8838 | The command is running at the captured commit; no terminal result has been observed for this draft. Applied candidate validation remains required after mutation. |

## Scientific And Domain Assessments

### Qualified material and geographic context

identity: supported. Targets: habitatmech:GOLD.e7de4a8838.

Retain the existing qualified material identity, definition and strictly broader soil parents. Preserve the current upstream attribution; no additional identity row or parent exclusion is needed.

### Bounded short rewetting response

graph: supported. Targets: habitatmech:GOLD.e7de4a8838.

Unsieved prepared shrubland soil was manually cleared of roots before analysis. The rewetting intervention raised water-holding capacity from 10 to 60 percent. The primary text reports a rapid respiration increase in all soils; the first-hours response is represented without a continuing-dry control or a shrub-specific significance claim.

### Original assertion semantics

provenance: supported. Targets: habitatmech:GOLD.e7de4a8838.

Original node 7810 has count and unit omitted because its inventory count is zero. Later 16 BioSamples and the captured study Gs0159120 are context, not replacement assertion counts.

## Findings

### F3: The bounded laboratory intervention response is absent

minor / open / confirmed; issue key: shrubland-bulk-soil-laboratory-response.

Add only the short rewetting response supported by the inspected original, with design and endpoint limitations explicit. Do not encode simulations, mediation, enzymes or field-scale effects.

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
| E1 | data/habitats/terrestrial/bulk_soil__10935218.yaml; Whole current record and its exact frozen source attestation | supports | The current record is already defined as shrubland bulk soil. Its broader material parents are ENVO:00005802, habitatmech:GOLD.d4baa2c1f1. The bare Bulk soil alias is absent and the source has an ITEM review. Its experimental graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:7810", "source_label": "Bulk soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Shrubland &gt; Bulk soil"}]. No taxon or environmental-parameter list is present. |
| E2 | https://www.ebi.ac.uk/ols4/api/search; Bounded ENVO query recorded in provenance | supports | The exact query for shrubland bulk soil returned zero results. ENVO:00005802 is the independent material genus; ENVO:00000300 denotes geographic context. Retain the qualified mint without asserting exhaustive ontology absence. This earlier bounded ontology observation concerns the geographic setting term. Upstream now supplies a material parent for the source path; that current valid soil parent is retained. |
| E3 | https://doi.org/10.1016/j.soilbio.2017.10.017; Inspected original Methods and measured Results | supports | Unsieved prepared shrubland soil was manually cleared of roots before analysis. The rewetting intervention raised water-holding capacity from 10 to 60 percent. The primary text reports a rapid respiration increase in all soils; the first-hours response is represented without a continuing-dry control or a shrub-specific significance claim. |
| E4 | https://doi.org/10.1016/j.soilbio.2017.10.017; Original figure visually inspected | supports | The original time-course image on page 40 shows the measured early rise. Its separate Figure S3 legend was not acquired, so no subgroup values or error-bar meaning are extracted. The textual Results supplies the all-soils scope; Figure 1 symbol definitions are not silently reused. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Current graph-only rebase and complete joint native projection | supports | The eight-material proof adds only causal_graphs to this and seven other already-defined records. The joint thirty-record proof also passes. For this target every current non-graph field, including source observations, definition, parents, label, status and history, remains exactly unchanged. The original four-row identity proposal is superseded by compatible upstream curation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier private identity proposal is obsolete because upstream now provides compatible material definitions and parents. Only a graph addition remains; no maintained mutation or completion credit is claimed.
- Whole generated record and exact captured context rows read. Exact target and DOI absence searches included ignored files but were bounded to curation/causal_graphs, reviews/structured and research/habitats.
- Original pages1,6-11,16-17,30,32,42 read; original page40 time-course image visually inspected. Tavily primary Methods, measured Results and selected Discussion/model comparisons read. Remaining original sections, raw data and separate supplementary DOCX not read. Page40 lacks its own legend in this accepted manuscript; no shrub-specific numerical estimates or error-bar meaning are inferred from it.
- Original title/authors agree with NOAA institutional repository DOI/year/volume/pages; repository SHA512 independently verified. Valency title query returned only weak alternatives, not a matching record. No PMID asserted.
- Before/after rewetting design; no continuing-dry time-matched control or random assignment reported in inspected Methods. Limit graph to the short observed laboratory response; do not claim a randomized treatment effect or a shrub-specific P value.
- FigureS3 time course was visually read but its separate legend was not acquired. Do not borrow Figure1 symbol definitions to invent subgroup estimates.
- Microbial biomass/activity estimates use kinetic fits to substrate-induced respiration. Dormancy interventions and five-year outcomes are model simulations; no dormancy mediation, taxon or enzyme edge.
- The Methods example says grassland soil from Indiana despite site description/Table1 assigning shrubland. Retain this wording inconsistency as a limitation; the graph includes only the explicitly described shrubland study subset, without treating that example as another sampled habitat.
- Root removal supports prepared laboratory bulk soil; it does not establish that field cores had never contained roots.
- NOAA accepted manuscript accessed under government retained license; page states copyright owners retain redistribution rights. Keep original private and unregistered; no upload attempted or permission question needed.
- Library publication is not assumed: inspect the separate terminal receipts. Bounded ontology search does not establish exhaustive absence, and one laboratory response is not complete mechanism coverage.
- Primary source text, figures and acquisition limitations are reused from the earlier inspected evidence with their original access times and hashes; upstream publication notes were not freshly re-reviewed. The full committed baseline quality gate is still running at draft preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123134Z-shrubland-bulk-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Shrubland bulk soil: scoped graph preparation on the reconciled identity'
started_at: '2026-12-11T12:31:34Z'
finished_at: '2026-12-11T12:31:34Z'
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
  - path: data/habitats/terrestrial/bulk_soil__10935218.yaml
    sha256: efd44a37b7941835c069c8e01582a6269bd5f53927e45b29921352368ceba4e7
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
- target_id: habitatmech:GOLD.e7de4a8838
  path: data/habitats/terrestrial/bulk_soil__10935218.yaml
  label: shrubland bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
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
  - habitatmech:GOLD.e7de4a8838
  exclusions:
  - target: Other records and upstream publication notes
    reason: The joint proof checks interactions; it does not establish a fresh scientific
      review of their entire content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__10935218.yaml
  locator: Whole current record and its exact frozen source attestation
  summary: 'The current record is already defined as shrubland bulk soil. Its broader
    material parents are ENVO:00005802, habitatmech:GOLD.d4baa2c1f1. The bare Bulk
    soil alias is absent and the source has an ITEM review. Its experimental graph
    is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:7810",
    "source_label": "Bulk soil", "source_path": "Environmental > Terrestrial > Soil
    > Shrubland > Bulk soil"}]. No taxon or environmental-parameter list is present.'
  accessed_at: '2026-12-11T12:31:34Z'
  support: supports
  snapshot_sha256: efd44a37b7941835c069c8e01582a6269bd5f53927e45b29921352368ceba4e7
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search
  locator: Bounded ENVO query recorded in provenance
  summary: The exact query for shrubland bulk soil returned zero results. ENVO:00005802
    is the independent material genus; ENVO:00000300 denotes geographic context. Retain
    the qualified mint without asserting exhaustive ontology absence. This earlier
    bounded ontology observation concerns the geographic setting term. Upstream now
    supplies a material parent for the source path; that current valid soil parent
    is retained.
  accessed_at: '2026-12-11T09:37:09Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.10.017
  locator: Inspected original Methods and measured Results
  summary: Unsieved prepared shrubland soil was manually cleared of roots before analysis.
    The rewetting intervention raised water-holding capacity from 10 to 60 percent.
    The primary text reports a rapid respiration increase in all soils; the first-hours
    response is represented without a continuing-dry control or a shrub-specific significance
    claim.
  accessed_at: '2026-12-11T09:37:09Z'
  support: supports
  snapshot_sha256: 2a6aad6563e0941d77f499d276fb258a10f108c8955bbbfab38c68b3750d0e5b
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2017.10.017
  locator: Original figure visually inspected
  summary: The original time-course image on page 40 shows the measured early rise.
    Its separate Figure S3 legend was not acquired, so no subgroup values or error-bar
    meaning are extracted. The textual Results supplies the all-soils scope; Figure
    1 symbol definitions are not silently reused.
  accessed_at: '2026-12-11T09:37:09Z'
  support: supports
  snapshot_sha256: 851b635066bbc2fd40f4cd09aee40b3b86c71acecb219432d8e45cf0c10e61b3
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Current graph-only rebase and complete joint native projection
  summary: The eight-material proof adds only causal_graphs to this and seven other
    already-defined records. The joint thirty-record proof also passes. For this target
    every current non-graph field, including source observations, definition, parents,
    label, status and history, remains exactly unchanged. The original four-row identity
    proposal is superseded by compatible upstream curation.
  accessed_at: '2026-12-11T12:31:34Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: shrubland-bulk-soil-laboratory-response
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The bounded laboratory intervention response is absent
  description: Add only the short rewetting response supported by the inspected original,
    with design and endpoint limitations explicit. Do not encode simulations, mediation,
    enzymes or field-scale effects.
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Identity and hierarchy affect the material record; the scoped
    graph is authorized enrichment.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: Terminal exit 0 observed; all thirty affected surviving projections validate,
    with this target changing only in causal_graphs.
- check_id: C2
  name: Current committed full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  summary: The command is running at the captured commit; no terminal result has been
    observed for this draft. Applied candidate validation remains required after mutation.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified material and geographic context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified material identity, definition and strictly
    broader soil parents. Preserve the current upstream attribution; no additional
    identity row or parent exclusion is needed.
- assessment_id: A2
  area: graph
  topic: Bounded short rewetting response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Unsieved prepared shrubland soil was manually cleared of roots before analysis.
    The rewetting intervention raised water-holding capacity from 10 to 60 percent.
    The primary text reports a rapid respiration increase in all soils; the first-hours
    response is represented without a continuing-dry control or a shrub-specific significance
    claim.
- assessment_id: A3
  area: provenance
  topic: Original assertion semantics
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  evidence_ids:
  - E1
  - E5
  summary: Original node 7810 has count and unit omitted because its inventory count
    is zero. Later 16 BioSamples and the captured study Gs0159120 are context, not
    replacement assertion counts.
actions:
- action_id: A1
  description: Add the previously inspected experimental graph to the current material
    owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.e7de4a8838
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__10935218.yaml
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
- Whole generated record and exact captured context rows read. Exact target and DOI
  absence searches included ignored files but were bounded to curation/causal_graphs,
  reviews/structured and research/habitats.
- Original pages1,6-11,16-17,30,32,42 read; original page40 time-course image visually
  inspected. Tavily primary Methods, measured Results and selected Discussion/model
  comparisons read. Remaining original sections, raw data and separate supplementary
  DOCX not read. Page40 lacks its own legend in this accepted manuscript; no shrub-specific
  numerical estimates or error-bar meaning are inferred from it.
- Original title/authors agree with NOAA institutional repository DOI/year/volume/pages;
  repository SHA512 independently verified. Valency title query returned only weak
  alternatives, not a matching record. No PMID asserted.
- Before/after rewetting design; no continuing-dry time-matched control or random
  assignment reported in inspected Methods. Limit graph to the short observed laboratory
  response; do not claim a randomized treatment effect or a shrub-specific P value.
- FigureS3 time course was visually read but its separate legend was not acquired.
  Do not borrow Figure1 symbol definitions to invent subgroup estimates.
- Microbial biomass/activity estimates use kinetic fits to substrate-induced respiration.
  Dormancy interventions and five-year outcomes are model simulations; no dormancy
  mediation, taxon or enzyme edge.
- The Methods example says grassland soil from Indiana despite site description/Table1
  assigning shrubland. Retain this wording inconsistency as a limitation; the graph
  includes only the explicitly described shrubland study subset, without treating
  that example as another sampled habitat.
- Root removal supports prepared laboratory bulk soil; it does not establish that
  field cores had never contained roots.
- NOAA accepted manuscript accessed under government retained license; page states
  copyright owners retain redistribution rights. Keep original private and unregistered;
  no upload attempted or permission question needed.
- 'Library publication is not assumed: inspect the separate terminal receipts. Bounded
  ontology search does not establish exhaustive absence, and one laboratory response
  is not complete mechanism coverage.'
- Primary source text, figures and acquisition limitations are reused from the earlier
  inspected evidence with their original access times and hashes; upstream publication
  notes were not freshly re-reviewed. The full committed baseline quality gate is
  still running at draft preparation.
links:
- https://doi.org/10.1016/j.soilbio.2017.10.017
```
