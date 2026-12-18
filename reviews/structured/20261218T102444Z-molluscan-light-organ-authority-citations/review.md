# Check the light-organ reference pairs and the counted specimen

- Review: 20261218T102444Z-molluscan-light-organ-authority-citations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T10:24:32.359259Z
- Finished UTC: 2026-12-18T10:24:44.245369Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Both native notes give an unrelated PubMed identifier alongside each of two genuine squid citations. The counted specimen came from a sea-slug mouth. The organ definition describes an independently studied squid photophore.

## Scope And Provenance

Historical citations and anatomical source attribution in both authority rows.

Selection: All decision and term-definition notes for the GOLD concept.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.200051736e | data/habitats/host_associated/light_organ.yaml | generated | molluscan light organ |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict native validation | passed | True | habitatmech:GOLD.200051736e | The source record passed strict validation. |
| Identifier correspondence and specimen provenance | passed | True | habitatmech:GOLD.200051736e | Seven bibliographic records and the sole original GOLD member were checked by identifier. |

## Scientific And Domain Assessments

### Source-note bibliography and specimen anatomy

evidence: concern. Targets: habitatmech:GOLD.200051736e.

Both native notes give an unrelated PubMed identifier alongside each of two genuine squid citations. The counted specimen came from a sea-slug mouth. The organ definition describes an independently studied squid photophore.

## Findings

### F1: Two incorrect PubMed identifiers in each light-organ source note

minor / open / confirmed; issue key: molluscan-light-organ-authority-note-identifier-pairs.

Both native notes give an unrelated PubMed identifier alongside each of two genuine squid citations. The counted specimen came from a sea-slug mouth. The organ definition describes an independently studied squid photophore.

## Recommended Actions And Acceptance Checks

### ACT1

Correct both PubMed identifiers and document the separate squid anatomy and sea-slug mouth sources.

- Restrict authority edits to both note cells.
- Verify the frozen count, source unit and existing graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.200051736e notes column. | supports | The same PubMed and DOI pairs appear in both authority notes. |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.200051736e notes column. | supports | The same PubMed and DOI pairs appear in both authority notes. |
| E3 | https://pubmed.ncbi.nlm.nih.gov/; MED records 15494743, 15539597, 15263898 and 15539604. | supports | The first two IDs identify a prion commentary and a sea-urchin spine article. The two DOIs identify squid publications at PMIDs 15263898 and 15539604. |
| E4 | DOI:10.2307/1542325; McFall-Ngai and Montgomery, adult specimen source and light-organ anatomy. | supports | This primary study documents the adult Euprymna scolopes photophore. |
| E5 | https://gold.jgi.doe.gov/organism?id=Go0539034; Frozen KGX occurrences for gold.ecosystem:7843 and 7844. | supports | One GOLD organism, XY-359, occurs under these terminal nodes. |
| E6 | DOI:10.1099/ijsem.0.004982; Liang et al., specimen source of strain XY-359. | supports | The mouth of an Onchidium sea slug from the South China Sea provided the counted specimen. |

## Limits And Additional Notes

- Whether the original GOLD assignment denotes a photophore specimen remains an unresolved material conflict.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T102444Z-molluscan-light-organ-authority-citations
kind: record
repository: CultureBotAI/HabitatMech
title: Check the light-organ reference pairs and the counted specimen
started_at: '2026-12-18T10:24:32.359259Z'
finished_at: '2026-12-18T10:24:44.245369Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I verified the bibliographic records and the frozen occurrence
    join. A second reader independently checked the slug mouth and squid mantle-cavity
    organ.
skill: .claude/skills/curate-yaml-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/light_organ.yaml
    sha256: c60f794edca421e90f9e9afc8be09e3e96fb19bd83733ffdc1a19266f9eeea11
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/host_associated/light_organ.yaml
    sha256: 1fb2b4f1578b5f04b8cc12051869bffb6d363bda7593003b4a83846b9e6f4ab4
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
targets:
- target_id: habitatmech:GOLD.200051736e
  kind: generated
  path: data/habitats/host_associated/light_organ.yaml
  label: molluscan light organ
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative source notes for the light-organ label
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative source notes for the light-organ label
scope:
  description: Historical citations and anatomical source attribution in both authority
    rows.
  selection: All decision and term-definition notes for the GOLD concept.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.200051736e
summary: Both native notes give an unrelated PubMed identifier alongside each of two
  genuine squid citations. The counted specimen came from a sea-slug mouth. The organ
  definition describes an independently studied squid photophore.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.200051736e notes column.
  summary: The same PubMed and DOI pairs appear in both authority notes.
  snapshot_sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.200051736e notes column.
  summary: The same PubMed and DOI pairs appear in both authority notes.
  snapshot_sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/
  locator: MED records 15494743, 15539597, 15263898 and 15539604.
  summary: The first two IDs identify a prion commentary and a sea-urchin spine article.
    The two DOIs identify squid publications at PMIDs 15263898 and 15539604.
  snapshot_sha256: 742fb852ae74acb9f4bf055b0caba5ff5406eea82cab5aa50e18125c85112f30
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.2307/1542325
  locator: McFall-Ngai and Montgomery, adult specimen source and light-organ anatomy.
  summary: This primary study documents the adult Euprymna scolopes photophore.
  snapshot_sha256: 742fb852ae74acb9f4bf055b0caba5ff5406eea82cab5aa50e18125c85112f30
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
- evidence_id: E5
  kind: database
  reference: https://gold.jgi.doe.gov/organism?id=Go0539034
  locator: Frozen KGX occurrences for gold.ecosystem:7843 and 7844.
  summary: One GOLD organism, XY-359, occurs under these terminal nodes.
  snapshot_sha256: 1946f4ee614a63c8b896a2abffe6065251d764e3421e4b9e2df96464846721f0
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.004982
  locator: Liang et al., specimen source of strain XY-359.
  summary: The mouth of an Onchidium sea slug from the South China Sea provided the
    counted specimen.
  snapshot_sha256: 2f27a104a9a4c20bde9862ee798f37c6113c40fcf2e628510e8ec510191ae179
  support: supports
  accessed_at: '2026-12-18T10:24:44.245369Z'
checks:
- check_id: C1
  name: Strict native validation
  command: just validate-strict data/habitats/host_associated/light_organ.yaml --out
    /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-molluscan-light-organ-source-references/.temp/molluscan-light-organ-source-references/public-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.200051736e
  summary: The source record passed strict validation.
- check_id: C2
  name: Identifier correspondence and specimen provenance
  command: python metadata.py and python assess.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.200051736e
  summary: Seven bibliographic records and the sole original GOLD member were checked
    by identifier.
assessments:
- assessment_id: A1
  area: evidence
  topic: Source-note bibliography and specimen anatomy
  outcome: concern
  summary: Both native notes give an unrelated PubMed identifier alongside each of
    two genuine squid citations. The counted specimen came from a sea-slug mouth.
    The organ definition describes an independently studied squid photophore.
  target_ids:
  - habitatmech:GOLD.200051736e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: molluscan-light-organ-authority-note-identifier-pairs
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two incorrect PubMed identifiers in each light-organ source note
  description: Both native notes give an unrelated PubMed identifier alongside each
    of two genuine squid citations. The counted specimen came from a sea-slug mouth.
    The organ definition describes an independently studied squid photophore.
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
  - habitatmech:GOLD.200051736e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative source notes for the light-organ label
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative source notes for the light-organ label
actions:
- action_id: ACT1
  description: Correct both PubMed identifiers and document the separate squid anatomy
    and sea-slug mouth sources.
  finding_ids:
  - F1
  acceptance_checks:
  - Restrict authority edits to both note cells.
  - Verify the frozen count, source unit and existing graph.
  target_ids:
  - habitatmech:GOLD.200051736e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative source notes for the light-organ label
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative source notes for the light-organ label
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T051335Z-molluscan-light-organ-frozen-specimen
  relationship: The earlier review documents the conflict between the frozen assignment
    and the collection site. This review addresses two distinct bibliographic errors
    in the associated notes.
limitations:
- Whether the original GOLD assignment denotes a photophore specimen remains an unresolved
  material conflict.
```
