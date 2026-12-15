# Intermittent water-body container — basin-linked soil assay

- Review: 20261215T102508Z-container-of-an-intermittent-water-body-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:08.540695Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

At pH 6, nitrate-amended jars gave detectable acetylene-block headspace N₂O on days 30 and 31; water controls were below detection. The six jars per condition used soil pooled from four vernal pools.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000549 | data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml | generated | container of an intermittent water body |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | ENVO:00000549 | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | ENVO:00000549 | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | ENVO:00000549 | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Container identity and inherited aliases

identity: supported. Targets: ENVO:00000549.

Preserve the pinned physical-container definition, identifier, canonical label, organizational category and EXACT/SEEDED lifecycle. Source-exact water-body names are retained with the ontology historical-scope caveat, not treated as an instruction to merge landform, water and soil.

### Strictly broader landform parents

grounding: supported. Targets: ENVO:00000549.

A surface depression that periodically holds water is both a depressed landform and a surface landform. No contextual material parent is introduced.

### Counts and ranked taxon associations

provenance: unknown. Targets: ENVO:00000549.

Retain the 42 TAXON count, score 4 and 25 ranked source associations, including three missing source labels. These are neither independent experimental replicates nor abundance estimates. Exact upstream sample allocation and present taxonomy for every association were not independently resolved; none is assigned as an assay mediator.

### Provenance, direction and assay limits

graph: supported. Targets: ENVO:00000549.

Two explicit context edges connect the physical basin to sampled soil and the laboratory comparison. The response edge retains the measured N2O endpoint. No nitrate-versus-water P value, sterilization-isolated biological pathway, field flux, pH effect or annual drying mechanism is inferred.

### Committed target, sources and current finding families

provenance: supported. Targets: ENVO:00000549.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: ENVO:00000549.

At pH 6, nitrate-amended jars gave detectable acetylene-block headspace N₂O on days 30 and 31; water controls were below detection. The six jars per condition used soil pooled from four vernal pools. Provenance links vernal-pool soil to the physical seasonal-pool basin. This is the same assay already used under vernal pool wetland soil; the jars do not represent independent pools. No field rate, treatment-versus-control P value, or exclusive microbial mediator. Licensed Wiley original research PDF verified locally; all-rights-reserved original held privately, with no PDF upload. The separate Carrino-Kyker 2013 study and Valency metadata artifact are distinct objects.

## Findings

### F1: The basin-linked assay example remains unapplied

minor / open / confirmed; issue key: envo-00000549-causal-example-gap.

At c384 this habitat has no instance of the selected graph. At pH 6, nitrate-amended jars gave detectable acetylene-block headspace N₂O on days 30 and 31; water controls were below detection. The six jars per condition used soil pooled from four vernal pools.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected graph for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml; Complete baseline record and native source attestations | supports | ENVO:00000549 has grounding EXACT and mapping status SEEDED. Current source identifiers and paths include ENVO:00000549, habitatmech:PREGO.f2c3d07c12. |
| E2 | .temp/soil-causal-20261210/intermittent-container-carrino2012-d44/context.json; PATHS 586; PREGO habitat 233 and taxa 5080–5104; ontology physical rows 6898/7132/9375; subclass rows 5226–5227 | supports | Exact rows were read. No owner/source row occurs in the six enumerated curator tables. All 25 raw taxon identifiers, labels, ranks and scores match the whole maintained record. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Pinned 2026-10-23 release; complete ENVO:00000549 stanza | supports | The ontology intentionally reinterprets this persistent identifier as the physical container rather than the transient water body. Both water-body aliases remain source-declared EXACT synonyms; two landform parents are retained. |
| E4 | https://doi.org/10.1111/j.1574-6941.2012.01397.x; Original pp. 660–665, selected Methods and Results; Figure 3 visually read | supports | The sampled seasonal-pool soils supply the controlled nitrate/water comparison. The selected pH-6 endpoint is detectable versus below-detection headspace N2O under the acetylene-block assay. |
| E5 | .temp/soil-causal-20261210/intermittent-container-carrino2012-d44/source-reading.json; Original-file verification, fresh source reading and assay limits | supports | The cached licensed original is hash-verified and kept local. Sampling-to-basin assignment is an explicit curator interpretation; no field flux or numerical effect size is adopted. |
| E6 | curation/causal_graphs/vernal_pools.yaml; Complete existing vernal-pool soil graph and generated owner | supports | The same experiment is already represented under the separate soil-material owner. This proposal adds physical-basin sampling context and no independent experimental replication. |
| E8 | src/habitatmech/extract.py; extract_prego lines 338–400; top-taxa option default at 1359 | supports | The exporter retains a ranked subset and the untruncated candidate total. A 42-taxon candidate pool with 25 stored associations is deliberate, not an inferred count of independent samples. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only causal_graphs change on this owner. The expected complete result has SHA-256 c1e5c3f3277fe0565ba2a5f0693af74c41f55436dfbce8299e221912920382b9. |
| C384I | data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| C384S | https://doi.org/10.1111/j.1574-6941.2012.01397.x; 2012 original Fig. 3, Table 1, p. 6 and Results (vernal-carrino2012-derived.txt lines 627–635). | supports | At pH 6, nitrate-amended jars gave detectable acetylene-block headspace N₂O on days 30 and 31; water controls were below detection. The six jars per condition used soil pooled from four vernal pools. Provenance links vernal-pool soil to the physical seasonal-pool basin. This is the same assay already used under vernal pool wetland soil; the jars do not represent independent pools. No field rate, treatment-versus-control P value, or exclusive microbial mediator. Licensed Wiley original research PDF verified locally; all-rights-reserved original held privately, with no PDF upload. The separate Carrino-Kyker 2013 study and Valency metadata artifact are distinct objects. |

## Limits And Additional Notes

- Provenance links vernal-pool soil to the physical seasonal-pool basin. This is the same assay already used under vernal pool wetland soil; the jars do not represent independent pools. No field rate, treatment-versus-control P value, or exclusive microbial mediator.
- Licensed Wiley original research PDF verified locally; all-rights-reserved original held privately, with no PDF upload. The separate Carrino-Kyker 2013 study and Valency metadata artifact are distinct objects.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102508Z-container-of-an-intermittent-water-body-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Intermittent water-body container — basin-linked soil assay
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:08.540695Z'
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
  - path: curation/causal_graphs/vernal_pools.yaml
    sha256: 371f60bce8dd3b0ba05a23629cb66ee151b5c5632c3c3b0baf98f78e1a679d7d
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
  - path: data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml
    sha256: eee72dd2ae469dd0455333970e6648a5480263757b68639ee47f6cf68a02a9f6
    role: target
  - path: data/habitats/terrestrial/vernal_pools.yaml
    sha256: c58997a7ac46c90d2406b5ae32575c9e84866af148e6d2a9788a73469516733c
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
- target_id: ENVO:00000549
  path: data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml
  label: container of an intermittent water body
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/container_of_an_intermittent_water_body.yaml
    role: Authoritative graph overlay
summary: At pH 6, nitrate-amended jars gave detectable acetylene-block headspace N₂O
  on days 30 and 31; water controls were below detection. The six jars per condition
  used soil pooled from four vernal pools.
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000549
  exclusions:
  - target: Universal basin mechanisms and full independent taxonomy/sample verification
      of PREGO associations
    reason: Neither follows from the single selected soil assay.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - ENVO:00000549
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
  - ENVO:00000549
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:00000549
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml
  locator: Complete baseline record and native source attestations
  summary: ENVO:00000549 has grounding EXACT and mapping status SEEDED. Current source
    identifiers and paths include ENVO:00000549, habitatmech:PREGO.f2c3d07c12.
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  snapshot_sha256: eee72dd2ae469dd0455333970e6648a5480263757b68639ee47f6cf68a02a9f6
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/intermittent-container-carrino2012-d44/context.json
  locator: PATHS 586; PREGO habitat 233 and taxa 5080–5104; ontology physical rows
    6898/7132/9375; subclass rows 5226–5227
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: Exact rows were read. No owner/source row occurs in the six enumerated
    curator tables. All 25 raw taxon identifiers, labels, ranks and scores match the
    whole maintained record.
  snapshot_sha256: 55f3b20e4218e24e4f41bef490f77c5979f4bbb8a12794ae535493f41d6c57c2
- evidence_id: E3
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Pinned 2026-10-23 release; complete ENVO:00000549 stanza
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: The ontology intentionally reinterprets this persistent identifier as the
    physical container rather than the transient water body. Both water-body aliases
    remain source-declared EXACT synonyms; two landform parents are retained.
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01397.x
  locator: Original pp. 660–665, selected Methods and Results; Figure 3 visually read
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: The sampled seasonal-pool soils supply the controlled nitrate/water comparison.
    The selected pH-6 endpoint is detectable versus below-detection headspace N2O
    under the acetylene-block assay.
  snapshot_sha256: f325783dea9a53006aa9c47178f040f801483626b951b112213a04ebd1c394b8
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/intermittent-container-carrino2012-d44/source-reading.json
  locator: Original-file verification, fresh source reading and assay limits
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: The cached licensed original is hash-verified and kept local. Sampling-to-basin
    assignment is an explicit curator interpretation; no field flux or numerical effect
    size is adopted.
  snapshot_sha256: c961f5373f9fba345ed10a6e8e3a546b181dcebaf56119a2c4d138a778ae6302
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/vernal_pools.yaml
  locator: Complete existing vernal-pool soil graph and generated owner
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: The same experiment is already represented under the separate soil-material
    owner. This proposal adds physical-basin sampling context and no independent experimental
    replication.
  snapshot_sha256: 371f60bce8dd3b0ba05a23629cb66ee151b5c5632c3c3b0baf98f78e1a679d7d
- evidence_id: E8
  kind: record_content
  reference: src/habitatmech/extract.py
  locator: extract_prego lines 338–400; top-taxa option default at 1359
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  summary: The exporter retains a ranked subset and the untruncated candidate total.
    A 42-taxon candidate pool with 25 stored associations is deliberate, not an inferred
    count of independent samples.
  snapshot_sha256: 4d9397bda649381a5daf81937369531c6dc8b4518d6c7047e6f3f14e605bf860
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only causal_graphs change on this owner. The
    expected complete result has SHA-256 c1e5c3f3277fe0565ba2a5f0693af74c41f55436dfbce8299e221912920382b9.
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  snapshot_sha256: c1e5c3f3277fe0565ba2a5f0693af74c41f55436dfbce8299e221912920382b9
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/container_of_an_intermittent_water_body.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
  snapshot_sha256: eee72dd2ae469dd0455333970e6648a5480263757b68639ee47f6cf68a02a9f6
- evidence_id: C384S
  kind: primary_source
  reference: https://doi.org/10.1111/j.1574-6941.2012.01397.x
  locator: 2012 original Fig. 3, Table 1, p. 6 and Results (vernal-carrino2012-derived.txt
    lines 627–635).
  summary: At pH 6, nitrate-amended jars gave detectable acetylene-block headspace
    N₂O on days 30 and 31; water controls were below detection. The six jars per condition
    used soil pooled from four vernal pools. Provenance links vernal-pool soil to
    the physical seasonal-pool basin. This is the same assay already used under vernal
    pool wetland soil; the jars do not represent independent pools. No field rate,
    treatment-versus-control P value, or exclusive microbial mediator. Licensed Wiley
    original research PDF verified locally; all-rights-reserved original held privately,
    with no PDF upload. The separate Carrino-Kyker 2013 study and Valency metadata
    artifact are distinct objects.
  accessed_at: '2026-12-15T10:25:08.540695Z'
  support: supports
findings:
- finding_id: F1
  issue_key: envo-00000549-causal-example-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The basin-linked assay example remains unapplied
  description: At c384 this habitat has no instance of the selected graph. At pH 6,
    nitrate-amended jars gave detectable acetylene-block headspace N₂O on days 30
    and 31; water controls were below detection. The six jars per condition used soil
    pooled from four vernal pools.
  target_ids:
  - ENVO:00000549
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/container_of_an_intermittent_water_body.yaml
    role: Authoritative graph overlay
  normalization_reason: This is a bounded optional enrichment gap, not absence of
    microbial activity in intermittent basins.
assessments:
- assessment_id: A1
  area: identity
  topic: Container identity and inherited aliases
  outcome: supported
  target_ids:
  - ENVO:00000549
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Preserve the pinned physical-container definition, identifier, canonical
    label, organizational category and EXACT/SEEDED lifecycle. Source-exact water-body
    names are retained with the ontology historical-scope caveat, not treated as an
    instruction to merge landform, water and soil.
- assessment_id: A2
  area: grounding
  topic: Strictly broader landform parents
  outcome: supported
  target_ids:
  - ENVO:00000549
  evidence_ids:
  - E2
  - E3
  summary: A surface depression that periodically holds water is both a depressed
    landform and a surface landform. No contextual material parent is introduced.
- assessment_id: A3
  area: provenance
  topic: Counts and ranked taxon associations
  outcome: unknown
  target_ids:
  - ENVO:00000549
  evidence_ids:
  - E1
  - E2
  - E8
  summary: Retain the 42 TAXON count, score 4 and 25 ranked source associations, including
    three missing source labels. These are neither independent experimental replicates
    nor abundance estimates. Exact upstream sample allocation and present taxonomy
    for every association were not independently resolved; none is assigned as an
    assay mediator.
- assessment_id: A4
  area: graph
  topic: Provenance, direction and assay limits
  outcome: supported
  target_ids:
  - ENVO:00000549
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Two explicit context edges connect the physical basin to sampled soil and
    the laboratory comparison. The response edge retains the measured N2O endpoint.
    No nitrate-versus-water P value, sterilization-isolated biological pathway, field
    flux, pH effect or annual drying mechanism is inferred.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - ENVO:00000549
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
  - ENVO:00000549
  evidence_ids:
  - E3
  - E4
  - C384S
  summary: At pH 6, nitrate-amended jars gave detectable acetylene-block headspace
    N₂O on days 30 and 31; water controls were below detection. The six jars per condition
    used soil pooled from four vernal pools. Provenance links vernal-pool soil to
    the physical seasonal-pool basin. This is the same assay already used under vernal
    pool wetland soil; the jars do not represent independent pools. No field rate,
    treatment-versus-control P value, or exclusive microbial mediator. Licensed Wiley
    original research PDF verified locally; all-rights-reserved original held privately,
    with no PDF upload. The separate Carrino-Kyker 2013 study and Valency metadata
    artifact are distinct objects.
actions:
- action_id: R1
  description: Apply the selected graph for this committed habitat.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000549
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/container_of_an_intermittent_water_body.yaml
    role: Authoritative graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
limitations:
- Provenance links vernal-pool soil to the physical seasonal-pool basin. This is the
  same assay already used under vernal pool wetland soil; the jars do not represent
  independent pools. No field rate, treatment-versus-control P value, or exclusive
  microbial mediator.
- Licensed Wiley original research PDF verified locally; all-rights-reserved original
  held privately, with no PDF upload. The separate Carrino-Kyker 2013 study and Valency
  metadata artifact are distinct objects.
links:
- https://doi.org/10.1111/j.1574-6941.2012.01397.x
- https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
```
