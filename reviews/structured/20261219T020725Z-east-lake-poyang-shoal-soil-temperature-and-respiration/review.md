# Review the temperature response of soil organic matter decomposition at East Lake, Poyang

- Review: 20261219T020725Z-east-lake-poyang-shoal-soil-temperature-and-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:05:37.373019Z
- Finished UTC: 2026-12-19T02:07:25.640934Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At five temperatures between 10 and 30 °C the published mean rate of whole-soil CO₂ release rose from 19.19 to 109.32 µg per g dry soil per day. Surface reed soil had a higher mean at 20 °C than surface mudflat soil. The two deeper intervals had no significant zone differences.

## Scope And Provenance

Temperature dependence of whole-soil CO₂ release from seasonally exposed lakeshore soils at East Lake, a sublake of Poyang Lake in Jiangxi, China.

Selection: The native material is lakeshore wetland-zone soil. Field soils from three shore-parallel transects at East Lake match that material.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 870665747ffcc9f34b8b0de1309f9d019cca271d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b449dc6329 | data/habitats/terrestrial/wetland_zone.yaml | generated | lakeshore wetland zone soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b449dc6329 | The native validation passed. |

## Scientific And Domain Assessments

### Direct whole-soil CO₂ response under controlled temperature

evidence: supported. Targets: habitatmech:GOLD.b449dc6329.

Liu et al., §1.3, Equation 1, §2.1 and Figure 2. Raising the assay temperature from 10 through 15, 20, 25 and 30 °C increased mean CO₂ release from 19.19 through 31.00, 51.67, 77.28 and 109.32 µg per g dry soil per day across the field composites. Fresh samples represented 30 g dry soil and had a common water content of 55% of saturation. Short infrared CO₂ measurements were expressed as rates per day. Equation 1 uses CO₂ gas density. These are whole-soil decomposition estimates with no carbon-isotope or organism-specific partition. Liu et al., §2.1 and Figure 2, R20 panel. In 0–10 cm soil the mudflat, sedge and reed means were approximately 50, 100 and 170 µg CO₂ per g dry soil per day at 20 °C. The within-depth zone test gave P = 0.030 and the reed–mudflat comparison P = 0.024. The authors reported a significant reed–mudflat difference at 15, 25 and 30 °C as well (P = 0.036, 0.032 and 0.023). The plotted intermediate sedge means have no reported significant pairwise difference. Shore elevation, vegetation and inundation history covaried across the three transects.

## Findings

### F1: A controlled respiration measurement is missing from the lakeshore soil record

minor / open / confirmed; issue key: east-lake-poyang-shoal-soil-temperature-and-respiration.

The three current graphs quantify extractable soil nitrogen and phosphorus release or redistribution. An independent Poyang Lake experiment measured bulk-soil CO₂ release under five controlled temperatures in soils collected from shoreline plots.

## Recommended Actions And Acceptance Checks

### ACT1

Append the five-temperature whole-soil decomposition experiment, the measured shoreline and depth contrasts, and the fitted temperature response.

- Preserve all three previous graphs, the existing GOLD attestation and append-only history.
- Distinguish experimentally controlled assay temperature from shoreline and depth associations.
- Retain the dry-soil CO₂ rate basis and the absence of a significant zone difference below 10 cm.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.b449dc6329; Native GOLD soil path and three reviewed earlier graphs | supports | Three predecessor graphs concern nitrogen or phosphorus pools and fluxes. The new temperature experiment sampled the soil of the shoreline wetland directly. |
| E2 | DOI:10.18307/2024.0523; Liu et al., 2024, §§1.2–1.3, Equation 1, §2.1 and Figure 2 | supports | Liu et al., §§1.1–1.3 and Figure 1. In November 2020 the authors sampled exposed wetland soil at East Lake (28°56′06″ N, 116°21′13″ E). One shore-parallel transect represented each of three zones: bare mudflat, Carex sedge and Phragmites reed. Each transect contained eight 1-m² plots. Three cores per plot were composited by depth (0–10, 10–20 and 20–30 cm). This yielded 72 plot-depth samples from 24 plots. The investigators removed visible roots before measuring CO₂ release. The earlier Poyang submergence experiment sampled another site. Liu et al., §1.3, Equation 1, §2.1 and Figure 2. Raising the assay temperature from 10 through 15, 20, 25 and 30 °C increased mean CO₂ release from 19.19 through 31.00, 51.67, 77.28 and 109.32 µg per g dry soil per day across the field composites. Fresh samples represented 30 g dry soil and had a common water content of 55% of saturation. Short infrared CO₂ measurements were expressed as rates per day. Equation 1 uses CO₂ gas density. These are whole-soil decomposition estimates with no carbon-isotope or organism-specific partition. |
| E3 | DOI:10.18307/2024.0523; Printed p. 1429, Figure 2 and §2.1 | supports | Liu et al., §2.1 and Figure 2, R20 panel. In 0–10 cm soil the mudflat, sedge and reed means were approximately 50, 100 and 170 µg CO₂ per g dry soil per day at 20 °C. The within-depth zone test gave P = 0.030 and the reed–mudflat comparison P = 0.024. The authors reported a significant reed–mudflat difference at 15, 25 and 30 °C as well (P = 0.036, 0.032 and 0.023). The plotted intermediate sedge means have no reported significant pairwise difference. Shore elevation, vegetation and inundation history covaried across the three transects. Liu et al., §2.1 and Figure 2. Soils from 0–10 cm released more CO₂ than soils from 10–20 and 20–30 cm (both depth contrasts P &lt; 0.001). At 20 °C the full analysis gave P &lt; 0.001 for depth, P = 0.066 for zone and P = 0.004 for the zone-by-depth interaction. The two deeper intervals showed no significant zone difference. The depth series came from the same plots. |
| E4 | DOI:10.18307/2024.0523; Printed p. 1430, continuation of §2.1; compare Figure 2 on p. 1429 | supports | Liu et al., §§1.3 and 2.1, Equations 2–3 and Figure 2. The authors fitted an exponential to the rates at the five assay temperatures. The estimated factor for a 10 °C rise (Q₁₀) averaged 2.48 and ranged from 1.45 to 3.58. Neither zone nor depth showed a significant difference. Figure 2 gives P = 0.219, 0.389 and 0.633 for zone, depth and interaction. The prose gives 0.218, 0.392 and 0.624 for the same tests. The fitted factor summarizes the measured CO₂ rates. |

## Limits And Additional Notes

- Each shoreline zone was represented by one transect. Field vegetation, hydrology and elevation covaried. Eight plots per transect supply spatial subsamples.
- Infrared CO₂ exchange gives a whole-soil decomposition estimate. The source provides neither a carbon-isotope partition nor species-level respiration. Temperature sensitivity was fitted from the measured rates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T020725Z-east-lake-poyang-shoal-soil-temperature-and-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Review the temperature response of soil organic matter decomposition at East
  Lake, Poyang
started_at: '2026-12-19T02:05:37.373019Z'
finished_at: '2026-12-19T02:07:25.640934Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the primary Methods, printed Results and figure, and compared
    the measurement denominator, regional association and nested plot design with
    independent readings.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At five temperatures between 10 and 30 °C the published mean rate of whole-soil
  CO₂ release rose from 19.19 to 109.32 µg per g dry soil per day. Surface reed soil
  had a higher mean at 20 °C than surface mudflat soil. The two deeper intervals had
  no significant zone differences.
source:
  git_revision: 870665747ffcc9f34b8b0de1309f9d019cca271d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_zone.yaml
    sha256: 58868f52c14a752c8c7b1313bfec2f98ec81c1d463ac5e9f1723a9287ae3df95
    role: target
  - path: reviews/structured/20261218T134529Z-upper-klamath-marsh-soil-water-removal-and-phosphorus-flux/review.yaml
    sha256: fda232d5b35b6fe6ea05ef0dc7bc9c9c316cd05ec4d0b8481ec1e7f7ab6d91a7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.b449dc6329
  label: lakeshore wetland zone soil
  path: data/habitats/terrestrial/wetland_zone.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
scope:
  description: Temperature dependence of whole-soil CO₂ release from seasonally exposed
    lakeshore soils at East Lake, a sublake of Poyang Lake in Jiangxi, China.
  selection: The native material is lakeshore wetland-zone soil. Field soils from
    three shore-parallel transects at East Lake match that material.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b449dc6329
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.b449dc6329
  locator: Native GOLD soil path and three reviewed earlier graphs
  summary: Three predecessor graphs concern nitrogen or phosphorus pools and fluxes.
    The new temperature experiment sampled the soil of the shoreline wetland directly.
  snapshot_sha256: 58868f52c14a752c8c7b1313bfec2f98ec81c1d463ac5e9f1723a9287ae3df95
  accessed_at: '2026-12-19T02:07:25.640934Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.18307/2024.0523
  locator: Liu et al., 2024, §§1.2–1.3, Equation 1, §2.1 and Figure 2
  summary: 'Liu et al., §§1.1–1.3 and Figure 1. In November 2020 the authors sampled
    exposed wetland soil at East Lake (28°56′06″ N, 116°21′13″ E). One shore-parallel
    transect represented each of three zones: bare mudflat, Carex sedge and Phragmites
    reed. Each transect contained eight 1-m² plots. Three cores per plot were composited
    by depth (0–10, 10–20 and 20–30 cm). This yielded 72 plot-depth samples from 24
    plots. The investigators removed visible roots before measuring CO₂ release. The
    earlier Poyang submergence experiment sampled another site. Liu et al., §1.3,
    Equation 1, §2.1 and Figure 2. Raising the assay temperature from 10 through 15,
    20, 25 and 30 °C increased mean CO₂ release from 19.19 through 31.00, 51.67, 77.28
    and 109.32 µg per g dry soil per day across the field composites. Fresh samples
    represented 30 g dry soil and had a common water content of 55% of saturation.
    Short infrared CO₂ measurements were expressed as rates per day. Equation 1 uses
    CO₂ gas density. These are whole-soil decomposition estimates with no carbon-isotope
    or organism-specific partition.'
  snapshot_sha256: a5110e159f60cf2f64f44416394fbbec46a417d787d36c942d74211092f5d81c
  accessed_at: '2026-12-19T02:07:25.640934Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.18307/2024.0523
  locator: Printed p. 1429, Figure 2 and §2.1
  summary: Liu et al., §2.1 and Figure 2, R20 panel. In 0–10 cm soil the mudflat,
    sedge and reed means were approximately 50, 100 and 170 µg CO₂ per g dry soil
    per day at 20 °C. The within-depth zone test gave P = 0.030 and the reed–mudflat
    comparison P = 0.024. The authors reported a significant reed–mudflat difference
    at 15, 25 and 30 °C as well (P = 0.036, 0.032 and 0.023). The plotted intermediate
    sedge means have no reported significant pairwise difference. Shore elevation,
    vegetation and inundation history covaried across the three transects. Liu et
    al., §2.1 and Figure 2. Soils from 0–10 cm released more CO₂ than soils from 10–20
    and 20–30 cm (both depth contrasts P < 0.001). At 20 °C the full analysis gave
    P < 0.001 for depth, P = 0.066 for zone and P = 0.004 for the zone-by-depth interaction.
    The two deeper intervals showed no significant zone difference. The depth series
    came from the same plots.
  snapshot_sha256: b1b7662243a3d6cf41916ac314ca7629fa027ee1c753284fb32a4322efff9b3d
  accessed_at: '2026-12-19T02:07:25.640934Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.18307/2024.0523
  locator: Printed p. 1430, continuation of §2.1; compare Figure 2 on p. 1429
  summary: Liu et al., §§1.3 and 2.1, Equations 2–3 and Figure 2. The authors fitted
    an exponential to the rates at the five assay temperatures. The estimated factor
    for a 10 °C rise (Q₁₀) averaged 2.48 and ranged from 1.45 to 3.58. Neither zone
    nor depth showed a significant difference. Figure 2 gives P = 0.219, 0.389 and
    0.633 for zone, depth and interaction. The prose gives 0.218, 0.392 and 0.624
    for the same tests. The fitted factor summarizes the measured CO₂ rates.
  snapshot_sha256: ed29038742cd67f6752f13de96353f9e91c42f4c3bcce68e07449392e8265669
  accessed_at: '2026-12-19T02:07:25.640934Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_zone.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/east-lake-poyang-shoal-soil-temperature-and-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/east-lake-poyang-shoal-soil-temperature-and-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-b-horizon/.temp/east-lake-poyang-shoal-soil-temperature-and-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b449dc6329
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Direct whole-soil CO₂ response under controlled temperature
  outcome: supported
  summary: Liu et al., §1.3, Equation 1, §2.1 and Figure 2. Raising the assay temperature
    from 10 through 15, 20, 25 and 30 °C increased mean CO₂ release from 19.19 through
    31.00, 51.67, 77.28 and 109.32 µg per g dry soil per day across the field composites.
    Fresh samples represented 30 g dry soil and had a common water content of 55%
    of saturation. Short infrared CO₂ measurements were expressed as rates per day.
    Equation 1 uses CO₂ gas density. These are whole-soil decomposition estimates
    with no carbon-isotope or organism-specific partition. Liu et al., §2.1 and Figure
    2, R20 panel. In 0–10 cm soil the mudflat, sedge and reed means were approximately
    50, 100 and 170 µg CO₂ per g dry soil per day at 20 °C. The within-depth zone
    test gave P = 0.030 and the reed–mudflat comparison P = 0.024. The authors reported
    a significant reed–mudflat difference at 15, 25 and 30 °C as well (P = 0.036,
    0.032 and 0.023). The plotted intermediate sedge means have no reported significant
    pairwise difference. Shore elevation, vegetation and inundation history covaried
    across the three transects.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: east-lake-poyang-shoal-soil-temperature-and-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled respiration measurement is missing from the lakeshore soil record
  description: The three current graphs quantify extractable soil nitrogen and phosphorus
    release or redistribution. An independent Poyang Lake experiment measured bulk-soil
    CO₂ release under five controlled temperatures in soils collected from shoreline
    plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the five-temperature whole-soil decomposition experiment, the
    measured shoreline and depth contrasts, and the fitted temperature response.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three previous graphs, the existing GOLD attestation and append-only
    history.
  - Distinguish experimentally controlled assay temperature from shoreline and depth
    associations.
  - Retain the dry-soil CO₂ rate basis and the absence of a significant zone difference
    below 10 cm.
  target_ids:
  - habitatmech:GOLD.b449dc6329
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_zone.yaml
    role: Authoritative study graph
limitations:
- Each shoreline zone was represented by one transect. Field vegetation, hydrology
  and elevation covaried. Eight plots per transect supply spatial subsamples.
- Infrared CO₂ exchange gives a whole-soil decomposition estimate. The source provides
  neither a carbon-isotope partition nor species-level respiration. Temperature sensitivity
  was fitted from the measured rates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T134529Z-upper-klamath-marsh-soil-water-removal-and-phosphorus-flux
  relationship: The previous review qualified the water balance of the separate Upper
    Klamath soil experiment.
```
