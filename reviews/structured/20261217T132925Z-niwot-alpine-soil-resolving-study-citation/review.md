# Verify the publication identifier on the Niwot Ridge alpine talus comparison

- Review: 20261217T132925Z-niwot-alpine-soil-resolving-study-citation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:27:25.587842Z
- Finished UTC: 2026-12-17T13:29:25.183569Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The Taylor &amp; Francis copy prints a DOI that returns HTTP 404. The 1998 article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the same article in JSTOR. The authors, volume, issue, opening page and study match.

## Scope And Provenance

The three field evidence entries for surface soil cover, the extractable inorganic nitrogen pool and net nitrogen mineralization.

Selection: All three evidence entries citing the Bieber et al. field study within the alpine-soil record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1d7a2ee9bfed4231c796f3105423a6f1657ac493.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005741 | The native validation passed. |
| overlay | passed | True | ENVO:00005741 | The native validation passed. |
| strict | passed | True | ENVO:00005741 | The native validation passed. |

## Scientific And Domain Assessments

### Publication identity for field soil nitrogen measurements

evidence: supported. Targets: ENVO:00005741.

The Taylor &amp; Francis copy prints a DOI that returns HTTP 404. The 1998 article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the same article in JSTOR. The authors, volume, issue, opening page and study match.

## Findings

### F1: The DOI on the three Niwot field comparisons fails to resolve

minor / open / confirmed; issue key: niwot-alpine-soil-resolving-study-citation.

The Taylor &amp; Francis copy prints a DOI that returns HTTP 404. The 1998 article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the same article in JSTOR. The authors, volume, issue, opening page and study match.

## Recommended Actions And Acceptance Checks

### ACT1

Replace the printed publisher DOI with the resolving JSTOR DOI on the three Niwot Ridge field evidence entries.

- The DOI on each Niwot field edge resolves to the matching paper.
- Reproduce the alpine soil record and verify all three evidence locations against the committed record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/alpine_soil.yaml; Niwot field comparison, three edge evidence entries | supports | All three references contain the DOI printed on the publisher copy. |
| E2 | https://doi.org/10.2307/1551974; DOI resolver and registered bibliographic record | supports | The Taylor &amp; Francis copy prints a DOI that returns HTTP 404. The 1998 article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the same article in JSTOR. The authors, volume, issue, opening page and study match. |
| E3 | https://www.jstor.org/stable/1551974; Bieber et al., pp. 267–269, Table 1 and Figures 1–3 | supports | The field study records soil nitrogen measurements in patches of naturally sparse and dense plant cover. |

## Limits And Additional Notes

- The two vegetation cover classes were observed in the field. The comparison remains site-specific.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T132925Z-niwot-alpine-soil-resolving-study-citation
kind: record
repository: CultureBotAI/HabitatMech
title: Verify the publication identifier on the Niwot Ridge alpine talus comparison
started_at: '2026-12-17T13:27:25.587842Z'
finished_at: '2026-12-17T13:29:25.183569Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the study authors and bibliographic details in the
    prior numerical reading with the current Crossref record, both doi.org responses
    and the archival journal issue.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The Taylor & Francis copy prints a DOI that returns HTTP 404. The 1998 article
  is indexed by Crossref under DOI 10.2307/1551974, which resolves to the same article
  in JSTOR. The authors, volume, issue, opening page and study match.
source:
  git_revision: 1d7a2ee9bfed4231c796f3105423a6f1657ac493
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 2b58671629e448fc7fb970675f2a0a868ed515858551ba836475c9eaad8447a1
    role: target
  - path: reviews/structured/20261216T080711Z-niwot-alpine-talus/review.yaml
    sha256: 21de00f9182f252f3aaf67224bf09e93426625efc3ca02b42df5ac6bb7123184
    role: context
targets:
- target_id: ENVO:00005741
  label: alpine soil
  path: data/habitats/terrestrial/alpine_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
scope:
  description: The three field evidence entries for surface soil cover, the extractable
    inorganic nitrogen pool and net nitrogen mineralization.
  selection: All three evidence entries citing the Bieber et al. field study within
    the alpine-soil record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005741
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/alpine_soil.yaml
  locator: Niwot field comparison, three edge evidence entries
  summary: All three references contain the DOI printed on the publisher copy.
  snapshot_sha256: 76b8e8f1c30e1372381c87db17890d4e8db952bcae529894709960dab58205e4
  accessed_at: '2026-12-17T13:29:25.183569Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2307/1551974
  locator: DOI resolver and registered bibliographic record
  summary: The Taylor & Francis copy prints a DOI that returns HTTP 404. The 1998
    article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the
    same article in JSTOR. The authors, volume, issue, opening page and study match.
  snapshot_sha256: 456ebe365b776d28f4ac80e7f6e04cd2b1a7a172b85edbf43f8f07d97539ee60
  accessed_at: '2026-12-17T13:29:25.183569Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.jstor.org/stable/1551974
  locator: Bieber et al., pp. 267–269, Table 1 and Figures 1–3
  summary: The field study records soil nitrogen measurements in patches of naturally
    sparse and dense plant cover.
  snapshot_sha256: 1973ad44b889a0491f02719efb5bf6b6b4751c8ef5d7be21514f43087c6b6ef4
  accessed_at: '2026-12-17T13:29:25.183569Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/alpine_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/niwot-alpine-soil-resolving-study-citation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/niwot-alpine-soil-resolving-study-citation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/niwot-alpine-soil-resolving-study-citation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Publication identity for field soil nitrogen measurements
  outcome: supported
  summary: The Taylor & Francis copy prints a DOI that returns HTTP 404. The 1998
    article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the
    same article in JSTOR. The authors, volume, issue, opening page and study match.
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: niwot-alpine-soil-resolving-study-citation
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The DOI on the three Niwot field comparisons fails to resolve
  description: The Taylor & Francis copy prints a DOI that returns HTTP 404. The 1998
    article is indexed by Crossref under DOI 10.2307/1551974, which resolves to the
    same article in JSTOR. The authors, volume, issue, opening page and study match.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Replace the printed publisher DOI with the resolving JSTOR DOI on the
    three Niwot Ridge field evidence entries.
  finding_ids:
  - F1
  acceptance_checks:
  - The DOI on each Niwot field edge resolves to the matching paper.
  - Reproduce the alpine soil record and verify all three evidence locations against
    the committed record.
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Authoritative study graph
limitations:
- The two vegetation cover classes were observed in the field. The comparison remains
  site-specific.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T080711Z-niwot-alpine-talus
  relationship: follows_up
```
