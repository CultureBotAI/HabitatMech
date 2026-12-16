# Penetration resistance and bulk density after light tractor traffic in Meerdaal forest loam

- Review: 20261216T130710Z-meerdaal-forest-loam-traffic
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T13:03:43.990399Z
- Finished UTC: 2026-12-16T13:07:10.559590Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One light-tractor cycle was followed by higher soil penetration resistance at 15 cm in a February trial and higher within-track bulk density at 10–20 cm on a separate September trail in the same beech stand.

## Scope And Provenance

Leuven 1 USDA loam and its February and September 2007 light-tractor, one-cycle field comparisons.

Selection: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol. The other three Leuven stands in this trial were silt loams. Native GOLD node 4239 has 19 organism assertions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.355d101579 | data/habitats/terrestrial/forest_soil__401ebd78.yaml | generated | loam forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.355d101579 | The native validation passed. |

## Scientific And Domain Assessments

### Physical response of directly classified forest loam to traffic

evidence: supported. Targets: habitatmech:GOLD.355d101579.

Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol. The other three Leuven stands in this trial were silt loams. One of the February 2007 trails received one forward and return trip by the 1.88-tonne tractor. The researchers measured soil penetration resistance at 15 cm before traffic in February and again in March. Measurements were taken near field capacity. Mean penetration resistance was 2.13 ± 0.81 MPa within the wheel tracks and 1.66 ± 0.54 MPa between them after traffic. The corresponding means of spatially matched after/before ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals, 12 readings per position on one trail). A different Leuven 1 trail received one forward and return trip by the light tractor in September 2007. The reference dry bulk density had been sampled in January; the post-traffic sampling was in November. Within the wheel tracks at 10–20 cm, post-traffic dry bulk density was 1,596 ± 129 kg/m³. The mean spatially matched after/before ratio was 1.05 ± 0.03 (95% confidence intervals, six sampling locations on one trail).

## Findings

### F1: Measured physical responses of a USDA loam forest soil complement the existing exudate assay

minor / open / confirmed; issue key: meerdaal-forest-loam-traffic.

Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol. The other three Leuven stands in this trial were silt loams. One of the February 2007 trails received one forward and return trip by the 1.88-tonne tractor. The researchers measured soil penetration resistance at 15 cm before traffic in February and again in March. Measurements were taken near field capacity. Mean penetration resistance was 2.13 ± 0.81 MPa within the wheel tracks and 1.66 ± 0.54 MPa between them after traffic. The corresponding means of spatially matched after/before ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals, 12 readings per position on one trail). A different Leuven 1 trail received one forward and return trip by the light tractor in September 2007. The reference dry bulk density had been sampled in January; the post-traffic sampling was in November. Within the wheel tracks at 10–20 cm, post-traffic dry bulk density was 1,596 ± 129 kg/m³. The mean spatially matched after/before ratio was 1.05 ± 0.03 (95% confidence intervals, six sampling locations on one trail).

## Recommended Actions And Acceptance Checks

### ACT1

Append the two directly observed pre- and post-traffic soil responses at Leuven 1.

- Verify texture and names against Table 1 and compare only Leuven 1.
- Read Table 2 dates, Table 3 and Table 4 position, depth, confidence intervals and denominators; distinguish paired-location ratios from pooled stand references.
- Preserve prior graph and events byte-for-byte, along with source identity and the earlier review findings.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__401ebd78.yaml; Native identity and source attestation | supports | Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol. The other three Leuven stands in this trial were silt loams. Native GOLD node 4239 has 19 organism assertions. |
| E2 | https://doi.org/10.1016/j.foreco.2010.08.002; Author manuscript, Table 1 and §2.1. Leuven 1 only. | supports | Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol. The other three Leuven stands in this trial were silt loams. |
| E3 | https://doi.org/10.1016/j.foreco.2010.08.002; Table 4, Leuven 1; February light tractor, one cycle, in-track and between-track resistance; Table 2 for timing. | supports | Mean penetration resistance was 2.13 ± 0.81 MPa within the wheel tracks and 1.66 ± 0.54 MPa between them after traffic. The corresponding means of spatially matched after/before ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals, 12 readings per position on one trail). |
| E4 | https://doi.org/10.1016/j.foreco.2010.08.002; Table 3, Leuven 1; September light tractor, one cycle, within tracks; Table 2 for timing. | supports | Within the wheel tracks at 10–20 cm, post-traffic dry bulk density was 1,596 ± 129 kg/m³. The mean spatially matched after/before ratio was 1.05 ± 0.03 (95% confidence intervals, six sampling locations on one trail). |

## Limits And Additional Notes

- One trail per machine, cycle count and season in the selected stand. Twelve penetrometer readings or six soil cores per trail position provide spatial subsamples. The authors do not report randomized trail allocation.
- Ratios compare nearby pre- and post-traffic measurements. The table’s pooled stand-wide reference is a different quantity. The tabulated intervals exclude 1 for both February resistance ratios and for the September bulk-density ratio; they do not test whether the two positions responded differently.
- February and September trials used separate trails. The September traffic followed its density baseline by eight months and the November post-treatment cores followed traffic by about two months. These are site- and interval-specific observations without a parallel untreated trail in the selected comparisons.
- The earlier Rumeau artificial-exudate experiment and both forest-texture reviews remain separate. Its sampled O horizon was called sandy loam by the original investigators. This field study independently identifies the mineral soil as USDA loam; it does not reclassify the earlier material or identify the historical GOLD organisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T130710Z-meerdaal-forest-loam-traffic
kind: record
repository: CultureBotAI/HabitatMech
title: Penetration resistance and bulk density after light tractor traffic in Meerdaal
  forest loam
started_at: '2026-12-16T13:03:43.990399Z'
finished_at: '2026-12-16T13:07:10.559590Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read original Tables 1–4 against an independent reader; matched
    each outcome to the site, sample position, month, relevant depth and interval.
    Checked distinct prior records and scopes.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: One light-tractor cycle was followed by higher soil penetration resistance
  at 15 cm in a February trial and higher within-track bulk density at 10–20 cm on
  a separate September trail in the same beech stand.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
    sha256: c666078457200f3bb332444ae4f63491ddffb7c2fd9a050766bd2f93fa9a2330
    role: target
  - path: reviews/structured/20261210T160128Z-forest-texture-causal-enrichment-assessment/review.yaml
    sha256: c568295aff0746aebc5d9325a206a79bc49ce8baaed760fa76814c32768d6c3e
    role: context
  - path: reviews/structured/20261212T122725Z-forest-texture-current-applied-followup/review.yaml
    sha256: 0c59ee95ada3ddeffa6baaf32677dde0bf8c5b131d998c9a229469f1d5e976dd
    role: context
targets:
- target_id: habitatmech:GOLD.355d101579
  label: loam forest soil
  path: data/habitats/terrestrial/forest_soil__401ebd78.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
scope:
  description: Leuven 1 USDA loam and its February and September 2007 light-tractor,
    one-cycle field comparisons.
  selection: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50
    cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol.
    The other three Leuven stands in this trial were silt loams. Native GOLD node
    4239 has 19 organism assertions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.355d101579
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__401ebd78.yaml
  locator: Native identity and source attestation
  summary: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm
    had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol.
    The other three Leuven stands in this trial were silt loams. Native GOLD node
    4239 has 19 organism assertions.
  snapshot_sha256: c666078457200f3bb332444ae4f63491ddffb7c2fd9a050766bd2f93fa9a2330
  accessed_at: '2026-12-16T13:07:10.559590Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2010.08.002
  locator: Author manuscript, Table 1 and §2.1. Leuven 1 only.
  summary: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm
    had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol.
    The other three Leuven stands in this trial were silt loams.
  snapshot_sha256: 42e2508f42931e72b71d55a283b61ef70566738adaf9d2d91e98f390a77d3091
  accessed_at: '2026-12-16T13:07:10.559590Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2010.08.002
  locator: Table 4, Leuven 1; February light tractor, one cycle, in-track and between-track
    resistance; Table 2 for timing.
  summary: Mean penetration resistance was 2.13 ± 0.81 MPa within the wheel tracks
    and 1.66 ± 0.54 MPa between them after traffic. The corresponding means of spatially
    matched after/before ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals,
    12 readings per position on one trail).
  snapshot_sha256: e02afb4b52041ddd96897ece9ff1bb815998676ccec693c5964d1bbfc216701d
  accessed_at: '2026-12-16T13:07:10.559590Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.foreco.2010.08.002
  locator: Table 3, Leuven 1; September light tractor, one cycle, within tracks; Table
    2 for timing.
  summary: Within the wheel tracks at 10–20 cm, post-traffic dry bulk density was
    1,596 ± 129 kg/m³. The mean spatially matched after/before ratio was 1.05 ± 0.03
    (95% confidence intervals, six sampling locations on one trail).
  snapshot_sha256: 485750902ca2d9e1693bb309d315b1728db374ff261e648f4b66b064825c36d1
  accessed_at: '2026-12-16T13:07:10.559590Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__401ebd78.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/meerdaal-forest-loam-traffic/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/meerdaal-forest-loam-traffic/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/meerdaal-forest-loam-traffic/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.355d101579
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Physical response of directly classified forest loam to traffic
  outcome: supported
  summary: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50 cm
    had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol.
    The other three Leuven stands in this trial were silt loams. One of the February
    2007 trails received one forward and return trip by the 1.88-tonne tractor. The
    researchers measured soil penetration resistance at 15 cm before traffic in February
    and again in March. Measurements were taken near field capacity. Mean penetration
    resistance was 2.13 ± 0.81 MPa within the wheel tracks and 1.66 ± 0.54 MPa between
    them after traffic. The corresponding means of spatially matched after/before
    ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals, 12 readings
    per position on one trail). A different Leuven 1 trail received one forward and
    return trip by the light tractor in September 2007. The reference dry bulk density
    had been sampled in January; the post-traffic sampling was in November. Within
    the wheel tracks at 10–20 cm, post-traffic dry bulk density was 1,596 ± 129 kg/m³.
    The mean spatially matched after/before ratio was 1.05 ± 0.03 (95% confidence
    intervals, six sampling locations on one trail).
  target_ids:
  - habitatmech:GOLD.355d101579
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: meerdaal-forest-loam-traffic
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Measured physical responses of a USDA loam forest soil complement the existing
    exudate assay
  description: Leuven 1 was a beech stand in Meerdaal Forest, Belgium. The upper 50
    cm had 31% sand, 48% silt and 21% clay and was classified as USDA loam and a Luvisol.
    The other three Leuven stands in this trial were silt loams. One of the February
    2007 trails received one forward and return trip by the 1.88-tonne tractor. The
    researchers measured soil penetration resistance at 15 cm before traffic in February
    and again in March. Measurements were taken near field capacity. Mean penetration
    resistance was 2.13 ± 0.81 MPa within the wheel tracks and 1.66 ± 0.54 MPa between
    them after traffic. The corresponding means of spatially matched after/before
    ratios were 1.74 ± 0.57 and 1.32 ± 0.29 (95% confidence intervals, 12 readings
    per position on one trail). A different Leuven 1 trail received one forward and
    return trip by the light tractor in September 2007. The reference dry bulk density
    had been sampled in January; the post-traffic sampling was in November. Within
    the wheel tracks at 10–20 cm, post-traffic dry bulk density was 1,596 ± 129 kg/m³.
    The mean spatially matched after/before ratio was 1.05 ± 0.03 (95% confidence
    intervals, six sampling locations on one trail).
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the two directly observed pre- and post-traffic soil responses
    at Leuven 1.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify texture and names against Table 1 and compare only Leuven 1.
  - Read Table 2 dates, Table 3 and Table 4 position, depth, confidence intervals
    and denominators; distinguish paired-location ratios from pooled stand references.
  - Preserve prior graph and events byte-for-byte, along with source identity and
    the earlier review findings.
  target_ids:
  - habitatmech:GOLD.355d101579
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__401ebd78.yaml
    role: Authoritative study graph
limitations:
- One trail per machine, cycle count and season in the selected stand. Twelve penetrometer
  readings or six soil cores per trail position provide spatial subsamples. The authors
  do not report randomized trail allocation.
- Ratios compare nearby pre- and post-traffic measurements. The table’s pooled stand-wide
  reference is a different quantity. The tabulated intervals exclude 1 for both February
  resistance ratios and for the September bulk-density ratio; they do not test whether
  the two positions responded differently.
- February and September trials used separate trails. The September traffic followed
  its density baseline by eight months and the November post-treatment cores followed
  traffic by about two months. These are site- and interval-specific observations
  without a parallel untreated trail in the selected comparisons.
- The earlier Rumeau artificial-exudate experiment and both forest-texture reviews
  remain separate. Its sampled O horizon was called sandy loam by the original investigators.
  This field study independently identifies the mineral soil as USDA loam; it does
  not reclassify the earlier material or identify the historical GOLD organisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T122725Z-forest-texture-current-applied-followup
  relationship: The prior multi-target follow-up documented the different Rumeau exudate
    mechanism. The Leuven field study is independent and its addition preserves the
    existing graph and events.
```
