# Bulk density after deep ripping in Snowville Quarry soil

- Review: 20261216T025029Z-cuyahoga-surface-mine-ripping
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:47:52.126007Z
- Finished UTC: 2026-12-16T02:50:29.952538Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nine months after deep ripping at Snowville Quarry, the top 5 cm of soil was denser at intersecting rips than it had been before treatment. In one pit on the slope, soil at depths of 20 cm and greater was less dense inside a downslope rip than between rips.

## Scope And Provenance

Reclaimed soil in Snowville Quarry, a former surface mine in northeast Ohio. The selected contrasts come from physical samples within this site.

Selection: The authors sampled soil within a legacy surface mine where the National Park Service applied a reclamation treatment. This fits the native surface mine soil record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6dcf5c1705 | data/habitats/terrestrial/surface_mine.yaml | generated | surface mine soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6dcf5c1705 | The native validation passed. |

## Scientific And Domain Assessments

### Depth and position of soil-density changes in a restored surface mine

evidence: supported. Targets: habitatmech:GOLD.6dcf5c1705.

The before-treatment survey and the mapped intersections support a near-surface comparison. The subsurface means describe measurements down one profile at a particular position on the slope.

## Findings

### F1: Source measurements distinguish density at rip intersections and along one deeper profile

minor / open / confirmed; issue key: cuyahoga-surface-mine-ripping.

The before-treatment survey and the mapped intersections support a near-surface comparison. The subsurface means describe measurements down one profile at a particular position on the slope.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured surface and subsurface bulk-density responses from Snowville Quarry.

- Use only Snowville Quarry data. Distinguish near-surface sampling at the intersections from the deeper profile along a downslope rip.
- Keep the pre-treatment baseline for the surface comparison and the between-rip material for the subsurface comparison.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/surface_mine.yaml; Native identity and source attestation | supports | The authors sampled soil within a legacy surface mine where the National Park Service applied a reclamation treatment. This fits the native surface mine soil record. |
| E2 | https://doi.org/10.1016/j.geoderma.2024.116788; Back et al. (2024), Methods 2.2–2.3, Table 2, Results 3.3 and Figures 4E and 5A. Author manuscript in NSF PAR, record 10488411. | supports | The authors sampled former surface mines in Cuyahoga Valley National Park. They report bulk density by depth and position after ripping at Snowville Quarry. |

## Limits And Additional Notes

- The subsurface means describe one downslope profile. In the flat part of the same quarry, the authors found similar bulk densities within and between rips at depth.
- Hydraulic conductivity varied widely. The field comparison did not resolve a mean difference by rip position.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T025029Z-cuyahoga-surface-mine-ripping
kind: record
repository: CultureBotAI/HabitatMech
title: Bulk density after deep ripping in Snowville Quarry soil
started_at: '2026-12-16T02:47:52.126007Z'
finished_at: '2026-12-16T02:50:29.952538Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nine months after deep ripping at Snowville Quarry, the top 5 cm of soil
  was denser at intersecting rips than it had been before treatment. In one pit on
  the slope, soil at depths of 20 cm and greater was less dense inside a downslope
  rip than between rips.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/surface_mine.yaml
    sha256: 26d48680d97dc96e1892a3ad242d6505eb7c6136cdaf26ae1b3fd666bb610828
    role: target
  - path: reviews/structured/20261211T001339Z-surface-mine-soil-applied-biochar/review.yaml
    sha256: 17332ad3e113dd1193e80ada26ef11dc76a9a5e9ee1fbeddf26e789a45c6830e
    role: context
targets:
- target_id: habitatmech:GOLD.6dcf5c1705
  label: surface mine soil
  path: data/habitats/terrestrial/surface_mine.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
scope:
  description: Reclaimed soil in Snowville Quarry, a former surface mine in northeast
    Ohio. The selected contrasts come from physical samples within this site.
  selection: The authors sampled soil within a legacy surface mine where the National
    Park Service applied a reclamation treatment. This fits the native surface mine
    soil record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6dcf5c1705
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/surface_mine.yaml
  locator: Native identity and source attestation
  summary: The authors sampled soil within a legacy surface mine where the National
    Park Service applied a reclamation treatment. This fits the native surface mine
    soil record.
  snapshot_sha256: 26d48680d97dc96e1892a3ad242d6505eb7c6136cdaf26ae1b3fd666bb610828
  accessed_at: '2026-12-16T02:50:29.952538Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2024.116788
  locator: Back et al. (2024), Methods 2.2–2.3, Table 2, Results 3.3 and Figures 4E
    and 5A. Author manuscript in NSF PAR, record 10488411.
  summary: The authors sampled former surface mines in Cuyahoga Valley National Park.
    They report bulk density by depth and position after ripping at Snowville Quarry.
  snapshot_sha256: 6c3322d3d22b464d8f1c7504ae153fb79804643d27c9ea6f4a077d1a7a19cdf7
  accessed_at: '2026-12-16T02:50:29.952538Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/surface_mine.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuyahoga-surface-mine-ripping/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuyahoga-surface-mine-ripping/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/cuyahoga-surface-mine-ripping/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth and position of soil-density changes in a restored surface mine
  outcome: supported
  summary: The before-treatment survey and the mapped intersections support a near-surface
    comparison. The subsurface means describe measurements down one profile at a particular
    position on the slope.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: cuyahoga-surface-mine-ripping
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Source measurements distinguish density at rip intersections and along one
    deeper profile
  description: The before-treatment survey and the mapped intersections support a
    near-surface comparison. The subsurface means describe measurements down one profile
    at a particular position on the slope.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured surface and subsurface bulk-density responses from
    Snowville Quarry.
  finding_ids:
  - F1
  acceptance_checks:
  - Use only Snowville Quarry data. Distinguish near-surface sampling at the intersections
    from the deeper profile along a downslope rip.
  - Keep the pre-treatment baseline for the surface comparison and the between-rip
    material for the subsurface comparison.
  target_ids:
  - habitatmech:GOLD.6dcf5c1705
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/surface_mine.yaml
    role: Authoritative study graph
limitations:
- The subsurface means describe one downslope profile. In the flat part of the same
  quarry, the authors found similar bulk densities within and between rips at depth.
- Hydraulic conductivity varied widely. The field comparison did not resolve a mean
  difference by rip position.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T001339Z-surface-mine-soil-applied-biochar
  relationship: The prior review documents the source identity and its existing qualifications.
```
