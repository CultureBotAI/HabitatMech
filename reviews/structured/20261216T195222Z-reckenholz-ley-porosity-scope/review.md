# Scope of the Reckenholz agricultural soil porosity measurements

- Review: 20261216T195222Z-reckenholz-ley-porosity-scope
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T19:48:01.287396Z
- Finished UTC: 2026-12-16T19:52:22.550513Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The original bulk-density result covers both sampled depths. The approximately 15% total-porosity reduction in Figure 5 applies to the ley at 0.1 m. Each plotted date uses its own uncompacted control.

## Scope And Provenance

Reassess Keller and colleagues’ field measurements of soil total porosity in the Reckenholz graph. Compare the stated cover, depth, sampling and denominator with the journal figures and results.

Selection: The existing field graph combines two depths and two soil management treatments. The primary figure identifies a more specific comparison for the quantity recorded in its total-porosity edge.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a31cf7bf83dff428e896791445d79fc1b7b03ce4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002259 | data/habitats/terrestrial/agricultural_soil.yaml | generated | agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002259 | The native validation passed. |
| overlay | passed | True | ENVO:00002259 | The native validation passed. |
| strict | passed | True | ENVO:00002259 | The native validation passed. |

## Scientific And Domain Assessments

### Depth, cover and comparator of the measured total-porosity response

evidence: supported. Targets: ENVO:00002259.

Keller et al. (2021), pp. 1006–1011, 1014; sections 2.4, 3.2 and 4.1 and Figure 5. The open-square series comprises the ratios of compacted to contemporary noncompacted total soil porosity. The first mean is close to 0.85, and the last 0.87–0.88; the intervening points are near 0.89. Figure 3 and the text separately identify a bulk-density increase at 0.1 and 0.3 m. Lower total porosity at both depths does not imply an identical magnitude under bare or deeper conditions.

## Findings

### F1: The total-porosity estimate omits its measured depth, vegetation cover and comparator

minor / open / confirmed; issue key: reckenholz-ley-porosity-scope.

The graph mentions 0.1 and 0.3 m depths and both ley and bare plots, then gives a single 15% porosity reduction. Its outcome node and evidence do not identify the ley at 0.1 m. Figure 5 compares the compacted plots with the concurrent controls at each date. Constancy of this ratio cannot establish a constant absolute porosity in the compacted soil.

## Recommended Actions And Acceptance Checks

### ACT1

Scope the total-porosity response to 0.1 m under ley and identify the compacted-to-control ratios. Keep the bulk-density result at both depths.

- Verify the stated depth, vegetation and age of each Figure 5 comparison and distinguish relative reductions from absolute porosity.
- Retain all graph, node and edge identifiers, the unaffected design and density edges, the other two graphs and the prior record history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/agricultural_soil.yaml; Third agricultural-soil graph, porosity node and final edge | supports | The present estimate covers neither an explicit depth nor cover. Its absolute wording omits the time-specific denominator. |
| E2 | https://doi.org/10.1002/saj2.20240; Keller et al., Figure 5, journal page 1011. Open squares are total porosity in the 0.1 m ley treatment. | supports | The measured ratios are approximately 0.85 after traffic and 0.87 two years later. The dashed line denotes the contemporaneous uncompacted mean. |
| E3 | https://doi.org/10.1002/saj2.20240; Methods §2.4, Results §3.2, Discussion §4.1 and the Figure 5 caption | supports | Samples at 0.1 and 0.3 m supported the separate bulk-density result. The Figure 5 ratios use the compacted mean and the uncompacted mean at each sampling time. |
| E4 | reviews/structured/20261216T014636Z-reckenholz-agricultural-soil-compaction/review.yaml; Earlier scientific review of the Reckenholz experiment | supports | The earlier review saved the field study, soil treatment and bulk-density and pore-space claims. |

## Limits And Additional Notes

- Figure 5 gives graphical means and standard errors for three field blocks. The authors supplied no 15% estimate for bare soil or at 0.3 m in this figure. Total and air-filled porosity follow different series.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T195222Z-reckenholz-ley-porosity-scope
kind: record
repository: CultureBotAI/HabitatMech
title: Scope of the Reckenholz agricultural soil porosity measurements
started_at: '2026-12-16T19:48:01.287396Z'
finished_at: '2026-12-16T19:52:22.550513Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the primary journal PDF and the original
    Figure 5 in the published layout. An independent reader checked the depth, vegetation,
    control denominator and the distinction from air-filled porosity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The original bulk-density result covers both sampled depths. The approximately
  15% total-porosity reduction in Figure 5 applies to the ley at 0.1 m. Each plotted
  date uses its own uncompacted control.
source:
  git_revision: a31cf7bf83dff428e896791445d79fc1b7b03ce4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_soil.yaml
    sha256: a23b770b33dc38dcb639c0fe9cdc55083203c0b9253fa7b954fd4a56f97c9094
    role: target
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T014636Z-reckenholz-agricultural-soil-compaction/review.yaml
    sha256: 4c69b389da81c19c08124a45ebe937fbe8fea4db08fbfe66e207b9d886001a94
    role: context
  - path: reviews/structured/20261216T114519Z-lincoln-agricultural-soil-nitrate-leaching/review.yaml
    sha256: 3e7b41ffe9bb24d18ba39fcdf7286286c6e12f330634d4eea417220e58a6a531
    role: context
targets:
- target_id: ENVO:00002259
  label: agricultural soil
  path: data/habitats/terrestrial/agricultural_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
scope:
  description: Reassess Keller and colleagues’ field measurements of soil total porosity
    in the Reckenholz graph. Compare the stated cover, depth, sampling and denominator
    with the journal figures and results.
  selection: The existing field graph combines two depths and two soil management
    treatments. The primary figure identifies a more specific comparison for the quantity
    recorded in its total-porosity edge.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002259
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/agricultural_soil.yaml
  locator: Third agricultural-soil graph, porosity node and final edge
  summary: The present estimate covers neither an explicit depth nor cover. Its absolute
    wording omits the time-specific denominator.
  snapshot_sha256: 608e9e0d65636f2ec8ceceba1dd63d7a126b83b148b89b8c2482df2da018b1d7
  accessed_at: '2026-12-16T19:52:22.550513Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/saj2.20240
  locator: Keller et al., Figure 5, journal page 1011. Open squares are total porosity
    in the 0.1 m ley treatment.
  summary: The measured ratios are approximately 0.85 after traffic and 0.87 two years
    later. The dashed line denotes the contemporaneous uncompacted mean.
  snapshot_sha256: 77e86bbc801a957d8b1a93734ba9832aa8aa4f53e6163c78bab97343918641f5
  accessed_at: '2026-12-16T19:52:22.550513Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/saj2.20240
  locator: Methods §2.4, Results §3.2, Discussion §4.1 and the Figure 5 caption
  summary: Samples at 0.1 and 0.3 m supported the separate bulk-density result. The
    Figure 5 ratios use the compacted mean and the uncompacted mean at each sampling
    time.
  snapshot_sha256: deea1f31ed84ed45eedbce0ed6a072f92b4d2e60315a4177d8e7227ed0576369
  accessed_at: '2026-12-16T19:52:22.550513Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: reviews/structured/20261216T014636Z-reckenholz-agricultural-soil-compaction/review.yaml
  locator: Earlier scientific review of the Reckenholz experiment
  summary: The earlier review saved the field study, soil treatment and bulk-density
    and pore-space claims.
  snapshot_sha256: 4c69b389da81c19c08124a45ebe937fbe8fea4db08fbfe66e207b9d886001a94
  accessed_at: '2026-12-16T19:52:22.550513Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/reckenholz-ley-porosity-scope/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/reckenholz-ley-porosity-scope/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/reckenholz-ley-porosity-scope/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002259
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth, cover and comparator of the measured total-porosity response
  outcome: supported
  summary: Keller et al. (2021), pp. 1006–1011, 1014; sections 2.4, 3.2 and 4.1 and
    Figure 5. The open-square series comprises the ratios of compacted to contemporary
    noncompacted total soil porosity. The first mean is close to 0.85, and the last
    0.87–0.88; the intervening points are near 0.89. Figure 3 and the text separately
    identify a bulk-density increase at 0.1 and 0.3 m. Lower total porosity at both
    depths does not imply an identical magnitude under bare or deeper conditions.
  target_ids:
  - ENVO:00002259
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: reckenholz-ley-porosity-scope
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The total-porosity estimate omits its measured depth, vegetation cover and
    comparator
  description: The graph mentions 0.1 and 0.3 m depths and both ley and bare plots,
    then gives a single 15% porosity reduction. Its outcome node and evidence do not
    identify the ley at 0.1 m. Figure 5 compares the compacted plots with the concurrent
    controls at each date. Constancy of this ratio cannot establish a constant absolute
    porosity in the compacted soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Scope the total-porosity response to 0.1 m under ley and identify the
    compacted-to-control ratios. Keep the bulk-density result at both depths.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the stated depth, vegetation and age of each Figure 5 comparison and distinguish
    relative reductions from absolute porosity.
  - Retain all graph, node and edge identifiers, the unaffected design and density
    edges, the other two graphs and the prior record history.
  target_ids:
  - ENVO:00002259
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_soil.yaml
    role: Authoritative study graph
limitations:
- Figure 5 gives graphical means and standard errors for three field blocks. The authors
  supplied no 15% estimate for bare soil or at 0.3 m in this figure. Total and air-filled
  porosity follow different series.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T014636Z-reckenholz-agricultural-soil-compaction
  relationship: Reassesses the porosity outcome in the earlier field-study review.
```
