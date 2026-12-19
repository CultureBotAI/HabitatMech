# Review carbon release during repeated drying and wetting of Elk Creek chaparral soil

- Review: 20261219T021547Z-elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:13:56.396882Z
- Finished UTC: 2026-12-19T02:15:47.744255Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four-week wetting intervals produced larger respiration pulses than two-week intervals. Cumulative CO₂-C was similar across schedules and higher than in the constant 60% water-holding capacity control.

## Scope And Provenance

Soil carbon release under repeated drying and wetting in chaparral topsoil from the Elk Creek watershed.

Selection: The investigators sampled the upper 10 cm of a native chamise stand. Its soil matches the GOLD chaparral soil path.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d5c61baf4d4a02d791f53cb221da5a1f9174db43.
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

### Pulse and cumulative soil respiration under controlled rewetting

evidence: supported. Targets: habitatmech:GOLD.0d8c6b3ef1.

Miller et al., §3.2.1, Figure 2 and Discussion. The larger pulses at four-week intervals did not produce a significant difference in cumulative CO₂-C between the two cycling schedules without added litter. Both schedules released 50–60% more CO₂-C over 16 weeks than soil kept at 60% water-holding capacity. The authors give approximately 1,540 and 2,295 µg CO₂-C per g soil for the constant 60% and two-week treatments respectively. Cumulative release was derived from repeated headspace measurements. Miller et al., §2.2.1, §3.2.1 and Figure 2 inset. The fixed 8% and 16% water-holding capacity controls were chosen to match expected mean moisture for the four- and two-week cycles respectively. Observed mass changes instead gave estimated means of 13% and 26%. The cycling treatments released 2.2–3.7 times the cumulative CO₂-C predicted from the constant-water relationship at the corresponding mean moisture. The measured constant-60% arm supplies a separate direct comparison.

## Findings

### F1: The chaparral soil record lacks the controlled repeated-wetting respiration experiment

minor / open / confirmed; issue key: elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization.

The first-rain graph reports observed soil water and soluble carbon pools. Separate Elk Creek measurements isolate the effect of cycling soil moisture on whole-soil respiration and distinguish pulse size from cumulative release.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Elk Creek whole-soil respiration experiment with pulse magnitude, integrated carbon release and the final litter response.

- Preserve the four previous graphs, native material identity, and event history.
- Distinguish the directly measured moist control from the moisture-based predictions and the two sampling windows.
- Retain the frequency null, final litter contrast and dry-mass basis.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.0d8c6b3ef1; Native chaparral soil and four existing experiments | supports | The frozen GOLD soil path names the chaparral habitat. The earlier first-rain comparison measured water and extractable organic pools. |
| E2 | DOI:10.1016/j.soilbio.2005.03.021; Original pp. 2196–2201, §§2.1–3.3.2, Figures 1–2 and Table 1 (selected numerical transcription) | supports | Miller et al., §§2.2 and 3.2.1 and Figure 1. During 16 weeks, unamended soil was rewetted from 4% to 60% of water-holding capacity at two- or four-week intervals. CO₂ release peaked within 24 hours of wetting. The four-week interval produced approximately twice the peak respiration rate of the two-week interval. Rates during the dry intervals showed no detectable difference between the schedules. The repeated gas readings came from the same soil portions. Miller et al., §3.2.1, Figure 2 and Discussion. The larger pulses at four-week intervals did not produce a significant difference in cumulative CO₂-C between the two cycling schedules without added litter. Both schedules released 50–60% more CO₂-C over 16 weeks than soil kept at 60% water-holding capacity. The authors give approximately 1,540 and 2,295 µg CO₂-C per g soil for the constant 60% and two-week treatments respectively. Cumulative release was derived from repeated headspace measurements. |
| E3 | DOI:10.1016/j.soilbio.2005.03.021; Figure 2 inset, §3.2.1, Table 1 and §3.3.2 | supports | Miller et al., §2.2.1, §3.2.1 and Figure 2 inset. The fixed 8% and 16% water-holding capacity controls were chosen to match expected mean moisture for the four- and two-week cycles respectively. Observed mass changes instead gave estimated means of 13% and 26%. The cycling treatments released 2.2–3.7 times the cumulative CO₂-C predicted from the constant-water relationship at the corresponding mean moisture. The measured constant-60% arm supplies a separate direct comparison. Miller et al., §§2.3 and 3.3.2 and Table 1, p. 2201. After 16 weeks of cycling, the rewet soils spent nine more weeks at 4% water-holding capacity. Their cumulative 25-week CO₂-C was 2,779.5 ± 219.2 and 2,622.6 ± 122.5 µg C per g soil without litter in the four- and two-week groups. At two weeks, adding native chamise litter increased the cumulative amount to 4,167.7 ± 183.8 (different letters, P &lt; 0.05). In the fixed 4% group the means were 154.9 ± 1.6 and 156.0 ± 4.5 without and with litter; the table marks no litter difference. Means ± SE, four portions per final treatment. The 12–18% of starting soil carbon in the final budget comprises CO₂ plus dissolved organic carbon, with over 90% supplied by respiration. |
| E4 | DOI:10.1016/j.soilbio.2005.03.021; Publisher article metadata, title, DOI and PII S0038-0717(05)00148-3 | supports | The publisher identifies the article by Miller and colleagues. The investigator-posted complete article supplies the data. |

## Limits And Additional Notes

- The study names one original field stand and gives laboratory portions as replicates.
- The 2.2–3.7-fold ratio uses an interpolated moisture comparator. The final 12–18% carbon budget includes dissolved carbon as well as respiration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T021547Z-elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Review carbon release during repeated drying and wetting of Elk Creek chaparral
  soil
started_at: '2026-12-19T02:13:56.396882Z'
finished_at: '2026-12-19T02:15:47.744255Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked an investigator-posted copy of the primary article,
    its table and captions against the publisher metadata and independently read the
    observed versus predicted moisture comparisons.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four-week wetting intervals produced larger respiration pulses than two-week
  intervals. Cumulative CO₂-C was similar across schedules and higher than in the
  constant 60% water-holding capacity control.
source:
  git_revision: d5c61baf4d4a02d791f53cb221da5a1f9174db43
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/chaparral.yaml
    sha256: 9c6eeb063d7cc1b62a2a87b4803f6e00ff4675fa3192f7944120a355dcfc2769
    role: target
  - path: reviews/structured/20261217T111619Z-holy-fire-soil-enzyme-and-fungal-marker-measurements/review.yaml
    sha256: 7de358022a6396be5107f9a9ac6aaea068eb8fb47a5abdbd7cf901be0cefee7a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Soil carbon release under repeated drying and wetting in chaparral
    topsoil from the Elk Creek watershed.
  selection: The investigators sampled the upper 10 cm of a native chamise stand.
    Its soil matches the GOLD chaparral soil path.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.0d8c6b3ef1
  locator: Native chaparral soil and four existing experiments
  summary: The frozen GOLD soil path names the chaparral habitat. The earlier first-rain
    comparison measured water and extractable organic pools.
  snapshot_sha256: 9c6eeb063d7cc1b62a2a87b4803f6e00ff4675fa3192f7944120a355dcfc2769
  accessed_at: '2026-12-19T02:15:47.744255Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2005.03.021
  locator: Original pp. 2196–2201, §§2.1–3.3.2, Figures 1–2 and Table 1 (selected
    numerical transcription)
  summary: Miller et al., §§2.2 and 3.2.1 and Figure 1. During 16 weeks, unamended
    soil was rewetted from 4% to 60% of water-holding capacity at two- or four-week
    intervals. CO₂ release peaked within 24 hours of wetting. The four-week interval
    produced approximately twice the peak respiration rate of the two-week interval.
    Rates during the dry intervals showed no detectable difference between the schedules.
    The repeated gas readings came from the same soil portions. Miller et al., §3.2.1,
    Figure 2 and Discussion. The larger pulses at four-week intervals did not produce
    a significant difference in cumulative CO₂-C between the two cycling schedules
    without added litter. Both schedules released 50–60% more CO₂-C over 16 weeks
    than soil kept at 60% water-holding capacity. The authors give approximately 1,540
    and 2,295 µg CO₂-C per g soil for the constant 60% and two-week treatments respectively.
    Cumulative release was derived from repeated headspace measurements.
  snapshot_sha256: 51bc94c94c8e44cec7f561597c08a6043884c69c502e92c2d567a4bb04e0780c
  accessed_at: '2026-12-19T02:15:47.744255Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2005.03.021
  locator: Figure 2 inset, §3.2.1, Table 1 and §3.3.2
  summary: Miller et al., §2.2.1, §3.2.1 and Figure 2 inset. The fixed 8% and 16%
    water-holding capacity controls were chosen to match expected mean moisture for
    the four- and two-week cycles respectively. Observed mass changes instead gave
    estimated means of 13% and 26%. The cycling treatments released 2.2–3.7 times
    the cumulative CO₂-C predicted from the constant-water relationship at the corresponding
    mean moisture. The measured constant-60% arm supplies a separate direct comparison.
    Miller et al., §§2.3 and 3.3.2 and Table 1, p. 2201. After 16 weeks of cycling,
    the rewet soils spent nine more weeks at 4% water-holding capacity. Their cumulative
    25-week CO₂-C was 2,779.5 ± 219.2 and 2,622.6 ± 122.5 µg C per g soil without
    litter in the four- and two-week groups. At two weeks, adding native chamise litter
    increased the cumulative amount to 4,167.7 ± 183.8 (different letters, P < 0.05).
    In the fixed 4% group the means were 154.9 ± 1.6 and 156.0 ± 4.5 without and with
    litter; the table marks no litter difference. Means ± SE, four portions per final
    treatment. The 12–18% of starting soil carbon in the final budget comprises CO₂
    plus dissolved organic carbon, with over 90% supplied by respiration.
  snapshot_sha256: 51bc94c94c8e44cec7f561597c08a6043884c69c502e92c2d567a4bb04e0780c
  accessed_at: '2026-12-19T02:15:47.744255Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1016/j.soilbio.2005.03.021
  locator: Publisher article metadata, title, DOI and PII S0038-0717(05)00148-3
  summary: The publisher identifies the article by Miller and colleagues. The investigator-posted
    complete article supplies the data.
  snapshot_sha256: e9f1192013cc23abdf117e400788b9e52e513521dc22c1b58744168642413d7d
  accessed_at: '2026-12-19T02:15:47.744255Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elk-creek-chaparral/.temp/elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elk-creek-chaparral/.temp/elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-elk-creek-chaparral/.temp/elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization/projected.tsv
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
  topic: Pulse and cumulative soil respiration under controlled rewetting
  outcome: supported
  summary: Miller et al., §3.2.1, Figure 2 and Discussion. The larger pulses at four-week
    intervals did not produce a significant difference in cumulative CO₂-C between
    the two cycling schedules without added litter. Both schedules released 50–60%
    more CO₂-C over 16 weeks than soil kept at 60% water-holding capacity. The authors
    give approximately 1,540 and 2,295 µg CO₂-C per g soil for the constant 60% and
    two-week treatments respectively. Cumulative release was derived from repeated
    headspace measurements. Miller et al., §2.2.1, §3.2.1 and Figure 2 inset. The
    fixed 8% and 16% water-holding capacity controls were chosen to match expected
    mean moisture for the four- and two-week cycles respectively. Observed mass changes
    instead gave estimated means of 13% and 26%. The cycling treatments released 2.2–3.7
    times the cumulative CO₂-C predicted from the constant-water relationship at the
    corresponding mean moisture. The measured constant-60% arm supplies a separate
    direct comparison.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: elk-creek-chaparral-soil-drying-rewetting-and-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The chaparral soil record lacks the controlled repeated-wetting respiration
    experiment
  description: The first-rain graph reports observed soil water and soluble carbon
    pools. Separate Elk Creek measurements isolate the effect of cycling soil moisture
    on whole-soil respiration and distinguish pulse size from cumulative release.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Elk Creek whole-soil respiration experiment with pulse magnitude,
    integrated carbon release and the final litter response.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four previous graphs, native material identity, and event history.
  - Distinguish the directly measured moist control from the moisture-based predictions
    and the two sampling windows.
  - Retain the frequency null, final litter contrast and dry-mass basis.
  target_ids:
  - habitatmech:GOLD.0d8c6b3ef1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/chaparral.yaml
    role: Authoritative study graph
limitations:
- The study names one original field stand and gives laboratory portions as replicates.
- The 2.2–3.7-fold ratio uses an interpolated moisture comparator. The final 12–18%
  carbon budget includes dissolved carbon as well as respiration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111619Z-holy-fire-soil-enzyme-and-fungal-marker-measurements
  relationship: The previous review classified separate Holy Fire enzyme and fungal-marker
    endpoints.
```
