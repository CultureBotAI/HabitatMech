# Acidic hot spring: bounded sulfide inhibition and an unresolved synonym collision

- Review: 20261213T113001Z-acidic-hot-spring-sulfide-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T11:28:37.266497Z
- Finished UTC: 2026-12-13T11:30:01.145301Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph records sulfide inhibition of arsenite oxidation by the spring-derived H55 isolate. The original ENVO synonym scope also differs from the generated record, but overlapping source annotations prevent the current guarded correction. Neither finding is resolved.

## Scope And Provenance

Whole current acidic-hot-spring record, source annotation provenance and one source-isolate culture experiment.

Selection: ENVO:00002120 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002120 | data/habitats/terrestrial/acidic_hot_spring.yaml | generated | acidic hot spring |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: current-strict | passed | True | ENVO:00002120 | Actual exit zero; log SHA256 9366e49fe4b669ec66557f5e77382e1fa0855c444397c5015ee5b625a44e09a7. |
| Native focused validation: overlay | passed | True | ENVO:00002120 | Actual exit zero; log SHA256 baa6ae44cf202b28a726d2c144ff33cc4fbbec1763b4aaadfb36c95f87f23fcf. |
| Native focused validation: projection-strict | passed | True | ENVO:00002120 | Actual exit zero; log SHA256 ce9f99a176375e3351b263fa7026887944842eabaaadc54b9a8efa3af99cf2c3. |
| Maintained application and full acceptance | unavailable | True | ENVO:00002120 | Private preparation only; actual graph event/history, maintained regeneration, canary, evidence/ontology/product checks and full QC remain pending. The running QC covers the preceding committed batch. |

## Scientific And Domain Assessments

### Thermal acidic habitat and cultured source isolate

identity: supported. Targets: ENVO:00002120.

The original field description supports the acidic-hot-spring placement. Hot spring and acidic spring are strictly broader native parents. The lab culture is an experiment on a source isolate, not a replacement habitat identity.

### Controlled sulfide addition and arsenite oxidation

graph: supported. Targets: ENVO:00002120.

The graph has one context edge and one causal inhibition edge. Direct treatment comparisons support qualitative direction in H55. The experiment does not identify an oxidase target, cell killing, field flux or a universal spring response.

### Historical strains, source counts and experiment replication

provenance: supported. Targets: ENVO:00002120.

The three PREGO strains remain separate source associations. H55 is not assigned the Y04AAS1 identifier. Figure 4 reports replicate samples and two independent experiments; these are not field populations, genome counts or the three native TAXON assertions.

### Original synonym scope and overlapping annotations

scope: concern. Targets: ENVO:00002120.

The source ENVO BROAD annotation was strengthened to EXACT in the record. A same-text PREGO annotation prevents the current source-preserving guard from applying a single-row repair. Preserve the finding without deleting either source annotation or weakening the guard.

### Graph application pending

completeness: concern. Targets: ENVO:00002120.

Focused private validation does not establish applied coverage. Full maintained acceptance and an applied scientific follow-up are required before resolving the graph gap.

## Findings

### F1: Supported H55 inhibition example is not maintained

minor / open / confirmed; issue key: envo-00002120-h55-sulfide-example-missing.

The current record has no graph; a source-bounded primary experiment supports the private proposal, but it has not been applied or accepted.

### F2: Broad ENVO synonym is represented as exact and overlaps PREGO

major / open / confirmed; issue key: envo-00002120-acid-hot-spring-synonym-scope-collision.

The original acid hot spring synonym is BROAD. The generated record has an EXACT ENVO annotation and a separate RELATED PREGO annotation with the same text. The current correction guard rejects this match set; this proposal intentionally contains no annotation mutation.

## Recommended Actions And Acceptance Checks

### R1

After the fixed 53-record batch acceptance, persist the proposal and apply the exact H55 graph.

- Refresh current input hashes and all finding heads, retaining this historical proposal.
- Persist the native review before mutation; append one actual graph event and one native history.
- Force and read the complete canary, regenerate without pruning and inspect all record/product changes.
- Run required causal, strict, evidence, ontology, corpus, product and full-QC checks; commit accepted work and save an applied follow-up before resolving F1.
- Preserve all source annotations, taxa, counts, parents and EXACT/SEEDED lifecycle; retain F2.

### R2

Address the source-overlap correction capability separately with fresh acceptance evidence.

- Preserve both original source annotations and exact expected-state checks.
- Use a reviewed source-specific correction path to restore the ENVO BROAD scope while preserving PREGO RELATED scope.
- Regenerate and read the whole record, validate unrelated-record preservation and add an applied follow-up before resolving F2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/acidic_hot_spring.yaml; Complete current record | supports | EXACT/SEEDED, two strictly broader parents, four source-preserving synonym entries and three PREGO TAXON associations. No graph or environmental-parameter measurements. |
| E2 | .temp/soil-causal-20261210/acidic-hot-spring-native-rows.json; All eight exact rows | supports | Definition, parents and PATHS match the ontology slice. PREGO source labels, rank, score 3 and candidate pool 3 trace to annotated_genomes_isolates; counts are not field abundance. |
| E3 | https://purl.obolibrary.org/obo/envo.obo; ENVO 2026-10-23: acidic hot spring, hot spring and acidic spring | supports | Original acid hot spring has BROAD scope, while the generated ENVO entry is EXACT_SYNONYM. PREGO supplies a separate RELATED_SYNONYM with the same text. |
| E4 | https://doi.org/10.1128/AEM.70.3.1865-1868.2004; Sampling, isolate characterization, sulfide experiment and Figure 4 | supports | The brown-mat H55 isolate originated at about 55 degrees C and pH 3.1. In the culture assay, 60 micromolar sulfide suppresses arsenite oxidation relative to omitted sulfide. |
| E5 | .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-source-reading.json; Original PDF and rendered Figure 4 reading | supports | At 55 degrees C and pH 3.0, initial sulfide keeps the arsenate fraction low; the two-hour spike arrests its rise while omitted-sulfide cultures continue upward. Noninoculated arsenite and arsenate-plus-sulfide controls are shown. No values were digitized. |
| E6 | .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-projection-proof.json; Complete private corpus comparison | supports | Only causal_graphs changes for this owner. All 3217 unrelated complete concepts and every other target field are unchanged; no actual native history or maintained acceptance. |
| E7 | src/habitatmech/curate/record_annotation_corrections.py; apply_record_annotation_corrections: text-wide synonym match guard | supports | The guard requires the entire same-text match dictionary to equal a single expected source/scope. The two current acid hot spring annotations violate that condition, so no correction row is proposed. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive acidic-spring mechanism coverage.
- The whole current record, all eight native rows, candidate, projection and diff were read. The paper reading covers stated sections and Figure 4 pixels, not a raw-data audit or every molecular claim.
- The caption reports three replicate samples and one of two independent experiments. No exact effect size, statistical significance or site-level replication is asserted.
- The full original assay medium recipe is referenced to an earlier publication and was not independently reconstructed. Only stated experimental conditions are encoded.
- H55 source-isolate identity is used without a modern taxon or culture accession. The three inherited PREGO isolation publications and current taxonomic labels were not independently audited.
- The paper has unrelated Fe(III)/FeCl2 wording inconsistency. No iron chemistry edge, complete growth-viability mechanism or direct oxidase binding is adopted.
- The two edge citations have interpretive notes and no fabricated quotes. Quote-validator NO_QUOTE is not scientific support; support comes from the inspected primary PDF and figure.
- The PDF and derived text/render are local, with ASM all-rights-reserved marking. No upload was attempted. Library list returned an empty object; the get outcome was still pending at preparation. Native access discovery succeeded with an EuropePMC location; the selected original came from the independent university site.
- PMC web returned a browser challenge; it was not bypassed. Web screenshot calls returned text-only responses, so figure pixels were subsequently inspected from the locally rendered original PDF.
- Hidden/ignored-inclusive overlay search and native loading found no current overlay; recursive canonical review traversal found no exact prior target review.
- No canonical save, maintained mutation, actual event/history, commit or applied acceptance. The fixed 53-record batch remains frozen; F2 remains open after the graph-only plan.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T113001Z-acidic-hot-spring-sulfide-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Acidic hot spring: bounded sulfide inhibition and an unresolved synonym collision'
started_at: '2026-12-13T11:28:37.266497Z'
finished_at: '2026-12-13T11:30:01.145301Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole record, all eight
    native rows, three original ENVO stanzas, selected primary paper sections, Figure
    4 pixels, complete candidate, projection and diff. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/acidic_hot_spring.yaml
    sha256: 9326bfe55b1709079f5277eccd4cc7dbf7731c1d01c83688b89bddc811941c05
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
- target_id: ENVO:00002120
  path: data/habitats/terrestrial/acidic_hot_spring.yaml
  label: acidic hot spring
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acidic_hot_spring.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Guarded annotation correction implementation
summary: A private three-node, two-edge graph records sulfide inhibition of arsenite
  oxidation by the spring-derived H55 isolate. The original ENVO synonym scope also
  differs from the generated record, but overlapping source annotations prevent the
  current guarded correction. Neither finding is resolved.
scope:
  description: Whole current acidic-hot-spring record, source annotation provenance
    and one source-isolate culture experiment.
  selection: ENVO:00002120 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002120
  exclusions:
  - target: Universal acidic-spring mechanisms, direct enzyme inhibition and original
      PREGO isolation evidence
    reason: The selected experiment supports one historical isolate and does not identify
      the molecular inhibition site or independently resolve the three native strain
      associations.
checks:
- check_id: C1
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/acidic_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002120
  summary: Actual exit zero; log SHA256 9366e49fe4b669ec66557f5e77382e1fa0855c444397c5015ee5b625a44e09a7.
- check_id: C2
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-private/acidic_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002120
  summary: Actual exit zero; log SHA256 baa6ae44cf202b28a726d2c144ff33cc4fbbec1763b4aaadfb36c95f87f23fcf.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-private/projection-acidic_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002120
  summary: Actual exit zero; log SHA256 ce9f99a176375e3351b263fa7026887944842eabaaadc54b9a8efa3af99cf2c3.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002120
  summary: Private preparation only; actual graph event/history, maintained regeneration,
    canary, evidence/ontology/product checks and full QC remain pending. The running
    QC covers the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/acidic_hot_spring.yaml
  locator: Complete current record
  summary: EXACT/SEEDED, two strictly broader parents, four source-preserving synonym
    entries and three PREGO TAXON associations. No graph or environmental-parameter
    measurements.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: 9326bfe55b1709079f5277eccd4cc7dbf7731c1d01c83688b89bddc811941c05
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/acidic-hot-spring-native-rows.json
  locator: All eight exact rows
  summary: Definition, parents and PATHS match the ontology slice. PREGO source labels,
    rank, score 3 and candidate pool 3 trace to annotated_genomes_isolates; counts
    are not field abundance.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: cb4def81e3a79fbd5483c851cdfbb653a95a759156c434c0bd5a947a36999468
- evidence_id: E3
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: 'ENVO 2026-10-23: acidic hot spring, hot spring and acidic spring'
  summary: Original acid hot spring has BROAD scope, while the generated ENVO entry
    is EXACT_SYNONYM. PREGO supplies a separate RELATED_SYNONYM with the same text.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.70.3.1865-1868.2004
  locator: Sampling, isolate characterization, sulfide experiment and Figure 4
  summary: The brown-mat H55 isolate originated at about 55 degrees C and pH 3.1.
    In the culture assay, 60 micromolar sulfide suppresses arsenite oxidation relative
    to omitted sulfide.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: ce1fa088bc06b57b2b6bf0ea99253573af786c5e87405f94e48ef701b6e09c03
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-source-reading.json
  locator: Original PDF and rendered Figure 4 reading
  summary: At 55 degrees C and pH 3.0, initial sulfide keeps the arsenate fraction
    low; the two-hour spike arrests its rise while omitted-sulfide cultures continue
    upward. Noninoculated arsenite and arsenate-plus-sulfide controls are shown. No
    values were digitized.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: 7a8bb45901db4e6f28541527ae6b510d2d7a582163a6d94ff8e4309fd991058e
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-projection-proof.json
  locator: Complete private corpus comparison
  summary: Only causal_graphs changes for this owner. All 3217 unrelated complete
    concepts and every other target field are unchanged; no actual native history
    or maintained acceptance.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: 5d88e682ba41b1635011f3356a9041e8eb39c57dfb3163e2944dc3ccecf8872b
- evidence_id: E7
  kind: record_content
  reference: src/habitatmech/curate/record_annotation_corrections.py
  locator: 'apply_record_annotation_corrections: text-wide synonym match guard'
  summary: The guard requires the entire same-text match dictionary to equal a single
    expected source/scope. The two current acid hot spring annotations violate that
    condition, so no correction row is proposed.
  accessed_at: '2026-12-13T11:30:01.145301Z'
  support: supports
  snapshot_sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
assessments:
- assessment_id: A1
  area: identity
  topic: Thermal acidic habitat and cultured source isolate
  outcome: supported
  target_ids:
  - ENVO:00002120
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The original field description supports the acidic-hot-spring placement.
    Hot spring and acidic spring are strictly broader native parents. The lab culture
    is an experiment on a source isolate, not a replacement habitat identity.
- assessment_id: A2
  area: graph
  topic: Controlled sulfide addition and arsenite oxidation
  outcome: supported
  target_ids:
  - ENVO:00002120
  evidence_ids:
  - E4
  - E5
  - E6
  summary: The graph has one context edge and one causal inhibition edge. Direct treatment
    comparisons support qualitative direction in H55. The experiment does not identify
    an oxidase target, cell killing, field flux or a universal spring response.
- assessment_id: A3
  area: provenance
  topic: Historical strains, source counts and experiment replication
  outcome: supported
  target_ids:
  - ENVO:00002120
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The three PREGO strains remain separate source associations. H55 is not
    assigned the Y04AAS1 identifier. Figure 4 reports replicate samples and two independent
    experiments; these are not field populations, genome counts or the three native
    TAXON assertions.
- assessment_id: A4
  area: scope
  topic: Original synonym scope and overlapping annotations
  outcome: concern
  target_ids:
  - ENVO:00002120
  evidence_ids:
  - E1
  - E3
  - E7
  summary: The source ENVO BROAD annotation was strengthened to EXACT in the record.
    A same-text PREGO annotation prevents the current source-preserving guard from
    applying a single-row repair. Preserve the finding without deleting either source
    annotation or weakening the guard.
- assessment_id: A5
  area: completeness
  topic: Graph application pending
  outcome: concern
  target_ids:
  - ENVO:00002120
  evidence_ids:
  - E1
  - E6
  summary: Focused private validation does not establish applied coverage. Full maintained
    acceptance and an applied scientific follow-up are required before resolving the
    graph gap.
findings:
- finding_id: F1
  issue_key: envo-00002120-h55-sulfide-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported H55 inhibition example is not maintained
  description: The current record has no graph; a source-bounded primary experiment
    supports the private proposal, but it has not been applied or accepted.
  target_ids:
  - ENVO:00002120
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acidic_hot_spring.yaml
    role: Potential authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing source-isolate example, not a demand
    for universal causal coverage.
- finding_id: F2
  issue_key: envo-00002120-acid-hot-spring-synonym-scope-collision
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Broad ENVO synonym is represented as exact and overlaps PREGO
  description: The original acid hot spring synonym is BROAD. The generated record
    has an EXACT ENVO annotation and a separate RELATED PREGO annotation with the
    same text. The current correction guard rejects this match set; this proposal
    intentionally contains no annotation mutation.
  target_ids:
  - ENVO:00002120
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Guarded annotation correction implementation
  rule_id: docs/CURATION.md
  normalization_reason: Exact identity is stronger than the inspected ontology scope.
    The source overlap requires a distinct maintained repair, not deletion of provenance
    or a fictitious expected value.
actions:
- action_id: R1
  description: After the fixed 53-record batch acceptance, persist the proposal and
    apply the exact H55 graph.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002120
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acidic_hot_spring.yaml
    role: Potential authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current input hashes and all finding heads, retaining this historical
    proposal.
  - Persist the native review before mutation; append one actual graph event and one
    native history.
  - Force and read the complete canary, regenerate without pruning and inspect all
    record/product changes.
  - Run required causal, strict, evidence, ontology, corpus, product and full-QC checks;
    commit accepted work and save an applied follow-up before resolving F1.
  - Preserve all source annotations, taxa, counts, parents and EXACT/SEEDED lifecycle;
    retain F2.
- action_id: R2
  description: Address the source-overlap correction capability separately with fresh
    acceptance evidence.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00002120
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Guarded annotation correction implementation
  generator: Maintained record-annotation correction implementation and native seeder
  acceptance_checks:
  - Preserve both original source annotations and exact expected-state checks.
  - Use a reviewed source-specific correction path to restore the ENVO BROAD scope
    while preserving PREGO RELATED scope.
  - Regenerate and read the whole record, validate unrelated-record preservation and
    add an applied follow-up before resolving F2.
limitations:
- Same-agent partial review, not independent peer review or exhaustive acidic-spring
  mechanism coverage.
- The whole current record, all eight native rows, candidate, projection and diff
  were read. The paper reading covers stated sections and Figure 4 pixels, not a raw-data
  audit or every molecular claim.
- The caption reports three replicate samples and one of two independent experiments.
  No exact effect size, statistical significance or site-level replication is asserted.
- The full original assay medium recipe is referenced to an earlier publication and
  was not independently reconstructed. Only stated experimental conditions are encoded.
- H55 source-isolate identity is used without a modern taxon or culture accession.
  The three inherited PREGO isolation publications and current taxonomic labels were
  not independently audited.
- The paper has unrelated Fe(III)/FeCl2 wording inconsistency. No iron chemistry edge,
  complete growth-viability mechanism or direct oxidase binding is adopted.
- The two edge citations have interpretive notes and no fabricated quotes. Quote-validator
  NO_QUOTE is not scientific support; support comes from the inspected primary PDF
  and figure.
- The PDF and derived text/render are local, with ASM all-rights-reserved marking.
  No upload was attempted. Library list returned an empty object; the get outcome
  was still pending at preparation. Native access discovery succeeded with an EuropePMC
  location; the selected original came from the independent university site.
- PMC web returned a browser challenge; it was not bypassed. Web screenshot calls
  returned text-only responses, so figure pixels were subsequently inspected from
  the locally rendered original PDF.
- Hidden/ignored-inclusive overlay search and native loading found no current overlay;
  recursive canonical review traversal found no exact prior target review.
- No canonical save, maintained mutation, actual event/history, commit or applied
  acceptance. The fixed 53-record batch remains frozen; F2 remains open after the
  graph-only plan.
links:
- https://doi.org/10.1128/AEM.70.3.1865-1868.2004
- https://rcn.montana.edu/Publications/Pdf/2004/Arsentie-oxidizing%20Hydrogenobaculum%20strain%20isolated.pdf
- .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-projection-proof.json
- .temp/soil-causal-20261210/acidic-hot-spring-donahoe2004-source-reading.json
```
