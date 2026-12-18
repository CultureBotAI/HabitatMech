# Post-compaction surface infiltration under ley and bare-soil management at Zürich-Reckenholz

- Review: 20261218T142346Z-reckenholz-loam-surface-infiltration-recovery
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:22:36.303579Z
- Finished UTC: 2026-12-18T14:23:46.510551Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Three vehicle passes sharply reduced water entry at the soil surface in the Zürich-Reckenholz field experiment. Infiltration partially recovered in both compacted treatments over six months. The plots under ley and bare-soil management subsequently followed different trajectories.

## Scope And Provenance

Surface infiltration measurements in the compacted and control ley and bare plots of the Reckenholz field experiment.

Selection: The native agricultural loam graph already covers the initial field traffic contrast. The same field and experimental plots supplied all later measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7e5b04271c1ecfad0f21dd8180a2361a3929f976.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.842c30e44d | data/habitats/terrestrial/agricultural_loam_soil.yaml | generated | agricultural loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.842c30e44d | The native validation passed. |

## Scientific And Domain Assessments

### Time course of steady surface infiltration

graph: concern. Targets: habitatmech:GOLD.842c30e44d.

The compacted ley and bare-soil plots both reached approximately 1 mm/min six months after traffic, up from approximately 0.01 mm/min immediately after traffic. Steady infiltration was measured at three locations per plot. Figure 2 gives means and standard errors for three blocks. In spring 2015, one year after the traffic treatment, surface infiltration in the compacted ley was statistically indistinguishable from its ley control (P &gt; 0.05). This comparison measures water entry through the surface. In spring 2015 the authors found lower infiltration in bare soil than in ley (P &lt; 0.05). The compacted plot means read approximately 1 and 9 mm/min on the logarithmic axis for bare soil and ley, respectively. From spring 2015 to spring 2016 the authors reported little further change. The mean for compacted bare soil trended downward. The figure covers one field with three blocks and repeated sampling dates.

## Findings

### F1: The measured recovery of surface infiltration is absent from the existing two-edge graph

minor / open / confirmed; issue key: reckenholz-loam-surface-infiltration-recovery.

The initial soil compaction contrast does not capture the subsequent repeated field measurements in Figure 2.

## Recommended Actions And Acceptance Checks

### ACT1

Add the six-month recovery, the one-year ley and bare-soil comparisons and the second-year time course.

- Keep the initial wheel-traffic comparison and all other soil graphs.
- Retain the duration, experimental blocks, subsampling and treatment controls.
- Keep conclusions specific to infiltration at the surface.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1002/saj2.20240; Methods §2.2, Results §3.1 and Fig. 2 | supports | The compacted ley and bare-soil plots both reached approximately 1 mm/min six months after traffic, up from approximately 0.01 mm/min immediately after traffic. Steady infiltration was measured at three locations per plot. Figure 2 gives means and standard errors for three blocks. |
| E2 | DOI:10.1002/saj2.20240; Results §3.1, Fig. 2 | supports | In spring 2015, one year after the traffic treatment, surface infiltration in the compacted ley was statistically indistinguishable from its ley control (P &gt; 0.05). This comparison measures water entry through the surface. |
| E3 | DOI:10.1002/saj2.20240; Results §3.1 and Fig. 2 | supports | In spring 2015 the authors found lower infiltration in bare soil than in ley (P &lt; 0.05). The compacted plot means read approximately 1 and 9 mm/min on the logarithmic axis for bare soil and ley, respectively. |
| E4 | DOI:10.1002/saj2.20240; Results §3.1 and Fig. 2 | supports | From spring 2015 to spring 2016 the authors reported little further change. The mean for compacted bare soil trended downward. The figure covers one field with three blocks and repeated sampling dates. |

## Limits And Additional Notes

- The treatment was applied on one date to a single Swiss field with three blocks. Three locations per plot are subsamples.
- Figure values are approximate readings of the log axis. The results concern surface infiltration; recovery of deeper porosity and field-scale runoff are separate endpoints.
- The authors discuss roots, soil fauna and cracking as possible contributors. The surface measurements do not quantify their separate contributions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T142346Z-reckenholz-loam-surface-infiltration-recovery
kind: record
repository: CultureBotAI/HabitatMech
title: Post-compaction surface infiltration under ley and bare-soil management at
  Zürich-Reckenholz
started_at: '2026-12-18T14:22:36.303579Z'
finished_at: '2026-12-18T14:23:46.510551Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I compared the four plotted series, log axis and field replication
    with the original methods and narrative results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Three vehicle passes sharply reduced water entry at the soil surface in the
  Zürich-Reckenholz field experiment. Infiltration partially recovered in both compacted
  treatments over six months. The plots under ley and bare-soil management subsequently
  followed different trajectories.
source:
  git_revision: 7e5b04271c1ecfad0f21dd8180a2361a3929f976
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_loam_soil.yaml
    sha256: dcb712cf74146c1b1dd53b38af0a10ba8f46a735b67bb7c9bb477f6108d8c7e8
    role: target
  - path: reviews/structured/20261215T190542Z-reckenholz-loam-surface-infiltration/review.yaml
    sha256: 27dbd5d4cc0345cb55058d390e9948a2d1adbf6c2c1750b30a62248653208015
    role: context
  - path: reviews/structured/20261217T152349Z-kalamazoo-agricultural-loam-rye-nitrogen/review.yaml
    sha256: ca1ae16957ef1ea7ee80def829bc84abfd91b09d8ba4ab4d63f9e3fb363edcf2
    role: context
targets:
- target_id: habitatmech:GOLD.842c30e44d
  label: agricultural loam soil
  path: data/habitats/terrestrial/agricultural_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: Surface infiltration measurements in the compacted and control ley
    and bare plots of the Reckenholz field experiment.
  selection: The native agricultural loam graph already covers the initial field traffic
    contrast. The same field and experimental plots supplied all later measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.842c30e44d
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1002/saj2.20240
  locator: Methods §2.2, Results §3.1 and Fig. 2
  summary: The compacted ley and bare-soil plots both reached approximately 1 mm/min
    six months after traffic, up from approximately 0.01 mm/min immediately after
    traffic. Steady infiltration was measured at three locations per plot. Figure
    2 gives means and standard errors for three blocks.
  snapshot_sha256: a2c28582edc83d328070fa7d66b07986f359ed78457f27e1c90a47868ea0a89a
  accessed_at: '2026-12-18T14:23:46.510551Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1002/saj2.20240
  locator: Results §3.1, Fig. 2
  summary: In spring 2015, one year after the traffic treatment, surface infiltration
    in the compacted ley was statistically indistinguishable from its ley control
    (P > 0.05). This comparison measures water entry through the surface.
  snapshot_sha256: a2c28582edc83d328070fa7d66b07986f359ed78457f27e1c90a47868ea0a89a
  accessed_at: '2026-12-18T14:23:46.510551Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1002/saj2.20240
  locator: Results §3.1 and Fig. 2
  summary: In spring 2015 the authors found lower infiltration in bare soil than in
    ley (P < 0.05). The compacted plot means read approximately 1 and 9 mm/min on
    the logarithmic axis for bare soil and ley, respectively.
  snapshot_sha256: a2c28582edc83d328070fa7d66b07986f359ed78457f27e1c90a47868ea0a89a
  accessed_at: '2026-12-18T14:23:46.510551Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1002/saj2.20240
  locator: Results §3.1 and Fig. 2
  summary: From spring 2015 to spring 2016 the authors reported little further change.
    The mean for compacted bare soil trended downward. The figure covers one field
    with three blocks and repeated sampling dates.
  snapshot_sha256: a2c28582edc83d328070fa7d66b07986f359ed78457f27e1c90a47868ea0a89a
  accessed_at: '2026-12-18T14:23:46.510551Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reckenholz-loam-surface-infiltration-recovery/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reckenholz-loam-surface-infiltration-recovery/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/reckenholz-loam-surface-infiltration-recovery/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.842c30e44d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Time course of steady surface infiltration
  outcome: concern
  summary: The compacted ley and bare-soil plots both reached approximately 1 mm/min
    six months after traffic, up from approximately 0.01 mm/min immediately after
    traffic. Steady infiltration was measured at three locations per plot. Figure
    2 gives means and standard errors for three blocks. In spring 2015, one year after
    the traffic treatment, surface infiltration in the compacted ley was statistically
    indistinguishable from its ley control (P > 0.05). This comparison measures water
    entry through the surface. In spring 2015 the authors found lower infiltration
    in bare soil than in ley (P < 0.05). The compacted plot means read approximately
    1 and 9 mm/min on the logarithmic axis for bare soil and ley, respectively. From
    spring 2015 to spring 2016 the authors reported little further change. The mean
    for compacted bare soil trended downward. The figure covers one field with three
    blocks and repeated sampling dates.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: reckenholz-loam-surface-infiltration-recovery
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The measured recovery of surface infiltration is absent from the existing
    two-edge graph
  description: The initial soil compaction contrast does not capture the subsequent
    repeated field measurements in Figure 2.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.842c30e44d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the six-month recovery, the one-year ley and bare-soil comparisons
    and the second-year time course.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the initial wheel-traffic comparison and all other soil graphs.
  - Retain the duration, experimental blocks, subsampling and treatment controls.
  - Keep conclusions specific to infiltration at the surface.
  target_ids:
  - habitatmech:GOLD.842c30e44d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_loam_soil.yaml
    role: Authoritative study graph
limitations:
- The treatment was applied on one date to a single Swiss field with three blocks.
  Three locations per plot are subsamples.
- Figure values are approximate readings of the log axis. The results concern surface
  infiltration; recovery of deeper porosity and field-scale runoff are separate endpoints.
- The authors discuss roots, soil fauna and cracking as possible contributors. The
  surface measurements do not quantify their separate contributions.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T190542Z-reckenholz-loam-surface-infiltration
  relationship: follows_up
```
