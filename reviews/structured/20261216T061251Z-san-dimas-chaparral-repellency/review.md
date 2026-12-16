# Surface water repellency and mineral-soil bulk density after fire in a chaparral watershed

- Review: 20261216T061251Z-san-dimas-chaparral-repellency
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T06:08:40.869171Z
- Finished UTC: 2026-12-16T06:12:51.273765Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The fraction of surface tests showing moderate to extreme water repellency rose from 37% before fire to 63% seven days later and fell to 47% at day 76. Median bulk density in the top 5 cm increased from 0.94 to 1.18 g/cm³ after fire.

## Scope And Provenance

One 1.28 ha mixed-chaparral watershed at the San Dimas Experimental Forest in southern California during spring and summer 2001.

Selection: The measurements are on soil beneath mixed chaparral vegetation. The earlier graph concerns a separate nitrogen tracer experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0d8c6b3ef1 | data/habitats/terrestrial/chaparral.yaml | generated | chaparral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0d8c6b3ef1 | The native validation passed. |

## Scientific And Domain Assessments

### Time course of chaparral soil water repellency and changes in bulk density

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

The percentages refer to surface water-drop tests grouped by penetration time. Bulk density comes from the separate 0–5 cm core measurements.

## Findings

### F1: The San Dimas study measures postfire changes in surface repellency and shallow soil density

minor / open / confirmed; issue key: san-dimas-chaparral-repellency.

The percentages refer to surface water-drop tests grouped by penetration time. Bulk density comes from the separate 0–5 cm core measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add the before-and-after soil measurements and retain the existing tracer study.

- Read the surface observations at baseline, seven days and 76 days in Figure 3 and its accompanying Results.
- Verify the core depth and median bulk densities in Figure 1 and section 3.3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/chaparral.yaml; Native identity and source attestation | supports | The measurements are on soil beneath mixed chaparral vegetation. The earlier graph concerns a separate nitrogen tracer experiment. |
| E2 | https://doi.org/10.1016/j.geoderma.2005.02.001; Sections 2.3–2.4 and 3.3–3.5, Figures 1 and 3. | supports | The authors compared water-drop penetration in chaparral soil before fire and on two postfire dates. They also measured bulk density in shallow mineral soil. |

## Limits And Additional Notes

- Measurements span one watershed. Differences among microsites and changes in soil moisture and season affect the comparisons.
- Drop penetration records surface water repellency. Watershed runoff and erosion were outside these measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T061251Z-san-dimas-chaparral-repellency
kind: record
repository: CultureBotAI/HabitatMech
title: Surface water repellency and mineral-soil bulk density after fire in a chaparral
  watershed
started_at: '2026-12-16T06:08:40.869171Z'
finished_at: '2026-12-16T06:12:51.273765Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the repeated surface measurements and compared them
    with the 4 cm pattern and with the independent soil-core measurement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The fraction of surface tests showing moderate to extreme water repellency
  rose from 37% before fire to 63% seven days later and fell to 47% at day 76. Median
  bulk density in the top 5 cm increased from 0.94 to 1.18 g/cm³ after fire.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 1333e418252121d6d9283a4454d78123b984ae9e94e31bfa4da371bb67022b83
    role: target
  - path: reviews/structured/20261210T211259Z-chaparral-soil-applied-tracers-and-note-repairs/review.yaml
    sha256: 2dfcc5c48698f46402dcdbfee3e4bc5e64a431284dba6c1658f2406e5a4229e1
    role: context
targets:
- target_id: habitatmech:GOLD.0d8c6b3ef1
  label: chaparral soil
  path: data/habitats/terrestrial/chaparral.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
scope:
  description: One 1.28 ha mixed-chaparral watershed at the San Dimas Experimental
    Forest in southern California during spring and summer 2001.
  selection: The measurements are on soil beneath mixed chaparral vegetation. The
    earlier graph concerns a separate nitrogen tracer experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/chaparral.yaml
  locator: Native identity and source attestation
  summary: The measurements are on soil beneath mixed chaparral vegetation. The earlier
    graph concerns a separate nitrogen tracer experiment.
  snapshot_sha256: 1333e418252121d6d9283a4454d78123b984ae9e94e31bfa4da371bb67022b83
  accessed_at: '2026-12-16T06:12:51.273765Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2005.02.001
  locator: Sections 2.3–2.4 and 3.3–3.5, Figures 1 and 3.
  summary: The authors compared water-drop penetration in chaparral soil before fire
    and on two postfire dates. They also measured bulk density in shallow mineral
    soil.
  snapshot_sha256: 88c265ae2e6cd39a04925428683ad99f4a5e7c82d6af3df1f540e7f10bcea09e
  accessed_at: '2026-12-16T06:12:51.273765Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/chaparral.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-dimas-chaparral-repellency/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-dimas-chaparral-repellency/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-dimas-chaparral-repellency/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Time course of chaparral soil water repellency and changes in bulk density
  outcome: supported
  summary: The percentages refer to surface water-drop tests grouped by penetration
    time. Bulk density comes from the separate 0–5 cm core measurements.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: san-dimas-chaparral-repellency
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The San Dimas study measures postfire changes in surface repellency and shallow
    soil density
  description: The percentages refer to surface water-drop tests grouped by penetration
    time. Bulk density comes from the separate 0–5 cm core measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the before-and-after soil measurements and retain the existing
    tracer study.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the surface observations at baseline, seven days and 76 days in Figure 3
    and its accompanying Results.
  - Verify the core depth and median bulk densities in Figure 1 and section 3.3.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
limitations:
- Measurements span one watershed. Differences among microsites and changes in soil
  moisture and season affect the comparisons.
- Drop penetration records surface water repellency. Watershed runoff and erosion
  were outside these measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T211259Z-chaparral-soil-applied-tracers-and-note-repairs
  relationship: The earlier review repaired the nitrogen-tracer citations. The San
    Dimas field comparison adds a physical response to the same habitat.
```
