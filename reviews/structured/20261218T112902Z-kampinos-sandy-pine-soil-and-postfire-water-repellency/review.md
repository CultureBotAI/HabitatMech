# Water repellency in sandy pine-forest soils one and thirteen months after wildfire

- Review: 20261218T112902Z-kampinos-sandy-pine-soil-and-postfire-water-repellency
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T11:27:02.911258Z
- Finished UTC: 2026-12-18T11:29:02.487660Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

One month after wildfire the severely burned central plots had extremely water-repellent mineral soil through 20 cm. Thirteen months later, samples from those plots were wettable at all three depths. Unburned soils also exhibited repellency during the dry summer.

## Scope And Provenance

Mineral soil from three depths at unburned, peripheral and central fire plots in Kampinos National Park, Poland.

Selection: The native forest soil is defined by sandy texture. The paper describes mineral soil layers beneath Scots pine on well-sorted aeolian fine sand. Its plots supply an independent observation of the named habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b22dda3bff57c81135238aa5af7b0b4490021f7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.81558d23af | data/habitats/terrestrial/forest_soil__f4b7712d.yaml | generated | sandy forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.81558d23af | The native validation passed. |

## Scientific And Domain Assessments

### Postfire water repellency measured in air-dried sandy forest soils

evidence: supported. Targets: habitatmech:GOLD.81558d23af.

The pine stands occupied well-sorted aeolian fine sand with about 90% sand. Six collection points per plot supplied composites at 0–5, 5–10 and 10–20 cm. The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C before measuring distilled-water drop penetration time. The number of drops per sample changed from five to sixteen. Eleven plots in the center of the burned area had sustained substantial loss of the organic surface layer. Sampling took place in July 2015, about one month after the June fire. Central-zone medians were in the extremely repellent class, above 3,600 seconds, at all three depths one month after fire. Thirteen months after the fire the central-zone samples were in the wettable class at all three depths, with median drop penetration below five seconds. The survey compared 19 pairs of plots along the fire perimeter in 2015, with a lightly burned plot and an adjacent unburned one in each pair. The authors report similar one-month results in unburned and peripheral plots. In unburned soil, median repellency reached the severe class and the maximum observed drop time was 10,800 seconds.

## Findings

### F1: The sandy forest soil record lacks a field comparison of water repellency after wildfire

minor / open / confirmed; issue key: kampinos-sandy-pine-soil-and-postfire-water-repellency.

The pine stands occupied well-sorted aeolian fine sand with about 90% sand. Six collection points per plot supplied composites at 0–5, 5–10 and 10–20 cm. The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C before measuring distilled-water drop penetration time. The number of drops per sample changed from five to sixteen. Eleven plots in the center of the burned area had sustained substantial loss of the organic surface layer. Sampling took place in July 2015, about one month after the June fire. Central-zone medians were in the extremely repellent class, above 3,600 seconds, at all three depths one month after fire. Thirteen months after the fire the central-zone samples were in the wettable class at all three depths, with median drop penetration below five seconds. The survey compared 19 pairs of plots along the fire perimeter in 2015, with a lightly burned plot and an adjacent unburned one in each pair. The authors report similar one-month results in unburned and peripheral plots. In unburned soil, median repellency reached the severe class and the maximum observed drop time was 10,800 seconds.

## Recommended Actions And Acceptance Checks

### ACT1

Add the burn-zone comparisons with their sampling dates, depths and assay conditions.

- Check sampling depths, room drying and drop-test procedure against Sections 2.1–2.4.
- Verify the central-zone classes in Figures 2 and 4 and the unburned-soil observation in the conclusions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__f4b7712d.yaml; Native identity and source attestation | supports | The native forest soil is defined by sandy texture. The paper describes mineral soil layers beneath Scots pine on well-sorted aeolian fine sand. Its plots supply an independent observation of the named habitat. |
| E2 | https://doi.org/10.3390/w10091121; Sections 2.1–2.2, field design and soil properties | supports | The pine stands occupied well-sorted aeolian fine sand with about 90% sand. Six collection points per plot supplied composites at 0–5, 5–10 and 10–20 cm. |
| E3 | https://doi.org/10.3390/w10091121; Section 2.4, assessment of soil water repellency | supports | The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C before measuring distilled-water drop penetration time. The number of drops per sample changed from five to sixteen. |
| E4 | https://doi.org/10.3390/w10091121; Section 2.1, field sampling | supports | Eleven plots in the center of the burned area had sustained substantial loss of the organic surface layer. Sampling took place in July 2015, about one month after the June fire. |
| E5 | https://doi.org/10.3390/w10091121; Section 3.2 and Figure 2a | supports | Central-zone medians were in the extremely repellent class, above 3,600 seconds, at all three depths one month after fire. |
| E6 | https://doi.org/10.3390/w10091121; Sections 3.3–3.4 and Figures 2b and 4b | supports | Thirteen months after the fire the central-zone samples were in the wettable class at all three depths, with median drop penetration below five seconds. |
| E7 | https://doi.org/10.3390/w10091121; Section 2.1, perimeter sampling | supports | The survey compared 19 pairs of plots along the fire perimeter in 2015, with a lightly burned plot and an adjacent unburned one in each pair. |
| E8 | https://doi.org/10.3390/w10091121; Sections 3.2 and 5, dry-summer control observations | supports | The authors report similar one-month results in unburned and peripheral plots. In unburned soil, median repellency reached the severe class and the maximum observed drop time was 10,800 seconds. |

## Limits And Additional Notes

- The investigators compared zones after wildfire. Prefire measurements were unavailable and fire severity varied among sites.
- Water drops were tested on room-dried samples. Weather differed between years, and the study used fewer plots and more drops per sample in year two.
- The study did not measure a corresponding runoff rate or field infiltration rate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T112902Z-kampinos-sandy-pine-soil-and-postfire-water-repellency
kind: record
repository: CultureBotAI/HabitatMech
title: Water repellency in sandy pine-forest soils one and thirteen months after wildfire
started_at: '2026-12-18T11:27:02.911258Z'
finished_at: '2026-12-18T11:29:02.487660Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the mineral material, the field sampling dates and
    plot counts, and the water-drop test thresholds in the publisher’s DOI-bearing
    article.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: One month after wildfire the severely burned central plots had extremely
  water-repellent mineral soil through 20 cm. Thirteen months later, samples from
  those plots were wettable at all three depths. Unburned soils also exhibited repellency
  during the dry summer.
source:
  git_revision: 9b22dda3bff57c81135238aa5af7b0b4490021f7
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
    sha256: 440d2a06dff27122be48db045622f56ce8c3746682d8c91ec819a3e8c3c9033a
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T083922Z-wilmington-sandy-forest-soil-and-cumulative-carbon-dioxide/review.yaml
    sha256: 00fa7d6dc8be1ef4fb5a75022a572c281c8272386cd834611f101e5251db26cd
    role: context
targets:
- target_id: habitatmech:GOLD.81558d23af
  label: sandy forest soil
  path: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
scope:
  description: Mineral soil from three depths at unburned, peripheral and central
    fire plots in Kampinos National Park, Poland.
  selection: The native forest soil is defined by sandy texture. The paper describes
    mineral soil layers beneath Scots pine on well-sorted aeolian fine sand. Its plots
    supply an independent observation of the named habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.81558d23af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  locator: Native identity and source attestation
  summary: The native forest soil is defined by sandy texture. The paper describes
    mineral soil layers beneath Scots pine on well-sorted aeolian fine sand. Its plots
    supply an independent observation of the named habitat.
  snapshot_sha256: 440d2a06dff27122be48db045622f56ce8c3746682d8c91ec819a3e8c3c9033a
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Sections 2.1–2.2, field design and soil properties
  summary: The pine stands occupied well-sorted aeolian fine sand with about 90% sand.
    Six collection points per plot supplied composites at 0–5, 5–10 and 10–20 cm.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Section 2.4, assessment of soil water repellency
  summary: The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C
    before measuring distilled-water drop penetration time. The number of drops per
    sample changed from five to sixteen.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Section 2.1, field sampling
  summary: Eleven plots in the center of the burned area had sustained substantial
    loss of the organic surface layer. Sampling took place in July 2015, about one
    month after the June fire.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Section 3.2 and Figure 2a
  summary: Central-zone medians were in the extremely repellent class, above 3,600
    seconds, at all three depths one month after fire.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Sections 3.3–3.4 and Figures 2b and 4b
  summary: Thirteen months after the fire the central-zone samples were in the wettable
    class at all three depths, with median drop penetration below five seconds.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Section 2.1, perimeter sampling
  summary: The survey compared 19 pairs of plots along the fire perimeter in 2015,
    with a lightly burned plot and an adjacent unburned one in each pair.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.3390/w10091121
  locator: Sections 3.2 and 5, dry-summer control observations
  summary: The authors report similar one-month results in unburned and peripheral
    plots. In unburned soil, median repellency reached the severe class and the maximum
    observed drop time was 10,800 seconds.
  snapshot_sha256: 2412fc251d8a9f5bc9c69d1f0ff46d0fa5560c1d4a9e4096ce72cd3cacaf03ca
  accessed_at: '2026-12-18T11:29:02.487660Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest_soil__f4b7712d.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kampinos-sandy-pine-soil-and-postfire-water-repellency/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kampinos-sandy-pine-soil-and-postfire-water-repellency/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kampinos-sandy-pine-soil-and-postfire-water-repellency/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.81558d23af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Postfire water repellency measured in air-dried sandy forest soils
  outcome: supported
  summary: The pine stands occupied well-sorted aeolian fine sand with about 90% sand.
    Six collection points per plot supplied composites at 0–5, 5–10 and 10–20 cm.
    The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C before
    measuring distilled-water drop penetration time. The number of drops per sample
    changed from five to sixteen. Eleven plots in the center of the burned area had
    sustained substantial loss of the organic surface layer. Sampling took place in
    July 2015, about one month after the June fire. Central-zone medians were in the
    extremely repellent class, above 3,600 seconds, at all three depths one month
    after fire. Thirteen months after the fire the central-zone samples were in the
    wettable class at all three depths, with median drop penetration below five seconds.
    The survey compared 19 pairs of plots along the fire perimeter in 2015, with a
    lightly burned plot and an adjacent unburned one in each pair. The authors report
    similar one-month results in unburned and peripheral plots. In unburned soil,
    median repellency reached the severe class and the maximum observed drop time
    was 10,800 seconds.
  target_ids:
  - habitatmech:GOLD.81558d23af
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: kampinos-sandy-pine-soil-and-postfire-water-repellency
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sandy forest soil record lacks a field comparison of water repellency
    after wildfire
  description: The pine stands occupied well-sorted aeolian fine sand with about 90%
    sand. Six collection points per plot supplied composites at 0–5, 5–10 and 10–20
    cm. The investigators dried 147 soil samples in 2015 and 99 in 2016 at 20 °C before
    measuring distilled-water drop penetration time. The number of drops per sample
    changed from five to sixteen. Eleven plots in the center of the burned area had
    sustained substantial loss of the organic surface layer. Sampling took place in
    July 2015, about one month after the June fire. Central-zone medians were in the
    extremely repellent class, above 3,600 seconds, at all three depths one month
    after fire. Thirteen months after the fire the central-zone samples were in the
    wettable class at all three depths, with median drop penetration below five seconds.
    The survey compared 19 pairs of plots along the fire perimeter in 2015, with a
    lightly burned plot and an adjacent unburned one in each pair. The authors report
    similar one-month results in unburned and peripheral plots. In unburned soil,
    median repellency reached the severe class and the maximum observed drop time
    was 10,800 seconds.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the burn-zone comparisons with their sampling dates, depths and
    assay conditions.
  finding_ids:
  - F1
  acceptance_checks:
  - Check sampling depths, room drying and drop-test procedure against Sections 2.1–2.4.
  - Verify the central-zone classes in Figures 2 and 4 and the unburned-soil observation
    in the conclusions.
  target_ids:
  - habitatmech:GOLD.81558d23af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__f4b7712d.yaml
    role: Authoritative study graph
limitations:
- The investigators compared zones after wildfire. Prefire measurements were unavailable
  and fire severity varied among sites.
- Water drops were tested on room-dried samples. Weather differed between years, and
  the study used fewer plots and more drops per sample in year two.
- The study did not measure a corresponding runoff rate or field infiltration rate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T083922Z-wilmington-sandy-forest-soil-and-cumulative-carbon-dioxide
  relationship: follows_up
```
