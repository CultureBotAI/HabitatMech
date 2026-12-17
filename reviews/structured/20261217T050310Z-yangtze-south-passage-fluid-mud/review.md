# Field thickness, duration and near-bed concentration of transient Yangtze estuarine mud

- Review: 20261217T050310Z-yangtze-south-passage-fluid-mud
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T04:59:52.785361Z
- Finished UTC: 2026-12-17T05:03:10.871097Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The investigators located the upper boundary at a suspended sediment concentration of 10 kg/m³ in acoustic profiles and measured its height above the acoustic bed. The first event (F1) reached a maximum thickness of 0.18 m and lasted 70 minutes. The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports event duration separately from maximum thickness. At a nominal height of 0.27 m above the bed, maximum suspended sediment concentration reached 34.50 kg/m³ during F3 and 34.13 kg/m³ during F5. Each exceeded the 10 kg/m³ fluid-mud criterion at that sensor. By comparison, the 6.01 kg/m³ maximum at the same height during F1 was above the thinner mud layer.

## Scope And Provenance

A seabed tripod recorded near-bed profiles from December 22 to 31, 2018. Six fluid-mud events appeared at high slack water and dissipated during the ensuing ebb. All observations came from this single deployment.

Selection: At a station near the South Passage mouth bar in the Yangtze estuary, Wu and colleagues observed layers of suspended fine sediment dense enough to qualify as fluid mud by the study criterion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000001 | data/habitats/other/mud.yaml | generated | mud |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000001 | The native validation passed. |
| overlay | passed | True | ENVO:01000001 | The native validation passed. |
| strict | passed | True | ENVO:01000001 | The native validation passed. |

## Scientific And Domain Assessments

### Observed tidal contrasts in fluid mud

evidence: supported. Targets: ENVO:01000001.

The optical turbidity record was calibrated to suspended sediment concentration. Acoustic profiles were calibrated against the optical record at 0.02 m vertical resolution. Fixed-height optical samples and acoustic thickness estimates represent different observations. Event-level maxima need not coincide in time. The field series documents the timing, thickness and concentration of transient mud at one station. It does not separate sediment advected into the site from sediment resuspended locally. Calculated transport rates and modeled bed liquefaction are outside this evidence.

## Findings

### F1: The mud record lacks the directly observed physical changes in Yangtze South Passage fluid mud

minor / open / confirmed; issue key: yangtze-south-passage-fluid-mud.

A separate native study incubated mud-volcano material from the Junggar Basin with a sulfate amendment and carbon tracer. The new field measurements concern water-rich estuarine mud in place. PREGO records 126 TAXON associations independently of either study. The investigators located the upper boundary at a suspended sediment concentration of 10 kg/m³ in acoustic profiles and measured its height above the acoustic bed. The first event (F1) reached a maximum thickness of 0.18 m and lasted 70 minutes. The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports event duration separately from maximum thickness.

## Recommended Actions And Acceptance Checks

### ACT1

Add the measured Yangtze South Passage fluid-mud thickness, duration and near-bed sediment concentration.

- Preserve the Junggar Basin incubation and original PREGO source.
- Separate the 0.27 m sensor from the acoustic bed-to-boundary thickness and mark F1 as overlying water at that sensor.
- Keep temporal co-occurrence and local mechanisms distinct.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/prego_habitats.tsv; PREGO mud entry | supports | A separate native study incubated mud-volcano material from the Junggar Basin with a sulfate amendment and carbon tracer. The new field measurements concern water-rich estuarine mud in place. PREGO records 126 TAXON associations independently of either study. |
| E2 | reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml; Original native mud-volcano tracer assessment | supports | A separate native study incubated mud-volcano material from the Junggar Basin with a sulfate amendment and carbon tracer. The new field measurements concern water-rich estuarine mud in place. PREGO records 126 TAXON associations independently of either study. |
| E3 | https://doi.org/10.3389/fmars.2023.1323692; Methods §§3.1–3.2, Figures 1–4 and Table 1 | supports | At a station near the South Passage mouth bar in the Yangtze estuary, Wu and colleagues observed layers of suspended fine sediment dense enough to qualify as fluid mud by the study criterion. A seabed tripod recorded near-bed profiles from December 22 to 31, 2018. Six fluid-mud events appeared at high slack water and dissipated during the ensuing ebb. All observations came from this single deployment. The optical turbidity record was calibrated to suspended sediment concentration. Acoustic profiles were calibrated against the optical record at 0.02 m vertical resolution. Fixed-height optical samples and acoustic thickness estimates represent different observations. Event-level maxima need not coincide in time. |
| E4 | https://doi.org/10.3389/fmars.2023.1323692; Table 3 and Results §4.2, event duration and profile maximum | supports | The investigators located the upper boundary at a suspended sediment concentration of 10 kg/m³ in acoustic profiles and measured its height above the acoustic bed. The first event (F1) reached a maximum thickness of 0.18 m and lasted 70 minutes. The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports event duration separately from maximum thickness. |
| E5 | https://doi.org/10.3389/fmars.2023.1323692; Table 3 and Figures 3A and 5G, fixed-height sensor | supports | At a nominal height of 0.27 m above the bed, maximum suspended sediment concentration reached 34.50 kg/m³ during F3 and 34.13 kg/m³ during F5. Each exceeded the 10 kg/m³ fluid-mud criterion at that sensor. By comparison, the 6.01 kg/m³ maximum at the same height during F1 was above the thinner mud layer. |

## Limits And Additional Notes

- The field series documents the timing, thickness and concentration of transient mud at one station. It does not separate sediment advected into the site from sediment resuspended locally. Calculated transport rates and modeled bed liquefaction are outside this evidence.
- The six episodes share one fixed site. The 0.27 m fixed sensor is above the first layer and F4 contains a small discrepancy between its acoustic thickness and the separate concentration sensor. Only the unambiguous F3 and F5 within-layer maxima are compared.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T050310Z-yangtze-south-passage-fluid-mud
kind: record
repository: CultureBotAI/HabitatMech
title: Field thickness, duration and near-bed concentration of transient Yangtze estuarine
  mud
started_at: '2026-12-17T04:59:52.785361Z'
finished_at: '2026-12-17T05:03:10.871097Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A second reader confirmed the Table 3 values, thickness definition,
    single deployment and the position of the 0.27 m sensor above the first event.
    The upper boundary and sensor record alone cannot assign a transport mechanism.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The investigators located the upper boundary at a suspended sediment concentration
  of 10 kg/m³ in acoustic profiles and measured its height above the acoustic bed.
  The first event (F1) reached a maximum thickness of 0.18 m and lasted 70 minutes.
  The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports event duration
  separately from maximum thickness. At a nominal height of 0.27 m above the bed,
  maximum suspended sediment concentration reached 34.50 kg/m³ during F3 and 34.13
  kg/m³ during F5. Each exceeded the 10 kg/m³ fluid-mud criterion at that sensor.
  By comparison, the 6.01 kg/m³ maximum at the same height during F1 was above the
  thinner mud layer.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/other/mud.yaml
    sha256: 89589bcd4b9c927de85b02209a5c234b717a4ccb8812e07fae200158a3f273d6
    role: target
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml
    sha256: 25491318728c9bc8c318e034c2728c9fc7bc940f15b17ef1c357f516171cc9b2
    role: context
targets:
- target_id: ENVO:01000001
  label: mud
  path: data/habitats/other/mud.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Authoritative study graph
scope:
  description: A seabed tripod recorded near-bed profiles from December 22 to 31,
    2018. Six fluid-mud events appeared at high slack water and dissipated during
    the ensuing ebb. All observations came from this single deployment.
  selection: At a station near the South Passage mouth bar in the Yangtze estuary,
    Wu and colleagues observed layers of suspended fine sediment dense enough to qualify
    as fluid mud by the study criterion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000001
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: PREGO mud entry
  summary: A separate native study incubated mud-volcano material from the Junggar
    Basin with a sulfate amendment and carbon tracer. The new field measurements concern
    water-rich estuarine mud in place. PREGO records 126 TAXON associations independently
    of either study.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
  accessed_at: '2026-12-17T05:03:10.871097Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml
  locator: Original native mud-volcano tracer assessment
  summary: A separate native study incubated mud-volcano material from the Junggar
    Basin with a sulfate amendment and carbon tracer. The new field measurements concern
    water-rich estuarine mud in place. PREGO records 126 TAXON associations independently
    of either study.
  snapshot_sha256: 25491318728c9bc8c318e034c2728c9fc7bc940f15b17ef1c357f516171cc9b2
  accessed_at: '2026-12-17T05:03:10.871097Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2023.1323692
  locator: Methods §§3.1–3.2, Figures 1–4 and Table 1
  summary: At a station near the South Passage mouth bar in the Yangtze estuary, Wu
    and colleagues observed layers of suspended fine sediment dense enough to qualify
    as fluid mud by the study criterion. A seabed tripod recorded near-bed profiles
    from December 22 to 31, 2018. Six fluid-mud events appeared at high slack water
    and dissipated during the ensuing ebb. All observations came from this single
    deployment. The optical turbidity record was calibrated to suspended sediment
    concentration. Acoustic profiles were calibrated against the optical record at
    0.02 m vertical resolution. Fixed-height optical samples and acoustic thickness
    estimates represent different observations. Event-level maxima need not coincide
    in time.
  snapshot_sha256: 8d1e67bda6f821735f550a57b17fc90cb88901a27cec64236c01d8a447881778
  accessed_at: '2026-12-17T05:03:10.871097Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2023.1323692
  locator: Table 3 and Results §4.2, event duration and profile maximum
  summary: The investigators located the upper boundary at a suspended sediment concentration
    of 10 kg/m³ in acoustic profiles and measured its height above the acoustic bed.
    The first event (F1) reached a maximum thickness of 0.18 m and lasted 70 minutes.
    The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports event duration
    separately from maximum thickness.
  snapshot_sha256: 8d1e67bda6f821735f550a57b17fc90cb88901a27cec64236c01d8a447881778
  accessed_at: '2026-12-17T05:03:10.871097Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmars.2023.1323692
  locator: Table 3 and Figures 3A and 5G, fixed-height sensor
  summary: At a nominal height of 0.27 m above the bed, maximum suspended sediment
    concentration reached 34.50 kg/m³ during F3 and 34.13 kg/m³ during F5. Each exceeded
    the 10 kg/m³ fluid-mud criterion at that sensor. By comparison, the 6.01 kg/m³
    maximum at the same height during F1 was above the thinner mud layer.
  snapshot_sha256: 8d1e67bda6f821735f550a57b17fc90cb88901a27cec64236c01d8a447881778
  accessed_at: '2026-12-17T05:03:10.871097Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/other/mud.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/yangtze-south-passage-fluid-mud/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/yangtze-south-passage-fluid-mud/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/yangtze-south-passage-fluid-mud/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Observed tidal contrasts in fluid mud
  outcome: supported
  summary: The optical turbidity record was calibrated to suspended sediment concentration.
    Acoustic profiles were calibrated against the optical record at 0.02 m vertical
    resolution. Fixed-height optical samples and acoustic thickness estimates represent
    different observations. Event-level maxima need not coincide in time. The field
    series documents the timing, thickness and concentration of transient mud at one
    station. It does not separate sediment advected into the site from sediment resuspended
    locally. Calculated transport rates and modeled bed liquefaction are outside this
    evidence.
  target_ids:
  - ENVO:01000001
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: yangtze-south-passage-fluid-mud
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The mud record lacks the directly observed physical changes in Yangtze South
    Passage fluid mud
  description: A separate native study incubated mud-volcano material from the Junggar
    Basin with a sulfate amendment and carbon tracer. The new field measurements concern
    water-rich estuarine mud in place. PREGO records 126 TAXON associations independently
    of either study. The investigators located the upper boundary at a suspended sediment
    concentration of 10 kg/m³ in acoustic profiles and measured its height above the
    acoustic bed. The first event (F1) reached a maximum thickness of 0.18 m and lasted
    70 minutes. The third (F3) reached 0.32 m and lasted 130 minutes. Table 3 reports
    event duration separately from maximum thickness.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:01000001
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the measured Yangtze South Passage fluid-mud thickness, duration
    and near-bed sediment concentration.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the Junggar Basin incubation and original PREGO source.
  - Separate the 0.27 m sensor from the acoustic bed-to-boundary thickness and mark
    F1 as overlying water at that sensor.
  - Keep temporal co-occurrence and local mechanisms distinct.
  target_ids:
  - ENVO:01000001
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Authoritative study graph
limitations:
- The field series documents the timing, thickness and concentration of transient
  mud at one station. It does not separate sediment advected into the site from sediment
  resuspended locally. Calculated transport rates and modeled bed liquefaction are
  outside this evidence.
- The six episodes share one fixed site. The 0.27 m fixed sensor is above the first
  layer and F4 contains a small discrepancy between its acoustic thickness and the
  separate concentration sensor. Only the unambiguous F3 and F5 within-layer maxima
  are compared.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T000511Z-mud-material-sulfate-tracer-response
  relationship: follows_up
```
