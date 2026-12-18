# Soil retreat and deposition along Bear Creek streambanks under different land uses

- Review: 20261218T064641Z-bear-creek-riparian-land-use-and-bank-soil-retreat
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:41:58.656474Z
- Finished UTC: 2026-12-18T06:46:41.460701Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Erosion pins recorded soil retreat and occasional deposition along 11 km of Bear Creek, Iowa, between June 1998 and June 1999. The single forest-buffer segment had less annual retreat than the combined meandering pasture and row-crop segments. Two intervals with heavy rainfall coincided with large retreat distances. The authors estimated soil mass loss from the retreat, eroding area and bulk density.

## Scope And Provenance

Determine where and when investigators measured the retreat of Bear Creek riparian bank soils, and how they estimated the soil mass detached.

Selection: GOLD places this source under terrestrial riparian soil. Bear Creek provides a field example of freshwater streambank soil. The native path has zero frozen counted organism assertions and the later inventory counted 132 BioSamples, including pond-mat descriptions. The Iowa observations apply to the soil sampled by Zaimes and colleagues. Separate bank, riverside, and riparian-zone records retain their own provenance.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e9e2ee1ff023d4cb884762f4c98d724890121fc.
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

### Soil retreat and deposition along Bear Creek streambanks under different land uses

evidence: supported. Targets: habitatmech:GOLD.0a25c948fa.

The one forest-buffer segment, two meandering crop segments, two meandering pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin plots, respectively. Investigators selected plots at random within severe or very severe eroding banks. The 1,072 pins were subsamples within 33 plots along one creek. The existing meandering reaches adjoined one forest buffer, separate cattle and horse pastures, and two cultivated fields. Three straightened reaches also bordered cultivated fields. Investigators monitored these land uses and measured bank conditions repeatedly for a year. From June 6, 1998 to June 6, 1999, mean annual retreat on meanders was 142 ± 50 mm for the forest buffer, 295 ± 54 mm for pasture and 387 ± 54 mm for row crops (model-estimated standard errors). The three-group comparison gave P = 0.06. The forest segment had 199 mm less retreat than the combined pasture and row-crop mean (P = 0.005). The study assigned 600 mm to a lost pin. From June 6 to 21, 1998, mean bank retreat was 81 mm during 242 mm of rain. From February 28 to April 4, 1999, pin changes indicated 4 mm of deposition during 21 mm of rain. From April 5 to 18, 1999, retreat reached 84 mm during 150 mm of rain. Each value is a distance over its indicated interval. The measured lengths classified as severely or very severely eroding were 1.73 of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84 of 4.16 km for the meandering row crops. These correspond to 27%, 42% and 44% of the surveyed bank length in each group. Mean soil bulk densities were 1.24 ± 0.04 g/mL in the meandering forest buffer, 1.33 ± 0.03 in the meandering pastures, 1.33 ± 0.03 in meandering row crops and 1.38 ± 0.03 in channelized row crops. The reported four-group P value was 0.08. The authors combined measured retreat, bulk density and mapped eroding area, then divided by total bank length. Over the year, estimates for the meandering buffer, pasture and row-crop groups were 65, 293 and 389 kg/m. The corresponding estimate for channelized row-crop segments was 115 kg/m. The study did not measure exported sediment mass at the outlet.

## Findings

### F1: Field measurements document annual and episodic loss of riparian bank soil at Bear Creek

minor / open / confirmed; issue key: bear-creek-riparian-land-use-and-bank-soil-retreat.

The one forest-buffer segment, two meandering crop segments, two meandering pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin plots, respectively. Investigators selected plots at random within severe or very severe eroding banks. The 1,072 pins were subsamples within 33 plots along one creek. The existing meandering reaches adjoined one forest buffer, separate cattle and horse pastures, and two cultivated fields. Three straightened reaches also bordered cultivated fields. Investigators monitored these land uses and measured bank conditions repeatedly for a year. From June 6, 1998 to June 6, 1999, mean annual retreat on meanders was 142 ± 50 mm for the forest buffer, 295 ± 54 mm for pasture and 387 ± 54 mm for row crops (model-estimated standard errors). The three-group comparison gave P = 0.06. The forest segment had 199 mm less retreat than the combined pasture and row-crop mean (P = 0.005). The study assigned 600 mm to a lost pin. From June 6 to 21, 1998, mean bank retreat was 81 mm during 242 mm of rain. From February 28 to April 4, 1999, pin changes indicated 4 mm of deposition during 21 mm of rain. From April 5 to 18, 1999, retreat reached 84 mm during 150 mm of rain. Each value is a distance over its indicated interval. The measured lengths classified as severely or very severely eroding were 1.73 of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84 of 4.16 km for the meandering row crops. These correspond to 27%, 42% and 44% of the surveyed bank length in each group. Mean soil bulk densities were 1.24 ± 0.04 g/mL in the meandering forest buffer, 1.33 ± 0.03 in the meandering pastures, 1.33 ± 0.03 in meandering row crops and 1.38 ± 0.03 in channelized row crops. The reported four-group P value was 0.08. The authors combined measured retreat, bulk density and mapped eroding area, then divided by total bank length. Over the year, estimates for the meandering buffer, pasture and row-crop groups were 65, 293 and 389 kg/m. The corresponding estimate for channelized row-crop segments was 115 kg/m. The study did not measure exported sediment mass at the outlet.

## Recommended Actions And Acceptance Checks

### ACT1

Add interval bank retreat, bank density and estimated soil mass loss from the Bear Creek field survey.

- Verify the 33 pin plots and eight pre-existing segments against the Methods and the observation intervals against Table 2.
- Verify the mean annual distances, standard errors, assessed length and separate mass calculation in Table 3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_soil.yaml; Native identity and source attestation | supports | GOLD places this source under terrestrial riparian soil. Bear Creek provides a field example of freshwater streambank soil. The native path has zero frozen counted organism assertions and the later inventory counted 132 BioSamples, including pond-mat descriptions. The Iowa observations apply to the soil sampled by Zaimes and colleagues. Separate bank, riverside, and riparian-zone records retain their own provenance. |
| E2 | https://doi.org/10.1080/00224561.2004.12435706; Methods and Figures 1–4 | supports | The one forest-buffer segment, two meandering crop segments, two meandering pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin plots, respectively. Investigators selected plots at random within severe or very severe eroding banks. The 1,072 pins were subsamples within 33 plots along one creek. |
| E3 | https://doi.org/10.1080/00224561.2004.12435706; Methods, Table 1 and Figure 3 | supports | The existing meandering reaches adjoined one forest buffer, separate cattle and horse pastures, and two cultivated fields. Three straightened reaches also bordered cultivated fields. Investigators monitored these land uses and measured bank conditions repeatedly for a year. |
| E4 | https://doi.org/10.1080/00224561.2004.12435706; Table 3 and Results, annual comparison on pp. 25–26 | supports | From June 6, 1998 to June 6, 1999, mean annual retreat on meanders was 142 ± 50 mm for the forest buffer, 295 ± 54 mm for pasture and 387 ± 54 mm for row crops (model-estimated standard errors). The three-group comparison gave P = 0.06. The forest segment had 199 mm less retreat than the combined pasture and row-crop mean (P = 0.005). The study assigned 600 mm to a lost pin. |
| E5 | https://doi.org/10.1080/00224561.2004.12435706; Table 2 and Methods, interval means over 33 plots | supports | From June 6 to 21, 1998, mean bank retreat was 81 mm during 242 mm of rain. From February 28 to April 4, 1999, pin changes indicated 4 mm of deposition during 21 mm of rain. From April 5 to 18, 1999, retreat reached 84 mm during 150 mm of rain. Each value is a distance over its indicated interval. |
| E6 | https://doi.org/10.1080/00224561.2004.12435706; Table 3, mapped severe and very severe eroding lengths | supports | The measured lengths classified as severely or very severely eroding were 1.73 of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84 of 4.16 km for the meandering row crops. These correspond to 27%, 42% and 44% of the surveyed bank length in each group. |
| E7 | https://doi.org/10.1080/00224561.2004.12435706; Table 3 and Results, soil-core measurements and four-group comparison | supports | Mean soil bulk densities were 1.24 ± 0.04 g/mL in the meandering forest buffer, 1.33 ± 0.03 in the meandering pastures, 1.33 ± 0.03 in meandering row crops and 1.38 ± 0.03 in channelized row crops. The reported four-group P value was 0.08. |
| E8 | https://doi.org/10.1080/00224561.2004.12435706; Table 3, footnotes for total loss and loss per unit bank length | supports | The authors combined measured retreat, bulk density and mapped eroding area, then divided by total bank length. Over the year, estimates for the meandering buffer, pasture and row-crop groups were 65, 293 and 389 kg/m. The corresponding estimate for channelized row-crop segments was 115 kg/m. The study did not measure exported sediment mass at the outlet. |

## Limits And Additional Notes

- The plots were sampled within already eroding banks on one creek. Land use, channel form, livestock, location and management history varied among the eight segments.
- Changes in pin exposure represent net change over each observation interval. A lost pin was assigned a retreat distance, and several months elapsed between winter readings.
- Retreat, mapped bank length and sampled soil density were field observations. Soil mass loss per unit length was calculated from these inputs. The authors also considered a hypothetical all-buffer reach.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T064641Z-bear-creek-riparian-land-use-and-bank-soil-retreat
kind: record
repository: CultureBotAI/HabitatMech
title: Soil retreat and deposition along Bear Creek streambanks under different land
  uses
started_at: '2026-12-18T06:41:58.656474Z'
finished_at: '2026-12-18T06:46:41.460701Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked original Tables 2–3, the sample hierarchy,
    the pre-existing land uses and the evidence supporting annual and interval measurements.
    The comparison is independent of the Iowa infiltration study.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Erosion pins recorded soil retreat and occasional deposition along 11 km
  of Bear Creek, Iowa, between June 1998 and June 1999. The single forest-buffer segment
  had less annual retreat than the combined meandering pasture and row-crop segments.
  Two intervals with heavy rainfall coincided with large retreat distances. The authors
  estimated soil mass loss from the retreat, eroding area and bulk density.
source:
  git_revision: 2e9e2ee1ff023d4cb884762f4c98d724890121fc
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
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: 2edbbe0e7d876fe85b083992abdd992a21f69991715aea9247fc843100e3bbc5
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T233634Z-coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation/review.yaml
    sha256: d1739c9a7d1a61c677efd9b947a97730accf785997bc950feb39a2155659a7d2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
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
  description: Determine where and when investigators measured the retreat of Bear
    Creek riparian bank soils, and how they estimated the soil mass detached.
  selection: GOLD places this source under terrestrial riparian soil. Bear Creek provides
    a field example of freshwater streambank soil. The native path has zero frozen
    counted organism assertions and the later inventory counted 132 BioSamples, including
    pond-mat descriptions. The Iowa observations apply to the soil sampled by Zaimes
    and colleagues. Separate bank, riverside, and riparian-zone records retain their
    own provenance.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.0a25c948fa
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_soil.yaml
  locator: Native identity and source attestation
  summary: GOLD places this source under terrestrial riparian soil. Bear Creek provides
    a field example of freshwater streambank soil. The native path has zero frozen
    counted organism assertions and the later inventory counted 132 BioSamples, including
    pond-mat descriptions. The Iowa observations apply to the soil sampled by Zaimes
    and colleagues. Separate bank, riverside, and riparian-zone records retain their
    own provenance.
  snapshot_sha256: 2edbbe0e7d876fe85b083992abdd992a21f69991715aea9247fc843100e3bbc5
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Methods and Figures 1–4
  summary: The one forest-buffer segment, two meandering crop segments, two meandering
    pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin
    plots, respectively. Investigators selected plots at random within severe or very
    severe eroding banks. The 1,072 pins were subsamples within 33 plots along one
    creek.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Methods, Table 1 and Figure 3
  summary: The existing meandering reaches adjoined one forest buffer, separate cattle
    and horse pastures, and two cultivated fields. Three straightened reaches also
    bordered cultivated fields. Investigators monitored these land uses and measured
    bank conditions repeatedly for a year.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Table 3 and Results, annual comparison on pp. 25–26
  summary: From June 6, 1998 to June 6, 1999, mean annual retreat on meanders was
    142 ± 50 mm for the forest buffer, 295 ± 54 mm for pasture and 387 ± 54 mm for
    row crops (model-estimated standard errors). The three-group comparison gave P
    = 0.06. The forest segment had 199 mm less retreat than the combined pasture and
    row-crop mean (P = 0.005). The study assigned 600 mm to a lost pin.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Table 2 and Methods, interval means over 33 plots
  summary: From June 6 to 21, 1998, mean bank retreat was 81 mm during 242 mm of rain.
    From February 28 to April 4, 1999, pin changes indicated 4 mm of deposition during
    21 mm of rain. From April 5 to 18, 1999, retreat reached 84 mm during 150 mm of
    rain. Each value is a distance over its indicated interval.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Table 3, mapped severe and very severe eroding lengths
  summary: The measured lengths classified as severely or very severely eroding were
    1.73 of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84
    of 4.16 km for the meandering row crops. These correspond to 27%, 42% and 44%
    of the surveyed bank length in each group.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Table 3 and Results, soil-core measurements and four-group comparison
  summary: Mean soil bulk densities were 1.24 ± 0.04 g/mL in the meandering forest
    buffer, 1.33 ± 0.03 in the meandering pastures, 1.33 ± 0.03 in meandering row
    crops and 1.38 ± 0.03 in channelized row crops. The reported four-group P value
    was 0.08.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.2004.12435706
  locator: Table 3, footnotes for total loss and loss per unit bank length
  summary: The authors combined measured retreat, bulk density and mapped eroding
    area, then divided by total bank length. Over the year, estimates for the meandering
    buffer, pasture and row-crop groups were 65, 293 and 389 kg/m. The corresponding
    estimate for channelized row-crop segments was 115 kg/m. The study did not measure
    exported sediment mass at the outlet.
  snapshot_sha256: 1c2d011c92e882a41d47cd7e158c396025749ee0a3cb8c755cae5784b92fd279
  accessed_at: '2026-12-18T06:46:41.460701Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bear-creek-riparian-land-use-and-bank-soil-retreat/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bear-creek-riparian-land-use-and-bank-soil-retreat/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bear-creek-riparian-land-use-and-bank-soil-retreat/projected.tsv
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
  topic: Soil retreat and deposition along Bear Creek streambanks under different
    land uses
  outcome: supported
  summary: The one forest-buffer segment, two meandering crop segments, two meandering
    pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin
    plots, respectively. Investigators selected plots at random within severe or very
    severe eroding banks. The 1,072 pins were subsamples within 33 plots along one
    creek. The existing meandering reaches adjoined one forest buffer, separate cattle
    and horse pastures, and two cultivated fields. Three straightened reaches also
    bordered cultivated fields. Investigators monitored these land uses and measured
    bank conditions repeatedly for a year. From June 6, 1998 to June 6, 1999, mean
    annual retreat on meanders was 142 ± 50 mm for the forest buffer, 295 ± 54 mm
    for pasture and 387 ± 54 mm for row crops (model-estimated standard errors). The
    three-group comparison gave P = 0.06. The forest segment had 199 mm less retreat
    than the combined pasture and row-crop mean (P = 0.005). The study assigned 600
    mm to a lost pin. From June 6 to 21, 1998, mean bank retreat was 81 mm during
    242 mm of rain. From February 28 to April 4, 1999, pin changes indicated 4 mm
    of deposition during 21 mm of rain. From April 5 to 18, 1999, retreat reached
    84 mm during 150 mm of rain. Each value is a distance over its indicated interval.
    The measured lengths classified as severely or very severely eroding were 1.73
    of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84 of
    4.16 km for the meandering row crops. These correspond to 27%, 42% and 44% of
    the surveyed bank length in each group. Mean soil bulk densities were 1.24 ± 0.04
    g/mL in the meandering forest buffer, 1.33 ± 0.03 in the meandering pastures,
    1.33 ± 0.03 in meandering row crops and 1.38 ± 0.03 in channelized row crops.
    The reported four-group P value was 0.08. The authors combined measured retreat,
    bulk density and mapped eroding area, then divided by total bank length. Over
    the year, estimates for the meandering buffer, pasture and row-crop groups were
    65, 293 and 389 kg/m. The corresponding estimate for channelized row-crop segments
    was 115 kg/m. The study did not measure exported sediment mass at the outlet.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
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
  issue_key: bear-creek-riparian-land-use-and-bank-soil-retreat
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field measurements document annual and episodic loss of riparian bank soil
    at Bear Creek
  description: The one forest-buffer segment, two meandering crop segments, two meandering
    pasture segments and three channelized crop segments contained 7, 8, 9 and 9 pin
    plots, respectively. Investigators selected plots at random within severe or very
    severe eroding banks. The 1,072 pins were subsamples within 33 plots along one
    creek. The existing meandering reaches adjoined one forest buffer, separate cattle
    and horse pastures, and two cultivated fields. Three straightened reaches also
    bordered cultivated fields. Investigators monitored these land uses and measured
    bank conditions repeatedly for a year. From June 6, 1998 to June 6, 1999, mean
    annual retreat on meanders was 142 ± 50 mm for the forest buffer, 295 ± 54 mm
    for pasture and 387 ± 54 mm for row crops (model-estimated standard errors). The
    three-group comparison gave P = 0.06. The forest segment had 199 mm less retreat
    than the combined pasture and row-crop mean (P = 0.005). The study assigned 600
    mm to a lost pin. From June 6 to 21, 1998, mean bank retreat was 81 mm during
    242 mm of rain. From February 28 to April 4, 1999, pin changes indicated 4 mm
    of deposition during 21 mm of rain. From April 5 to 18, 1999, retreat reached
    84 mm during 150 mm of rain. Each value is a distance over its indicated interval.
    The measured lengths classified as severely or very severely eroding were 1.73
    of 6.37 km for the forest buffer, 1.81 of 4.35 km for the pastures and 1.84 of
    4.16 km for the meandering row crops. These correspond to 27%, 42% and 44% of
    the surveyed bank length in each group. Mean soil bulk densities were 1.24 ± 0.04
    g/mL in the meandering forest buffer, 1.33 ± 0.03 in the meandering pastures,
    1.33 ± 0.03 in meandering row crops and 1.38 ± 0.03 in channelized row crops.
    The reported four-group P value was 0.08. The authors combined measured retreat,
    bulk density and mapped eroding area, then divided by total bank length. Over
    the year, estimates for the meandering buffer, pasture and row-crop groups were
    65, 293 and 389 kg/m. The corresponding estimate for channelized row-crop segments
    was 115 kg/m. The study did not measure exported sediment mass at the outlet.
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
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add interval bank retreat, bank density and estimated soil mass loss
    from the Bear Creek field survey.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the 33 pin plots and eight pre-existing segments against the Methods and
    the observation intervals against Table 2.
  - Verify the mean annual distances, standard errors, assessed length and separate
    mass calculation in Table 3.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Authoritative study graph
limitations:
- The plots were sampled within already eroding banks on one creek. Land use, channel
  form, livestock, location and management history varied among the eight segments.
- Changes in pin exposure represent net change over each observation interval. A lost
  pin was assigned a retreat distance, and several months elapsed between winter readings.
- Retreat, mapped bank length and sampled soil density were field observations. Soil
  mass loss per unit length was calculated from these inputs. The authors also considered
  a hypothetical all-buffer reach.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T233634Z-coastal-plain-riparian-buffer-soil-and-nitrous-oxide-accumulation
  relationship: follows_up
```
