# Oil well — measured isolate metabolism and exact contextual-parent correction

- Review: 20261215T102507Z-oil-well-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:07.834532Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors report hydrogen in the headspace of a glucose-fermenting culture of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. The constructed well retains its well parent. Its surrounding deep subsurface is a location context.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000003 | data/habitats/terrestrial/oil_well.yaml | generated | oil well |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | ENVO:01000003 | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | ENVO:01000003 | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | ENVO:01000003 | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Identity, definition and synonym

identity: supported. Targets: ENVO:01000003.

Preserve the physical-well identity, exact grounding, related plural synonym, source definition, category and native REVIEWED status. Well, sampled fluid and laboratory culture remain distinct.

### Independent parent contributions

grounding: concern. Targets: ENVO:01000003.

ENVO:00000026 well is strictly broader. habitatmech:GOLD.151ba43519 describes the surrounding deep continental system; exclude only its exact source contribution.

### Attestations, taxon and source units

provenance: supported. Targets: ENVO:01000003.

Keep both item-level decisions, separate ORGANISM/TAXON counts, PREGO score 4, rank 1 and candidate pool 1. JCM supports the species association through this isolate, but not abundance or specimen-level assignment of frozen GOLD records. The separate later 80-BioSample inventory is not summed into those counts.

### Direction, typing and experimental scope

graph: supported. Targets: ENVO:01000003.

The first two edges encode provenance; the final two encode strain metabolism and a measured chemical product. Nodes distinguish HABITAT, TAXON, BIOLOGICAL_PROCESS and CHEMICAL. No species identifier is used as strain grounding. No enzyme or protein node is asserted.

### Committed target, sources and current finding families

provenance: supported. Targets: ENVO:01000003.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: ENVO:01000003.

The authors report hydrogen in the headspace of a glucose-fermenting culture of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. This is a qualitative isolate product report. Quantitative glucose-versus-blank differences, field hydrogen flux, and indigenous reservoir origin were not established; the authors raised injected seawater as an alternative source. Previous assessment read original journal article text through a browser-accessible copy. Local direct PDF retrieval returned HTTP 404; list returned {}, get returned 1. No valid local article or publication receipt identified in the captured source materials.

## Findings

### F1: A containing environmental system is treated as a superclass

major / open / confirmed; issue key: envo-01000003-location-context-as-parent.

The reviewed exact-path exclusion removes only the GOLD deep-subsurface contribution while retaining the independent well parent.

### F2: The supported culture example remains unapplied

minor / open / confirmed; issue key: envo-01000003-causal-example-missing.

At c384 this habitat has no instance of the selected graph. The authors report hydrogen in the headspace of a glucose-fermenting culture of OCT74T, isolated from formation fluids sampled at Bombay High wellheads.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected graph and source-table correction for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_well.yaml; Complete baseline record and native source attestations | supports | ENVO:01000003 has grounding EXACT and mapping status REVIEWED. Current source identifiers and paths include ENVO:01000003, Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well, gold.ecosystem:4604, gold.ecosystem:4605, habitatmech:GOLD.ddc48406ff, habitatmech:PREGO.5a74361f7a. |
| E2 | .temp/soil-causal-20261210/oil-well-oceanotoga2011-d44/context.json; Decisions 1247/1470; PATHS 747; GOLD path 815; PREGO habitat 716/taxon 7274; ontology physical rows 6622/7522, subclass 5650 | supports | Exact native rows, retained definition, well superclass, source paths, synonym and association were read. Fresh selected rows equal the previously inspected context; current files are hash-bound. |
| E3 | data/habitats/terrestrial/deep_subsurface.yaml; Whole parent record | supports | A deep continental environmental system is a containing context, not a superclass of constructed oil wells. Its separate graph is not transferred. |
| E4 | https://doi.org/10.1099/ijs.0.018036-0; Original journal text pp. 554–558: sampling, isolation, metabolism and analytical methods, species description | supports | The selected source supports a strain-specific qualitative fermentation example and explicitly leaves native reservoir origin uncertain. |
| E6 | https://www.jcm.riken.jp/cgi-bin/jcm/jcm_number?JCM=15580; JCM 15580 strain aliases and source | supports | The culture catalogue corroborates OCT74T identity and oil-wellhead isolation. It does not establish prevalence or identify the frozen GOLD specimens. |
| E7 | .temp/soil-causal-20261210/oil-well-oceanotoga2011-d44/source-reading.json; Reading scope, analytical limits and observed acquisition outcomes | supports | Original cached article text and publisher identity were read. No valid local original was obtained or shared; generic library failure and HTTP 404 are recorded without an approval-rejection inference. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only causal_graphs, curation_history, parent_habitats change on this owner. The expected complete result has SHA-256 c674f1dcb2a40a5439ae13bbe1c47f5d708180840bfb25855e8ecd9a85449f69. |
| C384I | data/habitats/terrestrial/oil_well.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| C384S | https://doi.org/10.1099/ijs.0.018036-0; Sampling, fermentation Results and species description, printed pp. 554–558. Original journal-text locator and publisher DOI are recorded in source-reading.json. Table 2 OCR column positions and figure pixels are not relied upon. | supports | The authors report hydrogen in the headspace of a glucose-fermenting culture of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. This is a qualitative isolate product report. Quantitative glucose-versus-blank differences, field hydrogen flux, and indigenous reservoir origin were not established; the authors raised injected seawater as an alternative source. Previous assessment read original journal article text through a browser-accessible copy. Local direct PDF retrieval returned HTTP 404; list returned {}, get returned 1. No valid local article or publication receipt identified in the captured source materials. |

## Limits And Additional Notes

- This is a qualitative isolate product report. Quantitative glucose-versus-blank differences, field hydrogen flux, and indigenous reservoir origin were not established; the authors raised injected seawater as an alternative source.
- Previous assessment read original journal article text through a browser-accessible copy. Local direct PDF retrieval returned HTTP 404; list returned {}, get returned 1. No valid local article or publication receipt identified in the captured source materials.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102507Z-oil-well-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Oil well — measured isolate metabolism and exact contextual-parent correction
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:07.834532Z'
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
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: context
  - path: data/habitats/terrestrial/oil_well.yaml
    sha256: 64933340b6261b889031686bd78df1253b6dc55eeb2e6706ac800aa800973d20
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000003
  path: data/habitats/terrestrial/oil_well.yaml
  label: oil well
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_well.yaml
    role: Authoritative causal overlay
summary: The authors report hydrogen in the headspace of a glucose-fermenting culture
  of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. The
  constructed well retains its well parent. Its surrounding deep subsurface is a location
  context.
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000003
  exclusions:
  - target: Reservoir-wide physiology, field fluxes and the earlier Chen 2017 assay
    reason: Not established by the selected culture example.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - ENVO:01000003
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
  - ENVO:01000003
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:01000003
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_well.yaml
  locator: Complete baseline record and native source attestations
  summary: ENVO:01000003 has grounding EXACT and mapping status REVIEWED. Current
    source identifiers and paths include ENVO:01000003, Environmental > Terrestrial
    > Deep subsurface > Oil well, gold.ecosystem:4604, gold.ecosystem:4605, habitatmech:GOLD.ddc48406ff,
    habitatmech:PREGO.5a74361f7a.
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  snapshot_sha256: 64933340b6261b889031686bd78df1253b6dc55eeb2e6706ac800aa800973d20
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-well-oceanotoga2011-d44/context.json
  locator: Decisions 1247/1470; PATHS 747; GOLD path 815; PREGO habitat 716/taxon
    7274; ontology physical rows 6622/7522, subclass 5650
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  summary: Exact native rows, retained definition, well superclass, source paths,
    synonym and association were read. Fresh selected rows equal the previously inspected
    context; current files are hash-bound.
  snapshot_sha256: ada034f94782214c7bd044bb5817771833c12eb3fb1bce14482e40d0aa0f5b06
- evidence_id: E3
  kind: record_content
  reference: data/habitats/terrestrial/deep_subsurface.yaml
  locator: Whole parent record
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  summary: A deep continental environmental system is a containing context, not a
    superclass of constructed oil wells. Its separate graph is not transferred.
  snapshot_sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.018036-0
  locator: 'Original journal text pp. 554–558: sampling, isolation, metabolism and
    analytical methods, species description'
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  summary: The selected source supports a strain-specific qualitative fermentation
    example and explicitly leaves native reservoir origin uncertain.
- evidence_id: E6
  kind: database
  reference: https://www.jcm.riken.jp/cgi-bin/jcm/jcm_number?JCM=15580
  locator: JCM 15580 strain aliases and source
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  summary: The culture catalogue corroborates OCT74T identity and oil-wellhead isolation.
    It does not establish prevalence or identify the frozen GOLD specimens.
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-well-oceanotoga2011-d44/source-reading.json
  locator: Reading scope, analytical limits and observed acquisition outcomes
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  summary: Original cached article text and publisher identity were read. No valid
    local original was obtained or shared; generic library failure and HTTP 404 are
    recorded without an approval-rejection inference.
  snapshot_sha256: cd5366769c71e308bae2dfa3bc64ae075c90a825502bef5720f6b8fba762230c
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only causal_graphs, curation_history, parent_habitats
    change on this owner. The expected complete result has SHA-256 c674f1dcb2a40a5439ae13bbe1c47f5d708180840bfb25855e8ecd9a85449f69.
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  snapshot_sha256: c674f1dcb2a40a5439ae13bbe1c47f5d708180840bfb25855e8ecd9a85449f69
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/oil_well.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
  snapshot_sha256: 64933340b6261b889031686bd78df1253b6dc55eeb2e6706ac800aa800973d20
- evidence_id: C384S
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.018036-0
  locator: Sampling, fermentation Results and species description, printed pp. 554–558.
    Original journal-text locator and publisher DOI are recorded in source-reading.json.
    Table 2 OCR column positions and figure pixels are not relied upon.
  summary: The authors report hydrogen in the headspace of a glucose-fermenting culture
    of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. This
    is a qualitative isolate product report. Quantitative glucose-versus-blank differences,
    field hydrogen flux, and indigenous reservoir origin were not established; the
    authors raised injected seawater as an alternative source. Previous assessment
    read original journal article text through a browser-accessible copy. Local direct
    PDF retrieval returned HTTP 404; list returned {}, get returned 1. No valid local
    article or publication receipt identified in the captured source materials.
  accessed_at: '2026-12-15T10:25:07.834532Z'
  support: supports
findings:
- finding_id: F1
  issue_key: envo-01000003-location-context-as-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: A containing environmental system is treated as a superclass
  description: The reviewed exact-path exclusion removes only the GOLD deep-subsurface
    contribution while retaining the independent well parent.
  target_ids:
  - ENVO:01000003
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path parent exclusion
  normalization_reason: A non-broader parent is a material hierarchy error.
- finding_id: F2
  issue_key: envo-01000003-causal-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The supported culture example remains unapplied
  description: At c384 this habitat has no instance of the selected graph. The authors
    report hydrogen in the headspace of a glucose-fermenting culture of OCT74T, isolated
    from formation fluids sampled at Bombay High wellheads.
  target_ids:
  - ENVO:01000003
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E6
  - E7
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_well.yaml
    role: Authoritative causal overlay
  normalization_reason: An optional example gap remains open until application and
    acceptance; this is not absence of microbial metabolism.
assessments:
- assessment_id: A1
  area: identity
  topic: Identity, definition and synonym
  outcome: supported
  target_ids:
  - ENVO:01000003
  evidence_ids:
  - E1
  - E2
  summary: Preserve the physical-well identity, exact grounding, related plural synonym,
    source definition, category and native REVIEWED status. Well, sampled fluid and
    laboratory culture remain distinct.
- assessment_id: A2
  area: grounding
  topic: Independent parent contributions
  outcome: concern
  target_ids:
  - ENVO:01000003
  evidence_ids:
  - E2
  - E3
  summary: ENVO:00000026 well is strictly broader. habitatmech:GOLD.151ba43519 describes
    the surrounding deep continental system; exclude only its exact source contribution.
- assessment_id: A3
  area: provenance
  topic: Attestations, taxon and source units
  outcome: supported
  target_ids:
  - ENVO:01000003
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: Keep both item-level decisions, separate ORGANISM/TAXON counts, PREGO score
    4, rank 1 and candidate pool 1. JCM supports the species association through this
    isolate, but not abundance or specimen-level assignment of frozen GOLD records.
    The separate later 80-BioSample inventory is not summed into those counts.
- assessment_id: A4
  area: graph
  topic: Direction, typing and experimental scope
  outcome: supported
  target_ids:
  - ENVO:01000003
  evidence_ids:
  - E4
  - E6
  - E7
  summary: The first two edges encode provenance; the final two encode strain metabolism
    and a measured chemical product. Nodes distinguish HABITAT, TAXON, BIOLOGICAL_PROCESS
    and CHEMICAL. No species identifier is used as strain grounding. No enzyme or
    protein node is asserted.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - ENVO:01000003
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
  - ENVO:01000003
  evidence_ids:
  - E4
  - C384S
  summary: The authors report hydrogen in the headspace of a glucose-fermenting culture
    of OCT74T, isolated from formation fluids sampled at Bombay High wellheads. This
    is a qualitative isolate product report. Quantitative glucose-versus-blank differences,
    field hydrogen flux, and indigenous reservoir origin were not established; the
    authors raised injected seawater as an alternative source. Previous assessment
    read original journal article text through a browser-accessible copy. Local direct
    PDF retrieval returned HTTP 404; list returned {}, get returned 1. No valid local
    article or publication receipt identified in the captured source materials.
actions:
- action_id: R1
  description: Apply the selected graph and source-table correction for this committed
    habitat.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:01000003
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_well.yaml
    role: Authoritative causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
limitations:
- This is a qualitative isolate product report. Quantitative glucose-versus-blank
  differences, field hydrogen flux, and indigenous reservoir origin were not established;
  the authors raised injected seawater as an alternative source.
- Previous assessment read original journal article text through a browser-accessible
  copy. Local direct PDF retrieval returned HTTP 404; list returned {}, get returned
  1. No valid local article or publication receipt identified in the captured source
  materials.
links:
- https://doi.org/10.1099/ijs.0.018036-0
- https://www.jcm.riken.jp/cgi-bin/jcm/jcm_number?JCM=15580
```
