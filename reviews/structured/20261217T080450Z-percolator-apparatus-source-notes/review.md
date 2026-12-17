# Bibliographic evidence for the GOLD laboratory Percolator decision and definition

- Review: 20261217T080450Z-percolator-apparatus-source-notes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:04:33.262861Z
- Finished UTC: 2026-12-17T08:04:50.468686Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001 did not resolve to a registered work in Crossref. Briglia et al. identify the laboratory percolator as the source apparatus for strain MBS1. The original Methods describe the downflow design. That review separately verified the accession on the exact path in the October workbook.

## Scope And Provenance

The supporting citations in both October 17 Percolator notes.

Selection: The same two identifiers appear in both authoritative notes.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7229e2cbd0 | data/habitats/engineered/percolator.yaml | generated | laboratory percolation column enrichment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Strict validation of the laboratory Percolator record | passed | True | habitatmech:GOLD.7229e2cbd0 | Strict validation passed on the reviewed graphless owner. |

## Scientific And Domain Assessments

### Identity of the October source

evidence: concern. Targets: habitatmech:GOLD.7229e2cbd0.

PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001 did not resolve to a registered work in Crossref.

### Documented laboratory apparatus and the exact-path workbook witness

evidence: supported. Targets: habitatmech:GOLD.7229e2cbd0.

Briglia et al. identify the laboratory percolator as the source apparatus for strain MBS1. The original Methods describe the downflow design. That review separately verified the accession on the exact path in the October workbook.

## Findings

### F1: Both Percolator source notes supply an unrelated PMID and an unresolved DOI

major / open / confirmed; issue key: percolator-apparatus-source-notes.

PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001 did not resolve to a registered work in Crossref.

## Recommended Actions And Acceptance Checks

### ACT1

Correct both notes with the verified source apparatus and distinguish the later named GOLD witness from the frozen count.

- Change only the two keyed notes and the projected history text.
- Preserve the maintained definition, genus, synonym exclusion, source counts and graphless state.
- Confirm exact reproduction of the owner and preserve every unrelated row.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; habitatmech:GOLD.7229e2cbd0 notes | supports | ITEM curation: GOLD 'Engineered &gt; Lab enrichment &gt; Percolator' (1 organism) denotes a laboratory percolation column enrichment apparatus (PMID 11208798; DOI:10.1128/AEM.67.2.695-703.2001). Path: Engineered &gt; Lab enrichment &gt; Percolator |
| E2 | curation/term_requests.tsv; habitatmech:GOLD.7229e2cbd0 notes | supports | ITEM curation: GOLD 'Engineered &gt; Lab enrichment &gt; Percolator' (1 organism) denotes a laboratory percolation column enrichment apparatus (PMID 11208798; DOI:10.1128/AEM.67.2.695-703.2001). Path: Engineered &gt; Lab enrichment &gt; Percolator |
| E3 | https://pubmed.ncbi.nlm.nih.gov/11208798/; Europe PMC MED record, title | supports | Subunit interactions and glutamine utilization by Escherichia coli imidazole glycerol phosphate synthase. |
| E4 | https://api.crossref.org/works/10.1128/AEM.67.2.695-703.2001; Exact DOI lookup, HTTP 404 | supports | Crossref returned resource not found for this exact identifier. |
| E5 | https://doi.org/10.1099/00207713-46-1-23; Briglia et al. (1996), pp. 23–24 and 29, and indexed author abstract, PMID 8573500 | supports | Briglia et al. identify the laboratory percolator as the source apparatus for strain MBS1. The original Methods describe the downflow design. That review separately verified the accession on the exact path in the October workbook. |
| E6 | data/raw/gold_ecosystem_paths.tsv; Percolator path and GOLD nodes 7128–7130 | supports | The frozen inventory groups three ecosystem IDs and reports one organism assertion. The October workbook independently places Go0113578 on the exact path. The frozen aggregate does not identify that individual organism. |
| E7 | reviews/structured/20261009T212636Z-percolator/review.yaml; E3 (later workbook) and S1 (original article apparatus) | supports | The frozen inventory groups three ecosystem IDs and reports one organism assertion. The October workbook independently places Go0113578 on the exact path. The frozen aggregate does not identify that individual organism. Briglia et al. identify the laboratory percolator as the source apparatus for strain MBS1. The original Methods describe the downflow design. That review separately verified the accession on the exact path in the October workbook. |

## Limits And Additional Notes

- The frozen inventory groups three ecosystem IDs and reports one organism assertion. The October workbook independently places Go0113578 on the exact path. The frozen aggregate does not identify that individual organism.
- The original documents one apparatus. The earlier class-boundary question about equipment, contents and enrichment system remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T080450Z-percolator-apparatus-source-notes
kind: record
repository: CultureBotAI/HabitatMech
title: Bibliographic evidence for the GOLD laboratory Percolator decision and definition
started_at: '2026-12-17T08:04:33.262861Z'
finished_at: '2026-12-17T08:04:50.468686Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the two old identifiers separately and traced the replacement
    source and the later GOLD row through the October review. A second reader independently
    checked the old PMID, the unregistered DOI and the source apparatus in the authors’
    abstract.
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
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/lab_enrichment__ef29994d.yaml
    sha256: 870d9640aac429762f52bd9dd9aa35403631229e78245747d7a6d264c45807be
    role: context
  - path: data/habitats/engineered/percolator.yaml
    sha256: 961042f0424de43e8a93f481db789e129cbe09cb42d3f1cc5e5edeee8cd145a0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261009T212636Z-percolator/review.yaml
    sha256: d66b17a544b489b66df28e8049934c0876e77a0038f04d4c7d3e97be4e923cc8
    role: context
targets:
- target_id: habitatmech:GOLD.7229e2cbd0
  kind: generated
  path: data/habitats/engineered/percolator.yaml
  label: laboratory percolation column enrichment
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
scope:
  description: The supporting citations in both October 17 Percolator notes.
  selection: The same two identifiers appear in both authoritative notes.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7229e2cbd0
summary: PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole
  glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001
  did not resolve to a registered work in Crossref. Briglia et al. identify the laboratory
  percolator as the source apparatus for strain MBS1. The original Methods describe
  the downflow design. That review separately verified the accession on the exact
  path in the October workbook.
checks:
- check_id: C1
  name: Strict validation of the laboratory Percolator record
  command: just validate-strict data/habitats/engineered/percolator.yaml --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/percolator-apparatus-source-notes/base-strict.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7229e2cbd0
  summary: Strict validation passed on the reviewed graphless owner.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: habitatmech:GOLD.7229e2cbd0 notes
  summary: 'ITEM curation: GOLD ''Engineered > Lab enrichment > Percolator'' (1 organism)
    denotes a laboratory percolation column enrichment apparatus (PMID 11208798; DOI:10.1128/AEM.67.2.695-703.2001).
    Path: Engineered > Lab enrichment > Percolator'
  snapshot_sha256: 6ec529a5c07a6487da137142b32f742b7009bd3705fa07dd605ec7c4ddc286a5
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E2
  kind: record_content
  reference: curation/term_requests.tsv
  locator: habitatmech:GOLD.7229e2cbd0 notes
  summary: 'ITEM curation: GOLD ''Engineered > Lab enrichment > Percolator'' (1 organism)
    denotes a laboratory percolation column enrichment apparatus (PMID 11208798; DOI:10.1128/AEM.67.2.695-703.2001).
    Path: Engineered > Lab enrichment > Percolator'
  snapshot_sha256: 8595948e4742aa9c21ddc5d95ff24879a8e9f2449e6974e07112d915d17bb117
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E3
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/11208798/
  locator: Europe PMC MED record, title
  summary: Subunit interactions and glutamine utilization by Escherichia coli imidazole
    glycerol phosphate synthase.
  snapshot_sha256: 78c9167950fd82ff21ba160882902f31930ccaa146abae98cf85277be22a74ae
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E4
  kind: database
  reference: https://api.crossref.org/works/10.1128/AEM.67.2.695-703.2001
  locator: Exact DOI lookup, HTTP 404
  summary: Crossref returned resource not found for this exact identifier.
  snapshot_sha256: ae8462e3af85ca7577aaa97ff22a194f9dfd7fada58cf4944b53d2fdfa7b1f92
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1099/00207713-46-1-23
  locator: Briglia et al. (1996), pp. 23–24 and 29, and indexed author abstract, PMID
    8573500
  summary: Briglia et al. identify the laboratory percolator as the source apparatus
    for strain MBS1. The original Methods describe the downflow design. That review
    separately verified the accession on the exact path in the October workbook.
  snapshot_sha256: d27fc05f91e8fe24479031ae8160ea865a2809398672b6d8297c0ac2ef69f054
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E6
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Percolator path and GOLD nodes 7128–7130
  summary: The frozen inventory groups three ecosystem IDs and reports one organism
    assertion. The October workbook independently places Go0113578 on the exact path.
    The frozen aggregate does not identify that individual organism.
  snapshot_sha256: a73edb2eb0203e46d4351ade4a7ca4b714a4582c3782ac7d4735c01f92b6c17f
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261009T212636Z-percolator/review.yaml
  locator: E3 (later workbook) and S1 (original article apparatus)
  summary: The frozen inventory groups three ecosystem IDs and reports one organism
    assertion. The October workbook independently places Go0113578 on the exact path.
    The frozen aggregate does not identify that individual organism. Briglia et al.
    identify the laboratory percolator as the source apparatus for strain MBS1. The
    original Methods describe the downflow design. That review separately verified
    the accession on the exact path in the October workbook.
  snapshot_sha256: d66b17a544b489b66df28e8049934c0876e77a0038f04d4c7d3e97be4e923cc8
  support: supports
  accessed_at: '2026-12-17T08:04:33.262861Z'
assessments:
- assessment_id: A1
  area: evidence
  topic: Identity of the October source
  outcome: concern
  summary: PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole
    glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001
    did not resolve to a registered work in Crossref.
  target_ids:
  - habitatmech:GOLD.7229e2cbd0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
- assessment_id: A2
  area: evidence
  topic: Documented laboratory apparatus and the exact-path workbook witness
  outcome: supported
  summary: Briglia et al. identify the laboratory percolator as the source apparatus
    for strain MBS1. The original Methods describe the downflow design. That review
    separately verified the accession on the exact path in the October workbook.
  target_ids:
  - habitatmech:GOLD.7229e2cbd0
  evidence_ids:
  - E5
  - E6
  - E7
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261009T212636Z-percolator
  relationship: follows_up
limitations:
- The frozen inventory groups three ecosystem IDs and reports one organism assertion.
  The October workbook independently places Go0113578 on the exact path. The frozen
  aggregate does not identify that individual organism.
- The original documents one apparatus. The earlier class-boundary question about
  equipment, contents and enrichment system remains open.
findings:
- finding_id: F1
  issue_key: percolator-apparatus-source-notes
  severity: major
  certainty: confirmed
  category: evidence
  status: open
  title: Both Percolator source notes supply an unrelated PMID and an unresolved DOI
  description: PMID 11208798 indexes the Klem et al. article on Escherichia coli imidazole
    glycerol phosphate synthase. The separately supplied DOI 10.1128/AEM.67.2.695-703.2001
    did not resolve to a registered work in Crossref.
  target_ids:
  - habitatmech:GOLD.7229e2cbd0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  field_paths:
  - curation_history[1].changes
  - curation_history[2].changes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
actions:
- action_id: ACT1
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.7229e2cbd0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative decision evidence note
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative definition evidence note
  description: Correct both notes with the verified source apparatus and distinguish
    the later named GOLD witness from the frozen count.
  acceptance_checks:
  - Change only the two keyed notes and the projected history text.
  - Preserve the maintained definition, genus, synonym exclusion, source counts and
    graphless state.
  - Confirm exact reproduction of the owner and preserve every unrelated row.
```
