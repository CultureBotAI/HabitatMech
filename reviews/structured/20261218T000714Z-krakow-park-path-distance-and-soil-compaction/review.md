# Path distance and the depth of compacted soil in ten Kraków city parks

- Review: 20261218T000714Z-krakow-park-path-distance-and-soil-compaction
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T00:04:49.017939Z
- Finished UTC: 2026-12-18T00:07:14.389981Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks during July 2021. Each path contributed ten pairs of plots. The near plot began 10 cm from the path edge and its partner was 2 m farther from the near plot. The study also sampled ten urban forests. The penetrometer reached compacted soil at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther plots. The analysis of both parks and forests identified an interaction between distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis of parks and forests had P = 0.44.

## Scope And Provenance

Paired observations of urban park soil at two distances from footpaths in Kraków.

Selection: A soil located within a vegetated urban park (city park) subject to urban management, recreational foot traffic, and urban atmospheric deposition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 37e9019d8a22e0bc6905596eb56b88d779bd1602.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.046cccd783 | data/habitats/terrestrial/city_park.yaml | generated | city park soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.046cccd783 | The native validation passed. |

## Scientific And Domain Assessments

### Path distance and the depth of compacted soil in ten Kraków city parks

evidence: supported. Targets: habitatmech:GOLD.046cccd783.

Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks during July 2021. Each path contributed ten pairs of plots. The near plot began 10 cm from the path edge and its partner was 2 m farther from the near plot. The study also sampled ten urban forests. The penetrometer reached compacted soil at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther plots. The analysis of both parks and forests identified an interaction between distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis of parks and forests had P = 0.44. Soil from the upper 10 cm was collected in two of the ten plot pairs per park for chemical analysis. Mean pH was 6.2 near the path and 6.4 farther away. The reported park-specific comparison had P = 0.71.

## Findings

### F1: Path distance and the depth of compacted soil in ten Kraków city parks

minor / open / confirmed; issue key: krakow-park-path-distance-and-soil-compaction.

Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks during July 2021. Each path contributed ten pairs of plots. The near plot began 10 cm from the path edge and its partner was 2 m farther from the near plot. The study also sampled ten urban forests. The penetrometer reached compacted soil at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther plots. The analysis of both parks and forests identified an interaction between distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis of parks and forests had P = 0.44. Soil from the upper 10 cm was collected in two of the ten plot pairs per park for chemical analysis. Mean pH was 6.2 near the path and 6.4 farther away. The reported park-specific comparison had P = 0.71.

## Recommended Actions And Acceptance Checks

### ACT1

Add the study-specific comparisons and reference each measured endpoint.

- Match each comparison to its study group and corresponding evidence.
- Verify the native overlay, review provenance and regenerated record.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/city_park.yaml; Native identity and source attestation | supports | A soil located within a vegetated urban park (city park) subject to urban management, recreational foot traffic, and urban atmospheric deposition. |
| E2 | https://doi.org/10.3390/ijerph19095621; Sections 2.2 and 2.3 and Figure 1B | supports | Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks during July 2021. Each path contributed ten pairs of plots. The near plot began 10 cm from the path edge and its partner was 2 m farther from the near plot. The study also sampled ten urban forests. |
| E3 | https://doi.org/10.3390/ijerph19095621; Section 3.1 and Figure 2, park plots | supports | The penetrometer reached compacted soil at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther plots. The analysis of both parks and forests identified an interaction between distance and site type (F = 4.23, P ≤ 0.05). |
| E4 | https://doi.org/10.3390/ijerph19095621; Section 3.1 and Figure 2, park plots | supports | In the parks, the near and farther plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis of parks and forests had P = 0.44. |
| E5 | https://doi.org/10.3390/ijerph19095621; Sections 2.3 and 3.1, Figure 3, park plots | supports | Soil from the upper 10 cm was collected in two of the ten plot pairs per park for chemical analysis. Mean pH was 6.2 near the path and 6.4 farther away. The reported park-specific comparison had P = 0.71. |

## Limits And Additional Notes

- Depth is the upper boundary of the compacted layer. The study did not experimentally assign trampling or isolate the impact of path construction.
- One path in each park supplied ten pairs of plots for field measurements. Chemical analyses used two pairs per park.
- Only park means are attributed to the city-park habitat. The reported two-way ANOVA also included independent urban forest sites.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T000714Z-krakow-park-path-distance-and-soil-compaction
kind: record
repository: CultureBotAI/HabitatMech
title: Path distance and the depth of compacted soil in ten Kraków city parks
started_at: '2026-12-18T00:04:49.017939Z'
finished_at: '2026-12-18T00:07:14.389981Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original methods, statistical results, observation
    units and sampled material against the native habitat and its source attestation.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks
  during July 2021. Each path contributed ten pairs of plots. The near plot began
  10 cm from the path edge and its partner was 2 m farther from the near plot. The
  study also sampled ten urban forests. The penetrometer reached compacted soil at
  a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther
  plots. The analysis of both parks and forests identified an interaction between
  distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther
  plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis of
  parks and forests had P = 0.44.
source:
  git_revision: 37e9019d8a22e0bc6905596eb56b88d779bd1602
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/city_park.yaml
    sha256: 59cdc28ac284512091a5db0c35cbe51ac8605e75346e749698a77ad4de6633c9
    role: target
  - path: reviews/structured/20261217T103526Z-helsinki-lahti-city-park-microbial-biomass/review.yaml
    sha256: df746172fad41f715cb03f188214e45218c5ef82c665b7fd14505f9cc97996d2
    role: context
targets:
- target_id: habitatmech:GOLD.046cccd783
  label: city park soil
  path: data/habitats/terrestrial/city_park.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
scope:
  description: Paired observations of urban park soil at two distances from footpaths
    in Kraków.
  selection: A soil located within a vegetated urban park (city park) subject to urban
    management, recreational foot traffic, and urban atmospheric deposition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.046cccd783
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/city_park.yaml
  locator: Native identity and source attestation
  summary: A soil located within a vegetated urban park (city park) subject to urban
    management, recreational foot traffic, and urban atmospheric deposition.
  snapshot_sha256: 59cdc28ac284512091a5db0c35cbe51ac8605e75346e749698a77ad4de6633c9
  accessed_at: '2026-12-18T00:07:14.389981Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph19095621
  locator: Sections 2.2 and 2.3 and Figure 1B
  summary: Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks
    during July 2021. Each path contributed ten pairs of plots. The near plot began
    10 cm from the path edge and its partner was 2 m farther from the near plot. The
    study also sampled ten urban forests.
  snapshot_sha256: 8d39a9a0b49b01258c7ebb0c5980dd2848b1adb623a27204a40fee4d841f9934
  accessed_at: '2026-12-18T00:07:14.389981Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph19095621
  locator: Section 3.1 and Figure 2, park plots
  summary: The penetrometer reached compacted soil at a mean depth of 16.9 cm in near-path
    park plots and 24.8 cm in the paired farther plots. The analysis of both parks
    and forests identified an interaction between distance and site type (F = 4.23,
    P ≤ 0.05).
  snapshot_sha256: 8d39a9a0b49b01258c7ebb0c5980dd2848b1adb623a27204a40fee4d841f9934
  accessed_at: '2026-12-18T00:07:14.389981Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph19095621
  locator: Section 3.1 and Figure 2, park plots
  summary: In the parks, the near and farther plots both averaged 0.12 mS/cm. The
    distance main effect in the joint analysis of parks and forests had P = 0.44.
  snapshot_sha256: 8d39a9a0b49b01258c7ebb0c5980dd2848b1adb623a27204a40fee4d841f9934
  accessed_at: '2026-12-18T00:07:14.389981Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph19095621
  locator: Sections 2.3 and 3.1, Figure 3, park plots
  summary: Soil from the upper 10 cm was collected in two of the ten plot pairs per
    park for chemical analysis. Mean pH was 6.2 near the path and 6.4 farther away.
    The reported park-specific comparison had P = 0.71.
  snapshot_sha256: 8d39a9a0b49b01258c7ebb0c5980dd2848b1adb623a27204a40fee4d841f9934
  accessed_at: '2026-12-18T00:07:14.389981Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/city_park.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/krakow-park-path-distance-and-soil-compaction/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/krakow-park-path-distance-and-soil-compaction/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/krakow-park-path-distance-and-soil-compaction/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.046cccd783
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Path distance and the depth of compacted soil in ten Kraków city parks
  outcome: supported
  summary: Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków parks
    during July 2021. Each path contributed ten pairs of plots. The near plot began
    10 cm from the path edge and its partner was 2 m farther from the near plot. The
    study also sampled ten urban forests. The penetrometer reached compacted soil
    at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther
    plots. The analysis of both parks and forests identified an interaction between
    distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther
    plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis
    of parks and forests had P = 0.44. Soil from the upper 10 cm was collected in
    two of the ten plot pairs per park for chemical analysis. Mean pH was 6.2 near
    the path and 6.4 farther away. The reported park-specific comparison had P = 0.71.
  target_ids:
  - habitatmech:GOLD.046cccd783
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: krakow-park-path-distance-and-soil-compaction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Path distance and the depth of compacted soil in ten Kraków city parks
  description: Kostrakiewicz-Gierałt et al. sampled one path in each of ten Kraków
    parks during July 2021. Each path contributed ten pairs of plots. The near plot
    began 10 cm from the path edge and its partner was 2 m farther from the near plot.
    The study also sampled ten urban forests. The penetrometer reached compacted soil
    at a mean depth of 16.9 cm in near-path park plots and 24.8 cm in the paired farther
    plots. The analysis of both parks and forests identified an interaction between
    distance and site type (F = 4.23, P ≤ 0.05). In the parks, the near and farther
    plots both averaged 0.12 mS/cm. The distance main effect in the joint analysis
    of parks and forests had P = 0.44. Soil from the upper 10 cm was collected in
    two of the ten plot pairs per park for chemical analysis. Mean pH was 6.2 near
    the path and 6.4 farther away. The reported park-specific comparison had P = 0.71.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the study-specific comparisons and reference each measured endpoint.
  finding_ids:
  - F1
  acceptance_checks:
  - Match each comparison to its study group and corresponding evidence.
  - Verify the native overlay, review provenance and regenerated record.
  target_ids:
  - habitatmech:GOLD.046cccd783
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/city_park.yaml
    role: Authoritative study graph
limitations:
- Depth is the upper boundary of the compacted layer. The study did not experimentally
  assign trampling or isolate the impact of path construction.
- One path in each park supplied ten pairs of plots for field measurements. Chemical
  analyses used two pairs per park.
- Only park means are attributed to the city-park habitat. The reported two-way ANOVA
  also included independent urban forest sites.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T103526Z-helsinki-lahti-city-park-microbial-biomass
  relationship: The prior Finnish study stratified park soils by age and vegetation.
    The Kraków study supplies within-park measurements at paired positions along paths.
```
