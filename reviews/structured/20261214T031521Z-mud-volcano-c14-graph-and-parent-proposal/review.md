# Mud volcano: C14 assay graph and context-parent correction

- Review: 20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T03:00:27Z
- Finished UTC: 2026-12-14T03:15:21Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current terrestrial-biome parent confuses setting with superclass. The private correction and a bounded C14 assay graph passed projection checks. Both findings remain open; the inherited taxon association and upstream volcano-definition scope remain unverified.

## Scope And Provenance

One mud-volcano record, its exact GOLD context-parent contribution and the C14 experimental graph proposal. The complete current record and combined private projection were inspected.

Selection: ENVO:00000402 from the remaining terrestrial graphless queue; outside the frozen 68-record application plan.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000402 | data/habitats/terrestrial/mud_volcano.yaml | generated | mud volcano |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate | passed | True | ENVO:00000402 | Actual command exited 0; complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000402 | Actual command exited 0; complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000402 | Actual command exited 0; complete output log and its hash were inspected. |
| just validate-causal | passed | True | ENVO:00000402 | Actual command exited 0; complete output log and its hash were inspected. |
| just validate-strict | passed | True | ENVO:00000402 | Actual command exited 0; complete output log and its hash were inspected. |
| Applied curation acceptance | unavailable | True | ENVO:00000402 | The proposal remains unapplied. Actual graph event, session histories, forced canary, full regeneration, render, QC and an applied scientific assessment are pending. |

## Scientific And Domain Assessments

### Habitat identity, source units and lifecycle

identity: supported. Targets: ENVO:00000402.

The source concepts refer to the mud-volcano feature. The proposal preserves identity, definition, category, synonym, both source attestations and their distinct counts/units, existing ITEM-derived status and all prior history.

### GOLD context contribution to hierarchy

grounding: concern. Targets: ENVO:00000402.

The feature is not a terrestrial biome. The exact parent exclusion preserves the independent frozen ontology volcano contribution and does not redefine the record.

### Assay direction and representation

graph: supported. Targets: ENVO:00000402.

C14 is explicitly scoped and the full headspace treatment remains visible. A measured rate endpoint is used. The limited experiment does not establish a specific microbial pathway or a universal habitat response.

### Private projection preservation

consistency: supported. Targets: ENVO:00000402.

Only the selected parent contribution, projected parent event and graph differ. The other 3,217 complete concepts remain equal. This private projection is not an applied canary.

### Inherited taxon and ontology-definition limits

scope: unknown. Targets: ENVO:00000402.

The taxon name has external nomenclatural support, but its characteristic mud-volcano presence was not established. The igneous wording of the retained volcano definition needs separate upstream assessment. These unchanged claims are outside the positive graph verdict.

## Findings

### F1: Terrestrial-biome setting is represented as a mud-volcano superclass

major / open / confirmed; issue key: mud-volcano-terrestrial-biome-context-parent.

The exact GOLD.fef26d8345 source path supplies ENVO:00000446 as a parent. That node describes environmental setting, not a broader type of geological feature. The guarded private exclusion remains unapplied.

### F2: Supported C14 assay graph remains unapplied

minor / open / confirmed; issue key: mud-volcano-supported-c14-graph-not-applied.

The maintained record lacks the scoped experimental graph represented by the private candidate. Actual event/history, canary, regeneration and applied acceptance remain pending. No general natural mechanism is claimed.

## Recommended Actions And Acceptance Checks

### A1

After the separate frozen 68-record batch, reconcile current finding heads and apply the exact parent exclusion and scoped graph through authoritative inputs.

- Recheck exact target, input, candidate, projection and current native finding-head evidence before writing.
- Append only the reviewed GOLD.fef26d8345 parent exclusion and preserve both source attestations, distinct counts/units, existing status and prior history.
- Preserve the three node IDs, two edge IDs, measured endpoint and C14 assay limitations; append a real graph event and session histories for overlay creation and parent-table editing.
- Inspect a forced canary, regenerate corpus and site, inspect the complete diff and pass required applied validation and QC gates.
- Save a linked applied scientific assessment before closing either finding, retaining the unresolved taxon and upstream-definition limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mud_volcano.yaml; Complete generated record | supports | The current mud-volcano record is EXACT and REVIEWED, has two source attestations, one PREGO taxon entry, three historical events and no graph. Its parents are volcano and terrestrial biome. |
| E2 | data/raw/ontology_terms.tsv; Rows 6988, 6836 and 7030; ontology_subclass_edges.tsv row 5055 | supports | The frozen ontology treats mud volcano as a geological feature under volcano. A terrestrial biome is a different environmental scale. The retained volcano definition mentions igneous material; its upstream scope is not newly endorsed by this bounded correction. |
| E3 | data/raw/gold_ecosystem_paths.tsv; Row 477; decisions.tsv rows 1411 and 1433; gold_path_triads.tsv rows 884-886 | supports | The GOLD mud-volcano path has three ecosystem nodes and 14 ORGANISM assertions. Its terrestrial parent supplies context. GOLD and PREGO source concepts have ITEM decisions; their counts and units are kept separate. |
| E4 | data/raw/prego_habitat_taxa.tsv; Row 4781; prego_habitats.tsv row 684 | supports | The inherited NCBITaxon:642780 association reproduces PREGO. Its count, score and rank are preserved. Reproduction does not independently verify ecological residency. |
| E5 | DOI:10.3390/microorganisms12071349; Slobodkin et al. (2024), Methods 2.1-2.2, Results 3.1-3.2, Table 1 and Figure 1, C14 | supports | The original JATS text and original figure pixels support the selected C14 air-headspace assay comparison. The figure and table agree on this sample. Assay replication was not reported in the inspected Methods or caption. |
| E6 | .temp/soil-causal-20261210/mud-volcano-slobodkin-private/mud_volcano.yaml; Complete three-node, two-edge private candidate | supports | The graph separates the sampling context from the complete headspace treatment and represents the measured tracer-derived rate. It excludes numerical effect size, significance, oxygen-only attribution, field emission and taxon mediation. |
| E7 | .temp/soil-causal-20261210/mud-volcano-parent-projection-proof.json; Exact exclusion row, current schema/strict checks and parent-only projection | supports | The private row removes only the GOLD terrestrial-biome contribution. The independent ontology parent and unrelated fields remain; 3,217 other complete concepts are unchanged. |
| E8 | .temp/soil-causal-20261210/mud-volcano-slobodkin-projection-proof.json; Combined graph and parent projection with complete output and logs inspected | supports | Overlay and projected strict validation passed. Only this owner changes among 3,218 concepts. The source-parent event is projected; no actual graph event, session history or maintained curation has been written. |
| E9 | .temp/soil-causal-20261210/mud-volcano-context-reading.json; DSMZ DSM 22127 and LPSN Nocardioides scoriae pages; exact native rows | context_only | DSMZ records volcanic ash as the type-strain isolation material. LPSN confirms the current name and Marmoricola scoriae basonym. Neither inspected page establishes the PREGO mud-volcano association, and neither proves absence from that habitat. |
| E10 | .temp/soil-causal-20261210/mud-volcano-source-imports-verified.json; Original article and Figure 1 import verification | supports | Both CC BY 4.0 sources were locally imported and their object/catalog hashes verified. Each ingestion exited 2, leaving Drive publication pending. The source-reading receipt preserves the limited scientific reading scope. |

## Limits And Additional Notes

- Private proposal only. Canonical persistence and application remain deferred while the existing archive check runs; that check is not reported as passed.
- Only the declared main-text sections and Figure 1 were scientifically assessed. Supplements and the complete genomic interpretation were not reviewed.
- Unknown assay replication and the complete gas-headspace contrast limit interpretation. No statistical significance, numerical effect size or oxygen-only mechanism is asserted.
- Figure 1 labels an unselected sample C22 whereas Table 1 lists C23; this discrepancy is unresolved. The selected C14 identity agrees across the table and figure.
- The inherited PREGO taxon association and upstream volcano-definition scope remain unverified; no broad clean-record verdict is given.
- The article and figure are durable local imports with Drive publication pending. The article catalog acquisition field reflects import time; the actual upstream acquisition interval is separately preserved.
- No fresh full-corpus QC, applied acceptance or whole-corpus scientific completion is claimed. The frozen 68-record plan is unchanged.
- Ignored and hidden files were included in canonical identifier/slug/label searches. Target and finding metadata in 81 matching review bundles had no findings or target for this exact owner; the only matching maintained overlay was for mud material. This is a bounded discovery check, not a scientific review of all 81 bundles.
- Private source, candidate, projection and reading receipts are hashed in the preparation record. The projected parent event is not an actual curation event.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mud volcano: C14 assay graph and context-parent correction'
started_at: '2026-12-14T03:00:27Z'
finished_at: '2026-12-14T03:15:21Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific appraisal and complete private projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 2df8c288b3e8f44b9980a2d033fbfe3a77028c09
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: curation/causal_graphs/mud.yaml
    sha256: afdf5d6106c370dd7577526b525b262643d962700ddd7a8f92c891c0a9dc9f3b
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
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
  - path: data/habitats/terrestrial/mud_volcano.yaml
    sha256: a73cfbfe03280f249ef62ab90163556914b407bbef70bb179c41bb47313ab23e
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
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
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
- target_id: ENVO:00000402
  path: data/habitats/terrestrial/mud_volcano.yaml
  label: mud volcano
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.fef26d8345 terrestrial-biome context contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud_volcano.yaml
    role: Intended authoritative graph overlay; not yet created
summary: The current terrestrial-biome parent confuses setting with superclass. The
  private correction and a bounded C14 assay graph passed projection checks. Both
  findings remain open; the inherited taxon association and upstream volcano-definition
  scope remain unverified.
scope:
  description: One mud-volcano record, its exact GOLD context-parent contribution
    and the C14 experimental graph proposal. The complete current record and combined
    private projection were inspected.
  selection: ENVO:00000402 from the remaining terrestrial graphless queue; outside
    the frozen 68-record application plan.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000402
  exclusions:
  - target: Independent proof of PREGO ecological residency and revision of the upstream
      volcano definition
    reason: These are not resolved by the inspected source association or the selected
      experiment.
  - target: Whole-paper genomic mechanism assessment and supplementary materials
    reason: The selected assay requires no taxon, gene or iron-reduction mediator
      claim; these broader analyses were not completed.
checks:
- check_id: C1
  name: just validate
  command: just validate data/habitats/terrestrial/mud_volcano.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E7
  summary: Actual command exited 0; complete output log and its hash were inspected.
- check_id: C2
  name: just validate-strict
  command: just validate-strict data/habitats/terrestrial/mud_volcano.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E7
  summary: Actual command exited 0; complete output log and its hash were inspected.
- check_id: C3
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/mud-volcano-parent-private/projection-mud-volcano.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E7
  summary: Actual command exited 0; complete output log and its hash were inspected.
- check_id: C4
  name: just validate-causal
  command: just validate-causal .temp/soil-causal-20261210/mud-volcano-slobodkin-private/mud_volcano.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E8
  summary: Actual command exited 0; complete output log and its hash were inspected.
- check_id: C5
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/mud-volcano-slobodkin-private/projection-mud-volcano.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E8
  summary: Actual command exited 0; complete output log and its hash were inspected.
- check_id: C6
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000402
  summary: The proposal remains unapplied. Actual graph event, session histories,
    forced canary, full regeneration, render, QC and an applied scientific assessment
    are pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mud_volcano.yaml
  locator: Complete generated record
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The current mud-volcano record is EXACT and REVIEWED, has two source attestations,
    one PREGO taxon entry, three historical events and no graph. Its parents are volcano
    and terrestrial biome.
  snapshot_sha256: a73cfbfe03280f249ef62ab90163556914b407bbef70bb179c41bb47313ab23e
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Rows 6988, 6836 and 7030; ontology_subclass_edges.tsv row 5055
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The frozen ontology treats mud volcano as a geological feature under volcano.
    A terrestrial biome is a different environmental scale. The retained volcano definition
    mentions igneous material; its upstream scope is not newly endorsed by this bounded
    correction.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Row 477; decisions.tsv rows 1411 and 1433; gold_path_triads.tsv rows 884-886
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The GOLD mud-volcano path has three ecosystem nodes and 14 ORGANISM assertions.
    Its terrestrial parent supplies context. GOLD and PREGO source concepts have ITEM
    decisions; their counts and units are kept separate.
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E4
  kind: record_content
  reference: data/raw/prego_habitat_taxa.tsv
  locator: Row 4781; prego_habitats.tsv row 684
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The inherited NCBITaxon:642780 association reproduces PREGO. Its count,
    score and rank are preserved. Reproduction does not independently verify ecological
    residency.
  snapshot_sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.3390/microorganisms12071349
  locator: Slobodkin et al. (2024), Methods 2.1-2.2, Results 3.1-3.2, Table 1 and
    Figure 1, C14
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The original JATS text and original figure pixels support the selected
    C14 air-headspace assay comparison. The figure and table agree on this sample.
    Assay replication was not reported in the inspected Methods or caption.
  snapshot_sha256: 51ac2632daad21a340b7a0c1efcb4bdeacfbb28ee28c91f07f463aa7f2de508e
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/mud-volcano-slobodkin-private/mud_volcano.yaml
  locator: Complete three-node, two-edge private candidate
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The graph separates the sampling context from the complete headspace treatment
    and represents the measured tracer-derived rate. It excludes numerical effect
    size, significance, oxygen-only attribution, field emission and taxon mediation.
  snapshot_sha256: a6b337d6fea04b1a2d1b58e648e3091f33908fe3ad5b00715f92972506e837e1
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/mud-volcano-parent-projection-proof.json
  locator: Exact exclusion row, current schema/strict checks and parent-only projection
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: The private row removes only the GOLD terrestrial-biome contribution. The
    independent ontology parent and unrelated fields remain; 3,217 other complete
    concepts are unchanged.
  snapshot_sha256: cc137b34d59c3639d96bdd77f9c25584b68b2ba1ef3a396f4dab270ee225aa28
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/mud-volcano-slobodkin-projection-proof.json
  locator: Combined graph and parent projection with complete output and logs inspected
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: Overlay and projected strict validation passed. Only this owner changes
    among 3,218 concepts. The source-parent event is projected; no actual graph event,
    session history or maintained curation has been written.
  snapshot_sha256: 0a4af5900727e2eadcaf97c74a64159448c1fb302452c44dbf0f2143a7ae3cd8
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/mud-volcano-context-reading.json
  locator: DSMZ DSM 22127 and LPSN Nocardioides scoriae pages; exact native rows
  accessed_at: '2026-12-14T03:15:21Z'
  support: context_only
  summary: DSMZ records volcanic ash as the type-strain isolation material. LPSN confirms
    the current name and Marmoricola scoriae basonym. Neither inspected page establishes
    the PREGO mud-volcano association, and neither proves absence from that habitat.
  snapshot_sha256: 401482e404f9d6d1b36cfd890fe8cf0f748762893b64072b16c6d8112adc054b
- evidence_id: E10
  kind: record_content
  reference: .temp/soil-causal-20261210/mud-volcano-source-imports-verified.json
  locator: Original article and Figure 1 import verification
  accessed_at: '2026-12-14T03:15:21Z'
  support: supports
  summary: Both CC BY 4.0 sources were locally imported and their object/catalog hashes
    verified. Each ingestion exited 2, leaving Drive publication pending. The source-reading
    receipt preserves the limited scientific reading scope.
  snapshot_sha256: cdd1e4229284251f63ad01b658f45101408d71b90e6e6e91e4f3917fcf7f8fc9
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat identity, source units and lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The source concepts refer to the mud-volcano feature. The proposal preserves
    identity, definition, category, synonym, both source attestations and their distinct
    counts/units, existing ITEM-derived status and all prior history.
- assessment_id: A2
  area: grounding
  topic: GOLD context contribution to hierarchy
  outcome: concern
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: The feature is not a terrestrial biome. The exact parent exclusion preserves
    the independent frozen ontology volcano contribution and does not redefine the
    record.
- assessment_id: A3
  area: graph
  topic: Assay direction and representation
  outcome: supported
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E5
  - E6
  summary: C14 is explicitly scoped and the full headspace treatment remains visible.
    A measured rate endpoint is used. The limited experiment does not establish a
    specific microbial pathway or a universal habitat response.
- assessment_id: A4
  area: consistency
  topic: Private projection preservation
  outcome: supported
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E7
  - E8
  summary: Only the selected parent contribution, projected parent event and graph
    differ. The other 3,217 complete concepts remain equal. This private projection
    is not an applied canary.
- assessment_id: A5
  area: scope
  topic: Inherited taxon and ontology-definition limits
  outcome: unknown
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E2
  - E4
  - E9
  summary: The taxon name has external nomenclatural support, but its characteristic
    mud-volcano presence was not established. The igneous wording of the retained
    volcano definition needs separate upstream assessment. These unchanged claims
    are outside the positive graph verdict.
findings:
- finding_id: F1
  issue_key: mud-volcano-terrestrial-biome-context-parent
  category: grounding
  title: Terrestrial-biome setting is represented as a mud-volcano superclass
  severity: major
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00000402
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
    role: Exact GOLD.fef26d8345 terrestrial-biome context contribution
  description: The exact GOLD.fef26d8345 source path supplies ENVO:00000446 as a parent.
    That node describes environmental setting, not a broader type of geological feature.
    The guarded private exclusion remains unapplied.
  normalization_reason: A confirmed hierarchy error with an isolated source-contribution
    correction; the independent ontology parent is preserved.
- finding_id: F2
  issue_key: mud-volcano-supported-c14-graph-not-applied
  category: completeness
  title: Supported C14 assay graph remains unapplied
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00000402
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud_volcano.yaml
    role: Intended authoritative graph overlay; not yet created
  description: The maintained record lacks the scoped experimental graph represented
    by the private candidate. Actual event/history, canary, regeneration and applied
    acceptance remain pending. No general natural mechanism is claimed.
  normalization_reason: A supported enrichment within the graph goal; the missing
    optional example does not invalidate habitat identity.
actions:
- action_id: A1
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000402
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.fef26d8345 terrestrial-biome context contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud_volcano.yaml
    role: Intended authoritative graph overlay; not yet created
  description: After the separate frozen 68-record batch, reconcile current finding
    heads and apply the exact parent exclusion and scoped graph through authoritative
    inputs.
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck exact target, input, candidate, projection and current native finding-head
    evidence before writing.
  - Append only the reviewed GOLD.fef26d8345 parent exclusion and preserve both source
    attestations, distinct counts/units, existing status and prior history.
  - Preserve the three node IDs, two edge IDs, measured endpoint and C14 assay limitations;
    append a real graph event and session histories for overlay creation and parent-table
    editing.
  - Inspect a forced canary, regenerate corpus and site, inspect the complete diff
    and pass required applied validation and QC gates.
  - Save a linked applied scientific assessment before closing either finding, retaining
    the unresolved taxon and upstream-definition limits.
limitations:
- Private proposal only. Canonical persistence and application remain deferred while
  the existing archive check runs; that check is not reported as passed.
- Only the declared main-text sections and Figure 1 were scientifically assessed.
  Supplements and the complete genomic interpretation were not reviewed.
- Unknown assay replication and the complete gas-headspace contrast limit interpretation.
  No statistical significance, numerical effect size or oxygen-only mechanism is asserted.
- Figure 1 labels an unselected sample C22 whereas Table 1 lists C23; this discrepancy
  is unresolved. The selected C14 identity agrees across the table and figure.
- The inherited PREGO taxon association and upstream volcano-definition scope remain
  unverified; no broad clean-record verdict is given.
- The article and figure are durable local imports with Drive publication pending.
  The article catalog acquisition field reflects import time; the actual upstream
  acquisition interval is separately preserved.
- No fresh full-corpus QC, applied acceptance or whole-corpus scientific completion
  is claimed. The frozen 68-record plan is unchanged.
notes:
- Ignored and hidden files were included in canonical identifier/slug/label searches.
  Target and finding metadata in 81 matching review bundles had no findings or target
  for this exact owner; the only matching maintained overlay was for mud material.
  This is a bounded discovery check, not a scientific review of all 81 bundles.
- Private source, candidate, projection and reading receipts are hashed in the preparation
  record. The projected parent event is not an actual curation event.
links:
- https://www.mdpi.com/2076-2607/12/7/1349
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11279179/
- https://www.dsmz.de/collection/catalogue/details/culture/DSM-22127
- https://lpsn.dsmz.de/species/nocardioides-scoriae
```
