# Fumarole sediment: material hierarchy and nitrate-addition response

- Review: 20261213T192816Z-fumarole-sediment-hayakawa-response-v2
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T19:22:04Z
- Finished UTC: 2026-12-13T19:28:16.228126Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A fumarole is a crustal hole emitting steam and gases. Associated sediment material is not a subtype of that hole. Remove only the source-derived ENVO:00000216 context contribution and retain ENVO:00002007 sediment. A validated private projection adds the scoped Hayakawa 2013 assay graph. Application and fresh acceptance remain pending.

## Scope And Provenance

One exact sediment owner, its source-context parent, and the selected controlled treatment response.

Selection: habitatmech:GOLD.85da085211 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.85da085211 | data/habitats/terrestrial/sediment__fb8d1e0a.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.85da085211 | Actual native validation; log SHA256 7f4895481ca9d285f9e613535cf5785791de2a8d078a62dd37d9b41410d4c9e8. |
| overlay | passed | True | habitatmech:GOLD.85da085211 | Actual native validation; log SHA256 7f0f9b7ee7e442139094e5c4a70e33a8adbb6fdc2517c0b74c7b658e7689ea4d. |
| projection-strict | passed | True | habitatmech:GOLD.85da085211 | Actual native validation; log SHA256 d0521fd9fb0faab18e0e1c223f937451eef9183e2732329f1d6898b702430c03. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.85da085211 | Only causal_graphs, parent_habitats and derived exclusion history change. All 3217 other complete concepts are unchanged. |
| Maintained generation and full acceptance | unavailable | True | habitatmech:GOLD.85da085211 | The active run concerns the preceding fixed commit. This proposal still needs actual overlay/event/history application, forced canary, regeneration, rendering and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.85da085211 | Canonical frozen labels and definitions were inspected. Fresh applied-product correspondence remains required. |

## Scientific And Domain Assessments

### Scoped sediment material

identity: supported. Targets: habitatmech:GOLD.85da085211.

The Methods explicitly describe fumarole gas containing H2S emitted from the sampled mud-pool sediment. This is a scoped example of sediment associated with fumaroles, not evidence that every source member has the same chemistry or response.

### Context used as material superclass

grounding: concern. Targets: habitatmech:GOLD.85da085211.

A fumarole is a crustal hole emitting steam and gases. Associated sediment material is not a subtype of that hole. Remove only the source-derived ENVO:00000216 context contribution and retain ENVO:00002007 sediment.

### Controlled treatment response and measured endpoint

graph: supported. Targets: habitatmech:GOLD.85da085211.

One graph, three nodes, one context link and one treatment-response edge. The Methods support fumarolic material context; they do not test a gas-emission intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway partition or field flux is assigned.

### Assay applicability and inference limits

evidence: supported. Targets: habitatmech:GOLD.85da085211.

Table 2: mud-pool sulfate change 2.2 +/- 0.35 versus 0.31 +/- 0.15 mmol/L, mean +/- SD, nonoverlapping c and b letters, Tukey P&lt;0.05. This is the whole-treatment sulfate response. The riverbed sterilization experiment is not transferred to mud-pool sediment.

### Counts, optional fields and status

provenance: supported. Targets: habitatmech:GOLD.85da085211.

The frozen vocabulary path contains one node and zero count fields. The generated record correctly lacks a positive assertion count. No exact-path BioSample, triad or study row was found in the captured inventories; this does not prove habitat absence. No taxon or parameter range is inherited from the parent, and no ITEM decision or status promotion is manufactured.

### Supported changes remain unapplied

completeness: concern. Targets: habitatmech:GOLD.85da085211.

The hierarchy correction and optional graph gap remain open pending maintained application and fresh acceptance. This is not whole-corpus or exhaustive mechanism clearance.

### Current source metadata and limits of transfer

provenance: supported. Targets: habitatmech:GOLD.85da085211.

The Hayakawa gas-emitting mud-pool sediment is a scoped example of the broader fumarole-associated sediment material, not an assay of these cave samples or proof of a glaciovolcanic-cave response. No field temperature, organism or universal chemistry is inherited.

## Findings

### F1: Environmental context is incorrectly a superclass

major / open / confirmed; issue key: fumarole-sediment-context-parent.

A fumarole is a crustal hole emitting steam and gases. Associated sediment material is not a subtype of that hole. Remove only the source-derived ENVO:00000216 context contribution and retain ENVO:00002007 sediment.

### F2: Supported sediment assay graph is not maintained

minor / open / confirmed; issue key: fumarole-sediment-assay-graph-missing.

One graph, three nodes, one context link and one treatment-response edge. The Methods support fumarolic material context; they do not test a gas-emission intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway partition or field flux is assigned.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped graph and exact context-parent correction after preceding-batch acceptance.

- Wait for the preceding full QC terminal audit and required repair; refresh exact inputs and review heads before native persistence.
- Append only the inspected parent-exclusion row and causal overlay; preserve the true sediment superclass, original source path, count units, category and derived status.
- Append one actual graph event and two native histories: overlay CREATE and source-parent exclusion EDIT. Preserve private licensed originals.
- Validate the overlay and strict record, preview seed and force the target canary, inspect the complete output, then regenerate the corpus and site and review complete diffs.
- Pass reproduction, evidence, ontology-label and fresh full QC checks. Save an applied follow-up before resolving findings; retain approved provenance for off-base review commits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__fb8d1e0a.yaml; Whole maintained record | supports | NARROW/SEEDED sediment in TERRESTRIAL category. No definition, taxon, parameter or causal graph. The frozen vocabulary path contains one node and zero count fields. The generated record correctly lacks a positive assertion count. No exact-path BioSample, triad or study row was found in the captured inventories; this does not prove habitat absence. |
| E2 | .temp/soil-causal-20261210/fumarole-sediment-private/exact-context.json; PATHS row 2278; GOLD path 1722; ontology fumarole row 6800 and sediment row 7164; exact hidden/ignored-inclusive native-tree search | supports | The exact path and minted ID agree. No matching target decision, definition, parent exclusion, annotation correction, BioSample, triad or study row. Exact identifier, slug and path searches found no target review, history, overlay or research file in the named trees, including ignored files. |
| E3 | data/raw/ontology_terms.tsv; ENVO:00000216 row 6800 and full generated fumarole record; ENVO:00002007 row 7164 | supports | A fumarole is a crustal hole emitting steam and gases. Associated sediment material is not a subtype of that hole. Remove only the source-derived ENVO:00000216 context contribution and retain ENVO:00002007 sediment. |
| E4 | https://doi.org/10.1002/jgrg.20060; Hayakawa et al. 2013, original Methods 2.1-2.3 and 2.6, pages 640-642 | supports | The Methods explicitly describe fumarole gas containing H2S emitted from the sampled mud-pool sediment. This is a scoped example of sediment associated with fumaroles, not evidence that every source member has the same chemistry or response. Mud-pool KN versus CT only: sediment sampled at 10-20 cm depth, December 2009, stored 4 C; approximately 20 g dry-equivalent fresh sediment and 400 mL solution, 100 mg N/L KNO3 versus deionized water, three bottles per treatment, N2 purge, 20 C in darkness, 208 days. |
| E5 | https://doi.org/10.1002/jgrg.20060; Original Table 2 page 643; for riverbed sterilization, Results 3.2 paragraph 26 and Figure 5a page 646 | supports | Table 2: mud-pool sulfate change 2.2 +/- 0.35 versus 0.31 +/- 0.15 mmol/L, mean +/- SD, nonoverlapping c and b letters, Tukey P&lt;0.05. This is the whole-treatment sulfate response. The riverbed sterilization experiment is not transferred to mud-pool sediment. |
| E6 | .temp/soil-causal-20261210/fumarole-sediment-hayakawa2013-source-reading.json; Source identity, actual reread scope, habitat applicability, exclusions and rights | supports | One graph, three nodes, one context link and one treatment-response edge. The Methods support fumarolic material context; they do not test a gas-emission intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway partition or field flux is assigned. The licensed original remains local and was not reacquired, registered or shared. |
| E7 | .temp/soil-causal-20261210/fumarole-sediment-hayakawa2013-projection-proof.json; Native checks, exact append-only context-parent exclusion and full private corpus comparison | supports | One graph with 3 nodes and 2 edges; one parent-exclusion row. Actual maintained application, graph events, native histories and canonical review saves remain zero. |
| E8 | .temp/soil-causal-20261210/fumarole-sediment-proposal-reading.json; Whole current record, overlay, projection, diff and all three check logs | supports | Preserve source provenance, path, category, grounding and mapping status. The parent exclusion is limited to the contextual contribution; every earlier input row and all unrelated complete records are preserved. |
| E9 | .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json; Daily GOLD export 2026-12-11; exact selected BioSample/organism paths and linked studies; recorded project-reading scope | supports | All 52 BioSamples say fumarolic sediment from glaciovolcanic caves: Mount St. Helens, Mt. Erebus and Mt. Hood; studyGs0164228. The exact dates, names, identifiers and 52 project links were read. Project publication and external accession fields are empty. The frozen generated record has no assertion count; the daily BioSample count is a separate unit and snapshot. The Hayakawa gas-emitting mud-pool sediment is a scoped example of the broader fumarole-associated sediment material, not an assay of these cave samples or proof of a glaciovolcanic-cave response. No field temperature, organism or universal chemistry is inherited. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism coverage.
- The current path contains 52 fumarolic sediment BioSamples from glaciovolcanic caves at Mount St. Helens, Mt. Erebus and Mt. Hood. The Hayakawa mud-pool material is an example for the broader fumarole-associated sediment class, not an assay of these cave samples. The existing parent graph, protein examples and PREGO taxa are not inherited or scientifically cleared.
- Original main prose and selected original figures were inspected in the recorded scopes. Raw replicate data and other cited studies were not independently assessed; laboratory bottles do not establish independent landscape replication.
- Concentration change is not a daily or field-normalized rate. No exclusive causal mediator or taxon is inferred from correlations or taxonomic abundance.
- Wiley original is all rights reserved and remains private, unregistered and unshared.
- Actual maintained writes, graph events, native histories and canonical review saves are zero. The preceding full QC is still active; fresh acceptance is required after applying this proposal.
- All 256 selected BioSample rows, six organism rows and 14 study rows were read across the five-path source assessment. Ninety-nine project rows were read in full; varying fields of the 64-row and 99-row archaeological project groups were not individually read. No complete-export or external-sequence validation is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T192816Z-fumarole-sediment-hayakawa-response-v2
kind: record
repository: CultureBotAI/HabitatMech
title: 'Fumarole sediment: material hierarchy and nitrate-addition response'
started_at: '2026-12-13T19:22:04Z'
finished_at: '2026-12-13T19:28:16.228126Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate reading of complete current and projected records,
    exact source inputs, relevant parent definition and primary Methods/Results with
    original Table 2 and Figure 5. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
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
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/causal_graphs/pyrite_containing.yaml
    sha256: 08f1d6dd7605d4583a811b53ad2cdcc69b24ee8c77232094339194150d4a8f93
    role: context
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/fumarole.yaml
    sha256: 27cac6f5af8662d922b5bce2e0a23e34abbbc1ccc24751d457760e99f3523f79
    role: context
  - path: data/habitats/terrestrial/sediment__fb8d1e0a.yaml
    sha256: 964de3fc12b1e3b1c18a06414e1a517fb232de71331fcb0cb1fa42f477a6cf0e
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
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.85da085211
  path: data/habitats/terrestrial/sediment__fb8d1e0a.yaml
  label: Sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__fb8d1e0a.yaml
    role: Maintained target input
summary: A fumarole is a crustal hole emitting steam and gases. Associated sediment
  material is not a subtype of that hole. Remove only the source-derived ENVO:00000216
  context contribution and retain ENVO:00002007 sediment. A validated private projection
  adds the scoped Hayakawa 2013 assay graph. Application and fresh acceptance remain
  pending.
scope:
  description: One exact sediment owner, its source-context parent, and the selected
    controlled treatment response.
  selection: habitatmech:GOLD.85da085211 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.85da085211
  exclusions:
  - target: Exact GOLD item membership and other habitats
    reason: The selected daily GOLD metadata were assessed in the recorded scope,
      but complete item-level reconciliation with the frozen inventories and external
      archives remains incomplete. The experimental example is not assigned to every
      source member.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/sediment__fb8d1e0a.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: Actual native validation; log SHA256 7f4895481ca9d285f9e613535cf5785791de2a8d078a62dd37d9b41410d4c9e8.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/fumarole-sediment-private/sediment__fb8d1e0a.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: Actual native validation; log SHA256 7f0f9b7ee7e442139094e5c4a70e33a8adbb6fdc2517c0b74c7b658e7689ea4d.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/fumarole-sediment-private/projection-sediment__fb8d1e0a.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: Actual native validation; log SHA256 d0521fd9fb0faab18e0e1c223f937451eef9183e2732329f1d6898b702430c03.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/prepare_fumarole_sediment_hayakawa2013.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: Only causal_graphs, parent_habitats and derived exclusion history change.
    All 3217 other complete concepts are unchanged.
- check_id: C5
  name: Maintained generation and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: The active run concerns the preceding fixed commit. This proposal still
    needs actual overlay/event/history application, forced canary, regeneration, rendering
    and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.85da085211
  summary: Canonical frozen labels and definitions were inspected. Fresh applied-product
    correspondence remains required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__fb8d1e0a.yaml
  locator: Whole maintained record
  summary: NARROW/SEEDED sediment in TERRESTRIAL category. No definition, taxon, parameter
    or causal graph. The frozen vocabulary path contains one node and zero count fields.
    The generated record correctly lacks a positive assertion count. No exact-path
    BioSample, triad or study row was found in the captured inventories; this does
    not prove habitat absence.
  snapshot_sha256: 964de3fc12b1e3b1c18a06414e1a517fb232de71331fcb0cb1fa42f477a6cf0e
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/fumarole-sediment-private/exact-context.json
  locator: PATHS row 2278; GOLD path 1722; ontology fumarole row 6800 and sediment
    row 7164; exact hidden/ignored-inclusive native-tree search
  summary: The exact path and minted ID agree. No matching target decision, definition,
    parent exclusion, annotation correction, BioSample, triad or study row. Exact
    identifier, slug and path searches found no target review, history, overlay or
    research file in the named trees, including ignored files.
  snapshot_sha256: c6b043e5f8780da23bc188129a7ebe7479d88446eb04bc3c6a6e3464c23f9d7d
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000216 row 6800 and full generated fumarole record; ENVO:00002007
    row 7164
  summary: A fumarole is a crustal hole emitting steam and gases. Associated sediment
    material is not a subtype of that hole. Remove only the source-derived ENVO:00000216
    context contribution and retain ENVO:00002007 sediment.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Hayakawa et al. 2013, original Methods 2.1-2.3 and 2.6, pages 640-642
  summary: 'The Methods explicitly describe fumarole gas containing H2S emitted from
    the sampled mud-pool sediment. This is a scoped example of sediment associated
    with fumaroles, not evidence that every source member has the same chemistry or
    response. Mud-pool KN versus CT only: sediment sampled at 10-20 cm depth, December
    2009, stored 4 C; approximately 20 g dry-equivalent fresh sediment and 400 mL
    solution, 100 mg N/L KNO3 versus deionized water, three bottles per treatment,
    N2 purge, 20 C in darkness, 208 days.'
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/jgrg.20060
  locator: Original Table 2 page 643; for riverbed sterilization, Results 3.2 paragraph
    26 and Figure 5a page 646
  summary: 'Table 2: mud-pool sulfate change 2.2 +/- 0.35 versus 0.31 +/- 0.15 mmol/L,
    mean +/- SD, nonoverlapping c and b letters, Tukey P<0.05. This is the whole-treatment
    sulfate response. The riverbed sterilization experiment is not transferred to
    mud-pool sediment.'
  snapshot_sha256: 9288f6d261f94239f1af1fe910e9e7753b900bd5b2b070f0587a9c53df7fe7ac
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/fumarole-sediment-hayakawa2013-source-reading.json
  locator: Source identity, actual reread scope, habitat applicability, exclusions
    and rights
  summary: One graph, three nodes, one context link and one treatment-response edge.
    The Methods support fumarolic material context; they do not test a gas-emission
    intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway
    partition or field flux is assigned. The licensed original remains local and was
    not reacquired, registered or shared.
  snapshot_sha256: 0582cc5db6195095fe2cdf2d52fc71f2e7b23d2d5585578ed6f6e80b0f58dc78
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/fumarole-sediment-hayakawa2013-projection-proof.json
  locator: Native checks, exact append-only context-parent exclusion and full private
    corpus comparison
  summary: One graph with 3 nodes and 2 edges; one parent-exclusion row. Actual maintained
    application, graph events, native histories and canonical review saves remain
    zero.
  snapshot_sha256: 67752a37be79ad666ae84bb8fa4c1e46a22da614f9206e354d352ea7aa8f3334
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/fumarole-sediment-proposal-reading.json
  locator: Whole current record, overlay, projection, diff and all three check logs
  summary: Preserve source provenance, path, category, grounding and mapping status.
    The parent exclusion is limited to the contextual contribution; every earlier
    input row and all unrelated complete records are preserved.
  snapshot_sha256: 7639be6c175e45916befc7bb794c8763555e14e0d85f32a98fa1ca2d7af9dbb0
  accessed_at: '2026-12-13T19:25:34.462132Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json
  locator: Daily GOLD export 2026-12-11; exact selected BioSample/organism paths and
    linked studies; recorded project-reading scope
  summary: 'All 52 BioSamples say fumarolic sediment from glaciovolcanic caves: Mount
    St. Helens, Mt. Erebus and Mt. Hood; studyGs0164228. The exact dates, names, identifiers
    and 52 project links were read. Project publication and external accession fields
    are empty. The frozen generated record has no assertion count; the daily BioSample
    count is a separate unit and snapshot. The Hayakawa gas-emitting mud-pool sediment
    is a scoped example of the broader fumarole-associated sediment material, not
    an assay of these cave samples or proof of a glaciovolcanic-cave response. No
    field temperature, organism or universal chemistry is inherited.'
  snapshot_sha256: 8e76254a00c7734b3534c0b91a850917420d04d7a87d31c87af470563c910039
  accessed_at: '2026-12-13T19:28:16.228126Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Scoped sediment material
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: The Methods explicitly describe fumarole gas containing H2S emitted from
    the sampled mud-pool sediment. This is a scoped example of sediment associated
    with fumaroles, not evidence that every source member has the same chemistry or
    response.
- assessment_id: A2
  area: grounding
  topic: Context used as material superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: A fumarole is a crustal hole emitting steam and gases. Associated sediment
    material is not a subtype of that hole. Remove only the source-derived ENVO:00000216
    context contribution and retain ENVO:00002007 sediment.
- assessment_id: A3
  area: graph
  topic: Controlled treatment response and measured endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  - E8
  summary: One graph, three nodes, one context link and one treatment-response edge.
    The Methods support fumarolic material context; they do not test a gas-emission
    intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway
    partition or field flux is assigned.
- assessment_id: A4
  area: evidence
  topic: Assay applicability and inference limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E4
  - E5
  - E6
  summary: 'Table 2: mud-pool sulfate change 2.2 +/- 0.35 versus 0.31 +/- 0.15 mmol/L,
    mean +/- SD, nonoverlapping c and b letters, Tukey P<0.05. This is the whole-treatment
    sulfate response. The riverbed sterilization experiment is not transferred to
    mud-pool sediment.'
- assessment_id: A5
  area: provenance
  topic: Counts, optional fields and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: The frozen vocabulary path contains one node and zero count fields. The
    generated record correctly lacks a positive assertion count. No exact-path BioSample,
    triad or study row was found in the captured inventories; this does not prove
    habitat absence. No taxon or parameter range is inherited from the parent, and
    no ITEM decision or status promotion is manufactured.
- assessment_id: A6
  area: completeness
  topic: Supported changes remain unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E7
  - E8
  summary: The hierarchy correction and optional graph gap remain open pending maintained
    application and fresh acceptance. This is not whole-corpus or exhaustive mechanism
    clearance.
- assessment_id: A7
  area: provenance
  topic: Current source metadata and limits of transfer
  outcome: supported
  target_ids:
  - habitatmech:GOLD.85da085211
  evidence_ids:
  - E2
  - E6
  - E9
  summary: The Hayakawa gas-emitting mud-pool sediment is a scoped example of the
    broader fumarole-associated sediment material, not an assay of these cave samples
    or proof of a glaciovolcanic-cave response. No field temperature, organism or
    universal chemistry is inherited.
findings:
- finding_id: F1
  issue_key: fumarole-sediment-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Environmental context is incorrectly a superclass
  description: A fumarole is a crustal hole emitting steam and gases. Associated sediment
    material is not a subtype of that hole. Remove only the source-derived ENVO:00000216
    context contribution and retain ENVO:00002007 sediment.
  target_ids:
  - habitatmech:GOLD.85da085211
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; a supported optional
    graph gap is minor. Private validation does not resolve maintained findings.
- finding_id: F2
  issue_key: fumarole-sediment-assay-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported sediment assay graph is not maintained
  description: One graph, three nodes, one context link and one treatment-response
    edge. The Methods support fumarolic material context; they do not test a gas-emission
    intervention. No exclusive microbial mediator, donor, taxon, gene, nitrate-pathway
    partition or field flux is assigned.
  target_ids:
  - habitatmech:GOLD.85da085211
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__fb8d1e0a.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; a supported optional
    graph gap is minor. Private validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the scoped graph and exact context-parent correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.85da085211
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__fb8d1e0a.yaml
    role: Maintained target input
  generator: Native GOLD exclusion and causal-overlay loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Wait for the preceding full QC terminal audit and required repair; refresh exact
    inputs and review heads before native persistence.
  - Append only the inspected parent-exclusion row and causal overlay; preserve the
    true sediment superclass, original source path, count units, category and derived
    status.
  - 'Append one actual graph event and two native histories: overlay CREATE and source-parent
    exclusion EDIT. Preserve private licensed originals.'
  - Validate the overlay and strict record, preview seed and force the target canary,
    inspect the complete output, then regenerate the corpus and site and review complete
    diffs.
  - Pass reproduction, evidence, ontology-label and fresh full QC checks. Save an
    applied follow-up before resolving findings; retain approved provenance for off-base
    review commits.
limitations:
- Same-agent partial review, not independent peer review or exhaustive habitat-mechanism
  coverage.
- The current path contains 52 fumarolic sediment BioSamples from glaciovolcanic caves
  at Mount St. Helens, Mt. Erebus and Mt. Hood. The Hayakawa mud-pool material is
  an example for the broader fumarole-associated sediment class, not an assay of these
  cave samples. The existing parent graph, protein examples and PREGO taxa are not
  inherited or scientifically cleared.
- Original main prose and selected original figures were inspected in the recorded
  scopes. Raw replicate data and other cited studies were not independently assessed;
  laboratory bottles do not establish independent landscape replication.
- Concentration change is not a daily or field-normalized rate. No exclusive causal
  mediator or taxon is inferred from correlations or taxonomic abundance.
- Wiley original is all rights reserved and remains private, unregistered and unshared.
- Actual maintained writes, graph events, native histories and canonical review saves
  are zero. The preceding full QC is still active; fresh acceptance is required after
  applying this proposal.
- All 256 selected BioSample rows, six organism rows and 14 study rows were read across
  the five-path source assessment. Ninety-nine project rows were read in full; varying
  fields of the 64-row and 99-row archaeological project groups were not individually
  read. No complete-export or external-sequence validation is claimed.
links:
- .temp/soil-causal-20261210/fumarole-sediment-hayakawa2013-projection-proof.json
- .temp/soil-causal-20261210/fumarole-sediment-proposal-reading.json
- https://doi.org/10.1002/jgrg.20060
- .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json
```
