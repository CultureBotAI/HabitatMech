# Crevice — calcite-fissure isolate experiment and imported oral-source concern

- Review: 20261215T102500Z-crevice-source-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:23:25.754336Z
- Finished UTC: 2026-12-15T10:25:00.740449Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone.

## Scope And Provenance

Scientific assessment of the complete committed target, current source inputs, finding lineage and the selected proposal. The thirteen other owners have disjoint records and finding families.

Selection: One reviewed habitat and its individual source rows within seven independent owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000294 | data/habitats/terrestrial/crevice.yaml | generated | crevice |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed source capture and target-scoped row changes | passed | True | ENVO:01000294 | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| Whole native projection and closed record validation | passed | True | ENVO:01000294 | Seven full generated records match the reviewed projections, including the clarified Hall variant. The other 3,211 concept objects and all filename assignments are identical. |
| Native current finding lineage | passed | True | ENVO:01000294 | All 2,795 local canonical review pairs were included in discovery. The pinned native triage found no finding family shared with the thirteen separate owners. |

## Scientific And Domain Assessments

### Rock fissure identity, definition and hierarchy

identity: supported. Targets: ENVO:01000294.

The exact ENVO identity and strictly broader geological-fracture parent are retained. The reviewed example is a deep calcite fissure; it is not a soil material or an oral anatomical site.

### Source attestations, synonym, parameters and lifecycle

provenance: supported. Targets: ENVO:01000294.

Two TAXON assertions, score 4, annotated-genomes/isolate channel, ranks and candidate pool remain unchanged. The plural is a related synonym. No environmental parameter is imported from assay settings. With no ITEM decision, EXACT/SEEDED remains truthful; the graph alone does not promote review status.

### Culture provenance and controlled response

graph: supported. Targets: ENVO:01000294.

The first three edges provide context and provenance. The final edge records the day-6 UVA-added versus PAR-alone contrast in extracted total scytonemin per dry biomass. Non-axenic cultures and triplicate experiments are explicit. No claim about biosynthetic rate, cell survival or field activity follows.

### Node types and molecular scope

graph: supported. Targets: ENVO:01000294.

The final node is the chemical scytonemin and the predicate explicitly denotes its measured biomass-normalized content. No unsupported STATE or molecular mediator is introduced. No exact taxon, strain sequence, gene or UniProt accession is inferred.

### Imported taxon association

provenance: concern. Targets: ENVO:01000294.

The original isolation source for Olsenella uli DSM 7084 is gingival. The new rock-derived isolate experiment does not validate the old imported association. Segatella oulorum is independently unverified. The annotation table cannot remove an association, and no raw row is edited.

### Committed target, sources and current finding families

provenance: supported. Targets: ENVO:01000294.

Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. The 2,795-bundle inventory yielded 0 current prior finding heads for this owner.

### Interpretable outcome and access to original evidence

evidence: supported. Targets: ENVO:01000294.

Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone. Non-axenic laboratory culture. This is pigment content at a specified time. The site paper documents colonized calcite fissures; exact UAM816 collection depth, in situ response, biosynthetic flux and a survival effect were unmeasured. Original public publisher PDF and Europe PMC JATS are preserved locally. Both registration attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013) is local and its registration also returned 1. No successful publication confirmed for those objects. Supplement retrieval timed out.

## Findings

### F1: Supported calcite-fissure isolate graph remains unapplied

minor / open / confirmed; issue key: envo-01000294-causal-evidence-gap.

At c384 this habitat has no instance of the selected graph. Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone.

### F2: Imported Olsenella association lacks verified rock-fissure support

major / open / provisional; issue key: envo-01000294-olsenella-oral-source-association.

DSMZ and NCBI identify DSM 7084 as a human gingival-crevice isolate. The generated rock-crevice association therefore requires tracing to its underlying PREGO evidence. This does not prove that every possible rock occurrence is absent.

## Recommended Actions And Acceptance Checks

### R1

Apply the selected graph for this committed habitat.

- Save the c384 scientific assessment. Apply the reviewed native inputs and record one native history per operation.
- Regenerate and inspect the full canary, compare it with its projected record and validate the affected records, overlays and histories. Check shared products and full QC on integration.

### R2

Trace the PREGO evidence for the DSM 7084 association before selecting an authoritative correction.

- Trace the evidence and preserve independent source assertions. Document a successor finding when the cited limitation can be resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/crevice.yaml; Complete baseline record and native source attestations | supports | ENVO:01000294 has grounding EXACT and mapping status SEEDED. Current source identifiers and paths include ENVO:01000294, habitatmech:PREGO.9f3a499d17. |
| E2 | .temp/soil-causal-20261210/crevice-casero2021-d44/context.json; PATHS 821; PREGO habitats 525; taxon rows 8522-8523; ontology rows 7791/8162; subclass row 6008 | supports | The frozen inputs reproduce the identity, parent, related plural synonym and score/count metadata. Exact-owner curator table rows were not found in the enumerated tables. |
| E3 | PMID:33537015; Casero et al. 2021, culture and scytonemin methods; results and Figure 3 lower panel | supports | UAM816 is a calcite-fissure isolate. A triplicate PAR versus PAR plus UVA comparison yielded higher dry-mass-normalized total scytonemin at day 6 with added UVA. |
| E4 | https://doi.org/10.5194/bg-10-2439-2013; DiRuggiero et al. 2013, sampling/mineralogy/microscopy methods, calcite results, Figure 2 and habitat discussion | supports | The cited Valle de la Luna calcite habitat contains deep fissures with colonisation reaching 20-30 mm. This supports habitat scope, not the depth of the exact UAM816 isolation point. |
| E6 | .temp/soil-causal-20261210/crevice-casero2021-d44/taxon-source-association-screening.json; DSMZ DSM 7084 isolation source and NCBI SAMN00016989 attributes; native correction scope | supports | The named Olsenella strain originated from a human gingival crevice. That source does not establish rock-fissure occurrence. Underlying PREGO assertion derivation still needs tracing. |
| E8 | .temp/soil-causal-20261210/crevice-casero2021-d44/main-source-reading.json; Complete main scientific JATS and declarations; visually inspected publisher PDF page 6 | supports | The six-day pigment-content result agrees between text and Figure 3. Culture non-axenicity, time dependence, dry-biomass normalization and uncertain redox proportions are retained. |
| E9 | .temp/soil-causal-20261210/crevice-casero2021-d44/habitat-source-reading.json; Original habitat-study reading and Figure 2 | supports | Selected primary habitat evidence establishes deep calcite fissures. Broader community adaptation and water-retention explanations are not imported as controlled mechanisms. |
| E10 | https://www.dsmz.de/collection/catalogue/details/culture/dsm-7084; DSM 7084 identity and isolation-source fields | supports | The DSMZ catalogue identifies DSM 7084, also ATCC 49627 and strain D76D-27C, as isolated from a human gingival crevice. |
| E11 | https://trace.ncbi.nlm.nih.gov/biosample/SAMN00016989; DSM 7084 BioSample attributes | supports | NCBI records a human host and oral/gingival-crevice source for the named strain. These attributes do not independently trace its later PREGO assertion. |
| C384P | src/habitatmech/seed.py; Full native projection of the reviewed candidate before its new graph event | supports | The generator reproduced this target byte-for-byte before application. With the selected rows and graphs, only causal_graphs change on this owner. The expected complete result has SHA-256 1aac04e44fc5d3a665f86e05b7e44a8f445974d66041dd69fc2fae0174ef9cd5. |
| C384I | data/habitats/terrestrial/crevice.yaml; Current tracked input rows and complete target | supports | Six curation tables changed after the earlier reading: curation/decisions.tsv, curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. Their added and removed rows contained no matches for this owner or any of its underlying source identifiers. |
| C384S | https://doi.org/10.3389/fmicb.2020.614875; Casero Results and Fig. 3 lower panel, PDF p. 6, derived casero2021-publisher-original.txt lines 326–337. DiRuggiero Fig. 2 and text, diruggiero2013-publisher-original.txt lines 321, 478, 548. | supports | Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone. Non-axenic laboratory culture. This is pigment content at a specified time. The site paper documents colonized calcite fissures; exact UAM816 collection depth, in situ response, biosynthetic flux and a survival effect were unmeasured. Original public publisher PDF and Europe PMC JATS are preserved locally. Both registration attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013) is local and its registration also returned 1. No successful publication confirmed for those objects. Supplement retrieval timed out. |

## Limits And Additional Notes

- Non-axenic laboratory culture. This is pigment content at a specified time. The site paper documents colonized calcite fissures; exact UAM816 collection depth, in situ response, biosynthetic flux and a survival effect were unmeasured.
- Original public publisher PDF and Europe PMC JATS are preserved locally. Both registration attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013) is local and its registration also returned 1. No successful publication confirmed for those objects. Supplement retrieval timed out.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T102500Z-crevice-source-review
kind: record
repository: CultureBotAI/HabitatMech
title: Crevice — calcite-fissure isolate experiment and imported oral-source concern
started_at: '2026-12-15T10:23:25.754336Z'
finished_at: '2026-12-15T10:25:00.740449Z'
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
  - path: data/habitats/terrestrial/crevice.yaml
    sha256: 17a43ebd03ef6f9306f517441ed68b502462cc92b5329dd3dcd827af108bbbce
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000294
  path: data/habitats/terrestrial/crevice.yaml
  label: crevice
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crevice.yaml
    role: Authoritative graph overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen imported source association; trace upstream before changing
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native PREGO ingestion and generated taxon association
summary: 'Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ±
  5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone.'
scope:
  description: Scientific assessment of the complete committed target, current source
    inputs, finding lineage and the selected proposal. The thirteen other owners have
    disjoint records and finding families.
  selection: One reviewed habitat and its individual source rows within seven independent
    owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000294
  exclusions:
  - target: All crevice organisms and field photoprotection
    reason: The controlled response is one culture under laboratory light exposure.
  - target: Exact molecular and sequence identity
    reason: No causal mediator or exact strain accession was verified.
checks:
- check_id: C1
  name: Committed source capture and target-scoped row changes
  required: true
  status: passed
  target_ids:
  - ENVO:01000294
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
  - ENVO:01000294
  summary: Seven full generated records match the reviewed projections, including
    the clarified Hall variant. The other 3,211 concept objects and all filename assignments
    are identical.
- check_id: C3
  name: Native current finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:01000294
  summary: All 2,795 local canonical review pairs were included in discovery. The
    pinned native triage found no finding family shared with the thirteen separate
    owners.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/crevice.yaml
  locator: Complete baseline record and native source attestations
  summary: ENVO:01000294 has grounding EXACT and mapping status SEEDED. Current source
    identifiers and paths include ENVO:01000294, habitatmech:PREGO.9f3a499d17.
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  snapshot_sha256: 17a43ebd03ef6f9306f517441ed68b502462cc92b5329dd3dcd827af108bbbce
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/crevice-casero2021-d44/context.json
  locator: PATHS 821; PREGO habitats 525; taxon rows 8522-8523; ontology rows 7791/8162;
    subclass row 6008
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: The frozen inputs reproduce the identity, parent, related plural synonym
    and score/count metadata. Exact-owner curator table rows were not found in the
    enumerated tables.
  snapshot_sha256: 015eca2a4ba6e33fa480789cab5c20191352045c05bf3cf9713a4c03c3b87d5f
- evidence_id: E3
  kind: primary_source
  reference: PMID:33537015
  locator: Casero et al. 2021, culture and scytonemin methods; results and Figure
    3 lower panel
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: UAM816 is a calcite-fissure isolate. A triplicate PAR versus PAR plus UVA
    comparison yielded higher dry-mass-normalized total scytonemin at day 6 with added
    UVA.
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-10-2439-2013
  locator: DiRuggiero et al. 2013, sampling/mineralogy/microscopy methods, calcite
    results, Figure 2 and habitat discussion
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: The cited Valle de la Luna calcite habitat contains deep fissures with
    colonisation reaching 20-30 mm. This supports habitat scope, not the depth of
    the exact UAM816 isolation point.
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/crevice-casero2021-d44/taxon-source-association-screening.json
  locator: DSMZ DSM 7084 isolation source and NCBI SAMN00016989 attributes; native
    correction scope
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: The named Olsenella strain originated from a human gingival crevice. That
    source does not establish rock-fissure occurrence. Underlying PREGO assertion
    derivation still needs tracing.
  snapshot_sha256: f48ce55376c052df465c266550b1443026d23133a5e5148e1ce88cdc9e350e59
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/crevice-casero2021-d44/main-source-reading.json
  locator: Complete main scientific JATS and declarations; visually inspected publisher
    PDF page 6
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: The six-day pigment-content result agrees between text and Figure 3. Culture
    non-axenicity, time dependence, dry-biomass normalization and uncertain redox
    proportions are retained.
  snapshot_sha256: 492e4a0cb6e9132bdc969cc26a338a49a5a1b11640551f4658d62d4131e4af70
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/crevice-casero2021-d44/habitat-source-reading.json
  locator: Original habitat-study reading and Figure 2
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: Selected primary habitat evidence establishes deep calcite fissures. Broader
    community adaptation and water-retention explanations are not imported as controlled
    mechanisms.
  snapshot_sha256: 5240b8800c1ab8cf97f3f06bd271e3418cc9dc66f217db099a5e96398c0b0cd1
- evidence_id: E10
  kind: database
  reference: https://www.dsmz.de/collection/catalogue/details/culture/dsm-7084
  locator: DSM 7084 identity and isolation-source fields
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: The DSMZ catalogue identifies DSM 7084, also ATCC 49627 and strain D76D-27C,
    as isolated from a human gingival crevice.
- evidence_id: E11
  kind: database
  reference: https://trace.ncbi.nlm.nih.gov/biosample/SAMN00016989
  locator: DSM 7084 BioSample attributes
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  summary: NCBI records a human host and oral/gingival-crevice source for the named
    strain. These attributes do not independently trace its later PREGO assertion.
- evidence_id: C384P
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Full native projection of the reviewed candidate before its new graph event
  summary: The generator reproduced this target byte-for-byte before application.
    With the selected rows and graphs, only causal_graphs change on this owner. The
    expected complete result has SHA-256 1aac04e44fc5d3a665f86e05b7e44a8f445974d66041dd69fc2fae0174ef9cd5.
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  snapshot_sha256: 1aac04e44fc5d3a665f86e05b7e44a8f445974d66041dd69fc2fae0174ef9cd5
- evidence_id: C384I
  kind: record_content
  reference: data/habitats/terrestrial/crevice.yaml
  locator: Current tracked input rows and complete target
  summary: 'Six curation tables changed after the earlier reading: curation/decisions.tsv,
    curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/input_retirements.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv.
    Their added and removed rows contained no matches for this owner or any of its
    underlying source identifiers.'
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
  snapshot_sha256: 17a43ebd03ef6f9306f517441ed68b502462cc92b5329dd3dcd827af108bbbce
- evidence_id: C384S
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2020.614875
  locator: Casero Results and Fig. 3 lower panel, PDF p. 6, derived casero2021-publisher-original.txt
    lines 326–337. DiRuggiero Fig. 2 and text, diruggiero2013-publisher-original.txt
    lines 321, 478, 548.
  summary: 'Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6
    ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR
    alone. Non-axenic laboratory culture. This is pigment content at a specified time.
    The site paper documents colonized calcite fissures; exact UAM816 collection depth,
    in situ response, biosynthetic flux and a survival effect were unmeasured. Original
    public publisher PDF and Europe PMC JATS are preserved locally. Both registration
    attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013)
    is local and its registration also returned 1. No successful publication confirmed
    for those objects. Supplement retrieval timed out.'
  accessed_at: '2026-12-15T10:25:00.740449Z'
  support: supports
findings:
- finding_id: F1
  issue_key: envo-01000294-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported calcite-fissure isolate graph remains unapplied
  description: 'At c384 this habitat has no instance of the selected graph. Day 6,
    UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6 ± 5.1 versus 11.4
    ± 3.9 micrograms total scytonemin per mg dry mass under PAR alone.'
  target_ids:
  - ENVO:01000294
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E8
  - E9
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crevice.yaml
    role: Authoritative graph overlay
  normalization_reason: A specific supported enrichment remains pending; no universal
    crevice mechanism is required or inferred.
- finding_id: F2
  issue_key: envo-01000294-olsenella-oral-source-association
  category: provenance
  severity: major
  status: open
  certainty: provisional
  title: Imported Olsenella association lacks verified rock-fissure support
  description: DSMZ and NCBI identify DSM 7084 as a human gingival-crevice isolate.
    The generated rock-crevice association therefore requires tracing to its underlying
    PREGO evidence. This does not prove that every possible rock occurrence is absent.
  target_ids:
  - ENVO:01000294
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E6
  - E10
  - E11
  - C384I
  - C384P
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen imported source association; trace upstream before changing
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native PREGO ingestion and generated taxon association
  normalization_reason: An anatomical-source association may be presented as geological
    habitat support. The upstream assertion path has not been traced, so the mismatch
    is probable and no deletion is performed.
assessments:
- assessment_id: A1
  area: identity
  topic: Rock fissure identity, definition and hierarchy
  outcome: supported
  target_ids:
  - ENVO:01000294
  evidence_ids:
  - E1
  - E2
  - E4
  - E9
  summary: The exact ENVO identity and strictly broader geological-fracture parent
    are retained. The reviewed example is a deep calcite fissure; it is not a soil
    material or an oral anatomical site.
- assessment_id: A2
  area: provenance
  topic: Source attestations, synonym, parameters and lifecycle
  outcome: supported
  target_ids:
  - ENVO:01000294
  evidence_ids:
  - E1
  - E2
  summary: Two TAXON assertions, score 4, annotated-genomes/isolate channel, ranks
    and candidate pool remain unchanged. The plural is a related synonym. No environmental
    parameter is imported from assay settings. With no ITEM decision, EXACT/SEEDED
    remains truthful; the graph alone does not promote review status.
- assessment_id: A3
  area: graph
  topic: Culture provenance and controlled response
  outcome: supported
  target_ids:
  - ENVO:01000294
  evidence_ids:
  - E3
  - E4
  - E8
  - E9
  summary: The first three edges provide context and provenance. The final edge records
    the day-6 UVA-added versus PAR-alone contrast in extracted total scytonemin per
    dry biomass. Non-axenic cultures and triplicate experiments are explicit. No claim
    about biosynthetic rate, cell survival or field activity follows.
- assessment_id: A4
  area: graph
  topic: Node types and molecular scope
  outcome: supported
  target_ids:
  - ENVO:01000294
  evidence_ids:
  - E3
  - E8
  summary: The final node is the chemical scytonemin and the predicate explicitly
    denotes its measured biomass-normalized content. No unsupported STATE or molecular
    mediator is introduced. No exact taxon, strain sequence, gene or UniProt accession
    is inferred.
- assessment_id: A5
  area: provenance
  topic: Imported taxon association
  outcome: concern
  target_ids:
  - ENVO:01000294
  evidence_ids:
  - E1
  - E2
  - E6
  - E10
  - E11
  summary: The original isolation source for Olsenella uli DSM 7084 is gingival. The
    new rock-derived isolate experiment does not validate the old imported association.
    Segatella oulorum is independently unverified. The annotation table cannot remove
    an association, and no raw row is edited.
- assessment_id: ACurrent
  area: provenance
  topic: Committed target, sources and current finding families
  outcome: supported
  target_ids:
  - ENVO:01000294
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
  - ENVO:01000294
  evidence_ids:
  - E3
  - E4
  - C384S
  summary: 'Day 6, UAM816 calcite-fissure-derived culture: UVA plus PAR gave 29.6
    ± 5.1 versus 11.4 ± 3.9 micrograms total scytonemin per mg dry mass under PAR
    alone. Non-axenic laboratory culture. This is pigment content at a specified time.
    The site paper documents colonized calcite fissures; exact UAM816 collection depth,
    in situ response, biosynthetic flux and a survival effect were unmeasured. Original
    public publisher PDF and Europe PMC JATS are preserved locally. Both registration
    attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013)
    is local and its registration also returned 1. No successful publication confirmed
    for those objects. Supplement retrieval timed out.'
actions:
- action_id: R1
  description: Apply the selected graph for this committed habitat.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000294
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/crevice.yaml
    role: Authoritative graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save the c384 scientific assessment. Apply the reviewed native inputs and record
    one native history per operation.
  - Regenerate and inspect the full canary, compare it with its projected record and
    validate the affected records, overlays and histories. Check shared products and
    full QC on integration.
- action_id: R2
  description: Trace the PREGO evidence for the DSM 7084 association before selecting
    an authoritative correction.
  finding_ids:
  - F2
  target_ids:
  - ENVO:01000294
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen imported source association; trace upstream before changing
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native PREGO ingestion and generated taxon association
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Trace the evidence and preserve independent source assertions. Document a successor
    finding when the cited limitation can be resolved.
limitations:
- Non-axenic laboratory culture. This is pigment content at a specified time. The
  site paper documents colonized calcite fissures; exact UAM816 collection depth,
  in situ response, biosynthetic flux and a survival effect were unmeasured.
- Original public publisher PDF and Europe PMC JATS are preserved locally. Both registration
  attempts returned 1. The independent DiRuggiero 2013 site PDF (10.5194/bg-10-2439-2013)
  is local and its registration also returned 1. No successful publication confirmed
  for those objects. Supplement retrieval timed out.
links:
- https://doi.org/10.3389/fmicb.2020.614875
- https://doi.org/10.5194/bg-10-2439-2013
- https://www.dsmz.de/collection/catalogue/details/culture/dsm-7084
- https://trace.ncbi.nlm.nih.gov/biosample/SAMN00016989
```
