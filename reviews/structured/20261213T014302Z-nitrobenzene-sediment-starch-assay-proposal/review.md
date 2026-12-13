# Nitrobenzene-enriched sediment: retain measured starch responses and their assay limits

- Review: 20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T01:39:13.162741Z
- Finished UTC: 2026-12-13T01:43:02.963873Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current ENVO identity, definition and broader parent reproduce their native inputs. A primary sediment experiment supports qualitative water-phase nitrobenzene and aniline responses to starch addition. The private four-node, three-edge overlay preserves the experimental scope and does not identify a microbial actor or establish whole-system remediation. Maintained application and full acceptance remain pending.

## Scope And Provenance

Whole nitrobenzene-enriched sediment record; exact PREGO and ontology inputs; Gerlach et al. 1999 main article text; complete private overlay and projected record.

Selection: One graphless terrestrial material owner from the ignored-inclusive routing scan outside the original soil worklist and existing queue.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002182 | data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml | generated | nitrobenzene enriched sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:00002182 | Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-overlay-validation.log SHA256 38acca77f7c88552ec1747c80824bce51c072bc0677c646383b40ab8a032b1f1. |
| Native overlay or strict record check 2 | passed | True | ENVO:00002182 | Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-current-validation.log SHA256 b3f0c79f5661e633e39e9f7a005450d3866d26a6ad7b76129ea17a1e72ecee0b. |
| Native overlay or strict record check 3 | passed | True | ENVO:00002182 | Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-projection-validation.log SHA256 869db8ea6acb2c1532fc9351cbfc92b2fdfb51af6c44b0455301af6b40fe60c5. |
| Complete maintained acceptance | unavailable | True | ENVO:00002182 | Frozen ed3 QC session 14218 remains live and excludes this private candidate. A future application requires complete native reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Enriched-sediment identity and material example

identity: supported. Targets: ENVO:00002182.

The ENVO definition denotes sediment with increased nitrobenzene. Laboratory amendment provides an explicit example, while natural pre-existing contamination of the collected pond sediment is not inferred. Organically enriched sediment remains a strictly broader parent.

### Intervention and aqueous response direction

graph: supported. Targets: ENVO:00002182.

Potato-starch supplementation is an experimental factor. Decreased aqueous nitrobenzene and increased aqueous aniline are separate measured environmental parameters. The habitat-to-treatment link preserves the constructed assay context. No conversion to mineralization, complete removal, field performance or microbial mediator is made.

### Experimental limitations and incomplete sample accounting

evidence: concern. Targets: ENVO:00002182.

The selected text supports qualitative contrasts, but transformation-specific replicate count and the exact co-contaminant arrangement are not clear. The graph explicitly avoids a precise n, a nitrobenzene-only exposure, a statistical significance claim or an exact effect size. Aqueous-only sampling prevents whole-system mass balance.

### Preserved PREGO provenance and native status

consistency: supported. Targets: ENVO:00002182.

The taxon identifier and name resolve. The PREGO score, rank and count are source association metadata, not relative abundance or proof of characteristic prevalence. No taxon from that source is inserted into the experimental graph. Adding an overlay does not create an ITEM decision or promote SEEDED to REVIEWED.

### Goal-specific graph addition remains pending

completeness: concern. Targets: ENVO:00002182.

One bounded experimental graph is supported and validated privately. The maintained record remains graphless; application, native audit history, full acceptance and an applied follow-up are not yet complete.

## Findings

### F1: Reported starch-treatment responses are not represented

minor / open / confirmed; issue key: envo-00002182-supported-starch-assay-graph-missing.

The record has no graph despite an inspected primary experiment supporting two qualitative aqueous endpoint contrasts. A four-node, three-edge native candidate is prepared, with the design and measurement limits retained. This is a goal-specific optional enrichment opportunity and remains open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded starch-response overlay after accepting and persisting preceding work.

- Recheck the accepted execution-base target, source rows and overlay absence; preserve prior application scopes.
- Append one actual ADD_CAUSAL_GRAPH event and one native session-history record with actual agent/model/tool and checks.
- Inspect canary and whole generated diff; pass causal and strict validation, corpus reproduction, site rendering and full QC.
- Preserve SEEDED mapping status, exact source count units and the PREGO association without assigning that strain to the assay.
- Retain uncertainties about replication and co-contaminants, aqueous-only endpoints and unresolved direct versus indirect reduction; save an evidence-backed applied follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml; Entire generated record | supports | ENVO:00002182 has EXACT grounding and SEEDED mapping status, an ENVO definition, organically enriched sediment parent, two PREGO related synonyms, one TAXON-unit attestation and one PREGO strain association with score 3.0, rank 1 and candidate_pool 1. No causal graph is emitted; only a seeding event is present. |
| E2 | .temp/soil-causal-20261210/nitrobenzene-current-native-context.json; Physical lines: PATHS 663; PREGO habitat 706; PREGO taxon 6219; ontology 7269 and 7285 | supports | The current label/definition and ENVO:00002202 organically enriched sediment parent match the committed slice. Both terms are not label-only and have no deprecated flag. PREGO reports the annotated_genomes_isolates channel and direct taxon association. Physical and logical CSV locators differ in the ontology file; the separate locator receipt supplies exact physical lines. Hidden/ignored-inclusive scans found no exact-owner overlay or prior structured review. |
| E3 | https://scholarworks.montana.edu/server/api/core/bitstreams/3542406f-0665-4cd6-ac43-4076c637ce54/content; Gerlach et al. 1999 Methods 2.2-2.6 pages 93-95; primary text read through the public institutional PDF | supports | The experiment uses anaerobically handled pond sediment from the former Alabama Army Ammunition Plant, with laboratory nitroaromatic amendment. It does not establish that the collected material was already nitrobenzene-contaminated. The measured fraction is aqueous supernatant; sediment-associated chemicals were not extracted. The hash is the curator reading assessment, not an original PDF. |
| E4 | https://doi.org/10.1016/S0169-7722(98)00139-9; Results 3.3 pages 99-100; Figure 5 and Figure 7 caption text | supports | Starch-supplemented microcosms have no detected aqueous nitrobenzene after 18 days and accumulate persistent aniline, whereas unamended microcosms retain aqueous nitrobenzene and have no detected aniline. These reported qualitative contrasts support the two endpoint edges. No numerical detection limit, exact fold change or inferential test is assigned. |
| E5 | https://doi.org/10.1016/S0169-7722(98)00139-9; Methods 2.4 and 2.6; Results 3.3; Conclusions page 102 | supports | The transformation experiment refers back to the initial bottle setup, while explicit duplicates within mixing regimes are stated for the methane-stimulation assay. A separate transformation n and a clearly isolated nitrobenzene-only exposure are not established. The authors cannot distinguish direct microbial reduction from microbially mediated chemical reduction. |
| E6 | https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=232721; Current NCBI taxon page and limited primary strain-study cross-check | supports | NCBI taxon 232721 currently has the name Acidovorax sp. JS42. Mahan et al., DOI 10.1128/AEM.02772-14, Introduction and culture methods confirm nitrobenzene growth context, but do not assign this strain to the Gerlach sediment assay or establish its environmental prevalence. Only the recorded selected sections were read. |
| E7 | .temp/soil-causal-20261210/nitrobenzene-gerlach-projection-proof.json; Native overlay and current/projected strict checks; complete native before/after comparison | supports | All three focused checks returned zero. Only causal_graphs changes in the selected record; 3217 other complete native concepts remain identical. Identity, source attestation, taxon association, parent, status and original history are preserved. Actual event/history and full maintained acceptance are still future work. |

## Limits And Additional Notes

- Same-agent assessment of one primary experiment, not independent peer review or comprehensive mechanistic coverage.
- The original article main prose, methods, Table 1 and figure captions were read through the public PDF web reader. Original figure pixels were not delivered by the screenshot calls and were not inspected; no plot digitization or raw-data reanalysis occurred.
- The text does not separately establish the transformation-assay n or unambiguously distinguish co-amended from separate-contaminant vessels. The graph therefore does not claim an isolated nitrobenzene exposure or borrow six independent replicates from another assay.
- No sediment extractions were performed. An aqueous non-detect does not establish removal from sediment, complete reduction mass balance, mineralization, detoxification or field effectiveness. Direct microbial reduction and microbially mediated chemical reduction remain unresolved.
- The PREGO strain association is preserved as source provenance. The selected Mahan article sections provide growth context only; strain isolation-source history, environmental prevalence and the full gene mechanism were not audited. No gene/protein node is proposed, so expression-module or protein-instance adapters are not used.
- The shared catalog returned an empty object and get failed generically. Direct institutional acquisition returned 429 and was not retried. No local PDF or API source original was acquired and no shared publication is claimed. Article copyright is retained in the reading assessment.
- Native context JSON line keys count logical CSV records. Exact physical ontology lines are 7269 and 7285, verified in the separate locator receipt. The parent and identity labels were checked in the committed slice, not a fresh ontology release.
- The maintained tree remains clean at ed3 during live QC. This review is a private draft pending native persistence; no overlay, actual event/history, generated record, commit or completed acceptance is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Nitrobenzene-enriched sediment: retain measured starch responses and their
  assay limits'
started_at: '2026-12-13T01:39:13.162741Z'
finished_at: '2026-12-13T01:43:02.963873Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent review of complete current record, exact
    native source rows, primary article text, candidate and native projection; no
    independent review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
    sha256: 5527b78ecc4c2417b10bc17100112e03c0521accc0721a4c201c8ebd385ca52c
    role: target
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00002182
  path: data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
  label: nitrobenzene enriched sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen reported taxon association
summary: The current ENVO identity, definition and broader parent reproduce their
  native inputs. A primary sediment experiment supports qualitative water-phase nitrobenzene
  and aniline responses to starch addition. The private four-node, three-edge overlay
  preserves the experimental scope and does not identify a microbial actor or establish
  whole-system remediation. Maintained application and full acceptance remain pending.
scope:
  description: Whole nitrobenzene-enriched sediment record; exact PREGO and ontology
    inputs; Gerlach et al. 1999 main article text; complete private overlay and projected
    record.
  selection: One graphless terrestrial material owner from the ignored-inclusive routing
    scan outside the original soil worklist and existing queue.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002182
  exclusions:
  - target: Other nitroaromatics, electron donors and isolated-strain gene mechanisms
    reason: Only the starch-versus-unamended contrast for aqueous nitrobenzene and
      aniline is curated. The PREGO strain is not assigned to the mixed-community
      sediment assay.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/nitrobenzene-gerlach-candidate/nitrobenzene_enriched_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002182
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-overlay-validation.log
    SHA256 38acca77f7c88552ec1747c80824bce51c072bc0677c646383b40ab8a032b1f1.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002182
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-current-validation.log
    SHA256 b3f0c79f5661e633e39e9f7a005450d3866d26a6ad7b76129ea17a1e72ecee0b.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/nitrobenzene-gerlach-projection/nitrobenzene_enriched_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002182
  summary: Actual terminal exit zero; log .temp/soil-causal-20261210/nitrobenzene-gerlach-projection-validation.log
    SHA256 869db8ea6acb2c1532fc9351cbfc92b2fdfb51af6c44b0455301af6b40fe60c5.
- check_id: C4
  name: Complete maintained acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002182
  summary: Frozen ed3 QC session 14218 remains live and excludes this private candidate.
    A future application requires complete native reproduction, rendering and full
    QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
  locator: Entire generated record
  summary: ENVO:00002182 has EXACT grounding and SEEDED mapping status, an ENVO definition,
    organically enriched sediment parent, two PREGO related synonyms, one TAXON-unit
    attestation and one PREGO strain association with score 3.0, rank 1 and candidate_pool
    1. No causal graph is emitted; only a seeding event is present.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 5527b78ecc4c2417b10bc17100112e03c0521accc0721a4c201c8ebd385ca52c
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/nitrobenzene-current-native-context.json
  locator: 'Physical lines: PATHS 663; PREGO habitat 706; PREGO taxon 6219; ontology
    7269 and 7285'
  summary: The current label/definition and ENVO:00002202 organically enriched sediment
    parent match the committed slice. Both terms are not label-only and have no deprecated
    flag. PREGO reports the annotated_genomes_isolates channel and direct taxon association.
    Physical and logical CSV locators differ in the ontology file; the separate locator
    receipt supplies exact physical lines. Hidden/ignored-inclusive scans found no
    exact-owner overlay or prior structured review.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 2e596b60f3a27e7692c27a7789b16a88896372149839552782fcad2b34b59556
- evidence_id: E3
  kind: primary_source
  reference: https://scholarworks.montana.edu/server/api/core/bitstreams/3542406f-0665-4cd6-ac43-4076c637ce54/content
  locator: Gerlach et al. 1999 Methods 2.2-2.6 pages 93-95; primary text read through
    the public institutional PDF
  summary: The experiment uses anaerobically handled pond sediment from the former
    Alabama Army Ammunition Plant, with laboratory nitroaromatic amendment. It does
    not establish that the collected material was already nitrobenzene-contaminated.
    The measured fraction is aqueous supernatant; sediment-associated chemicals were
    not extracted. The hash is the curator reading assessment, not an original PDF.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 4d5da8461a321f1c90b7378b0cc1ee7ce589f6dc1d5b9356f73fedf5e99063bd
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0169-7722(98)00139-9
  locator: Results 3.3 pages 99-100; Figure 5 and Figure 7 caption text
  summary: Starch-supplemented microcosms have no detected aqueous nitrobenzene after
    18 days and accumulate persistent aniline, whereas unamended microcosms retain
    aqueous nitrobenzene and have no detected aniline. These reported qualitative
    contrasts support the two endpoint edges. No numerical detection limit, exact
    fold change or inferential test is assigned.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 4d5da8461a321f1c90b7378b0cc1ee7ce589f6dc1d5b9356f73fedf5e99063bd
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S0169-7722(98)00139-9
  locator: Methods 2.4 and 2.6; Results 3.3; Conclusions page 102
  summary: The transformation experiment refers back to the initial bottle setup,
    while explicit duplicates within mixing regimes are stated for the methane-stimulation
    assay. A separate transformation n and a clearly isolated nitrobenzene-only exposure
    are not established. The authors cannot distinguish direct microbial reduction
    from microbially mediated chemical reduction.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 4d5da8461a321f1c90b7378b0cc1ee7ce589f6dc1d5b9356f73fedf5e99063bd
- evidence_id: E6
  kind: primary_source
  reference: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=232721
  locator: Current NCBI taxon page and limited primary strain-study cross-check
  summary: NCBI taxon 232721 currently has the name Acidovorax sp. JS42. Mahan et
    al., DOI 10.1128/AEM.02772-14, Introduction and culture methods confirm nitrobenzene
    growth context, but do not assign this strain to the Gerlach sediment assay or
    establish its environmental prevalence. Only the recorded selected sections were
    read.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 4d5da8461a321f1c90b7378b0cc1ee7ce589f6dc1d5b9356f73fedf5e99063bd
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/nitrobenzene-gerlach-projection-proof.json
  locator: Native overlay and current/projected strict checks; complete native before/after
    comparison
  summary: All three focused checks returned zero. Only causal_graphs changes in the
    selected record; 3217 other complete native concepts remain identical. Identity,
    source attestation, taxon association, parent, status and original history are
    preserved. Actual event/history and full maintained acceptance are still future
    work.
  accessed_at: '2026-12-13T01:43:02.963873Z'
  support: supports
  snapshot_sha256: 3dce8f18924e80b3d5da1c95327a9e17b335e2c676a4b0c1bd5d0347e75c0e43
assessments:
- assessment_id: A1
  area: identity
  topic: Enriched-sediment identity and material example
  outcome: supported
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The ENVO definition denotes sediment with increased nitrobenzene. Laboratory
    amendment provides an explicit example, while natural pre-existing contamination
    of the collected pond sediment is not inferred. Organically enriched sediment
    remains a strictly broader parent.
- assessment_id: A2
  area: graph
  topic: Intervention and aqueous response direction
  outcome: supported
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Potato-starch supplementation is an experimental factor. Decreased aqueous
    nitrobenzene and increased aqueous aniline are separate measured environmental
    parameters. The habitat-to-treatment link preserves the constructed assay context.
    No conversion to mineralization, complete removal, field performance or microbial
    mediator is made.
- assessment_id: A3
  area: evidence
  topic: Experimental limitations and incomplete sample accounting
  outcome: concern
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The selected text supports qualitative contrasts, but transformation-specific
    replicate count and the exact co-contaminant arrangement are not clear. The graph
    explicitly avoids a precise n, a nitrobenzene-only exposure, a statistical significance
    claim or an exact effect size. Aqueous-only sampling prevents whole-system mass
    balance.
- assessment_id: A4
  area: consistency
  topic: Preserved PREGO provenance and native status
  outcome: supported
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The taxon identifier and name resolve. The PREGO score, rank and count
    are source association metadata, not relative abundance or proof of characteristic
    prevalence. No taxon from that source is inserted into the experimental graph.
    Adding an overlay does not create an ITEM decision or promote SEEDED to REVIEWED.
- assessment_id: A5
  area: completeness
  topic: Goal-specific graph addition remains pending
  outcome: concern
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E1
  - E3
  - E4
  - E7
  summary: One bounded experimental graph is supported and validated privately. The
    maintained record remains graphless; application, native audit history, full acceptance
    and an applied follow-up are not yet complete.
findings:
- finding_id: F1
  issue_key: envo-00002182-supported-starch-assay-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Reported starch-treatment responses are not represented
  description: The record has no graph despite an inspected primary experiment supporting
    two qualitative aqueous endpoint contrasts. A four-node, three-edge native candidate
    is prepared, with the design and measurement limits retained. This is a goal-specific
    optional enrichment opportunity and remains open until maintained application
    and acceptance.
  target_ids:
  - ENVO:00002182
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal; retain evidence limitations without
    creating a separate unsupported gene or taxonomy repair.
actions:
- action_id: R1
  description: Apply the bounded starch-response overlay after accepting and persisting
    preceding work.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002182
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the accepted execution-base target, source rows and overlay absence; preserve
    prior application scopes.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session-history record
    with actual agent/model/tool and checks.
  - Inspect canary and whole generated diff; pass causal and strict validation, corpus
    reproduction, site rendering and full QC.
  - Preserve SEEDED mapping status, exact source count units and the PREGO association
    without assigning that strain to the assay.
  - Retain uncertainties about replication and co-contaminants, aqueous-only endpoints
    and unresolved direct versus indirect reduction; save an evidence-backed applied
    follow-up.
limitations:
- Same-agent assessment of one primary experiment, not independent peer review or
  comprehensive mechanistic coverage.
- The original article main prose, methods, Table 1 and figure captions were read
  through the public PDF web reader. Original figure pixels were not delivered by
  the screenshot calls and were not inspected; no plot digitization or raw-data reanalysis
  occurred.
- The text does not separately establish the transformation-assay n or unambiguously
  distinguish co-amended from separate-contaminant vessels. The graph therefore does
  not claim an isolated nitrobenzene exposure or borrow six independent replicates
  from another assay.
- No sediment extractions were performed. An aqueous non-detect does not establish
  removal from sediment, complete reduction mass balance, mineralization, detoxification
  or field effectiveness. Direct microbial reduction and microbially mediated chemical
  reduction remain unresolved.
- The PREGO strain association is preserved as source provenance. The selected Mahan
  article sections provide growth context only; strain isolation-source history, environmental
  prevalence and the full gene mechanism were not audited. No gene/protein node is
  proposed, so expression-module or protein-instance adapters are not used.
- The shared catalog returned an empty object and get failed generically. Direct institutional
  acquisition returned 429 and was not retried. No local PDF or API source original
  was acquired and no shared publication is claimed. Article copyright is retained
  in the reading assessment.
- Native context JSON line keys count logical CSV records. Exact physical ontology
  lines are 7269 and 7285, verified in the separate locator receipt. The parent and
  identity labels were checked in the committed slice, not a fresh ontology release.
- The maintained tree remains clean at ed3 during live QC. This review is a private
  draft pending native persistence; no overlay, actual event/history, generated record,
  commit or completed acceptance is claimed.
links:
- https://doi.org/10.1016/S0169-7722(98)00139-9
- https://scholarworks.montana.edu/server/api/core/bitstreams/3542406f-0665-4cd6-ac43-4076c637ce54/content
- https://journals.asm.org/doi/10.1128/aem.02772-14
```
