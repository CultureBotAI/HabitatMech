# Truffle-orchard soil: initial provenance-link observation

- Review: 20261211T000448Z-truffle-orchard-initial-link-observation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T00:04:48Z
- Finished UTC: 2026-12-11T00:04:48Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: false

## Summary

Retrospective registration of the initial generated-page defect already documented in issue2443 before repair: adjacent punctuation entered the issue2442 href. This observation preserves the defect as found, and does not assess its now-applied correction. The separate applied review verifies and disposes of this finding.

## Scope And Provenance

One initially malformed provenance href documented during generated-page review, before the source-note punctuation repair.

Selection: Separate adversarial page-diff observation captured in issue2443.
Coverage: sampled; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c44480f56c766189e20a1cce2587447ed0d3ddc1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.308838e7f5 | data/habitats/terrestrial/truffle_orchard.yaml | generated | truffle orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Initial observation provenance | passed | True | habitatmech:GOLD.308838e7f5 | The complete issue body and exact OPEN readback agree; the application receipt retains the original source note with a colon immediately after issue2442. This check does not assess the later repaired href. |

## Scientific And Domain Assessments

### Initial generated provenance href

evidence: concern. Targets: habitatmech:GOLD.308838e7f5.

The initial note placed a colon directly after the issue URL, and the renderer included it in the href. This observation is restricted to that initial state.

## Findings

### F1: New provenance note included a trailing colon in its rendered issue URL

minor / open / confirmed; issue key: truffle-orchard-new-note-trailing-colon-link.

The initial generated note linked to issue2442 with an adjacent colon in its href. Final page inspection detected this before the science commit. The initial occurrence is recorded here; the later applied review assesses the repair.

## Recommended Actions And Acceptance Checks

### A1

Assess the bounded source-note punctuation repair in a separate successor review and record its disposition.

- Verify the maintained source note separates punctuation from the URL.
- Verify the regenerated href exactly equals the issue2442 URL and retain the native correction history.
- Preserve scientific graph content and distinguish this repair from the general renderer issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://github.com/CultureBotAI/HabitatMech/issues/2443; Whole initial defect issue and exact OPEN readback | supports | The defect was reported before its bounded source-note repair. The initial href ended in 2442: rather than 2442. Broader renderer behavior is tracked separately by issue2046. |
| E2 | curation/gold_parent_exclusions.tsv; Original new note preserved in the application receipt before repair | supports | Review https://github.com/CultureBotAI/HabitatMech/issues/2442: truffle orchard soil is sampled material within an orchard, not a subtype of the planted orchard land unit. Exclude only this exact GOLD parent contribution. Preserve the independent orchard-soil definition genus ENVO:00005772, source observations and narrower minted identity. |

## Limits And Additional Notes

- This is a retrospective registration of the defect as initially observed, not a claim that the current working-tree href remains defective. Current source hashes identify the inputs available at registration; the issue readback and original application receipt preserve the earlier observation.
- Only the initial provenance-link defect is assessed. Scientific graphs and the subsequent repair are assessed by separate reviews.
- The general renderer behavior remains outside this bounded source-note repair.
- The existing publication prerequisite remains blocked; no complete publication QC is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T000448Z-truffle-orchard-initial-link-observation
kind: record
repository: CultureBotAI/HabitatMech
title: 'Truffle-orchard soil: initial provenance-link observation'
started_at: '2026-12-11T00:04:48Z'
finished_at: '2026-12-11T00:04:48Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent adversarial scientific assessment; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: false
summary: 'Retrospective registration of the initial generated-page defect already
  documented in issue2443 before repair: adjacent punctuation entered the issue2442
  href. This observation preserves the defect as found, and does not assess its now-applied
  correction. The separate applied review verifies and disposes of this finding.'
source:
  git_revision: c44480f56c766189e20a1cce2587447ed0d3ddc1
  state: working_tree
  inputs:
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5854ddd11b024fc64b86c81f6c55be19bba8cdd286c544aec85c5398d9df7edd
    role: context
  - path: data/habitats/terrestrial/truffle_orchard.yaml
    sha256: 8a6e4bb0891d604293ee9fc57be5c0256f52fa996f5ecca3690705400a92917e
    role: target
  - path: pages/habitats/truffle-orchard-soil-habitatmech-gold-308838e7f5.html
    sha256: 886f0c56eff2573b55e81e12bed8f7462f5af481187e3512279fa3b5e8b63c48
    role: context
targets:
- target_id: habitatmech:GOLD.308838e7f5
  path: data/habitats/terrestrial/truffle_orchard.yaml
  label: truffle orchard soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact new truffle-orchard source note
scope:
  description: One initially malformed provenance href documented during generated-page
    review, before the source-note punctuation repair.
  selection: Separate adversarial page-diff observation captured in issue2443.
  coverage: sampled
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.308838e7f5
  exclusions: []
  sampling_method: Purposive inspection of the newly added issue URL in the generated
    source-note provenance.
checks:
- check_id: C1
  name: Initial observation provenance
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.308838e7f5
  summary: The complete issue body and exact OPEN readback agree; the application
    receipt retains the original source note with a colon immediately after issue2442.
    This check does not assess the later repaired href.
evidence:
- evidence_id: E1
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2443
  locator: Whole initial defect issue and exact OPEN readback
  summary: 'The defect was reported before its bounded source-note repair. The initial
    href ended in 2442: rather than 2442. Broader renderer behavior is tracked separately
    by issue2046.'
  accessed_at: '2026-12-11T00:04:48Z'
  support: supports
  snapshot_sha256: 2d7c10f345c9abf30230a48eb52e33650def3c8b2d57aeab3598460b716bd1de
- evidence_id: E2
  kind: record_content
  reference: curation/gold_parent_exclusions.tsv
  locator: Original new note preserved in the application receipt before repair
  summary: 'Review https://github.com/CultureBotAI/HabitatMech/issues/2442: truffle
    orchard soil is sampled material within an orchard, not a subtype of the planted
    orchard land unit. Exclude only this exact GOLD parent contribution. Preserve
    the independent orchard-soil definition genus ENVO:00005772, source observations
    and narrower minted identity.'
  accessed_at: '2026-12-11T00:04:48Z'
  support: supports
  snapshot_sha256: 91ebc82adf77049eb8f3ebfcd36e12ae23f68401ccaa5ae32ececbefe9176950
assessments:
- assessment_id: A1
  area: evidence
  topic: Initial generated provenance href
  outcome: concern
  target_ids:
  - habitatmech:GOLD.308838e7f5
  evidence_ids:
  - E1
  - E2
  summary: The initial note placed a colon directly after the issue URL, and the renderer
    included it in the href. This observation is restricted to that initial state.
findings:
- finding_id: F1
  issue_key: truffle-orchard-new-note-trailing-colon-link
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: New provenance note included a trailing colon in its rendered issue URL
  description: The initial generated note linked to issue2442 with an adjacent colon
    in its href. Final page inspection detected this before the science commit. The
    initial occurrence is recorded here; the later applied review assesses the repair.
  target_ids:
  - habitatmech:GOLD.308838e7f5
  field_paths:
  - curation_history.changes
  evidence_ids:
  - E1
  - E2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact new truffle-orchard source note
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2443
actions:
- action_id: A1
  description: Assess the bounded source-note punctuation repair in a separate successor
    review and record its disposition.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.308838e7f5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact new truffle-orchard source note
  acceptance_checks:
  - Verify the maintained source note separates punctuation from the URL.
  - Verify the regenerated href exactly equals the issue2442 URL and retain the native
    correction history.
  - Preserve scientific graph content and distinguish this repair from the general
    renderer issue.
limitations:
- This is a retrospective registration of the defect as initially observed, not a
  claim that the current working-tree href remains defective. Current source hashes
  identify the inputs available at registration; the issue readback and original application
  receipt preserve the earlier observation.
- Only the initial provenance-link defect is assessed. Scientific graphs and the subsequent
  repair are assessed by separate reviews.
- The general renderer behavior remains outside this bounded source-note repair.
- The existing publication prerequisite remains blocked; no complete publication QC
  is claimed.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2443
- https://github.com/CultureBotAI/HabitatMech/issues/2046
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T234040Z-truffle-orchard-soil-field-audit
  relationship: Records a new provenance-link defect introduced while applying this
    scientific audit
```
