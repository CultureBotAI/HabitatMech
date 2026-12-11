# Soil pollution: current identity and graph applicability

- Review: 20261211T125650Z-soil-pollution-soil-evidence-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:56:50Z
- Finished UTC: 2026-12-11T12:56:50Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The unchanged NOT_APPLICABLE disposition is supported: soil pollution denotes a process. Exclude this source concept from habitat graph enrichment while retaining its 161 TAXON assertions and 25 upstream display associations.

## Scope And Provenance

Whole current record, retained source semantics and bounded graph-evidence/applicability assessment.

Selection: One remaining frozen soil-priority inventory member outside the thirty-record graph application.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:MADIN.ece0235b87 | data/habitats/other/soil_pollution.yaml | generated | soil pollution |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current target strict schema | passed | True | habitatmech:MADIN.ece0235b87 | Fresh terminal success on the captured current target; log SHA256 ebc37a159e4278dc68b957637f5823a1bbc077992ca0f1bb4847dc7af453c113 |
| Committed baseline full quality gate | unavailable | True | habitatmech:MADIN.ece0235b87 | Running at the captured commit; no terminal result observed. No replacement run launched. |

## Scientific And Domain Assessments

### Process versus habitat material

identity: supported. Targets: habitatmech:MADIN.ece0235b87.

Retain NOT_APPLICABLE and the process xref. The concept is outside habitat causal-graph applicability.

### Madin assertion unit and displayed associations

provenance: supported. Targets: habitatmech:MADIN.ece0235b87.

Preserve 161 TAXON assertions and 25 native display associations. No field population, activity or causal mechanism follows.

### Graph omission for a non-habitat

graph: not_applicable. Targets: habitatmech:MADIN.ece0235b87.

A habitat causal graph is not required for this process concept. No input mutation or curation event is warranted.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/soil_pollution.yaml; Whole current generated record and exact native source rows | supports | The retained source concept is NOT_APPLICABLE/REVIEWED and links the process term as an xref. It has no habitat identity grounding, parent list, definition, environmental parameters or causal graph. |
| E2 | http://purl.obolibrary.org/obo/ENVO_02500038; Pinned ENVO:02500038 definition/subclass and exact current decision identifier habitatmech:MADIN.ece0235b87 | supports | The pinned term denotes the pollution process that releases contaminants into soil. The unchanged ITEM NOT_APPLICABLE decision preserves it as a process xref rather than substituting polluted soil material. |
| E3 | data/raw/madin_habitats.tsv; Madin habitat logical row 30 and all 25 associated display-taxon rows | supports | The source retains 161 TAXON assertions and 25 displayed taxon associations. Exact displayed IDs and labels match their native rows, each with candidate_pool 161. These associations neither establish a habitat identity nor a causal pollution mechanism. |
| E4 | scripts/validate_strict.py; Observed strict validation of the one current record | supports | Native strict validation scanned one record with zero errors. This checks schema representation, not ecological truth. |

## Limits And Additional Notes

- Reassessed on the current reconciled baseline; the entire generated target and every captured raw-source input are byte-identical to the earlier inspected assessment.
- This bounded applicability review does not claim live taxonomy verification, pollutant-specific mechanisms, or scientific completion of the corpus.
- No habitat input mutation, causal graph or curation event is warranted. No absence-of-literature inference is made.
- The committed full quality gate is still running at this assessment. Structural validation cannot resolve the stated scientific evidence gaps.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T125650Z-soil-pollution-soil-evidence-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Soil pollution: current identity and graph applicability'
started_at: '2026-12-11T12:56:50Z'
finished_at: '2026-12-11T12:56:50Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: 'The unchanged NOT_APPLICABLE disposition is supported: soil pollution denotes
  a process. Exclude this source concept from habitat graph enrichment while retaining
  its 161 TAXON assertions and 25 upstream display associations.'
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/other/soil_pollution.yaml
    sha256: 6225acdf80784cb35602c8aa86639451317c7a8cd1fee4396566d9dc62f2d5f7
    role: target
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:MADIN.ece0235b87
  path: data/habitats/other/soil_pollution.yaml
  label: soil pollution
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Exact source or native input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Exact source or native input
scope:
  description: Whole current record, retained source semantics and bounded graph-evidence/applicability
    assessment.
  selection: One remaining frozen soil-priority inventory member outside the thirty-record
    graph application.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:MADIN.ece0235b87
  exclusions:
  - target: Live taxonomy reannotation and pollutant-specific mechanisms
    reason: The source associations are retained as upstream evidence; this record
      is not a habitat mechanism owner.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/soil_pollution.yaml
  locator: Whole current generated record and exact native source rows
  summary: The retained source concept is NOT_APPLICABLE/REVIEWED and links the process
    term as an xref. It has no habitat identity grounding, parent list, definition,
    environmental parameters or causal graph.
  accessed_at: '2026-12-11T12:56:50Z'
  support: supports
  snapshot_sha256: 6225acdf80784cb35602c8aa86639451317c7a8cd1fee4396566d9dc62f2d5f7
- evidence_id: E2
  kind: authority
  reference: http://purl.obolibrary.org/obo/ENVO_02500038
  locator: Pinned ENVO:02500038 definition/subclass and exact current decision identifier
    habitatmech:MADIN.ece0235b87
  summary: The pinned term denotes the pollution process that releases contaminants
    into soil. The unchanged ITEM NOT_APPLICABLE decision preserves it as a process
    xref rather than substituting polluted soil material.
  accessed_at: '2026-12-11T09:55:35Z'
  support: supports
  snapshot_sha256: ba01b9eceba00427acb506188eae7c6ccd7dea458aa81505d861b738019a89d6
- evidence_id: E3
  kind: record_content
  reference: data/raw/madin_habitats.tsv
  locator: Madin habitat logical row 30 and all 25 associated display-taxon rows
  summary: The source retains 161 TAXON assertions and 25 displayed taxon associations.
    Exact displayed IDs and labels match their native rows, each with candidate_pool
    161. These associations neither establish a habitat identity nor a causal pollution
    mechanism.
  accessed_at: '2026-12-11T09:55:35Z'
  support: supports
  snapshot_sha256: ba01b9eceba00427acb506188eae7c6ccd7dea458aa81505d861b738019a89d6
- evidence_id: E4
  kind: validation
  reference: scripts/validate_strict.py
  locator: Observed strict validation of the one current record
  summary: Native strict validation scanned one record with zero errors. This checks
    schema representation, not ecological truth.
  accessed_at: '2026-12-11T12:56:50Z'
  support: supports
  snapshot_sha256: ebc37a159e4278dc68b957637f5823a1bbc077992ca0f1bb4847dc7af453c113
findings: []
checks:
- check_id: C1
  name: Current target strict schema
  command: just validate-strict data/habitats/other/soil_pollution.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:MADIN.ece0235b87
  summary: Fresh terminal success on the captured current target; log SHA256 ebc37a159e4278dc68b957637f5823a1bbc077992ca0f1bb4847dc7af453c113
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:MADIN.ece0235b87
  summary: Running at the captured commit; no terminal result observed. No replacement
    run launched.
assessments:
- assessment_id: A1
  area: identity
  topic: Process versus habitat material
  outcome: supported
  target_ids:
  - habitatmech:MADIN.ece0235b87
  evidence_ids:
  - E1
  - E2
  summary: Retain NOT_APPLICABLE and the process xref. The concept is outside habitat
    causal-graph applicability.
- assessment_id: A2
  area: provenance
  topic: Madin assertion unit and displayed associations
  outcome: supported
  target_ids:
  - habitatmech:MADIN.ece0235b87
  evidence_ids:
  - E1
  - E3
  summary: Preserve 161 TAXON assertions and 25 native display associations. No field
    population, activity or causal mechanism follows.
- assessment_id: A3
  area: graph
  topic: Graph omission for a non-habitat
  outcome: not_applicable
  target_ids:
  - habitatmech:MADIN.ece0235b87
  evidence_ids:
  - E1
  - E2
  summary: A habitat causal graph is not required for this process concept. No input
    mutation or curation event is warranted.
actions: []
limitations:
- Reassessed on the current reconciled baseline; the entire generated target and every
  captured raw-source input are byte-identical to the earlier inspected assessment.
- This bounded applicability review does not claim live taxonomy verification, pollutant-specific
  mechanisms, or scientific completion of the corpus.
- No habitat input mutation, causal graph or curation event is warranted. No absence-of-literature
  inference is made.
- The committed full quality gate is still running at this assessment. Structural
  validation cannot resolve the stated scientific evidence gaps.
links:
- http://purl.obolibrary.org/obo/ENVO_02500038
```
