# Cross-density mixing at 1,500 m on the approach to Drake Passage

- Review: 20261217T002153Z-drake-passage-bathypelagic-water-mixing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:20:23.960013Z
- Finished UTC: 2026-12-17T00:21:53.458249Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A tracer released near 1,500 m spread across a wider range of water densities as it passed through Drake Passage. The field profiles gave higher path-averaged mixing estimates there. A model fitted to the observations estimated a roughly twentyfold regional increase relative to the eastern Pacific.

## Scope And Provenance

Upper Circumpolar Deep Water sampled near 1,500 m between the Pacific sector of the Southern Ocean and Drake Passage.

Selection: The study sampled pelagic water within the depth range in this record's authored definition. The original tracer experiment supplies the physical measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ebabcbea1e | data/habitats/aquatic/bathypelagic_bathyal_zone.yaml | generated | marine bathyal pelagic zone |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ebabcbea1e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ebabcbea1e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ebabcbea1e | The native validation passed. |

## Scientific And Domain Assessments

### Tracer dispersion and cross-density mixing in a bathypelagic water mass

evidence: supported. Targets: habitatmech:GOLD.ebabcbea1e.

In February 2009 the DIMES team released a tracer at about 1,500 m in Upper Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream of Drake Passage. Between December 2010 and April 2011, the team sampled the downstream part of the tracer patch along five sections. At the eastern exit from Drake Passage the tracer occupied a wider range of neutral densities. The spread of the tracer profiles gave a path-averaged cross-density diffusivity two to three times larger for paths reaching the eastern exit than for those confined to the Pacific sector. Fitting a model with distinct rates for the eastern Pacific and Drake Passage to the tracer profiles gave a regional cross-density diffusivity about 20 times greater in Drake Passage. The authors attributed the difference to turbulence over rough seafloor.

## Findings

### F1: A water-column tracer experiment resolves stronger cross-density mixing through Drake Passage

minor / open / confirmed; issue key: drake-passage-bathypelagic-water-mixing.

In February 2009 the DIMES team released a tracer at about 1,500 m in Upper Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream of Drake Passage. Between December 2010 and April 2011, the team sampled the downstream part of the tracer patch along five sections. At the eastern exit from Drake Passage the tracer occupied a wider range of neutral densities. The spread of the tracer profiles gave a path-averaged cross-density diffusivity two to three times larger for paths reaching the eastern exit than for those confined to the Pacific sector. Fitting a model with distinct rates for the eastern Pacific and Drake Passage to the tracer profiles gave a regional cross-density diffusivity about 20 times greater in Drake Passage. The authors attributed the difference to turbulence over rough seafloor.

## Recommended Actions And Acceptance Checks

### ACT1

Add the release, repeat water-column observations and their distinct path-averaged and modeled regional mixing estimates.

- Identify the water column and release depth.
- Retain the distinction between tracer profiles and diffusivity estimates.
- Distinguish the regional model result from the whole-path estimates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/bathypelagic_bathyal_zone.yaml; Native identity and source attestation | supports | The study sampled pelagic water within the depth range in this record's authored definition. The original tracer experiment supplies the physical measurements. |
| E2 | https://doi.org/10.1038/nature12432; Tracer release description and Figure 1, upstream station. | supports | In February 2009 the DIMES team released a tracer at about 1,500 m in Upper Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream of Drake Passage. |
| E3 | https://doi.org/10.1038/nature12432; Figure 1, profiles and locations B–F. | supports | Between December 2010 and April 2011, the team sampled the downstream part of the tracer patch along five sections. At the eastern exit from Drake Passage the tracer occupied a wider range of neutral densities. |
| E4 | https://doi.org/10.1038/nature12432; Figure 2 and the analysis of the spread of the tracer profiles. | supports | The spread of the tracer profiles gave a path-averaged cross-density diffusivity two to three times larger for paths reaching the eastern exit than for those confined to the Pacific sector. |
| E5 | https://doi.org/10.1038/nature12432; Two-region advection–diffusion fit to the profiles, manuscript pp. 4–5. | supports | Fitting a model with distinct rates for the eastern Pacific and Drake Passage to the tracer profiles gave a regional cross-density diffusivity about 20 times greater in Drake Passage. The authors attributed the difference to turbulence over rough seafloor. |

## Limits And Additional Notes

- The experiment followed one water mass and density surface in the Antarctic Circumpolar Current.
- The most easterly surveys sampled the leading part of the tracer patch.
- The field experiment did not independently manipulate seafloor roughness or measure a global overturning rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T002153Z-drake-passage-bathypelagic-water-mixing
kind: record
repository: CultureBotAI/HabitatMech
title: Cross-density mixing at 1,500 m on the approach to Drake Passage
started_at: '2026-12-17T00:20:23.960013Z'
finished_at: '2026-12-17T00:21:53.458249Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the release depth, survey sections and neutral-density
    tracer profiles to the study's path-averaged and region-specific diffusivity estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A tracer released near 1,500 m spread across a wider range of water densities
  as it passed through Drake Passage. The field profiles gave higher path-averaged
  mixing estimates there. A model fitted to the observations estimated a roughly twentyfold
  regional increase relative to the eastern Pacific.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/aquatic/bathypelagic_bathyal_zone.yaml
    sha256: 4537bd01b072b557e8c9733ad47bf0027a57b03c17406efb8e005678eb6df857
    role: target
  - path: reviews/structured/20261011T225507Z-bathypelagic_bathyal_zone/review.yaml
    sha256: 2f8af843a5fb1fb19391702670e8b988cddf8e2809bd1211052f16db089ffdd0
    role: context
targets:
- target_id: habitatmech:GOLD.ebabcbea1e
  label: marine bathyal pelagic zone
  path: data/habitats/aquatic/bathypelagic_bathyal_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bathypelagic_bathyal_zone.yaml
    role: Authoritative study graph
scope:
  description: Upper Circumpolar Deep Water sampled near 1,500 m between the Pacific
    sector of the Southern Ocean and Drake Passage.
  selection: The study sampled pelagic water within the depth range in this record's
    authored definition. The original tracer experiment supplies the physical measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ebabcbea1e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/bathypelagic_bathyal_zone.yaml
  locator: Native identity and source attestation
  summary: The study sampled pelagic water within the depth range in this record's
    authored definition. The original tracer experiment supplies the physical measurements.
  snapshot_sha256: 4537bd01b072b557e8c9733ad47bf0027a57b03c17406efb8e005678eb6df857
  accessed_at: '2026-12-17T00:21:53.458249Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/nature12432
  locator: Tracer release description and Figure 1, upstream station.
  summary: In February 2009 the DIMES team released a tracer at about 1,500 m in Upper
    Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream of Drake
    Passage.
  snapshot_sha256: 841d451c8a7a279ffce7e78db103d0fe358da2c66afe70a89168ed8c7587aadf
  accessed_at: '2026-12-17T00:21:53.458249Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/nature12432
  locator: Figure 1, profiles and locations B–F.
  summary: Between December 2010 and April 2011, the team sampled the downstream part
    of the tracer patch along five sections. At the eastern exit from Drake Passage
    the tracer occupied a wider range of neutral densities.
  snapshot_sha256: 841d451c8a7a279ffce7e78db103d0fe358da2c66afe70a89168ed8c7587aadf
  accessed_at: '2026-12-17T00:21:53.458249Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/nature12432
  locator: Figure 2 and the analysis of the spread of the tracer profiles.
  summary: The spread of the tracer profiles gave a path-averaged cross-density diffusivity
    two to three times larger for paths reaching the eastern exit than for those confined
    to the Pacific sector.
  snapshot_sha256: 841d451c8a7a279ffce7e78db103d0fe358da2c66afe70a89168ed8c7587aadf
  accessed_at: '2026-12-17T00:21:53.458249Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/nature12432
  locator: Two-region advection–diffusion fit to the profiles, manuscript pp. 4–5.
  summary: Fitting a model with distinct rates for the eastern Pacific and Drake Passage
    to the tracer profiles gave a regional cross-density diffusivity about 20 times
    greater in Drake Passage. The authors attributed the difference to turbulence
    over rough seafloor.
  snapshot_sha256: 841d451c8a7a279ffce7e78db103d0fe358da2c66afe70a89168ed8c7587aadf
  accessed_at: '2026-12-17T00:21:53.458249Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/aquatic/bathypelagic_bathyal_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/drake-passage-bathypelagic-water-mixing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/drake-passage-bathypelagic-water-mixing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/drake-passage-bathypelagic-water-mixing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Tracer dispersion and cross-density mixing in a bathypelagic water mass
  outcome: supported
  summary: In February 2009 the DIMES team released a tracer at about 1,500 m in Upper
    Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream of Drake
    Passage. Between December 2010 and April 2011, the team sampled the downstream
    part of the tracer patch along five sections. At the eastern exit from Drake Passage
    the tracer occupied a wider range of neutral densities. The spread of the tracer
    profiles gave a path-averaged cross-density diffusivity two to three times larger
    for paths reaching the eastern exit than for those confined to the Pacific sector.
    Fitting a model with distinct rates for the eastern Pacific and Drake Passage
    to the tracer profiles gave a regional cross-density diffusivity about 20 times
    greater in Drake Passage. The authors attributed the difference to turbulence
    over rough seafloor.
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: drake-passage-bathypelagic-water-mixing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A water-column tracer experiment resolves stronger cross-density mixing through
    Drake Passage
  description: In February 2009 the DIMES team released a tracer at about 1,500 m
    in Upper Circumpolar Deep Water near 58° S, 107° W, roughly 2,000 km upstream
    of Drake Passage. Between December 2010 and April 2011, the team sampled the downstream
    part of the tracer patch along five sections. At the eastern exit from Drake Passage
    the tracer occupied a wider range of neutral densities. The spread of the tracer
    profiles gave a path-averaged cross-density diffusivity two to three times larger
    for paths reaching the eastern exit than for those confined to the Pacific sector.
    Fitting a model with distinct rates for the eastern Pacific and Drake Passage
    to the tracer profiles gave a regional cross-density diffusivity about 20 times
    greater in Drake Passage. The authors attributed the difference to turbulence
    over rough seafloor.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bathypelagic_bathyal_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the release, repeat water-column observations and their distinct
    path-averaged and modeled regional mixing estimates.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the water column and release depth.
  - Retain the distinction between tracer profiles and diffusivity estimates.
  - Distinguish the regional model result from the whole-path estimates.
  target_ids:
  - habitatmech:GOLD.ebabcbea1e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bathypelagic_bathyal_zone.yaml
    role: Authoritative study graph
limitations:
- The experiment followed one water mass and density surface in the Antarctic Circumpolar
  Current.
- The most easterly surveys sampled the leading part of the tracer patch.
- The field experiment did not independently manipulate seafloor roughness or measure
  a global overturning rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T225507Z-bathypelagic_bathyal_zone
  relationship: The earlier review distinguishes pelagic water from the bathyal seabed
    and questions whether the slash-labelled GOLD category specifies one depth convention.
    This study supplies a depth-located water-column example while leaving that identity
    finding open.
```
