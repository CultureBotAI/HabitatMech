# Preserve soil causal evidence across upstream identity reconciliation

- Review: 20261211T120054Z-upstream-soil-graph-continuity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:00:54Z
- Finished UTC: 2026-12-11T12:00:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Six current graph owners and survivors support a bounded identity reconciliation: preserve one relocated experiment and deduplicate two existing experiments with explicit provenance. A native retirement operation preserves obsolete input rows while accepting reviewed material parents. Private checks pass; actual integration and full applied checks remain pending.

## Scope And Provenance

Six whole maintained records and their graph-owner transitions; proposed parent-retirement inputs are inspected for integration consistency.

Selection: The three orphaned overlay owners discovered by the pinned upstream union and their three surviving owners.
Coverage: partial; 6 reviewed / 6 in the declared population.
Source: git_commit at Git base da88c1f00482efd829d896c9e3b43b3b4b1d0839.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.03424a981f | data/habitats/terrestrial/soil__f9434ce0.yaml | generated | Soil |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | Floodplain |
| habitatmech:GOLD.6821e96263 | data/habitats/terrestrial/permafrost__93fac9cf.yaml | generated | Permafrost |
| ENVO:00000134 | data/habitats/terrestrial/permafrost.yaml | generated | permafrost |
| habitatmech:GOLD.dfa9d6e21a | data/habitats/terrestrial/forest_soil__758d20e2.yaml | generated | Forest Soil |
| ENVO:00002261 | data/habitats/terrestrial/forest_soil.yaml | generated | forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Private native reconciliation | passed | True | habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261 | Terminal exit 0 observed; 3219 records, 201 graph owners, 220 graphs and 20 explicit retirements. |
| Closed-schema and conservation checks | passed | True | habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261 | Terminal exit 0 observed; 153 private records validated and all 197 affected source attestations conserved except reviewed mapping predicates. |
| Current maintained reproduction | passed | True | habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261 | Final infrastructure code reproduces all 3209 current records exactly, with zero missing, extra or differing files. This is not applied-reconciliation validation. |
| Full quality gate | failed | True | habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261 | The earlier d14 baseline passed 1283 tests and 27 skips, then failed the curation floor after main advanced. A fresh full gate after actual reconciliation remains required; current focused and private checks do not replace it. |

## Scientific And Domain Assessments

### Three source-to-survivor transitions

identity: supported. Targets: habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261.

The complete GOLD paths support the source merges without transferring organism counts across units or confusing floodplain soil with its landform. Current canonical definitions remain intact.

### Experimental scope and duplicate representations

graph: supported. Targets: habitatmech:GOLD.03424a981f, habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.6821e96263, ENVO:00000134, habitatmech:GOLD.dfa9d6e21a, ENVO:00002261.

The source forest and permafrost graphs repeat the same experiments already represented on their survivors. Preserve the surviving graph sets and exact protein examples; carry forward donor events and explicit retired-ID mappings. The relocated Roley assay retains every experimental edge and evidence statement.

## Findings

### F1: Upstream source merges require explicit graph continuity

major / open / confirmed; issue key: soil-upstream-graph-owner-continuity.

A direct input union leaves three maintained overlays pointing at absent owners. Move the floodplain assay to the surviving native soil owner and retire the two duplicate forest/permafrost representations with explicit graph, node and edge ID mappings. Preserve original graph events and surviving evidence; duplicate experiments are not independent support.

### F2: Setting-to-material changes can invalidate an exclusion rationale

major / open / confirmed; issue key: soil-upstream-superseded-parent-guards.

The forest source illustrates a guard whose parent ID remains soil while its child changes from forested area to forest soil. Preserve the original row and explicitly retire its application. The broader private reconciliation assesses both endpoints, retains horizon and context exclusions, and uses normalized GOLD hierarchy fields for interior-Unclassified paths.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed upstream reconciliation and graph continuity changes.

- Preserve both branches' authoritative row identities; stage resolved inputs immediately and regenerate generated outputs.
- Apply twenty explicit retirement dispositions, fourteen retargeted guards and two refreshed active-guard explanations; retain the six other assessed context exclusions.
- Preserve surviving graph arrays, protein examples and original graph events; record actual application events and append-only session histories.
- Inspect complete forced canaries, regenerate the corpus, commit the identity changes, then rebuild history-based redirects and the site.
- Update source-count and active-definition regression expectations for the actual identity changes, retaining conservation assertions.
- Run all required applied evidence, ontology-label, strict, causal, reproduction, site, history and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/; Six complete maintained records, read as exact overlay graphs plus every non-graph component | supports | The two forest graphs represent the same Sterkenburg experiment and the two Barrow graphs the same permafrost experiment. Every measured endpoint and its evidence matches after explicit ID mapping. The permafrost context edge has an extra source-attachment note, not a separate experiment. The floodplain graph belongs to the soil material denoted by both transposed GOLD paths. |
| E2 | https://github.com/CultureBotAI/HabitatMech/commit/b90814a97d97d8af3400946348e5fba1d577c9a4; Pinned upstream PR #2421 decisions, definitions, guards, label corrections and path registry; exact three-way row comparison | supports | Upstream merges the floodplain source into the native soil owner and grounds interior-Unclassified permafrost and forest soil to their canonical owners. It also replaces several setting identities with material identities. Non-overlapping upstream publication notes retain their original curator attribution; they are not a fresh literature review. |
| E3 | src/habitatmech/seed.py; Complete private native projection with the proposed tables, twenty retirements and migrated overlays | supports | The projection builds 3219 records, with 38 added, 28 removed and 115 changed survivors. It has 201 graph owners and 220 graphs after retiring two duplicate representations. Only the floodplain surviving owner gains a graph; all other surviving graph sets, including the three protein examples, remain unchanged. |
| E4 | src/habitatmech/validation/write_validated.py; All 153 affected surviving records; complete affected source-attestation multiset and both input floors | supports | Closed-schema native writing passes for all affected surviving records. Every original input-row identity is present. All 197 affected source attestations retain every field except deliberately changed mapping predicates; source paths, counts, units, scores and notes are conserved. Existing surviving taxon projections are unchanged. |
| E5 | curation/gold_parent_exclusions.tsv; Changed parent IDs, changed child identities, and remaining definition-changed active guards | supports | Eighteen parent exclusions retire only after the current material relation is assessed; fourteen changed guards remain active with new expected parents. A parent ID can stay unchanged while its child changes from a setting to soil. The exact desert-sand grounding retains and retires the conflicting native definition and paired alias exclusion. Six remaining definition-changed guards retain valid contextual exclusions. |

## Limits And Additional Notes

- This is a same-agent partial integration assessment at commit da88c1f00482efd829d896c9e3b43b3b4b1d0839, not independent peer review.
- No maintained scientific input or graph change is applied by this review. Private prospective events require actual application provenance.
- Existing scientific evidence was reused through inspected maintained graphs and earlier curation; publications and UniProt entries were not freshly reacquired in this integration pass.
- The 153 private records are structurally validated, not all scientifically reviewed. Original upstream publication notes remain attributed to their curators.
- Full QC remains failed at the earlier baseline and pending after integration; no coverage-completion increment is justified.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local as directed. No source redistribution or branch publication is performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120054Z-upstream-soil-graph-continuity
kind: batch
repository: CultureBotAI/HabitatMech
title: Preserve soil causal evidence across upstream identity reconciliation
started_at: '2026-12-11T12:00:54Z'
finished_at: '2026-12-11T12:00:54Z'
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
summary: 'Six current graph owners and survivors support a bounded identity reconciliation:
  preserve one relocated experiment and deduplicate two existing experiments with
  explicit provenance. A native retirement operation preserves obsolete input rows
  while accepting reviewed material parents. Private checks pass; actual integration
  and full applied checks remain pending.'
source:
  git_revision: da88c1f00482efd829d896c9e3b43b3b4b1d0839
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil.yaml
    sha256: 55879d8f18ba8333487440a516bd9ec99d814e28ba5b984ea46bd7aaae6b2761
    role: context
  - path: curation/causal_graphs/forest_soil__758d20e2.yaml
    sha256: 189c18d6a65bb7dd4a86d7200ce1268514e0a4cf7aa07600074184cfd467be1e
    role: context
  - path: curation/causal_graphs/permafrost.yaml
    sha256: 5211d84e833feb9ddbe32807be409ff62d4115d99addae475547f0c118f065bc
    role: context
  - path: curation/causal_graphs/permafrost__93fac9cf.yaml
    sha256: ea44fa5d6212c37dff202822d097963fb69567daaaab52ffb490dd9590a08518
    role: context
  - path: curation/causal_graphs/soil__f9434ce0.yaml
    sha256: 42c836824057bbc099a4fce0c5fe3362c38b95bc61a64befe319690f9de0acfe
    role: context
  - path: curation/decisions.tsv
    sha256: d7952120d3b3d9eb670a19ff2daabc988281cc14943f4861498548f96f73bfb5
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5a8e82b6a301a13be7109674aceeb23a361d276ac0944047fd7e39a37e67e1be
    role: context
  - path: curation/input_retirements.tsv
    sha256: 619d633697d474c553574455fa7aed97cb7e0fd3822a24681c5f0ce77f550aee
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 08eb8f73da4d186eff5717d9e710f15ca6d4249921d25c523f7624a8470c3ed3
    role: context
  - path: curation/term_requests.tsv
    sha256: 4e19c0fdcd6bba306b8d45f3e8a42fcde3f7bad653a300b49a6007e241b1e20d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: e5773689b1cdb4f67ed16375bed313196eed8cbd2407af0c9fa20913c5a70492
    role: context
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: 31c04272df81afcf0474398ca30b8043eb3e8c1a58613e8416526772c0ef028f
    role: target
  - path: data/habitats/terrestrial/forest_soil.yaml
    sha256: 75cf5c56e0e7f037008d9bc624d0d038ca4bedfc39eba77a71d2422d86149c8a
    role: target
  - path: data/habitats/terrestrial/forest_soil__758d20e2.yaml
    sha256: 6c148028691d22a49cd960f9371f3456239c4be65e9bd3225d6439ea99aed870
    role: target
  - path: data/habitats/terrestrial/permafrost.yaml
    sha256: 7e2e0babd1a166df7e4557c73230cb994e6b2fe591687369c254c83ba402c90e
    role: target
  - path: data/habitats/terrestrial/permafrost__93fac9cf.yaml
    sha256: 3440b206bae859e92db78061af44671573a94bfc04281210f3e6ad482047b9a2
    role: target
  - path: data/habitats/terrestrial/soil__f9434ce0.yaml
    sha256: f510118d1445c3c1208ca12e8c709f70bea5e0934b2987765f4158d8a3efd553
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: b14f4bf5621ab4f2904aa9b83a46a66960e29a7ca78866ffcf06c4375d7e88e7
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/curate/input_retirements.py
    sha256: 8e8259cb7af62239e30a77f5c5fd40cb125018f979bfb9cfc63814190dfa2e4c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.03424a981f
  path: data/habitats/terrestrial/soil__f9434ce0.yaml
  label: Soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
- target_id: habitatmech:GOLD.07fe1c5b62
  path: data/habitats/terrestrial/floodplain.yaml
  label: Floodplain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
- target_id: habitatmech:GOLD.6821e96263
  path: data/habitats/terrestrial/permafrost__93fac9cf.yaml
  label: Permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
- target_id: ENVO:00000134
  path: data/habitats/terrestrial/permafrost.yaml
  label: permafrost
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
- target_id: habitatmech:GOLD.dfa9d6e21a
  path: data/habitats/terrestrial/forest_soil__758d20e2.yaml
  label: Forest Soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
- target_id: ENVO:00002261
  path: data/habitats/terrestrial/forest_soil.yaml
  label: forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/input_retirements.py
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
scope:
  description: Six whole maintained records and their graph-owner transitions; proposed
    parent-retirement inputs are inspected for integration consistency.
  selection: The three orphaned overlay owners discovered by the pinned upstream union
    and their three surviving owners.
  coverage: partial
  population_size: 6
  reviewed_target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  exclusions:
  - target: Fresh experimental or taxonomic reassessment
    reason: Existing endpoint evidence and protein examples are preserved; this assessment
      checks identity, scope, duplication and provenance. It does not freshly verify
      every taxon label or every cited publication.
  - target: All upstream soil records and whole-corpus completion
    reason: The complete native projection and conservation checks are structural
      evidence, not a scientific review of every imported definition or remaining
      habitat.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/
  locator: Six complete maintained records, read as exact overlay graphs plus every
    non-graph component
  summary: The two forest graphs represent the same Sterkenburg experiment and the
    two Barrow graphs the same permafrost experiment. Every measured endpoint and
    its evidence matches after explicit ID mapping. The permafrost context edge has
    an extra source-attachment note, not a separate experiment. The floodplain graph
    belongs to the soil material denoted by both transposed GOLD paths.
  accessed_at: '2026-12-11T12:00:54Z'
  support: supports
  snapshot_sha256: 4fceb34c9f7e3ae707ec0bc8deef2db5dffb728fa0c66f1315767e51d2d0eb31
- evidence_id: E2
  kind: record_content
  reference: https://github.com/CultureBotAI/HabitatMech/commit/b90814a97d97d8af3400946348e5fba1d577c9a4
  locator: 'Pinned upstream PR #2421 decisions, definitions, guards, label corrections
    and path registry; exact three-way row comparison'
  summary: Upstream merges the floodplain source into the native soil owner and grounds
    interior-Unclassified permafrost and forest soil to their canonical owners. It
    also replaces several setting identities with material identities. Non-overlapping
    upstream publication notes retain their original curator attribution; they are
    not a fresh literature review.
  accessed_at: '2026-12-11T12:00:54Z'
  support: supports
  snapshot_sha256: 3a92b0bfd3f30c32daf371bf2c83b582185819e92a9053a6e738b0ea2527b62e
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private native projection with the proposed tables, twenty retirements
    and migrated overlays
  summary: The projection builds 3219 records, with 38 added, 28 removed and 115 changed
    survivors. It has 201 graph owners and 220 graphs after retiring two duplicate
    representations. Only the floodplain surviving owner gains a graph; all other
    surviving graph sets, including the three protein examples, remain unchanged.
  accessed_at: '2026-12-11T12:00:54Z'
  support: supports
  snapshot_sha256: 20112c66ea7c2a7606c842ecc6b1c7d51b53c0078ee475b466e31c205b8a805a
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/validation/write_validated.py
  locator: All 153 affected surviving records; complete affected source-attestation
    multiset and both input floors
  summary: Closed-schema native writing passes for all affected surviving records.
    Every original input-row identity is present. All 197 affected source attestations
    retain every field except deliberately changed mapping predicates; source paths,
    counts, units, scores and notes are conserved. Existing surviving taxon projections
    are unchanged.
  accessed_at: '2026-12-11T12:00:54Z'
  support: supports
  snapshot_sha256: 057a2c145ac84c9e41ed610c48b4707b85d9380bc21413eb4dd42261715e49c4
- evidence_id: E5
  kind: record_content
  reference: curation/gold_parent_exclusions.tsv
  locator: Changed parent IDs, changed child identities, and remaining definition-changed
    active guards
  summary: Eighteen parent exclusions retire only after the current material relation
    is assessed; fourteen changed guards remain active with new expected parents.
    A parent ID can stay unchanged while its child changes from a setting to soil.
    The exact desert-sand grounding retains and retires the conflicting native definition
    and paired alias exclusion. Six remaining definition-changed guards retain valid
    contextual exclusions.
  accessed_at: '2026-12-11T12:00:54Z'
  support: supports
  snapshot_sha256: 8c668728d852b36718af35ff9f36b60bf65fbf42a4ffe592b1ff33078ac744c2
findings:
- category: consistency
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2460
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: These are integration defects in an unreconciled union, not
    claims that the current committed corpus is structurally invalid.
  finding_id: F1
  issue_key: soil-upstream-graph-owner-continuity
  title: Upstream source merges require explicit graph continuity
  description: A direct input union leaves three maintained overlays pointing at absent
    owners. Move the floodplain assay to the surviving native soil owner and retire
    the two duplicate forest/permafrost representations with explicit graph, node
    and edge ID mappings. Preserve original graph events and surviving evidence; duplicate
    experiments are not independent support.
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  field_paths:
  - identifier
  - causal_graphs
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative input or validation constraint
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- category: consistency
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2460
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: These are integration defects in an unreconciled union, not
    claims that the current committed corpus is structurally invalid.
  finding_id: F2
  issue_key: soil-upstream-superseded-parent-guards
  title: Setting-to-material changes can invalidate an exclusion rationale
  description: The forest source illustrates a guard whose parent ID remains soil
    while its child changes from forested area to forest soil. Preserve the original
    row and explicitly retire its application. The broader private reconciliation
    assesses both endpoints, retains horizon and context exclusions, and uses normalized
    GOLD hierarchy fields for interior-Unclassified paths.
  target_ids:
  - ENVO:00002261
  field_paths:
  - parent_habitats
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  evidence_ids:
  - E2
  - E3
  - E5
checks:
- check_id: C1
  name: Private native reconciliation
  command: uv run python .temp/soil-causal-20261210/prove_upstream_soil_reconciliation_v3.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  summary: Terminal exit 0 observed; 3219 records, 201 graph owners, 220 graphs and
    20 explicit retirements.
- check_id: C2
  name: Closed-schema and conservation checks
  command: uv run python .temp/soil-causal-20261210/check_upstream_reconciliation_v3.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  summary: Terminal exit 0 observed; 153 private records validated and all 197 affected
    source attestations conserved except reviewed mapping predicates.
- check_id: C3
  name: Current maintained reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  summary: Final infrastructure code reproduces all 3209 current records exactly,
    with zero missing, extra or differing files. This is not applied-reconciliation
    validation.
- check_id: C4
  name: Full quality gate
  command: just qc
  status: failed
  required: true
  exit_code: 1
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  summary: The earlier d14 baseline passed 1283 tests and 27 skips, then failed the
    curation floor after main advanced. A fresh full gate after actual reconciliation
    remains required; current focused and private checks do not replace it.
assessments:
- assessment_id: A1
  area: identity
  topic: Three source-to-survivor transitions
  outcome: supported
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The complete GOLD paths support the source merges without transferring
    organism counts across units or confusing floodplain soil with its landform. Current
    canonical definitions remain intact.
- assessment_id: A2
  area: graph
  topic: Experimental scope and duplicate representations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The source forest and permafrost graphs repeat the same experiments already
    represented on their survivors. Preserve the surviving graph sets and exact protein
    examples; carry forward donor events and explicit retired-ID mappings. The relocated
    Roley assay retains every experimental edge and evidence statement.
actions:
- action_id: A1
  description: Apply the reviewed upstream reconciliation and graph continuity changes.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.6821e96263
  - ENVO:00000134
  - habitatmech:GOLD.dfa9d6e21a
  - ENVO:00002261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__93fac9cf.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__758d20e2.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil.yaml
    role: Authoritative input or validation constraint
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative input or validation constraint
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve both branches' authoritative row identities; stage resolved inputs immediately
    and regenerate generated outputs.
  - Apply twenty explicit retirement dispositions, fourteen retargeted guards and
    two refreshed active-guard explanations; retain the six other assessed context
    exclusions.
  - Preserve surviving graph arrays, protein examples and original graph events; record
    actual application events and append-only session histories.
  - Inspect complete forced canaries, regenerate the corpus, commit the identity changes,
    then rebuild history-based redirects and the site.
  - Update source-count and active-definition regression expectations for the actual
    identity changes, retaining conservation assertions.
  - Run all required applied evidence, ontology-label, strict, causal, reproduction,
    site, history and full quality gates; save a linked applied assessment.
limitations:
- This is a same-agent partial integration assessment at commit da88c1f00482efd829d896c9e3b43b3b4b1d0839,
  not independent peer review.
- No maintained scientific input or graph change is applied by this review. Private
  prospective events require actual application provenance.
- Existing scientific evidence was reused through inspected maintained graphs and
  earlier curation; publications and UniProt entries were not freshly reacquired in
  this integration pass.
- The 153 private records are structurally validated, not all scientifically reviewed.
  Original upstream publication notes remain attributed to their curators.
- Full QC remains failed at the earlier baseline and pending after integration; no
  coverage-completion increment is justified.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local as directed. No
  source redistribution or branch publication is performed.
links:
- https://github.com/CultureBotAI/HabitatMech/pull/2421
- https://github.com/CultureBotAI/HabitatMech/issues/2460
```
