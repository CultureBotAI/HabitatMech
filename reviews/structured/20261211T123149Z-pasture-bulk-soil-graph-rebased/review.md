# Pasture bulk soil: scoped graph preparation on the reconciled identity

- Review: 20261211T123149Z-pasture-bulk-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:31:49Z
- Finished UTC: 2026-12-11T12:31:49Z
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
| habitatmech:GOLD.3f7014837a | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml | generated | pasture bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | habitatmech:GOLD.3f7014837a | Terminal exit 0 observed; all thirty affected surviving projections validate, with this target changing only in causal_graphs. |
| Current committed full quality gate | unavailable | True | habitatmech:GOLD.3f7014837a | The command is running at the captured commit; no terminal result has been observed for this draft. Applied candidate validation remains required after mutation. |

## Scientific And Domain Assessments

### Qualified pasture soil material

identity: supported. Targets: habitatmech:GOLD.3f7014837a.

Retain the existing qualified material identity, definition and strictly broader soil parents. Preserve the current upstream attribution; no additional identity row or parent exclusion is needed.

### Substrate carbon fate in plant-free soil

graph: supported. Targets: habitatmech:GOLD.3f7014837a.

Original isotope Methods and Figure 2a support the carbon-fate edge. The killed strain is an amendment, not a living occupant; historical management and field root-zone results are outside the graph.

### Zero-count original source

provenance: supported. Targets: habitatmech:GOLD.3f7014837a.

Preserve gold.ecosystem:8078 and omitted count/unit. Parent-level or unrelated study contexts do not become leaf assertions.

## Findings

### F3: A supported laboratory carbon-tracer response is absent

minor / open / confirmed; issue key: pasture-bulk-soil-necromass-carbon-fate.

Add the killed-necromass carbon-to-CO2 path in the plant-free laboratory incubation. Avoid management causality, active E. coli occupancy, enzyme attribution, nitrogen-gas claims or permanent carbon stabilization.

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
| E1 | data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml; Whole current record and its exact frozen source attestation | supports | The current record is already defined as pasture bulk soil. Its broader material parents are ENVO:00005773, ENVO:00005802. The bare Bulk soil alias is absent and the source has an ITEM review. Its experimental graph is still absent. Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:8078", "source_label": "Bulk soil", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Pasture &gt; Bulk soil"}]. No taxon or environmental-parameter list is present. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=pasture%20bulk%20soil&amp;ontology=envo&amp;rows=100; Whole bounded ENVO query and native terms | supports | The bounded query returned no result. Bulk soil is the independent material genus; pasture ENVO:00000266 is a grazed ecosystem. Retain the source-qualified mint, without claiming exhaustive ontology absence. This earlier bounded ontology observation concerns the geographic setting term. Upstream now supplies a material parent for the source path; that current valid soil parent is retained. |
| E3 | https://doi.org/10.1038/s43247-022-00439-0; Buckeridge et al. 2022; original PDF Methods pp. 8-9, lab Results pp. 3-4 and selected pp. 5-6 | supports | Plant-free laboratory soils from two pastures received labelled killed E. coli necromass at 5.34 mg C/g and 1.55 mg N/g. Jars contained 140 g dry-equivalent soil at 60% water-holding capacity and 15 C for 349 days. Isotopic mixing with no-addition controls traced substrate carbon into headspace CO2. Original pp. 5-6 explicitly distinguish plant-free lab incubations from field root-zone processes. |
| E4 | https://doi.org/10.1038/s43247-022-00439-0; Original Figure 2a p. 4 visually inspected; Figure 2b excluded | supports | Figure 2a shows positive cumulative recovery of added necromass carbon as CO2 with n=5 plot-level replicates and SE. This supports carbon fate without selecting a management or residue-type significance contrast. Figure 2b has an axis/caption unit discrepancy; no nitrogen-gas edge is selected. |
| E5 | .temp/soil-causal-20261210/material-eight-rebased-proof.json; Current graph-only rebase and complete joint native projection | supports | The eight-material proof adds only causal_graphs to this and seven other already-defined records. The joint thirty-record proof also passes. For this target every current non-graph field, including source observations, definition, parents, label, status and history, remains exactly unchanged. The original four-row identity proposal is superseded by compatible upstream curation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. The earlier private identity proposal is obsolete because upstream now provides compatible material definitions and parents. Only a graph addition remains; no maintained mutation or completion credit is claimed.
- Whole generated target and selected context rows read. The exact-ID structured-review absence search included ignored files but was bounded to that directory.
- Original PDF pages 1, 3, 4, 8, 9 and 10 text read, plus selected page 5 opening and page 6 plant-free contrast paragraphs. Pages 4 and 8 visually inspected. Primary-page complete Methods and selected Results/Discussion read via Tavily; remaining original Discussion, supplementary tables and raw data not fully assessed.
- The lab is explicitly plant-free and sieved; hand root-removal was not stated. Original field cores and field root-mat experiments are not asserted to be root-free bulk soil.
- Two adjacent historically managed pastures are observational management contexts. Five plots per field and repeated headspace dates do not supply independent pasture-level management replication. Treatment randomization was not specified.
- E. coli necromass was autoclaved twice; this killed substrate does not establish live occupancy or active proteins. Isotopic recovery resolves carbon provenance without identifying intermediate pathways or excluding every abiotic contribution.
- Figure 2b axis/caption disagree about nitrogen units. It is excluded; no nitrogen-gas edge or numeric nitrogen recovery is asserted. Carbon Figure 2a has its own explicit cumulative-percent axis.
- Substrates were equal-C but unequal-N additions. No residue-complexity mechanism, management effect or permanent mineral-associated carbon persistence is inferred.
- The CC BY 4.0 PDF has an independently verified durable library import, exit 2 / Drive pending. The OLS response registration has a separate receipt; do not assume publication succeeded.
- Valency title search returned weak alternatives rather than an exact match; original publisher DOI/title/authors establish identity.
- The 2007 respiration lead DOI 10.1080/00288230709510300 yielded a primary search snippet describing root removal; Tavily/web full extraction failed and native OpenAlex PDF retrieval returned 403. No original was acquired and no edge uses that lead.
- This bounded ontology query is not exhaustive absence, and one tracer experiment does not establish every mechanism of the habitat.
- Primary source text, figures and acquisition limitations are reused from the earlier inspected evidence with their original access times and hashes; upstream publication notes were not freshly re-reviewed. The full committed baseline quality gate is still running at draft preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123149Z-pasture-bulk-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Pasture bulk soil: scoped graph preparation on the reconciled identity'
started_at: '2026-12-11T12:31:49Z'
finished_at: '2026-12-11T12:31:49Z'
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
  - path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
    sha256: 85bf4e4507dccba58a92f92025cd39a954ee5fdf2aedc672428ede01ab638232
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
- target_id: habitatmech:GOLD.3f7014837a
  path: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  label: pasture bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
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
  - habitatmech:GOLD.3f7014837a
  exclusions:
  - target: Other records and upstream publication notes
    reason: The joint proof checks interactions; it does not establish a fresh scientific
      review of their entire content.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__a7f51ed8.yaml
  locator: Whole current record and its exact frozen source attestation
  summary: 'The current record is already defined as pasture bulk soil. Its broader
    material parents are ENVO:00005773, ENVO:00005802. The bare Bulk soil alias is
    absent and the source has an ITEM review. Its experimental graph is still absent.
    Frozen observations: [{"source": "GOLD", "source_id": "gold.ecosystem:8078", "source_label":
    "Bulk soil", "source_path": "Environmental > Terrestrial > Soil > Pasture > Bulk
    soil"}]. No taxon or environmental-parameter list is present.'
  accessed_at: '2026-12-11T12:31:49Z'
  support: supports
  snapshot_sha256: 85bf4e4507dccba58a92f92025cd39a954ee5fdf2aedc672428ede01ab638232
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=pasture%20bulk%20soil&ontology=envo&rows=100
  locator: Whole bounded ENVO query and native terms
  summary: The bounded query returned no result. Bulk soil is the independent material
    genus; pasture ENVO:00000266 is a grazed ecosystem. Retain the source-qualified
    mint, without claiming exhaustive ontology absence. This earlier bounded ontology
    observation concerns the geographic setting term. Upstream now supplies a material
    parent for the source path; that current valid soil parent is retained.
  accessed_at: '2026-12-11T09:23:21Z'
  support: supports
  snapshot_sha256: 8d33fdeb26a2d16294a3c5f4a7f444578bb462aa6036d45a15e9bfadfe47fbd2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s43247-022-00439-0
  locator: Buckeridge et al. 2022; original PDF Methods pp. 8-9, lab Results pp. 3-4
    and selected pp. 5-6
  summary: Plant-free laboratory soils from two pastures received labelled killed
    E. coli necromass at 5.34 mg C/g and 1.55 mg N/g. Jars contained 140 g dry-equivalent
    soil at 60% water-holding capacity and 15 C for 349 days. Isotopic mixing with
    no-addition controls traced substrate carbon into headspace CO2. Original pp.
    5-6 explicitly distinguish plant-free lab incubations from field root-zone processes.
  accessed_at: '2026-12-11T09:23:21Z'
  support: supports
  snapshot_sha256: 836baa14c07a04fd71b88b62f32624290925e78ac22a766d3dc65f55e7875668
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s43247-022-00439-0
  locator: Original Figure 2a p. 4 visually inspected; Figure 2b excluded
  summary: Figure 2a shows positive cumulative recovery of added necromass carbon
    as CO2 with n=5 plot-level replicates and SE. This supports carbon fate without
    selecting a management or residue-type significance contrast. Figure 2b has an
    axis/caption unit discrepancy; no nitrogen-gas edge is selected.
  accessed_at: '2026-12-11T09:23:21Z'
  support: supports
  snapshot_sha256: 61135986e365e48948b3475ad2bce74eb1371007e332c1d26158d0d9d262c48c
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/material-eight-rebased-proof.json
  locator: Current graph-only rebase and complete joint native projection
  summary: The eight-material proof adds only causal_graphs to this and seven other
    already-defined records. The joint thirty-record proof also passes. For this target
    every current non-graph field, including source observations, definition, parents,
    label, status and history, remains exactly unchanged. The original four-row identity
    proposal is superseded by compatible upstream curation.
  accessed_at: '2026-12-11T12:31:49Z'
  support: supports
  snapshot_sha256: f37611ba6614da548ef53fa7e133886c642b3297e8ec1e01cb12f40d23921cbc
findings:
- finding_id: F3
  issue_key: pasture-bulk-soil-necromass-carbon-fate
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: A supported laboratory carbon-tracer response is absent
  description: Add the killed-necromass carbon-to-CO2 path in the plant-free laboratory
    incubation. Avoid management causality, active E. coli occupancy, enzyme attribution,
    nitrogen-gas claims or permanent carbon stabilization.
  target_ids:
  - habitatmech:GOLD.3f7014837a
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Identity and material hierarchy are substantive concerns;
    graph addition is authorized scoped enrichment.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: Terminal exit 0 observed; all thirty affected surviving projections validate,
    with this target changing only in causal_graphs.
- check_id: C2
  name: Current committed full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.3f7014837a
  summary: The command is running at the captured commit; no terminal result has been
    observed for this draft. Applied candidate validation remains required after mutation.
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified pasture soil material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Retain the existing qualified material identity, definition and strictly
    broader soil parents. Preserve the current upstream attribution; no additional
    identity row or parent exclusion is needed.
- assessment_id: A2
  area: graph
  topic: Substrate carbon fate in plant-free soil
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Original isotope Methods and Figure 2a support the carbon-fate edge. The
    killed strain is an amendment, not a living occupant; historical management and
    field root-zone results are outside the graph.
- assessment_id: A3
  area: provenance
  topic: Zero-count original source
  outcome: supported
  target_ids:
  - habitatmech:GOLD.3f7014837a
  evidence_ids:
  - E1
  - E5
  summary: Preserve gold.ecosystem:8078 and omitted count/unit. Parent-level or unrelated
    study contexts do not become leaf assertions.
actions:
- action_id: A1
  description: Add the previously inspected experimental graph to the current material
    owner.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.3f7014837a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__a7f51ed8.yaml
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
- Whole generated target and selected context rows read. The exact-ID structured-review
  absence search included ignored files but was bounded to that directory.
- Original PDF pages 1, 3, 4, 8, 9 and 10 text read, plus selected page 5 opening
  and page 6 plant-free contrast paragraphs. Pages 4 and 8 visually inspected. Primary-page
  complete Methods and selected Results/Discussion read via Tavily; remaining original
  Discussion, supplementary tables and raw data not fully assessed.
- The lab is explicitly plant-free and sieved; hand root-removal was not stated. Original
  field cores and field root-mat experiments are not asserted to be root-free bulk
  soil.
- Two adjacent historically managed pastures are observational management contexts.
  Five plots per field and repeated headspace dates do not supply independent pasture-level
  management replication. Treatment randomization was not specified.
- E. coli necromass was autoclaved twice; this killed substrate does not establish
  live occupancy or active proteins. Isotopic recovery resolves carbon provenance
  without identifying intermediate pathways or excluding every abiotic contribution.
- Figure 2b axis/caption disagree about nitrogen units. It is excluded; no nitrogen-gas
  edge or numeric nitrogen recovery is asserted. Carbon Figure 2a has its own explicit
  cumulative-percent axis.
- Substrates were equal-C but unequal-N additions. No residue-complexity mechanism,
  management effect or permanent mineral-associated carbon persistence is inferred.
- The CC BY 4.0 PDF has an independently verified durable library import, exit 2 /
  Drive pending. The OLS response registration has a separate receipt; do not assume
  publication succeeded.
- Valency title search returned weak alternatives rather than an exact match; original
  publisher DOI/title/authors establish identity.
- The 2007 respiration lead DOI 10.1080/00288230709510300 yielded a primary search
  snippet describing root removal; Tavily/web full extraction failed and native OpenAlex
  PDF retrieval returned 403. No original was acquired and no edge uses that lead.
- This bounded ontology query is not exhaustive absence, and one tracer experiment
  does not establish every mechanism of the habitat.
- Primary source text, figures and acquisition limitations are reused from the earlier
  inspected evidence with their original access times and hashes; upstream publication
  notes were not freshly re-reviewed. The full committed baseline quality gate is
  still running at draft preparation.
links:
- https://doi.org/10.1038/s43247-022-00439-0
```
