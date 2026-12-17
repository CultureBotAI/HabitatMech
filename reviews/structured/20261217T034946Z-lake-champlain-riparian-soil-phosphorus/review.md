# Riparian soil drying before flooding and subsequent iron, oxygen and phosphorus concentrations

- Review: 20261217T034946Z-lake-champlain-riparian-soil-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T03:47:11.705987Z
- Finished UTC: 2026-12-17T03:49:46.753833Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Flooding two air-dried Vermont riparian soils yielded more porewater ferrous iron and less dissolved oxygen in the overlying water than flooding the same soils while field-moist. Both phosphorus measures tended to rise, with considerable uncertainty across the two soils.

## Scope And Provenance

Riparian surface soils from sites 2 and 5 in the Lake Champlain drainage basin in Vermont.

Selection: Both soils came from riparian buffers. The separate adjacent cropland soils were outside the paired drying treatment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72ccb91de445ea81c0914368b85366f3c384559.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.0a25c948fa | The native validation passed. |

## Scientific And Domain Assessments

### Effects of prior drying on flooded riparian soil and its overlying water

evidence: supported. Targets: habitatmech:GOLD.0a25c948fa.

Young and Ross compared field-moist and previously air-dried subsamples of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded in duplicate microcosms during a 75-day laboratory study. Over the experiment, porewater ferrous iron was 1.4 to 1.8 times as high in previously dried soils as in field-moist soils. The authors reported a mean increase of 60% across the two sites (P = 0.05). In water overlying the two previously dried soils, mean dissolved oxygen was 32–41% lower than over their field-moist counterparts. The combined comparison gave P = 0.01. Mean soluble reactive phosphorus in soil porewater was 1.2 to 6.1 times as high after prior drying at the two sites. The combined contrast was a descriptive trend (P = 0.36). Mean soluble reactive phosphorus in the water above the soil was 3 to 4 times as high after prior drying. The combined contrast across sites fell short of the authors’ significance criterion (P = 0.10).

## Findings

### F1: Prior drying increased porewater ferrous iron and lowered dissolved oxygen in overlying water

minor / open / confirmed; issue key: lake-champlain-riparian-soil-phosphorus.

Young and Ross compared field-moist and previously air-dried subsamples of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded in duplicate microcosms during a 75-day laboratory study. Over the experiment, porewater ferrous iron was 1.4 to 1.8 times as high in previously dried soils as in field-moist soils. The authors reported a mean increase of 60% across the two sites (P = 0.05). In water overlying the two previously dried soils, mean dissolved oxygen was 32–41% lower than over their field-moist counterparts. The combined comparison gave P = 0.01. Mean soluble reactive phosphorus in soil porewater was 1.2 to 6.1 times as high after prior drying at the two sites. The combined contrast was a descriptive trend (P = 0.36). Mean soluble reactive phosphorus in the water above the soil was 3 to 4 times as high after prior drying. The combined contrast across sites fell short of the authors’ significance criterion (P = 0.10).

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired drying comparison and retain the uncertainty in both phosphorus contrasts.

- Keep soil porewater separate from the water overlying the samples.
- Report the phosphorus contrasts as observed tendencies and include their combined P values.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_soil.yaml; Native identity and source attestation | supports | Both soils came from riparian buffers. The separate adjacent cropland soils were outside the paired drying treatment. |
| E2 | https://doi.org/10.3389/fenvs.2018.00120; Methods, soil sampling and microcosms, pp. 2–3, Table 1. | supports | Young and Ross compared field-moist and previously air-dried subsamples of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded in duplicate microcosms during a 75-day laboratory study. |
| E3 | https://doi.org/10.3389/fenvs.2018.00120; Results, influence of drying, p. 5, Figure 3. | supports | Over the experiment, porewater ferrous iron was 1.4 to 1.8 times as high in previously dried soils as in field-moist soils. The authors reported a mean increase of 60% across the two sites (P = 0.05). |
| E4 | https://doi.org/10.3389/fenvs.2018.00120; Results, influence of drying, p. 5, Figure 3. | supports | In water overlying the two previously dried soils, mean dissolved oxygen was 32–41% lower than over their field-moist counterparts. The combined comparison gave P = 0.01. |
| E5 | https://doi.org/10.3389/fenvs.2018.00120; Results, p. 5 and Figures 1 and 3, porewater. | supports | Mean soluble reactive phosphorus in soil porewater was 1.2 to 6.1 times as high after prior drying at the two sites. The combined contrast was a descriptive trend (P = 0.36). |
| E6 | https://doi.org/10.3389/fenvs.2018.00120; Results, p. 5 and Figures 1 and 3, floodwater. | supports | Mean soluble reactive phosphorus in the water above the soil was 3 to 4 times as high after prior drying. The combined contrast across sites fell short of the authors’ significance criterion (P = 0.10). |

## Limits And Additional Notes

- The drying comparison used two buffer soils in laboratory microcosms.
- The experiment measured aqueous concentrations. Transfer to a stream or phosphorus export from the basin was outside its scope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T034946Z-lake-champlain-riparian-soil-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Riparian soil drying before flooding and subsequent iron, oxygen and phosphorus
  concentrations
started_at: '2026-12-17T03:47:11.705987Z'
finished_at: '2026-12-17T03:49:46.753833Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the allocation of sites 1–12 and the two cropland sites
    in Methods and Table 1, the paired results and P values on page 5, and the sampling
    compartments in Figures 1 and 3.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Flooding two air-dried Vermont riparian soils yielded more porewater ferrous
  iron and less dissolved oxygen in the overlying water than flooding the same soils
  while field-moist. Both phosphorus measures tended to rise, with considerable uncertainty
  across the two soils.
source:
  git_revision: b72ccb91de445ea81c0914368b85366f3c384559
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: c70767c32eec0b11404745fee6f3646b9296869e972d08c46d1e6bb58ae614b4
    role: target
  - path: reviews/structured/20261215T222905Z-vindel-riparian-soil/review.yaml
    sha256: 09b216792bc6ca1519f30d747bf554e52c70e3cb9ad24f6b0ef7f997354efe22
    role: context
targets:
- target_id: habitatmech:GOLD.0a25c948fa
  label: unclassified riparian soil
  path: data/habitats/terrestrial/riparian_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
scope:
  description: Riparian surface soils from sites 2 and 5 in the Lake Champlain drainage
    basin in Vermont.
  selection: Both soils came from riparian buffers. The separate adjacent cropland
    soils were outside the paired drying treatment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a25c948fa
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_soil.yaml
  locator: Native identity and source attestation
  summary: Both soils came from riparian buffers. The separate adjacent cropland soils
    were outside the paired drying treatment.
  snapshot_sha256: c70767c32eec0b11404745fee6f3646b9296869e972d08c46d1e6bb58ae614b4
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2018.00120
  locator: Methods, soil sampling and microcosms, pp. 2–3, Table 1.
  summary: Young and Ross compared field-moist and previously air-dried subsamples
    of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded
    in duplicate microcosms during a 75-day laboratory study.
  snapshot_sha256: ef5a82a5afce7a1679a7ec5078bf2ae7da63ff0e16f4dcefbd98e7376ccf7037
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2018.00120
  locator: Results, influence of drying, p. 5, Figure 3.
  summary: Over the experiment, porewater ferrous iron was 1.4 to 1.8 times as high
    in previously dried soils as in field-moist soils. The authors reported a mean
    increase of 60% across the two sites (P = 0.05).
  snapshot_sha256: ef5a82a5afce7a1679a7ec5078bf2ae7da63ff0e16f4dcefbd98e7376ccf7037
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2018.00120
  locator: Results, influence of drying, p. 5, Figure 3.
  summary: In water overlying the two previously dried soils, mean dissolved oxygen
    was 32–41% lower than over their field-moist counterparts. The combined comparison
    gave P = 0.01.
  snapshot_sha256: ef5a82a5afce7a1679a7ec5078bf2ae7da63ff0e16f4dcefbd98e7376ccf7037
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2018.00120
  locator: Results, p. 5 and Figures 1 and 3, porewater.
  summary: Mean soluble reactive phosphorus in soil porewater was 1.2 to 6.1 times
    as high after prior drying at the two sites. The combined contrast was a descriptive
    trend (P = 0.36).
  snapshot_sha256: ef5a82a5afce7a1679a7ec5078bf2ae7da63ff0e16f4dcefbd98e7376ccf7037
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2018.00120
  locator: Results, p. 5 and Figures 1 and 3, floodwater.
  summary: Mean soluble reactive phosphorus in the water above the soil was 3 to 4
    times as high after prior drying. The combined contrast across sites fell short
    of the authors’ significance criterion (P = 0.10).
  snapshot_sha256: ef5a82a5afce7a1679a7ec5078bf2ae7da63ff0e16f4dcefbd98e7376ccf7037
  accessed_at: '2026-12-17T03:49:46.753833Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/riparian_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lake-champlain-riparian-soil-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lake-champlain-riparian-soil-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-tidal-redox/.temp/lake-champlain-riparian-soil-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of prior drying on flooded riparian soil and its overlying water
  outcome: supported
  summary: Young and Ross compared field-moist and previously air-dried subsamples
    of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded
    in duplicate microcosms during a 75-day laboratory study. Over the experiment,
    porewater ferrous iron was 1.4 to 1.8 times as high in previously dried soils
    as in field-moist soils. The authors reported a mean increase of 60% across the
    two sites (P = 0.05). In water overlying the two previously dried soils, mean
    dissolved oxygen was 32–41% lower than over their field-moist counterparts. The
    combined comparison gave P = 0.01. Mean soluble reactive phosphorus in soil porewater
    was 1.2 to 6.1 times as high after prior drying at the two sites. The combined
    contrast was a descriptive trend (P = 0.36). Mean soluble reactive phosphorus
    in the water above the soil was 3 to 4 times as high after prior drying. The combined
    contrast across sites fell short of the authors’ significance criterion (P = 0.10).
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: lake-champlain-riparian-soil-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Prior drying increased porewater ferrous iron and lowered dissolved oxygen
    in overlying water
  description: Young and Ross compared field-moist and previously air-dried subsamples
    of two Vermont riparian buffer soils, sites 2 and 5. Both treatments were flooded
    in duplicate microcosms during a 75-day laboratory study. Over the experiment,
    porewater ferrous iron was 1.4 to 1.8 times as high in previously dried soils
    as in field-moist soils. The authors reported a mean increase of 60% across the
    two sites (P = 0.05). In water overlying the two previously dried soils, mean
    dissolved oxygen was 32–41% lower than over their field-moist counterparts. The
    combined comparison gave P = 0.01. Mean soluble reactive phosphorus in soil porewater
    was 1.2 to 6.1 times as high after prior drying at the two sites. The combined
    contrast was a descriptive trend (P = 0.36). Mean soluble reactive phosphorus
    in the water above the soil was 3 to 4 times as high after prior drying. The combined
    contrast across sites fell short of the authors’ significance criterion (P = 0.10).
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
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired drying comparison and retain the uncertainty in both
    phosphorus contrasts.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep soil porewater separate from the water overlying the samples.
  - Report the phosphorus contrasts as observed tendencies and include their combined
    P values.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
limitations:
- The drying comparison used two buffer soils in laboratory microcosms.
- The experiment measured aqueous concentrations. Transfer to a stream or phosphorus
  export from the basin was outside its scope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T222905Z-vindel-riparian-soil
  relationship: The current record includes an Indiana denitrification assay and Swedish
    riverbank redox observations. This study compares antecedent moisture before flooding
    using Vermont soils.
```
