# The containing ditch and the material class of drainage-ditch sediment

- Review: 20261215T123433Z-ditch-sediment-container-parent
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T12:32:52.028199Z
- Finished UTC: 2026-12-15T12:34:33.586889Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Drainage-ditch sediment belongs to the class of sediment. Its GOLD hierarchy also records the containing channel, which contributes an unsupported strictly broader parent. A single exact guard corrects that contribution.

## Scope And Provenance

Material and container identity, both direct parent contributions, current governed source and preserved phosphorus evidence.

Selection: The unresolved exact-owner parent finding on the committed drainage-ditch sediment graph source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 24e066e9d275d9c42e44d3413ec5a97364e4d2e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c6f845a8b8 | data/habitats/aquatic/sediment__a36658ce.yaml | generated | Sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record schema | passed | True | habitatmech:GOLD.c6f845a8b8 | The current record passed. |
| Existing overlay schema | passed | True | habitatmech:GOLD.c6f845a8b8 | The current three-edge phosphorus overlay passed. |
| Projected strict record | passed | True | habitatmech:GOLD.c6f845a8b8 | The projected closed record has no strict errors. |
| Native contributor and complete projection | passed | True | habitatmech:GOLD.c6f845a8b8 | The exact path and resolved prefix match the new exclusion. Tracing the actual seeder reproduced the independent sediment genus. Only the one target changed among 3,218 concepts, and all locked paths were identical. The generated record changed only in parent_habitats and the additional native source-parent event. The emitted graph and source-attestation sections remained byte-identical. |

## Scientific And Domain Assessments

### Ditch and sediment parent contributions

grounding: concern. Targets: habitatmech:GOLD.c6f845a8b8.

The exact GOLD prefix supplies the containing ditch as a parent of its sediment. That link encodes location. The independently supplied sediment class captures the material genus.

### Material identity in the field and laboratory graph

graph: supported. Targets: habitatmech:GOLD.c6f845a8b8.

The existing study sampled bed material in agricultural ditches. Its location and phosphorus extraction graph are consistent with the retained sediment genus.

## Findings

### F1: The containing drainage ditch is recorded as a broader class of its sediment

major / open / confirmed; issue key: habitatmech-gold.c6f845a8b8-gold-context-parent.

The exact GOLD prefix supplies the containing ditch as a parent of its sediment. That link encodes location. The independently supplied sediment class captures the material genus.

## Recommended Actions And Acceptance Checks

### ACT1

Append the exact GOLD context exclusion for node 7924’s source path and expected resolved parent ENVO:00000140.

- Verify that the emitted parent list contains only ENVO:00002007 and that the native SOURCE_PARENT_EXCLUDED event identifies the exact source path and containing ditch.
- Reproduce the complete projected record with the forced native canary. Preserve the existing phosphorus overlay, the generated graph and source-attestation bytes, the eight organism assertions and all preceding events. Validate the resulting record and curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/sediment__a36658ce.yaml; parent_habitats and source_attestations | supports | The record currently names both the water-collecting ditch and particulate sediment as broader parents. Its sole attestation describes eight organism assertions at GOLD node 7924. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Environmental &gt; Aquatic &gt; Freshwater &gt; Drainage ditch &gt; Sediment | supports | Node 7924 names sediment within a drainage ditch. Its immediate prefix is represented by GOLD nodes 7922 and 7923. These are distinct inventory rows and distinct concepts. |
| E3 | data/raw/ontology_terms.tsv; ENVO:00000140 and ENVO:00002007 | supports | ENVO defines the ditch by its water-collecting function. The sediment class describes particulate material formed by transport and deposition. A bed sample belongs to the sediment material class. |
| E4 | src/habitatmech/seed.py; resolve_gold and ingest_gold | supports | The native leaf resolver returns ENVO:00002007 as an extra parent for the source-qualified Sediment leaf. A separate prefix lookup contributes ENVO:00000140 from the containing ditch. The exact guard acts on that second contribution alone. |
| E5 | https://doi.org/10.1016/j.ecoleng.2011.06.042; Kröger and Moore (2011), Methods 2.1–2.2 and Figure 1 | supports | The authors took upper bed sediment from agricultural drainage channels for laboratory analysis. This site-level observation corroborates the distinction between the sampled material and the containing channel. It does not identify particular GOLD members. |
| E6 | reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml; F2 and F1 | context_only | F2 identified the containing-ditch parent, while F1 concerns the schema and export semantics of the original mapping endpoint. Only the F2 lineage is under review here. |
| E7 | reviews/structured/20261215T120339Z-ditch-sediment-phosphorus-extraction/review.yaml; F1, phosphorus extraction | context_only | This earlier source-bound review proposed two laboratory extraction measurements and identified the parent issue as separate. The graph was applied before the current scientific review. |
| E8 | curation/causal_graphs/sediment__a36658ce.yaml; drainage_ditch_sediment_extractable_phosphorus | context_only | The existing graph names the field source and compares two operational extraction procedures. Its identifiers, three edges and evidence remain applicable. |

## Limits And Additional Notes

- The source-qualified owner retains the original narrowMatch endpoint. October F1 on mapping semantics and the separate phosphorus review F1 retain their prior dispositions.
- The primary article provides an example from drainage channels. The GOLD inventory does not connect the eight organism assertions to that field study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T123433Z-ditch-sediment-container-parent
kind: record
repository: CultureBotAI/HabitatMech
title: The containing ditch and the material class of drainage-ditch sediment
started_at: '2026-12-15T12:32:52.028199Z'
finished_at: '2026-12-15T12:34:33.586889Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator traced the two native parent contributions and rechecked
    the original sediment sampling description while preparing this change.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: 24e066e9d275d9c42e44d3413ec5a97364e4d2e0
  state: git_commit
  inputs:
  - path: curation/causal_graphs/sediment__a36658ce.yaml
    sha256: c9a4f3846b86b6a5394abb0bcb62cfbf885687ea559712bbc548a045fab76bc8
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/aquatic/drainage_ditch.yaml
    sha256: 4cd9104f15f7225f123c47ab7eae51828ec541abf8499f02136b81003e417ff1
    role: context
  - path: data/habitats/aquatic/sediment__a36658ce.yaml
    sha256: 8330102d766904736948fcb08da9227f5133a8cd3498207621541a8114248a7b
    role: target
  - path: data/habitats/terrestrial/sediment.yaml
    sha256: e241f7e4ccd54662559df33e5234a2f05c6a7b02fa44e9721772dc5d7917b8a5
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml
    sha256: d6249959b97223d7ef6f7c6c9167865d75ce0ee1a6a35803f187e3869cdcb747
    role: context
  - path: reviews/structured/20261215T120339Z-ditch-sediment-phosphorus-extraction/review.yaml
    sha256: 248403a4c2a48ed9e5bbf7a5d6d9f345f4cd54748b21f76584d89fd0f0bf73c8
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.c6f845a8b8
  path: data/habitats/aquatic/sediment__a36658ce.yaml
  label: Sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded exact GOLD context-parent exclusions
summary: Drainage-ditch sediment belongs to the class of sediment. Its GOLD hierarchy
  also records the containing channel, which contributes an unsupported strictly broader
  parent. A single exact guard corrects that contribution.
scope:
  description: Material and container identity, both direct parent contributions,
    current governed source and preserved phosphorus evidence.
  selection: The unresolved exact-owner parent finding on the committed drainage-ditch
    sediment graph source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c6f845a8b8
checks:
- check_id: C1
  name: Baseline record schema
  command: just validate data/habitats/aquatic/sediment__a36658ce.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The current record passed.
- check_id: C2
  name: Existing overlay schema
  command: just validate-causal curation/causal_graphs/sediment__a36658ce.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The current three-edge phosphorus overlay passed.
- check_id: C3
  name: Projected strict record
  command: just validate-strict .temp/ditch-parent/projected.yaml --out .temp/ditch-parent/proposed-strict.tsv
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The projected closed record has no strict errors.
- check_id: C4
  name: Native contributor and complete projection
  command: python .temp/ditch-parent/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  summary: The exact path and resolved prefix match the new exclusion. Tracing the
    actual seeder reproduced the independent sediment genus. Only the one target changed
    among 3,218 concepts, and all locked paths were identical. The generated record
    changed only in parent_habitats and the additional native source-parent event.
    The emitted graph and source-attestation sections remained byte-identical.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/sediment__a36658ce.yaml
  locator: parent_habitats and source_attestations
  summary: The record currently names both the water-collecting ditch and particulate
    sediment as broader parents. Its sole attestation describes eight organism assertions
    at GOLD node 7924.
  support: supports
  snapshot_sha256: 8330102d766904736948fcb08da9227f5133a8cd3498207621541a8114248a7b
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Environmental > Aquatic > Freshwater > Drainage ditch > Sediment
  summary: Node 7924 names sediment within a drainage ditch. Its immediate prefix
    is represented by GOLD nodes 7922 and 7923. These are distinct inventory rows
    and distinct concepts.
  support: supports
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E3
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000140 and ENVO:00002007
  summary: ENVO defines the ditch by its water-collecting function. The sediment class
    describes particulate material formed by transport and deposition. A bed sample
    belongs to the sediment material class.
  support: supports
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E4
  kind: record_content
  reference: src/habitatmech/seed.py
  locator: resolve_gold and ingest_gold
  summary: The native leaf resolver returns ENVO:00002007 as an extra parent for the
    source-qualified Sediment leaf. A separate prefix lookup contributes ENVO:00000140
    from the containing ditch. The exact guard acts on that second contribution alone.
  support: supports
  snapshot_sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.ecoleng.2011.06.042
  locator: Kröger and Moore (2011), Methods 2.1–2.2 and Figure 1
  summary: The authors took upper bed sediment from agricultural drainage channels
    for laboratory analysis. This site-level observation corroborates the distinction
    between the sampled material and the containing channel. It does not identify
    particular GOLD members.
  support: supports
  snapshot_sha256: 898e823515cdb87d7c7a60c698b3ef0536130132b00d23f90270b32f797326bb
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261012T125037Z-sediment__a36658ce/review.yaml
  locator: F2 and F1
  summary: F2 identified the containing-ditch parent, while F1 concerns the schema
    and export semantics of the original mapping endpoint. Only the F2 lineage is
    under review here.
  support: context_only
  snapshot_sha256: d6249959b97223d7ef6f7c6c9167865d75ce0ee1a6a35803f187e3869cdcb747
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261215T120339Z-ditch-sediment-phosphorus-extraction/review.yaml
  locator: F1, phosphorus extraction
  summary: This earlier source-bound review proposed two laboratory extraction measurements
    and identified the parent issue as separate. The graph was applied before the
    current scientific review.
  support: context_only
  snapshot_sha256: 248403a4c2a48ed9e5bbf7a5d6d9f345f4cd54748b21f76584d89fd0f0bf73c8
  accessed_at: '2026-12-15T12:34:33.586889Z'
- evidence_id: E8
  kind: record_content
  reference: curation/causal_graphs/sediment__a36658ce.yaml
  locator: drainage_ditch_sediment_extractable_phosphorus
  summary: The existing graph names the field source and compares two operational
    extraction procedures. Its identifiers, three edges and evidence remain applicable.
  support: context_only
  snapshot_sha256: c9a4f3846b86b6a5394abb0bcb62cfbf885687ea559712bbc548a045fab76bc8
  accessed_at: '2026-12-15T12:34:33.586889Z'
assessments:
- assessment_id: A1
  area: grounding
  topic: Ditch and sediment parent contributions
  outcome: concern
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  summary: The exact GOLD prefix supplies the containing ditch as a parent of its
    sediment. That link encodes location. The independently supplied sediment class
    captures the material genus.
- assessment_id: A2
  area: graph
  topic: Material identity in the field and laboratory graph
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  evidence_ids:
  - E5
  - E7
  - E8
  summary: The existing study sampled bed material in agricultural ditches. Its location
    and phosphorus extraction graph are consistent with the retained sediment genus.
findings:
- finding_id: F1
  issue_key: habitatmech-gold.c6f845a8b8-gold-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: The containing drainage ditch is recorded as a broader class of its sediment
  description: The exact GOLD prefix supplies the containing ditch as a parent of
    its sediment. That link encodes location. The independently supplied sediment
    class captures the material genus.
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded exact GOLD context-parent exclusions
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T125037Z-sediment__a36658ce
    finding_id: F2
actions:
- action_id: ACT1
  description: Append the exact GOLD context exclusion for node 7924’s source path
    and expected resolved parent ENVO:00000140.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.c6f845a8b8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded exact GOLD context-parent exclusions
  acceptance_checks:
  - Verify that the emitted parent list contains only ENVO:00002007 and that the native
    SOURCE_PARENT_EXCLUDED event identifies the exact source path and containing ditch.
  - Reproduce the complete projected record with the forced native canary. Preserve
    the existing phosphorus overlay, the generated graph and source-attestation bytes,
    the eight organism assertions and all preceding events. Validate the resulting
    record and curation history.
limitations:
- The source-qualified owner retains the original narrowMatch endpoint. October F1
  on mapping semantics and the separate phosphorus review F1 retain their prior dispositions.
- The primary article provides an example from drainage channels. The GOLD inventory
  does not connect the eight organism assertions to that field study.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T125037Z-sediment__a36658ce
  relationship: F2 is the predecessor for the containing-ditch finding. F1 on the
    mapping endpoint remains separate.
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T120339Z-ditch-sediment-phosphorus-extraction
  relationship: Earlier graph proposal belongs to another family and its application
    is already present in the reviewed baseline.
```
