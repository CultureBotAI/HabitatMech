# Rift valley: Bilate-soil respiration comparison proposal

- Review: 20261214T033036Z-rift-valley-bilate-respiration-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T03:21:12Z
- Finished UTC: 2026-12-14T03:30:36Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded laboratory respiration graph is supported and privately validated. It remains unapplied; inherited taxon and synonym scope are not endorsed.

## Scope And Provenance

One rift-valley record and one exact Bilate-soil laboratory contrast, with the whole current record and private projection read.

Selection: ENVO:00000302 from the remaining terrestrial graphless inventory; outside the frozen 68 batch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000302 | data/habitats/terrestrial/rift_valley.yaml | generated | rift valley |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate | passed | True | ENVO:00000302 | Actual command exited 0; the complete log and private projection were read. |
| just validate-strict | passed | True | ENVO:00000302 | Actual command exited 0; the complete log and private projection were read. |
| just validate-causal | passed | True | ENVO:00000302 | Actual command exited 0; the complete log and private projection were read. |
| just validate-strict | passed | True | ENVO:00000302 | Actual command exited 0; the complete log and private projection were read. |
| Applied curation acceptance | unavailable | True | ENVO:00000302 | Actual event/history, forced canary, corpus/site regeneration, full QC and applied scientific follow-up remain pending. |

## Scientific And Domain Assessments

### Habitat context and broader parent

identity: supported. Targets: ENVO:00000302.

Bilate soil is an explicitly scoped sample from the Rift Valley. The owner remains a landform and valley subtype; plant species are experimental factors rather than habitat identity.

### Comparison, direction and assay endpoint

graph: supported. Targets: ENVO:00000302.

The selected treatment contrasts two single-species stands. Distinct Table 3 Tukey groups support the direction. Seven pots represent laboratory replication of one pooled field soil. No unplanted comparison, randomized design, field response or inferred mediator is asserted.

### Input and projected-record preservation

consistency: supported. Targets: ENVO:00000302.

Only causal_graphs changes. Definition, synonyms, valley parent, source count/unit, score, strain annotation, SEEDED status and prior history are preserved. No actual curation event exists yet.

### Inherited association and synonym limits

scope: unknown. Targets: ENVO:00000302.

A volcanic South Rift is not independently verified here as the tectonic valley described by the owner. PREGO characteristic residency and the inherited exact rift-zone synonym remain unverified; the soil graph does not validate either.

## Findings

### F1: Supported Bilate-soil graph remains unapplied

minor / open / confirmed; issue key: rift-valley-supported-bilate-respiration-graph-not-applied.

The maintained record lacks the scoped graph represented by the validated private candidate. Actual event/history, canary, generation and applied acceptance remain outstanding.

## Recommended Actions And Acceptance Checks

### A1

After frozen 68, reconcile finding heads and apply the exact graph through its authoritative overlay.

- Recheck target and input hashes and current native finding heads.
- Preserve the three nodes, two edges and assay limits; append a real graph event and session history.
- Inspect a forced canary, regenerate corpus/site, review the full diff and pass required applied gates.
- Save a linked applied scientific assessment while retaining unresolved source-association limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/rift_valley.yaml; Whole current generated record | supports | The graphless record is EXACT and SEEDED, with a valley parent, one PREGO TAXON assertion, one strain association and one historical event. |
| E2 | data/raw/ontology_terms.tsv; Row 6891; ontology_subclass_edges.tsv row 4942; PATHS.tsv row 541 | supports | The frozen ontology defines a tectonic rift valley under valley. The definition, parent and slug are preserved; the rift-zone synonym scope is not newly endorsed. |
| E3 | data/raw/prego_habitats.tsv; Row 679; prego_habitat_taxa.tsv row 4539 | supports | The PREGO row supplies one TAXON assertion and score 3, with the Shewanella loihica PV-4 association. These are source annotations, not evidence of the selected soil mechanism. |
| E4 | DOI:10.1007/s11104-026-08512-9; Methods, Soil respiration Results and Table 3 Bilate rows; original PDF pages 11-12 | supports | The original supports the selected species comparison in seven pots per treatment using a single pooled soil. The main scientific text and Table 3 pixels were read; no unplanted control was used. |
| E5 | .temp/soil-causal-20261210/rift-valley-wickander-private/rift_valley.yaml; Whole private overlay and native generated projection | supports | The three-node graph distinguishes habitat sampling context, complete plant-species treatment and assayed respiration. It adds no field flux or intermediate microbial mechanism. |
| E6 | .temp/soil-causal-20261210/rift-valley-wickander-projection-proof.json; Actual current schema/strict, overlay and projected strict checks; full concept comparison | supports | All four checks passed. Only this graph field differs; 3,217 other complete concepts are unchanged. The complete projection and logs were inspected. |
| E7 | .temp/soil-causal-20261210/rift-valley-wickander2026-source-reading.json; Declared primary reading, source-context checks and limits | supports | JGI identifies PV-4 as a marine Naha Vent isolate on Loihi South Rift. That page does not establish tectonic rift-valley occupancy. The NIBIO report page 17 independently places Bilate Zuria near Lake Hawassa in the Rift Valley. |
| E8 | .temp/soil-causal-20261210/rift-valley-wickander2026-import-verified.json; Selected original PDF and catalog metadata | supports | The unchanged CC BY 4.0 PDF and catalog record are hash-verified local imports. Ingestion exited 2; Drive publication remains pending. |

## Limits And Additional Notes

- Unapplied private proposal; canonical persistence is deferred while the existing archive check runs.
- No unplanted control or reported treatment randomization; one pooled field soil supplies the seven replicate pots.
- Methods and Table 3 use different respiration mass units. No numerical effect size is represented.
- Supplementary figures and raw data were not fully reviewed. Enzyme technical replicates and inferred nutrient-limitation models are not used as extra causal evidence.
- The inherited PREGO strain association and rift-zone synonym are not independently endorsed.
- Source import is locally durable; Drive publication is pending. The original retrieval interval is preserved separately from catalog import time.
- No fresh full-corpus QC, applied acceptance or whole-goal completion is claimed. The frozen 68 plan is unchanged.
- Ignored and hidden files were included in exact owner/slug searches across canonical reviews and maintained curation; no matching bundle or curation row was returned. This is bounded discovery, not exhaustive historical scientific coverage.
- PDF rendering reused a cached pinned dependency after an unversioned metadata error. Context7 returned budget-exceeded; no retry or configuration change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T033036Z-rift-valley-bilate-respiration-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Rift valley: Bilate-soil respiration comparison proposal'
started_at: '2026-12-14T03:21:12Z'
finished_at: '2026-12-14T03:30:36Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-source appraisal and complete private projection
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
  - path: data/habitats/terrestrial/rift_valley.yaml
    sha256: fbb9afdd5fe2881445176951507fb7aba9a50e54b60e92c7b8061558a1a0fa1c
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
- target_id: ENVO:00000302
  path: data/habitats/terrestrial/rift_valley.yaml
  label: rift valley
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rift_valley.yaml
    role: Potential authoritative graph overlay; not applied
summary: A bounded laboratory respiration graph is supported and privately validated.
  It remains unapplied; inherited taxon and synonym scope are not endorsed.
scope:
  description: One rift-valley record and one exact Bilate-soil laboratory contrast,
    with the whole current record and private projection read.
  selection: ENVO:00000302 from the remaining terrestrial graphless inventory; outside
    the frozen 68 batch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000302
  exclusions:
  - target: Independent PREGO taxon-residency and ontology synonym adjudication
    reason: The inspected strain provenance does not settle the broader association;
      these fields are preserved.
  - target: Supplementary figures, raw Zenodo data and all proposed biochemical mediators
    reason: Not fully inspected; the selected comparison is documented in the main
      Methods, Results and Table 3.
checks:
- check_id: C1
  name: just validate
  command: just validate data/habitats/terrestrial/rift_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete log and private projection were read.
- check_id: C2
  name: just validate-strict
  command: just validate-strict data/habitats/terrestrial/rift_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete log and private projection were read.
- check_id: C3
  name: just validate-causal
  command: just validate-causal .temp/soil-causal-20261210/rift-valley-wickander-private/rift_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete log and private projection were read.
- check_id: C4
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/rift-valley-wickander-private/projection-rift-valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete log and private projection were read.
- check_id: C5
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000302
  summary: Actual event/history, forced canary, corpus/site regeneration, full QC
    and applied scientific follow-up remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/rift_valley.yaml
  locator: Whole current generated record
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The graphless record is EXACT and SEEDED, with a valley parent, one PREGO
    TAXON assertion, one strain association and one historical event.
  snapshot_sha256: fbb9afdd5fe2881445176951507fb7aba9a50e54b60e92c7b8061558a1a0fa1c
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Row 6891; ontology_subclass_edges.tsv row 4942; PATHS.tsv row 541
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The frozen ontology defines a tectonic rift valley under valley. The definition,
    parent and slug are preserved; the rift-zone synonym scope is not newly endorsed.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: Row 679; prego_habitat_taxa.tsv row 4539
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The PREGO row supplies one TAXON assertion and score 3, with the Shewanella
    loihica PV-4 association. These are source annotations, not evidence of the selected
    soil mechanism.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s11104-026-08512-9
  locator: Methods, Soil respiration Results and Table 3 Bilate rows; original PDF
    pages 11-12
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The original supports the selected species comparison in seven pots per
    treatment using a single pooled soil. The main scientific text and Table 3 pixels
    were read; no unplanted control was used.
  snapshot_sha256: 89e5e487add292b32232a05327443003574e448786f603ff53283398732803ae
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/rift-valley-wickander-private/rift_valley.yaml
  locator: Whole private overlay and native generated projection
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The three-node graph distinguishes habitat sampling context, complete plant-species
    treatment and assayed respiration. It adds no field flux or intermediate microbial
    mechanism.
  snapshot_sha256: 87c2109281ae5dadaa68ba4505d0eb3e423d906163123598395a294088e69eb1
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/rift-valley-wickander-projection-proof.json
  locator: Actual current schema/strict, overlay and projected strict checks; full
    concept comparison
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: All four checks passed. Only this graph field differs; 3,217 other complete
    concepts are unchanged. The complete projection and logs were inspected.
  snapshot_sha256: 5cef0309a72cb5de43ca68117b1b0c202c0d5e2b180d2c03f3bfba3e7d4758ac
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/rift-valley-wickander2026-source-reading.json
  locator: Declared primary reading, source-context checks and limits
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: JGI identifies PV-4 as a marine Naha Vent isolate on Loihi South Rift.
    That page does not establish tectonic rift-valley occupancy. The NIBIO report
    page 17 independently places Bilate Zuria near Lake Hawassa in the Rift Valley.
  snapshot_sha256: dc521fedaa1a9552a853db04706a3ce157e53db0c9fd92b67703899e7bd6099b
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/rift-valley-wickander2026-import-verified.json
  locator: Selected original PDF and catalog metadata
  accessed_at: '2026-12-14T03:30:36Z'
  support: supports
  summary: The unchanged CC BY 4.0 PDF and catalog record are hash-verified local
    imports. Ingestion exited 2; Drive publication remains pending.
  snapshot_sha256: 4daf55c21b1b5950b0229b34b73a5e35bd6f9c6e70d4ea6080f0106ef5e69473
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat context and broader parent
  outcome: supported
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E1
  - E2
  - E4
  - E7
  summary: Bilate soil is an explicitly scoped sample from the Rift Valley. The owner
    remains a landform and valley subtype; plant species are experimental factors
    rather than habitat identity.
- assessment_id: A2
  area: graph
  topic: Comparison, direction and assay endpoint
  outcome: supported
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E4
  - E5
  summary: The selected treatment contrasts two single-species stands. Distinct Table
    3 Tukey groups support the direction. Seven pots represent laboratory replication
    of one pooled field soil. No unplanted comparison, randomized design, field response
    or inferred mediator is asserted.
- assessment_id: A3
  area: consistency
  topic: Input and projected-record preservation
  outcome: supported
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  summary: Only causal_graphs changes. Definition, synonyms, valley parent, source
    count/unit, score, strain annotation, SEEDED status and prior history are preserved.
    No actual curation event exists yet.
- assessment_id: A4
  area: scope
  topic: Inherited association and synonym limits
  outcome: unknown
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E2
  - E3
  - E7
  summary: A volcanic South Rift is not independently verified here as the tectonic
    valley described by the owner. PREGO characteristic residency and the inherited
    exact rift-zone synonym remain unverified; the soil graph does not validate either.
findings:
- finding_id: F1
  issue_key: rift-valley-supported-bilate-respiration-graph-not-applied
  category: completeness
  title: Supported Bilate-soil graph remains unapplied
  severity: minor
  status: open
  certainty: confirmed
  target_ids:
  - ENVO:00000302
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rift_valley.yaml
    role: Potential authoritative graph overlay; not applied
  description: The maintained record lacks the scoped graph represented by the validated
    private candidate. Actual event/history, canary, generation and applied acceptance
    remain outstanding.
  normalization_reason: A supported optional enrichment within the requested goal;
    the gap does not invalidate habitat identity.
actions:
- action_id: A1
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000302
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rift_valley.yaml
    role: Potential authoritative graph overlay; not applied
  description: After frozen 68, reconcile finding heads and apply the exact graph
    through its authoritative overlay.
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck target and input hashes and current native finding heads.
  - Preserve the three nodes, two edges and assay limits; append a real graph event
    and session history.
  - Inspect a forced canary, regenerate corpus/site, review the full diff and pass
    required applied gates.
  - Save a linked applied scientific assessment while retaining unresolved source-association
    limits.
limitations:
- Unapplied private proposal; canonical persistence is deferred while the existing
  archive check runs.
- No unplanted control or reported treatment randomization; one pooled field soil
  supplies the seven replicate pots.
- Methods and Table 3 use different respiration mass units. No numerical effect size
  is represented.
- Supplementary figures and raw data were not fully reviewed. Enzyme technical replicates
  and inferred nutrient-limitation models are not used as extra causal evidence.
- The inherited PREGO strain association and rift-zone synonym are not independently
  endorsed.
- Source import is locally durable; Drive publication is pending. The original retrieval
  interval is preserved separately from catalog import time.
- No fresh full-corpus QC, applied acceptance or whole-goal completion is claimed.
  The frozen 68 plan is unchanged.
notes:
- Ignored and hidden files were included in exact owner/slug searches across canonical
  reviews and maintained curation; no matching bundle or curation row was returned.
  This is bounded discovery, not exhaustive historical scientific coverage.
- PDF rendering reused a cached pinned dependency after an unversioned metadata error.
  Context7 returned budget-exceeded; no retry or configuration change.
links:
- https://link.springer.com/article/10.1007/s11104-026-08512-9
- https://genome.jgi.doe.gov/portal/she_p/she_p.home.html
```
