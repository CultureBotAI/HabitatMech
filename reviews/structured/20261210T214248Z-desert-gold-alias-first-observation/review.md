# Desert sand: first native observation of the GOLD alias defect

- Review: 20261210T214248Z-desert-gold-alias-first-observation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T21:42:48Z
- Finished UTC: 2026-12-10T21:42:48Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The prospective merge exposed an exact-synonym defect that was corrected locally before this native finding capture. The existing desert audit predates that observation. Persist this first observation so the applied follow-up can reference an actual predecessor finding rather than invent one.

## Scope And Provenance

Whole sand survivor with focused assessment of the exact GOLD source-label scope and preserved attestations.

Selection: Additional finding discovered after the preceding three-record desert audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7ed9953619813d4c80f558207b3b3aa25640e17e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005800 | data/habitats/terrestrial/desert_sand.yaml | generated | desert sand |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Source alias regression | passed | True | ENVO:00005800 | 29 annotation tests passed after the original red regression; later affected suite passed126 tests. |
| Complete publication QC | unavailable | True | ENVO:00005800 | Existing retained-base publication prerequisite remains blocked. |

## Scientific And Domain Assessments

### Full path versus bare source label

nomenclature: supported. Targets: ENVO:00005800.

The full path identifies desert sand; its bare Desert leaf is landform context. A guarded related-synonym correction preserves exact material grounding and source provenance. Current implementation has that correction; this first finding capture leaves formal closure for its successor observation.

## Findings

### F1: Bare GOLD Desert label was promoted to an exact sand alias

major / open / confirmed; issue key: desert-sand-bare-gold-desert-exact-alias.

The prospective native merge exposed the exact alias and the ontology-only correction-loader restriction. Code and scoped input have since been corrected; this first native observation records the original defect before formal disposition in a follow-up.

## Recommended Actions And Acceptance Checks

### A1

Record the applied closure in the desert scientific follow-up, referencing this actual first native finding.

- Verify the current related synonym, guarded source mapping and preserved counts.
- Retain issue2418 open and publication limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://github.com/CultureBotAI/HabitatMech/issues/2418; Original prospective native ingest diagnostic and meaningful regression | supports | Full-path GOLD grounding generated bare Desert as EXACT_SYNONYM of desert sand. The original annotation loader rejected GOLD-source corrections. The diagnostic and red regression preceded the correction. |
| E2 | data/habitats/terrestrial/desert_sand.yaml; Whole actual survivor, guarded annotation row and successful regression | supports | The current implementation already makes the pinned GOLD alias RELATED_SYNONYM while preserving the exact path mapping, 86 GOLD ORGANISM and 50 PREGO TAXON assertions. This is the first native capture of the finding; the applied follow-up will record its formal disposition. |

## Limits And Additional Notes

- This is a retrospective first native finding capture; it is not a claim that the current survivor still has the exact-synonym defect.
- The prior desert audit has only two earlier findings and is immutable. Native closed dispositions require an actual predecessor finding.
- Same-agent review; full publication QC and independent source-observation validation remain incomplete.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T214248Z-desert-gold-alias-first-observation
kind: record
repository: CultureBotAI/HabitatMech
title: 'Desert sand: first native observation of the GOLD alias defect'
started_at: '2026-12-10T21:42:48Z'
finished_at: '2026-12-10T21:42:48Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source and regression assessment, not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The prospective merge exposed an exact-synonym defect that was corrected
  locally before this native finding capture. The existing desert audit predates that
  observation. Persist this first observation so the applied follow-up can reference
  an actual predecessor finding rather than invent one.
source:
  git_revision: 7ed9953619813d4c80f558207b3b3aa25640e17e
  state: working_tree
  inputs:
  - path: curation/decisions.tsv
    sha256: a31c41a7a9eae4fa52ed187aba3f2d2e65fb0f6f42be7ef473aebf45a01eb076
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 08eb8f73da4d186eff5717d9e710f15ca6d4249921d25c523f7624a8470c3ed3
    role: context
  - path: data/habitats/terrestrial/desert_sand.yaml
    sha256: 28820c9e65e3c3189f5f12ce961b503ad9ef7ef0befb81f3d3658d95bf83b4a6
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
  - path: tests/test_record_annotation_corrections.py
    sha256: be7fb7aee4139693edb8982c740e336964e3f39556a98b4edaa7664ca063c9b6
    role: context
targets:
- target_id: ENVO:00005800
  path: data/habitats/terrestrial/desert_sand.yaml
  label: desert sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: tests/test_record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Inspected source, guarded annotation or generator input
scope:
  description: Whole sand survivor with focused assessment of the exact GOLD source-label
    scope and preserved attestations.
  selection: Additional finding discovered after the preceding three-record desert
    audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005800
checks:
- check_id: C1
  name: Source alias regression
  command: uv run pytest -q tests/test_record_annotation_corrections.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005800
  summary: 29 annotation tests passed after the original red regression; later affected
    suite passed126 tests.
- check_id: C2
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005800
  summary: Existing retained-base publication prerequisite remains blocked.
evidence:
- evidence_id: E1
  kind: validation
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2418
  locator: Original prospective native ingest diagnostic and meaningful regression
  summary: Full-path GOLD grounding generated bare Desert as EXACT_SYNONYM of desert
    sand. The original annotation loader rejected GOLD-source corrections. The diagnostic
    and red regression preceded the correction.
  accessed_at: '2026-12-10T21:42:48Z'
  support: supports
  snapshot_sha256: f265307e320bb747e4e6e736877fb20734c7e082d61a6046dd14ce1f940e3c16
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/desert_sand.yaml
  locator: Whole actual survivor, guarded annotation row and successful regression
  summary: The current implementation already makes the pinned GOLD alias RELATED_SYNONYM
    while preserving the exact path mapping, 86 GOLD ORGANISM and 50 PREGO TAXON assertions.
    This is the first native capture of the finding; the applied follow-up will record
    its formal disposition.
  accessed_at: '2026-12-10T21:42:48Z'
  support: supports
assessments:
- assessment_id: A1
  area: nomenclature
  topic: Full path versus bare source label
  outcome: supported
  target_ids:
  - ENVO:00005800
  evidence_ids:
  - E1
  - E2
  summary: The full path identifies desert sand; its bare Desert leaf is landform
    context. A guarded related-synonym correction preserves exact material grounding
    and source provenance. Current implementation has that correction; this first
    finding capture leaves formal closure for its successor observation.
findings:
- finding_id: F1
  issue_key: desert-sand-bare-gold-desert-exact-alias
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: Bare GOLD Desert label was promoted to an exact sand alias
  description: The prospective native merge exposed the exact alias and the ontology-only
    correction-loader restriction. Code and scoped input have since been corrected;
    this first native observation records the original defect before formal disposition
    in a follow-up.
  target_ids:
  - ENVO:00005800
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: tests/test_record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  rule_id: 'docs/CURATION.md: exact identity and imported annotation scope'
  native_severity: major
  normalization_reason: A correct full source path does not make its bare landform
    leaf an exact material synonym.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2418
actions:
- action_id: A1
  description: Record the applied closure in the desert scientific follow-up, referencing
    this actual first native finding.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005800
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  - repository: CultureBotAI/HabitatMech
    path: tests/test_record_annotation_corrections.py
    role: Inspected source, guarded annotation or generator input
  acceptance_checks:
  - Verify the current related synonym, guarded source mapping and preserved counts.
  - Retain issue2418 open and publication limitations.
limitations:
- This is a retrospective first native finding capture; it is not a claim that the
  current survivor still has the exact-synonym defect.
- The prior desert audit has only two earlier findings and is immutable. Native closed
  dispositions require an actual predecessor finding.
- Same-agent review; full publication QC and independent source-observation validation
  remain incomplete.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2418
```
