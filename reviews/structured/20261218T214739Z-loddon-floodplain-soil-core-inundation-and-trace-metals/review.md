# Flood duration and dissolved metals in porewater of Loddon Meadow soil cores

- Review: 20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:45:48.482668Z
- Finished UTC: 2026-12-18T21:47:39.502650Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Inundating intact floodplain soil raised porewater nickel, chromium and zinc concentrations. After drainage, nickel and chromium fell and zinc stayed elevated. Dissolved organic carbon also increased during inundation. Copper showed no significant overall treatment contrast.

## Scope And Provenance

Kelly and colleagues sampled 16 intact soil cores from one River Loddon floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or 40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to time drained. Table 1 describes separate river-water samples from 2018.

Selection: Two GOLD paths identify soil located on a floodplain. The earlier field study at Loddon Meadow followed a natural flood.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 93a53fe2f7fc7338bb927ac287753bfdb89d2521.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.07fe1c5b62 | The native validation passed. |

## Scientific And Domain Assessments

### Flood duration and dissolved metals in porewater of Loddon Meadow soil cores

evidence: supported. Targets: habitatmech:GOLD.07fe1c5b62.

Kelly and colleagues sampled 16 intact soil cores from one River Loddon floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or 40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to time drained. Table 1 describes separate river-water samples from 2018. Nickel and total chromium in the porewater increased from day 0 to day 28 during inundation. Both fell after the cores drained. In Figure 2 the day-0 and day-28 means have different Tukey groups for each element. The overall regime tests had P &lt; 0.01. Speciation detected Cr(III) in prepared samples. Added Cr(VI) was reduced during preparation, limiting the inference about its original valence in the cores. Porewater zinc rose as flooding continued. Figure 2 assigns distinct groups to the initial observation, days 7 and 14, and days 28 and 40. All day-40 arms shared a Tukey group, including the cores allowed to drain. The authors measured concentrations within the cores. Zinc export to the river was outside the experiment. In Figure 2 the average porewater copper concentration declined during flooding and increased again in the drained groups. The overall one-way treatment comparison for copper was nonsignificant. Porewater dissolved organic carbon increased during the first 28 days of flooding. Figure 3 places the day-0 and day-28 means in distinct Tukey groups. The day-28 flooded mean also differs from each of the day-40 drained groups. The overall regime comparison had P &lt; 0.001. The regressions relating carbon and pH to the metals used these same observations. Across the still-flooded observations at days 0, 28 and 40, mean nickel was 7.67, 20.37 and 13.65 µg/L, and mean total chromium was 3.80, 5.56 and 3.97 µg/L. After 33 days of drainage, the four day-40 samples averaged 4.83 µg Ni/L and 2.60 µg Cr/L. Dataset.csv contains 16, 8 and 4 records in the respective flooded means and four per arm at day 40. The figure caption gives N = 4. In the deposited still-flooded series, zinc averaged 101.8, 149.1, 154.5, 360.6 and 474.9 µg/L at days 0, 7, 14, 28 and 40. At the common day-40 endpoint, the 33-, 26- and 12-day drainage groups averaged 465.3, 622.7 and 336.3 µg/L, with four cores in each group. The still-flooded day-0, day-28 and day-40 means were 28.86, 12.94 and 8.48 µg Cu/L. The 33-, 26- and 12-day drained arms at day 40 averaged 21.10, 20.82 and 19.59 µg/L. The initial, day-28 flooded and day-40 continuously flooded means were 56.9, 107.1 and 85.9 mg dissolved organic C/L. At day 40 the means after 33, 26 and 12 days of drainage were 39.5, 37.8 and 42.5 mg C/L. The deposited file identifies treatment and day for each observation and supplies no individual core identifiers.

## Findings

### F1: The existing Loddon field graph lacks an independently assigned flood-duration comparison

minor / open / confirmed; issue key: loddon-floodplain-soil-core-inundation-and-trace-metals.

Inundating intact floodplain soil raised porewater nickel, chromium and zinc concentrations. After drainage, nickel and chromium fell and zinc stayed elevated. Dissolved organic carbon also increased during inundation. Copper showed no significant overall treatment contrast.

## Recommended Actions And Acceptance Checks

### ACT1

Add the assigned flooding and drainage comparison for dissolved metals and organic carbon in porewater of intact Loddon floodplain soil.

- Verify the physical core source, experimental units and paired flooding and drainage durations.
- Check nickel, chromium, zinc and copper concentrations and the separate DOC result against the figures and deposited measurements.
- Preserve the Cr analytical qualification and all preceding field and laboratory graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/floodplain.yaml; Native GOLD floodplain soil, four prior graph inputs and their source attestations | supports | Two GOLD paths identify soil located on a floodplain. The earlier field study at Loddon Meadow followed a natural flood. |
| E2 | https://centaur.reading.ac.uk/92257/10/etc.4830.pdf; Materials and Methods, pp. 2–5; Fig. 1B–C, dates and allocation; Table 2 source soil. | supports | Kelly and colleagues sampled 16 intact soil cores from one River Loddon floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or 40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to time drained. Table 1 describes separate river-water samples from 2018. |
| E3 | https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9; Fig. 2, Ni and Cr rows and Tukey groups. Results on chromium speciation and spike recovery, pp. 6–8. | supports | Nickel and total chromium in the porewater increased from day 0 to day 28 during inundation. Both fell after the cores drained. In Figure 2 the day-0 and day-28 means have different Tukey groups for each element. The overall regime tests had P &lt; 0.01. Speciation detected Cr(III) in prepared samples. Added Cr(VI) was reduced during preparation, limiting the inference about its original valence in the cores. |
| E4 | https://doi.org/10.6084/m9.figshare.11295701.v1; Dataset.csv, Treatment, Day and Ni and Cr columns. Arithmetic means of still-flooded records and four observations per treatment at day 40. | supports | Across the still-flooded observations at days 0, 28 and 40, mean nickel was 7.67, 20.37 and 13.65 µg/L, and mean total chromium was 3.80, 5.56 and 3.97 µg/L. After 33 days of drainage, the four day-40 samples averaged 4.83 µg Ni/L and 2.60 µg Cr/L. Dataset.csv contains 16, 8 and 4 records in the respective flooded means and four per arm at day 40. The figure caption gives N = 4. |
| E5 | https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9; Fig. 2, Zn row, flooded and drained panels; Results p. 8. | supports | Porewater zinc rose as flooding continued. Figure 2 assigns distinct groups to the initial observation, days 7 and 14, and days 28 and 40. All day-40 arms shared a Tukey group, including the cores allowed to drain. The authors measured concentrations within the cores. Zinc export to the river was outside the experiment. |
| E6 | https://doi.org/10.6084/m9.figshare.11295701.v1; Dataset.csv, Treatment, Day and Zn columns. Arithmetic means of still-flooded records and four observations per treatment at day 40. | supports | In the deposited still-flooded series, zinc averaged 101.8, 149.1, 154.5, 360.6 and 474.9 µg/L at days 0, 7, 14, 28 and 40. At the common day-40 endpoint, the 33-, 26- and 12-day drainage groups averaged 465.3, 622.7 and 336.3 µg/L, with four cores in each group. |
| E7 | https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9; Fig. 2, Cu row and omnibus test caption; Results p. 8. | supports | In Figure 2 the average porewater copper concentration declined during flooding and increased again in the drained groups. The overall one-way treatment comparison for copper was nonsignificant. |
| E8 | https://doi.org/10.6084/m9.figshare.11295701.v1; Dataset.csv, Treatment, Day and Cu columns. Arithmetic means of still-flooded records and four observations per treatment at day 40. | supports | The still-flooded day-0, day-28 and day-40 means were 28.86, 12.94 and 8.48 µg Cu/L. The 33-, 26- and 12-day drained arms at day 40 averaged 21.10, 20.82 and 19.59 µg/L. |
| E9 | https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=10; Fig. 3, DOC row, duration series, treatment letters and omnibus result. | supports | Porewater dissolved organic carbon increased during the first 28 days of flooding. Figure 3 places the day-0 and day-28 means in distinct Tukey groups. The day-28 flooded mean also differs from each of the day-40 drained groups. The overall regime comparison had P &lt; 0.001. The regressions relating carbon and pH to the metals used these same observations. |
| E10 | https://doi.org/10.6084/m9.figshare.11295701.v1; Dataset.csv, Treatment, Day and DOC columns. Arithmetic means of still-flooded records and four observations per treatment at day 40. | supports | The initial, day-28 flooded and day-40 continuously flooded means were 56.9, 107.1 and 85.9 mg dissolved organic C/L. At day 40 the means after 33, 26 and 12 days of drainage were 39.5, 37.8 and 42.5 mg C/L. The deposited file identifies treatment and day for each observation and supplies no individual core identifiers. |

## Limits And Additional Notes

- All 16 soil cores came from one floodplain meadow and four received each complete regime. The authors describe allocation without specifying randomization. Repeated sampling and pooling the remaining flooded groups changed the number of observations at each date.
- The figure captions state N = 4. The deposit has four records per treatment and day. Across the arms still flooded, 16, 16, 12, 8 and 4 records contributed at days 0, 7, 14, 28 and 40. Both figure panels share the 40-day continuously flooded endpoint.
- The final comparison cannot separate the duration of inundation from the duration since drainage. Cr speciation after sample preparation and regressions against DOC support only qualified interpretation.
- The river concentrations in Table 1 and the pseudo-total metals in reference soil in Table 2 cover different matrices. No core-to-river flux was measured.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T214739Z-loddon-floodplain-soil-core-inundation-and-trace-metals
kind: record
repository: CultureBotAI/HabitatMech
title: Flood duration and dissolved metals in porewater of Loddon Meadow soil cores
started_at: '2026-12-18T21:45:48.482668Z'
finished_at: '2026-12-18T21:47:39.502650Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Independently examined the study design, original figures, letter
    groups and chromium-spike caveat. Recomputed the published concentrations from
    the deposited observations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Inundating intact floodplain soil raised porewater nickel, chromium and zinc
  concentrations. After drainage, nickel and chromium fell and zinc stayed elevated.
  Dissolved organic carbon also increased during inundation. Copper showed no significant
  overall treatment contrast.
source:
  git_revision: 93a53fe2f7fc7338bb927ac287753bfdb89d2521
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: c2d94140e8f8c59474f7e050abfab64ce4b42a57220dcddc853fcb5930820ed1
    role: target
  - path: reviews/structured/20261216T002802Z-loddon-floodplain-soil-porewater/review.yaml
    sha256: 9392ef51264acd7057da848a17880b110348a581fd1857c682e16b87fc0309a2
    role: context
  - path: reviews/structured/20261217T062247Z-yanga-floodplain-soil-carbon/review.yaml
    sha256: 12fbd55679cd17bc5290de4afebc24f24fd594675ffeccbfe5f9964090e97400
    role: context
  - path: reviews/structured/20261217T221244Z-thur-floodplain-soil-nitrogen-cycling/review.yaml
    sha256: bb3a4e5691840563367b301e79aacb976bfe1e729481bfa7f32e80d64a9421d5
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  label: floodplain soil
  path: data/habitats/terrestrial/floodplain.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
scope:
  description: Kelly and colleagues sampled 16 intact soil cores from one River Loddon
    floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or
    40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators
    sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to
    time drained. Table 1 describes separate river-water samples from 2018.
  selection: Two GOLD paths identify soil located on a floodplain. The earlier field
    study at Loddon Meadow followed a natural flood.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/floodplain.yaml
  locator: Native GOLD floodplain soil, four prior graph inputs and their source attestations
  summary: Two GOLD paths identify soil located on a floodplain. The earlier field
    study at Loddon Meadow followed a natural flood.
  snapshot_sha256: c2d94140e8f8c59474f7e050abfab64ce4b42a57220dcddc853fcb5930820ed1
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://centaur.reading.ac.uk/92257/10/etc.4830.pdf
  locator: Materials and Methods, pp. 2–5; Fig. 1B–C, dates and allocation; Table
    2 source soil.
  summary: Kelly and colleagues sampled 16 intact soil cores from one River Loddon
    floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or
    40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators
    sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to
    time drained. Table 1 describes separate river-water samples from 2018.
  snapshot_sha256: ea372a5ad6d6a553c35f3e1eb7e9043f2c03d5a44f605700d59bbe20fa50fb39
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9
  locator: Fig. 2, Ni and Cr rows and Tukey groups. Results on chromium speciation
    and spike recovery, pp. 6–8.
  summary: Nickel and total chromium in the porewater increased from day 0 to day
    28 during inundation. Both fell after the cores drained. In Figure 2 the day-0
    and day-28 means have different Tukey groups for each element. The overall regime
    tests had P < 0.01. Speciation detected Cr(III) in prepared samples. Added Cr(VI)
    was reduced during preparation, limiting the inference about its original valence
    in the cores.
  snapshot_sha256: e2ac4899afdab6391720d8c4c9c5e46a6a940cf3de94f630fd5d0a0e7ea82bdf
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.11295701.v1
  locator: Dataset.csv, Treatment, Day and Ni and Cr columns. Arithmetic means of
    still-flooded records and four observations per treatment at day 40.
  summary: Across the still-flooded observations at days 0, 28 and 40, mean nickel
    was 7.67, 20.37 and 13.65 µg/L, and mean total chromium was 3.80, 5.56 and 3.97
    µg/L. After 33 days of drainage, the four day-40 samples averaged 4.83 µg Ni/L
    and 2.60 µg Cr/L. Dataset.csv contains 16, 8 and 4 records in the respective flooded
    means and four per arm at day 40. The figure caption gives N = 4.
  snapshot_sha256: 6fbfa47813778a3dc5d7f03224ce8d9e578c377b51fda561a6f4c7a929dfd7e9
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9
  locator: Fig. 2, Zn row, flooded and drained panels; Results p. 8.
  summary: Porewater zinc rose as flooding continued. Figure 2 assigns distinct groups
    to the initial observation, days 7 and 14, and days 28 and 40. All day-40 arms
    shared a Tukey group, including the cores allowed to drain. The authors measured
    concentrations within the cores. Zinc export to the river was outside the experiment.
  snapshot_sha256: e2ac4899afdab6391720d8c4c9c5e46a6a940cf3de94f630fd5d0a0e7ea82bdf
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.11295701.v1
  locator: Dataset.csv, Treatment, Day and Zn columns. Arithmetic means of still-flooded
    records and four observations per treatment at day 40.
  summary: In the deposited still-flooded series, zinc averaged 101.8, 149.1, 154.5,
    360.6 and 474.9 µg/L at days 0, 7, 14, 28 and 40. At the common day-40 endpoint,
    the 33-, 26- and 12-day drainage groups averaged 465.3, 622.7 and 336.3 µg/L,
    with four cores in each group.
  snapshot_sha256: 6fbfa47813778a3dc5d7f03224ce8d9e578c377b51fda561a6f4c7a929dfd7e9
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=9
  locator: Fig. 2, Cu row and omnibus test caption; Results p. 8.
  summary: In Figure 2 the average porewater copper concentration declined during
    flooding and increased again in the drained groups. The overall one-way treatment
    comparison for copper was nonsignificant.
  snapshot_sha256: e2ac4899afdab6391720d8c4c9c5e46a6a940cf3de94f630fd5d0a0e7ea82bdf
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.11295701.v1
  locator: Dataset.csv, Treatment, Day and Cu columns. Arithmetic means of still-flooded
    records and four observations per treatment at day 40.
  summary: The still-flooded day-0, day-28 and day-40 means were 28.86, 12.94 and
    8.48 µg Cu/L. The 33-, 26- and 12-day drained arms at day 40 averaged 21.10, 20.82
    and 19.59 µg/L.
  snapshot_sha256: 6fbfa47813778a3dc5d7f03224ce8d9e578c377b51fda561a6f4c7a929dfd7e9
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://centaur.reading.ac.uk/92257/10/etc.4830.pdf#page=10
  locator: Fig. 3, DOC row, duration series, treatment letters and omnibus result.
  summary: Porewater dissolved organic carbon increased during the first 28 days of
    flooding. Figure 3 places the day-0 and day-28 means in distinct Tukey groups.
    The day-28 flooded mean also differs from each of the day-40 drained groups. The
    overall regime comparison had P < 0.001. The regressions relating carbon and pH
    to the metals used these same observations.
  snapshot_sha256: 09a8cc49c3fa1963b569abf89cd728aa9c23c783d7a50f9a93c9da8eeb4e10ae
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
- evidence_id: E10
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.11295701.v1
  locator: Dataset.csv, Treatment, Day and DOC columns. Arithmetic means of still-flooded
    records and four observations per treatment at day 40.
  summary: The initial, day-28 flooded and day-40 continuously flooded means were
    56.9, 107.1 and 85.9 mg dissolved organic C/L. At day 40 the means after 33, 26
    and 12 days of drainage were 39.5, 37.8 and 42.5 mg C/L. The deposited file identifies
    treatment and day for each observation and supplies no individual core identifiers.
  snapshot_sha256: 6fbfa47813778a3dc5d7f03224ce8d9e578c377b51fda561a6f4c7a929dfd7e9
  accessed_at: '2026-12-18T21:47:39.502650Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/floodplain.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/loddon-floodplain-soil-core-inundation-and-trace-metals/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/loddon-floodplain-soil-core-inundation-and-trace-metals/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/loddon-floodplain-soil-core-inundation-and-trace-metals/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Flood duration and dissolved metals in porewater of Loddon Meadow soil cores
  outcome: supported
  summary: Kelly and colleagues sampled 16 intact soil cores from one River Loddon
    floodplain meadow in May 2017. Four cores per arm were flooded for 7, 14, 28 or
    40 days, then drained for the remaining 33, 26, 12 or 0 days. The investigators
    sampled core porewater at about 8 cm. Day-40 comparisons couple time flooded to
    time drained. Table 1 describes separate river-water samples from 2018. Nickel
    and total chromium in the porewater increased from day 0 to day 28 during inundation.
    Both fell after the cores drained. In Figure 2 the day-0 and day-28 means have
    different Tukey groups for each element. The overall regime tests had P < 0.01.
    Speciation detected Cr(III) in prepared samples. Added Cr(VI) was reduced during
    preparation, limiting the inference about its original valence in the cores. Porewater
    zinc rose as flooding continued. Figure 2 assigns distinct groups to the initial
    observation, days 7 and 14, and days 28 and 40. All day-40 arms shared a Tukey
    group, including the cores allowed to drain. The authors measured concentrations
    within the cores. Zinc export to the river was outside the experiment. In Figure
    2 the average porewater copper concentration declined during flooding and increased
    again in the drained groups. The overall one-way treatment comparison for copper
    was nonsignificant. Porewater dissolved organic carbon increased during the first
    28 days of flooding. Figure 3 places the day-0 and day-28 means in distinct Tukey
    groups. The day-28 flooded mean also differs from each of the day-40 drained groups.
    The overall regime comparison had P < 0.001. The regressions relating carbon and
    pH to the metals used these same observations. Across the still-flooded observations
    at days 0, 28 and 40, mean nickel was 7.67, 20.37 and 13.65 µg/L, and mean total
    chromium was 3.80, 5.56 and 3.97 µg/L. After 33 days of drainage, the four day-40
    samples averaged 4.83 µg Ni/L and 2.60 µg Cr/L. Dataset.csv contains 16, 8 and
    4 records in the respective flooded means and four per arm at day 40. The figure
    caption gives N = 4. In the deposited still-flooded series, zinc averaged 101.8,
    149.1, 154.5, 360.6 and 474.9 µg/L at days 0, 7, 14, 28 and 40. At the common
    day-40 endpoint, the 33-, 26- and 12-day drainage groups averaged 465.3, 622.7
    and 336.3 µg/L, with four cores in each group. The still-flooded day-0, day-28
    and day-40 means were 28.86, 12.94 and 8.48 µg Cu/L. The 33-, 26- and 12-day drained
    arms at day 40 averaged 21.10, 20.82 and 19.59 µg/L. The initial, day-28 flooded
    and day-40 continuously flooded means were 56.9, 107.1 and 85.9 mg dissolved organic
    C/L. At day 40 the means after 33, 26 and 12 days of drainage were 39.5, 37.8
    and 42.5 mg C/L. The deposited file identifies treatment and day for each observation
    and supplies no individual core identifiers.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
findings:
- finding_id: F1
  issue_key: loddon-floodplain-soil-core-inundation-and-trace-metals
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing Loddon field graph lacks an independently assigned flood-duration
    comparison
  description: Inundating intact floodplain soil raised porewater nickel, chromium
    and zinc concentrations. After drainage, nickel and chromium fell and zinc stayed
    elevated. Dissolved organic carbon also increased during inundation. Copper showed
    no significant overall treatment contrast.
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
  - E9
  - E10
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the assigned flooding and drainage comparison for dissolved metals
    and organic carbon in porewater of intact Loddon floodplain soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the physical core source, experimental units and paired flooding and drainage
    durations.
  - Check nickel, chromium, zinc and copper concentrations and the separate DOC result
    against the figures and deposited measurements.
  - Preserve the Cr analytical qualification and all preceding field and laboratory
    graphs.
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Authoritative study graph
limitations:
- All 16 soil cores came from one floodplain meadow and four received each complete
  regime. The authors describe allocation without specifying randomization. Repeated
  sampling and pooling the remaining flooded groups changed the number of observations
  at each date.
- The figure captions state N = 4. The deposit has four records per treatment and
  day. Across the arms still flooded, 16, 16, 12, 8 and 4 records contributed at days
  0, 7, 14, 28 and 40. Both figure panels share the 40-day continuously flooded endpoint.
- The final comparison cannot separate the duration of inundation from the duration
  since drainage. Cr speciation after sample preparation and regressions against DOC
  support only qualified interpretation.
- The river concentrations in Table 1 and the pseudo-total metals in reference soil
  in Table 2 cover different matrices. No core-to-river flux was measured.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T002802Z-loddon-floodplain-soil-porewater
  relationship: The existing Loddon graph covers a later natural flood at the meadow.
    The 2017 core experiment independently tests imposed inundation and drainage histories.
```
