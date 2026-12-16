# Salt ridge regrowth after shallow flooding at Owens Lake

- Review: 20261216T155801Z-owens-lake-salt-pan-crust
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:56:57.262199Z
- Finished UTC: 2026-12-16T15:58:01.185891Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two camera records from Owens Lake show when exposed salt crust began to regrow after shallow flooding. One sequence also allowed the researchers to estimate ridge growth over 20 days.

## Scope And Provenance

Crust exposure and subsequent ridge growth at the two monitored sites in spring 2018.

Selection: Three GOLD paths attest a saline pan, including a salt flat under terrestrial soil. Owens Lake exposes a salt pan with polygonal crust. The study followed the crust itself through flooding and exposure.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000279 | data/habitats/terrestrial/saline_pan.yaml | generated | saline pan |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000279 | The native validation passed. |
| overlay | passed | True | ENVO:00000279 | The native validation passed. |
| strict | passed | True | ENVO:00000279 | The native validation passed. |

## Scientific And Domain Assessments

### Salt ridge regrowth at two flooded salt pan sites

evidence: supported. Targets: ENVO:00000279.

Two sites on the Owens Lake salt pan were shallowly flooded for dust control. The investigators assembled morning photographs into time series at T16 P1 and T2-5 P3 in spring 2018. At the two monitored sites, visible crust growth began in late March or early April as the water table fell below the crust surface. At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from the image scale, about 2 mm per day.

## Findings

### F1: Field photography documented when crust regrowth began and how rapidly a ridge grew

minor / open / confirmed; issue key: owens-lake-salt-pan-crust.

Two sites on the Owens Lake salt pan were shallowly flooded for dust control. The investigators assembled morning photographs into time series at T16 P1 and T2-5 P3 in spring 2018. At the two monitored sites, visible crust growth began in late March or early April as the water table fell below the crust surface. At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from the image scale, about 2 mm per day.

## Recommended Actions And Acceptance Checks

### ACT1

Add the timing and scale of salt ridge regrowth to the saline pan graph collection.

- Match both field sites to the archived image series.
- Attribute the numerical growth estimate to T16 P1.
- Keep the existing tracer study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/saline_pan.yaml; Native identity and source attestation | supports | Three GOLD paths attest a saline pan, including a salt flat under terrestrial soil. Owens Lake exposes a salt pan with polygonal crust. The study followed the crust itself through flooding and exposure. |
| E2 | https://doi.org/10.5194/essd-12-2881-2020; Sections 2.2.11 and 2.4.6. | supports | Two camera records from Owens Lake show when exposed salt crust began to regrow after shallow flooding. One sequence also allowed the researchers to estimate ridge growth over 20 days. |
| E3 | https://doi.org/10.1594/PANGAEA.911054; Image catalogue, morning_timelapse entries for OwensLake_T16_P1 and OwensLake_T2-5_P3. | supports | The archive identifies one morning image sequence at each of the named sites. |
| E4 | https://doi.org/10.5194/essd-12-2881-2020; Sections 2.2.11 and 2.3.8, camera locations and usable time series. | supports | Two sites on the Owens Lake salt pan were shallowly flooded for dust control. The investigators assembled morning photographs into time series at T16 P1 and T2-5 P3 in spring 2018. |
| E5 | https://doi.org/10.5194/essd-12-2881-2020; Section 2.4.6, onset of regrowth at the two sites. | supports | At the two monitored sites, visible crust growth began in late March or early April as the water table fell below the crust surface. |
| E6 | https://doi.org/10.5194/essd-12-2881-2020; Section 2.4.6, growth estimate from the lower-right portion of the T16 P1 sequence. | supports | At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from the image scale, about 2 mm per day. |

## Limits And Additional Notes

- The cameras sampled two managed flooding sites. Exposure coincided with seasonal drying and was not experimentally isolated.
- The growth estimate comes from the scale in images at one site. The study did not measure a universal growth rate or a subsurface flow velocity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T155801Z-owens-lake-salt-pan-crust
kind: record
repository: CultureBotAI/HabitatMech
title: Salt ridge regrowth after shallow flooding at Owens Lake
started_at: '2026-12-16T15:56:57.262199Z'
finished_at: '2026-12-16T15:58:01.185891Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original field methods and results and matched both
    camera sites to the authors’ archived time-series catalogue.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two camera records from Owens Lake show when exposed salt crust began to
  regrow after shallow flooding. One sequence also allowed the researchers to estimate
  ridge growth over 20 days.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/saline_pan.yaml
    sha256: abc21c01391f15ae9ab8912f8ebc78678ad161f90562152bb0e634280ed885c7
    role: target
  - path: reviews/structured/20261211T212316Z-saline-pan-conversion-and-parent-repair/review.yaml
    sha256: 4dcbf6b604f6439844a654df9e8c4c5a0da560d8e39b19b6258eebb24005c246
    role: context
targets:
- target_id: ENVO:00000279
  label: saline pan
  path: data/habitats/terrestrial/saline_pan.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
scope:
  description: Crust exposure and subsequent ridge growth at the two monitored sites
    in spring 2018.
  selection: Three GOLD paths attest a saline pan, including a salt flat under terrestrial
    soil. Owens Lake exposes a salt pan with polygonal crust. The study followed the
    crust itself through flooding and exposure.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000279
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/saline_pan.yaml
  locator: Native identity and source attestation
  summary: Three GOLD paths attest a saline pan, including a salt flat under terrestrial
    soil. Owens Lake exposes a salt pan with polygonal crust. The study followed the
    crust itself through flooding and exposure.
  snapshot_sha256: abc21c01391f15ae9ab8912f8ebc78678ad161f90562152bb0e634280ed885c7
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/essd-12-2881-2020
  locator: Sections 2.2.11 and 2.4.6.
  summary: Two camera records from Owens Lake show when exposed salt crust began to
    regrow after shallow flooding. One sequence also allowed the researchers to estimate
    ridge growth over 20 days.
  snapshot_sha256: 2a4e4d2cbae3ade774720748eb1430901d9cfea3a59424ef0cd8644b53a363ac
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1594/PANGAEA.911054
  locator: Image catalogue, morning_timelapse entries for OwensLake_T16_P1 and OwensLake_T2-5_P3.
  summary: The archive identifies one morning image sequence at each of the named
    sites.
  snapshot_sha256: e42c9f470054c912a947e2c90813436482d1c2ac5c7123d8c8b0ac8789dec050
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/essd-12-2881-2020
  locator: Sections 2.2.11 and 2.3.8, camera locations and usable time series.
  summary: Two sites on the Owens Lake salt pan were shallowly flooded for dust control.
    The investigators assembled morning photographs into time series at T16 P1 and
    T2-5 P3 in spring 2018.
  snapshot_sha256: 2a4e4d2cbae3ade774720748eb1430901d9cfea3a59424ef0cd8644b53a363ac
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5194/essd-12-2881-2020
  locator: Section 2.4.6, onset of regrowth at the two sites.
  summary: At the two monitored sites, visible crust growth began in late March or
    early April as the water table fell below the crust surface.
  snapshot_sha256: 2a4e4d2cbae3ade774720748eb1430901d9cfea3a59424ef0cd8644b53a363ac
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.5194/essd-12-2881-2020
  locator: Section 2.4.6, growth estimate from the lower-right portion of the T16
    P1 sequence.
  summary: At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from
    the image scale, about 2 mm per day.
  snapshot_sha256: 2a4e4d2cbae3ade774720748eb1430901d9cfea3a59424ef0cd8644b53a363ac
  accessed_at: '2026-12-16T15:58:01.185891Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/saline_pan.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/owens-lake-salt-pan-crust/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/owens-lake-salt-pan-crust/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/owens-lake-salt-pan-crust/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000279
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Salt ridge regrowth at two flooded salt pan sites
  outcome: supported
  summary: Two sites on the Owens Lake salt pan were shallowly flooded for dust control.
    The investigators assembled morning photographs into time series at T16 P1 and
    T2-5 P3 in spring 2018. At the two monitored sites, visible crust growth began
    in late March or early April as the water table fell below the crust surface.
    At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from the
    image scale, about 2 mm per day.
  target_ids:
  - ENVO:00000279
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: owens-lake-salt-pan-crust
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field photography documented when crust regrowth began and how rapidly a
    ridge grew
  description: Two sites on the Owens Lake salt pan were shallowly flooded for dust
    control. The investigators assembled morning photographs into time series at T16
    P1 and T2-5 P3 in spring 2018. At the two monitored sites, visible crust growth
    began in late March or early April as the water table fell below the crust surface.
    At T16 P1 the authors estimated 30–50 mm of ridge growth over 20 days from the
    image scale, about 2 mm per day.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the timing and scale of salt ridge regrowth to the saline pan graph
    collection.
  finding_ids:
  - F1
  acceptance_checks:
  - Match both field sites to the archived image series.
  - Attribute the numerical growth estimate to T16 P1.
  - Keep the existing tracer study.
  target_ids:
  - ENVO:00000279
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/saline_pan.yaml
    role: Authoritative study graph
limitations:
- The cameras sampled two managed flooding sites. Exposure coincided with seasonal
  drying and was not experimentally isolated.
- The growth estimate comes from the scale in images at one site. The study did not
  measure a universal growth rate or a subsurface flow velocity.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T212316Z-saline-pan-conversion-and-parent-repair
  relationship: The earlier review covers tracer conversion and the habitat hierarchy.
    This study concerns the exposed salt crust through a flooding cycle.
```
