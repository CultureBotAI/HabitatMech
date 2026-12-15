# Burial-soil treatment and physical damage to dove radii

- Review: 20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:32:59.957195Z
- Finished UTC: 2026-12-15T10:35:54.733681Z
- Reviewer: Codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Dirrigl et al. found more damaged dove radii in Benito sandy clay than in Falfurrias loamy sand after concurrent outdoor burial. The proposed graph represents this physical comparison. The separate microbial causal evidence finding remains open. curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific inputs and projected graph unchanged.

## Scope And Provenance

The complete avian skeletal-remains target, relevant primary experiments, existing native findings and physical outcome of the three-soil pilot.

Selection: A frozen soil-cohort member with no maintained graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0b9c7e79e06f6997d006dec3b5c685498a89300d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ab6354f42c | data/habitats/host_associated/skeletonized_remains__25008b61.yaml | generated | skeletonized avian remains |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. The target-specific validation passed. |
| validate-strict | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. The target-specific validation passed. |
| validate-causal | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. The target-specific validation passed. |
| validate-strict | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. The target-specific validation passed. |
| Standalone native projection | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. Only this owner's graph changed across 3,218 complete concepts. |
| Native combined projection | passed | True | habitatmech:GOLD.ab6354f42c | Earlier proposal check at c384dd71b791. The combined projection contains 3,219 concepts. All 92 earlier prospective records retain their previously verified bytes, including the clarified Hall record. |
| Maintained application acceptance | skipped | True | habitatmech:GOLD.ab6354f42c | Prospective avian work has not been applied. |
| Post-seven context, lineage and native projection | passed | True | habitatmech:GOLD.ab6354f42c | Checked all 29 bound inputs, current native heads, the seven scoped records and byte equality of the four private projected records. |

## Scientific And Domain Assessments

### Prepared radius as skeletal-remains analogue

identity: supported. Targets: habitatmech:GOLD.ab6354f42c.

The authors removed muscle and tendon and selected dried, visibly undamaged bones. The study establishes no specimen-level relationship to GOLD.

### Concurrent whole-soil contrast

graph: supported. Targets: habitatmech:GOLD.ab6354f42c.

The experimental factor compares two named soils through the same 60 days and eight cycles. Five of five radii were damaged in Benito versus one of five in Falfurrias. Hidalgo had three of five. Specimens shared containers.

### Intervention and microbial evidence limits

scope: supported. Targets: habitatmech:GOLD.ab6354f42c.

The trial did not independently vary clay, test microbial mediation or determine a bone-specific response in the source inventory. The outdoor weathering time course and week-zero saline comparisons were excluded from the proposed causal edge.

### Existing findings and projected corpus

provenance: supported. Targets: habitatmech:GOLD.ab6354f42c.

The previous citation correction remains resolved and the microbial question remains open. The proposed physical edge has its own prospective finding.

### Source changes and finding lineage after the seven regenerated records

provenance: supported. Targets: habitatmech:GOLD.ab6354f42c.

curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific inputs and projected graph unchanged.

## Findings

### F1: Experimental soil contrast for dove radii awaits application

minor / open / confirmed; issue key: avian-dirrigl2022-dove-radius-soil-damage-unrepresented.

The maintained graphless owner omits the measured physical outcome from matched-duration burial of prepared dove radii in the named soils.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped whole-soil comparison for avian skeletal material and inspect the regenerated habitat.

- Verify the three denominators and the physical endpoint against Table 2.
- Preserve the separate open microbial finding and resolved citation finding.
- Record an actual native graph event and session history, inspect the forced canary, regenerate corpus and site, and run applicable QC.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/host_associated/skeletonized_remains__25008b61.yaml; Whole maintained owner | supports | The record describes skeletonized avian remains. The habitat has a curated bone-tissue parent and no maintained graph. |
| E2 | .temp/soil-causal-20261210/avian-dirrigl2022-c384/native-context.json; Exact GOLD source and authoritative table rows | supports | The exact GOLD avian skeletal-remains path identifies this owner. The experimental doves are a prepared material analogue. |
| E3 | https://doi.org/10.1016/j.quaint.2021.01.014; Sections 3.1–3.3 and 4.1–4.2, Tables 1 and 2, radius row | supports | The same-duration burial comparison reports damage to five of five radii in Benito soil, three of five in Hidalgo soil and one of five in Falfurrias soil. |
| E4 | .temp/soil-causal-20261210/avian-dirrigl2022-c384/scientific-reading.yaml; Independent comparison with the author-uploaded original | supports | The soil treatment bundles soil texture, permeability and composition. The outcome counts recovered radii. The authors used undamaged unburied bones as morphological references. |
| E5 | https://doi.org/10.1666/10041.1; Experimental Observations, Figure 3C and Table 2 | supports | Prassack's single outdoor femur establishes a temporal course for one crack. The separately enclosed materials experienced other exposure differences. |
| E6 | https://doi.org/10.1007/s12520-020-01019-z; Bone preparation and analysis, p. 4, and Table 1 | supports | The saline exposure series used untreated week-zero bones as baseline. It supplies no contemporaneous nonsaline comparator. |
| E7 | .temp/soil-causal-20261210/avian-dirrigl2022-c384/finding-head-reading.json; Native heads of both existing avian findings | supports | F19 records the citation repair. F20 remains open for a controlled microbial response. |
| E8 | .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/terminal.json; Full single-target projection | supports | The changed field contains the three cited edges. All 3,217 unrelated concepts match. |
| E9 | .temp/soil-causal-20261210/avian-dirrigl2022-c384/composed/terminal.json; Combined projection including the clarified Hall note and the alligator nest | supports | The avian record matches the standalone bytes, with the earlier projected targets preserved. |
| E10 | .temp/four-live/refreshed/seven-context-rows.json; row-by-row source comparison | supports | curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff excluded parent habitatmech:GOLD.151ba43519 for Environmental &gt; Terrestrial &gt; Deep subsurface &gt; Oil well. curation/record_annotation_corrections.tsv added 2 row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific inputs and projected graph unchanged. |
| E11 | .temp/four-live/refreshed/skeletonized_remains__25008b61/lineage-delta.json; current canonical finding heads | supports | gold-ab6354f42c-unrelated-definition-pmid 20261212T183231Z-eighteen-owners-applied-followup/F19 resolved; gold-ab6354f42c-bounded-microbial-causal-evidence-gap 20261212T183231Z-eighteen-owners-applied-followup/F20 open |
| E12 | .temp/four-live/refreshed/native-projection.json; current native projection | supports | The post-seven generator reproduced 831ab5a01997edef0613b332ea4ef604a03c5ef0624d8eadde74ab0523f930e2 for this owner. Exactly four of 3218 concepts changed in the shared projection. |

## Limits And Additional Notes

- The unit is a recovered radius. Paired bones can share a container or donor. The available counts do not establish an independent-container rate or a reported pairwise significance level.
- The natural soils differ in multiple properties. No microbial treatment response, field prevalence or cause of naturally occurring damage was measured.
- The shared catalog contained no matching PDF. The original articles were inspected through web-readable author or institutional sources. The prior archive capture is historical. Actual application and its QC remain pending.
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169. The current evidence documents the context delta, current finding lineage and four-owner native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T103554Z-skeletonized-remains--25008b61-post-seven-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: Burial-soil treatment and physical damage to dove radii
started_at: '2026-12-15T10:32:59.957195Z'
finished_at: '2026-12-15T10:35:54.733681Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: self_review
  independence_basis: The draft author inspected the primary experiments and proposed
    the graph. A second agent independently checked the selected overlay bytes against
    the original methods and tables.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Dirrigl et al. found more damaged dove radii in Benito sandy clay than in
  Falfurrias loamy sand after concurrent outdoor burial. The proposed graph represents
  this physical comparison. The separate microbial causal evidence finding remains
  open. curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
  excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial > Deep
  subsurface > Oil well. curation/record_annotation_corrections.tsv added 2 row(s)
  and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM to
  RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
  to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific
  inputs and projected graph unchanged.
source:
  git_revision: 0b9c7e79e06f6997d006dec3b5c685498a89300d
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: be919befb2045d83e8397d5cfdcd9e46a881f30ef5a7801650ef700ec2ad4913
    role: context
  - path: curation/input_retirements.tsv
    sha256: 30e52f83d8ce30ce8e87bbb40a68e8dfcfc728abff4b0bc374cdf9b2fdfeffc2
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 7b75acc2e3b53d71d86bb9a4c4870afb83c54a6f9fc5c050c60ac4ac85d3f9af
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
    sha256: 1dd4f042c04092a471986da9e803f0cec02bc09fd08c1f7d4a0b99a3eb0d9f8e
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml
    sha256: 02bf2a3952c359e7a87e4c82b23da81542a536ff62d835eed492258c7988aeae
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.ab6354f42c
  path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  label: skeletonized avian remains
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Proposed mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level grounding decision
scope:
  description: The complete avian skeletal-remains target, relevant primary experiments,
    existing native findings and physical outcome of the three-soil pilot.
  selection: A frozen soil-cohort member with no maintained graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ab6354f42c
  exclusions: []
checks:
- check_id: C1
  name: validate
  required: true
  command: just validate data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. The target-specific validation
    passed.
- check_id: C2
  name: validate-strict
  required: true
  command: just validate-strict data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. The target-specific validation
    passed.
- check_id: C3
  name: validate-causal
  required: true
  command: just validate-causal .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/causal_graphs/skeletonized_remains__25008b61.yaml
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. The target-specific validation
    passed.
- check_id: C4
  name: validate-strict
  required: true
  command: just validate-strict --out .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/strict.tsv
    .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/skeletonized_remains__25008b61.yaml
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. The target-specific validation
    passed.
- check_id: C5
  name: Standalone native projection
  command: .venv/bin/python .temp/soil-causal-20261210/avian-dirrigl2022-c384/project_with_context.py
    .temp/soil-causal-20261210/avian-dirrigl2022-c384 .temp/soil-causal-20261210/avian-dirrigl2022-c384/skeletonized_remains__25008b61.yaml
    0ed3007d0ab9b66acdb90ce8ede67ef78fd3a819eabff73ac163cb0cf5adec9d
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. Only this owner's graph changed
    across 3,218 complete concepts.
- check_id: C6
  name: Native combined projection
  command: .venv/bin/python .temp/soil-causal-20261210/compose_graph_after_clarified_queue_c384.py
    .temp/soil-causal-20261210/queued105-plan-index-c384.json .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/terminal.json
    --queue-sha 429d6accc859a1b100e873ed162ed5ddaada5020513cd3421f5beb69e8166736
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Earlier proposal check at c384dd71b791. The combined projection contains
    3,219 concepts. All 92 earlier prospective records retain their previously verified
    bytes, including the clarified Hall record.
- check_id: C7
  name: Maintained application acceptance
  command: just qc
  required: true
  status: skipped
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Prospective avian work has not been applied.
- check_id: C8
  name: Post-seven context, lineage and native projection
  command: refresh_reviews.py --seven-commit 0b9c7e79e06f6997d006dec3b5c685498a89300d
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  summary: Checked all 29 bound inputs, current native heads, the seven scoped records
    and byte equality of the four private projected records.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  locator: Whole maintained owner
  summary: The record describes skeletonized avian remains. The habitat has a curated
    bone-tissue parent and no maintained graph.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: 1dd4f042c04092a471986da9e803f0cec02bc09fd08c1f7d4a0b99a3eb0d9f8e
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/avian-dirrigl2022-c384/native-context.json
  locator: Exact GOLD source and authoritative table rows
  summary: The exact GOLD avian skeletal-remains path identifies this owner. The experimental
    doves are a prepared material analogue.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: 57a9f4542b3fe3f4a0b582ea1108f08672b60f3258e5822b92de64306d6272d2
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.quaint.2021.01.014
  locator: Sections 3.1–3.3 and 4.1–4.2, Tables 1 and 2, radius row
  summary: The same-duration burial comparison reports damage to five of five radii
    in Benito soil, three of five in Hidalgo soil and one of five in Falfurrias soil.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/avian-dirrigl2022-c384/scientific-reading.yaml
  locator: Independent comparison with the author-uploaded original
  summary: The soil treatment bundles soil texture, permeability and composition.
    The outcome counts recovered radii. The authors used undamaged unburied bones
    as morphological references.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: 3a5f90ca7137f4b9791bd72e29b49cdb080201faa00a38466f765564a8e64c08
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1666/10041.1
  locator: Experimental Observations, Figure 3C and Table 2
  summary: Prassack's single outdoor femur establishes a temporal course for one crack.
    The separately enclosed materials experienced other exposure differences.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s12520-020-01019-z
  locator: Bone preparation and analysis, p. 4, and Table 1
  summary: The saline exposure series used untreated week-zero bones as baseline.
    It supplies no contemporaneous nonsaline comparator.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
- evidence_id: E7
  kind: prior_review
  reference: .temp/soil-causal-20261210/avian-dirrigl2022-c384/finding-head-reading.json
  locator: Native heads of both existing avian findings
  summary: F19 records the citation repair. F20 remains open for a controlled microbial
    response.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: a3f0fabf9fd56f544309d9ff984a8942ba55b28becca99178d68234d3e0e5d23
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/avian-dirrigl2022-c384/proposal/terminal.json
  locator: Full single-target projection
  summary: The changed field contains the three cited edges. All 3,217 unrelated concepts
    match.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: 0f7aaf42aa7a5dbf0a73c52896db034fc1a389845a1f69a3958490dba636a693
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/avian-dirrigl2022-c384/composed/terminal.json
  locator: Combined projection including the clarified Hall note and the alligator
    nest
  summary: The avian record matches the standalone bytes, with the earlier projected
    targets preserved.
  accessed_at: '2026-12-15T09:24:21Z'
  support: supports
  snapshot_sha256: d6e3de3f802816184fa9a886624376afaa83c543346bd6b7c725a2ccbaf328a4
- evidence_id: E10
  kind: validation
  reference: .temp/four-live/refreshed/seven-context-rows.json
  locator: row-by-row source comparison
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific
    inputs and projected graph unchanged.
  accessed_at: '2026-12-15T10:35:54.733681Z'
  support: supports
  snapshot_sha256: 632ab422974d1108a3f441fe5b87862498e7fe49f07d265e3812e3d04e2906cd
- evidence_id: E11
  kind: validation
  reference: .temp/four-live/refreshed/skeletonized_remains__25008b61/lineage-delta.json
  locator: current canonical finding heads
  summary: gold-ab6354f42c-unrelated-definition-pmid 20261212T183231Z-eighteen-owners-applied-followup/F19
    resolved; gold-ab6354f42c-bounded-microbial-causal-evidence-gap 20261212T183231Z-eighteen-owners-applied-followup/F20
    open
  accessed_at: '2026-12-15T10:35:54.733681Z'
  support: supports
  snapshot_sha256: ed64a3aa76bc9aec49ec288ed295af75caa0f5c844cafce931d6049900b5caf8
- evidence_id: E12
  kind: validation
  reference: .temp/four-live/refreshed/native-projection.json
  locator: current native projection
  summary: The post-seven generator reproduced 831ab5a01997edef0613b332ea4ef604a03c5ef0624d8eadde74ab0523f930e2
    for this owner. Exactly four of 3218 concepts changed in the shared projection.
  accessed_at: '2026-12-15T10:35:54.733681Z'
  support: supports
  snapshot_sha256: 56a39dcdb690daa5f22bf6fccbcafc87e5484502fa83ab0d4763930ef60e0f9b
assessments:
- assessment_id: A1
  area: identity
  topic: Prepared radius as skeletal-remains analogue
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The authors removed muscle and tendon and selected dried, visibly undamaged
    bones. The study establishes no specimen-level relationship to GOLD.
- assessment_id: A2
  area: graph
  topic: Concurrent whole-soil contrast
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E3
  - E4
  - E8
  summary: The experimental factor compares two named soils through the same 60 days
    and eight cycles. Five of five radii were damaged in Benito versus one of five
    in Falfurrias. Hidalgo had three of five. Specimens shared containers.
- assessment_id: A3
  area: scope
  topic: Intervention and microbial evidence limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E7
  summary: The trial did not independently vary clay, test microbial mediation or
    determine a bone-specific response in the source inventory. The outdoor weathering
    time course and week-zero saline comparisons were excluded from the proposed causal
    edge.
- assessment_id: A4
  area: provenance
  topic: Existing findings and projected corpus
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E7
  - E8
  - E9
  summary: The previous citation correction remains resolved and the microbial question
    remains open. The proposed physical edge has its own prospective finding.
- assessment_id: A5
  area: provenance
  topic: Source changes and finding lineage after the seven regenerated records
  outcome: supported
  summary: curation/gold_parent_exclusions.tsv added 1 row(s) and removed 0. habitatmech:GOLD.ddc48406ff
    excluded parent habitatmech:GOLD.151ba43519 for Environmental > Terrestrial >
    Deep subsurface > Oil well. curation/record_annotation_corrections.tsv added 2
    row(s) and removed 0. ENVO:00000068 changed synonym_type for cave from EXACT_SYNONYM
    to RELATED_SYNONYM. ENVO:00000501 changed synonym_type for BOTTOM from EXACT_SYNONYM
    to BROAD_SYNONYM.  These context edits leave the skeletonized avian remains scientific
    inputs and projected graph unchanged.
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E10
  - E11
  - E12
findings:
- finding_id: F1
  issue_key: avian-dirrigl2022-dove-radius-soil-damage-unrepresented
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Experimental soil contrast for dove radii awaits application
  description: The maintained graphless owner omits the measured physical outcome
    from matched-duration burial of prepared dove radii in the named soils.
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Proposed mechanism overlay
actions:
- action_id: R1
  description: Apply the scoped whole-soil comparison for avian skeletal material
    and inspect the regenerated habitat.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/skeletonized_remains__25008b61.yaml
    role: Proposed mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the three denominators and the physical endpoint against Table 2.
  - Preserve the separate open microbial finding and resolved citation finding.
  - Record an actual native graph event and session history, inspect the forced canary,
    regenerate corpus and site, and run applicable QC.
limitations:
- The unit is a recovered radius. Paired bones can share a container or donor. The
  available counts do not establish an independent-container rate or a reported pairwise
  significance level.
- The natural soils differ in multiple properties. No microbial treatment response,
  field prevalence or cause of naturally occurring damage was measured.
- The shared catalog contained no matching PDF. The original articles were inspected
  through web-readable author or institutional sources. The prior archive capture
  is historical. Actual application and its QC remain pending.
links:
- https://doi.org/10.1016/j.quaint.2021.01.014
- https://doi.org/10.1666/10041.1
- https://doi.org/10.1007/s12520-020-01019-z
notes:
- Earlier primary-source readings and their recorded checks are retained from c384dd71b7917fc104fb73438564508349d91169.
  The current evidence documents the context delta, current finding lineage and four-owner
  native projection at 0b9c7e79e06f6997d006dec3b5c685498a89300d.
```
