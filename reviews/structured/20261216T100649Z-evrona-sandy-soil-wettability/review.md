# Water repellency and estimated storm infiltration at an oil-affected sandy channel surface in Evrona

- Review: 20261216T100649Z-evrona-sandy-soil-wettability
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:04:46.321741Z
- Finished UTC: 2026-12-16T10:06:49.927547Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The oil-affected sandy surface overlay a strongly water-repellent upper profile. During an October 2018 storm, the authors estimated less infiltration through this channel profile than through the adjacent clean channel.

## Scope And Provenance

At the downstream station in the Evrona basin, Israel, researchers compared an oil-affected channel with an adjacent clean channel about 10 m away. The affected surface sample contained 90% sand. Table 1 describes bedded sand and gravel in the upper unit. Visible oil extended 10 to 26 cm deep across the trench.

Selection: The native record defines sandy soil affected by oil. The focal material is the sandy surface of the oil-affected downstream channel.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |

## Scientific And Domain Assessments

### Surface soil water repellency and a paired storm infiltration estimate at the downstream Evrona monitoring station

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

At the downstream station in the Evrona basin, Israel, researchers compared an oil-affected channel with an adjacent clean channel about 10 m away. The affected surface sample contained 90% sand. Table 1 describes bedded sand and gravel in the upper unit. Visible oil extended 10 to 26 cm deep across the trench. Figure 17 and its accompanying results describe very severe water repellency in the upper 30 cm of the affected trench, assessed by droplet penetration time and ethanol droplet tests. Both indices decreased with depth. The sand fraction of 90% was measured at the surface. For the rain and runoff event of 20 October 2018, the investigators calculated 11 mm of infiltrated water in the affected channel and 43 mm in the adjacent clean channel using their soil water measurements (Figures 19–20 and accompanying text). These totals include water that reached the channels as runoff. The cumulative infiltration estimate describes a channel profile during one event. The two channels were observed in place. Their comparison cannot isolate the contributions of oil exposure, channel geometry, and incoming runoff. The profile also contains deeper silt- and gypsum-rich material.

## Findings

### F1: The downstream Evrona station links a verified sandy, oil-affected surface with measured wettability and storm infiltration

minor / open / confirmed; issue key: evrona-sandy-soil-wettability.

At the downstream station in the Evrona basin, Israel, researchers compared an oil-affected channel with an adjacent clean channel about 10 m away. The affected surface sample contained 90% sand. Table 1 describes bedded sand and gravel in the upper unit. Visible oil extended 10 to 26 cm deep across the trench. Figure 17 and its accompanying results describe very severe water repellency in the upper 30 cm of the affected trench, assessed by droplet penetration time and ethanol droplet tests. Both indices decreased with depth. The sand fraction of 90% was measured at the surface. For the rain and runoff event of 20 October 2018, the investigators calculated 11 mm of infiltrated water in the affected channel and 43 mm in the adjacent clean channel using their soil water measurements (Figures 19–20 and accompanying text). These totals include water that reached the channels as runoff. The cumulative infiltration estimate describes a channel profile during one event. The two channels were observed in place. Their comparison cannot isolate the contributions of oil exposure, channel geometry, and incoming runoff. The profile also contains deeper silt- and gypsum-rich material.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured water repellency profile and the event-specific comparison of estimated infiltration at the downstream Evrona station.

- Verify the affected surface texture and visible oil depth against Table 1 and Figure 13.
- Trace the repellency measurements to Figure 17 and the October 2018 paired infiltration estimates to Figures 19–20 and their accompanying text.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml; Native identity and source attestation | supports | The native record defines sandy soil affected by oil. The focal material is the sandy surface of the oil-affected downstream channel. |
| E2 | https://www.gov.il/BlobFolder/dynamiccollectorresultitem/164_2_1/he/research_sviva_164-2-1.pdf; Final project report submitted 18 June 2020. Field monitoring, Tables 1–2, Figures 13, 17 and 19–20, printed pp. 16–19 and 33–38. | supports | The investigators measured particle size and water repellency, and used soil water measurements to estimate infiltration in adjacent channels during a rain and runoff event. |

## Limits And Additional Notes

- The cumulative infiltration estimate describes a channel profile during one event. The two channels were observed in place. Their comparison cannot isolate the contributions of oil exposure, channel geometry, and incoming runoff. The profile also contains deeper silt- and gypsum-rich material.
- Microbial activity, oil degradation rates, preferential flow pathways and basin-scale effects were outside this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T100649Z-evrona-sandy-soil-wettability
kind: record
repository: CultureBotAI/HabitatMech
title: Water repellency and estimated storm infiltration at an oil-affected sandy
  channel surface in Evrona
started_at: '2026-12-16T10:04:46.321741Z'
finished_at: '2026-12-16T10:06:49.927547Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the agency-hosted original project report, checked the
    downstream surface texture separately from the profile, and distinguished measured
    wetting from interpretations of preferential flow.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The oil-affected sandy surface overlay a strongly water-repellent upper profile.
  During an October 2018 storm, the authors estimated less infiltration through this
  channel profile than through the adjacent clean channel.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: 677288d295bf9a15da989157801183b235f885617af6a8b78b7e005dec8cfc3d
    role: target
  - path: reviews/structured/20261211T161229Z-oil-sandy-soil-solution-treatment/review.yaml
    sha256: d62c87fffb651fdb215683e1289befa17e8059efc5d482986fbbbae655ac1264
    role: context
targets:
- target_id: habitatmech:GOLD.b689001db7
  label: oil-contaminated sandy soil
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
scope:
  description: At the downstream station in the Evrona basin, Israel, researchers
    compared an oil-affected channel with an adjacent clean channel about 10 m away.
    The affected surface sample contained 90% sand. Table 1 describes bedded sand
    and gravel in the upper unit. Visible oil extended 10 to 26 cm deep across the
    trench.
  selection: The native record defines sandy soil affected by oil. The focal material
    is the sandy surface of the oil-affected downstream channel.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  locator: Native identity and source attestation
  summary: The native record defines sandy soil affected by oil. The focal material
    is the sandy surface of the oil-affected downstream channel.
  snapshot_sha256: 677288d295bf9a15da989157801183b235f885617af6a8b78b7e005dec8cfc3d
  accessed_at: '2026-12-16T10:06:49.927547Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://www.gov.il/BlobFolder/dynamiccollectorresultitem/164_2_1/he/research_sviva_164-2-1.pdf
  locator: Final project report submitted 18 June 2020. Field monitoring, Tables 1–2,
    Figures 13, 17 and 19–20, printed pp. 16–19 and 33–38.
  summary: The investigators measured particle size and water repellency, and used
    soil water measurements to estimate infiltration in adjacent channels during a
    rain and runoff event.
  snapshot_sha256: 39243bfac355b042eecc6c5a9e95cb6a8db1af7eede43f0ff3f7d0dd44cb40b7
  accessed_at: '2026-12-16T10:06:49.927547Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/evrona-sandy-soil-wettability/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/evrona-sandy-soil-wettability/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/evrona-sandy-soil-wettability/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Surface soil water repellency and a paired storm infiltration estimate at
    the downstream Evrona monitoring station
  outcome: supported
  summary: At the downstream station in the Evrona basin, Israel, researchers compared
    an oil-affected channel with an adjacent clean channel about 10 m away. The affected
    surface sample contained 90% sand. Table 1 describes bedded sand and gravel in
    the upper unit. Visible oil extended 10 to 26 cm deep across the trench. Figure
    17 and its accompanying results describe very severe water repellency in the upper
    30 cm of the affected trench, assessed by droplet penetration time and ethanol
    droplet tests. Both indices decreased with depth. The sand fraction of 90% was
    measured at the surface. For the rain and runoff event of 20 October 2018, the
    investigators calculated 11 mm of infiltrated water in the affected channel and
    43 mm in the adjacent clean channel using their soil water measurements (Figures
    19–20 and accompanying text). These totals include water that reached the channels
    as runoff. The cumulative infiltration estimate describes a channel profile during
    one event. The two channels were observed in place. Their comparison cannot isolate
    the contributions of oil exposure, channel geometry, and incoming runoff. The
    profile also contains deeper silt- and gypsum-rich material.
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: evrona-sandy-soil-wettability
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The downstream Evrona station links a verified sandy, oil-affected surface
    with measured wettability and storm infiltration
  description: At the downstream station in the Evrona basin, Israel, researchers
    compared an oil-affected channel with an adjacent clean channel about 10 m away.
    The affected surface sample contained 90% sand. Table 1 describes bedded sand
    and gravel in the upper unit. Visible oil extended 10 to 26 cm deep across the
    trench. Figure 17 and its accompanying results describe very severe water repellency
    in the upper 30 cm of the affected trench, assessed by droplet penetration time
    and ethanol droplet tests. Both indices decreased with depth. The sand fraction
    of 90% was measured at the surface. For the rain and runoff event of 20 October
    2018, the investigators calculated 11 mm of infiltrated water in the affected
    channel and 43 mm in the adjacent clean channel using their soil water measurements
    (Figures 19–20 and accompanying text). These totals include water that reached
    the channels as runoff. The cumulative infiltration estimate describes a channel
    profile during one event. The two channels were observed in place. Their comparison
    cannot isolate the contributions of oil exposure, channel geometry, and incoming
    runoff. The profile also contains deeper silt- and gypsum-rich material.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured water repellency profile and the event-specific comparison
    of estimated infiltration at the downstream Evrona station.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the affected surface texture and visible oil depth against Table 1 and
    Figure 13.
  - Trace the repellency measurements to Figure 17 and the October 2018 paired infiltration
    estimates to Figures 19–20 and their accompanying text.
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
limitations:
- The cumulative infiltration estimate describes a channel profile during one event.
  The two channels were observed in place. Their comparison cannot isolate the contributions
  of oil exposure, channel geometry, and incoming runoff. The profile also contains
  deeper silt- and gypsum-rich material.
- Microbial activity, oil degradation rates, preferential flow pathways and basin-scale
  effects were outside this comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T161229Z-oil-sandy-soil-solution-treatment
  relationship: The previous study measured a nutrient amendment response in sandy
    soil from a fuel station. The Evrona field comparison addresses wetting and storm
    infiltration.
```
