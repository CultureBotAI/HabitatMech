# Vadose saprolite — Guaba Ridge acetate experiment

- Review: 20261215T102505Z-saprolite--5f9fb5e6-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:05.559281Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

At 1.5–1.8 m, acetate increased Fe reduction relative to the water control in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II). Four assay replicates per treatment. The nitrate-plus-acetate result was measured in deeper material from the same slurry experiment.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.29bc65288a | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml | generated | vadose zone saprolite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | habitatmech:GOLD.29bc65288a | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | habitatmech:GOLD.29bc65288a | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | habitatmech:GOLD.29bc65288a | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Qualified weathered-rock material

identity: supported. Targets: habitatmech:GOLD.29bc65288a.

Retain the minted vadose-saprolite identity, strictly broader saprolite parent, exact qualified synonym and ITEM-derived REVIEWED lifecycle. The setting exclusion preserves material identity.

### Source units and unchanged annotations

provenance: supported. Targets: habitatmech:GOLD.29bc65288a.

The exact GOLD path is retained. Separate vocabulary counts, BioSamples and triad study totals are not combined. Assay conditions are not added as native environmental parameters or characteristic taxa.

### Habitat-to-experiment context

graph: supported. Targets: habitatmech:GOLD.29bc65288a.

The selected material is intermediate saprolite. Its vadose classification is an explicit inference from the cited earlier site hydrology, not a new measurement of the assay aliquots. The deep-interface result is excluded.

### Controlled readout, node types and biological limits

graph: supported. Targets: habitatmech:GOLD.29bc65288a.

One edge encodes acetate increasing HCl-extractable Fe(II) production during an anaerobic slurry assay. It does not identify microbial mediation, genes, a protein, taxon growth, a formal C horizon or a field weathering response.

### Committed target, sources and current finding families

provenance: supported. Targets: habitatmech:GOLD.29bc65288a.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 1 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: habitatmech:GOLD.29bc65288a.

At 1.5–1.8 m, acetate increased Fe reduction relative to the water control in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II). Four assay replicates per treatment. The selected 1.5–1.8 m saprolite material was composited for the slurry assay. White supplies independent vadose-site context. Fe-reducer counts showed no significant treatment response there, and there was no matched sterile control or in situ field rate. Repository accepted manuscript and separate publisher Figure 5 PNG verified locally. White et al. site paper (10.1016/S0016-7037(97)00335-9) also verified locally. The two DOI lookups returned empty lists; both PDF gets returned 1. Local use, no redistribution license verified.

### Depth arms and the separate surface experiment

graph: supported. Targets: habitatmech:GOLD.29bc65288a.

Chemical analyses and laboratory experiments describe the eight-day slurry treatments. Only the intermediate-depth acetate versus water comparison is selected. The deep acetate-plus-nitrate arm used a different depth in that same slurry experiment. A separate surface glucose experiment used non-slurried material.

## Findings

### F1: Supported intermediate-saprolite experiment remains unapplied

minor / open / confirmed; issue key: gold-29bc65288a-causal-evidence-gap.

At c384 this habitat has no instance of the selected graph. At 1.5–1.8 m, acetate increased Fe reduction relative to the water control in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II). Four assay replicates per treatment.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected graph for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml; Complete baseline record and native source attestations | supports | habitatmech:GOLD.29bc65288a has grounding UNGROUNDED and mapping status REVIEWED. Current source identifiers and paths include Environmental &gt; Terrestrial &gt; Soil &gt; Vadose zone &gt; Saprolite, gold.ecosystem:5821, habitatmech:GOLD.29bc65288a. |
| E2 | .temp/soil-causal-20261210/hall2016-vadose-d44/context-physical-locators.json; Exact current decision, definition, exclusion, path, source and ontology rows; physical line locations | supports | The qualified material identity is distinct from its containing setting. Zero vocabulary counts are omitted; ten BioSamples and one triad study remain separate source units. |
| E3 | https://doi.org/10.1007/s10533-016-0251-3; Accepted manuscript, complete main scientific text; Methods and Results for eight-day intermediate-depth slurry experiment | supports | Acetate versus water control increases the extractable Fe(II) production rate at 1.5-1.8 m. The comparison does not isolate microbial mediation. |
| E4 | https://doi.org/10.1016/S0016-7037(97)00335-9; Study area and Methods, pp.210-211; hydrology Results and visually inspected Figure 4, p.214 | supports | Upper Guaba Ridge saprolite is historically documented as unsaturated with negative pressure heads. Perched saturation near bedrock limits transfer of the deep-interface response. |
| E5 | https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs10533-016-0251-3/MediaObjects/10533_2016_251_Fig5_HTML.gif; Public publisher Figure 5, all three panels and treatment legend | supports | At intermediate depth, acetate and control have distinct b and a groups for reduction rate. MPN counts do not show a significant amendment response there. The AAM figure is incomplete, so the complete public publisher graphic was checked. |
| E6 | .temp/soil-causal-20261210/hall2016-vadose-d44/source-reading.json; Recorded scope, original hashes, methods, limitations and local-only storage | supports | Historical hydrology is contextual evidence, not the exact 2010 aliquot moisture. Laboratory slurries, composited field sampling, extractable endpoint and absent sterile contrast remain explicit. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only causal_graphs change on this owner. The expected complete result has SHA-256 db5253292d3d6e63ccf797176c03d5c0464725d0361d25bda0ae7d1c3b5823a1. |
| C384I | data/habitats/terrestrial/saprolite__5f9fb5e6.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| C384S | https://doi.org/10.1007/s10533-016-0251-3; Hall Fig. 5a and manuscript Results lines 306–308 (hall2016-repository-original.txt lines 745–749). White hydrology pp. 210–211 and Fig. 4, p. 214. | supports | At 1.5–1.8 m, acetate increased Fe reduction relative to the water control in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II). Four assay replicates per treatment. The selected 1.5–1.8 m saprolite material was composited for the slurry assay. White supplies independent vadose-site context. Fe-reducer counts showed no significant treatment response there, and there was no matched sterile control or in situ field rate. Repository accepted manuscript and separate publisher Figure 5 PNG verified locally. White et al. site paper (10.1016/S0016-7037(97)00335-9) also verified locally. The two DOI lookups returned empty lists; both PDF gets returned 1. Local use, no redistribution license verified. |
| L1 | reviews/structured/20261211T052814Z-saprolite-applied-interface-experiment/review.yaml; F1 | supports | Current resolved finding head for saprolite-material-setting-parents. |
| H1 | .temp/soil-causal-20261210/next-seven-hall-clarification-c384/saprolite__5f9fb5e6.yaml; Final Hall candidate, assay-provenance edge | supports | Chemical analyses and laboratory experiments describe the eight-day slurry treatments. Only the intermediate-depth acetate versus water comparison is selected. The deep acetate-plus-nitrate arm used a different depth in that same slurry experiment. A separate surface glucose experiment used non-slurried material. |
| H2 | .temp/soil-causal-20261210/next-seven-hall-clarification-c384/dry-projection.json; Native projection of the seven proposals with one clarified Hall note | supports | Six full projections retain their original bytes. The Hall projection differs only in the cited assay-provenance note. There are no actual graph events in the private candidate. |
| H3 | .temp/soil-causal-20261210/next-seven-independent-soil-review-c384.json; Independent comparison of Hall's experimental methods and Figure 5, and White's hydrology and Figure 4 | supports | The independent scientific reading distinguishes the different-depth arm of the same slurry experiment from the separate surface glucose experiment. |

## Limits And Additional Notes

- The selected 1.5–1.8 m saprolite material was composited for the slurry assay. White supplies independent vadose-site context. Fe-reducer counts showed no significant treatment response there, and there was no matched sterile control or in situ field rate.
- Repository accepted manuscript and separate publisher Figure 5 PNG verified locally. White et al. site paper (10.1016/S0016-7037(97)00335-9) also verified locally. The two DOI lookups returned empty lists; both PDF gets returned 1. Local use, no redistribution license verified.
- The pressure-head evidence is historical site context. The deep treatment arm and non-slurried surface experiment are excluded from the intermediate-depth endpoint.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102505Z-saprolite--5f9fb5e6-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Vadose saprolite — Guaba Ridge acetate experiment
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:05.559281Z'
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
verdict: needs_curation
scientific_review: true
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
  - path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
    sha256: 145889e09d6ccfd9677e2b0cc36e416a340bb5045c2fda12e482669aad2d7d95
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
- target_id: habitatmech:GOLD.29bc65288a
  path: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  label: vadose zone saprolite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Potential authoritative causal overlay
summary: At 1.5–1.8 m, acetate increased Fe reduction relative to the water control
  in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II).
  Four assay replicates per treatment. The nitrate-plus-acetate result was measured
  in deeper material from the same slurry experiment.
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.29bc65288a
  exclusions:
  - target: Deep-interface, surface-soil and formal C-horizon mechanisms
    reason: These are different material scopes.
  - target: Molecular or organism-specific causal mediation
    reason: No matched sterile intervention or exact mediator is established.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - habitatmech:GOLD.29bc65288a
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
  - habitatmech:GOLD.29bc65288a
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - habitatmech:GOLD.29bc65288a
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  locator: Complete baseline record and native source attestations
  summary: habitatmech:GOLD.29bc65288a has grounding UNGROUNDED and mapping status
    REVIEWED. Current source identifiers and paths include Environmental > Terrestrial
    > Soil > Vadose zone > Saprolite, gold.ecosystem:5821, habitatmech:GOLD.29bc65288a.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: 145889e09d6ccfd9677e2b0cc36e416a340bb5045c2fda12e482669aad2d7d95
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/hall2016-vadose-d44/context-physical-locators.json
  locator: Exact current decision, definition, exclusion, path, source and ontology
    rows; physical line locations
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  summary: The qualified material identity is distinct from its containing setting.
    Zero vocabulary counts are omitted; ten BioSamples and one triad study remain
    separate source units.
  snapshot_sha256: f34b737c7b43063b5da4c897098c12a4cf2e87fdc1d151ad3e991508b2614970
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0251-3
  locator: Accepted manuscript, complete main scientific text; Methods and Results
    for eight-day intermediate-depth slurry experiment
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  summary: Acetate versus water control increases the extractable Fe(II) production
    rate at 1.5-1.8 m. The comparison does not isolate microbial mediation.
  snapshot_sha256: 4ab0ce515db9f9036493112b1e8bc7f0e7999a434a33ac53cf5307a0c82bd11a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0016-7037(97)00335-9
  locator: Study area and Methods, pp.210-211; hydrology Results and visually inspected
    Figure 4, p.214
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  summary: Upper Guaba Ridge saprolite is historically documented as unsaturated with
    negative pressure heads. Perched saturation near bedrock limits transfer of the
    deep-interface response.
  snapshot_sha256: 59049bcd0f2999eee9e453c8c0ca60eeabf0a0271828b420fe6c98c1c7ab6ea8
- evidence_id: E5
  kind: primary_source
  reference: https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs10533-016-0251-3/MediaObjects/10533_2016_251_Fig5_HTML.gif
  locator: Public publisher Figure 5, all three panels and treatment legend
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  summary: At intermediate depth, acetate and control have distinct b and a groups
    for reduction rate. MPN counts do not show a significant amendment response there.
    The AAM figure is incomplete, so the complete public publisher graphic was checked.
  snapshot_sha256: cfd51dd8b18f16d729d2c2aed3c631858ec36905099214c4cf9f72e8acd4aaac
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/hall2016-vadose-d44/source-reading.json
  locator: Recorded scope, original hashes, methods, limitations and local-only storage
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  summary: Historical hydrology is contextual evidence, not the exact 2010 aliquot
    moisture. Laboratory slurries, composited field sampling, extractable endpoint
    and absent sterile contrast remain explicit.
  snapshot_sha256: fb152c83ea45885495299b0e842d1557f3c5f97ca07b24fd055ca0cb7a247ad6
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only causal_graphs change on this owner. The
    expected complete result has SHA-256 db5253292d3d6e63ccf797176c03d5c0464725d0361d25bda0ae7d1c3b5823a1.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: db5253292d3d6e63ccf797176c03d5c0464725d0361d25bda0ae7d1c3b5823a1
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/saprolite__5f9fb5e6.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: 145889e09d6ccfd9677e2b0cc36e416a340bb5045c2fda12e482669aad2d7d95
- evidence_id: C384S
  kind: primary_source
  reference: https://doi.org/10.1007/s10533-016-0251-3
  locator: Hall Fig. 5a and manuscript Results lines 306–308 (hall2016-repository-original.txt
    lines 745–749). White hydrology pp. 210–211 and Fig. 4, p. 214.
  summary: At 1.5–1.8 m, acetate increased Fe reduction relative to the water control
    in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II).
    Four assay replicates per treatment. The selected 1.5–1.8 m saprolite material
    was composited for the slurry assay. White supplies independent vadose-site context.
    Fe-reducer counts showed no significant treatment response there, and there was
    no matched sterile control or in situ field rate. Repository accepted manuscript
    and separate publisher Figure 5 PNG verified locally. White et al. site paper
    (10.1016/S0016-7037(97)00335-9) also verified locally. The two DOI lookups returned
    empty lists; both PDF gets returned 1. Local use, no redistribution license verified.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
- evidence_id: L1
  kind: prior_review
  reference: reviews/structured/20261211T052814Z-saprolite-applied-interface-experiment/review.yaml
  locator: F1
  summary: Current resolved finding head for saprolite-material-setting-parents.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: 66340190195f5fed17634e3e92ebd72d6669f2bbc38c72e1379f787365886496
- evidence_id: H1
  kind: record_content
  reference: .temp/soil-causal-20261210/next-seven-hall-clarification-c384/saprolite__5f9fb5e6.yaml
  locator: Final Hall candidate, assay-provenance edge
  summary: Chemical analyses and laboratory experiments describe the eight-day slurry
    treatments. Only the intermediate-depth acetate versus water comparison is selected.
    The deep acetate-plus-nitrate arm used a different depth in that same slurry experiment.
    A separate surface glucose experiment used non-slurried material.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: fdbfa833d1d61927e43befa16656ba317d672e495e345d8f64ca369e987f6a31
- evidence_id: H2
  kind: validation
  reference: .temp/soil-causal-20261210/next-seven-hall-clarification-c384/dry-projection.json
  locator: Native projection of the seven proposals with one clarified Hall note
  summary: Six full projections retain their original bytes. The Hall projection differs
    only in the cited assay-provenance note. There are no actual graph events in the
    private candidate.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: bf1831ccb1a6900f6f5eab0a47d85039592de33040ff35ef7ece813b8ed2f79e
- evidence_id: H3
  kind: prior_review
  reference: .temp/soil-causal-20261210/next-seven-independent-soil-review-c384.json
  locator: Independent comparison of Hall's experimental methods and Figure 5, and
    White's hydrology and Figure 4
  summary: The independent scientific reading distinguishes the different-depth arm
    of the same slurry experiment from the separate surface glucose experiment.
  accessed_at: '2026-12-15T10:25:05.559281Z'
  support: supports
  snapshot_sha256: 29e0e81f13a07243d82083a9ee28af0cf1d7e8173f52b1bfea924a810a331841
assessments:
- assessment_id: A1
  area: identity
  topic: Qualified weathered-rock material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - E2
  summary: Retain the minted vadose-saprolite identity, strictly broader saprolite
    parent, exact qualified synonym and ITEM-derived REVIEWED lifecycle. The setting
    exclusion preserves material identity.
- assessment_id: A2
  area: provenance
  topic: Source units and unchanged annotations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - E2
  summary: The exact GOLD path is retained. Separate vocabulary counts, BioSamples
    and triad study totals are not combined. Assay conditions are not added as native
    environmental parameters or characteristic taxa.
- assessment_id: A3
  area: graph
  topic: Habitat-to-experiment context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E3
  - E4
  - E6
  summary: The selected material is intermediate saprolite. Its vadose classification
    is an explicit inference from the cited earlier site hydrology, not a new measurement
    of the assay aliquots. The deep-interface result is excluded.
- assessment_id: A4
  area: graph
  topic: Controlled readout, node types and biological limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E3
  - E5
  - E6
  summary: One edge encodes acetate increasing HCl-extractable Fe(II) production during
    an anaerobic slurry assay. It does not identify microbial mediation, genes, a
    protein, taxon growth, a formal C horizon or a field weathering response.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E1
  - C384I
  - C384P
  - L1
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers. The 2,795-bundle inventory yielded 1 current prior
    finding heads for this owner.'
- assessment_id: ASource
  area: evidence
  topic: Interpretable outcome and access to original evidence
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - E3
  - E4
  - E5
  - C384S
  summary: At 1.5–1.8 m, acetate increased Fe reduction relative to the water control
    in anaerobic saprolite slurries, measured by formation of acid-extractable Fe(II).
    Four assay replicates per treatment. The selected 1.5–1.8 m saprolite material
    was composited for the slurry assay. White supplies independent vadose-site context.
    Fe-reducer counts showed no significant treatment response there, and there was
    no matched sterile control or in situ field rate. Repository accepted manuscript
    and separate publisher Figure 5 PNG verified locally. White et al. site paper
    (10.1016/S0016-7037(97)00335-9) also verified locally. The two DOI lookups returned
    empty lists; both PDF gets returned 1. Local use, no redistribution license verified.
- assessment_id: AHall
  area: graph
  topic: Depth arms and the separate surface experiment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.29bc65288a
  evidence_ids:
  - H1
  - H2
  - H3
  summary: Chemical analyses and laboratory experiments describe the eight-day slurry
    treatments. Only the intermediate-depth acetate versus water comparison is selected.
    The deep acetate-plus-nitrate arm used a different depth in that same slurry experiment.
    A separate surface glucose experiment used non-slurried material.
findings:
- finding_id: F1
  issue_key: gold-29bc65288a-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported intermediate-saprolite experiment remains unapplied
  description: At c384 this habitat has no instance of the selected graph. At 1.5–1.8
    m, acetate increased Fe reduction relative to the water control in anaerobic saprolite
    slurries, measured by formation of acid-extractable Fe(II). Four assay replicates
    per treatment.
  target_ids:
  - habitatmech:GOLD.29bc65288a
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - C384I
  - C384P
  - H1
  - H2
  - H3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Potential authoritative causal overlay
  normalization_reason: A concrete supported enrichment is pending; no universal mechanism
    or isolated biological mediator is inferred.
actions:
- action_id: R1
  description: Apply the selected graph for this committed habitat.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.29bc65288a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saprolite__5f9fb5e6.yaml
    role: Potential authoritative causal overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
limitations:
- The selected 1.5–1.8 m saprolite material was composited for the slurry assay. White
  supplies independent vadose-site context. Fe-reducer counts showed no significant
  treatment response there, and there was no matched sterile control or in situ field
  rate.
- Repository accepted manuscript and separate publisher Figure 5 PNG verified locally.
  White et al. site paper (10.1016/S0016-7037(97)00335-9) also verified locally. The
  two DOI lookups returned empty lists; both PDF gets returned 1. Local use, no redistribution
  license verified.
- The pressure-head evidence is historical site context. The deep treatment arm and
  non-slurried surface experiment are excluded from the intermediate-depth endpoint.
links:
- https://doi.org/10.1007/s10533-016-0251-3
- https://doi.org/10.1016/S0016-7037(97)00335-9
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T052814Z-saprolite-applied-interface-experiment
  relationship: Earlier finding lineage whose current status was checked against c384.
```
