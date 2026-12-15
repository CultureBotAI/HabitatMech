# Submerged bed — sediment assay, source synonym and provenance limits

- Review: 20261215T102507Z-submerged-bed-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:07.008565Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control methane-production rate ratio 3.91 after molybdate addition, with five replicates per treatment. The ENVO release also supports restoring broad scope to BOTTOM.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000501 | data/habitats/terrestrial/submerged_bed.yaml | generated | submerged bed |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | ENVO:00000501 | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | ENVO:00000501 | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | ENVO:00000501 | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Identity, grounding and status

identity: supported. Targets: ENVO:00000501.

Submerged ground surface is the resolved habitat identity. Preserve the source definition, canonical label, organizational TERRESTRIAL category and EXACT/SEEDED status; no dry-soil environment is inferred from that category.

### Parents and source scope

grounding: concern. Targets: ENVO:00000501.

Solid body part and solid surface layer are broader. The third parent has verbal/formal tension. Repair only the proven BOTTOM synonym scope; retain the related PREGO bed alias and all parents pending source clarification.

### Attestation units, taxa and measurements

provenance: concern. Targets: ENVO:00000501.

One TAXON assertion, rank 1, candidate pool 1 and PREGO score 3 are source metadata, not independent samples or abundance. Reactor isolation does not establish natural-bed occurrence. No environmental parameter, dataset or discussion is silently populated.

### Assay direction, provenance and reuse

graph: supported. Targets: ENVO:00000501.

The candidate separates provenance from the controlled response. The selected incubation supports greater methane production after molybdate addition; it does not attribute the effect to MPOB, a measured protein, a universal bed process or field flux. The same experiment is already used for lake sediment.

### Committed target, sources and current finding families

provenance: supported. Targets: ENVO:00000501.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: ENVO:00000501.

5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control methane-production rate ratio 3.91 after molybdate addition, with five replicates per treatment. Same laboratory experiment used for lake sediment. It does not establish field flux, a response across submerged beds, or strain mediation. Table 1 gives no treated standard error or exact contrast P value. The original publisher PDF text, including Table 1 and its ratio footnote, was inspected through the browser. No valid local original identified in the captured source materials. PDF get returned 1; local resolver output was a browser challenge. Figure/table pixels were unavailable.

## Findings

### F1: The sampled-bed assay graph is validated privately but unapplied

minor / open / confirmed; issue key: envo-00000501-causal-graph-gap.

At c384 this habitat has no instance of the selected graph. 5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control methane-production rate ratio 3.91 after molybdate addition, with five replicates per treatment.

### F2: BOTTOM is represented as exact despite the source broad scope

major / open / confirmed; issue key: envo-00000501-bottom-synonym-scope.

The pinned original says BROAD. One exact source/text/old-value correction is prospectively validated but not applied.

### F3: MPOB isolation evidence points to a reactor rather than submerged ground

major / open / provisional; issue key: envo-00000501-reactor-strain-association.

The only PREGO strain association is not corroborated by the inspected primary isolation records. A sludge-bed word conflation is possible, but original PREGO evidence has not been traced. Natural occurrence is not disproven.

### F4: The surface parent has conflicting verbal and formal scope

minor / open / provisional; issue key: envo-00000501-surface-parent-definition-tension.

ENVO:01001483 describes contact with atmosphere or outer space, whereas its formal axioms and submarine comment are broader. The imported parent is not declared false or removed; upstream clarification is needed.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected graph and source-table correction for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

### R2

Trace the original PREGO assertion to its exact sample or annotation source before proposing a source-owned correction.

- Trace the evidence and preserve independent source assertions. Document a successor finding when the cited limitation can be resolved.

### R3

Clarify the upstream surface-parent verbal definition against its formal axioms.

- Trace the evidence and preserve independent source assertions. Document a successor finding when the cited limitation can be resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/submerged_bed.yaml; Complete baseline record and native source attestations | supports | ENVO:00000501 has grounding EXACT and mapping status SEEDED. Current source identifiers and paths include ENVO:00000501, habitatmech:PREGO.01dd3c8a76. |
| E2 | .temp/soil-causal-20261210/submerged-bed-lovley1983-d44/context.json; PATHS 582; PREGO habitat 688/taxon 5048; ontology 7084 and parents 6781/8805/8976; subclass 5161–5163 | supports | Exact owner rows were read. No owner row was found in the six enumerated curator tables. The maintained search included ignored and hidden files. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained 2026-10-23 release, complete ENVO:00000501 and ENVO:01001483 stanzas | supports | BOTTOM is BROAD. The parent has a narrower atmospheric/outer-space verbal definition than its formal surface-layer/astronomical-body axioms; its comment includes submarine entities. |
| E4 | DOI:10.1128/aem.45.1.187-192.1983; Publisher PDF text, Methods pp. 187–188; Results/Table 1 p. 189; Discussion pp. 190–191 | supports | Sampling context and the selected 5 October, 20-hour molybdate comparison were inspected. Controlled incubations support a measured methane response, with explicit sampling provenance to a submerged lake bed. |
| E5 | https://www.ncbi.nlm.nih.gov/bioproject/13013; PRJNA13013, organism and source description | supports | NCBI identifies taxon 335543 as MPOB and documents granular-sludge origin in an anaerobic sludge-bed reactor treating sugar-beet wastewater. |
| E6 | https://www.dsmz.de/collection/catalogue/details/culture/DSM-10017; Culture DSM 10017, strain aliases and isolation source | supports | The culture collection corroborates the MPOB type strain and anaerobic-reactor sludge origin in Wageningen. |
| E7 | .temp/soil-causal-20261210/submerged-bed-lovley1983-d44/source-reading.json; Access receipts, source reading and bounded upstream trace | supports | The selected publisher text is readable, but no valid local article was obtained. Shared lookup/get and native resolver outcomes are distinguished. The configured upstream PREGO file is unavailable. |
| E9 | curation/causal_graphs/lake_sediment.yaml; Complete existing graph | supports | This source assay is already represented for lake sediment. The proposed broader-owner graph adds explicit habitat-to-sample provenance and does not constitute independent experimental replication. |
| E10 | src/habitatmech/extract.py; extract_prego, lines 338–440; data/raw/MANIFEST.yaml source inputs | supports | The extractor retains the maximum score, direct flag and channel per habitat/taxon; the frozen row provides no original sample locator. The manifest identifies the pinned transformed input. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only causal_graphs, curation_history, synonyms change on this owner. The expected complete result has SHA-256 45be241c166d315a63f7e270eeca7c13a4775a9ab0032eda701a3f00c5caa566. |
| C384I | data/habitats/terrestrial/submerged_bed.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| C384S | https://doi.org/10.1128/aem.45.1.187-192.1983; https://journals.asm.org/doi/pdf/10.1128/aem.45.1.187-192.1983 ; Methods and Table 1, 5 October. The PDF text reading is documented, not newly repeated here. | supports | 5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control methane-production rate ratio 3.91 after molybdate addition, with five replicates per treatment. Same laboratory experiment used for lake sediment. It does not establish field flux, a response across submerged beds, or strain mediation. Table 1 gives no treated standard error or exact contrast P value. The original publisher PDF text, including Table 1 and its ratio footnote, was inspected through the browser. No valid local original identified in the captured source materials. PDF get returned 1; local resolver output was a browser challenge. Figure/table pixels were unavailable. |

## Limits And Additional Notes

- Same laboratory experiment used for lake sediment. It does not establish field flux, a response across submerged beds, or strain mediation. Table 1 gives no treated standard error or exact contrast P value.
- The original publisher PDF text, including Table 1 and its ratio footnote, was inspected through the browser. No valid local original identified in the captured source materials. PDF get returned 1; local resolver output was a browser challenge. Figure/table pixels were unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102507Z-submerged-bed-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Submerged bed — sediment assay, source synonym and provenance limits
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:07.008565Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reassessed the published evidence and the native
    record at c384, with a separate source-availability check for the selected graph
    papers. This canonical assessment is a self-review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
scientific_review: true
verdict: needs_curation
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: conf/sources.yaml
    sha256: a8e069f9278068b57fa234f43e03c8d893f857827b83fd10cfa92d6815aed642
    role: context
  - path: curation/causal_graphs/lake_sediment.yaml
    sha256: c97934572f348d4570ea95138327c657bd444799dbd0dc96a5278dda8b4b53f9
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/input_retirements.tsv
    sha256: 30e52f83d8ce30ce8e87bbb40a68e8dfcfc728abff4b0bc374cdf9b2fdfeffc2
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/submerged_bed.yaml
    sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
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
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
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
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/extract.py
    sha256: 4d9397bda649381a5daf81937369531c6dc8b4518d6c7047e6f3f14e605bf860
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000501
  path: data/habitats/terrestrial/submerged_bed.yaml
  label: submerged bed
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/submerged_bed.yaml
    role: Authoritative graph overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source synonym correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Trace upstream association before any source correction
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Source-derived hierarchy; no direct raw edit proposed
summary: '5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control
  methane-production rate ratio 3.91 after molybdate addition, with five replicates
  per treatment. The ENVO release also supports restoring broad scope to BOTTOM.'
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000501
  exclusions:
  - target: Universal submerged-bed physiology and taxon-specific mediation
    reason: The evidence concerns one mixed-sediment laboratory assay.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - ENVO:00000501
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
- check_id: C2
  name: Whole native projection and closed record validation
  required: true
  status: passed
  target_ids:
  - ENVO:00000501
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:00000501
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/submerged_bed.yaml
  locator: Complete baseline record and native source attestations
  summary: ENVO:00000501 has grounding EXACT and mapping status SEEDED. Current source
    identifiers and paths include ENVO:00000501, habitatmech:PREGO.01dd3c8a76.
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  snapshot_sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/submerged-bed-lovley1983-d44/context.json
  locator: PATHS 582; PREGO habitat 688/taxon 5048; ontology 7084 and parents 6781/8805/8976;
    subclass 5161–5163
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: Exact owner rows were read. No owner row was found in the six enumerated
    curator tables. The maintained search included ignored and hidden files.
  snapshot_sha256: aadcb006907b55d57947b8a4a3dbe1f12e46a3d251b29569c05b3525df21e424
- evidence_id: E3
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained 2026-10-23 release, complete ENVO:00000501 and ENVO:01001483 stanzas
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: BOTTOM is BROAD. The parent has a narrower atmospheric/outer-space verbal
    definition than its formal surface-layer/astronomical-body axioms; its comment
    includes submarine entities.
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1128/aem.45.1.187-192.1983
  locator: Publisher PDF text, Methods pp. 187–188; Results/Table 1 p. 189; Discussion
    pp. 190–191
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: Sampling context and the selected 5 October, 20-hour molybdate comparison
    were inspected. Controlled incubations support a measured methane response, with
    explicit sampling provenance to a submerged lake bed.
- evidence_id: E5
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/bioproject/13013
  locator: PRJNA13013, organism and source description
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: NCBI identifies taxon 335543 as MPOB and documents granular-sludge origin
    in an anaerobic sludge-bed reactor treating sugar-beet wastewater.
- evidence_id: E6
  kind: database
  reference: https://www.dsmz.de/collection/catalogue/details/culture/DSM-10017
  locator: Culture DSM 10017, strain aliases and isolation source
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: The culture collection corroborates the MPOB type strain and anaerobic-reactor
    sludge origin in Wageningen.
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/submerged-bed-lovley1983-d44/source-reading.json
  locator: Access receipts, source reading and bounded upstream trace
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: The selected publisher text is readable, but no valid local article was
    obtained. Shared lookup/get and native resolver outcomes are distinguished. The
    configured upstream PREGO file is unavailable.
  snapshot_sha256: 9aaeafa295102900bf065ce39a5a914ed046faf83b33e5010c73dc49d7f2681a
- evidence_id: E9
  kind: record_content
  reference: curation/causal_graphs/lake_sediment.yaml
  locator: Complete existing graph
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: This source assay is already represented for lake sediment. The proposed
    broader-owner graph adds explicit habitat-to-sample provenance and does not constitute
    independent experimental replication.
  snapshot_sha256: c97934572f348d4570ea95138327c657bd444799dbd0dc96a5278dda8b4b53f9
- evidence_id: E10
  kind: record_content
  reference: src/habitatmech/extract.py
  locator: extract_prego, lines 338–440; data/raw/MANIFEST.yaml source inputs
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  summary: The extractor retains the maximum score, direct flag and channel per habitat/taxon;
    the frozen row provides no original sample locator. The manifest identifies the
    pinned transformed input.
  snapshot_sha256: 4d9397bda649381a5daf81937369531c6dc8b4518d6c7047e6f3f14e605bf860
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only causal_graphs, curation_history, synonyms
    change on this owner. The expected complete result has SHA-256 45be241c166d315a63f7e270eeca7c13a4775a9ab0032eda701a3f00c5caa566.
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  snapshot_sha256: 45be241c166d315a63f7e270eeca7c13a4775a9ab0032eda701a3f00c5caa566
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/submerged_bed.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
  snapshot_sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
- evidence_id: C384S
  kind: primary_source
  reference: https://doi.org/10.1128/aem.45.1.187-192.1983
  locator: https://journals.asm.org/doi/pdf/10.1128/aem.45.1.187-192.1983 ; Methods
    and Table 1, 5 October. The PDF text reading is documented, not newly repeated
    here.
  summary: '5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control
    methane-production rate ratio 3.91 after molybdate addition, with five replicates
    per treatment. Same laboratory experiment used for lake sediment. It does not
    establish field flux, a response across submerged beds, or strain mediation. Table
    1 gives no treated standard error or exact contrast P value. The original publisher
    PDF text, including Table 1 and its ratio footnote, was inspected through the
    browser. No valid local original identified in the captured source materials.
    PDF get returned 1; local resolver output was a browser challenge. Figure/table
    pixels were unavailable.'
  accessed_at: '2026-12-15T10:25:07.008565Z'
  support: supports
findings:
- finding_id: F1
  issue_key: envo-00000501-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sampled-bed assay graph is validated privately but unapplied
  description: 'At c384 this habitat has no instance of the selected graph. 5 October,
    20-hour assay of mixed lake-bottom sediment and water: treated-to-control methane-production
    rate ratio 3.91 after molybdate addition, with five replicates per treatment.'
  target_ids:
  - ENVO:00000501
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E7
  - E9
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/submerged_bed.yaml
    role: Authoritative graph overlay
  normalization_reason: This is a bounded enrichment gap, not absence of microbial
    processes.
- finding_id: F2
  issue_key: envo-00000501-bottom-synonym-scope
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: BOTTOM is represented as exact despite the source broad scope
  description: The pinned original says BROAD. One exact source/text/old-value correction
    is prospectively validated but not applied.
  target_ids:
  - ENVO:00000501
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source synonym correction
  normalization_reason: Exact equivalence overstates the source relation.
- finding_id: F3
  issue_key: envo-00000501-reactor-strain-association
  category: provenance
  severity: major
  status: open
  certainty: provisional
  title: MPOB isolation evidence points to a reactor rather than submerged ground
  description: The only PREGO strain association is not corroborated by the inspected
    primary isolation records. A sludge-bed word conflation is possible, but original
    PREGO evidence has not been traced. Natural occurrence is not disproven.
  target_ids:
  - ENVO:00000501
  field_paths:
  - characteristic_taxa
  - source_attestations
  evidence_ids:
  - E2
  - E5
  - E6
  - E7
  - E10
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Trace upstream association before any source correction
  normalization_reason: The association must not be read as characteristic presence
    on natural submerged beds; its source mapping remains unresolved.
- finding_id: F4
  issue_key: envo-00000501-surface-parent-definition-tension
  category: grounding
  severity: minor
  status: open
  certainty: provisional
  title: The surface parent has conflicting verbal and formal scope
  description: ENVO:01001483 describes contact with atmosphere or outer space, whereas
    its formal axioms and submarine comment are broader. The imported parent is not
    declared false or removed; upstream clarification is needed.
  target_ids:
  - ENVO:00000501
  field_paths:
  - parent_habitats
  evidence_ids:
  - E2
  - E3
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Source-derived hierarchy; no direct raw edit proposed
  normalization_reason: This is a bounded source-definition ambiguity, not a proven
    invalid subclass relation.
assessments:
- assessment_id: A1
  area: identity
  topic: Identity, grounding and status
  outcome: supported
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Submerged ground surface is the resolved habitat identity. Preserve the
    source definition, canonical label, organizational TERRESTRIAL category and EXACT/SEEDED
    status; no dry-soil environment is inferred from that category.
- assessment_id: A2
  area: grounding
  topic: Parents and source scope
  outcome: concern
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E2
  - E3
  summary: Solid body part and solid surface layer are broader. The third parent has
    verbal/formal tension. Repair only the proven BOTTOM synonym scope; retain the
    related PREGO bed alias and all parents pending source clarification.
- assessment_id: A3
  area: provenance
  topic: Attestation units, taxa and measurements
  outcome: concern
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E10
  summary: One TAXON assertion, rank 1, candidate pool 1 and PREGO score 3 are source
    metadata, not independent samples or abundance. Reactor isolation does not establish
    natural-bed occurrence. No environmental parameter, dataset or discussion is silently
    populated.
- assessment_id: A4
  area: graph
  topic: Assay direction, provenance and reuse
  outcome: supported
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E4
  - E7
  - E9
  summary: The candidate separates provenance from the controlled response. The selected
    incubation supports greater methane production after molybdate addition; it does
    not attribute the effect to MPOB, a measured protein, a universal bed process
    or field flux. The same experiment is already used for lake sediment.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E1
  - C384I
  - C384P
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior
    finding heads for this owner.'
- assessment_id: ASource
  area: evidence
  topic: Interpretable outcome and access to original evidence
  outcome: supported
  target_ids:
  - ENVO:00000501
  evidence_ids:
  - E3
  - E4
  - C384S
  summary: '5 October, 20-hour assay of mixed lake-bottom sediment and water: treated-to-control
    methane-production rate ratio 3.91 after molybdate addition, with five replicates
    per treatment. Same laboratory experiment used for lake sediment. It does not
    establish field flux, a response across submerged beds, or strain mediation. Table
    1 gives no treated standard error or exact contrast P value. The original publisher
    PDF text, including Table 1 and its ratio footnote, was inspected through the
    browser. No valid local original identified in the captured source materials.
    PDF get returned 1; local resolver output was a browser challenge. Figure/table
    pixels were unavailable.'
actions:
- action_id: R1
  description: Apply the selected graph and source-table correction for this committed
    habitat.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000501
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/submerged_bed.yaml
    role: Authoritative graph overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source synonym correction
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
- action_id: R2
  description: Trace the original PREGO assertion to its exact sample or annotation
    source before proposing a source-owned correction.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000501
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Trace upstream association before any source correction
  generator: src/habitatmech/extract.py
  acceptance_checks:
  - Trace the evidence and preserve independent source assertions. Document a successor
    finding when the cited limitation can be resolved.
- action_id: R3
  description: Clarify the upstream surface-parent verbal definition against its formal
    axioms.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00000501
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Source-derived hierarchy; no direct raw edit proposed
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Trace the evidence and preserve independent source assertions. Document a successor
    finding when the cited limitation can be resolved.
limitations:
- Same laboratory experiment used for lake sediment. It does not establish field flux,
  a response across submerged beds, or strain mediation. Table 1 gives no treated
  standard error or exact contrast P value.
- The original publisher PDF text, including Table 1 and its ratio footnote, was inspected
  through the browser. No valid local original identified in the captured source materials.
  PDF get returned 1; local resolver output was a browser challenge. Figure/table
  pixels were unavailable.
links:
- https://doi.org/10.1128/aem.45.1.187-192.1983
- https://www.ncbi.nlm.nih.gov/bioproject/13013
- https://www.dsmz.de/collection/catalogue/details/culture/DSM-10017
```
