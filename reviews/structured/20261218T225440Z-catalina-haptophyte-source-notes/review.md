# Check archived haptophyte specimens and the citations in both authority notes

- Review: 20261218T225440Z-catalina-haptophyte-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T22:54:25.510790Z
- Finished UTC: 2026-12-18T22:54:40.282795Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The PMID in both authority notes concerns mammalian apoptosis. The DOI concerns a diatom. A published algal-feed study identifies the same Catalina Isochrysis samples as three later GOLD BioSample entries, with matching weekly aliases in the project archive.

## Scope And Provenance

Bibliographic identity and provenance of three archived haptophyte samples.

Selection: All decision and term-definition notes for the GOLD concept.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3989e6bef6 | data/habitats/host_associated/haptophytes.yaml | generated | haptophyte-associated environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict native validation | passed | True | habitatmech:GOLD.3989e6bef6 | The source record passed strict validation. |
| Identifier correspondence and specimen provenance | passed | True | habitatmech:GOLD.3989e6bef6 | The two original citations and three archived sample identities were verified. |

## Scientific And Domain Assessments

### Source-note bibliography and archived host material

evidence: concern. Targets: habitatmech:GOLD.3989e6bef6.

The PMID in both authority notes concerns mammalian apoptosis. The DOI concerns a diatom. A published algal-feed study identifies the same Catalina Isochrysis samples as three later GOLD BioSample entries, with matching weekly aliases in the project archive.

## Findings

### F1: Both haptophyte source notes cite studies of other organisms

minor / open / confirmed; issue key: catalina-haptophyte-specimen-citation.

The PMID in both authority notes concerns mammalian apoptosis. The DOI concerns a diatom. A published algal-feed study identifies the same Catalina Isochrysis samples as three later GOLD BioSample entries, with matching weekly aliases in the project archive.

## Recommended Actions And Acceptance Checks

### ACT1

Correct both source notes using the publication and archived algal sample aliases.

- Restrict authority edits to both note cells.
- Confirm the BioProject and the three weekly Isochrysis samples.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.3989e6bef6 notes column. | supports | Both authority notes contain the same historical PMID and DOI. |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.3989e6bef6 notes column. | supports | Both authority notes contain the same historical PMID and DOI. |
| E3 | PMID:26015568; Europe PMC citation record. | supports | The PMID resolves to a study of BOK and mammalian apoptosis. |
| E4 | DOI:10.1038/nature14488; Amin et al., organism identified in the abstract. | supports | The DOI resolves to a different paper on the diatom Pseudo-nitzschia multiseries. |
| E5 | PMID:29749083; Simons et al., algal samples, sampling weeks, and data availability, PRJNA416146. | supports | The authors identify Isochrysis as sampled algal feed at the Wrigley Marine Science Center on Catalina Island. The project contains its successive ISOCHRYSWeek05, ISOCHRYSWeek06 and ISOCHRYSWeek07 samples. |
| E6 | NCBI:PRJNA416146; ENA sample aliases ISOCHRYSWeek05 to ISOCHRYSWeek07 and corresponding later GOLD sample names. | supports | GOLD Gb0207912, Gb0207925 and Gb0207933 match SAMN07943247, SAMN07943260 and SAMN07943268 respectively. The counts represent three collection weeks. |

## Limits And Additional Notes

- The frozen ecosystem path lists no organism assertions. The archive also contains freshwater haptophytes. The three Catalina samples support one marine genus within the broader host category. The definition and synonym scope require separate assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T225440Z-catalina-haptophyte-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Check archived haptophyte specimens and the citations in both authority notes
started_at: '2026-12-18T22:54:25.510790Z'
finished_at: '2026-12-18T22:54:40.282795Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I resolved the two inherited identifiers independently and checked
    the study project and weekly sample aliases against the GOLD archive.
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
  - path: data/habitats/host_associated/haptophytes.yaml
    sha256: 5740138dffc8c7219be225e7e55afbbca02f353b90a65e9a9fc4cfb2025d7b0a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
targets:
- target_id: habitatmech:GOLD.3989e6bef6
  kind: generated
  path: data/habitats/host_associated/haptophytes.yaml
  label: haptophyte-associated environment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
scope:
  description: Bibliographic identity and provenance of three archived haptophyte
    samples.
  selection: All decision and term-definition notes for the GOLD concept.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3989e6bef6
summary: The PMID in both authority notes concerns mammalian apoptosis. The DOI concerns
  a diatom. A published algal-feed study identifies the same Catalina Isochrysis samples
  as three later GOLD BioSample entries, with matching weekly aliases in the project
  archive.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.3989e6bef6 notes column.
  summary: Both authority notes contain the same historical PMID and DOI.
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.3989e6bef6 notes column.
  summary: Both authority notes contain the same historical PMID and DOI.
  snapshot_sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
- evidence_id: E3
  kind: database
  reference: PMID:26015568
  locator: Europe PMC citation record.
  summary: The PMID resolves to a study of BOK and mammalian apoptosis.
  snapshot_sha256: 6d786b4bc0367e7089805af72685f4de38ac4d473a7df831e78b28c0e8abe67a
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1038/nature14488
  locator: Amin et al., organism identified in the abstract.
  summary: The DOI resolves to a different paper on the diatom Pseudo-nitzschia multiseries.
  snapshot_sha256: 6d786b4bc0367e7089805af72685f4de38ac4d473a7df831e78b28c0e8abe67a
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
- evidence_id: E5
  kind: primary_source
  reference: PMID:29749083
  locator: Simons et al., algal samples, sampling weeks, and data availability, PRJNA416146.
  summary: The authors identify Isochrysis as sampled algal feed at the Wrigley Marine
    Science Center on Catalina Island. The project contains its successive ISOCHRYSWeek05,
    ISOCHRYSWeek06 and ISOCHRYSWeek07 samples.
  snapshot_sha256: 6d786b4bc0367e7089805af72685f4de38ac4d473a7df831e78b28c0e8abe67a
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
- evidence_id: E6
  kind: database
  reference: NCBI:PRJNA416146
  locator: ENA sample aliases ISOCHRYSWeek05 to ISOCHRYSWeek07 and corresponding later
    GOLD sample names.
  summary: GOLD Gb0207912, Gb0207925 and Gb0207933 match SAMN07943247, SAMN07943260
    and SAMN07943268 respectively. The counts represent three collection weeks.
  snapshot_sha256: 096d00e2fb14d45842207076bfc4c2b96c79a9f9319dce6a61ab6b555b284025
  support: supports
  accessed_at: '2026-12-18T22:54:40.282795Z'
checks:
- check_id: C1
  name: Strict native validation
  command: just validate-strict data/habitats/host_associated/haptophytes.yaml --out
    /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/catalina-haptophyte-source-notes/public-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3989e6bef6
  summary: The source record passed strict validation.
- check_id: C2
  name: Identifier correspondence and specimen provenance
  command: python check-identity.py and python assess.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3989e6bef6
  summary: The two original citations and three archived sample identities were verified.
assessments:
- assessment_id: A1
  area: evidence
  topic: Source-note bibliography and archived host material
  outcome: concern
  summary: The PMID in both authority notes concerns mammalian apoptosis. The DOI
    concerns a diatom. A published algal-feed study identifies the same Catalina Isochrysis
    samples as three later GOLD BioSample entries, with matching weekly aliases in
    the project archive.
  target_ids:
  - habitatmech:GOLD.3989e6bef6
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: catalina-haptophyte-specimen-citation
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Both haptophyte source notes cite studies of other organisms
  description: The PMID in both authority notes concerns mammalian apoptosis. The
    DOI concerns a diatom. A published algal-feed study identifies the same Catalina
    Isochrysis samples as three later GOLD BioSample entries, with matching weekly
    aliases in the project archive.
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.3989e6bef6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
actions:
- action_id: ACT1
  description: Correct both source notes using the publication and archived algal
    sample aliases.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict authority edits to both note cells.
  - Confirm the BioProject and the three weekly Isochrysis samples.
  target_ids:
  - habitatmech:GOLD.3989e6bef6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Decision or definition evidence for the haptophyte-associated environment
limitations:
- The frozen ecosystem path lists no organism assertions. The archive also contains
  freshwater haptophytes. The three Catalina samples support one marine genus within
  the broader host category. The definition and synonym scope require separate assessment.
```
