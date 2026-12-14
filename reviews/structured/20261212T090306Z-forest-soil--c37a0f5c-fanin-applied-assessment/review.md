# Forest soil mineral horizon: applied fertilization and SIR assessment

- Review: 20261212T090306Z-forest-soil--c37a0f5c-fanin-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:00:40.567842Z
- Finished UTC: 2026-12-12T09:03:06.356345Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The three maintained graph edges retain the measured field-treatment contrasts and the subsequent laboratory soil SIR endpoint. Habitat scope, factorial averages and the conditional cellulose-plus-phosphate comparison are supported by the inspected primary Methods and Results. No new curation finding was identified. Full QC and saved final assessment remain pending.

## Scope And Provenance

Whole generated record and maintained overlay, four nodes and three edges, exact source path, definition, source count and hierarchy inputs, append-only histories; original Fanin2012 XML main Methods, selected soil Results and Table 4.

Selection: One exact owner among the 13 earlier applied soil graphs awaiting final native assessments. Three related owners share this primary study but receive separate record assessments.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f876b2a17e | data/habitats/terrestrial/forest_soil__c37a0f5c.yaml | generated | forest soil mineral horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.f876b2a17e | Observed exit 0; .temp/soil-causal-20261210/early-forest_soil__c37a0f5c-strict.log; SHA256 bf6640e16565654fac1d871c4dbfe0ef9c29b32e41e40a466da3aab050f6ab60 |
| overlay | passed | True | habitatmech:GOLD.f876b2a17e | Observed exit 0; .temp/soil-causal-20261210/early-forest_soil__c37a0f5c-overlay.log; SHA256 2ee1c0c60cc24990b9393028ac1e6d2aa7c30627c58cede15df5ab6b76087524 |
| Native provenance and complete graph projection | passed | True | habitatmech:GOLD.f876b2a17e | Native inspect succeeded. Every captured input matches both current and committed bytes at the declared base. The whole generated graph exactly equals its maintained overlay. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.f876b2a17e | Session 32292 remains active on the frozen base. No terminal success or final corpus acceptance is claimed. |

## Scientific And Domain Assessments

### Exact soil material and source context

identity: supported. Targets: habitatmech:GOLD.f876b2a17e.

The exact GOLD path supplies the forest setting within Mineral horizon. Its frozen organism count is zero and is correctly omitted. The current definition has mineral horizon ENVO:03600011 as its broader parent, matching the native ontology definition of a soil horizon primarily composed of mineral material. The ITEM decision and displaced-label exclusion explain the current minted UNGROUNDED/REVIEWED projection. Historical NARROW/SEEDED wording describes the earlier curation state, not the current record.

### Field intervention and laboratory endpoint

graph: supported. Targets: habitatmech:GOLD.f876b2a17e.

The treatment is imposed in the field, while the measured response is later glucose-induced respiration of prepared soil. FIELD_STUDY identifies the intervention design; the graph description and edge notes keep the laboratory endpoint explicit. No in situ carbon flux, carbon stock change, gross decomposition rate or microbial enzyme mechanism is substituted.

### All three directed contrasts

graph: supported. Targets: habitatmech:GOLD.f876b2a17e.

The N and P edges describe the authors factorial averages across combinations, not N-only and P-only versus-control tests. The third edge retains the fine-mesh litter condition and the cellulose-plus-phosphate versus-control contrast. The different significance outcomes across mesh classes are not converted into a proven between-mesh interaction or a mechanism of faunal mediation. Monopotassium phosphate also supplies potassium; the source and graph description identify the formulation, and an isolated phosphate-ion effect is not established.

### Replication, shared source and bounded habitat attachment

provenance: supported. Targets: habitatmech:GOLD.f876b2a17e.

Five field blocks support the design; 540 litterbag-soil pairs are subsamples across treatments, litter species and mesh sizes. The study is reused across overlapping habitat owners and does not become independent replication through those attachments. Sampling of mineral-dominated soil beneath litter supports the bounded forest material example; no specific A/B/C horizon assignment, pure sand/loam identity or universal forest response is inferred. Exact accession/strain adapters are not applicable to this community-level endpoint.

### Applied graph and remaining acceptance

completeness: supported. Targets: habitatmech:GOLD.f876b2a17e.

The whole maintained graph and generated projection preserve the intended scoped example. Focused strict and overlay validation pass. Final repository acceptance remains pending the live full QC and native review persistence; the broader goal remains active.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__c37a0f5c.yaml; Whole current record, complete maintained overlay and all target session histories | supports | The four-node, three-edge graph is fully present in the generated record. Field fertilization is distinguished from glucose-induced laboratory respiratory capacity. No gene/protein instance, current taxon association or microbial mediation chain is claimed. |
| E2 | curation/term_requests.tsv; Exact target rows in native curation tables, GOLD inventories and PATHS; exact soil/mineral-horizon ontology definitions | supports | The exact GOLD path supplies the forest setting within Mineral horizon. Its frozen organism count is zero and is correctly omitted. The current definition has mineral horizon ENVO:03600011 as its broader parent, matching the native ontology definition of a soil horizon primarily composed of mineral material. The ITEM decision and displaced-label exclusion explain the current minted UNGROUNDED/REVIEWED projection. Historical NARROW/SEEDED wording describes the earlier curation state, not the current record. |
| E3 | https://doi.org/10.1371/journal.pone.0049990; Original publisher JATS, complete main Materials and Methods including Tables and data-analysis design | supports | Paracou is humid lowland rainforest on a nutrient-poor acrisol, 24% clay, 7% silt and 69% sand. Five field blocks contain nine fertilization treatments. The study removed natural litter before placing bags and later sampled underlying soil to 8 cm. Annual additions were 130 kg N/ha as urea, 69 kg P/ha as monopotassium phosphate and 1405 kg C/ha as cellulose. After 158 days, air-dried sieved soil received 1.5 mg glucose C/g at 80% field capacity and was incubated at 25 C for 6 hours. |
| E4 | https://doi.org/10.1371/journal.pone.0049990; Results sections s3b and s3c; complete Table 4, especially soil SIR panel c | supports | The paper reports mean factorial N and P effects of minus 15% and plus 16% on soil SIR, with a negative N-by-P interaction. Table 4 gives F=21.0 and 20.9, p&lt;0.0001, for N and P, and p=0.026 for their interaction. Cellulose plus phosphate increased SIR by 46% relative to control beneath fine-mesh bags; that contrast was not significant with macrofauna access. These numbers are explicit in the original Results and are not digitized from figures. |
| E5 | PMID:23272052; Existing Europe PMC core bibliographic record and publisher article metadata | supports | The stored PMID resolves to Fanin et al. 2012, the exact DOI and title of the original article. The original publisher XML states a Creative Commons Attribution license. Its existing literature receipt is durable locally with publication pending; a prior reuse-get attempt failed and no shared availability is inferred. |

## Limits And Additional Notes

- This is an unsaved private partial assessment. Full QC session 32292 has no observed terminal success, so no final completion credit is assigned.
- No new exhaustive ontology search was conducted. Minted identity and native status follow the current authoritative curation; a schema pass does not promote them.
- The reported numeric effects were checked in original Results and Table 4. No visual reading of Figures 1-2, supplemental-file reanalysis or independent statistical reanalysis is claimed here.
- The chemical treatment includes potassium with phosphate. Urea, cellulose and field amendments may have several downstream effects; their microbial mediators are not isolated.
- One low-fertility rainforest experiment does not establish the same effect at every forest site or horizon. The sampled depth is explicit and does not supply a diagnostic pedogenic horizon label.
- The authors used field blocks in their mixed models; this review preserves their reported results and does not recalculate the statistical treatment of within-plot subsamples.
- The same experiment supports related habitat attachments, which must not be counted as independent evidence.
- Existing original XML and catalog/ingest receipts were reused locally. The last receipt is pending publication; no new upload or verified shared-library availability is asserted.
- Legacy source-citation corrections and immutable historical status statements remain history. This review does not newly adjudicate the removed references or reacquire the USDA manual cited in the inherited forest-mineral definition notes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T090306Z-forest-soil--c37a0f5c-fanin-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forest soil mineral horizon: applied fertilization and SIR assessment'
started_at: '2026-12-12T09:00:40.567842Z'
finished_at: '2026-12-12T09:03:06.356345Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent reading of the complete current owner, maintained
    overlay, exact native inputs and selected primary evidence; not independent peer
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The three maintained graph edges retain the measured field-treatment contrasts
  and the subsequent laboratory soil SIR endpoint. Habitat scope, factorial averages
  and the conditional cellulose-plus-phosphate comparison are supported by the inspected
  primary Methods and Results. No new curation finding was identified. Full QC and
  saved final assessment remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    sha256: b7b2170c7144d52bce6b8af3f1ba1e925b33f7a1f69be47b09ca802131e1b2bb
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
    sha256: c7727905b940c89cfcf9009cbb8a37a3d91fa6c641eb1331e2127358b542ffcc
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
  - path: history/other/forest_soil__c37a0f5c/2026-12-10T154629Z-codex-gpt-6-c38839.yaml
    sha256: 5df064b4388b8c287b4b44313e4566f585eedafbd03701fc8b6ddbd4bf12542c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.f876b2a17e
  path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  label: forest soil mineral horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
scope:
  description: Whole generated record and maintained overlay, four nodes and three
    edges, exact source path, definition, source count and hierarchy inputs, append-only
    histories; original Fanin2012 XML main Methods, selected soil Results and Table
    4.
  selection: One exact owner among the 13 earlier applied soil graphs awaiting final
    native assessments. Three related owners share this primary study but receive
    separate record assessments.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f876b2a17e
  exclusions:
  - target: Other forest owners, new pedogenic-horizon classification, mechanistic
      mediation, raw-data reanalysis and new ontology search
    reason: The review assesses the current bounded experiment and native identity,
      not universal forest responses or newly resolved ontology coverage.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: Observed exit 0; .temp/soil-causal-20261210/early-forest_soil__c37a0f5c-strict.log;
    SHA256 bf6640e16565654fac1d871c4dbfe0ef9c29b32e41e40a466da3aab050f6ab60
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/forest_soil__c37a0f5c.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: Observed exit 0; .temp/soil-causal-20261210/early-forest_soil__c37a0f5c-overlay.log;
    SHA256 2ee1c0c60cc24990b9393028ac1e6d2aa7c30627c58cede15df5ab6b76087524
- check_id: C3
  name: Native provenance and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: Native inspect succeeded. Every captured input matches both current and
    committed bytes at the declared base. The whole generated graph exactly equals
    its maintained overlay.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: Session 32292 remains active on the frozen base. No terminal success or
    final corpus acceptance is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  locator: Whole current record, complete maintained overlay and all target session
    histories
  summary: The four-node, three-edge graph is fully present in the generated record.
    Field fertilization is distinguished from glucose-induced laboratory respiratory
    capacity. No gene/protein instance, current taxon association or microbial mediation
    chain is claimed.
  accessed_at: '2026-12-12T09:03:06.356345Z'
  support: supports
  snapshot_sha256: c7727905b940c89cfcf9009cbb8a37a3d91fa6c641eb1331e2127358b542ffcc
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Exact target rows in native curation tables, GOLD inventories and PATHS;
    exact soil/mineral-horizon ontology definitions
  summary: The exact GOLD path supplies the forest setting within Mineral horizon.
    Its frozen organism count is zero and is correctly omitted. The current definition
    has mineral horizon ENVO:03600011 as its broader parent, matching the native ontology
    definition of a soil horizon primarily composed of mineral material. The ITEM
    decision and displaced-label exclusion explain the current minted UNGROUNDED/REVIEWED
    projection. Historical NARROW/SEEDED wording describes the earlier curation state,
    not the current record.
  accessed_at: '2026-12-12T09:03:06.356345Z'
  support: supports
  snapshot_sha256: 525d5a76b7f93fa2be7081b7aeae9f1521430debe5d82a374c9c123eef3e8e25
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0049990
  locator: Original publisher JATS, complete main Materials and Methods including
    Tables and data-analysis design
  summary: Paracou is humid lowland rainforest on a nutrient-poor acrisol, 24% clay,
    7% silt and 69% sand. Five field blocks contain nine fertilization treatments.
    The study removed natural litter before placing bags and later sampled underlying
    soil to 8 cm. Annual additions were 130 kg N/ha as urea, 69 kg P/ha as monopotassium
    phosphate and 1405 kg C/ha as cellulose. After 158 days, air-dried sieved soil
    received 1.5 mg glucose C/g at 80% field capacity and was incubated at 25 C for
    6 hours.
  accessed_at: '2026-12-12T09:03:06.356345Z'
  support: supports
  snapshot_sha256: 824fdf2b6e7295d7884d1263b69220f18a3e98088fbf6d0c70b66c46caa89e88
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0049990
  locator: Results sections s3b and s3c; complete Table 4, especially soil SIR panel
    c
  summary: The paper reports mean factorial N and P effects of minus 15% and plus
    16% on soil SIR, with a negative N-by-P interaction. Table 4 gives F=21.0 and
    20.9, p<0.0001, for N and P, and p=0.026 for their interaction. Cellulose plus
    phosphate increased SIR by 46% relative to control beneath fine-mesh bags; that
    contrast was not significant with macrofauna access. These numbers are explicit
    in the original Results and are not digitized from figures.
  accessed_at: '2026-12-12T09:03:06.356345Z'
  support: supports
  snapshot_sha256: 824fdf2b6e7295d7884d1263b69220f18a3e98088fbf6d0c70b66c46caa89e88
- evidence_id: E5
  kind: primary_source
  reference: PMID:23272052
  locator: Existing Europe PMC core bibliographic record and publisher article metadata
  summary: The stored PMID resolves to Fanin et al. 2012, the exact DOI and title
    of the original article. The original publisher XML states a Creative Commons
    Attribution license. Its existing literature receipt is durable locally with publication
    pending; a prior reuse-get attempt failed and no shared availability is inferred.
  accessed_at: '2026-12-12T09:03:06.356345Z'
  support: supports
  snapshot_sha256: a8e767b09ee733965fd47bae59d459592d5aef1e1bb823fb26e984ba76aa600c
assessments:
- assessment_id: A1
  area: identity
  topic: Exact soil material and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The exact GOLD path supplies the forest setting within Mineral horizon.
    Its frozen organism count is zero and is correctly omitted. The current definition
    has mineral horizon ENVO:03600011 as its broader parent, matching the native ontology
    definition of a soil horizon primarily composed of mineral material. The ITEM
    decision and displaced-label exclusion explain the current minted UNGROUNDED/REVIEWED
    projection. Historical NARROW/SEEDED wording describes the earlier curation state,
    not the current record.
- assessment_id: A2
  area: graph
  topic: Field intervention and laboratory endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E3
  summary: The treatment is imposed in the field, while the measured response is later
    glucose-induced respiration of prepared soil. FIELD_STUDY identifies the intervention
    design; the graph description and edge notes keep the laboratory endpoint explicit.
    No in situ carbon flux, carbon stock change, gross decomposition rate or microbial
    enzyme mechanism is substituted.
- assessment_id: A3
  area: graph
  topic: All three directed contrasts
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E3
  - E4
  summary: The N and P edges describe the authors factorial averages across combinations,
    not N-only and P-only versus-control tests. The third edge retains the fine-mesh
    litter condition and the cellulose-plus-phosphate versus-control contrast. The
    different significance outcomes across mesh classes are not converted into a proven
    between-mesh interaction or a mechanism of faunal mediation. Monopotassium phosphate
    also supplies potassium; the source and graph description identify the formulation,
    and an isolated phosphate-ion effect is not established.
- assessment_id: A4
  area: provenance
  topic: Replication, shared source and bounded habitat attachment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: Five field blocks support the design; 540 litterbag-soil pairs are subsamples
    across treatments, litter species and mesh sizes. The study is reused across overlapping
    habitat owners and does not become independent replication through those attachments.
    Sampling of mineral-dominated soil beneath litter supports the bounded forest
    material example; no specific A/B/C horizon assignment, pure sand/loam identity
    or universal forest response is inferred. Exact accession/strain adapters are
    not applicable to this community-level endpoint.
- assessment_id: A5
  area: completeness
  topic: Applied graph and remaining acceptance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The whole maintained graph and generated projection preserve the intended
    scoped example. Focused strict and overlay validation pass. Final repository acceptance
    remains pending the live full QC and native review persistence; the broader goal
    remains active.
findings: []
actions: []
limitations:
- This is an unsaved private partial assessment. Full QC session 32292 has no observed
  terminal success, so no final completion credit is assigned.
- No new exhaustive ontology search was conducted. Minted identity and native status
  follow the current authoritative curation; a schema pass does not promote them.
- The reported numeric effects were checked in original Results and Table 4. No visual
  reading of Figures 1-2, supplemental-file reanalysis or independent statistical
  reanalysis is claimed here.
- The chemical treatment includes potassium with phosphate. Urea, cellulose and field
  amendments may have several downstream effects; their microbial mediators are not
  isolated.
- One low-fertility rainforest experiment does not establish the same effect at every
  forest site or horizon. The sampled depth is explicit and does not supply a diagnostic
  pedogenic horizon label.
- The authors used field blocks in their mixed models; this review preserves their
  reported results and does not recalculate the statistical treatment of within-plot
  subsamples.
- The same experiment supports related habitat attachments, which must not be counted
  as independent evidence.
- Existing original XML and catalog/ingest receipts were reused locally. The last
  receipt is pending publication; no new upload or verified shared-library availability
  is asserted.
- Legacy source-citation corrections and immutable historical status statements remain
  history. This review does not newly adjudicate the removed references or reacquire
  the USDA manual cited in the inherited forest-mineral definition notes.
links:
- https://doi.org/10.1371/journal.pone.0049990
related_reviews: []
```
