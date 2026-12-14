# Oil-reservoir sediment: material hierarchy and unresolved mechanism evidence

- Review: 20261213T200038Z-oil-reservoir-sediment-parent-gap-v2
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T19:54:58Z
- Finished UTC: 2026-12-13T20:00:38.596306Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The sediment material is incorrectly a subtype of the containing oil-reservoir landform. A validated private projection removes only that context-derived parent. The record remains graphless because inspected sources do not establish a suitably scoped causal response.

## Scope And Provenance

One exact GOLD oil-reservoir sediment owner and its parent relation; bounded source assessment.

Selection: habitatmech:GOLD.5e6ef99fa6 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5e6ef99fa6 | data/habitats/terrestrial/sediment__e1e531ea.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| parent-current-strict | passed | True | habitatmech:GOLD.5e6ef99fa6 | Actual native check; log SHA256 18452651ad2e3bcea34b702137453e918bf7053899bed7a2ec67b41b42f36147. |
| parent-projection-strict | passed | True | habitatmech:GOLD.5e6ef99fa6 | Actual native check; log SHA256 f0a0536925885d8ff442abce40c6df3bccbc96fa7c510422fff27a47681d5e7a. |
| Whole-corpus private isolation | passed | True | habitatmech:GOLD.5e6ef99fa6 | Only parent_habitats and derived exclusion history change. All 3217 other complete concepts are unchanged; projection bytes match the earlier assessed projection. |
| Applied regeneration and full acceptance | unavailable | True | habitatmech:GOLD.5e6ef99fa6 | The running QC concerns the fixed preceding commit. This private proposal still requires native application, history, forced canary, regeneration, rendering and fresh acceptance. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.5e6ef99fa6 | Frozen ontology definitions were inspected. Fresh applied-product correspondence remains required. |
| Causal overlay validation | not_applicable | False | habitatmech:GOLD.5e6ef99fa6 | No causal overlay is selected or authored; no graph validation or scientific graph completion is claimed. |

## Scientific And Domain Assessments

### Sediment material in an oil-reservoir context

identity: supported. Targets: habitatmech:GOLD.5e6ef99fa6.

The exact target is resolved. Preserve its material identity and minted identifier; the containing landform is environmental context.

### Incorrect context superclass

grounding: concern. Targets: habitatmech:GOLD.5e6ef99fa6.

Remove only the GOLD source-derived ENVO:00002185 contribution. Retain ENVO:00002007 sediment. This does not require an invented definition or an ITEM decision.

### Source counts and item ambiguity

provenance: supported. Targets: habitatmech:GOLD.5e6ef99fa6.

Keep vocabulary-node, ORGANISM, BioSample and study units separate. Current export duplicates and conflicting titles are unresolved and do not justify rewriting the frozen inventory.

### Evidence-limited mechanism gap

graph: unknown. Targets: habitatmech:GOLD.5e6ef99fa6.

No defensible causal edge is selected. Observational metagenomics, abstract growth ranges and experiments on produced water or externally amended marine sediment do not establish a reservoir-sediment response.

### Unapplied hierarchy correction and optional fields

completeness: concern. Targets: habitatmech:GOLD.5e6ef99fa6.

The hierarchy repair remains unapplied. No taxon or parameter range should be inherited from the parent. This is a partial one-record assessment, not graph completion.

## Findings

### F1: Containing reservoir is incorrectly a sediment superclass

major / open / confirmed; issue key: oil-reservoir-sediment-context-parent.

The current parent list asserts that sediment material is a subtype of a subsurface landform. Exclude only the exact GOLD context contribution.

### F2: Causal graph remains evidence-limited

minor / open / confirmed; issue key: oil-reservoir-sediment-causal-evidence-gap.

The record has no graph. Inspected sources do not yet support a suitably scoped causal response; do not manufacture an edge to satisfy coverage.

## Recommended Actions And Acceptance Checks

### R1

Apply the exact material-versus-landform parent correction after preceding-batch acceptance.

- Wait for terminal audit of fixed53-category-locator-full-qc, then refresh exact input pins and review heads.
- Append only the reviewed gold_parent_exclusions row. Preserve every earlier row and all source identity, count units, category and status.
- Record one actual native EDIT history for the parent exclusion; do not append a graph event.
- Preview seed and force the target canary, inspect the complete record, regenerate the corpus and site, and inspect complete diffs.
- Pass strict validation, corpus reproduction, ontology-label correspondence and fresh full QC before resolving only F1 in a saved follow-up. Retain F2 open.

### R2

Resolve source sample context and obtain primary experimental evidence before selecting a mechanism.

- Inspect full Methods and Results for an exact reservoir-sediment or isolate context with a controlled contrast.
- State sample identity, intervention, comparator, endpoint and limits for each proposed edge; do not transfer produced-water or surface-sediment responses.
- If no supported edge is found, retain the bounded evidence-limited status and the unresolved finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sediment__e1e531ea.yaml; Whole maintained record | supports | NARROW/SEEDED TERRESTRIAL sediment, with sediment and oil-reservoir parents. One ORGANISM assertion and two vocabulary nodes are preserved. No definition, taxon, environmental parameter or causal graph is present. |
| E2 | .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/exact-context.json; PATHS row 1976; GOLD path 977; BioSample lookup 797; triads 911-913; study rows 143 and 1086; exact native-tree search | supports | The exact identifier, slug and source path agree. BioSample count four is distinct from the one ORGANISM assertion and two-sample/one-study triad. Exact searches in reviews, history, overlays and research included hidden and ignored files and found no target matches. No matching decision, definition, exclusion or annotation row was found. |
| E3 | data/raw/ontology_terms.tsv; Rows 7164 sediment and 7266 oil reservoir; whole oil_reservoir parent record | supports | ENVO:00002007 is particulate material formed by transport and deposition in flowing liquid. ENVO:00002185 is a subsurface landform containing fluid hydrocarbons. Sediment occurring inside that landform is not a subtype of the landform. |
| E4 | .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json; Oil-reservoir subset: four BioSamples, one organism, five projects and three studies | supports | Two pairs repeat Inniskillen 604.3/614.3 labels; they do not establish four independent cores. Wastewater-prefixed project titles conflict with core descriptions. DQ-9T is linked to Guo 2023 but the exact sampling setting is not resolved. Frozen counts are not refreshed. |
| E5 | .temp/soil-causal-20261210/oil-reservoir-sediment-source-assessment-20261213T1938.json; Recorded An 2013 primary PMC main-text and Guo 2023 publisher-abstract inspection | supports | An 2013 reports observational community and gene-frequency comparisons; no accepted treatment-response edge follows. Its supplement and original figure pixels were not inspected. Guo 2023 describes an isolate from oilfield sediment, but the inspected abstract does not resolve reservoir versus surface material or support a habitat-wide mechanism. |
| E6 | .temp/soil-causal-20261210/oil-reservoir-an2013-bounded-access-assessment.json; Completed shared-library and native-access receipts | supports | The shared catalog was empty; get returned a generic failure. The first pinned native ladder selected EuropePMC fullTextXML but the read timed out after60seconds. No original exists or is validated. No acquisition is registered or shared; a failed route is not evidence that legal access elsewhere is absent. |
| E7 | .temp/soil-causal-20261210/oil-reservoir-guo2023-bounded-access-assessment.json; Completed shared-library and native-access receipts | supports | Shared catalog was empty and get returned generic failure. First pinned native ladder found the publisher OA URL but staging returned HTTP403; no original file exists. No acquisition is registered or shared; a failed route is not evidence that legal access elsewhere is absent. |
| E8 | .temp/soil-causal-20261210/oil-reservoir-sediment-parent-projection-proof-v2.json; One exact append-only parent-exclusion row and native projection checks | supports | No earlier table row is changed. The only record differences are the context-parent removal and derived exclusion history. There are zero actual events, histories, maintained writes or canonical review saves. |
| E9 | .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/projection-reading.json; Complete projected record, diff, capture and two validation logs | supports | The proposal preserves the valid sediment parent, original source path, label, category, assertion units and status. The current-HEAD refresh has the same target projection bytes as the earlier private assessment. |

## Limits And Additional Notes

- Same-agent partial scientific assessment, not independent peer review or exhaustive habitat-mechanism coverage.
- An 2013 main web text was inspected in the recorded scope, but its supplemental mapping and original figure pixels were not. Guo 2023 is abstract-only. Shared-library/native access failures do not prove global unavailability.
- Primary sequence-archive pages were not fully retrieved; indexed metadata and repeated database titles do not resolve core-versus-wastewater identity or establish independent samples.
- No graph, definition, taxon, parameter range or status promotion is selected. The one-row hierarchy correction leaves the mechanism gap open.
- Actual maintained writes, graph events, native histories and canonical review saves remain zero. Fresh applied acceptance is required; the currently running QC concerns the preceding corrected commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T200038Z-oil-reservoir-sediment-parent-gap-v2
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil-reservoir sediment: material hierarchy and unresolved mechanism evidence'
started_at: '2026-12-13T19:54:58Z'
finished_at: '2026-12-13T20:00:38.596306Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of complete maintained and projected
    records, exact source rows, ontology definitions and the recorded primary-source
    inspection. No independent peer review.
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
  - path: data/habitats/terrestrial/oil_reservoir.yaml
    sha256: 091dd4b2be2cf7a26ad7c42451a8b60b1214aecab56bd3b7ac9219082aea1d9a
    role: context
  - path: data/habitats/terrestrial/sediment__e1e531ea.yaml
    sha256: c36f75ee5cf3a850ce569a6fddeb8f056ec7b37a28b7bed0957c50485934f6fc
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
- target_id: habitatmech:GOLD.5e6ef99fa6
  path: data/habitats/terrestrial/sediment__e1e531ea.yaml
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
    path: curation/causal_graphs/sediment__e1e531ea.yaml
    role: Maintained target input
summary: The sediment material is incorrectly a subtype of the containing oil-reservoir
  landform. A validated private projection removes only that context-derived parent.
  The record remains graphless because inspected sources do not establish a suitably
  scoped causal response.
scope:
  description: One exact GOLD oil-reservoir sediment owner and its parent relation;
    bounded source assessment.
  selection: habitatmech:GOLD.5e6ef99fa6 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  exclusions:
  - target: Other oil-reservoir habitats and full source-item reconciliation
    reason: No inherited parent mechanism is assessed or transferred. Duplicate core
      names, wastewater-prefixed projects and exact Daqing sampling context remain
      unresolved.
checks:
- check_id: C1
  name: parent-current-strict
  command: just validate-strict data/habitats/terrestrial/sediment__e1e531ea.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: Actual native check; log SHA256 18452651ad2e3bcea34b702137453e918bf7053899bed7a2ec67b41b42f36147.
- check_id: C2
  name: parent-projection-strict
  command: just validate-strict .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/parent-projection-sediment__e1e531ea.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: Actual native check; log SHA256 f0a0536925885d8ff442abce40c6df3bccbc96fa7c510422fff27a47681d5e7a.
- check_id: C3
  name: Whole-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/prepare_oil_reservoir_sediment_parent_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: Only parent_habitats and derived exclusion history change. All 3217 other
    complete concepts are unchanged; projection bytes match the earlier assessed projection.
- check_id: C4
  name: Applied regeneration and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: The running QC concerns the fixed preceding commit. This private proposal
    still requires native application, history, forced canary, regeneration, rendering
    and fresh acceptance.
- check_id: C5
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: Frozen ontology definitions were inspected. Fresh applied-product correspondence
    remains required.
- check_id: C6
  name: Causal overlay validation
  status: not_applicable
  required: false
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  summary: No causal overlay is selected or authored; no graph validation or scientific
    graph completion is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sediment__e1e531ea.yaml
  locator: Whole maintained record
  summary: NARROW/SEEDED TERRESTRIAL sediment, with sediment and oil-reservoir parents.
    One ORGANISM assertion and two vocabulary nodes are preserved. No definition,
    taxon, environmental parameter or causal graph is present.
  snapshot_sha256: c36f75ee5cf3a850ce569a6fddeb8f056ec7b37a28b7bed0957c50485934f6fc
  accessed_at: '2026-12-13T20:00:38.596306Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/exact-context.json
  locator: PATHS row 1976; GOLD path 977; BioSample lookup 797; triads 911-913; study
    rows 143 and 1086; exact native-tree search
  summary: The exact identifier, slug and source path agree. BioSample count four
    is distinct from the one ORGANISM assertion and two-sample/one-study triad. Exact
    searches in reviews, history, overlays and research included hidden and ignored
    files and found no target matches. No matching decision, definition, exclusion
    or annotation row was found.
  snapshot_sha256: 7d688b299bf805317c4c0b513be132f47a0b263cae108d9f116ea5a5b253f0b4
  accessed_at: '2026-12-13T20:00:38.596306Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Rows 7164 sediment and 7266 oil reservoir; whole oil_reservoir parent record
  summary: ENVO:00002007 is particulate material formed by transport and deposition
    in flowing liquid. ENVO:00002185 is a subsurface landform containing fluid hydrocarbons.
    Sediment occurring inside that landform is not a subtype of the landform.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
  accessed_at: '2026-12-13T20:00:38.596306Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/remaining-five-sediments-current-gold-reading.json
  locator: 'Oil-reservoir subset: four BioSamples, one organism, five projects and
    three studies'
  summary: Two pairs repeat Inniskillen 604.3/614.3 labels; they do not establish
    four independent cores. Wastewater-prefixed project titles conflict with core
    descriptions. DQ-9T is linked to Guo 2023 but the exact sampling setting is not
    resolved. Frozen counts are not refreshed.
  snapshot_sha256: 8e76254a00c7734b3534c0b91a850917420d04d7a87d31c87af470563c910039
  accessed_at: '2026-12-13T19:27:15.803394Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-sediment-source-assessment-20261213T1938.json
  locator: Recorded An 2013 primary PMC main-text and Guo 2023 publisher-abstract
    inspection
  summary: An 2013 reports observational community and gene-frequency comparisons;
    no accepted treatment-response edge follows. Its supplement and original figure
    pixels were not inspected. Guo 2023 describes an isolate from oilfield sediment,
    but the inspected abstract does not resolve reservoir versus surface material
    or support a habitat-wide mechanism.
  snapshot_sha256: 930d62ef5c583282e8fdcdb7d87a9e9461191dc6cb150a43b7c1f56abaa9eb5e
  accessed_at: '2026-12-13T19:35:49Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-an2013-bounded-access-assessment.json
  locator: Completed shared-library and native-access receipts
  summary: The shared catalog was empty; get returned a generic failure. The first
    pinned native ladder selected EuropePMC fullTextXML but the read timed out after60seconds.
    No original exists or is validated. No acquisition is registered or shared; a
    failed route is not evidence that legal access elsewhere is absent.
  snapshot_sha256: de5f5b64abb4f3642d0268f990a291d084ef1ac391d47f081f9043ef43fb3f96
  accessed_at: '2026-12-13T19:44:17.407092Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-guo2023-bounded-access-assessment.json
  locator: Completed shared-library and native-access receipts
  summary: Shared catalog was empty and get returned generic failure. First pinned
    native ladder found the publisher OA URL but staging returned HTTP403; no original
    file exists. No acquisition is registered or shared; a failed route is not evidence
    that legal access elsewhere is absent.
  snapshot_sha256: 4fb5cebb0f136307ef9a8627700a18f40907f51d3cc1efd752809ff6ed740831
  accessed_at: '2026-12-13T19:40:17.009413Z'
  support: supports
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/oil-reservoir-sediment-parent-projection-proof-v2.json
  locator: One exact append-only parent-exclusion row and native projection checks
  summary: No earlier table row is changed. The only record differences are the context-parent
    removal and derived exclusion history. There are zero actual events, histories,
    maintained writes or canonical review saves.
  snapshot_sha256: eae63bf0f65f98916154707ff5237fd137080986b44304ac1e18362a2616578f
  accessed_at: '2026-12-13T20:00:38.596306Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/projection-reading.json
  locator: Complete projected record, diff, capture and two validation logs
  summary: The proposal preserves the valid sediment parent, original source path,
    label, category, assertion units and status. The current-HEAD refresh has the
    same target projection bytes as the earlier private assessment.
  snapshot_sha256: c76d0575d52f41f2664e4e772a80d2fa80beed38d3c8ce408f77f0a2e1f77935
  accessed_at: '2026-12-13T20:00:38.596306Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Sediment material in an oil-reservoir context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The exact target is resolved. Preserve its material identity and minted
    identifier; the containing landform is environmental context.
- assessment_id: A2
  area: grounding
  topic: Incorrect context superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  - E9
  summary: Remove only the GOLD source-derived ENVO:00002185 contribution. Retain
    ENVO:00002007 sediment. This does not require an invented definition or an ITEM
    decision.
- assessment_id: A3
  area: provenance
  topic: Source counts and item ambiguity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Keep vocabulary-node, ORGANISM, BioSample and study units separate. Current
    export duplicates and conflicting titles are unresolved and do not justify rewriting
    the frozen inventory.
- assessment_id: A4
  area: graph
  topic: Evidence-limited mechanism gap
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: No defensible causal edge is selected. Observational metagenomics, abstract
    growth ranges and experiments on produced water or externally amended marine sediment
    do not establish a reservoir-sediment response.
- assessment_id: A5
  area: completeness
  topic: Unapplied hierarchy correction and optional fields
  outcome: concern
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  evidence_ids:
  - E1
  - E8
  - E9
  summary: The hierarchy repair remains unapplied. No taxon or parameter range should
    be inherited from the parent. This is a partial one-record assessment, not graph
    completion.
findings:
- finding_id: F1
  issue_key: oil-reservoir-sediment-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Containing reservoir is incorrectly a sediment superclass
  description: The current parent list asserts that sediment material is a subtype
    of a subsurface landform. Exclude only the exact GOLD context contribution.
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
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
  normalization_reason: Wrong is-a relation is major; an optional graph gap is minor.
    Confirmed gap does not assert that suitable evidence does not exist.
- finding_id: F2
  issue_key: oil-reservoir-sediment-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Causal graph remains evidence-limited
  description: The record has no graph. Inspected sources do not yet support a suitably
    scoped causal response; do not manufacture an edge to satisfy coverage.
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__e1e531ea.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Wrong is-a relation is major; an optional graph gap is minor.
    Confirmed gap does not assert that suitable evidence does not exist.
actions:
- action_id: R1
  description: Apply the exact material-versus-landform parent correction after preceding-batch
    acceptance.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  generator: GOLD parent exclusions, native seeder and write_validated_habitat
  acceptance_checks:
  - Wait for terminal audit of fixed53-category-locator-full-qc, then refresh exact
    input pins and review heads.
  - Append only the reviewed gold_parent_exclusions row. Preserve every earlier row
    and all source identity, count units, category and status.
  - Record one actual native EDIT history for the parent exclusion; do not append
    a graph event.
  - Preview seed and force the target canary, inspect the complete record, regenerate
    the corpus and site, and inspect complete diffs.
  - Pass strict validation, corpus reproduction, ontology-label correspondence and
    fresh full QC before resolving only F1 in a saved follow-up. Retain F2 open.
- action_id: R2
  description: Resolve source sample context and obtain primary experimental evidence
    before selecting a mechanism.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.5e6ef99fa6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__e1e531ea.yaml
    role: Maintained target input
  acceptance_checks:
  - Inspect full Methods and Results for an exact reservoir-sediment or isolate context
    with a controlled contrast.
  - State sample identity, intervention, comparator, endpoint and limits for each
    proposed edge; do not transfer produced-water or surface-sediment responses.
  - If no supported edge is found, retain the bounded evidence-limited status and
    the unresolved finding.
limitations:
- Same-agent partial scientific assessment, not independent peer review or exhaustive
  habitat-mechanism coverage.
- An 2013 main web text was inspected in the recorded scope, but its supplemental
  mapping and original figure pixels were not. Guo 2023 is abstract-only. Shared-library/native
  access failures do not prove global unavailability.
- Primary sequence-archive pages were not fully retrieved; indexed metadata and repeated
  database titles do not resolve core-versus-wastewater identity or establish independent
  samples.
- No graph, definition, taxon, parameter range or status promotion is selected. The
  one-row hierarchy correction leaves the mechanism gap open.
- Actual maintained writes, graph events, native histories and canonical review saves
  remain zero. Fresh applied acceptance is required; the currently running QC concerns
  the preceding corrected commit.
links:
- .temp/soil-causal-20261210/oil-reservoir-sediment-parent-projection-proof-v2.json
- .temp/soil-causal-20261210/oil-reservoir-sediment-parent-v2/projection-reading.json
```
