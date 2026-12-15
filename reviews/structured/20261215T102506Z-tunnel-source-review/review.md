# Tunnel — synonym scopes and bounded ice-wedge isolate evidence

- Review: 20261215T102506Z-tunnel-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:06.183468Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

In the pinned 2026-10-23 ENVO release, cave is a related synonym of tunnel. The current snapshot emits it as exact. The unique native correction changes that one ENVO annotation. The independent ENVO/PREGO collision on natural tunnel requires separate handling. The ice-wedge isolate literature does not establish a sufficiently verified temperature-response comparison.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000068 | data/habitats/terrestrial/tunnel.yaml | generated | tunnel |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | ENVO:00000068 | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | ENVO:00000068 | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | ENVO:00000068 | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Identity, hierarchy and source units

identity: supported. Targets: ENVO:00000068.

Retain the tunnel identity, definition, channel parent, TERRESTRIAL category and EXACT/SEEDED status. PREGO contributes one TAXON assertion with score 3, not an organism or sample count. No environmental measurements are present or inferred.

### Synonym scope

identity: concern. Targets: ENVO:00000068.

Both ENVO aliases should retain related scope. The cave-only native correction is feasible. Natural tunnel is left unchanged because the native guard detects the independent PREGO entry. Plural related aliases remain intact.

### Taxon association and nested material

provenance: supported. Targets: ENVO:00000068.

The exact strain and its ice-wedge source within the named Fox research tunnel are supported. This corroborates a bounded occurrence context, not ubiquitous tunnel colonization, field activity, or a new PREGO assertion count.

### Temperature-response source and molecular scope

graph: unknown. Targets: ENVO:00000068.

Author-associated text reports altered fatty-acid composition, but temperature minus signs are corrupted in extraction and Supplementary Table S2 is unread. No exact contrast, fluidity effect, causal enzyme, protein instance or mechanism graph is accepted. Expression-module databases are not applicable to this unselected physiological claim.

### Committed target, sources and current finding families

provenance: supported. Targets: ENVO:00000068.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: ENVO:00000068.

In the pinned 2026-10-23 ENVO release, cave is a related synonym of tunnel. The current snapshot emits it as exact. The unique native correction changes that one ENVO annotation. The independent ENVO/PREGO collision on natural tunnel requires separate handling. The ice-wedge isolate literature does not establish a sufficiently verified temperature-response comparison. The retained ENVO release stanza is available locally. The tunnel-isolate screen verified publisher and strain identity information, but not the original supplementary temperature comparison.

## Findings

### F1: Cave is incorrectly represented as an exact tunnel synonym

major / open / confirmed; issue key: envo-00000068-cave-synonym-scope.

The retained ENVO source says RELATED. One reviewed native annotation row repairs the selected alias, but it is not applied.

### F2: Natural tunnel has an incorrect ENVO scope and a source collision

major / open / confirmed; issue key: envo-00000068-natural-tunnel-source-collision.

ENVO types this alias as RELATED. The current record also contains an independent PREGO RELATED alias. The native single-claim guard rejects correction of the ENVO entry while both coexist; no raw deletion or loader change is performed.

### F3: A tunnel-scoped causal graph remains unselected

minor / open / confirmed; issue key: envo-00000068-causal-evidence-gap.

The maintained record has no graph. The documented ice-wedge strain is a plausible nested habitat example, but the selected temperature-response comparison lacks inspected original supplementary details.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected source-table correction for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

### R2

Retain the natural-tunnel finding for a separately scoped source-preserving correction path.

- Trace the evidence and preserve independent source assertions. Document a successor finding when the cited limitation can be resolved.

### R3

Verify the original temperature comparison and supplement through an authorized source before selecting an isolate graph.

- Trace the evidence and preserve independent source assertions. Document a successor finding when the cited limitation can be resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tunnel.yaml; Complete baseline record and native source attestations | supports | ENVO:00000068 has grounding EXACT and mapping status SEEDED. Current source identifiers and paths include ENVO:00000068, habitatmech:PREGO.8eecb247fe. |
| E2 | .temp/soil-causal-20261210/tunnel-katayama2009-d44/context.json; PATHS 460; PREGO habitat 662 and taxon 3610; ontology 6662/9663; subclass 4699 | supports | Exact source rows, counts, scores, aliases and broader channel parent were read. No owner row was found in the six enumerated curator tables. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained release 2026-10-23; complete ENVO:00000068 stanza | supports | The retained original types cave and natural tunnel as RELATED. It preserves tunnel as the canonical identity and channel as its subclass parent. This is evidence from the pinned original, not a claim about a freshly downloaded release. |
| E4 | src/habitatmech/curate/record_annotation_corrections.py; Complete loader and apply_record_annotation_corrections preconditions | supports | Synonym repair requires the entire text-matched set to equal one expected source/type pair. The coexisting ENVO and PREGO natural tunnel entries fail that condition. |
| E6 | PMID:19244426; Katayama et al. 2009, publisher abstract and author-associated extracted main scientific text | supports | AHU1791T originated from an ice wedge in the Fox permafrost tunnel and is equivalent to DSM 21135/NBRC 104264. The reported fatty-acid temperature response needs original supplementary verification before a graph is selected. |
| E7 | .temp/soil-causal-20261210/tunnel-katayama2009-d44/source-screening.json; Bounded source reading, lookup receipts and access limitations | supports | The shared catalog lookup returned an empty result and retrieval failed generically. Direct publisher access returned HTTP 403. No original PDF or Supplementary Table S2 was acquired or read. |
| E8 | https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00104264&amp;ID=NBRC; NBRC 104264 aliases and isolation source | supports | The culture collection confirms AHU 1791/DSM 21135 equivalence and ice-wedge origin in Fox, Alaska. |
| E9 | https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1121924; Strain name, rank and identifier | supports | NCBI taxon 1121924 identifies Glaciibacter superstes DSM 21135. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only curation_history, synonyms change on this owner. The expected complete result has SHA-256 57bcb1ca419fb2aeec47e0706507e9759d97564c9524b56aee4a7e16ab64aa4f. |
| C384I | data/habitats/terrestrial/tunnel.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |

## Limits And Additional Notes

- The Katayama study supports the ice-wedge provenance. The temperature comparison remains unverified in the original supplementary material.
- The retained ENVO release stanza is available locally. The tunnel-isolate screen verified publisher and strain identity information, but not the original supplementary temperature comparison.
- The graph remains open. Only the uniquely keyed cave synonym can be corrected with this proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102506Z-tunnel-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Tunnel — synonym scopes and bounded ice-wedge isolate evidence
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:06.183468Z'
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
  - path: data/habitats/terrestrial/tunnel.yaml
    sha256: 2662cac34ed8a3bcedd2e918e49d70e78deda059b0c80e756b30904e6178ec00
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000068
  path: data/habitats/terrestrial/tunnel.yaml
  label: tunnel
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Supported unique-text annotation correction
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Future evidence-backed graph overlay
summary: In the pinned 2026-10-23 ENVO release, cave is a related synonym of tunnel.
  The current snapshot emits it as exact. The unique native correction changes that
  one ENVO annotation. The independent ENVO/PREGO collision on natural tunnel requires
  separate handling. The ice-wedge isolate literature does not establish a sufficiently
  verified temperature-response comparison.
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000068
  exclusions:
  - target: Universal tunnel physiology and field adaptation
    reason: Evidence concerns an ice-wedge-derived strain; original quantitative supplement
      remains unread.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - ENVO:00000068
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
  - ENVO:00000068
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:00000068
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tunnel.yaml
  locator: Complete baseline record and native source attestations
  summary: ENVO:00000068 has grounding EXACT and mapping status SEEDED. Current source
    identifiers and paths include ENVO:00000068, habitatmech:PREGO.8eecb247fe.
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  snapshot_sha256: 2662cac34ed8a3bcedd2e918e49d70e78deda059b0c80e756b30904e6178ec00
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/tunnel-katayama2009-d44/context.json
  locator: PATHS 460; PREGO habitat 662 and taxon 3610; ontology 6662/9663; subclass
    4699
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: Exact source rows, counts, scores, aliases and broader channel parent were
    read. No owner row was found in the six enumerated curator tables.
  snapshot_sha256: db6762cef338edc5c5e632a909ab883bb21f4b0e54197c757469973d4ace497a
- evidence_id: E3
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained release 2026-10-23; complete ENVO:00000068 stanza
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: The retained original types cave and natural tunnel as RELATED. It preserves
    tunnel as the canonical identity and channel as its subclass parent. This is evidence
    from the pinned original, not a claim about a freshly downloaded release.
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: record_content
  reference: src/habitatmech/curate/record_annotation_corrections.py
  locator: Complete loader and apply_record_annotation_corrections preconditions
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: Synonym repair requires the entire text-matched set to equal one expected
    source/type pair. The coexisting ENVO and PREGO natural tunnel entries fail that
    condition.
  snapshot_sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
- evidence_id: E6
  kind: primary_source
  reference: PMID:19244426
  locator: Katayama et al. 2009, publisher abstract and author-associated extracted
    main scientific text
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: AHU1791T originated from an ice wedge in the Fox permafrost tunnel and
    is equivalent to DSM 21135/NBRC 104264. The reported fatty-acid temperature response
    needs original supplementary verification before a graph is selected.
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/tunnel-katayama2009-d44/source-screening.json
  locator: Bounded source reading, lookup receipts and access limitations
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: The shared catalog lookup returned an empty result and retrieval failed
    generically. Direct publisher access returned HTTP 403. No original PDF or Supplementary
    Table S2 was acquired or read.
  snapshot_sha256: 0164582cb5702b8e716a2b9c4d189413285c17236ce4c8d6d4f444eced32f139
- evidence_id: E8
  kind: database
  reference: https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00104264&ID=NBRC
  locator: NBRC 104264 aliases and isolation source
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: The culture collection confirms AHU 1791/DSM 21135 equivalence and ice-wedge
    origin in Fox, Alaska.
- evidence_id: E9
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1121924
  locator: Strain name, rank and identifier
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  summary: NCBI taxon 1121924 identifies Glaciibacter superstes DSM 21135.
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only curation_history, synonyms change on this
    owner. The expected complete result has SHA-256 57bcb1ca419fb2aeec47e0706507e9759d97564c9524b56aee4a7e16ab64aa4f.
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  snapshot_sha256: 57bcb1ca419fb2aeec47e0706507e9759d97564c9524b56aee4a7e16ab64aa4f
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/tunnel.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:06.183468Z'
  support: supports
  snapshot_sha256: 2662cac34ed8a3bcedd2e918e49d70e78deda059b0c80e756b30904e6178ec00
findings:
- finding_id: F1
  issue_key: envo-00000068-cave-synonym-scope
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Cave is incorrectly represented as an exact tunnel synonym
  description: The retained ENVO source says RELATED. One reviewed native annotation
    row repairs the selected alias, but it is not applied.
  target_ids:
  - ENVO:00000068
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
    role: Supported unique-text annotation correction
  normalization_reason: Exact equivalence overstates the source identity relation.
- finding_id: F2
  issue_key: envo-00000068-natural-tunnel-source-collision
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Natural tunnel has an incorrect ENVO scope and a source collision
  description: ENVO types this alias as RELATED. The current record also contains
    an independent PREGO RELATED alias. The native single-claim guard rejects correction
    of the ENVO entry while both coexist; no raw deletion or loader change is performed.
  target_ids:
  - ENVO:00000068
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Supported unique-text annotation correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Native precondition rejects coexisting source/type entries; separately scoped
      future work
  normalization_reason: The exact annotation overstates equivalence; preserving both
    sources requires an authoritative correction path beyond this private proposal.
- finding_id: F3
  issue_key: envo-00000068-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A tunnel-scoped causal graph remains unselected
  description: The maintained record has no graph. The documented ice-wedge strain
    is a plausible nested habitat example, but the selected temperature-response comparison
    lacks inspected original supplementary details.
  target_ids:
  - ENVO:00000068
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E6
  - E7
  - E8
  - E9
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Future evidence-backed graph overlay
  normalization_reason: This is a bounded enrichment gap; absence of a graph is not
    evidence that tunnels lack microbial processes.
assessments:
- assessment_id: A1
  area: identity
  topic: Identity, hierarchy and source units
  outcome: supported
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain the tunnel identity, definition, channel parent, TERRESTRIAL category
    and EXACT/SEEDED status. PREGO contributes one TAXON assertion with score 3, not
    an organism or sample count. No environmental measurements are present or inferred.
- assessment_id: A2
  area: identity
  topic: Synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Both ENVO aliases should retain related scope. The cave-only native correction
    is feasible. Natural tunnel is left unchanged because the native guard detects
    the independent PREGO entry. Plural related aliases remain intact.
- assessment_id: A3
  area: provenance
  topic: Taxon association and nested material
  outcome: supported
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E2
  - E6
  - E8
  - E9
  summary: The exact strain and its ice-wedge source within the named Fox research
    tunnel are supported. This corroborates a bounded occurrence context, not ubiquitous
    tunnel colonization, field activity, or a new PREGO assertion count.
- assessment_id: A4
  area: graph
  topic: Temperature-response source and molecular scope
  outcome: unknown
  target_ids:
  - ENVO:00000068
  evidence_ids:
  - E6
  - E7
  summary: Author-associated text reports altered fatty-acid composition, but temperature
    minus signs are corrupted in extraction and Supplementary Table S2 is unread.
    No exact contrast, fluidity effect, causal enzyme, protein instance or mechanism
    graph is accepted. Expression-module databases are not applicable to this unselected
    physiological claim.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - ENVO:00000068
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
  - ENVO:00000068
  evidence_ids:
  - E3
  - E6
  summary: In the pinned 2026-10-23 ENVO release, cave is a related synonym of tunnel.
    The current snapshot emits it as exact. The unique native correction changes that
    one ENVO annotation. The independent ENVO/PREGO collision on natural tunnel requires
    separate handling. The ice-wedge isolate literature does not establish a sufficiently
    verified temperature-response comparison. The retained ENVO release stanza is
    available locally. The tunnel-isolate screen verified publisher and strain identity
    information, but not the original supplementary temperature comparison.
actions:
- action_id: R1
  description: Apply the selected source-table correction for this committed habitat.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000068
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Supported unique-text annotation correction
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
- action_id: R2
  description: Retain the natural-tunnel finding for a separately scoped source-preserving
    correction path.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000068
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Supported unique-text annotation correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Native precondition rejects coexisting source/type entries; separately scoped
      future work
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Trace the evidence and preserve independent source assertions. Document a successor
    finding when the cited limitation can be resolved.
- action_id: R3
  description: Verify the original temperature comparison and supplement through an
    authorized source before selecting an isolate graph.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000068
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tunnel.yaml
    role: Future evidence-backed graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Trace the evidence and preserve independent source assertions. Document a successor
    finding when the cited limitation can be resolved.
limitations:
- The Katayama study supports the ice-wedge provenance. The temperature comparison
  remains unverified in the original supplementary material.
- The retained ENVO release stanza is available locally. The tunnel-isolate screen
  verified publisher and strain identity information, but not the original supplementary
  temperature comparison.
- The graph remains open. Only the uniquely keyed cave synonym can be corrected with
  this proposal.
links:
- https://doi.org/10.1099/ijs.0.001354-0
- https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00104264&ID=NBRC
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=1121924
```
