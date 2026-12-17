# Vegetation cover and water tension at two depths in a Mississippi streambank

- Review: 20261217T020402Z-goodwin-creek-riverside-soil-water-and-roots
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T02:02:31.699414Z
- Finished UTC: 2026-12-17T02:04:02.774565Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Goodwin Creek, the 30-cm soil layer under trees tended to be wetter in winter and spring than under clump grass or cropped turf. At 1 m the control plot generally had greater matric suction than the grass plot.

## Scope And Provenance

Soil water under contrasting vegetation at Goodwin Creek in northern Mississippi during 1999–2001.

Selection: The instruments recorded changes in water pressure within the riverbank soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cb0d13112a207ab7c8e181d549facaeb656f1d92.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c520027f8e | The native validation passed. |

## Scientific And Domain Assessments

### Matric suction under three streambank vegetation covers

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

The investigators monitored five depths in each of three bank-soil plots at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals. At 30 cm during December 1999–May 2000, suction tended to be slightly lower under mixed trees than in the clump-grass and bare or cropped turf plots. Spring rain sometimes produced positive pore-water pressure beneath the trees. At 100 cm, suction was generally about 10–20 kPa higher in the bare or cropped turf than under clump grass. The sensor ceiling was 83 kPa. The authors omitted an artificial irrigation period in July 2000. Each cover had one instrumented plot.

## Findings

### F1: Bank soil-water responses varied with vegetation cover and depth

minor / open / confirmed; issue key: goodwin-creek-riverside-soil-water-and-roots.

The investigators monitored five depths in each of three bank-soil plots at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals. At 30 cm during December 1999–May 2000, suction tended to be slightly lower under mixed trees than in the clump-grass and bare or cropped turf plots. Spring rain sometimes produced positive pore-water pressure beneath the trees. At 100 cm, suction was generally about 10–20 kPa higher in the bare or cropped turf than under clump grass. The sensor ceiling was 83 kPa. The authors omitted an artificial irrigation period in July 2000. Each cover had one instrumented plot.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed soil-water contrasts under riparian vegetation.

- Identify each soil cover and sensor depth.
- Distinguish the tensiometer record from the numerical stability model.
- Retain the single plot per cover and the instrument limit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riverside.yaml; Native identity and source attestation | supports | The instruments recorded changes in water pressure within the riverbank soil. |
| E2 | https://doi.org/10.1002/esp.325; Bank hydrology methods, p. 531 | supports | The investigators monitored five depths in each of three bank-soil plots at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals. |
| E3 | https://doi.org/10.1002/esp.325; Results, pp. 538–540 and Figure 6 at 30 cm. | supports | At 30 cm during December 1999–May 2000, suction tended to be slightly lower under mixed trees than in the clump-grass and bare or cropped turf plots. Spring rain sometimes produced positive pore-water pressure beneath the trees. |
| E4 | https://doi.org/10.1002/esp.325; Results, pp. 538–540 and Figure 6 at 100 cm. | supports | At 100 cm, suction was generally about 10–20 kPa higher in the bare or cropped turf than under clump grass. |

## Limits And Additional Notes

- Each vegetation cover was represented by one plot. Repeated readings within a plot give temporal detail.
- The authors excluded the July 2000 irrigation period, and the instruments had an 83 kPa upper limit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T020402Z-goodwin-creek-riverside-soil-water-and-roots
kind: record
repository: CultureBotAI/HabitatMech
title: Vegetation cover and water tension at two depths in a Mississippi streambank
started_at: '2026-12-17T02:02:31.699414Z'
finished_at: '2026-12-17T02:04:02.774565Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original author-hosted article, including field methods
    and the Figure 6 observations. Cross-checked bibliographic metadata and the USDA
    research description.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Goodwin Creek, the 30-cm soil layer under trees tended to be wetter in
  winter and spring than under clump grass or cropped turf. At 1 m the control plot
  generally had greater matric suction than the grass plot.
source:
  git_revision: cb0d13112a207ab7c8e181d549facaeb656f1d92
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: f0180423f861c2ccaa5547002f6b0ace55a4b047bd759ab19a6fedc892726a07
    role: target
  - path: reviews/structured/20261216T012100Z-little-bow-riverside-soil/review.yaml
    sha256: 77ea4df9be61fe6853db697f09f4841347e5bfa6c8e031b5e0104da43158a0d7
    role: context
targets:
- target_id: habitatmech:GOLD.c520027f8e
  label: riverside soil
  path: data/habitats/terrestrial/riverside.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
scope:
  description: Soil water under contrasting vegetation at Goodwin Creek in northern
    Mississippi during 1999–2001.
  selection: The instruments recorded changes in water pressure within the riverbank
    soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c520027f8e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riverside.yaml
  locator: Native identity and source attestation
  summary: The instruments recorded changes in water pressure within the riverbank
    soil.
  snapshot_sha256: f0180423f861c2ccaa5547002f6b0ace55a4b047bd759ab19a6fedc892726a07
  accessed_at: '2026-12-17T02:04:02.774565Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Bank hydrology methods, p. 531
  summary: The investigators monitored five depths in each of three bank-soil plots
    at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals.
  snapshot_sha256: 1d634f0b128e7cfec4e6ffc61a166e7b196245494af84fef53281d910e4b6cb1
  accessed_at: '2026-12-17T02:04:02.774565Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Results, pp. 538–540 and Figure 6 at 30 cm.
  summary: At 30 cm during December 1999–May 2000, suction tended to be slightly lower
    under mixed trees than in the clump-grass and bare or cropped turf plots. Spring
    rain sometimes produced positive pore-water pressure beneath the trees.
  snapshot_sha256: 1d634f0b128e7cfec4e6ffc61a166e7b196245494af84fef53281d910e4b6cb1
  accessed_at: '2026-12-17T02:04:02.774565Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/esp.325
  locator: Results, pp. 538–540 and Figure 6 at 100 cm.
  summary: At 100 cm, suction was generally about 10–20 kPa higher in the bare or
    cropped turf than under clump grass.
  snapshot_sha256: 1d634f0b128e7cfec4e6ffc61a166e7b196245494af84fef53281d910e4b6cb1
  accessed_at: '2026-12-17T02:04:02.774565Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riverside.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/goodwin-creek-riverside-soil-water-and-roots/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/goodwin-creek-riverside-soil-water-and-roots/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/goodwin-creek-riverside-soil-water-and-roots/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c520027f8e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Matric suction under three streambank vegetation covers
  outcome: supported
  summary: The investigators monitored five depths in each of three bank-soil plots
    at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals. At 30 cm during
    December 1999–May 2000, suction tended to be slightly lower under mixed trees
    than in the clump-grass and bare or cropped turf plots. Spring rain sometimes
    produced positive pore-water pressure beneath the trees. At 100 cm, suction was
    generally about 10–20 kPa higher in the bare or cropped turf than under clump
    grass. The sensor ceiling was 83 kPa. The authors omitted an artificial irrigation
    period in July 2000. Each cover had one instrumented plot.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: goodwin-creek-riverside-soil-water-and-roots
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Bank soil-water responses varied with vegetation cover and depth
  description: The investigators monitored five depths in each of three bank-soil
    plots at Goodwin Creek, including 30 and 100 cm, at ten-minute intervals. At 30
    cm during December 1999–May 2000, suction tended to be slightly lower under mixed
    trees than in the clump-grass and bare or cropped turf plots. Spring rain sometimes
    produced positive pore-water pressure beneath the trees. At 100 cm, suction was
    generally about 10–20 kPa higher in the bare or cropped turf than under clump
    grass. The sensor ceiling was 83 kPa. The authors omitted an artificial irrigation
    period in July 2000. Each cover had one instrumented plot.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed soil-water contrasts under riparian vegetation.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify each soil cover and sensor depth.
  - Distinguish the tensiometer record from the numerical stability model.
  - Retain the single plot per cover and the instrument limit.
  target_ids:
  - habitatmech:GOLD.c520027f8e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Authoritative study graph
limitations:
- Each vegetation cover was represented by one plot. Repeated readings within a plot
  give temporal detail.
- The authors excluded the July 2000 irrigation period, and the instruments had an
  83 kPa upper limit.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T012100Z-little-bow-riverside-soil
  relationship: The previous graphs addressed an amendment assay and bank erosion.
    This study adds direct field observations of soil water under different riparian
    covers.
```
