# Three-year changes in extractable weathered oil in planted field loam at Huimanguillo

- Review: 20261217T010527Z-huimanguillo-weathered-oil-loam-field
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:04:16.338982Z
- Finished UTC: 2026-12-17T01:05:27.883676Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Extractable weathered oil in planted field loam declined by 71% over three years in the zone starting at 60,916 mg/kg and by 49.1% in the zone starting at 119,373 mg/kg.

## Scope And Provenance

Weathered oil in loam of a seasonally flooded farm in Tabasco, Mexico, from 2010 to 2013. The selected time series follow two of four oil-affected zones.

Selection: The authors used composite samples to determine texture and classified the soils in all five field zones as loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8d970fad66ed60359c1bea6832629beb1d17e5c2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6df8395f3e | data/habitats/terrestrial/contaminated_loam_soil.yaml | generated | contaminated loam soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.6df8395f3e | The native validation passed. |

## Scientific And Domain Assessments

### Changes in extractable oil in field loam after plot preparation and planting

evidence: supported. Targets: habitatmech:GOLD.6df8395f3e.

All five field zones at the Huimanguillo farm were classified as loam. Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The plots were replanted and fenced, and sampled annually for three years. Zone 1 started at 60,916 mg/kg dry soil. Its extractable oil concentration declined by 38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36. Zone 4 started at 119,373 mg/kg dry soil. Its extractable oil concentration declined by 30.0%, 48.2% and 49.1% relative to baseline at months 12, 24 and 36.

## Findings

### F1: Extractable oil declined over three years in both selected field zones

minor / open / confirmed; issue key: huimanguillo-weathered-oil-loam-field.

All five field zones at the Huimanguillo farm were classified as loam. Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The plots were replanted and fenced, and sampled annually for three years. Zone 1 started at 60,916 mg/kg dry soil. Its extractable oil concentration declined by 38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36. Zone 4 started at 119,373 mg/kg dry soil. Its extractable oil concentration declined by 30.0%, 48.2% and 49.1% relative to baseline at months 12, 24 and 36.

## Recommended Actions And Acceptance Checks

### ACT1

Add the time series and its zone-specific baseline for each selected plot.

- Verify the soil texture and field treatments.
- Use each zone’s own baseline as the denominator.
- Preserve the limits on attribution of petroleum losses.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_loam_soil.yaml; Native identity and source attestation | supports | The authors used composite samples to determine texture and classified the soils in all five field zones as loam. |
| E2 | https://doi.org/10.1080/15226514.2016.1156632; Methods, collection of soil and establishment of experiment, and Table 1. | supports | All five field zones at the Huimanguillo farm were classified as loam. Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The plots were replanted and fenced, and sampled annually for three years. |
| E3 | https://doi.org/10.1080/15226514.2016.1156632; Table 1, Figure 3 and Results. Zone 1. | supports | Zone 1 started at 60,916 mg/kg dry soil. Its extractable oil concentration declined by 38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36. |
| E4 | https://doi.org/10.1080/15226514.2016.1156632; Table 1, Figure 3 and Results. Zone 4. | supports | Zone 4 started at 119,373 mg/kg dry soil. Its extractable oil concentration declined by 30.0%, 48.2% and 49.1% relative to baseline at months 12, 24 and 36. |

## Limits And Additional Notes

- Every zone was planted and fenced. The lower-oil reference zone also contained some weathered oil.
- Subsamples within a zone shared the same plot. Differences between zones cannot isolate the effect of starting concentration.
- Extractable oil concentration does not distinguish microbial mineralization, transport and other losses.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T010527Z-huimanguillo-weathered-oil-loam-field
kind: record
repository: CultureBotAI/HabitatMech
title: Three-year changes in extractable weathered oil in planted field loam at Huimanguillo
started_at: '2026-12-17T01:04:16.338982Z'
finished_at: '2026-12-17T01:05:27.883676Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the author-deposited article, its description of the
    field design, Table 1, Figure 3 and both time series in the Results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Extractable weathered oil in planted field loam declined by 71% over three
  years in the zone starting at 60,916 mg/kg and by 49.1% in the zone starting at
  119,373 mg/kg.
source:
  git_revision: 8d970fad66ed60359c1bea6832629beb1d17e5c2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_loam_soil.yaml
    sha256: 8829555b2cbc02f0b082b467966f46968b6a0dea84e207bfc7582c1e7f0b5d3a
    role: target
  - path: reviews/structured/20261216T140930Z-purdue-oil-loam-wettability/review.yaml
    sha256: 0a6ac4c80368c6840d417b1ee9dff29f25a032cf23506e4fd6bf75dde53700e7
    role: context
targets:
- target_id: habitatmech:GOLD.6df8395f3e
  label: contaminated loam soil
  path: data/habitats/terrestrial/contaminated_loam_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
scope:
  description: Weathered oil in loam of a seasonally flooded farm in Tabasco, Mexico,
    from 2010 to 2013. The selected time series follow two of four oil-affected zones.
  selection: The authors used composite samples to determine texture and classified
    the soils in all five field zones as loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6df8395f3e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_loam_soil.yaml
  locator: Native identity and source attestation
  summary: The authors used composite samples to determine texture and classified
    the soils in all five field zones as loam.
  snapshot_sha256: 8829555b2cbc02f0b082b467966f46968b6a0dea84e207bfc7582c1e7f0b5d3a
  accessed_at: '2026-12-17T01:05:27.883676Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/15226514.2016.1156632
  locator: Methods, collection of soil and establishment of experiment, and Table
    1.
  summary: All five field zones at the Huimanguillo farm were classified as loam.
    Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The
    plots were replanted and fenced, and sampled annually for three years.
  snapshot_sha256: b19782b795279530b4bb272b2e02ca0117f23e8a944c82aea751c75fd2df41f0
  accessed_at: '2026-12-17T01:05:27.883676Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/15226514.2016.1156632
  locator: Table 1, Figure 3 and Results. Zone 1.
  summary: Zone 1 started at 60,916 mg/kg dry soil. Its extractable oil concentration
    declined by 38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36.
  snapshot_sha256: b19782b795279530b4bb272b2e02ca0117f23e8a944c82aea751c75fd2df41f0
  accessed_at: '2026-12-17T01:05:27.883676Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/15226514.2016.1156632
  locator: Table 1, Figure 3 and Results. Zone 4.
  summary: Zone 4 started at 119,373 mg/kg dry soil. Its extractable oil concentration
    declined by 30.0%, 48.2% and 49.1% relative to baseline at months 12, 24 and 36.
  snapshot_sha256: b19782b795279530b4bb272b2e02ca0117f23e8a944c82aea751c75fd2df41f0
  accessed_at: '2026-12-17T01:05:27.883676Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_loam_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/huimanguillo-weathered-oil-loam-field/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/huimanguillo-weathered-oil-loam-field/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/huimanguillo-weathered-oil-loam-field/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Changes in extractable oil in field loam after plot preparation and planting
  outcome: supported
  summary: All five field zones at the Huimanguillo farm were classified as loam.
    Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The
    plots were replanted and fenced, and sampled annually for three years. Zone 1
    started at 60,916 mg/kg dry soil. Its extractable oil concentration declined by
    38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36. Zone 4 started
    at 119,373 mg/kg dry soil. Its extractable oil concentration declined by 30.0%,
    48.2% and 49.1% relative to baseline at months 12, 24 and 36.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: huimanguillo-weathered-oil-loam-field
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Extractable oil declined over three years in both selected field zones
  description: All five field zones at the Huimanguillo farm were classified as loam.
    Four had weathered oil and the reference zone contained 968 mg/kg dry soil. The
    plots were replanted and fenced, and sampled annually for three years. Zone 1
    started at 60,916 mg/kg dry soil. Its extractable oil concentration declined by
    38.9%, 61.6% and 71.0% relative to baseline at months 12, 24 and 36. Zone 4 started
    at 119,373 mg/kg dry soil. Its extractable oil concentration declined by 30.0%,
    48.2% and 49.1% relative to baseline at months 12, 24 and 36.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the time series and its zone-specific baseline for each selected
    plot.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the soil texture and field treatments.
  - Use each zone’s own baseline as the denominator.
  - Preserve the limits on attribution of petroleum losses.
  target_ids:
  - habitatmech:GOLD.6df8395f3e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_loam_soil.yaml
    role: Authoritative study graph
limitations:
- Every zone was planted and fenced. The lower-oil reference zone also contained some
  weathered oil.
- Subsamples within a zone shared the same plot. Differences between zones cannot
  isolate the effect of starting concentration.
- Extractable oil concentration does not distinguish microbial mineralization, transport
  and other losses.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T140930Z-purdue-oil-loam-wettability
  relationship: The Purdue study measured wettability in collected soil. The Huimanguillo
    study followed weathered oil in planted plots for three years.
```
