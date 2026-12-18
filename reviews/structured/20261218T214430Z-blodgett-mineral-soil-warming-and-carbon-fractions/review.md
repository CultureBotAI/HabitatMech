# Review mineral-soil carbon partitioning, calculated stocks and surface gas flux under Blodgett warming

- Review: 20261218T214430Z-blodgett-mineral-soil-warming-and-carbon-fractions
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T21:42:59.490533Z
- Finished UTC: 2026-12-18T21:44:30.999843Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

June 2017, Fig. 2. One mineral-soil core from each of three heated and three paired control plots supplied the physical fractions after 3.5 years of warming. The free particulate fraction contained about 0.34 vs 0.56 g C per g bulk-soil C at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means ± SE). The warming-by-depth test gave P = 0.0206. The within-depth test gave P = 0.074 near the surface and P = 0.027 at depth in the Results (P = 0.02 in the caption). The mineral-associated share at depth was about 0.59 vs 0.77. Its printed P = 0.0155 tests depth across plots. April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14). Stocks were calculated from measured carbon concentrations in fine soil, layer thickness and mean fine-earth bulk densities from three adjacent pits. Both treatments used the same depth-specific densities. The Methods place the pit readings in 2014. The repository dictionary dates the pits to August 2013.

## Scope And Provenance

The existing Blodgett field-warming graph on mineral soil. The three lipid relationships and the separate studies at Coulissenhieb and H.J. Andrews are retained.

Selection: The Blodgett graph already describes lipid responses to warming. Direct measurements from the same experimental plots establish depth-specific differences in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 528ae34ac17d1207bce8916116aeb102bbfac02d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ff82e6ad1b | data/habitats/terrestrial/mineral_soil__5474c25b.yaml | generated | temperate forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |

## Scientific And Domain Assessments

### Soil carbon pools and surface gas flux measured in the same three pairs of warmed and control plots

evidence: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

June 2017, Fig. 2. One mineral-soil core from each of three heated and three paired control plots supplied the physical fractions after 3.5 years of warming. The free particulate fraction contained about 0.34 vs 0.56 g C per g bulk-soil C at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means ± SE). The warming-by-depth test gave P = 0.0206. The within-depth test gave P = 0.074 near the surface and P = 0.027 at depth in the Results (P = 0.02 in the caption). The mineral-associated share at depth was about 0.59 vs 0.77. Its printed P = 0.0155 tests depth across plots. April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14). Stocks were calculated from measured carbon concentrations in fine soil, layer thickness and mean fine-earth bulk densities from three adjacent pits. Both treatments used the same depth-specific densities. The Methods place the pit readings in 2014. The repository dictionary dates the pits to August 2013. March 2014 to December 2018, Fig. 3. Infrared gas analyzers or a cross-calibrated spectrometer measured CO₂ leaving the soil surface at seven permanent collars per plot. The three plot pairs had 30 ± 4% greater mean surface efflux with warming across five years (P &lt; 0.0001). The study reports 8, 11, 8, 9 and 10 measurement dates in successive years. The collars and dates are repeated observations within the plots. Surface flux includes root and microbial contributions. These measurements do not distinguish the carbon fractions supplying the gas.

## Findings

### F1: The mineral-soil warming graph omits direct measurements of particulate carbon, subsoil stocks and surface gas efflux

minor / open / confirmed; issue key: blodgett-mineral-soil-warming-and-carbon-fractions.

The Blodgett graph already describes lipid responses to warming. Direct measurements from the same experimental plots establish depth-specific differences in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux. ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records labeled 1 June 2017, each fraction and depth has one control entry per block and one, three and two heated entries for blocks 1, 2 and 3. Taking the first entry per block reproduces the plotted free-fraction C means: controls/heated 0.334/0.561 at 10–14 cm and 0.337/0.079 at 85–89 cm. Averaging all entries within each plot before averaging the three plots gives heated means of 0.519 and 0.191. The file does not identify the origin of additional entries. Both the figure and deposit label the middle interval 40–44 cm, while the article Methods print 44–49 cm.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the current field-warming graph with the June fractionation samples, April stock cores and repeated surface CO₂ records. Preserve the distinction between the native lipid measurements and the added bulk carbon outcomes.

- Verify one original fractionation core per plot, all extra heated entries in the deposit, the within-depth tests and the carbon denominator.
- Calculate the stock comparisons from depth-specific concentrations and common bulk density. Check the reported uncertainty, date and surface null.
- Verify the collars and plot-pair replication for measured surface efflux. Keep the three existing lipid edges and both other graphs intact.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.ff82e6ad1b; First graph, original three Zosso lipid measurements. | supports | The Blodgett graph already describes lipid responses to warming. Direct measurements from the same experimental plots establish depth-specific differences in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux. |
| E2 | DOI:10.1126/sciadv.abd1343; Fig. 2, soil organic matter fractionation and within-depth analysis. | supports | June 2017, Fig. 2. One mineral-soil core from each of three heated and three paired control plots supplied the physical fractions after 3.5 years of warming. The free particulate fraction contained about 0.34 vs 0.56 g C per g bulk-soil C at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means ± SE). The warming-by-depth test gave P = 0.0206. The within-depth test gave P = 0.074 near the surface and P = 0.027 at depth in the Results (P = 0.02 in the caption). The mineral-associated share at depth was about 0.59 vs 0.77. Its printed P = 0.0155 tests depth across plots. |
| E3 | DOI:10.15485/1896308; proportion of C and Plot fields, June 2017. | supports | ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records labeled 1 June 2017, each fraction and depth has one control entry per block and one, three and two heated entries for blocks 1, 2 and 3. Taking the first entry per block reproduces the plotted free-fraction C means: controls/heated 0.334/0.561 at 10–14 cm and 0.337/0.079 at 85–89 cm. Averaging all entries within each plot before averaging the three plots gives heated means of 0.519 and 0.191. The file does not identify the origin of additional entries. Both the figure and deposit label the middle interval 40–44 cm, while the article Methods print 44–49 cm. |
| E4 | DOI:10.1126/sciadv.abd1343; Fig. 1A and Bulk density measurements, soil profile sampling and analysis. | supports | April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14). Stocks were calculated from measured carbon concentrations in fine soil, layer thickness and mean fine-earth bulk densities from three adjacent pits. Both treatments used the same depth-specific densities. The Methods place the pit readings in 2014. The repository dictionary dates the pits to August 2013. |
| E5 | DOI:10.15485/1896308; 20180404, fine-earth bulk density and percent C, two instrument-defined core series. | supports | ESSDive_5yr_CN_BD_MB.csv, 4 April 2018. The deposit contains 107 depth-by-core measurements, with one 60–70 cm entry for heated plot 1. Weighting field plots equally after averaging available core concentrations at each depth gives control/heated stocks of 4.99/8.24 kg C/m² for 0–10 cm and 9.31/5.92 for 20–90 cm. The mean of the three paired subsoil percentage differences under this weighting is −31.1%. This recalculation and the published 33% deficit use separate summaries. The dates refer to new bulk-soil cores collected after the 2017 fractionation series. |
| E6 | DOI:10.1126/sciadv.abd1343; Fig. 3, surface soil CO₂ efflux, 2014–2018. | supports | March 2014 to December 2018, Fig. 3. Infrared gas analyzers or a cross-calibrated spectrometer measured CO₂ leaving the soil surface at seven permanent collars per plot. The three plot pairs had 30 ± 4% greater mean surface efflux with warming across five years (P &lt; 0.0001). The study reports 8, 11, 8, 9 and 10 measurement dates in successive years. The collars and dates are repeated observations within the plots. Surface flux includes root and microbial contributions. These measurements do not distinguish the carbon fractions supplying the gas. |
| E7 | DOI:10.15485/1896308; collar, plot, treatment, date, g C per m² per hour. | supports | ESSDive_5yr_SurfaceFlux.csv contains 1,901 collar records from three warmed/control plot pairs. In 2014 the matching dates and plot pairs give means of 0.147 vs 0.188 g C/m²/h after averaging the available collars within plot and date (control vs heated). These field observations describe surface CO₂ efflux. The study estimates depth-resolved CO₂ production separately from subsurface gas concentrations and diffusivity. |
| E8 | DOI:10.15485/1896308; Page 1, soil fraction and bulk density data descriptions. | supports | The dictionary dates the bulk-density pits to 21 August 2013 and assigns the carbon concentration and core series to later years. One line lists the middle 2017 fraction interval at 40–44 cm. |

## Limits And Additional Notes

- The field experiment had three independent paired blocks. Repeated visits, collars and core sections are nested within those plots.
- ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records labeled 1 June 2017, each fraction and depth has one control entry per block and one, three and two heated entries for blocks 1, 2 and 3. Taking the first entry per block reproduces the plotted free-fraction C means: controls/heated 0.334/0.561 at 10–14 cm and 0.337/0.079 at 85–89 cm. Averaging all entries within each plot before averaging the three plots gives heated means of 0.519 and 0.191. The file does not identify the origin of additional entries. Both the figure and deposit label the middle interval 40–44 cm, while the article Methods print 44–49 cm.
- April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14). Stocks were calculated from measured carbon concentrations in fine soil, layer thickness and mean fine-earth bulk densities from three adjacent pits. Both treatments used the same depth-specific densities. The Methods place the pit readings in 2014. The repository dictionary dates the pits to August 2013.
- The origin of measured surface CO₂ was not independently apportioned among fractions, roots or microbes.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T214430Z-blodgett-mineral-soil-warming-and-carbon-fractions
kind: record
repository: CultureBotAI/HabitatMech
title: Review mineral-soil carbon partitioning, calculated stocks and surface gas
  flux under Blodgett warming
started_at: '2026-12-18T21:42:59.490533Z'
finished_at: '2026-12-18T21:44:30.999843Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary field report and calculate plot-level carbon
    proportions and stocks from the associated data release. Compare the archived
    entries with the plotted treatment means and the reported field design. A second
    reader checked the physical fractions and the depth-specific tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: June 2017, Fig. 2. One mineral-soil core from each of three heated and three
  paired control plots supplied the physical fractions after 3.5 years of warming.
  The free particulate fraction contained about 0.34 vs 0.56 g C per g bulk-soil C
  at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means ± SE). The warming-by-depth
  test gave P = 0.0206. The within-depth test gave P = 0.074 near the surface and
  P = 0.027 at depth in the Results (P = 0.02 in the caption). The mineral-associated
  share at depth was about 0.59 vs 0.77. Its printed P = 0.0155 tests depth across
  plots. April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years
  of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed
  plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the
  means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14).
  Stocks were calculated from measured carbon concentrations in fine soil, layer thickness
  and mean fine-earth bulk densities from three adjacent pits. Both treatments used
  the same depth-specific densities. The Methods place the pit readings in 2014. The
  repository dictionary dates the pits to August 2013.
source:
  git_revision: 528ae34ac17d1207bce8916116aeb102bbfac02d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
    sha256: d934f86af8e25cbf383dc86dfd16b135e258c31022fffc014f7c7f847a81d4be
    role: target
  - path: reviews/structured/20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio/review.yaml
    sha256: 6fed53ebe6ba28bca07aaa171f451292c2348c1391135f9009768df715416ede
    role: context
  - path: reviews/structured/20261217T143552Z-andrews-mineral-soil-root-exclusion/review.yaml
    sha256: f92dc56807ca30d18e8f816e7b496a85aab3f6dae24db8c3dd09401d818d9b1b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.ff82e6ad1b
  label: temperate forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
scope:
  description: The existing Blodgett field-warming graph on mineral soil. The three
    lipid relationships and the separate studies at Coulissenhieb and H.J. Andrews
    are retained.
  selection: The Blodgett graph already describes lipid responses to warming. Direct
    measurements from the same experimental plots establish depth-specific differences
    in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ff82e6ad1b
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.ff82e6ad1b
  locator: First graph, original three Zosso lipid measurements.
  summary: The Blodgett graph already describes lipid responses to warming. Direct
    measurements from the same experimental plots establish depth-specific differences
    in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux.
  snapshot_sha256: d934f86af8e25cbf383dc86dfd16b135e258c31022fffc014f7c7f847a81d4be
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1126/sciadv.abd1343
  locator: Fig. 2, soil organic matter fractionation and within-depth analysis.
  summary: June 2017, Fig. 2. One mineral-soil core from each of three heated and
    three paired control plots supplied the physical fractions after 3.5 years of
    warming. The free particulate fraction contained about 0.34 vs 0.56 g C per g
    bulk-soil C at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means
    ± SE). The warming-by-depth test gave P = 0.0206. The within-depth test gave P
    = 0.074 near the surface and P = 0.027 at depth in the Results (P = 0.02 in the
    caption). The mineral-associated share at depth was about 0.59 vs 0.77. Its printed
    P = 0.0155 tests depth across plots.
  snapshot_sha256: 1c75111ac3cb844ae16c6e33580fe74b95e7affbe93d0b9657b0a0a0ea2b159f
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.15485/1896308
  locator: proportion of C and Plot fields, June 2017.
  summary: 'ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records
    labeled 1 June 2017, each fraction and depth has one control entry per block and
    one, three and two heated entries for blocks 1, 2 and 3. Taking the first entry
    per block reproduces the plotted free-fraction C means: controls/heated 0.334/0.561
    at 10–14 cm and 0.337/0.079 at 85–89 cm. Averaging all entries within each plot
    before averaging the three plots gives heated means of 0.519 and 0.191. The file
    does not identify the origin of additional entries. Both the figure and deposit
    label the middle interval 40–44 cm, while the article Methods print 44–49 cm.'
  snapshot_sha256: d06934870e518b8f5f68177ea5946aeaffa70139ab91b586f32ce4f56bc670f0
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1126/sciadv.abd1343
  locator: Fig. 1A and Bulk density measurements, soil profile sampling and analysis.
  summary: April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years
    of warming. Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed
    plots, a 33 ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm
    the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P
    = 0.14). Stocks were calculated from measured carbon concentrations in fine soil,
    layer thickness and mean fine-earth bulk densities from three adjacent pits. Both
    treatments used the same depth-specific densities. The Methods place the pit readings
    in 2014. The repository dictionary dates the pits to August 2013.
  snapshot_sha256: 1c75111ac3cb844ae16c6e33580fe74b95e7affbe93d0b9657b0a0a0ea2b159f
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.15485/1896308
  locator: 20180404, fine-earth bulk density and percent C, two instrument-defined
    core series.
  summary: ESSDive_5yr_CN_BD_MB.csv, 4 April 2018. The deposit contains 107 depth-by-core
    measurements, with one 60–70 cm entry for heated plot 1. Weighting field plots
    equally after averaging available core concentrations at each depth gives control/heated
    stocks of 4.99/8.24 kg C/m² for 0–10 cm and 9.31/5.92 for 20–90 cm. The mean of
    the three paired subsoil percentage differences under this weighting is −31.1%.
    This recalculation and the published 33% deficit use separate summaries. The dates
    refer to new bulk-soil cores collected after the 2017 fractionation series.
  snapshot_sha256: 93d61024e8545ddc92afcb5e7a07d15e8c8230b62c7ba820cd52ebe6233dde7d
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.1126/sciadv.abd1343
  locator: Fig. 3, surface soil CO₂ efflux, 2014–2018.
  summary: March 2014 to December 2018, Fig. 3. Infrared gas analyzers or a cross-calibrated
    spectrometer measured CO₂ leaving the soil surface at seven permanent collars
    per plot. The three plot pairs had 30 ± 4% greater mean surface efflux with warming
    across five years (P < 0.0001). The study reports 8, 11, 8, 9 and 10 measurement
    dates in successive years. The collars and dates are repeated observations within
    the plots. Surface flux includes root and microbial contributions. These measurements
    do not distinguish the carbon fractions supplying the gas.
  snapshot_sha256: 1c75111ac3cb844ae16c6e33580fe74b95e7affbe93d0b9657b0a0a0ea2b159f
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: DOI:10.15485/1896308
  locator: collar, plot, treatment, date, g C per m² per hour.
  summary: ESSDive_5yr_SurfaceFlux.csv contains 1,901 collar records from three warmed/control
    plot pairs. In 2014 the matching dates and plot pairs give means of 0.147 vs 0.188
    g C/m²/h after averaging the available collars within plot and date (control vs
    heated). These field observations describe surface CO₂ efflux. The study estimates
    depth-resolved CO₂ production separately from subsurface gas concentrations and
    diffusivity.
  snapshot_sha256: 75d7d9e712a469ac2e7e79f5b6dfa0e864d86437ce17400ce5272c7da0cb1a82
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: DOI:10.15485/1896308
  locator: Page 1, soil fraction and bulk density data descriptions.
  summary: The dictionary dates the bulk-density pits to 21 August 2013 and assigns
    the carbon concentration and core series to later years. One line lists the middle
    2017 fraction interval at 40–44 cm.
  snapshot_sha256: 2f7683a9f34222d6393611ec7f3d94bee385c2bd6860529a776c5288aa476e8f
  accessed_at: '2026-12-18T21:44:30.999843Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/blodgett-mineral-soil-warming-and-carbon-fractions/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/blodgett-mineral-soil-warming-and-carbon-fractions/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/blodgett-mineral-soil-warming-and-carbon-fractions/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil carbon pools and surface gas flux measured in the same three pairs of
    warmed and control plots
  outcome: supported
  summary: June 2017, Fig. 2. One mineral-soil core from each of three heated and
    three paired control plots supplied the physical fractions after 3.5 years of
    warming. The free particulate fraction contained about 0.34 vs 0.56 g C per g
    bulk-soil C at 10–14 cm and 0.34 vs 0.08 at 85–89 cm (control vs heated, means
    ± SE). The warming-by-depth test gave P = 0.0206. The within-depth test gave P
    = 0.074 near the surface and P = 0.027 at depth in the Results (P = 0.02 in the
    caption). The mineral-associated share at depth was about 0.59 vs 0.77. Its printed
    P = 0.0155 tests depth across plots. April 2018, Fig. 1A and Results. Two new
    cores per plot sampled 4.5 years of warming. Mean estimated 20–90 cm stock was
    3.21 ± 1.0 kg C/m² lower in warmed plots, a 33 ± 11% deficit relative to paired
    controls (P = 0.0026). At 0–10 cm the means were 5.00 ± 0.6 and 8.24 ± 1.7 kg
    C/m² in control and warmed plots (P = 0.14). Stocks were calculated from measured
    carbon concentrations in fine soil, layer thickness and mean fine-earth bulk densities
    from three adjacent pits. Both treatments used the same depth-specific densities.
    The Methods place the pit readings in 2014. The repository dictionary dates the
    pits to August 2013. March 2014 to December 2018, Fig. 3. Infrared gas analyzers
    or a cross-calibrated spectrometer measured CO₂ leaving the soil surface at seven
    permanent collars per plot. The three plot pairs had 30 ± 4% greater mean surface
    efflux with warming across five years (P < 0.0001). The study reports 8, 11, 8,
    9 and 10 measurement dates in successive years. The collars and dates are repeated
    observations within the plots. Surface flux includes root and microbial contributions.
    These measurements do not distinguish the carbon fractions supplying the gas.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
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
  issue_key: blodgett-mineral-soil-warming-and-carbon-fractions
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The mineral-soil warming graph omits direct measurements of particulate carbon,
    subsoil stocks and surface gas efflux
  description: 'The Blodgett graph already describes lipid responses to warming. Direct
    measurements from the same experimental plots establish depth-specific differences
    in the partition of soil carbon, estimated stocks and soil-surface CO₂ efflux.
    ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records labeled
    1 June 2017, each fraction and depth has one control entry per block and one,
    three and two heated entries for blocks 1, 2 and 3. Taking the first entry per
    block reproduces the plotted free-fraction C means: controls/heated 0.334/0.561
    at 10–14 cm and 0.337/0.079 at 85–89 cm. Averaging all entries within each plot
    before averaging the three plots gives heated means of 0.519 and 0.191. The file
    does not identify the origin of additional entries. Both the figure and deposit
    label the middle interval 40–44 cm, while the article Methods print 44–49 cm.'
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
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the current field-warming graph with the June fractionation
    samples, April stock cores and repeated surface CO₂ records. Preserve the distinction
    between the native lipid measurements and the added bulk carbon outcomes.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify one original fractionation core per plot, all extra heated entries in the
    deposit, the within-depth tests and the carbon denominator.
  - Calculate the stock comparisons from depth-specific concentrations and common
    bulk density. Check the reported uncertainty, date and surface null.
  - Verify the collars and plot-pair replication for measured surface efflux. Keep
    the three existing lipid edges and both other graphs intact.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
limitations:
- The field experiment had three independent paired blocks. Repeated visits, collars
  and core sections are nested within those plots.
- 'ESSDive_5yr_Blodgett_SOM_fracs.csv, proportion of C. Among 81 records labeled 1
  June 2017, each fraction and depth has one control entry per block and one, three
  and two heated entries for blocks 1, 2 and 3. Taking the first entry per block reproduces
  the plotted free-fraction C means: controls/heated 0.334/0.561 at 10–14 cm and 0.337/0.079
  at 85–89 cm. Averaging all entries within each plot before averaging the three plots
  gives heated means of 0.519 and 0.191. The file does not identify the origin of
  additional entries. Both the figure and deposit label the middle interval 40–44
  cm, while the article Methods print 44–49 cm.'
- April 2018, Fig. 1A and Results. Two new cores per plot sampled 4.5 years of warming.
  Mean estimated 20–90 cm stock was 3.21 ± 1.0 kg C/m² lower in warmed plots, a 33
  ± 11% deficit relative to paired controls (P = 0.0026). At 0–10 cm the means were
  5.00 ± 0.6 and 8.24 ± 1.7 kg C/m² in control and warmed plots (P = 0.14). Stocks
  were calculated from measured carbon concentrations in fine soil, layer thickness
  and mean fine-earth bulk densities from three adjacent pits. Both treatments used
  the same depth-specific densities. The Methods place the pit readings in 2014. The
  repository dictionary dates the pits to August 2013.
- The origin of measured surface CO₂ was not independently apportioned among fractions,
  roots or microbes.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T142412Z-blodgett-mineral-soil-extract-lipid-ratio
  relationship: Adds new carbon-pool and gas endpoints to the same experiment as the
    lipid evidence in this earlier review.
```
