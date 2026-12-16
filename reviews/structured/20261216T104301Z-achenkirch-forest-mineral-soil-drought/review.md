# Drying and rewetting of forest mineral soil after throughfall exclusion

- Review: 20261216T104301Z-achenkirch-forest-mineral-soil-drought
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:40:44.844972Z
- Finished UTC: 2026-12-16T10:43:01.539980Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Excluding throughfall for 25 days dried the upper mineral soil in two summers. After the roofs were removed, water content recovered faster in the year with heavy rain.

## Scope And Provenance

In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher and colleagues excluded throughfall beneath three roofs for 25 days in each of two summers. The experiment included control, warmed, roofed and combined treatments. Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral soil.

Selection: The GOLD habitat is a mineral horizon within a forest profile. The Austrian field study placed its probes at known depths within that compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f876b2a17e | data/habitats/terrestrial/forest_soil__c37a0f5c.yaml | generated | forest soil mineral horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f876b2a17e | The native validation passed. |

## Scientific And Domain Assessments

### Measured moisture response in a forest mineral horizon to throughfall exclusion and subsequent rainfall

evidence: supported. Targets: habitatmech:GOLD.f876b2a17e.

In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher and colleagues excluded throughfall beneath three roofs for 25 days in each of two summers. The experiment included control, warmed, roofed and combined treatments. Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral soil. During roof closure, water content at 5 cm mineral soil depth fell gradually. The authors report minima under the roofs of 33% by volume in 2008 and 27% in 2009. At 15 cm they observed a similar response, generally at higher water contents. The minima describe the roof treatments and are not separately reported means for every treatment combination. In 2008 heavy rain two days after the roof panels came off was followed by rapid moisture recovery at 5 cm mineral soil depth. Rainfall after panel removal was less intense in 2009 and moisture returned more slowly to the control levels (Figure 2). The water probes sampled the mineral soil directly. Carbon dioxide measured at the forest floor combined contributions from multiple depths and sources, so that flux cannot be attributed to the mineral horizon alone.

## Findings

### F1: The Achenkirch roof experiment directly measured drying and rewetting in forest mineral soil

minor / open / confirmed; issue key: achenkirch-forest-mineral-soil-drought.

In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher and colleagues excluded throughfall beneath three roofs for 25 days in each of two summers. The experiment included control, warmed, roofed and combined treatments. Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral soil. During roof closure, water content at 5 cm mineral soil depth fell gradually. The authors report minima under the roofs of 33% by volume in 2008 and 27% in 2009. At 15 cm they observed a similar response, generally at higher water contents. The minima describe the roof treatments and are not separately reported means for every treatment combination. In 2008 heavy rain two days after the roof panels came off was followed by rapid moisture recovery at 5 cm mineral soil depth. Rainfall after panel removal was less intense in 2009 and moisture returned more slowly to the control levels (Figure 2). The water probes sampled the mineral soil directly. Carbon dioxide measured at the forest floor combined contributions from multiple depths and sources, so that flux cannot be attributed to the mineral horizon alone.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two summer throughfall exclusions and the observed differences in mineral-soil rewetting after removal of the roofs.

- Verify the roof interval and exact sensor depths against the field methods.
- Check the two minima and the timing of post-treatment rainfall and moisture recovery against the Results and Figure 2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__c37a0f5c.yaml; Native identity and source attestation | supports | The GOLD habitat is a mineral horizon within a forest profile. The Austrian field study placed its probes at known depths within that compartment. |
| E2 | https://doi.org/10.1111/j.1365-2486.2012.02696.x; Experimental design, methods for soil moisture, soil microclimate results, Figure 2 and supporting Figure S1. | supports | The authors placed moisture probes directly in the mineral soil and report its response during and after two summer roof treatments. |

## Limits And Additional Notes

- The water probes sampled the mineral soil directly. Carbon dioxide measured at the forest floor combined contributions from multiple depths and sources, so that flux cannot be attributed to the mineral horizon alone.
- The rainfall after roof removal occurred naturally and differed between years. Those year-to-year observations do not isolate rainfall intensity from other differences.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T104301Z-achenkirch-forest-mineral-soil-drought
kind: record
repository: CultureBotAI/HabitatMech
title: Drying and rewetting of forest mineral soil after throughfall exclusion
started_at: '2026-12-16T10:40:44.844972Z'
finished_at: '2026-12-16T10:43:01.539980Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original field paper and compared the sensor depths
    and post-roof rainfall sequence with the spatial scope of the soil-surface respiration
    measurements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Excluding throughfall for 25 days dried the upper mineral soil in two summers.
  After the roofs were removed, water content recovered faster in the year with heavy
  rain.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
    sha256: c7727905b940c89cfcf9009cbb8a37a3d91fa6c641eb1331e2127358b542ffcc
    role: target
  - path: reviews/structured/20261212T090306Z-forest-soil--c37a0f5c-fanin-applied-assessment/review.yaml
    sha256: caddb8c449ccb88a1e14dc0f5a65bb2600e4527e1458d6b37e19d36fc66f3297
    role: context
targets:
- target_id: habitatmech:GOLD.f876b2a17e
  label: forest soil mineral horizon
  path: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
scope:
  description: In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher
    and colleagues excluded throughfall beneath three roofs for 25 days in each of
    two summers. The experiment included control, warmed, roofed and combined treatments.
    Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral
    soil.
  selection: The GOLD habitat is a mineral horizon within a forest profile. The Austrian
    field study placed its probes at known depths within that compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f876b2a17e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  locator: Native identity and source attestation
  summary: The GOLD habitat is a mineral horizon within a forest profile. The Austrian
    field study placed its probes at known depths within that compartment.
  snapshot_sha256: c7727905b940c89cfcf9009cbb8a37a3d91fa6c641eb1331e2127358b542ffcc
  accessed_at: '2026-12-16T10:43:01.539980Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2012.02696.x
  locator: Experimental design, methods for soil moisture, soil microclimate results,
    Figure 2 and supporting Figure S1.
  summary: The authors placed moisture probes directly in the mineral soil and report
    its response during and after two summer roof treatments.
  snapshot_sha256: 748dfa9933884700ab2b703d792a56d83318d4f4979772d98ad3503f4549a8ca
  accessed_at: '2026-12-16T10:43:01.539980Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__c37a0f5c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/achenkirch-forest-mineral-soil-drought/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/achenkirch-forest-mineral-soil-drought/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post12-wetland-materials/.temp/achenkirch-forest-mineral-soil-drought/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured moisture response in a forest mineral horizon to throughfall exclusion
    and subsequent rainfall
  outcome: supported
  summary: In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher
    and colleagues excluded throughfall beneath three roofs for 25 days in each of
    two summers. The experiment included control, warmed, roofed and combined treatments.
    Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral
    soil. During roof closure, water content at 5 cm mineral soil depth fell gradually.
    The authors report minima under the roofs of 33% by volume in 2008 and 27% in
    2009. At 15 cm they observed a similar response, generally at higher water contents.
    The minima describe the roof treatments and are not separately reported means
    for every treatment combination. In 2008 heavy rain two days after the roof panels
    came off was followed by rapid moisture recovery at 5 cm mineral soil depth. Rainfall
    after panel removal was less intense in 2009 and moisture returned more slowly
    to the control levels (Figure 2). The water probes sampled the mineral soil directly.
    Carbon dioxide measured at the forest floor combined contributions from multiple
    depths and sources, so that flux cannot be attributed to the mineral horizon alone.
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: achenkirch-forest-mineral-soil-drought
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Achenkirch roof experiment directly measured drying and rewetting in
    forest mineral soil
  description: In a spruce-dominated forest at Achenkirch in the Austrian Alps, Schindlbacher
    and colleagues excluded throughfall beneath three roofs for 25 days in each of
    two summers. The experiment included control, warmed, roofed and combined treatments.
    Sensors recorded volumetric water content 5 and 15 cm below the top of the mineral
    soil. During roof closure, water content at 5 cm mineral soil depth fell gradually.
    The authors report minima under the roofs of 33% by volume in 2008 and 27% in
    2009. At 15 cm they observed a similar response, generally at higher water contents.
    The minima describe the roof treatments and are not separately reported means
    for every treatment combination. In 2008 heavy rain two days after the roof panels
    came off was followed by rapid moisture recovery at 5 cm mineral soil depth. Rainfall
    after panel removal was less intense in 2009 and moisture returned more slowly
    to the control levels (Figure 2). The water probes sampled the mineral soil directly.
    Carbon dioxide measured at the forest floor combined contributions from multiple
    depths and sources, so that flux cannot be attributed to the mineral horizon alone.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two summer throughfall exclusions and the observed differences
    in mineral-soil rewetting after removal of the roofs.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the roof interval and exact sensor depths against the field methods.
  - Check the two minima and the timing of post-treatment rainfall and moisture recovery
    against the Results and Figure 2.
  target_ids:
  - habitatmech:GOLD.f876b2a17e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__c37a0f5c.yaml
    role: Authoritative study graph
limitations:
- The water probes sampled the mineral soil directly. Carbon dioxide measured at the
  forest floor combined contributions from multiple depths and sources, so that flux
  cannot be attributed to the mineral horizon alone.
- The rainfall after roof removal occurred naturally and differed between years. Those
  year-to-year observations do not isolate rainfall intensity from other differences.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T090306Z-forest-soil--c37a0f5c-fanin-applied-assessment
  relationship: The previous review verified fertilizer effects on respiration measured
    in laboratory assays. This experiment measured water content in the mineral horizon
    in place.
```
