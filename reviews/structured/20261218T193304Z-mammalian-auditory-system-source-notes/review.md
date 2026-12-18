# Check the mammalian auditory-system citations against the sampled ear compartments

- Review: 20261218T193304Z-mammalian-auditory-system-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T19:32:48.110969Z
- Finished UTC: 2026-12-18T19:33:04.235954Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The source notes cite a paper on a bacterial protein. Leonard and colleagues examined the external ear canals and middle-ear tympanic bullae of six beagles. This provides a direct anatomical example for the broader mammalian auditory-system definition.

## Scope And Provenance

Bibliographic identity and anatomical sampling covered by the two authority notes.

Selection: All decision and term-definition notes for the GOLD concept.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.81aa9dc62f | data/habitats/host_associated/auditory_hearing_system.yaml | generated | mammalian auditory system environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict native validation | passed | True | habitatmech:GOLD.81aa9dc62f | The source record passed strict validation. |
| Identifier correspondence and specimen provenance | passed | True | habitatmech:GOLD.81aa9dc62f | The original and replacement identifiers, specimen denominator and two sampled compartments were checked. |

## Scientific And Domain Assessments

### Source-note bibliography and specimen anatomy

evidence: concern. Targets: habitatmech:GOLD.81aa9dc62f.

The source notes cite a paper on a bacterial protein. Leonard and colleagues examined the external ear canals and middle-ear tympanic bullae of six beagles. This provides a direct anatomical example for the broader mammalian auditory-system definition.

## Findings

### F1: Both mammalian auditory system notes cite a paper on a different material

minor / open / confirmed; issue key: mammalian-auditory-system-specimen-citation.

The source notes cite a paper on a bacterial protein. Leonard and colleagues examined the external ear canals and middle-ear tympanic bullae of six beagles. This provides a direct anatomical example for the broader mammalian auditory-system definition.

## Recommended Actions And Acceptance Checks

### ACT1

Correct both source notes with the bibliographic record and sites directly sampled in the anatomy study.

- Restrict authority edits to both note cells.
- Confirm the number of ears and dogs, and the two anatomical sites identified in the primary study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.81aa9dc62f notes column. | supports | The same historical PMID appears in both authority notes. |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.81aa9dc62f notes column. | supports | The same historical PMID appears in both authority notes. |
| E3 | PMID:28529509; PubMed record and DOI. | supports | The legacy identifier resolves to a bacterial protein study with no mammalian ear specimens. |
| E4 | DOI:10.3390/vetsci10030216; Crossref publication metadata. | supports | This identifier resolves to the study comparing the middle ear and external ear canal in healthy dogs. |
| E5 | PMID:36977255; Leonard et al., Figure 2 and adjacent text. | supports | The external ear canal and tympanic bulla were sampled in 12 ears from six healthy beagles. These are study specimens. The frozen GOLD auditory-system parent reports zero direct specimens. |

## Limits And Additional Notes

- The direct study supports the external ear canal and middle-ear bulla. The definition also names the tympanic membrane and inner ear. These latter structures were outside the study comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T193304Z-mammalian-auditory-system-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Check the mammalian auditory-system citations against the sampled ear compartments
started_at: '2026-12-18T19:32:48.110969Z'
finished_at: '2026-12-18T19:33:04.235954Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I resolved the inherited PMID, checked the replacement publication
    and inspected the anatomical sites and study counts in its original figure captions.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/auditory_hearing_system.yaml
    sha256: 0353031089f5a81f97410c862a754f92d4445a63b33e674598c7958c3d68b21b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.81aa9dc62f
  kind: generated
  path: data/habitats/host_associated/auditory_hearing_system.yaml
  label: mammalian auditory system environment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the mammalian auditory environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the mammalian auditory environment
scope:
  description: Bibliographic identity and anatomical sampling covered by the two authority
    notes.
  selection: All decision and term-definition notes for the GOLD concept.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.81aa9dc62f
summary: The source notes cite a paper on a bacterial protein. Leonard and colleagues
  examined the external ear canals and middle-ear tympanic bullae of six beagles.
  This provides a direct anatomical example for the broader mammalian auditory-system
  definition.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.81aa9dc62f notes column.
  summary: The same historical PMID appears in both authority notes.
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
  support: supports
  accessed_at: '2026-12-18T19:33:04.235954Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.81aa9dc62f notes column.
  summary: The same historical PMID appears in both authority notes.
  snapshot_sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
  support: supports
  accessed_at: '2026-12-18T19:33:04.235954Z'
- evidence_id: E3
  kind: database
  reference: PMID:28529509
  locator: PubMed record and DOI.
  summary: The legacy identifier resolves to a bacterial protein study with no mammalian
    ear specimens.
  snapshot_sha256: 85ad16bc45639488e27dfb6d070f1682132b4bb4f2294b4d5bbc4236214c1093
  support: supports
  accessed_at: '2026-12-18T19:33:04.235954Z'
- evidence_id: E4
  kind: database
  reference: DOI:10.3390/vetsci10030216
  locator: Crossref publication metadata.
  summary: This identifier resolves to the study comparing the middle ear and external
    ear canal in healthy dogs.
  snapshot_sha256: a10dabfdc08cfbe64619ccfa7a14412171c4b3574ae7691acc5e84730f547473
  support: supports
  accessed_at: '2026-12-18T19:33:04.235954Z'
- evidence_id: E5
  kind: primary_source
  reference: PMID:36977255
  locator: Leonard et al., Figure 2 and adjacent text.
  summary: The external ear canal and tympanic bulla were sampled in 12 ears from
    six healthy beagles. These are study specimens. The frozen GOLD auditory-system
    parent reports zero direct specimens.
  snapshot_sha256: e0e8930547a68dfa332821cb5ef1c605a0f5dac380d380e9b2000d6b525e246a
  support: supports
  accessed_at: '2026-12-18T19:33:04.235954Z'
checks:
- check_id: C1
  name: Strict native validation
  command: just validate-strict data/habitats/host_associated/auditory_hearing_system.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/mammalian-auditory-system-source-notes/public-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81aa9dc62f
  summary: The source record passed strict validation.
- check_id: C2
  name: Identifier correspondence and specimen provenance
  command: python check-original.py and python assess.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81aa9dc62f
  summary: The original and replacement identifiers, specimen denominator and two
    sampled compartments were checked.
assessments:
- assessment_id: A1
  area: evidence
  topic: Source-note bibliography and specimen anatomy
  outcome: concern
  summary: The source notes cite a paper on a bacterial protein. Leonard and colleagues
    examined the external ear canals and middle-ear tympanic bullae of six beagles.
    This provides a direct anatomical example for the broader mammalian auditory-system
    definition.
  target_ids:
  - habitatmech:GOLD.81aa9dc62f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mammalian-auditory-system-specimen-citation
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Both mammalian auditory system notes cite a paper on a different material
  description: The source notes cite a paper on a bacterial protein. Leonard and colleagues
    examined the external ear canals and middle-ear tympanic bullae of six beagles.
    This provides a direct anatomical example for the broader mammalian auditory-system
    definition.
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.81aa9dc62f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the mammalian auditory environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the mammalian auditory environment
actions:
- action_id: ACT1
  description: Correct both source notes with the bibliographic record and sites directly
    sampled in the anatomy study.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict authority edits to both note cells.
  - Confirm the number of ears and dogs, and the two anatomical sites identified in
    the primary study.
  target_ids:
  - habitatmech:GOLD.81aa9dc62f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the mammalian auditory environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the mammalian auditory environment
limitations:
- The direct study supports the external ear canal and middle-ear bulla. The definition
  also names the tympanic membrane and inner ear. These latter structures were outside
  the study comparison.
```
