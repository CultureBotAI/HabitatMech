# Surface soil bulk density varied with cattle use at the San Joaquin Experimental Range

- Review: 20261216T075250Z-san-joaquin-ranch-soil-bulk-density
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:51:11.310917Z
- Finished UTC: 2026-12-16T07:52:50.968654Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Mean surface bulk density was lower in long-standing exclosures than on grazed ground. The highest means occurred where cattle congregated. Soils excluded from grazing for six years and for more than 26 years had similar mean densities.

## Scope And Provenance

The upper 7.6 cm of soil across cattle-grazed areas and livestock exclosures at the San Joaquin Experimental Range.

Selection: These surface soils occur on land used for beef cattle ranching. The site survey documents the grazing history independently of the native GOLD source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Surface soil density by grazing history in a California beef cattle operation

evidence: supported. Targets: habitatmech:GOLD.84791b320c.

The survey sampled 1,489 cores across available combinations of cattle use, vegetation cover and topography. Table 1 provides category means and comparison groups. Grazing histories were already established when researchers selected sites.

## Findings

### F1: A stratified field survey relates ranch land use to measured surface soil bulk density

minor / open / confirmed; issue key: san-joaquin-ranch-soil-bulk-density.

The survey sampled 1,489 cores across available combinations of cattle use, vegetation cover and topography. Table 1 provides category means and comparison groups. Grazing histories were already established when researchers selected sites.

## Recommended Actions And Acceptance Checks

### ACT1

Add the exclosure, residual dry matter and cattle concentration comparisons to the ranch soil record.

- Verify use of the land by beef cattle and separation of exclosures from regularly grazed land.
- Read Table 1 units and letter groups and check the reported comparison between the two exclosure durations.
- Preserve the cross-sectional design and distinguish the number of cores from independent management assignments.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml; Native identity and source attestation | supports | These surface soils occur on land used for beef cattle ranching. The site survey documents the grazing history independently of the native GOLD source. |
| E2 | https://doi.org/10.2111/1551-5028(2004)057[0411:EOCAGO]2.0.CO;2; Tate et al. (2004), site selection, soil sampling, grazing management and Table 1. | supports | The authors sampled surface soils across sites differing in the history and concentration of cattle use. |
| E3 | https://jcast.fresnostate.edu/beef/lab-components/sjer.html; Fresno State beef teaching program, San Joaquin Experimental Range. | supports | The university identifies the range as the facility where it maintains its commercial cow–calf herd. |

## Limits And Additional Notes

- Ranch management histories were not randomized. Vegetation and topographic conditions were unevenly represented across the grazing categories.
- The study measured soil density. The authors did not establish soil infiltration rates or the time required for density to recover once cattle were excluded.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T075250Z-san-joaquin-ranch-soil-bulk-density
kind: record
repository: CultureBotAI/HabitatMech
title: Surface soil bulk density varied with cattle use at the San Joaquin Experimental
  Range
started_at: '2026-12-16T07:51:11.310917Z'
finished_at: '2026-12-16T07:52:50.968654Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked Table 1 and the study design in the authors’ university-hosted
    PDF, then verified the ranching use of the range against Fresno State’s facility
    description.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Mean surface bulk density was lower in long-standing exclosures than on grazed
  ground. The highest means occurred where cattle congregated. Soils excluded from
  grazing for six years and for more than 26 years had similar mean densities.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
    sha256: cec9a438375b08f0587b651a5bca5583787baddb9d63daa20323f595de149064
    role: target
  - path: reviews/structured/20261211T140627Z-pasture-ranch-soil-wetting-responses/review.yaml
    sha256: 753e024459678e8b81ba05dcdefb08ec50af3987eabc04d2dd613c301c1f74cc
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
  description: The upper 7.6 cm of soil across cattle-grazed areas and livestock exclosures
    at the San Joaquin Experimental Range.
  selection: These surface soils occur on land used for beef cattle ranching. The
    site survey documents the grazing history independently of the native GOLD source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.84791b320c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  locator: Native identity and source attestation
  summary: These surface soils occur on land used for beef cattle ranching. The site
    survey documents the grazing history independently of the native GOLD source.
  snapshot_sha256: cec9a438375b08f0587b651a5bca5583787baddb9d63daa20323f595de149064
  accessed_at: '2026-12-16T07:52:50.968654Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2111/1551-5028(2004)057[0411:EOCAGO]2.0.CO;2
  locator: Tate et al. (2004), site selection, soil sampling, grazing management and
    Table 1.
  summary: The authors sampled surface soils across sites differing in the history
    and concentration of cattle use.
  snapshot_sha256: 4ab2c3abb66e4e40a7204401b1f8b7de901a95192fa71346223b0f5b574cb4c0
  accessed_at: '2026-12-16T07:52:50.968654Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://jcast.fresnostate.edu/beef/lab-components/sjer.html
  locator: Fresno State beef teaching program, San Joaquin Experimental Range.
  summary: The university identifies the range as the facility where it maintains
    its commercial cow–calf herd.
  snapshot_sha256: f145235e0c0eded4885e25179736601325cdd724f4eb2584ce1b7285955e62f0
  accessed_at: '2026-12-16T07:52:50.968654Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-joaquin-ranch-soil-bulk-density/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-joaquin-ranch-soil-bulk-density/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/san-joaquin-ranch-soil-bulk-density/projected.tsv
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
  topic: Surface soil density by grazing history in a California beef cattle operation
  outcome: supported
  summary: The survey sampled 1,489 cores across available combinations of cattle
    use, vegetation cover and topography. Table 1 provides category means and comparison
    groups. Grazing histories were already established when researchers selected sites.
  target_ids:
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: san-joaquin-ranch-soil-bulk-density
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A stratified field survey relates ranch land use to measured surface soil
    bulk density
  description: The survey sampled 1,489 cores across available combinations of cattle
    use, vegetation cover and topography. Table 1 provides category means and comparison
    groups. Grazing histories were already established when researchers selected sites.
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
  description: Add the exclosure, residual dry matter and cattle concentration comparisons
    to the ranch soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify use of the land by beef cattle and separation of exclosures from regularly
    grazed land.
  - Read Table 1 units and letter groups and check the reported comparison between
    the two exclosure durations.
  - Preserve the cross-sectional design and distinguish the number of cores from independent
    management assignments.
  target_ids:
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Authoritative study graph
limitations:
- Ranch management histories were not randomized. Vegetation and topographic conditions
  were unevenly represented across the grazing categories.
- The study measured soil density. The authors did not establish soil infiltration
  rates or the time required for density to recover once cattle were excluded.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T140627Z-pasture-ranch-soil-wetting-responses
  relationship: The previous graph concerns a laboratory wetting response in ranch
    soil. This California study measured bulk density in the field across grazing
    histories.
```
