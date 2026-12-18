# Review pre-existing differences in soil water across the Luquillo warming plots

- Review: 20261218T175226Z-luquillo-slope-water-before-and-during-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T17:51:04.128068Z
- Finished UTC: 2026-12-18T17:52:26.103815Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

There was one control and one heated plot at each position. These time series describe the plots. Pre-existing differences also contribute to the slope-specific comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At mid slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3565/0.3450. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.3612/0.2917. Over the full preceding archive from August 2015 the means were 0.3531/0.2991 (8,985 paired timestamps). The future warmed plot was already drier in both pre-treatment summaries. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At upper slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.2854/0.3383. Over the full preceding archive from August 2015 the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed plot was already wetter. Two impossible center-probe readings in April 2016 were excluded from the full pre-treatment comparison. The upper control water mean uses its mid and edge probes as in the original analysis.

## Scope And Provenance

One understory and soil warming experiment at the Sabana Field Research Station in the Luquillo Experimental Forest. The same site, intervention and plot pairs underlie the published chamber results and ESS-DIVE deposition.

Selection: The tropical-warming graph records an imposed field treatment and total CO₂ efflux at three slope positions. The middle and upper plot pairs had the same water-content ordering before and during treatment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cff5390b6edf0e80bc24f032060885ae893dfb92.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005778 | The native validation passed. |
| overlay | passed | True | ENVO:00005778 | The native validation passed. |
| strict | passed | True | ENVO:00005778 | The native validation passed. |

## Scientific And Domain Assessments

### Volumetric soil water before and during warming and the denominators for chamber efflux

evidence: supported. Targets: ENVO:00005778.

There was one control and one heated plot at each position. These time series describe the plots. Pre-existing differences also contribute to the slope-specific comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At lower slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.4330/0.4483. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.4124/0.3676. Over the full preceding archive from August 2015 the means were 0.4064/0.3916 (8,985 paired timestamps). The warmed plot was wetter than its control in the final pre-treatment month, but drier when all preceding dates were averaged. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At upper slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.2854/0.3383. Over the full preceding archive from August 2015 the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed plot was already wetter. Two impossible center-probe readings in April 2016 were excluded from the full pre-treatment comparison. The upper control water mean uses its mid and edge probes as in the original analysis.

## Findings

### F1: The respiration graph omits the plot-specific water history needed to interpret slope comparisons

minor / open / confirmed; issue key: luquillo-slope-water-before-and-during-soil-warming.

There was one control and one heated plot at each position. These time series describe the plots. Pre-existing differences also contribute to the slope-specific comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At upper slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.2854/0.3383. Over the full preceding archive from August 2015 the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed plot was already wetter. Two impossible center-probe readings in April 2016 were excluded from the full pre-treatment comparison. The upper control water mean uses its mid and edge probes as in the original analysis.

## Recommended Actions And Acceptance Checks

### ACT1

Record each soil-water plot comparison before and during warming. Identify the feedback reference, field replication and observation denominators of the published and archived efflux summaries.

- Recalculate all three plot pairs over the last pre-treatment month, the full pre-treatment archive and the common hourly treatment period.
- Verify physically impossible pre-treatment entries and their timestamps, slope-specific sample sizes and the volumetric unit.
- Preserve fine-root evidence and both other tropical-soil studies. Distinguish all available chamber observations from reported time-paired effects.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005778; Current generated tropical soil record, second graph. | supports | The tropical-warming graph records an imposed field treatment and total CO₂ efflux at three slope positions. The middle and upper plot pairs had the same water-content ordering before and during treatment. |
| E2 | DOI:10.1038/s41467-025-62065-6; Study Site, Methods, Results and Figures 1–3. | supports | Wood et al., study site and Fig. 3. Three 12 m² warmed plots and three unheated plots with the same infrastructure formed one field pair at each of three slope positions. The infrared treatment warmed understory and soil. Its feedback reference was the mean ambient temperature across the three controls. The authors report 3.69–4.02 °C warming above ambient at 10 cm. Fig. 3d,e compares heated and control soil at 10 cm. The lower and mid warmed plots had lower soil water content, reported as 6.8% and 16% below their paired controls (both P &lt; 0.001 across repeated readings). The text calls the measurement volumetric but prints g water per g soil for absolute differences. Fig. 3f gives an 18% higher water content in the warmed upper-slope plot than in its control (P &lt; 0.001 across repeated readings). Before treatment the authors reported comparable volumetric water content. The study had one field pair at this slope position. |
| E3 | DOI:10.15485/2568416; Processed chamber rows, rsoil, Date_IV, chamber and treat. | supports | In trace_standata2.csv, averaging all available chamber rates equally within each plot yields 3.57/4.65, 6.14/10.22 and 10.23/31.79 µmol CO₂ m⁻² s⁻¹ for control/warmed plots at lower, mid and upper slope. The six record counts are 9,094/8,703, 9,086/9,044 and 8,538/6,614 (51,079 total). This calculation includes observations at times that lack a counterpart in the other chamber. The paper reports a separate paired-time comparison. The chambers measured combined surface efflux. |
| E4 | DOI:10.15485/2568416; Surface_Soil_Data.csv, six plots at lower, mid and upper slope, hourly measurements before warming and during the chamber series. | supports | There was one control and one heated plot at each position. These time series describe the plots. Pre-existing differences also contribute to the slope-specific comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At lower slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.4330/0.4483. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.4124/0.3676. Over the full preceding archive from August 2015 the means were 0.4064/0.3916 (8,985 paired timestamps). The warmed plot was wetter than its control in the final pre-treatment month, but drier when all preceding dates were averaged. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At mid slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3565/0.3450. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.3612/0.2917. Over the full preceding archive from August 2015 the means were 0.3531/0.2991 (8,985 paired timestamps). The future warmed plot was already drier in both pre-treatment summaries. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values are given in control/warmed order. At upper slope the final 720 hourly timestamps before warming (29 August–27 September 2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during the chamber series (28 September 2016–5 September 2017) averaged 0.2854/0.3383. Over the full preceding archive from August 2015 the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed plot was already wetter. Two impossible center-probe readings in April 2016 were excluded from the full pre-treatment comparison. The upper control water mean uses its mid and edge probes as in the original analysis. |
| E5 | DOI:10.15485/2568416; Surface_Soil_Data and trace_standata2 sheets: WWC_*_Avg, rsoil, Date and Date_IV. | supports | From 28 September 2016 to 5 September 2017, 8,203 common hourly timestamps in Surface_Soil_Data.csv fall within the window defined by the first and last deposited chamber observation. The water-content unit in the data dictionary is cm³ water per cm³ soil. Each timestamp first averages available probe positions within each plot, using the positions selected in the investigators’ analysis code. |
| E6 | DOI:10.15485/2568416; Wood et al. CO2-time-series.R, lines 213–285 and Fig. 3. | supports | The investigators first averaged sensor positions within individual plots, retaining mid and edge probes for the upper control water series and three positions in the other five plots. |

## Limits And Additional Notes

- One warmed and one control plot per slope position. Probes and time points are repeated observations at these six plots.
- The locator for Figure 3 joins chamber observations to soil observations. Equal weights on every archived chamber reading or fixed hourly soil time point give different summaries. The deposit has 51,079 complete processed records. The paper reports 57,450 readings.
- The treatment combined soil and understory warming. The sensor data do not establish the physical cause of the upper-slope wetting or partition total chamber flux among roots and microbes.
- There was one control and one heated plot at each position. These time series describe the plots. Pre-existing differences also contribute to the slope-specific comparisons.
- The lower-slope pre-treatment sign depends on the historical interval. There is no separately replicated test of warming at a given slope.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T175226Z-luquillo-slope-water-before-and-during-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Review pre-existing differences in soil water across the Luquillo warming plots
started_at: '2026-12-18T17:51:04.128068Z'
finished_at: '2026-12-18T17:52:26.103815Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the original field experiment, figure panels and archived
    data dictionary with independent numerical reductions of chamber and soil-probe
    records. A second reader verified the published comparisons and their units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: There was one control and one heated plot at each position. These time series
  describe the plots. Pre-existing differences also contribute to the slope-specific
  comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in
  Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values
  are given in control/warmed order. At mid slope the final 720 hourly timestamps
  before warming (29 August–27 September 2016) averaged 0.3565/0.3450. The 8,203 common
  hourly readings during the chamber series (28 September 2016–5 September 2017) averaged
  0.3612/0.2917. Over the full preceding archive from August 2015 the means were 0.3531/0.2991
  (8,985 paired timestamps). The future warmed plot was already drier in both pre-treatment
  summaries. Equal-weight hourly means of volumetric water content (cm³/cm³) in Surface_Soil_Data.csv,
  with probe positions first averaged within each plot. Values are given in control/warmed
  order. At upper slope the final 720 hourly timestamps before warming (29 August–27
  September 2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during
  the chamber series (28 September 2016–5 September 2017) averaged 0.2854/0.3383.
  Over the full preceding archive from August 2015 the means were 0.2824/0.3498 (8,983
  paired timestamps). The future warmed plot was already wetter. Two impossible center-probe
  readings in April 2016 were excluded from the full pre-treatment comparison. The
  upper control water mean uses its mid and edge probes as in the original analysis.
source:
  git_revision: cff5390b6edf0e80bc24f032060885ae893dfb92
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: 0639141216ef6c4ebf7fc9fe62f97ea3ff8e2448b4bf0b8995b5ae62959c954e
    role: target
  - path: reviews/structured/20261216T020740Z-luquillo-tropical-soil-warming/review.yaml
    sha256: 810e8e94f29e2f33b07ef0a72e4a2dcc6f7dad1a182d4cb1c625655bf0c9e063
    role: context
  - path: reviews/structured/20261218T074929Z-xishuangbanna-tropical-soil-glucose-carbon-balance/review.yaml
    sha256: af5d9943567a284617d1730bd926b3d5bf00933641464abbce86b6e32611add4
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00005778
  label: tropical soil
  path: data/habitats/terrestrial/tropical_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
scope:
  description: One understory and soil warming experiment at the Sabana Field Research
    Station in the Luquillo Experimental Forest. The same site, intervention and plot
    pairs underlie the published chamber results and ESS-DIVE deposition.
  selection: The tropical-warming graph records an imposed field treatment and total
    CO₂ efflux at three slope positions. The middle and upper plot pairs had the same
    water-content ordering before and during treatment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005778
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005778
  locator: Current generated tropical soil record, second graph.
  summary: The tropical-warming graph records an imposed field treatment and total
    CO₂ efflux at three slope positions. The middle and upper plot pairs had the same
    water-content ordering before and during treatment.
  snapshot_sha256: 0639141216ef6c4ebf7fc9fe62f97ea3ff8e2448b4bf0b8995b5ae62959c954e
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1038/s41467-025-62065-6
  locator: Study Site, Methods, Results and Figures 1–3.
  summary: Wood et al., study site and Fig. 3. Three 12 m² warmed plots and three
    unheated plots with the same infrastructure formed one field pair at each of three
    slope positions. The infrared treatment warmed understory and soil. Its feedback
    reference was the mean ambient temperature across the three controls. The authors
    report 3.69–4.02 °C warming above ambient at 10 cm. Fig. 3d,e compares heated
    and control soil at 10 cm. The lower and mid warmed plots had lower soil water
    content, reported as 6.8% and 16% below their paired controls (both P < 0.001
    across repeated readings). The text calls the measurement volumetric but prints
    g water per g soil for absolute differences. Fig. 3f gives an 18% higher water
    content in the warmed upper-slope plot than in its control (P < 0.001 across repeated
    readings). Before treatment the authors reported comparable volumetric water content.
    The study had one field pair at this slope position.
  snapshot_sha256: fa24bcb4786c2fc66fe3ba1db80a733c679c032a56db5dd65d7a5ff8097a72f2
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.15485/2568416
  locator: Processed chamber rows, rsoil, Date_IV, chamber and treat.
  summary: In trace_standata2.csv, averaging all available chamber rates equally within
    each plot yields 3.57/4.65, 6.14/10.22 and 10.23/31.79 µmol CO₂ m⁻² s⁻¹ for control/warmed
    plots at lower, mid and upper slope. The six record counts are 9,094/8,703, 9,086/9,044
    and 8,538/6,614 (51,079 total). This calculation includes observations at times
    that lack a counterpart in the other chamber. The paper reports a separate paired-time
    comparison. The chambers measured combined surface efflux.
  snapshot_sha256: 7c520fb8baab21b99a6e9212f207cc06a1b2d478dfee1f6f0f17e3d64caa6a24
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.15485/2568416
  locator: Surface_Soil_Data.csv, six plots at lower, mid and upper slope, hourly
    measurements before warming and during the chamber series.
  summary: There was one control and one heated plot at each position. These time
    series describe the plots. Pre-existing differences also contribute to the slope-specific
    comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in
    Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values
    are given in control/warmed order. At lower slope the final 720 hourly timestamps
    before warming (29 August–27 September 2016) averaged 0.4330/0.4483. The 8,203
    common hourly readings during the chamber series (28 September 2016–5 September
    2017) averaged 0.4124/0.3676. Over the full preceding archive from August 2015
    the means were 0.4064/0.3916 (8,985 paired timestamps). The warmed plot was wetter
    than its control in the final pre-treatment month, but drier when all preceding
    dates were averaged. Equal-weight hourly means of volumetric water content (cm³/cm³)
    in Surface_Soil_Data.csv, with probe positions first averaged within each plot.
    Values are given in control/warmed order. At mid slope the final 720 hourly timestamps
    before warming (29 August–27 September 2016) averaged 0.3565/0.3450. The 8,203
    common hourly readings during the chamber series (28 September 2016–5 September
    2017) averaged 0.3612/0.2917. Over the full preceding archive from August 2015
    the means were 0.3531/0.2991 (8,985 paired timestamps). The future warmed plot
    was already drier in both pre-treatment summaries. Equal-weight hourly means of
    volumetric water content (cm³/cm³) in Surface_Soil_Data.csv, with probe positions
    first averaged within each plot. Values are given in control/warmed order. At
    upper slope the final 720 hourly timestamps before warming (29 August–27 September
    2016) averaged 0.3072/0.3838. The 8,203 common hourly readings during the chamber
    series (28 September 2016–5 September 2017) averaged 0.2854/0.3383. Over the full
    preceding archive from August 2015 the means were 0.2824/0.3498 (8,983 paired
    timestamps). The future warmed plot was already wetter. Two impossible center-probe
    readings in April 2016 were excluded from the full pre-treatment comparison. The
    upper control water mean uses its mid and edge probes as in the original analysis.
  snapshot_sha256: f318d641c029f1ae147af630e5f8f7646c45685e83752ad158a3345672fc3978
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.15485/2568416
  locator: 'Surface_Soil_Data and trace_standata2 sheets: WWC_*_Avg, rsoil, Date and
    Date_IV.'
  summary: From 28 September 2016 to 5 September 2017, 8,203 common hourly timestamps
    in Surface_Soil_Data.csv fall within the window defined by the first and last
    deposited chamber observation. The water-content unit in the data dictionary is
    cm³ water per cm³ soil. Each timestamp first averages available probe positions
    within each plot, using the positions selected in the investigators’ analysis
    code.
  snapshot_sha256: 3443f0b766b533e842a91f231bf59d026f58ec8546d401c0add01c55b2cbe421
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.15485/2568416
  locator: Wood et al. CO2-time-series.R, lines 213–285 and Fig. 3.
  summary: The investigators first averaged sensor positions within individual plots,
    retaining mid and edge probes for the upper control water series and three positions
    in the other five plots.
  snapshot_sha256: 13187052f9c386472fa0ab7d236c1f232b82b3c1a003319deb12eec5b5ee91df
  accessed_at: '2026-12-18T17:52:26.103815Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/luquillo-slope-water-before-and-during-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/luquillo-slope-water-before-and-during-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/luquillo-slope-water-before-and-during-soil-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Volumetric soil water before and during warming and the denominators for
    chamber efflux
  outcome: supported
  summary: There was one control and one heated plot at each position. These time
    series describe the plots. Pre-existing differences also contribute to the slope-specific
    comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in
    Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values
    are given in control/warmed order. At lower slope the final 720 hourly timestamps
    before warming (29 August–27 September 2016) averaged 0.4330/0.4483. The 8,203
    common hourly readings during the chamber series (28 September 2016–5 September
    2017) averaged 0.4124/0.3676. Over the full preceding archive from August 2015
    the means were 0.4064/0.3916 (8,985 paired timestamps). The warmed plot was wetter
    than its control in the final pre-treatment month, but drier when all preceding
    dates were averaged. Equal-weight hourly means of volumetric water content (cm³/cm³)
    in Surface_Soil_Data.csv, with probe positions first averaged within each plot.
    Values are given in control/warmed order. At upper slope the final 720 hourly
    timestamps before warming (29 August–27 September 2016) averaged 0.3072/0.3838.
    The 8,203 common hourly readings during the chamber series (28 September 2016–5
    September 2017) averaged 0.2854/0.3383. Over the full preceding archive from August
    2015 the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed
    plot was already wetter. Two impossible center-probe readings in April 2016 were
    excluded from the full pre-treatment comparison. The upper control water mean
    uses its mid and edge probes as in the original analysis.
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: luquillo-slope-water-before-and-during-soil-warming
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The respiration graph omits the plot-specific water history needed to interpret
    slope comparisons
  description: There was one control and one heated plot at each position. These time
    series describe the plots. Pre-existing differences also contribute to the slope-specific
    comparisons. Equal-weight hourly means of volumetric water content (cm³/cm³) in
    Surface_Soil_Data.csv, with probe positions first averaged within each plot. Values
    are given in control/warmed order. At upper slope the final 720 hourly timestamps
    before warming (29 August–27 September 2016) averaged 0.3072/0.3838. The 8,203
    common hourly readings during the chamber series (28 September 2016–5 September
    2017) averaged 0.2854/0.3383. Over the full preceding archive from August 2015
    the means were 0.2824/0.3498 (8,983 paired timestamps). The future warmed plot
    was already wetter. Two impossible center-probe readings in April 2016 were excluded
    from the full pre-treatment comparison. The upper control water mean uses its
    mid and edge probes as in the original analysis.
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
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record each soil-water plot comparison before and during warming. Identify
    the feedback reference, field replication and observation denominators of the
    published and archived efflux summaries.
  finding_ids:
  - F1
  acceptance_checks:
  - Recalculate all three plot pairs over the last pre-treatment month, the full pre-treatment
    archive and the common hourly treatment period.
  - Verify physically impossible pre-treatment entries and their timestamps, slope-specific
    sample sizes and the volumetric unit.
  - Preserve fine-root evidence and both other tropical-soil studies. Distinguish
    all available chamber observations from reported time-paired effects.
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Authoritative study graph
limitations:
- One warmed and one control plot per slope position. Probes and time points are repeated
  observations at these six plots.
- The locator for Figure 3 joins chamber observations to soil observations. Equal
  weights on every archived chamber reading or fixed hourly soil time point give different
  summaries. The deposit has 51,079 complete processed records. The paper reports
  57,450 readings.
- The treatment combined soil and understory warming. The sensor data do not establish
  the physical cause of the upper-slope wetting or partition total chamber flux among
  roots and microbes.
- There was one control and one heated plot at each position. These time series describe
  the plots. Pre-existing differences also contribute to the slope-specific comparisons.
- The lower-slope pre-treatment sign depends on the historical interval. There is
  no separately replicated test of warming at a given slope.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T020740Z-luquillo-tropical-soil-warming
  relationship: Returns to the same three pairs of Luquillo field plots using their
    deposited measurements.
```
