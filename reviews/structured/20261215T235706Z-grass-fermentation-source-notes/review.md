# Citations in the GOLD grass fermentation source notes

- Review: 20261215T235706Z-grass-fermentation-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:50:56Z
- Finished UTC: 2026-12-15T23:57:06.830876Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two source notes cite a mouse oncology paper and an unresolved DOI. The original GOLD node has no direct occurrence or definition that distinguishes fermenting material from a process.

## Scope And Provenance

A source check of two notes in the decision and term-request records for GOLD node 5507 found a bibliographic mismatch and an unresolved identifier.

Selection: One curated fermented-grass-waste material record with a single uncounted GOLD source path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0df80d2d2b | data/habitats/engineered/fermentation.yaml | generated | fermented grass waste |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline closed schema | passed | True | habitatmech:GOLD.0df80d2d2b | The original record passed. |
| Strict baseline | passed | True | habitatmech:GOLD.0df80d2d2b | The original record passed strict validation. |
| Projected record | passed | True | habitatmech:GOLD.0df80d2d2b | The two-row correction produced a valid record. |
| Strict projection and full comparison | passed | True | habitatmech:GOLD.0df80d2d2b | Only two generated history descriptions changed. The other 3,217 records matched. |

## Scientific And Domain Assessments

### Unrelated PMID and unresolved DOI

evidence: supported. Targets: habitatmech:GOLD.0df80d2d2b.

The legacy citations supply no support for the source-entity claim in these notes.

### Uncounted upstream hierarchy node

provenance: supported. Targets: habitatmech:GOLD.0df80d2d2b.

The frozen source records hierarchy for node 5507. The original meaning remains ambiguous. An independent paper about fermented grass clippings cannot identify the source entity.

## Findings

### F1: Citations in the GOLD grass fermentation source notes

minor / open / confirmed; issue key: grass-fermentation-mismatched-source-note-citations.

A source check of two notes in the decision and term-request records for GOLD node 5507 found a bibliographic mismatch and an unresolved identifier.

## Recommended Actions And Acceptance Checks

### A1

Replace the two notes with the verified node identity and source uncertainty.

- Verify the exact before and after row bytes, both source references and the complete original node and edge relationships.
- Force a target canary, preserve all other owner fields and leave the October provenance finding open.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/fermentation.yaml; Direct target, two table-derived historical note descriptions | supports | The source notes repeated an unrelated PubMed identifier and an unresolved DOI in support of the material reading of the GOLD source label. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/29180744/; Original NCBI identifier, title and DOI | supports | PMID 29180744 identifies an oncology study of mouse pituitary tumours, registered under DOI 10.1038/s41467-017-01992-5. |
| E3 | https://api.crossref.org/works/10.1038/s41598-017-16626-x; Exact DOI registration, resolver and Handle lookups | supports | The exact legacy string returned HTTP 404 at Crossref, doi.org and the Handle API. Each failed to identify a publication. |
| E4 | https://github.com/Knowledge-Graph-Hub/kg-microbe/blob/7698351a54b48f2e917635fdf51cd0a6b323135d/download.yaml; Frozen GOLD KGX node 5507 and complete direct relationships, including its child 5508 | supports | Both KGX files matched the raw-input manifest. Node 5507 has the source label Fermentation and links only to parent Grass and child Bioreactor, with zero counted studies, biosamples or organisms. The export supplies no physical-material definition. |
| E5 | reviews/structured/20261011T101924Z-fermentation/review.yaml; October scientific review of the exact grass fermentation source path, provisional F1 | supports | The material/process question remains open. The subsequent local material definition supplies an interpretation but no additional member identity. |

## Limits And Additional Notes

- The October material-versus-process finding remains open. These notes make no determination about the source meaning and do not apply an intervention graph.
- The existing local label, definition, hierarchy, synonyms, four event identities and frozen assertion units are retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T235706Z-grass-fermentation-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Citations in the GOLD grass fermentation source notes
started_at: '2026-12-15T23:50:56Z'
finished_at: '2026-12-15T23:57:06.830876Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the exact two notes, original GOLD nodes
    and incident edges, prior canonical assessment, NCBI metadata and three DOI registries
    before projecting the corrected rows.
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
  - path: data/habitats/engineered/bagasse.yaml
    sha256: ceb791c62a891ca8657963cd9b07105c03cb7f310b21cfe87d1f35f4a1017730
    role: context
  - path: data/habitats/engineered/bioreactor__afec28a4.yaml
    sha256: b5b5eb3fb841846203063fba23f3d4c96b402d5d119e9fbffa0bd6cea5a36872
    role: context
  - path: data/habitats/engineered/composting.yaml
    sha256: 90b4b67190e5a80de4a68a0d09f5154383d05a1da6592f2136bd73f856523a23
    role: context
  - path: data/habitats/engineered/composting__0995fad8.yaml
    sha256: 7db4c0f636e0fea811a1677dc643416a467b05a03139601f6deb574c416abb6d
    role: context
  - path: data/habitats/engineered/fermentation.yaml
    sha256: 8408be890b7c1e937ca07341b51b23cf3a53ce5511968da6ca0ad8c7a78e4f7a
    role: target
  - path: data/habitats/engineered/grass.yaml
    sha256: 3244088cec36a1314f5d4c0ba82f8b75e25f519d4d3c9f49cf2855daf97e8f05
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261011T101924Z-fermentation/review.yaml
    sha256: 49afe0809d6e647fe6e64f665ee91ef02f0eb90566ceae31eef80dcd893617ac
    role: context
targets:
- target_id: habitatmech:GOLD.0df80d2d2b
  path: data/habitats/engineered/fermentation.yaml
  kind: generated
  label: fermented grass waste
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
scope:
  description: A source check of two notes in the decision and term-request records
    for GOLD node 5507 found a bibliographic mismatch and an unresolved identifier.
  selection: One curated fermented-grass-waste material record with a single uncounted
    GOLD source path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0df80d2d2b
summary: The two source notes cite a mouse oncology paper and an unresolved DOI. The
  original GOLD node has no direct occurrence or definition that distinguishes fermenting
  material from a process.
checks:
- check_id: C1
  name: Baseline closed schema
  command: just validate data/habitats/engineered/fermentation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  summary: The original record passed.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/engineered/fermentation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  summary: The original record passed strict validation.
- check_id: C3
  name: Projected record
  command: just validate .temp/fermentation-notes/fermentation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  summary: The two-row correction produced a valid record.
- check_id: C4
  name: Strict projection and full comparison
  command: just validate-strict .temp/fermentation-notes/fermentation.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  summary: Only two generated history descriptions changed. The other 3,217 records
    matched.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/fermentation.yaml
  locator: Direct target, two table-derived historical note descriptions
  summary: The source notes repeated an unrelated PubMed identifier and an unresolved
    DOI in support of the material reading of the GOLD source label.
  support: supports
  accessed_at: '2026-12-15T23:57:06.826413Z'
  snapshot_sha256: 8408be890b7c1e937ca07341b51b23cf3a53ce5511968da6ca0ad8c7a78e4f7a
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/29180744/
  locator: Original NCBI identifier, title and DOI
  summary: PMID 29180744 identifies an oncology study of mouse pituitary tumours,
    registered under DOI 10.1038/s41467-017-01992-5.
  support: supports
  accessed_at: '2026-12-15T23:57:06.826413Z'
  snapshot_sha256: eebe2f55a54ada33f788a2669b65fc019e2afd61a9ec0e51dc0940efc5b82130
- evidence_id: E3
  kind: database
  reference: https://api.crossref.org/works/10.1038/s41598-017-16626-x
  locator: Exact DOI registration, resolver and Handle lookups
  summary: The exact legacy string returned HTTP 404 at Crossref, doi.org and the
    Handle API. Each failed to identify a publication.
  support: supports
  accessed_at: '2026-12-15T23:57:06.826413Z'
  snapshot_sha256: eebe2f55a54ada33f788a2669b65fc019e2afd61a9ec0e51dc0940efc5b82130
- evidence_id: E4
  kind: database
  reference: https://github.com/Knowledge-Graph-Hub/kg-microbe/blob/7698351a54b48f2e917635fdf51cd0a6b323135d/download.yaml
  locator: Frozen GOLD KGX node 5507 and complete direct relationships, including
    its child 5508
  summary: Both KGX files matched the raw-input manifest. Node 5507 has the source
    label Fermentation and links only to parent Grass and child Bioreactor, with zero
    counted studies, biosamples or organisms. The export supplies no physical-material
    definition.
  support: supports
  accessed_at: '2026-12-15T23:57:06.826413Z'
  snapshot_sha256: 233284a57af0e4cb86d04412fb104b73e1e54511dd31338f122acc6417147554
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261011T101924Z-fermentation/review.yaml
  locator: October scientific review of the exact grass fermentation source path,
    provisional F1
  summary: The material/process question remains open. The subsequent local material
    definition supplies an interpretation but no additional member identity.
  support: supports
  accessed_at: '2026-12-15T23:57:06.826413Z'
  snapshot_sha256: 49afe0809d6e647fe6e64f665ee91ef02f0eb90566ceae31eef80dcd893617ac
assessments:
- assessment_id: A1
  area: evidence
  topic: Unrelated PMID and unresolved DOI
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The legacy citations supply no support for the source-entity claim in these
    notes.
- assessment_id: A2
  area: provenance
  topic: Uncounted upstream hierarchy node
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  evidence_ids:
  - E4
  - E5
  summary: The frozen source records hierarchy for node 5507. The original meaning
    remains ambiguous. An independent paper about fermented grass clippings cannot
    identify the source entity.
findings:
- finding_id: F1
  issue_key: grass-fermentation-mismatched-source-note-citations
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Citations in the GOLD grass fermentation source notes
  description: A source check of two notes in the decision and term-request records
    for GOLD node 5507 found a bibliographic mismatch and an unresolved identifier.
  field_paths:
  - curation_history[1].changes
  - curation_history[2].changes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
actions:
- action_id: A1
  description: Replace the two notes with the verified node identity and source uncertainty.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.0df80d2d2b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact notes field for the GOLD grass fermentation source concept
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Verify the exact before and after row bytes, both source references and the complete
    original node and edge relationships.
  - Force a target canary, preserve all other owner fields and leave the October provenance
    finding open.
limitations:
- The October material-versus-process finding remains open. These notes make no determination
  about the source meaning and do not apply an intervention graph.
- The existing local label, definition, hierarchy, synonyms, four event identities
  and frozen assertion units are retained.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T101924Z-fermentation
  relationship: Preserves the provisional historical source-entity scope question.
```
