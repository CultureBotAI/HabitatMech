# Peat accumulation across burn histories at Moor House National Nature Reserve

- Review: 20261217T081054Z-hard-hill-reserve-peat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:08:55.741843Z
- Finished UTC: 2026-12-17T08:10:54.950323Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Hard Hill, dated shallow peat retained less mass and carbon from 1963–2016 in the six-burn plots than in the adjacent reference plots. The study detected no difference in vertical growth across the burn histories.

## Scope And Provenance

Blanket peat in the Hard Hill management experiment at Moor House–Upper Teesdale National Nature Reserve.

Selection: The authors identify the designated reserve, the managed sites, the reference plots and the peat cores used to estimate accumulation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000363 | data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml | generated | area designated as a nature reserve |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000363 | The native validation passed. |
| overlay | passed | True | ENVO:00000363 | The native validation passed. |
| strict | passed | True | ENVO:00000363 | The native validation passed. |

## Scientific And Domain Assessments

### Management history and apparent peat and carbon accumulation in reserve plots

evidence: supported. Targets: ENVO:00000363.

At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve, investigators took 32 shallow peat cores in June 2016 from four blocks. They compared plots with one, three or six recorded burns with adjacent reference plots without a recorded burn since about 1923. For 1963–2016, mean apparent peat-mass accumulation was 124.4 g per square metre per year in the reference plots and 93.4 in the six-burn plots. These means were calculated by averaging subsamples within each of four blocks before averaging the blocks. Apparent carbon accumulation over the same period averaged 48.1 g C per square metre per year in the reference plots and 36.1 in the six-burn plots. The endpoint is carbon retained in dated layers of shallow peat. The authors detected no significant difference in vertical peat growth across the four burn histories, even though the extremes differed in apparent mass accumulation.

## Findings

### F1: Dated peat cores at Hard Hill distinguish mass accumulation from vertical growth

minor / open / confirmed; issue key: hard-hill-reserve-peat.

At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve, investigators took 32 shallow peat cores in June 2016 from four blocks. They compared plots with one, three or six recorded burns with adjacent reference plots without a recorded burn since about 1923. For 1963–2016, mean apparent peat-mass accumulation was 124.4 g per square metre per year in the reference plots and 93.4 in the six-burn plots. These means were calculated by averaging subsamples within each of four blocks before averaging the blocks. Apparent carbon accumulation over the same period averaged 48.1 g C per square metre per year in the reference plots and 36.1 in the six-burn plots. The endpoint is carbon retained in dated layers of shallow peat. The authors detected no significant difference in vertical peat growth across the four burn histories, even though the extremes differed in apparent mass accumulation.

## Recommended Actions And Acceptance Checks

### ACT1

Add the four-block comparison, identifying adjacent reference plots and the interval represented in each core.

- Match the four block means to the investigators’ archived data for 1963–2016.
- Distinguish the adjacent reference plots from the plots assigned to the three management regimes, and vertical growth from mass accumulation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml; Native identity and source attestation | supports | The authors identify the designated reserve, the managed sites, the reference plots and the peat cores used to estimate accumulation. |
| E2 | https://doi.org/10.1038/s41561-018-0266-6; Methods, site selection, core sampling and Supplementary Figure 1 | supports | At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve, investigators took 32 shallow peat cores in June 2016 from four blocks. They compared plots with one, three or six recorded burns with adjacent reference plots without a recorded burn since about 1923. |
| E3 | https://doi.org/10.17638/datacat.liverpool.ac.uk/531; Dataset 1, blocks A–D, treatments R and S, 1963–2016 peat-mass column | supports | For 1963–2016, mean apparent peat-mass accumulation was 124.4 g per square metre per year in the reference plots and 93.4 in the six-burn plots. These means were calculated by averaging subsamples within each of four blocks before averaging the blocks. |
| E4 | https://doi.org/10.17638/datacat.liverpool.ac.uk/531; Dataset 1, blocks A–D, treatments R and S, 1963–2016 carbon column | supports | Apparent carbon accumulation over the same period averaged 48.1 g C per square metre per year in the reference plots and 36.1 in the six-burn plots. The endpoint is carbon retained in dated layers of shallow peat. |
| E5 | https://doi.org/10.1038/s41561-018-0266-6; Results, impact of burn frequency, Figure 1 | supports | The authors detected no significant difference in vertical peat growth across the four burn histories, even though the extremes differed in apparent mass accumulation. |
| E6 | https://doi.org/10.1038/s41598-019-53879-8; Model results and discussion of inference from shallow peat | supports | Contrasts between dated shallow peat layers do not measure the contemporary carbon balance of an entire peatland. |
| E7 | https://doi.org/10.1038/s41561-019-0303-0; Author correction, January 2019 | supports | The authors added a competing-interests disclosure. The published correction concerned that disclosure. |

## Limits And Additional Notes

- The zero-burn reference lies outside the area initially burned in 1954. The reference and treated plots therefore lack a common randomized baseline.
- Young and colleagues showed why apparent accumulation in shallow peat cannot establish a contemporary net ecosystem carbon balance. Other parts of the ecosystem and subsequent decomposition are outside this measurement.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T081054Z-hard-hill-reserve-peat
kind: record
repository: CultureBotAI/HabitatMech
title: Peat accumulation across burn histories at Moor House National Nature Reserve
started_at: '2026-12-17T08:08:55.741843Z'
finished_at: '2026-12-17T08:10:54.950323Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the investigators’ study and correction, checked the experiment
    against the archive README, and recomputed the four-block means from the deposited
    accumulation records. Checked the limits of shallow-peat inference against an
    independent modelling study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Hard Hill, dated shallow peat retained less mass and carbon from 1963–2016
  in the six-burn plots than in the adjacent reference plots. The study detected no
  difference in vertical growth across the burn histories.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
    sha256: 46f984d764a00d5af450886622ae08604550528345da61ba12a342b530e7ef1f
    role: target
  - path: reviews/structured/20261211T201456Z-nature-reserve-field-soil-response/review.yaml
    sha256: d4334be21b6f02a3f26a79f3a68854451dde801a4109fff2eef22a8a07b8e4d4
    role: context
targets:
- target_id: ENVO:00000363
  label: area designated as a nature reserve
  path: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_designated_as_a_nature_reserve.yaml
    role: Authoritative study graph
scope:
  description: Blanket peat in the Hard Hill management experiment at Moor House–Upper
    Teesdale National Nature Reserve.
  selection: The authors identify the designated reserve, the managed sites, the reference
    plots and the peat cores used to estimate accumulation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000363
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  locator: Native identity and source attestation
  summary: The authors identify the designated reserve, the managed sites, the reference
    plots and the peat cores used to estimate accumulation.
  snapshot_sha256: 46f984d764a00d5af450886622ae08604550528345da61ba12a342b530e7ef1f
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41561-018-0266-6
  locator: Methods, site selection, core sampling and Supplementary Figure 1
  summary: At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve,
    investigators took 32 shallow peat cores in June 2016 from four blocks. They compared
    plots with one, three or six recorded burns with adjacent reference plots without
    a recorded burn since about 1923.
  snapshot_sha256: 09d528a32321cb50b5540596b935cb3ddd88de31945671b608b1e108334be614
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.17638/datacat.liverpool.ac.uk/531
  locator: Dataset 1, blocks A–D, treatments R and S, 1963–2016 peat-mass column
  summary: For 1963–2016, mean apparent peat-mass accumulation was 124.4 g per square
    metre per year in the reference plots and 93.4 in the six-burn plots. These means
    were calculated by averaging subsamples within each of four blocks before averaging
    the blocks.
  snapshot_sha256: f5692acd349f48cb04cfba6e0cbdde48cf9a103b4eb507488b71841379ff4540
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.17638/datacat.liverpool.ac.uk/531
  locator: Dataset 1, blocks A–D, treatments R and S, 1963–2016 carbon column
  summary: Apparent carbon accumulation over the same period averaged 48.1 g C per
    square metre per year in the reference plots and 36.1 in the six-burn plots. The
    endpoint is carbon retained in dated layers of shallow peat.
  snapshot_sha256: f5692acd349f48cb04cfba6e0cbdde48cf9a103b4eb507488b71841379ff4540
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41561-018-0266-6
  locator: Results, impact of burn frequency, Figure 1
  summary: The authors detected no significant difference in vertical peat growth
    across the four burn histories, even though the extremes differed in apparent
    mass accumulation.
  snapshot_sha256: 09d528a32321cb50b5540596b935cb3ddd88de31945671b608b1e108334be614
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-53879-8
  locator: Model results and discussion of inference from shallow peat
  summary: Contrasts between dated shallow peat layers do not measure the contemporary
    carbon balance of an entire peatland.
  snapshot_sha256: 2eddc370805bc188b0aff9e3be415a65fdfa6c5f57f2ea31b07432d4ae04b1cc
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1038/s41561-019-0303-0
  locator: Author correction, January 2019
  summary: The authors added a competing-interests disclosure. The published correction
    concerned that disclosure.
  snapshot_sha256: 63c2dd1af66d232bfc9b06d030978e454c62f9526263a3c8e81b5a3b3f9e563e
  accessed_at: '2026-12-17T08:10:54.950323Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/area_designated_as_a_nature_reserve.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hard-hill-reserve-peat/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hard-hill-reserve-peat/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/hard-hill-reserve-peat/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000363
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Management history and apparent peat and carbon accumulation in reserve plots
  outcome: supported
  summary: At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve,
    investigators took 32 shallow peat cores in June 2016 from four blocks. They compared
    plots with one, three or six recorded burns with adjacent reference plots without
    a recorded burn since about 1923. For 1963–2016, mean apparent peat-mass accumulation
    was 124.4 g per square metre per year in the reference plots and 93.4 in the six-burn
    plots. These means were calculated by averaging subsamples within each of four
    blocks before averaging the blocks. Apparent carbon accumulation over the same
    period averaged 48.1 g C per square metre per year in the reference plots and
    36.1 in the six-burn plots. The endpoint is carbon retained in dated layers of
    shallow peat. The authors detected no significant difference in vertical peat
    growth across the four burn histories, even though the extremes differed in apparent
    mass accumulation.
  target_ids:
  - ENVO:00000363
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: hard-hill-reserve-peat
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Dated peat cores at Hard Hill distinguish mass accumulation from vertical
    growth
  description: At Hard Hill in the Moor House–Upper Teesdale National Nature Reserve,
    investigators took 32 shallow peat cores in June 2016 from four blocks. They compared
    plots with one, three or six recorded burns with adjacent reference plots without
    a recorded burn since about 1923. For 1963–2016, mean apparent peat-mass accumulation
    was 124.4 g per square metre per year in the reference plots and 93.4 in the six-burn
    plots. These means were calculated by averaging subsamples within each of four
    blocks before averaging the blocks. Apparent carbon accumulation over the same
    period averaged 48.1 g C per square metre per year in the reference plots and
    36.1 in the six-burn plots. The endpoint is carbon retained in dated layers of
    shallow peat. The authors detected no significant difference in vertical peat
    growth across the four burn histories, even though the extremes differed in apparent
    mass accumulation.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - ENVO:00000363
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_designated_as_a_nature_reserve.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the four-block comparison, identifying adjacent reference plots
    and the interval represented in each core.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the four block means to the investigators’ archived data for 1963–2016.
  - Distinguish the adjacent reference plots from the plots assigned to the three
    management regimes, and vertical growth from mass accumulation.
  target_ids:
  - ENVO:00000363
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_designated_as_a_nature_reserve.yaml
    role: Authoritative study graph
limitations:
- The zero-burn reference lies outside the area initially burned in 1954. The reference
  and treated plots therefore lack a common randomized baseline.
- Young and colleagues showed why apparent accumulation in shallow peat cannot establish
  a contemporary net ecosystem carbon balance. Other parts of the ecosystem and subsequent
  decomposition are outside this measurement.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T201456Z-nature-reserve-field-soil-response
  relationship: The earlier graph describes nitrogen addition in reserve meadow soil.
    This study measures a different process in independently identified reserve plots.
```
