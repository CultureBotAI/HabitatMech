# Check the cryptophyte source citations against a directly observed algal surface

- Review: 20261218T230651Z-cryptomonas-surface-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T23:06:33.667451Z
- Finished UTC: 2026-12-18T23:06:51.921502Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two historical references identify a human neurology paper and work on a fungal structure in leaves. Klaveness directly observed bacteria associated with the surface of Cryptomonas. The algal examples are independent of the frozen GOLD path.

## Scope And Provenance

Bibliographic identity and the algal host material described in the primary literature.

Selection: All decision and term-definition notes for the GOLD concept.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e943a08596 | data/habitats/host_associated/cryptomonads_cryptophytes.yaml | generated | cryptophyte-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict native validation | passed | True | habitatmech:GOLD.e943a08596 | The source record passed strict validation. |
| Identifier correspondence and specimen provenance | passed | True | habitatmech:GOLD.e943a08596 | Both original citation identities and the study observation at the algal cell surface were verified. |

## Scientific And Domain Assessments

### Source-note bibliography and archived host material

evidence: concern. Targets: habitatmech:GOLD.e943a08596.

The two historical references identify a human neurology paper and work on a fungal structure in leaves. Klaveness directly observed bacteria associated with the surface of Cryptomonas. The algal examples are independent of the frozen GOLD path.

## Findings

### F1: Both cryptophyte source notes cite studies of other materials

minor / open / confirmed; issue key: cryptomonas-surface-specimen-citation.

The two historical references identify a human neurology paper and work on a fungal structure in leaves. Klaveness directly observed bacteria associated with the surface of Cryptomonas. The algal examples are independent of the frozen GOLD path.

## Recommended Actions And Acceptance Checks

### ACT1

Replace both citation pairs with the original cryptophyte surface observation.

- Restrict authority edits to both note cells.
- Distinguish the published example from the three frozen GOLD nodes with no direct specimen.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.e943a08596 notes column. | supports | Both authority notes contain the same historical PMID and DOI. |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.e943a08596 notes column. | supports | Both authority notes contain the same historical PMID and DOI. |
| E3 | PMID:27190024; Europe PMC record and publication DOI. | supports | The claimed PMID identifies a human study of cortico-pallidal connectivity and dystonia. |
| E4 | DOI:10.1111/nph.14002; Europe PMC record and corresponding PMID. | supports | The claimed DOI identifies a paper on fungal structures and outward penetration of the leaf cuticle. |
| E5 | DOI:10.1111/j.1756-1051.1982.tb01179.x; Klaveness, Nordic Journal of Botany 2, pp. 183–188, original observations reported in the publisher abstract. | supports | Klaveness observed Caulobacter cells attached in the transverse surface groove of Cryptomonas. The author identifies naturally observed algal cells and laboratory observations. The frozen GOLD path carries no organism count or identified sample. |

## Limits And Additional Notes

- The archived classification and the independent natural observations establish different levels of evidence. Neither the frozen nodes nor the later workbook identifies a specimen or field site for this path.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T230651Z-cryptomonas-surface-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Check the cryptophyte source citations against a directly observed algal surface
started_at: '2026-12-18T23:06:33.667451Z'
finished_at: '2026-12-18T23:06:51.921502Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I resolved the two inherited identifiers separately and compared
    the original ecological observation with the frozen path and later archive.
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
  - path: data/habitats/host_associated/cryptomonads_cryptophytes.yaml
    sha256: 80115650a081f4acb8cff4c3b42d12ddfa0ef2179a8a9cd8944105b82ef4a632
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.e943a08596
  kind: generated
  path: data/habitats/host_associated/cryptomonads_cryptophytes.yaml
  label: cryptophyte-associated environment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
scope:
  description: Bibliographic identity and the algal host material described in the
    primary literature.
  selection: All decision and term-definition notes for the GOLD concept.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e943a08596
summary: The two historical references identify a human neurology paper and work on
  a fungal structure in leaves. Klaveness directly observed bacteria associated with
  the surface of Cryptomonas. The algal examples are independent of the frozen GOLD
  path.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.e943a08596 notes column.
  summary: Both authority notes contain the same historical PMID and DOI.
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
  support: supports
  accessed_at: '2026-12-18T23:06:51.921502Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.e943a08596 notes column.
  summary: Both authority notes contain the same historical PMID and DOI.
  snapshot_sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
  support: supports
  accessed_at: '2026-12-18T23:06:51.921502Z'
- evidence_id: E3
  kind: database
  reference: PMID:27190024
  locator: Europe PMC record and publication DOI.
  summary: The claimed PMID identifies a human study of cortico-pallidal connectivity
    and dystonia.
  snapshot_sha256: d29adacdeeda2d1f3c7b4a5840dd7bf062905bc94ba088e50ecc7b9585f76476
  support: supports
  accessed_at: '2026-12-18T23:06:51.921502Z'
- evidence_id: E4
  kind: database
  reference: DOI:10.1111/nph.14002
  locator: Europe PMC record and corresponding PMID.
  summary: The claimed DOI identifies a paper on fungal structures and outward penetration
    of the leaf cuticle.
  snapshot_sha256: d29adacdeeda2d1f3c7b4a5840dd7bf062905bc94ba088e50ecc7b9585f76476
  support: supports
  accessed_at: '2026-12-18T23:06:51.921502Z'
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1111/j.1756-1051.1982.tb01179.x
  locator: Klaveness, Nordic Journal of Botany 2, pp. 183–188, original observations
    reported in the publisher abstract.
  summary: Klaveness observed Caulobacter cells attached in the transverse surface
    groove of Cryptomonas. The author identifies naturally observed algal cells and
    laboratory observations. The frozen GOLD path carries no organism count or identified
    sample.
  snapshot_sha256: d29adacdeeda2d1f3c7b4a5840dd7bf062905bc94ba088e50ecc7b9585f76476
  support: supports
  accessed_at: '2026-12-18T23:06:51.921502Z'
checks:
- check_id: C1
  name: Strict native validation
  command: just validate-strict data/habitats/host_associated/cryptomonads_cryptophytes.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/cryptomonas-surface-source-notes/public-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e943a08596
  summary: The source record passed strict validation.
- check_id: C2
  name: Identifier correspondence and specimen provenance
  command: python check-original.py and python assess.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e943a08596
  summary: Both original citation identities and the study observation at the algal
    cell surface were verified.
assessments:
- assessment_id: A1
  area: evidence
  topic: Source-note bibliography and archived host material
  outcome: concern
  summary: The two historical references identify a human neurology paper and work
    on a fungal structure in leaves. Klaveness directly observed bacteria associated
    with the surface of Cryptomonas. The algal examples are independent of the frozen
    GOLD path.
  target_ids:
  - habitatmech:GOLD.e943a08596
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: cryptomonas-surface-specimen-citation
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Both cryptophyte source notes cite studies of other materials
  description: The two historical references identify a human neurology paper and
    work on a fungal structure in leaves. Klaveness directly observed bacteria associated
    with the surface of Cryptomonas. The algal examples are independent of the frozen
    GOLD path.
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.e943a08596
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
actions:
- action_id: ACT1
  description: Replace both citation pairs with the original cryptophyte surface observation.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict authority edits to both note cells.
  - Distinguish the published example from the three frozen GOLD nodes with no direct
    specimen.
  target_ids:
  - habitatmech:GOLD.e943a08596
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the cryptophyte-associated environment
limitations:
- The archived classification and the independent natural observations establish different
  levels of evidence. Neither the frozen nodes nor the later workbook identifies a
  specimen or field site for this path.
```
