# Asphalt lake: superclass and synonym corrections, with mechanism evidence under assessment

- Review: 20261213T211144Z-asphalt-lake-hierarchy-synonym-gap
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T21:00:00Z
- Finished UTC: 2026-12-13T21:11:44.450238Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The record incorrectly treats terrestrial biome as a lake superclass and basin as an exact synonym. A validated private projection removes the GOLD context contribution and restores the upstream broad synonym scope. The record remains graphless while experimental provenance and newer enzyme studies are assessed.

## Scope And Provenance

One asphalt-lake owner and two exact source-derived errors; bounded mechanism screening.

Selection: ENVO:00000165 in the expanded graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000165 | data/habitats/terrestrial/asphalt_lake.yaml | generated | asphalt lake |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| inputs-v2-current-strict | passed | True | ENVO:00000165 | Actual strict validation; log SHA256 acf2b657e0ccec27e55a28b3f52dc4b9d4625126fa1505586feb6871edd18dde. |
| inputs-v2-projection-strict | passed | True | ENVO:00000165 | Actual strict validation; log SHA256 7433331a1ef5cf243a3cb155803f18ea2ce02b463a80a395e2426e21672340fc. |
| Whole-corpus private isolation | passed | True | ENVO:00000165 | Only this complete concept changes; 3217 other complete concepts are unchanged. No graph is added. |
| Applied quality gate | unavailable | True | ENVO:00000165 | Private proposal only. The running QC covers the preceding committed batch; fresh applied acceptance is required. |
| Applied ontology correspondence | unavailable | True | ENVO:00000165 | Private proposal only. The running QC covers the preceding committed batch; fresh applied acceptance is required. |

## Scientific And Domain Assessments

### Asphalt lake versus material and biome

identity: supported. Targets: ENVO:00000165.

Preserve the lake identity and its canonical lake superclass. A terrestrial context does not make a lake a biome.

### False context superclass

grounding: concern. Targets: ENVO:00000165.

Exclude only the exact GOLD terrestrial-biome contribution; retain independent ontology identity and lake superclass.

### Typed synonym scope

identity: concern. Targets: ENVO:00000165.

Restore basin to BROAD_SYNONYM while retaining tar pit and Asphalt lakes as their existing exact annotations.

### Counts and lifecycle

provenance: supported. Targets: ENVO:00000165.

Preserve three ORGANISM assertions, source path, category, label, definition and EXACT/REVIEWED status. Do not sum the distinct counts or replace identity from a MIxS role.

### Unresolved experimental boundary

graph: unknown. Targets: ENVO:00000165.

No graph selected in this proposal. A culture reported from the Pitch Lake area is not automatically evidence for a lake-material or whole-community response.

## Findings

### F1: Terrestrial biome is not a superclass of asphalt lake

major / open / confirmed; issue key: asphalt-lake-terrestrial-biome-context-parent.

Remove the source-derived context contribution while preserving lake.

### F2: Basin has broader scope than asphalt lake

minor / open / confirmed; issue key: asphalt-lake-basin-synonym-scope.

Restore the explicit upstream broad scope for this exact ENVO annotation.

### F3: Causal mechanism selection remains incomplete

minor / open / confirmed; issue key: asphalt-lake-causal-evidence-gap.

The record is graphless; exact sample placement and experimental support remain under assessment. Do not manufacture an edge to satisfy coverage.

## Recommended Actions And Acceptance Checks

### R1

Apply the exact parent and synonym corrections after preceding-batch acceptance.

- Wait for terminal acceptance of the preceding fixed53 quality run; refresh source pins and finding heads.
- Append only the reviewed parent-exclusion and synonym-correction rows. Record two actual native EDIT histories and no graph event.
- Force and inspect the complete canary, regenerate corpus and site, inspect complete diffs and pass reproduction, correspondence and fresh full QC.
- Resolve only F1-F2 after accepted application and native saved follow-up. Retain F3 open unless separately reviewed causal evidence supports an overlay.

### R2

Resolve exact habitat provenance and inspect the newer primary enzyme experiments.

- Distinguish lake bitumen, adjoining contaminated soil, laboratory enrichment and purified enzyme systems.
- Inspect original experimental comparators and endpoint identity; preserve measured versus inferred pathway steps.
- Retain the graph gap if no suitably scoped mechanism is established.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/asphalt_lake.yaml; Whole current record | supports | EXACT/REVIEWED asphalt lake with three ORGANISM assertions, two parents and three synonyms. Canonical definition, including its upstream spelling, remains unchanged. |
| E2 | .temp/soil-causal-20261210/asphalt-lake-himmelberg2018-private/exact-context.json; Decision 314; PATHS 499; GOLD path 722; BioSample 893; triads 800-802; study 2289; ontology stanzas and subclass row 4795 | supports | Only lake is the frozen ontology superclass. Terrestrial biome comes from GOLD context. Two BioSamples and MIxS counts are separate from three ORGANISM assertions. Native-tree search included hidden and ignored files; two matches are unrelated review context, not target assessments. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Pinned ENVO release 2026-10-23, complete ENVO:00000165 stanza | supports | The original explicitly types basin as BROAD and tar pit as EXACT. Its only listed is-a parent is lake. The source was previously registered successfully; its exact original hash is reused. |
| E4 | .temp/soil-causal-20261210/asphalt-lake-inputs-v2-projection-proof.json; Two append-only input rows and full private projection | supports | Only parent_habitats, synonyms and their generated history change. All other concepts are unchanged; the complete projected record and diff were read. |
| E5 | .temp/soil-causal-20261210/asphalt-lake-source-assessment-20261213.json; Bounded primary-source scope and outstanding literature leads | supports | The current graph gap is confirmed, but a suitable mechanism has not yet been selected. Sampling boundaries, control interpretation and newer enzyme work need resolution. This is not a claim that evidence does not exist. |
| E6 | .temp/soil-causal-20261210/asphalt-lake-inputs-projection-reading.json; Current and projected content reading | supports | No maintained edit, actual event, native session history or canonical save has occurred. The proposal corrects two inputs and preserves the graph gap. |

## Limits And Additional Notes

- Same-agent partial scientific review, not independent review or whole-habitat mechanism completion.
- The frozen counts are retained. Current public-export selection is still running and its output has not been read; no sample-level reconciliation is asserted.
- The 2018 original was validated and selected pages and figures inspected. Other figure pixels and supplementary data remain uninspected; newer primary enzyme articles are discovery leads only.
- The new PDF registration is running, so neither durable import nor publication is claimed. User-designated local-only originals remain local.
- The inspected ontology release is pinned by bytes; the actual source URL is mutable. No upstream ontology update or raw-inventory change is made.
- No graph, taxon instance, protein, sequence, parameter range or status promotion is selected. Actual application, history and fresh full acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T211144Z-asphalt-lake-hierarchy-synonym-gap
kind: record
repository: CultureBotAI/HabitatMech
title: 'Asphalt lake: superclass and synonym corrections, with mechanism evidence
  under assessment'
started_at: '2026-12-13T21:00:00Z'
finished_at: '2026-12-13T21:11:44.450238Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent inspection of complete record, native projection,
    exact frozen source rows, original typed ontology stanza and bounded primary-source
    evidence. Not independent peer review.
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
  - path: data/habitats/aquatic/lake.yaml
    sha256: ddfbfac6dfa3a095acc264d57d7bd05ef35aaac308b4ffa326385685a78fca27
    role: context
  - path: data/habitats/terrestrial/asphalt_lake.yaml
    sha256: 78b50a30fedca8419ae890553019b0f0532eecee6c13858d5dd5f6d77defbf16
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
- target_id: ENVO:00000165
  path: data/habitats/terrestrial/asphalt_lake.yaml
  label: asphalt lake
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt_lake.yaml
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Typed synonym correction
summary: The record incorrectly treats terrestrial biome as a lake superclass and
  basin as an exact synonym. A validated private projection removes the GOLD context
  contribution and restores the upstream broad synonym scope. The record remains graphless
  while experimental provenance and newer enzyme studies are assessed.
scope:
  description: One asphalt-lake owner and two exact source-derived errors; bounded
    mechanism screening.
  selection: ENVO:00000165 in the expanded graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000165
  exclusions:
  - target: Asphalt material, tar and adjacent contaminated soils
    reason: Distinct habitat identities; their mechanisms are not automatically transferred
      to the lake.
checks:
- check_id: C1
  name: inputs-v2-current-strict
  command: just validate-strict data/habitats/terrestrial/asphalt_lake.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000165
  summary: Actual strict validation; log SHA256 acf2b657e0ccec27e55a28b3f52dc4b9d4625126fa1505586feb6871edd18dde.
- check_id: C2
  name: inputs-v2-projection-strict
  command: just validate-strict .temp/soil-causal-20261210/asphalt-lake-himmelberg2018-private/inputs-v2-projection-asphalt_lake.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000165
  summary: Actual strict validation; log SHA256 7433331a1ef5cf243a3cb155803f18ea2ce02b463a80a395e2426e21672340fc.
- check_id: C3
  name: Whole-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/project_asphalt_lake_inputs_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000165
  summary: Only this complete concept changes; 3217 other complete concepts are unchanged.
    No graph is added.
- check_id: C4
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000165
  summary: Private proposal only. The running QC covers the preceding committed batch;
    fresh applied acceptance is required.
- check_id: C5
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000165
  summary: Private proposal only. The running QC covers the preceding committed batch;
    fresh applied acceptance is required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/asphalt_lake.yaml
  locator: Whole current record
  summary: EXACT/REVIEWED asphalt lake with three ORGANISM assertions, two parents
    and three synonyms. Canonical definition, including its upstream spelling, remains
    unchanged.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: 78b50a30fedca8419ae890553019b0f0532eecee6c13858d5dd5f6d77defbf16
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-lake-himmelberg2018-private/exact-context.json
  locator: Decision 314; PATHS 499; GOLD path 722; BioSample 893; triads 800-802;
    study 2289; ontology stanzas and subclass row 4795
  summary: Only lake is the frozen ontology superclass. Terrestrial biome comes from
    GOLD context. Two BioSamples and MIxS counts are separate from three ORGANISM
    assertions. Native-tree search included hidden and ignored files; two matches
    are unrelated review context, not target assessments.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: dc0bc96fd43be639a61d63462a95f2e533b2d76e9db47b9704fbb536e45073a1
- evidence_id: E3
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Pinned ENVO release 2026-10-23, complete ENVO:00000165 stanza
  summary: The original explicitly types basin as BROAD and tar pit as EXACT. Its
    only listed is-a parent is lake. The source was previously registered successfully;
    its exact original hash is reused.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/asphalt-lake-inputs-v2-projection-proof.json
  locator: Two append-only input rows and full private projection
  summary: Only parent_habitats, synonyms and their generated history change. All
    other concepts are unchanged; the complete projected record and diff were read.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: 8f43a83fb999ab257ccd9e45f11e40bd249f0918e6c010214edd0f4a4ae3e05c
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-lake-source-assessment-20261213.json
  locator: Bounded primary-source scope and outstanding literature leads
  summary: The current graph gap is confirmed, but a suitable mechanism has not yet
    been selected. Sampling boundaries, control interpretation and newer enzyme work
    need resolution. This is not a claim that evidence does not exist.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: 3b86bf10fde5c8d472065b8511611dd52429a8eebc30a92d39f01f5703f47d00
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/asphalt-lake-inputs-projection-reading.json
  locator: Current and projected content reading
  summary: No maintained edit, actual event, native session history or canonical save
    has occurred. The proposal corrects two inputs and preserves the graph gap.
  accessed_at: '2026-12-13T21:11:44.450238Z'
  support: supports
  snapshot_sha256: b7c6eaadaba61fe4127f9508ccf0eb5b6f2e2b93e6e760b478d5c29840ee5c7a
assessments:
- assessment_id: A1
  area: identity
  topic: Asphalt lake versus material and biome
  outcome: supported
  target_ids:
  - ENVO:00000165
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Preserve the lake identity and its canonical lake superclass. A terrestrial
    context does not make a lake a biome.
- assessment_id: A2
  area: grounding
  topic: False context superclass
  outcome: concern
  target_ids:
  - ENVO:00000165
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Exclude only the exact GOLD terrestrial-biome contribution; retain independent
    ontology identity and lake superclass.
- assessment_id: A3
  area: identity
  topic: Typed synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000165
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Restore basin to BROAD_SYNONYM while retaining tar pit and Asphalt lakes
    as their existing exact annotations.
- assessment_id: A4
  area: provenance
  topic: Counts and lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000165
  evidence_ids:
  - E1
  - E2
  - E4
  summary: Preserve three ORGANISM assertions, source path, category, label, definition
    and EXACT/REVIEWED status. Do not sum the distinct counts or replace identity
    from a MIxS role.
- assessment_id: A5
  area: graph
  topic: Unresolved experimental boundary
  outcome: unknown
  target_ids:
  - ENVO:00000165
  evidence_ids:
  - E5
  summary: No graph selected in this proposal. A culture reported from the Pitch Lake
    area is not automatically evidence for a lake-material or whole-community response.
findings:
- finding_id: F1
  issue_key: asphalt-lake-terrestrial-biome-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Terrestrial biome is not a superclass of asphalt lake
  description: Remove the source-derived context contribution while preserving lake.
  target_ids:
  - ENVO:00000165
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: False is-a is major; a scoped synonym annotation and optional
    graph gap are minor. Confirmed gap does not assert global evidence absence.
- finding_id: F2
  issue_key: asphalt-lake-basin-synonym-scope
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Basin has broader scope than asphalt lake
  description: Restore the explicit upstream broad scope for this exact ENVO annotation.
  target_ids:
  - ENVO:00000165
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Typed synonym correction
  rule_id: docs/CURATION.md
  normalization_reason: False is-a is major; a scoped synonym annotation and optional
    graph gap are minor. Confirmed gap does not assert global evidence absence.
- finding_id: F3
  issue_key: asphalt-lake-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Causal mechanism selection remains incomplete
  description: The record is graphless; exact sample placement and experimental support
    remain under assessment. Do not manufacture an edge to satisfy coverage.
  target_ids:
  - ENVO:00000165
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt_lake.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: False is-a is major; a scoped synonym annotation and optional
    graph gap are minor. Confirmed gap does not assert global evidence absence.
actions:
- action_id: R1
  description: Apply the exact parent and synonym corrections after preceding-batch
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000165
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Typed synonym correction
  generator: Native parent exclusions, annotation corrections and validated seeder
  acceptance_checks:
  - Wait for terminal acceptance of the preceding fixed53 quality run; refresh source
    pins and finding heads.
  - Append only the reviewed parent-exclusion and synonym-correction rows. Record
    two actual native EDIT histories and no graph event.
  - Force and inspect the complete canary, regenerate corpus and site, inspect complete
    diffs and pass reproduction, correspondence and fresh full QC.
  - Resolve only F1-F2 after accepted application and native saved follow-up. Retain
    F3 open unless separately reviewed causal evidence supports an overlay.
- action_id: R2
  description: Resolve exact habitat provenance and inspect the newer primary enzyme
    experiments.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000165
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/asphalt_lake.yaml
    role: Maintained target input
  acceptance_checks:
  - Distinguish lake bitumen, adjoining contaminated soil, laboratory enrichment and
    purified enzyme systems.
  - Inspect original experimental comparators and endpoint identity; preserve measured
    versus inferred pathway steps.
  - Retain the graph gap if no suitably scoped mechanism is established.
limitations:
- Same-agent partial scientific review, not independent review or whole-habitat mechanism
  completion.
- The frozen counts are retained. Current public-export selection is still running
  and its output has not been read; no sample-level reconciliation is asserted.
- The 2018 original was validated and selected pages and figures inspected. Other
  figure pixels and supplementary data remain uninspected; newer primary enzyme articles
  are discovery leads only.
- The new PDF registration is running, so neither durable import nor publication is
  claimed. User-designated local-only originals remain local.
- The inspected ontology release is pinned by bytes; the actual source URL is mutable.
  No upstream ontology update or raw-inventory change is made.
- No graph, taxon instance, protein, sequence, parameter range or status promotion
  is selected. Actual application, history and fresh full acceptance remain required.
links:
- .temp/soil-causal-20261210/asphalt-lake-inputs-v2-projection-proof.json
- .temp/soil-causal-20261210/asphalt-lake-inputs-projection-reading.json
- .temp/soil-causal-20261210/asphalt-lake-source-assessment-20261213.json
```
