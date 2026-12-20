# Net mineral nitrogen production in the Angers vegetable garden beds

- Review: 20261220T093049Z-angers-vegetable-garden-soil-and-net-mineral-n-production
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T09:28:57.978621Z
- Finished UTC: 2026-12-20T09:30:49.237334Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Angers, the net daily change in extractable mineral nitrogen in 0–15 cm vegetable-bed cores differed among bed positions over the first three field incubations. During the fourth interval net changes approached zero and all beds shared a statistical group.

## Scope And Provenance

Net mineral nitrogen accumulation in intact surface cores from five vegetable beds at the Angers garden-orchard.

Selection: Five radish and lettuce bed positions, three plots within one alley, four incubation intervals.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3af812137c439220b3099804e50ceead3f81b293.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005779 | data/habitats/terrestrial/vegetable_garden_soil.yaml | generated | vegetable garden soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005779 | The native validation passed. |
| overlay | passed | True | ENVO:00005779 | The native validation passed. |
| strict | passed | True | ENVO:00005779 | The native validation passed. |

## Scientific And Domain Assessments

### How did net nitrogen production vary among the Angers vegetable beds?

evidence: supported. Targets: ENVO:00005779.

At Angers, the net daily change in extractable mineral nitrogen in 0–15 cm vegetable-bed cores differed among bed positions over the first three field incubations. During the fourth interval net changes approached zero and all beds shared a statistical group.

## Findings

### F1: The Angers net mineral nitrogen field comparison is missing

minor / open / confirmed; issue key: angers-vegetable-garden-soil-and-net-mineral-n-production.

At Angers, the net daily change in extractable mineral nitrogen in 0–15 cm vegetable-bed cores differed among bed positions over the first three field incubations. During the fourth interval net changes approached zero and all beds shared a statistical group.

## Recommended Actions And Acceptance Checks

### ACT1

Add net nitrogen production measurements from the Angers field incubations.

- Check garden beds, depth and within-alley replication.
- Verify incubation dates and bed tests in Figure 6.
- Separate total mineral N from nitrate and retain the unresolved side assignment in Figure S2.
- Preserve all four earlier studies and habitat identity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/vegetable_garden_soil.yaml; Native identity and source attestation | supports | Five radish and lettuce bed positions, three plots within one alley, four incubation intervals. |
| E2 | https://doi.org/10.3390/agronomy11091888; Methods §§2.1–2.2 and Fig. 1, pp. 3–4. | supports | At Angers, five 1.8 m vegetable beds in one 36 × 12 m alley between two apple rows grew radish followed by lettuce in 2020. The near beds (B1W and B1E) were 1.5 m from their respective tree rows, B2W and B2E were 3.3 m away and C was 5.1 m away. Three 6 × 12 m plots within the alley supplied observations for each bed position. Position, side and local growing conditions covaried. |
| E3 | https://doi.org/10.3390/agronomy11091888; Methods §2.4.4, p. 6, Results §3.2.3 and Figure 6, pp. 13–14. | supports | Undisturbed 0–15 cm cores were incubated in the beds from 23 June to 30 July, 31 July to 30 August, 31 August to 1 October and 2 October to 5 November. The authors calculated the change in extractable nitrate-N plus ammonium-N per day over each interval. A mesh base limited uptake by roots and a cap limited leaching. Figure 6 reports among-bed differences for the first three intervals (P &lt; 0.01, P &lt; 0.01 and P &lt; 0.05) and no detected difference for the fourth, when net change was near zero. In the early lettuce interval B1E exceeded B2E and B2W, with B1W and C intermediate by Tukey grouping. There were three observations per bed and period within one alley. The net pool balance integrates N production and removal and cannot isolate gross microbial turnover. |
| E4 | https://doi.org/10.3390/agronomy11091888; Supplementary Figure S2, p. 3, and main Results §3.2.3, p. 14, five bed means. | supports | For 31 August to 1 October, the two near beds had net nitrate-N production of 1.62 and 2.18 mg N kg⁻¹ dry soil d⁻¹. The text assigns the higher value to B1W, while supplementary Figure S2 shows the higher bar for B1E. The side assignment is unresolved. The text gives 0.49 for C, 0.42 for B2E and 0.43 for B2W in the same units. Figure S2 shows no detected among-bed difference in net ammonium accumulation in any interval. The measurements integrate nitrate and ammonium production and consumption without resolving gross rates or turnover in a microbial pool. |

## Limits And Additional Notes

- Three sampling plots in one alley support a local spatial comparison. Bed position, orientation, vegetation and microclimate covaried. The two crops occupied different seasons.
- Changes in extractable nitrate and ammonium integrate production and removal. The study did not resolve gross microbial rates or taxon-specific contributions.
- The Results and supplementary Figure S2 assign the two near-bed nitrate means to opposite sides. The near pair has no secure east–west ranking.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T093049Z-angers-vegetable-garden-soil-and-net-mineral-n-production
kind: record
repository: CultureBotAI/HabitatMech
title: Net mineral nitrogen production in the Angers vegetable garden beds
started_at: '2026-12-20T09:28:57.978621Z'
finished_at: '2026-12-20T09:30:49.237334Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the published design, pool-balance definition and within-date
    contrasts. Compared Figure 6 and supplementary Figure S2 with the reported nitrate
    means.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Angers, the net daily change in extractable mineral nitrogen in 0–15 cm
  vegetable-bed cores differed among bed positions over the first three field incubations.
  During the fourth interval net changes approached zero and all beds shared a statistical
  group.
source:
  git_revision: 3af812137c439220b3099804e50ceead3f81b293
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/vegetable_garden_soil.yaml
    sha256: 50845785fa62eb6ec97660267eb9bcf1e64ddbfaa3a8f6717d3051172ad109ce
    role: target
  - path: reviews/structured/20261217T205615Z-saint-paul-vegetable-bed-soil-respiration-and-enzyme-activities/review.yaml
    sha256: 5f4ec11e4950493f9f11a622dd9d8412f7282a427ca482d1408dfef9a07d2639
    role: context
targets:
- target_id: ENVO:00005779
  label: vegetable garden soil
  path: data/habitats/terrestrial/vegetable_garden_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
scope:
  description: Net mineral nitrogen accumulation in intact surface cores from five
    vegetable beds at the Angers garden-orchard.
  selection: Five radish and lettuce bed positions, three plots within one alley,
    four incubation intervals.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005779
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/vegetable_garden_soil.yaml
  locator: Native identity and source attestation
  summary: Five radish and lettuce bed positions, three plots within one alley, four
    incubation intervals.
  snapshot_sha256: 50845785fa62eb6ec97660267eb9bcf1e64ddbfaa3a8f6717d3051172ad109ce
  accessed_at: '2026-12-20T09:30:49.237334Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy11091888
  locator: Methods §§2.1–2.2 and Fig. 1, pp. 3–4.
  summary: At Angers, five 1.8 m vegetable beds in one 36 × 12 m alley between two
    apple rows grew radish followed by lettuce in 2020. The near beds (B1W and B1E)
    were 1.5 m from their respective tree rows, B2W and B2E were 3.3 m away and C
    was 5.1 m away. Three 6 × 12 m plots within the alley supplied observations for
    each bed position. Position, side and local growing conditions covaried.
  snapshot_sha256: 5bdcc21d7bea7c26d8aa5cb340ae2c8b4f63690204180746fa383569437fbcec
  accessed_at: '2026-12-20T09:30:49.237334Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy11091888
  locator: Methods §2.4.4, p. 6, Results §3.2.3 and Figure 6, pp. 13–14.
  summary: Undisturbed 0–15 cm cores were incubated in the beds from 23 June to 30
    July, 31 July to 30 August, 31 August to 1 October and 2 October to 5 November.
    The authors calculated the change in extractable nitrate-N plus ammonium-N per
    day over each interval. A mesh base limited uptake by roots and a cap limited
    leaching. Figure 6 reports among-bed differences for the first three intervals
    (P < 0.01, P < 0.01 and P < 0.05) and no detected difference for the fourth, when
    net change was near zero. In the early lettuce interval B1E exceeded B2E and B2W,
    with B1W and C intermediate by Tukey grouping. There were three observations per
    bed and period within one alley. The net pool balance integrates N production
    and removal and cannot isolate gross microbial turnover.
  snapshot_sha256: 5bdcc21d7bea7c26d8aa5cb340ae2c8b4f63690204180746fa383569437fbcec
  accessed_at: '2026-12-20T09:30:49.237334Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy11091888
  locator: Supplementary Figure S2, p. 3, and main Results §3.2.3, p. 14, five bed
    means.
  summary: For 31 August to 1 October, the two near beds had net nitrate-N production
    of 1.62 and 2.18 mg N kg⁻¹ dry soil d⁻¹. The text assigns the higher value to
    B1W, while supplementary Figure S2 shows the higher bar for B1E. The side assignment
    is unresolved. The text gives 0.49 for C, 0.42 for B2E and 0.43 for B2W in the
    same units. Figure S2 shows no detected among-bed difference in net ammonium accumulation
    in any interval. The measurements integrate nitrate and ammonium production and
    consumption without resolving gross rates or turnover in a microbial pool.
  snapshot_sha256: fcf2768d26ad6b019f70fe4e3ddae6ff25ad08c0cdbbc15f012e83f81e97ca19
  accessed_at: '2026-12-20T09:30:49.237334Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/vegetable_garden_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/angers-vegetable-garden-soil-and-net-mineral-n-production/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/angers-vegetable-garden-soil-and-net-mineral-n-production/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-eight-mile-lake-permafrost/.temp/angers-vegetable-garden-soil-and-net-mineral-n-production/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005779
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did net nitrogen production vary among the Angers vegetable beds?
  outcome: supported
  summary: At Angers, the net daily change in extractable mineral nitrogen in 0–15
    cm vegetable-bed cores differed among bed positions over the first three field
    incubations. During the fourth interval net changes approached zero and all beds
    shared a statistical group.
  target_ids:
  - ENVO:00005779
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: angers-vegetable-garden-soil-and-net-mineral-n-production
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Angers net mineral nitrogen field comparison is missing
  description: At Angers, the net daily change in extractable mineral nitrogen in
    0–15 cm vegetable-bed cores differed among bed positions over the first three
    field incubations. During the fourth interval net changes approached zero and
    all beds shared a statistical group.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00005779
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add net nitrogen production measurements from the Angers field incubations.
  finding_ids:
  - F1
  acceptance_checks:
  - Check garden beds, depth and within-alley replication.
  - Verify incubation dates and bed tests in Figure 6.
  - Separate total mineral N from nitrate and retain the unresolved side assignment
    in Figure S2.
  - Preserve all four earlier studies and habitat identity.
  target_ids:
  - ENVO:00005779
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vegetable_garden_soil.yaml
    role: Authoritative study graph
limitations:
- Three sampling plots in one alley support a local spatial comparison. Bed position,
  orientation, vegetation and microclimate covaried. The two crops occupied different
  seasons.
- Changes in extractable nitrate and ammonium integrate production and removal. The
  study did not resolve gross microbial rates or taxon-specific contributions.
- The Results and supplementary Figure S2 assign the two near-bed nitrate means to
  opposite sides. The near pair has no secure east–west ranking.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T205615Z-saint-paul-vegetable-bed-soil-respiration-and-enzyme-activities
  relationship: follows_up
```
