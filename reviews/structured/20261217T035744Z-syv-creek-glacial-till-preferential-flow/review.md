# Rapid movement of surface tracer to drains in Syv Creek glacial till soil

- Review: 20261217T035744Z-syv-creek-glacial-till-preferential-flow
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:55:14.264174Z
- Finished UTC: 2026-12-17T03:57:44.042793Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Chloride applied at the soil surface reached tile drains within hours in two Danish till plots. Dye traced through individual earthworm channels provided separate evidence of preferential flow nearly a metre below the surface.

## Scope And Provenance

Subsurface-drained agricultural soil formed in glacial till in the Syv Creek catchment of eastern Denmark.

Selection: The authors identify the study material as glacial till soil and monitored transport from its surface through the profile.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69e8492954dc7fef9d0c7e66cc1236ce5b76e9d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2629126433 | data/habitats/terrestrial/glacial_till.yaml | generated | glacial till soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.2629126433 | The native validation passed. |

## Scientific And Domain Assessments

### Observed tracer breakthrough and stained flow paths under drained glacial till soil

evidence: supported. Targets: habitatmech:GOLD.2629126433.

Villholth and colleagues applied chloride at the surface of three agricultural plots of about 1,000 square metres each in the Syv Creek catchment. The glacial till soil drained to tile lines approximately 1.2 metres below ground. Drain-water chloride rose within a few hours of surface application. The concentration increased about twentyfold for plot 2 and four hundredfold for plot 3. These magnitudes describe two individual breakthroughs. From the start of tracer application to its first breakthrough at the drain in plot 3, net precipitation totalled 3.3 millimetres. The period was site- and event-specific. In separate field infiltration observations, the investigators traced dye along individual earthworm channels to depths of 0.9 and 1.1 metres. These observations demonstrate continuity of particular flow paths in the till soil.

## Findings

### F1: Surface-applied chloride reached a drain at 1.2 m depth within hours

minor / open / confirmed; issue key: syv-creek-glacial-till-preferential-flow.

Villholth and colleagues applied chloride at the surface of three agricultural plots of about 1,000 square metres each in the Syv Creek catchment. The glacial till soil drained to tile lines approximately 1.2 metres below ground. Drain-water chloride rose within a few hours of surface application. The concentration increased about twentyfold for plot 2 and four hundredfold for plot 3. These magnitudes describe two individual breakthroughs. From the start of tracer application to its first breakthrough at the drain in plot 3, net precipitation totalled 3.3 millimetres. The period was site- and event-specific. In separate field infiltration observations, the investigators traced dye along individual earthworm channels to depths of 0.9 and 1.1 metres. These observations demonstrate continuity of particular flow paths in the till soil.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the two measured breakthroughs, the event-specific precipitation and the independent dye observations.

- Preserve the plot labels for the two chloride concentration changes.
- Treat net precipitation as the measured amount before one event, without generalizing it into a threshold.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/glacial_till.yaml; Native identity and source attestation | supports | The authors identify the study material as glacial till soil and monitored transport from its surface through the profile. |
| E2 | https://doi.org/10.1016/S0022-1694(98)00129-2; Methods, field site and field tracer experiments, sections 2.1–2.2. | supports | Villholth and colleagues applied chloride at the surface of three agricultural plots of about 1,000 square metres each in the Syv Creek catchment. The glacial till soil drained to tile lines approximately 1.2 metres below ground. |
| E3 | https://doi.org/10.1016/S0022-1694(98)00129-2; Results, section 3.1, Figures 5 and 6 and Table 2. | supports | Drain-water chloride rose within a few hours of surface application. The concentration increased about twentyfold for plot 2 and four hundredfold for plot 3. These magnitudes describe two individual breakthroughs. |
| E4 | https://doi.org/10.1016/S0022-1694(98)00129-2; Results, section 3.1, plot 3 net precipitation at breakthrough. | supports | From the start of tracer application to its first breakthrough at the drain in plot 3, net precipitation totalled 3.3 millimetres. The period was site- and event-specific. |
| E5 | https://doi.org/10.1016/S0022-1694(98)00129-2; Results, section 3.1, field dye infiltration. | supports | In separate field infiltration observations, the investigators traced dye along individual earthworm channels to depths of 0.9 and 1.1 metres. These observations demonstrate continuity of particular flow paths in the till soil. |

## Limits And Additional Notes

- The field plots differed in moisture and tracer application conditions.
- The observations identify rapid preferential transport. They do not determine a unique pore size or a universal proportion of flow through worm channels.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T035744Z-syv-creek-glacial-till-preferential-flow
kind: record
repository: CultureBotAI/HabitatMech
title: Rapid movement of surface tracer to drains in Syv Creek glacial till soil
started_at: '2026-12-17T03:55:14.264174Z'
finished_at: '2026-12-17T03:57:44.042793Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the article title, authors and pages 98–120 against
    the publication record and university abstract, then verified the plot-specific
    results in section 3.1, Figures 5–6 and Table 2 of the field paper.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Chloride applied at the soil surface reached tile drains within hours in
  two Danish till plots. Dye traced through individual earthworm channels provided
  separate evidence of preferential flow nearly a metre below the surface.
source:
  git_revision: 69e8492954dc7fef9d0c7e66cc1236ce5b76e9d9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/glacial_till.yaml
    sha256: 46635d4a336ba0ab68072f91bc849893c2766ac53581df21f8d534359061ed84
    role: target
  - path: reviews/structured/20261216T012356Z-chelmza-till-soil-carbonate/review.yaml
    sha256: 47c291df6b1e896ad9a7466077a721f331c5dd879c581571a3ef523c165fae61
    role: context
targets:
- target_id: habitatmech:GOLD.2629126433
  label: glacial till soil
  path: data/habitats/terrestrial/glacial_till.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
scope:
  description: Subsurface-drained agricultural soil formed in glacial till in the
    Syv Creek catchment of eastern Denmark.
  selection: The authors identify the study material as glacial till soil and monitored
    transport from its surface through the profile.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2629126433
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/glacial_till.yaml
  locator: Native identity and source attestation
  summary: The authors identify the study material as glacial till soil and monitored
    transport from its surface through the profile.
  snapshot_sha256: 46635d4a336ba0ab68072f91bc849893c2766ac53581df21f8d534359061ed84
  accessed_at: '2026-12-17T03:57:44.042793Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/S0022-1694(98)00129-2
  locator: Methods, field site and field tracer experiments, sections 2.1–2.2.
  summary: Villholth and colleagues applied chloride at the surface of three agricultural
    plots of about 1,000 square metres each in the Syv Creek catchment. The glacial
    till soil drained to tile lines approximately 1.2 metres below ground.
  snapshot_sha256: ee1e150f259824efe13498d8ae915e5f2938f9da1f7e8a7902cc79906bfbdabe
  accessed_at: '2026-12-17T03:57:44.042793Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0022-1694(98)00129-2
  locator: Results, section 3.1, Figures 5 and 6 and Table 2.
  summary: Drain-water chloride rose within a few hours of surface application. The
    concentration increased about twentyfold for plot 2 and four hundredfold for plot
    3. These magnitudes describe two individual breakthroughs.
  snapshot_sha256: ee1e150f259824efe13498d8ae915e5f2938f9da1f7e8a7902cc79906bfbdabe
  accessed_at: '2026-12-17T03:57:44.042793Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0022-1694(98)00129-2
  locator: Results, section 3.1, plot 3 net precipitation at breakthrough.
  summary: From the start of tracer application to its first breakthrough at the drain
    in plot 3, net precipitation totalled 3.3 millimetres. The period was site- and
    event-specific.
  snapshot_sha256: ee1e150f259824efe13498d8ae915e5f2938f9da1f7e8a7902cc79906bfbdabe
  accessed_at: '2026-12-17T03:57:44.042793Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S0022-1694(98)00129-2
  locator: Results, section 3.1, field dye infiltration.
  summary: In separate field infiltration observations, the investigators traced dye
    along individual earthworm channels to depths of 0.9 and 1.1 metres. These observations
    demonstrate continuity of particular flow paths in the till soil.
  snapshot_sha256: ee1e150f259824efe13498d8ae915e5f2938f9da1f7e8a7902cc79906bfbdabe
  accessed_at: '2026-12-17T03:57:44.042793Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/glacial_till.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/syv-creek-glacial-till-preferential-flow/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/syv-creek-glacial-till-preferential-flow/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-mudflat-c384/.temp/syv-creek-glacial-till-preferential-flow/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2629126433
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed tracer breakthrough and stained flow paths under drained glacial
    till soil
  outcome: supported
  summary: Villholth and colleagues applied chloride at the surface of three agricultural
    plots of about 1,000 square metres each in the Syv Creek catchment. The glacial
    till soil drained to tile lines approximately 1.2 metres below ground. Drain-water
    chloride rose within a few hours of surface application. The concentration increased
    about twentyfold for plot 2 and four hundredfold for plot 3. These magnitudes
    describe two individual breakthroughs. From the start of tracer application to
    its first breakthrough at the drain in plot 3, net precipitation totalled 3.3
    millimetres. The period was site- and event-specific. In separate field infiltration
    observations, the investigators traced dye along individual earthworm channels
    to depths of 0.9 and 1.1 metres. These observations demonstrate continuity of
    particular flow paths in the till soil.
  target_ids:
  - habitatmech:GOLD.2629126433
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: syv-creek-glacial-till-preferential-flow
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Surface-applied chloride reached a drain at 1.2 m depth within hours
  description: Villholth and colleagues applied chloride at the surface of three agricultural
    plots of about 1,000 square metres each in the Syv Creek catchment. The glacial
    till soil drained to tile lines approximately 1.2 metres below ground. Drain-water
    chloride rose within a few hours of surface application. The concentration increased
    about twentyfold for plot 2 and four hundredfold for plot 3. These magnitudes
    describe two individual breakthroughs. From the start of tracer application to
    its first breakthrough at the drain in plot 3, net precipitation totalled 3.3
    millimetres. The period was site- and event-specific. In separate field infiltration
    observations, the investigators traced dye along individual earthworm channels
    to depths of 0.9 and 1.1 metres. These observations demonstrate continuity of
    particular flow paths in the till soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the two measured breakthroughs, the event-specific precipitation
    and the independent dye observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the plot labels for the two chloride concentration changes.
  - Treat net precipitation as the measured amount before one event, without generalizing
    it into a threshold.
  target_ids:
  - habitatmech:GOLD.2629126433
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacial_till.yaml
    role: Authoritative study graph
limitations:
- The field plots differed in moisture and tracer application conditions.
- The observations identify rapid preferential transport. They do not determine a
  unique pore size or a universal proportion of flow through worm channels.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T012356Z-chelmza-till-soil-carbonate
  relationship: The current record includes a Peruvian fertilization experiment and
    Polish soil carbonate profiles. The Danish field study measures water and solute
    transport in macroporous till soil.
```
