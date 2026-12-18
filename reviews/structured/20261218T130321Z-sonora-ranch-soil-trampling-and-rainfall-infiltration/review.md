# Cattle trampling altered rainfall infiltration and runoff sediment from bare Sonora ranch soil

- Review: 20261218T130321Z-sonora-ranch-soil-trampling-and-rainfall-infiltration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T13:01:55.350617Z
- Finished UTC: 2026-12-18T13:03:21.172305Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Following experimental trampling on the bare ranch silty clay, higher stocking-intensity treatments had lower final infiltration under simulated rain. At moderate intensity the immediate before/after infiltration change was statistically inconclusive. The moderate treatment and untrampled control also had similar mean runoff sediment yields on the wetted halves, while their mean yields differed on dry soil.

## Scope And Provenance

Hydrologic responses of bare Sonora experimental ranch soil under simulated rain.

Selection: The native GOLD ranch agricultural soil record is sourced to Environmental &gt; Terrestrial &gt; Soil &gt; Ranch &gt; Agricultural land (5727). Sonora is an independent field example from the Texas Agricultural Experiment Station's cattle research ranch. The study soil had been protected from grazing for seven years before this manipulation. The existing San Joaquin graph describes spatial associations across cattle-use categories.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3e45594ee6dd9dd76a6f7ab8a6ab1dfca6ccc765.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.84791b320c | data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml | generated | ranch agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.84791b320c | The native validation passed. |

## Scientific And Domain Assessments

### Direct experimental effects of cattle trampling intensity on bare ranch soil

evidence: supported. Targets: habitatmech:GOLD.84791b320c.

Warren et al. studied bare Kavett silty clay at the Texas Agricultural Experiment Station near Sonora. The paddocks were on livestock research land and had been protected from grazing for seven years. Herbicide and drought left the trial soil without vegetation. Four trampling intensities (zero, 1×, 2× and 3× the moderate reference) each had three 110-m² paddocks. Half of each paddock was wetted before trampling. Five treatment dates were separated by 30 days; before and after the first, third and fifth dates the authors tested two 0.5-m² rainfall plots per moisture condition in each paddock. Mean gravimetric surface soil water content at trampling was 5.1% on dry halves and 25.2% on wetted halves. These are pre-trampling surface soil water measurements across the trial. Table 1. After trampling, the 45-minute infiltration rates for untrampled, 1× and 3× paddocks were 166, 132 and 101 mm/h on the dry halves and 160, 130 and 82 mm/h on the moist halves. Within each post-trampling column the three intensity groups have distinct Duncan letters (α = 0.05). Infiltration was calculated from applied rain minus measured runoff; table means were adjusted using each date's reference paddocks. Table 1. At 1×, 45-minute infiltration before and after trampling was 147 and 132 mm/h on dry halves, and 133 and 130 mm/h on moist halves. All four assigned the same within-row letter x. The within-paddock timing comparison is distinct from comparing the 1× and untrampled paddocks after trampling. Table 1. In the moist halves, the mean adjusted sediment yield across before- and after-trampling determinations was 2,007, 2,875 and 5,861 kg/ha at zero, 1× and 3× intensity. The zero and 1× means share Duncan group a, while 3× is in group c (α = 0.05). Yields scale the oven-dry mass of solids in runoff to the rainfall-plot area. Table 1. In the dry halves, mean adjusted sediment yields across before- and after-trampling determinations were 976, 2,827 and 4,788 kg/ha for zero, 1× and 3× intensity. Duncan groups a, b and c distinguish all three means (α = 0.05). These are simulated-rain plot yields.

## Findings

### F1: A prior spatial association with cattle use lacks a complementary controlled comparison of ranch-soil hydrology

minor / open / confirmed; issue key: sonora-ranch-soil-trampling-and-rainfall-infiltration.

The native GOLD ranch agricultural soil record is sourced to Environmental &gt; Terrestrial &gt; Soil &gt; Ranch &gt; Agricultural land (5727). Sonora is an independent field example from the Texas Agricultural Experiment Station's cattle research ranch. The study soil had been protected from grazing for seven years before this manipulation. The existing San Joaquin graph describes spatial associations across cattle-use categories.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Sonora controlled soil infiltration and runoff sediment comparison.

- Retain the three earlier native studies and all historical events.
- Verify assigned paddocks, moisture halves, nested rainfall plots and adjustment to controls.
- Verify the two distinct moderate-intensity nulls and the physical units of both responses.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.84791b320c; GOLD 5727 and the three previous graphs | supports | The native GOLD ranch agricultural soil record is sourced to Environmental &gt; Terrestrial &gt; Soil &gt; Ranch &gt; Agricultural land (5727). Sonora is an independent field example from the Texas Agricultural Experiment Station's cattle research ranch. The study soil had been protected from grazing for seven years before this manipulation. The existing San Joaquin graph describes spatial associations across cattle-use categories. |
| E2 | DOI:10.2307/3898755; Materials and Methods and Table 1, pp. 491–493 | supports | Following experimental trampling on the bare ranch silty clay, higher stocking-intensity treatments had lower final infiltration under simulated rain. At moderate intensity the immediate before/after infiltration change was statistically inconclusive. The moderate treatment and untrampled control also had similar mean runoff sediment yields on the wetted halves, while their mean yields differed on dry soil. The rainfall runs used bare Kavett silty clay, with no plant cover after herbicide treatment and summer drought. The 45-minute infiltration rates and runoff sediment yields describe imposed rain at that site. Before/after samples were pooled over three occasions. The authors adjusted responses using the date-specific controls. The paper reports replication without explicitly reporting random allocation. |
| E3 | reviews/structured/20261217T185440Z-california-working-ranch-soil-compost-addition/review.yaml; California ranch soil graph assessment | supports | The native GOLD ranch agricultural soil record is sourced to Environmental &gt; Terrestrial &gt; Soil &gt; Ranch &gt; Agricultural land (5727). Sonora is an independent field example from the Texas Agricultural Experiment Station's cattle research ranch. The study soil had been protected from grazing for seven years before this manipulation. The existing San Joaquin graph describes spatial associations across cattle-use categories. |

## Limits And Additional Notes

- The rainfall runs used bare Kavett silty clay, with no plant cover after herbicide treatment and summer drought. The 45-minute infiltration rates and runoff sediment yields describe imposed rain at that site. Before/after samples were pooled over three occasions. The authors adjusted responses using the date-specific controls. The paper reports replication without explicitly reporting random allocation.
- The Society for Range Management and University of Arizona provide the journal archive. Reuse rights for redistribution of the PDF were not established; the original stays local.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T130321Z-sonora-ranch-soil-trampling-and-rainfall-infiltration
kind: record
repository: CultureBotAI/HabitatMech
title: Cattle trampling altered rainfall infiltration and runoff sediment from bare
  Sonora ranch soil
started_at: '2026-12-18T13:01:55.350617Z'
finished_at: '2026-12-18T13:03:21.172305Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The published primary study was checked against its design,
    normalized Table 1 means, statistical letters and both physical endpoints. A second
    reader checked the assigned units and sediment means.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Following experimental trampling on the bare ranch silty clay, higher stocking-intensity
  treatments had lower final infiltration under simulated rain. At moderate intensity
  the immediate before/after infiltration change was statistically inconclusive. The
  moderate treatment and untrampled control also had similar mean runoff sediment
  yields on the wetted halves, while their mean yields differed on dry soil.
source:
  git_revision: 3e45594ee6dd9dd76a6f7ab8a6ab1dfca6ccc765
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
    sha256: aff440f34cfbf770bc8a90ab51af6e1f330d2b7e29d3f4f04e0fc8564697ca3a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T185440Z-california-working-ranch-soil-compost-addition/review.yaml
    sha256: 52c200b7505e16b934158bb44f75707ff4c0aed138cd4476ce3ac4aefe6260d4
    role: context
targets:
- target_id: habitatmech:GOLD.84791b320c
  label: ranch agricultural soil
  path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
scope:
  description: Hydrologic responses of bare Sonora experimental ranch soil under simulated
    rain.
  selection: The native GOLD ranch agricultural soil record is sourced to Environmental
    > Terrestrial > Soil > Ranch > Agricultural land (5727). Sonora is an independent
    field example from the Texas Agricultural Experiment Station's cattle research
    ranch. The study soil had been protected from grazing for seven years before this
    manipulation. The existing San Joaquin graph describes spatial associations across
    cattle-use categories.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.84791b320c
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.84791b320c
  locator: GOLD 5727 and the three previous graphs
  summary: The native GOLD ranch agricultural soil record is sourced to Environmental
    > Terrestrial > Soil > Ranch > Agricultural land (5727). Sonora is an independent
    field example from the Texas Agricultural Experiment Station's cattle research
    ranch. The study soil had been protected from grazing for seven years before this
    manipulation. The existing San Joaquin graph describes spatial associations across
    cattle-use categories.
  snapshot_sha256: aff440f34cfbf770bc8a90ab51af6e1f330d2b7e29d3f4f04e0fc8564697ca3a
  accessed_at: '2026-12-18T13:03:21.172305Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.2307/3898755
  locator: Materials and Methods and Table 1, pp. 491–493
  summary: Following experimental trampling on the bare ranch silty clay, higher stocking-intensity
    treatments had lower final infiltration under simulated rain. At moderate intensity
    the immediate before/after infiltration change was statistically inconclusive.
    The moderate treatment and untrampled control also had similar mean runoff sediment
    yields on the wetted halves, while their mean yields differed on dry soil. The
    rainfall runs used bare Kavett silty clay, with no plant cover after herbicide
    treatment and summer drought. The 45-minute infiltration rates and runoff sediment
    yields describe imposed rain at that site. Before/after samples were pooled over
    three occasions. The authors adjusted responses using the date-specific controls.
    The paper reports replication without explicitly reporting random allocation.
  snapshot_sha256: 03c8d57b23a1512729d9acd75d4c1df4e34621767859e544cf3a5427f2f87012
  accessed_at: '2026-12-18T13:03:21.172305Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T185440Z-california-working-ranch-soil-compost-addition/review.yaml
  locator: California ranch soil graph assessment
  summary: The native GOLD ranch agricultural soil record is sourced to Environmental
    > Terrestrial > Soil > Ranch > Agricultural land (5727). Sonora is an independent
    field example from the Texas Agricultural Experiment Station's cattle research
    ranch. The study soil had been protected from grazing for seven years before this
    manipulation. The existing San Joaquin graph describes spatial associations across
    cattle-use categories.
  snapshot_sha256: 52c200b7505e16b934158bb44f75707ff4c0aed138cd4476ce3ac4aefe6260d4
  accessed_at: '2026-12-18T13:03:21.172305Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sonora-ranch-soil-trampling-and-rainfall-infiltration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sonora-ranch-soil-trampling-and-rainfall-infiltration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/sonora-ranch-soil-trampling-and-rainfall-infiltration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct experimental effects of cattle trampling intensity on bare ranch soil
  outcome: supported
  summary: Warren et al. studied bare Kavett silty clay at the Texas Agricultural
    Experiment Station near Sonora. The paddocks were on livestock research land and
    had been protected from grazing for seven years. Herbicide and drought left the
    trial soil without vegetation. Four trampling intensities (zero, 1×, 2× and 3×
    the moderate reference) each had three 110-m² paddocks. Half of each paddock was
    wetted before trampling. Five treatment dates were separated by 30 days; before
    and after the first, third and fifth dates the authors tested two 0.5-m² rainfall
    plots per moisture condition in each paddock. Mean gravimetric surface soil water
    content at trampling was 5.1% on dry halves and 25.2% on wetted halves. These
    are pre-trampling surface soil water measurements across the trial. Table 1. After
    trampling, the 45-minute infiltration rates for untrampled, 1× and 3× paddocks
    were 166, 132 and 101 mm/h on the dry halves and 160, 130 and 82 mm/h on the moist
    halves. Within each post-trampling column the three intensity groups have distinct
    Duncan letters (α = 0.05). Infiltration was calculated from applied rain minus
    measured runoff; table means were adjusted using each date's reference paddocks.
    Table 1. At 1×, 45-minute infiltration before and after trampling was 147 and
    132 mm/h on dry halves, and 133 and 130 mm/h on moist halves. All four assigned
    the same within-row letter x. The within-paddock timing comparison is distinct
    from comparing the 1× and untrampled paddocks after trampling. Table 1. In the
    moist halves, the mean adjusted sediment yield across before- and after-trampling
    determinations was 2,007, 2,875 and 5,861 kg/ha at zero, 1× and 3× intensity.
    The zero and 1× means share Duncan group a, while 3× is in group c (α = 0.05).
    Yields scale the oven-dry mass of solids in runoff to the rainfall-plot area.
    Table 1. In the dry halves, mean adjusted sediment yields across before- and after-trampling
    determinations were 976, 2,827 and 4,788 kg/ha for zero, 1× and 3× intensity.
    Duncan groups a, b and c distinguish all three means (α = 0.05). These are simulated-rain
    plot yields.
  target_ids:
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: sonora-ranch-soil-trampling-and-rainfall-infiltration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A prior spatial association with cattle use lacks a complementary controlled
    comparison of ranch-soil hydrology
  description: The native GOLD ranch agricultural soil record is sourced to Environmental
    > Terrestrial > Soil > Ranch > Agricultural land (5727). Sonora is an independent
    field example from the Texas Agricultural Experiment Station's cattle research
    ranch. The study soil had been protected from grazing for seven years before this
    manipulation. The existing San Joaquin graph describes spatial associations across
    cattle-use categories.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Sonora controlled soil infiltration and runoff sediment
    comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the three earlier native studies and all historical events.
  - Verify assigned paddocks, moisture halves, nested rainfall plots and adjustment
    to controls.
  - Verify the two distinct moderate-intensity nulls and the physical units of both
    responses.
  target_ids:
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
limitations:
- The rainfall runs used bare Kavett silty clay, with no plant cover after herbicide
  treatment and summer drought. The 45-minute infiltration rates and runoff sediment
  yields describe imposed rain at that site. Before/after samples were pooled over
  three occasions. The authors adjusted responses using the date-specific controls.
  The paper reports replication without explicitly reporting random allocation.
- The Society for Range Management and University of Arizona provide the journal archive.
  Reuse rights for redistribution of the PDF were not established; the original stays
  local.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T185440Z-california-working-ranch-soil-compost-addition
  relationship: The prior review concerns California ranch soil and compost. The separate
    San Joaquin graph covers the field-use association.
```
