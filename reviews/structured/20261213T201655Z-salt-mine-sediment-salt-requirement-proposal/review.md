# Salt-mine sediment: isolate salt requirement and material hierarchy

- Review: 20261213T201655Z-salt-mine-sediment-salt-requirement-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T20:07:59Z
- Finished UTC: 2026-12-13T20:16:55.888038Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current sediment record has an incorrect mine-excavation superclass and no causal graph. A private proposal removes only that context parent and adds the qualitative NaCl-dependent growth response of the exact sediment-derived type strain. The graph preserves medium dependence and inconsistent reported range boundaries; it is not an in situ or community mechanism.

## Scope And Provenance

One exact salt-mine sediment owner and one strain-level culture response.

Selection: habitatmech:GOLD.1b9242774a from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1b9242774a | data/habitats/terrestrial/sediment__64de18a4.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.1b9242774a | Actual native validation; log SHA256 7a8bedeabc4a1f3adfe7dcbe5ce55257db9587d16da2db7294404bf32218bcdb. |
| overlay | passed | True | habitatmech:GOLD.1b9242774a | Actual native validation; log SHA256 894e2e216de2ef25f9a9812df7545551350f92161f6df1db231beb3e58eface3. |
| projection-strict | passed | True | habitatmech:GOLD.1b9242774a | Actual native validation; log SHA256 2fc915b0bd01432bcca0c27b81ea56e926859d4f105c2a0533cad9d3deb9ec9d. |
| Private whole-corpus isolation | passed | True | habitatmech:GOLD.1b9242774a | The complete documents of 3217 other concepts are unchanged. Target status, category, source path and five ORGANISM assertions are preserved. |
| Applied acceptance | unavailable | True | habitatmech:GOLD.1b9242774a | The active full QC covers the preceding committed batch. This private proposal still needs real events/history, forced canary, regeneration, product inspection and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.1b9242774a | Current sediment and mine identities were inspected. No new taxon ID or protein instance is assigned; fresh applied-product checks remain required. |

## Scientific And Domain Assessments

### Exact material and source scope

identity: supported. Targets: habitatmech:GOLD.1b9242774a.

The source path and strain provenance support a sediment-derived isolate example. Preserve the original concept, count unit and lifecycle status; no collection depth or community activity is established.

### Containing excavation as material superclass

grounding: concern. Targets: habitatmech:GOLD.1b9242774a.

Exclude only the GOLD salt-mine contribution and retain ENVO:00002007 sediment. Do not invent a definition or ITEM decision to remove a parent.

### Qualitative salt-dependent culture response

graph: supported. Targets: habitatmech:GOLD.1b9242774a.

The selected comparison is within nutrient agar and at 37 C. Both published ranges support growth at 10 percent and exclude zero. The graph does not resolve conflicting boundaries or quantify growth rate, statistical significance, salt-specific physiology or field response.

### Primary text and access limits

provenance: supported. Targets: habitatmech:GOLD.1b9242774a.

Original-paper identity is verified against the publisher. Web transcription is the inspected full text; neither PDF acquisition nor a shared-library original is claimed. Genome-inferred biotin pathways from another study are not evidence for this edge.

### Pending application and bounded scientific coverage

completeness: concern. Targets: habitatmech:GOLD.1b9242774a.

The maintained target remains graphless until authorized application and acceptance. The proposed graph covers one qualitative isolate response; it is not exhaustive ecological or protein coverage.

## Findings

### F1: Containing salt mine is incorrectly a sediment superclass

major / open / confirmed; issue key: salt-mine-sediment-context-parent.

Remove only the source-derived excavation parent, retaining the true sediment superclass and full source context.

### F2: A supported isolate response is absent from the maintained record

minor / open / confirmed; issue key: salt-mine-sediment-causal-graph-gap.

Add only the reviewed nutrient-agar salt comparison with its provenance, medium dependence, range discrepancy and experimental limits.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and exact hierarchy correction after preceding-batch acceptance.

- Wait for terminal audit and acceptance of the corrected fixed53 batch; refresh input pins and finding heads.
- Preserve the exact owner, source path, five ORGANISM assertions, NARROW/SEEDED status and true sediment parent. Add only the reviewed overlay and one context-parent exclusion.
- Keep the qualitative nutrient-agar comparison, medium dependence, inconsistent boundary note, missing replicate/duration limits and exact strain provenance. Do not generalize to intact sediment or add a molecular mediator.
- Append one real ADD_CAUSAL_GRAPH event and two actual native histories: overlay CREATE and parent-row EDIT.
- Validate, preview seed, force and read the complete canary, regenerate corpus/site, inspect full diffs and pass reproduction, product correspondence and fresh full QC.
- Save the applied scientific follow-up before resolving F1 and F2. Preserve original-access limitations and do not report a shared PDF.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__64de18a4.yaml; Complete maintained record | supports | NARROW/SEEDED TERRESTRIAL sediment, five ORGANISM assertions, true sediment parent plus containing salt mine; no graph, definition, taxon instances or field parameter measurements. |
| E2 | .temp/soil-causal-20261210/salt-mine-sediment-private/exact-context.json; PATHS row 1474; GOLD path row 642; ontology term row 7164; hidden/ignored-inclusive exact target search | supports | The minted owner resolves the ambiguous Sediment label to exact ecosystem path 8135. No target decision, definition, parent exclusion or prior native review was found in the inspected named inputs and trees. |
| E3 | .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json; Complete salt_mine parent; decision row 579; definition row 310 | supports | The parent is a mine excavation with ENVO:00000076 genus. Sediment material is not its subtype. The separate pending parent-owner proposal already handles its unsupported citations; this target needs only its own context-parent exclusion. |
| E4 | .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json; Selected current GOLD organism row 58352 and project row 59643 | supports | Go0103638 names DSM 21935, isolation PMID 21441370 and path 8135; Gp0103638 links the same organism. This establishes source membership, not experimental replication or an in situ process. |
| E5 | https://doi.org/10.1099/ijs.0.025502-0; Original-paper transcription pages 390-392 and 394-395; author-uploaded ResearchGate full text | supports | Isolation from Fenggang salt-mine sediment; NaCl series on nutrient agar and TSA at 37 C; qualitative nutrient-agar growth at 10 percent with salt-free condition outside both reported ranges. TSA remains nonpermissive. Range endpoints differ between text and Table 1 and are excluded from the claim. |
| E6 | https://lpsn.dsmz.de/species/fodinibius-salinus; Correct-name status and type-strain equivalence | supports | Fodinibius salinus remains the correct name; YIM D17, ACCC 10716 and DSM 21935 are equivalent type-strain designations. No active NCBI-ID verification is claimed. |
| E7 | .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json; Bounded reading, comparator limits and access receipts | supports | The full-text transcription was inspected, but no original PDF was retrieved. Native access returned NO_LEGAL_OA; the public author PDF returned HTTP403. No original was validated, registered or shared. Replicates and salt-series duration are not specified; table image was not checked. |
| E8 | .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-proof.json; Native overlay/strict checks and full-corpus isolation | supports | Three focused checks passed. One parent row and one 3-node/2-edge graph affect only the target. Actual events/history and maintained writes remain zero. |
| E9 | .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-reading.json; Complete candidate, projected record and generated diff reading | supports | The proposed source-context relation is separated from the causal response. No invented field range, pathway or status promotion is introduced. |

## Limits And Additional Notes

- Same-agent partial scientific review; not independent peer review or exhaustive mechanism coverage.
- Original-paper transcription was read in bounded relevant sections. No original PDF, table image, supplementary panel audit or raw replicate data was obtained.
- Text and table disagree on growth-range endpoints. Those endpoints remain unresolved and are not habitat parameters or graph thresholds.
- The selected endpoint is qualitative culture growth. Salt-series duration, replication and quantitative effect size are unspecified; TSA is nonpermissive despite salt.
- The precise strain is linked to the exact source path, but sampling depth, in situ activity and community representativeness are not established. No taxon-ID or protein instance is added.
- Actual maintained writes, graph events, native histories and canonical saves remain zero. Applied acceptance and combined-batch compatibility are pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T201655Z-salt-mine-sediment-salt-requirement-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Salt-mine sediment: isolate salt requirement and material hierarchy'
started_at: '2026-12-13T20:07:59Z'
finished_at: '2026-12-13T20:16:55.888038Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current and projected
    records, exact source rows and inspected primary-paper transcription. No independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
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
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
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
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/salt_mine.yaml
    sha256: 627aadb88dc582787dadcd6a7b74765c17ee1df590dbd1f27c9f1282a270e394
    role: context
  - path: data/habitats/terrestrial/sediment__64de18a4.yaml
    sha256: 3456e3bb17b9cc3c89a6d3f0daaadf5c73e100503b26fb09ab6843b5f19b57f4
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
- target_id: habitatmech:GOLD.1b9242774a
  path: data/habitats/terrestrial/sediment__64de18a4.yaml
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
    path: curation/causal_graphs/sediment__64de18a4.yaml
    role: Maintained target input
summary: The current sediment record has an incorrect mine-excavation superclass and
  no causal graph. A private proposal removes only that context parent and adds the
  qualitative NaCl-dependent growth response of the exact sediment-derived type strain.
  The graph preserves medium dependence and inconsistent reported range boundaries;
  it is not an in situ or community mechanism.
scope:
  description: One exact salt-mine sediment owner and one strain-level culture response.
  selection: habitatmech:GOLD.1b9242774a from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1b9242774a
  exclusions:
  - target: The whole salt mine, tunnel-wall soil, other isolates and native sediment
      community
    reason: Distinct entities or experimental populations; their responses are not
      transferred.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/sediment__64de18a4.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: Actual native validation; log SHA256 7a8bedeabc4a1f3adfe7dcbe5ce55257db9587d16da2db7294404bf32218bcdb.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/salt-mine-sediment-private/sediment__64de18a4.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: Actual native validation; log SHA256 894e2e216de2ef25f9a9812df7545551350f92161f6df1db231beb3e58eface3.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/salt-mine-sediment-private/projection-sediment__64de18a4.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: Actual native validation; log SHA256 2fc915b0bd01432bcca0c27b81ea56e926859d4f105c2a0533cad9d3deb9ec9d.
- check_id: C4
  name: Private whole-corpus isolation
  command: uv run python .temp/soil-causal-20261210/prepare_salt_mine_sediment_wang2012.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: The complete documents of 3217 other concepts are unchanged. Target status,
    category, source path and five ORGANISM assertions are preserved.
- check_id: C5
  name: Applied acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: The active full QC covers the preceding committed batch. This private proposal
    still needs real events/history, forced canary, regeneration, product inspection
    and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.1b9242774a
  summary: Current sediment and mine identities were inspected. No new taxon ID or
    protein instance is assigned; fresh applied-product checks remain required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__64de18a4.yaml
  locator: Complete maintained record
  summary: NARROW/SEEDED TERRESTRIAL sediment, five ORGANISM assertions, true sediment
    parent plus containing salt mine; no graph, definition, taxon instances or field
    parameter measurements.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: 3456e3bb17b9cc3c89a6d3f0daaadf5c73e100503b26fb09ab6843b5f19b57f4
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/salt-mine-sediment-private/exact-context.json
  locator: PATHS row 1474; GOLD path row 642; ontology term row 7164; hidden/ignored-inclusive
    exact target search
  summary: The minted owner resolves the ambiguous Sediment label to exact ecosystem
    path 8135. No target decision, definition, parent exclusion or prior native review
    was found in the inspected named inputs and trees.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: aa92b08630ce7289dc454d38c57f8ef2b5edb9866ea70179b6cd43004bd7ccd2
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json
  locator: Complete salt_mine parent; decision row 579; definition row 310
  summary: The parent is a mine excavation with ENVO:00000076 genus. Sediment material
    is not its subtype. The separate pending parent-owner proposal already handles
    its unsupported citations; this target needs only its own context-parent exclusion.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: b5c7ec8e9c70b01e12cc6cd8df77e76725fe5398617c471a3274ecadd5980994
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json
  locator: Selected current GOLD organism row 58352 and project row 59643
  summary: Go0103638 names DSM 21935, isolation PMID 21441370 and path 8135; Gp0103638
    links the same organism. This establishes source membership, not experimental
    replication or an in situ process.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: b5c7ec8e9c70b01e12cc6cd8df77e76725fe5398617c471a3274ecadd5980994
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.025502-0
  locator: Original-paper transcription pages 390-392 and 394-395; author-uploaded
    ResearchGate full text
  summary: Isolation from Fenggang salt-mine sediment; NaCl series on nutrient agar
    and TSA at 37 C; qualitative nutrient-agar growth at 10 percent with salt-free
    condition outside both reported ranges. TSA remains nonpermissive. Range endpoints
    differ between text and Table 1 and are excluded from the claim.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://lpsn.dsmz.de/species/fodinibius-salinus
  locator: Correct-name status and type-strain equivalence
  summary: Fodinibius salinus remains the correct name; YIM D17, ACCC 10716 and DSM
    21935 are equivalent type-strain designations. No active NCBI-ID verification
    is claimed.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json
  locator: Bounded reading, comparator limits and access receipts
  summary: The full-text transcription was inspected, but no original PDF was retrieved.
    Native access returned NO_LEGAL_OA; the public author PDF returned HTTP403. No
    original was validated, registered or shared. Replicates and salt-series duration
    are not specified; table image was not checked.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: b5c7ec8e9c70b01e12cc6cd8df77e76725fe5398617c471a3274ecadd5980994
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-proof.json
  locator: Native overlay/strict checks and full-corpus isolation
  summary: Three focused checks passed. One parent row and one 3-node/2-edge graph
    affect only the target. Actual events/history and maintained writes remain zero.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: 8a3d992433456aad69d96a075e167c5b3326446f7147d66f5541c4a667834674
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-reading.json
  locator: Complete candidate, projected record and generated diff reading
  summary: The proposed source-context relation is separated from the causal response.
    No invented field range, pathway or status promotion is introduced.
  accessed_at: '2026-12-13T20:16:55.888038Z'
  support: supports
  snapshot_sha256: bcfe1756890e7417e38d309c28d2725a3f49c2a0c7679eae04a6f6f26aedb467
assessments:
- assessment_id: A1
  area: identity
  topic: Exact material and source scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: The source path and strain provenance support a sediment-derived isolate
    example. Preserve the original concept, count unit and lifecycle status; no collection
    depth or community activity is established.
- assessment_id: A2
  area: grounding
  topic: Containing excavation as material superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  - E9
  summary: Exclude only the GOLD salt-mine contribution and retain ENVO:00002007 sediment.
    Do not invent a definition or ITEM decision to remove a parent.
- assessment_id: A3
  area: graph
  topic: Qualitative salt-dependent culture response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  summary: The selected comparison is within nutrient agar and at 37 C. Both published
    ranges support growth at 10 percent and exclude zero. The graph does not resolve
    conflicting boundaries or quantify growth rate, statistical significance, salt-specific
    physiology or field response.
- assessment_id: A4
  area: provenance
  topic: Primary text and access limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: Original-paper identity is verified against the publisher. Web transcription
    is the inspected full text; neither PDF acquisition nor a shared-library original
    is claimed. Genome-inferred biotin pathways from another study are not evidence
    for this edge.
- assessment_id: A5
  area: completeness
  topic: Pending application and bounded scientific coverage
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E1
  - E8
  - E9
  summary: The maintained target remains graphless until authorized application and
    acceptance. The proposed graph covers one qualitative isolate response; it is
    not exhaustive ecological or protein coverage.
findings:
- finding_id: F1
  issue_key: salt-mine-sediment-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Containing salt mine is incorrectly a sediment superclass
  description: Remove only the source-derived excavation parent, retaining the true
    sediment superclass and full source context.
  target_ids:
  - habitatmech:GOLD.1b9242774a
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; missing optional supported
    graph coverage is minor. Findings remain open until accepted maintained application.
- finding_id: F2
  issue_key: salt-mine-sediment-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported isolate response is absent from the maintained record
  description: Add only the reviewed nutrient-agar salt comparison with its provenance,
    medium dependence, range discrepancy and experimental limits.
  target_ids:
  - habitatmech:GOLD.1b9242774a
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__64de18a4.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: An incorrect is-a relation is major; missing optional supported
    graph coverage is minor. Findings remain open until accepted maintained application.
actions:
- action_id: R1
  description: Apply the reviewed graph and exact hierarchy correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.1b9242774a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__64de18a4.yaml
    role: Maintained target input
  generator: Native causal overlay, GOLD parent exclusions and validated seeder
  acceptance_checks:
  - Wait for terminal audit and acceptance of the corrected fixed53 batch; refresh
    input pins and finding heads.
  - Preserve the exact owner, source path, five ORGANISM assertions, NARROW/SEEDED
    status and true sediment parent. Add only the reviewed overlay and one context-parent
    exclusion.
  - Keep the qualitative nutrient-agar comparison, medium dependence, inconsistent
    boundary note, missing replicate/duration limits and exact strain provenance.
    Do not generalize to intact sediment or add a molecular mediator.
  - 'Append one real ADD_CAUSAL_GRAPH event and two actual native histories: overlay
    CREATE and parent-row EDIT.'
  - Validate, preview seed, force and read the complete canary, regenerate corpus/site,
    inspect full diffs and pass reproduction, product correspondence and fresh full
    QC.
  - Save the applied scientific follow-up before resolving F1 and F2. Preserve original-access
    limitations and do not report a shared PDF.
limitations:
- Same-agent partial scientific review; not independent peer review or exhaustive
  mechanism coverage.
- Original-paper transcription was read in bounded relevant sections. No original
  PDF, table image, supplementary panel audit or raw replicate data was obtained.
- Text and table disagree on growth-range endpoints. Those endpoints remain unresolved
  and are not habitat parameters or graph thresholds.
- The selected endpoint is qualitative culture growth. Salt-series duration, replication
  and quantitative effect size are unspecified; TSA is nonpermissive despite salt.
- The precise strain is linked to the exact source path, but sampling depth, in situ
  activity and community representativeness are not established. No taxon-ID or protein
  instance is added.
- Actual maintained writes, graph events, native histories and canonical saves remain
  zero. Applied acceptance and combined-batch compatibility are pending.
links:
- .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-proof.json
- .temp/soil-causal-20261210/salt-mine-sediment-wang2012-projection-reading.json
- .temp/soil-causal-20261210/salt-mine-sediment-wang2012-source-assessment.json
```
