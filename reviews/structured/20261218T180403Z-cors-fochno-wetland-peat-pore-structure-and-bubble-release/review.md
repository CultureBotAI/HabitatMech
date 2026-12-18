# Air-bubble release and pore arrangement in two Cors Fochno wetland peat samples

- Review: 20261218T180403Z-cors-fochno-wetland-peat-pore-structure-and-bubble-release
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T18:02:26.329361Z
- Finished UTC: 2026-12-18T18:04:03.081559Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two peat blocks with similar average detectable porosity differed in the depths of their large pores and the size and timing of air releases during repeated injections. Each moss contributed one field block.

## Scope And Provenance

Physical transport of supplied air through raised-bog peat.

Selection: The GOLD record represents peat within wetland soils. Both monoliths came directly from the near-surface peat of a raised bog.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da46f04d9c8aa00bd24ec28b3907051e6baf1a48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcbbbfaedc | data/habitats/terrestrial/peat.yaml | generated | wetland peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcbbbfaedc | The native validation passed. |

## Scientific And Domain Assessments

### Air-bubble release and pore arrangement in two Cors Fochno wetland peat samples

evidence: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

Researchers took one near-surface peat block formed from each of two Sphagnum species at Cors Fochno in west Wales. They supplied air at a fixed rate in ten runs per block and measured gas leaving the peat. For the S. magellanicum block, 2,972 bubbles had an estimated mean volume of 0.052 mL and a range of 0.0008–0.5233 mL. For S. pulchrum, 5,615 bubbles averaged 0.025 mL and ranged from 0.0008 to 0.3429 mL. Volumes were estimated from two imaged axes. Mean air release per 5 seconds was 2.30 mL (SD 1.14) for S. magellanicum and 1.65 mL (SD 0.60) for S. pulchrum. The release-frequency distributions contained 536 and 534 observations, respectively. The peat-free apparatus averaged 1.5 mL per 5 seconds. With 3.23 mL as the pooled 90th-percentile cutoff, 20% of 349 time-series release events accounted for 36% of released air in the S. magellanicum block. In the S. pulchrum block, 2% of 446 events accounted for 4%. These counts refer specifically to the time-series analysis. Average detectable porosity over the four slices was 23% for S. magellanicum and 22% for S. pulchrum. Imaging missed pores with cross-sectional areas below 0.004 mm². The uppermost S. magellanicum slice contained more large pores than the three deeper slices. In the S. pulchrum block, small pores dominated the two shallower slices and the two deeper slices contained large openings.

## Findings

### F1: Wetland peat blocks from Cors Fochno have measured air-release and pore profiles

minor / open / confirmed; issue key: cors-fochno-wetland-peat-pore-structure-and-bubble-release.

Researchers took one near-surface peat block formed from each of two Sphagnum species at Cors Fochno in west Wales. They supplied air at a fixed rate in ten runs per block and measured gas leaving the peat. For the S. magellanicum block, 2,972 bubbles had an estimated mean volume of 0.052 mL and a range of 0.0008–0.5233 mL. For S. pulchrum, 5,615 bubbles averaged 0.025 mL and ranged from 0.0008 to 0.3429 mL. Volumes were estimated from two imaged axes. Mean air release per 5 seconds was 2.30 mL (SD 1.14) for S. magellanicum and 1.65 mL (SD 0.60) for S. pulchrum. The release-frequency distributions contained 536 and 534 observations, respectively. The peat-free apparatus averaged 1.5 mL per 5 seconds. With 3.23 mL as the pooled 90th-percentile cutoff, 20% of 349 time-series release events accounted for 36% of released air in the S. magellanicum block. In the S. pulchrum block, 2% of 446 events accounted for 4%. These counts refer specifically to the time-series analysis. Average detectable porosity over the four slices was 23% for S. magellanicum and 22% for S. pulchrum. Imaging missed pores with cross-sectional areas below 0.004 mm². The uppermost S. magellanicum slice contained more large pores than the three deeper slices. In the S. pulchrum block, small pores dominated the two shallower slices and the two deeper slices contained large openings.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired peat-block observations for bubble transport and depth-resolved pore structure.

- Read the two bubble counts and volume estimates in Figure 3 and its accompanying results.
- Distinguish release-frequency observations in Figure 3 from time-series counts in Figure 4.
- Check the four-slice comparison and image-detection limit in Figure 5 and retain all three existing studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat.yaml; Native identity and source attestation | supports | The GOLD record represents peat within wetland soils. Both monoliths came directly from the near-surface peat of a raised bog. |
| E2 | https://doi.org/10.1002/2015JG003289; Methods, pp. 1648–1649 | supports | Researchers took one near-surface peat block formed from each of two Sphagnum species at Cors Fochno in west Wales. They supplied air at a fixed rate in ten runs per block and measured gas leaving the peat. |
| E3 | https://doi.org/10.1002/2015JG003289; Results and Figure 3a, p. 1651 | supports | For the S. magellanicum block, 2,972 bubbles had an estimated mean volume of 0.052 mL and a range of 0.0008–0.5233 mL. For S. pulchrum, 5,615 bubbles averaged 0.025 mL and ranged from 0.0008 to 0.3429 mL. Volumes were estimated from two imaged axes. |
| E4 | https://doi.org/10.1002/2015JG003289; Results and Figure 3b, pp. 1651–1652 | supports | Mean air release per 5 seconds was 2.30 mL (SD 1.14) for S. magellanicum and 1.65 mL (SD 0.60) for S. pulchrum. The release-frequency distributions contained 536 and 534 observations, respectively. The peat-free apparatus averaged 1.5 mL per 5 seconds. |
| E5 | https://doi.org/10.1002/2015JG003289; Results and Figure 4, p. 1652 | supports | With 3.23 mL as the pooled 90th-percentile cutoff, 20% of 349 time-series release events accounted for 36% of released air in the S. magellanicum block. In the S. pulchrum block, 2% of 446 events accounted for 4%. These counts refer specifically to the time-series analysis. |
| E6 | https://doi.org/10.1002/2015JG003289; Results and Figure 5, pp. 1652–1653 | supports | Average detectable porosity over the four slices was 23% for S. magellanicum and 22% for S. pulchrum. Imaging missed pores with cross-sectional areas below 0.004 mm². |
| E7 | https://doi.org/10.1002/2015JG003289; Results and Figure 5, pp. 1652–1653 | supports | The uppermost S. magellanicum slice contained more large pores than the three deeper slices. In the S. pulchrum block, small pores dominated the two shallower slices and the two deeper slices contained large openings. |

## Limits And Additional Notes

- Repeated runs characterize each block. The study used one field block per moss species.
- The experiment measured the transport of supplied air. Natural methane production and field emissions require separate evidence.
- The images and release time series do not link a particular pore to an individual release.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T180403Z-cors-fochno-wetland-peat-pore-structure-and-bubble-release
kind: record
repository: CultureBotAI/HabitatMech
title: Air-bubble release and pore arrangement in two Cors Fochno wetland peat samples
started_at: '2026-12-18T18:02:26.329361Z'
finished_at: '2026-12-18T18:04:03.081559Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the field compartment, experimental unit, laboratory
    air supply, image resolution and distinct analysis counts against the original
    paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two peat blocks with similar average detectable porosity differed in the
  depths of their large pores and the size and timing of air releases during repeated
  injections. Each moss contributed one field block.
source:
  git_revision: da46f04d9c8aa00bd24ec28b3907051e6baf1a48
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/peat.yaml
    sha256: 41d15f224148a736bf4973ca77d7e594a7e50c7208f9b631f43f5b41fb6550bc
    role: target
  - path: reviews/structured/20261218T031330Z-alaska-peat-core-temperature-and-signed-gas-yields/review.yaml
    sha256: f813830ae91fbc78df38196065866d20838aa60e09695c6c205e8b62cff255dd
    role: context
targets:
- target_id: habitatmech:GOLD.bcbbbfaedc
  label: wetland peat soil
  path: data/habitats/terrestrial/peat.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
scope:
  description: Physical transport of supplied air through raised-bog peat.
  selection: The GOLD record represents peat within wetland soils. Both monoliths
    came directly from the near-surface peat of a raised bog.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcbbbfaedc
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat.yaml
  locator: Native identity and source attestation
  summary: The GOLD record represents peat within wetland soils. Both monoliths came
    directly from the near-surface peat of a raised bog.
  snapshot_sha256: 41d15f224148a736bf4973ca77d7e594a7e50c7208f9b631f43f5b41fb6550bc
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Methods, pp. 1648–1649
  summary: Researchers took one near-surface peat block formed from each of two Sphagnum
    species at Cors Fochno in west Wales. They supplied air at a fixed rate in ten
    runs per block and measured gas leaving the peat.
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Results and Figure 3a, p. 1651
  summary: For the S. magellanicum block, 2,972 bubbles had an estimated mean volume
    of 0.052 mL and a range of 0.0008–0.5233 mL. For S. pulchrum, 5,615 bubbles averaged
    0.025 mL and ranged from 0.0008 to 0.3429 mL. Volumes were estimated from two
    imaged axes.
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Results and Figure 3b, pp. 1651–1652
  summary: Mean air release per 5 seconds was 2.30 mL (SD 1.14) for S. magellanicum
    and 1.65 mL (SD 0.60) for S. pulchrum. The release-frequency distributions contained
    536 and 534 observations, respectively. The peat-free apparatus averaged 1.5 mL
    per 5 seconds.
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Results and Figure 4, p. 1652
  summary: With 3.23 mL as the pooled 90th-percentile cutoff, 20% of 349 time-series
    release events accounted for 36% of released air in the S. magellanicum block.
    In the S. pulchrum block, 2% of 446 events accounted for 4%. These counts refer
    specifically to the time-series analysis.
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Results and Figure 5, pp. 1652–1653
  summary: Average detectable porosity over the four slices was 23% for S. magellanicum
    and 22% for S. pulchrum. Imaging missed pores with cross-sectional areas below
    0.004 mm².
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1002/2015JG003289
  locator: Results and Figure 5, pp. 1652–1653
  summary: The uppermost S. magellanicum slice contained more large pores than the
    three deeper slices. In the S. pulchrum block, small pores dominated the two shallower
    slices and the two deeper slices contained large openings.
  snapshot_sha256: ba243bf353380bf98f4407b11ce3e5f9bc341731ed08016d0b98a9c4de7b24f8
  accessed_at: '2026-12-18T18:04:03.081559Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/peat.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/cors-fochno-wetland-peat-pore-structure-and-bubble-release/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/cors-fochno-wetland-peat-pore-structure-and-bubble-release/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/cors-fochno-wetland-peat-pore-structure-and-bubble-release/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Air-bubble release and pore arrangement in two Cors Fochno wetland peat samples
  outcome: supported
  summary: Researchers took one near-surface peat block formed from each of two Sphagnum
    species at Cors Fochno in west Wales. They supplied air at a fixed rate in ten
    runs per block and measured gas leaving the peat. For the S. magellanicum block,
    2,972 bubbles had an estimated mean volume of 0.052 mL and a range of 0.0008–0.5233
    mL. For S. pulchrum, 5,615 bubbles averaged 0.025 mL and ranged from 0.0008 to
    0.3429 mL. Volumes were estimated from two imaged axes. Mean air release per 5
    seconds was 2.30 mL (SD 1.14) for S. magellanicum and 1.65 mL (SD 0.60) for S.
    pulchrum. The release-frequency distributions contained 536 and 534 observations,
    respectively. The peat-free apparatus averaged 1.5 mL per 5 seconds. With 3.23
    mL as the pooled 90th-percentile cutoff, 20% of 349 time-series release events
    accounted for 36% of released air in the S. magellanicum block. In the S. pulchrum
    block, 2% of 446 events accounted for 4%. These counts refer specifically to the
    time-series analysis. Average detectable porosity over the four slices was 23%
    for S. magellanicum and 22% for S. pulchrum. Imaging missed pores with cross-sectional
    areas below 0.004 mm². The uppermost S. magellanicum slice contained more large
    pores than the three deeper slices. In the S. pulchrum block, small pores dominated
    the two shallower slices and the two deeper slices contained large openings.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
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
  issue_key: cors-fochno-wetland-peat-pore-structure-and-bubble-release
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Wetland peat blocks from Cors Fochno have measured air-release and pore profiles
  description: Researchers took one near-surface peat block formed from each of two
    Sphagnum species at Cors Fochno in west Wales. They supplied air at a fixed rate
    in ten runs per block and measured gas leaving the peat. For the S. magellanicum
    block, 2,972 bubbles had an estimated mean volume of 0.052 mL and a range of 0.0008–0.5233
    mL. For S. pulchrum, 5,615 bubbles averaged 0.025 mL and ranged from 0.0008 to
    0.3429 mL. Volumes were estimated from two imaged axes. Mean air release per 5
    seconds was 2.30 mL (SD 1.14) for S. magellanicum and 1.65 mL (SD 0.60) for S.
    pulchrum. The release-frequency distributions contained 536 and 534 observations,
    respectively. The peat-free apparatus averaged 1.5 mL per 5 seconds. With 3.23
    mL as the pooled 90th-percentile cutoff, 20% of 349 time-series release events
    accounted for 36% of released air in the S. magellanicum block. In the S. pulchrum
    block, 2% of 446 events accounted for 4%. These counts refer specifically to the
    time-series analysis. Average detectable porosity over the four slices was 23%
    for S. magellanicum and 22% for S. pulchrum. Imaging missed pores with cross-sectional
    areas below 0.004 mm². The uppermost S. magellanicum slice contained more large
    pores than the three deeper slices. In the S. pulchrum block, small pores dominated
    the two shallower slices and the two deeper slices contained large openings.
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
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired peat-block observations for bubble transport and depth-resolved
    pore structure.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the two bubble counts and volume estimates in Figure 3 and its accompanying
    results.
  - Distinguish release-frequency observations in Figure 3 from time-series counts
    in Figure 4.
  - Check the four-slice comparison and image-detection limit in Figure 5 and retain
    all three existing studies.
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
    role: Authoritative study graph
limitations:
- Repeated runs characterize each block. The study used one field block per moss species.
- The experiment measured the transport of supplied air. Natural methane production
  and field emissions require separate evidence.
- The images and release time series do not link a particular pore to an individual
  release.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T031330Z-alaska-peat-core-temperature-and-signed-gas-yields
  relationship: follows_up
```
