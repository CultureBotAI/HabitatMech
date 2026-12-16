# Road-surface dirt before and after regenerative-air sweeping in Madison

- Review: 20261216T071701Z-madison-roadway-sweeping
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:09:55.251050Z
- Finished UTC: 2026-12-16T07:17:01.655844Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Table 7 reports a mean reduction in pavement dirt load of 25% and a median reduction of 29% across 21 paired observations. Individual observations ranged from a 3% increase to a 51% reduction.

## Scope And Provenance

In Madison, Wisconsin, the investigators sampled the asphalt surfaces of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air sweeping ran weekly during sampled periods from April 2003 to May 2004. The team collected curb-to-curb strips on three streets, dried and weighed the recovered particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile before and after each sweep. The interval between samples was typically 24–48 hours.

Selection: In Madison, Wisconsin, the investigators sampled the asphalt surfaces of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air sweeping ran weekly during sampled periods from April 2003 to May 2004.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:BACDIVE.1b4071cb1d | data/habitats/other/transportation_ways_roads.yaml | generated | roadway or transportation corridor |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:BACDIVE.1b4071cb1d | The original roadway record passed closed schema. |
| Strict baseline | passed | True | habitatmech:BACDIVE.1b4071cb1d | The target passed strict validation. |
| Candidate overlay | passed | True | habitatmech:BACDIVE.1b4071cb1d | The field graph passed validation. |
| Projected record | passed | True | habitatmech:BACDIVE.1b4071cb1d | Only the target changed in the projected corpus and the proposed record passed strict validation. |

## Scientific And Domain Assessments

### Road and adjoining surfaces

identity: supported. Targets: habitatmech:BACDIVE.1b4071cb1d.

The local road entity covers an operating paved road. The field study sampled the road surface itself.

### Repeated field treatment and direct surface sampling

evidence: supported. Targets: habitatmech:BACDIVE.1b4071cb1d.

The team collected curb-to-curb strips on three streets, dried and weighed the recovered particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile before and after each sweep. The interval between samples was typically 24–48 hours.

### Paired change and range

quantity: supported. Targets: habitatmech:BACDIVE.1b4071cb1d.

Table 7 reports a mean reduction in pavement dirt load of 25% and a median reduction of 29% across 21 paired observations. Individual observations ranged from a 3% increase to a 51% reduction.

### Sampling geography and the existing citation

scope: supported. Targets: habitatmech:BACDIVE.1b4071cb1d.

The 21 observations are repeated before-and-after comparisons in one basin. The three sampled streets contributed to each basin estimate. The survey covered the full pavement width, including the center beyond the sweeper path. Rain delayed or cancelled some collections. The percentage change describes available pavement material rather than downstream sediment delivery. The 76% change reported elsewhere compares the calibration and treatment phases and is a different estimate. Other machines operated at different sites or times. The BacDive source has two historical STRAIN assertions. The underlying descriptions identify roadside soil in Xinjiang and Seoul. This graph concerns a separate measured example on pavement in Madison. The inherited definition-note citation requires separate review.

## Findings

### F1: Road-surface dirt before and after regenerative-air sweeping in Madison

minor / open / confirmed; issue key: madison-roadway-sweeping-surface-dirt.

In Madison, Wisconsin, the investigators sampled the asphalt surfaces of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air sweeping ran weekly during sampled periods from April 2003 to May 2004. The team collected curb-to-curb strips on three streets, dried and weighed the recovered particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile before and after each sweep. The interval between samples was typically 24–48 hours.

## Recommended Actions And Acceptance Checks

### A1

Add the Madison pavement comparison with matched street sampling and source-specific bounds.

- Retain all existing mapping, synonym, strain and event information.
- Inspect the forced canary, then check closed and strict records, evidence and history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/transportation_ways_roads.yaml; Reviewed BacDive roadway owner | supports | Road and roadside scope under the road parent. The initial record contains four historic events and two distinct STRAIN assertions. |
| E2 | data/raw/bacdive_isolation_sources.tsv; Transportation-ways-Roads source row | supports | Two strain assertions from the named BacDive category. This source provides no link to Madison. |
| E3 | https://doi.org/10.3133/sir20075156; Methods, Tables 1–2 and field setting | supports | In Madison, Wisconsin, the investigators sampled the asphalt surfaces of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air sweeping ran weekly during sampled periods from April 2003 to May 2004. |
| E4 | https://doi.org/10.3133/sir20075156; Weekly Street-Sweeper Performance and Table 7, p. 18 | supports | The team collected curb-to-curb strips on three streets, dried and weighed the recovered particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile before and after each sweep. The interval between samples was typically 24–48 hours. Table 7 reports a mean reduction in pavement dirt load of 25% and a median reduction of 29% across 21 paired observations. Individual observations ranged from a 3% increase to a 51% reduction. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/28588565/; Inherited note reference, article and abstract | supports | Torres-Farradá et al. studied fungi from decayed wood. The two authoritative notes attribute pavement evidence to this citation. Correction belongs to a separate review. |

## Limits And Additional Notes

- The 21 observations are repeated before-and-after comparisons in one basin. The three sampled streets contributed to each basin estimate.
- The survey covered the full pavement width, including the center beyond the sweeper path. Rain delayed or cancelled some collections. The percentage change describes available pavement material rather than downstream sediment delivery.
- The 76% change reported elsewhere compares the calibration and treatment phases and is a different estimate. Other machines operated at different sites or times.
- The BacDive source has two historical STRAIN assertions. The underlying descriptions identify roadside soil in Xinjiang and Seoul. This graph concerns a separate measured example on pavement in Madison. The inherited definition-note citation requires separate review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T071701Z-madison-roadway-sweeping
kind: record
repository: CultureBotAI/HabitatMech
title: Road-surface dirt before and after regenerative-air sweeping in Madison
started_at: '2026-12-16T07:09:55.251050Z'
finished_at: '2026-12-16T07:17:01.655844Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/engineered/road.yaml
    sha256: 2b532c6a6d8ba2fe1fce692f5344eebdf49d6c88f0cf34140965f9008c976e87
    role: context
  - path: data/habitats/other/transportation_ways_roads.yaml
    sha256: 2fca283417b0b12f124b00d9656427ab453fbcb0f77e4a55d351667efade4a29
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
targets:
- target_id: habitatmech:BACDIVE.1b4071cb1d
  path: data/habitats/other/transportation_ways_roads.yaml
  kind: generated
  label: roadway or transportation corridor
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/transportation_ways_roads.yaml
    role: Authoritative causal graph for the BacDive roadway owner
scope:
  description: In Madison, Wisconsin, the investigators sampled the asphalt surfaces
    of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air
    sweeping ran weekly during sampled periods from April 2003 to May 2004. The team
    collected curb-to-curb strips on three streets, dried and weighed the recovered
    particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile
    before and after each sweep. The interval between samples was typically 24–48
    hours.
  selection: In Madison, Wisconsin, the investigators sampled the asphalt surfaces
    of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air
    sweeping ran weekly during sampled periods from April 2003 to May 2004.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
summary: Table 7 reports a mean reduction in pavement dirt load of 25% and a median
  reduction of 29% across 21 paired observations. Individual observations ranged from
  a 3% increase to a 51% reduction.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/other/transportation_ways_roads.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  summary: The original roadway record passed closed schema.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/other/transportation_ways_roads.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  summary: The target passed strict validation.
- check_id: C3
  name: Candidate overlay
  command: just validate-causal .temp/madison-roadway-sweeping/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  summary: The field graph passed validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/madison-roadway-sweeping/transportation_ways_roads.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  summary: Only the target changed in the projected corpus and the proposed record
    passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/transportation_ways_roads.yaml
  locator: Reviewed BacDive roadway owner
  summary: Road and roadside scope under the road parent. The initial record contains
    four historic events and two distinct STRAIN assertions.
  support: supports
  accessed_at: '2026-12-16T07:17:01.652966Z'
  snapshot_sha256: 2fca283417b0b12f124b00d9656427ab453fbcb0f77e4a55d351667efade4a29
- evidence_id: E2
  kind: database
  reference: data/raw/bacdive_isolation_sources.tsv
  locator: Transportation-ways-Roads source row
  summary: Two strain assertions from the named BacDive category. This source provides
    no link to Madison.
  support: supports
  accessed_at: '2026-12-16T07:17:01.652966Z'
  snapshot_sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3133/sir20075156
  locator: Methods, Tables 1–2 and field setting
  summary: In Madison, Wisconsin, the investigators sampled the asphalt surfaces of
    Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air
    sweeping ran weekly during sampled periods from April 2003 to May 2004.
  support: supports
  accessed_at: '2026-12-16T07:17:01.652966Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3133/sir20075156
  locator: Weekly Street-Sweeper Performance and Table 7, p. 18
  summary: The team collected curb-to-curb strips on three streets, dried and weighed
    the recovered particles, and estimated a basin-wide pavement dirt load in pounds
    per curb-mile before and after each sweep. The interval between samples was typically
    24–48 hours. Table 7 reports a mean reduction in pavement dirt load of 25% and
    a median reduction of 29% across 21 paired observations. Individual observations
    ranged from a 3% increase to a 51% reduction.
  support: supports
  accessed_at: '2026-12-16T07:17:01.652966Z'
- evidence_id: E5
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/28588565/
  locator: Inherited note reference, article and abstract
  summary: Torres-Farradá et al. studied fungi from decayed wood. The two authoritative
    notes attribute pavement evidence to this citation. Correction belongs to a separate
    review.
  support: supports
  accessed_at: '2026-12-16T07:17:01.652966Z'
assessments:
- assessment_id: A1
  area: identity
  topic: Road and adjoining surfaces
  outcome: supported
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The local road entity covers an operating paved road. The field study sampled
    the road surface itself.
- assessment_id: A2
  area: evidence
  topic: Repeated field treatment and direct surface sampling
  outcome: supported
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  evidence_ids:
  - E3
  - E4
  summary: The team collected curb-to-curb strips on three streets, dried and weighed
    the recovered particles, and estimated a basin-wide pavement dirt load in pounds
    per curb-mile before and after each sweep. The interval between samples was typically
    24–48 hours.
- assessment_id: A3
  area: quantity
  topic: Paired change and range
  outcome: supported
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  evidence_ids:
  - E4
  summary: Table 7 reports a mean reduction in pavement dirt load of 25% and a median
    reduction of 29% across 21 paired observations. Individual observations ranged
    from a 3% increase to a 51% reduction.
- assessment_id: A4
  area: scope
  topic: Sampling geography and the existing citation
  outcome: supported
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  summary: The 21 observations are repeated before-and-after comparisons in one basin.
    The three sampled streets contributed to each basin estimate. The survey covered
    the full pavement width, including the center beyond the sweeper path. Rain delayed
    or cancelled some collections. The percentage change describes available pavement
    material rather than downstream sediment delivery. The 76% change reported elsewhere
    compares the calibration and treatment phases and is a different estimate. Other
    machines operated at different sites or times. The BacDive source has two historical
    STRAIN assertions. The underlying descriptions identify roadside soil in Xinjiang
    and Seoul. This graph concerns a separate measured example on pavement in Madison.
    The inherited definition-note citation requires separate review.
findings:
- finding_id: F1
  issue_key: madison-roadway-sweeping-surface-dirt
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Road-surface dirt before and after regenerative-air sweeping in Madison
  description: In Madison, Wisconsin, the investigators sampled the asphalt surfaces
    of Manor Green, Aspen and Teal in one residential drainage basin. Regenerative-air
    sweeping ran weekly during sampled periods from April 2003 to May 2004. The team
    collected curb-to-curb strips on three streets, dried and weighed the recovered
    particles, and estimated a basin-wide pavement dirt load in pounds per curb-mile
    before and after each sweep. The interval between samples was typically 24–48
    hours.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/transportation_ways_roads.yaml
    role: Authoritative causal graph for the BacDive roadway owner
actions:
- action_id: A1
  description: Add the Madison pavement comparison with matched street sampling and
    source-specific bounds.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:BACDIVE.1b4071cb1d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/transportation_ways_roads.yaml
    role: Authoritative causal graph for the BacDive roadway owner
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Retain all existing mapping, synonym, strain and event information.
  - Inspect the forced canary, then check closed and strict records, evidence and
    history.
related_reviews: []
limitations:
- The 21 observations are repeated before-and-after comparisons in one basin. The
  three sampled streets contributed to each basin estimate.
- The survey covered the full pavement width, including the center beyond the sweeper
  path. Rain delayed or cancelled some collections. The percentage change describes
  available pavement material rather than downstream sediment delivery.
- The 76% change reported elsewhere compares the calibration and treatment phases
  and is a different estimate. Other machines operated at different sites or times.
- The BacDive source has two historical STRAIN assertions. The underlying descriptions
  identify roadside soil in Xinjiang and Seoul. This graph concerns a separate measured
  example on pavement in Madison. The inherited definition-note citation requires
  separate review.
```
