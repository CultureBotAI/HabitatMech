# Dissolved carbon in forest mesocosms with and without the Haw Ridge mineral A horizon

- Review: 20261217T223552Z-oak-ridge-forest-a-horizon-and-dissolved-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T22:34:06.498549Z
- Finished UTC: 2026-12-17T22:35:52.077786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Over 17 months, drainage from the mesocosms with mineral A-horizon soil carried a smaller mean concentration and cumulative amount of dissolved organic carbon than drainage from the litter and organic-horizon treatment. Direct measurements of bulk A-horizon carbon and its radiocarbon signature showed no significant change over this interval.

## Scope And Provenance

Compare drainage below temperate-forest profiles containing mineral A-horizon soil with that below profiles containing only litter and forest-floor organic soil. Assess the collected mineral soil at the beginning and end of the experiment.

Selection: The GOLD path identifies a temperate forest mineral A horizon. The frozen inventory has a hierarchy node and zero counted specimens. Fröberg et al. collected Fullerton-series A-horizon material at Haw Ridge, Tennessee, and used it beneath oak litter and Walker Branch organic soil in reconstructed field mesocosms. That material provides an independent example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e4c005f02efce02670f0d3a4bc6989dab56fb9e2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Dissolved carbon in forest mesocosms with and without the Haw Ridge mineral A horizon

evidence: supported. Targets: habitatmech:GOLD.673a4b9b7b.

The reconstructed profiles shared chestnut oak litter from Pine Ridge and Oe/Oa material from Walker Branch. The full profiles also contained 10 cm of Haw Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The mesocosms were installed beneath a mature deciduous forest canopy. Eight sets of five vessels per profile type supplied the destructive harvests. Mesocosms were placed in the field in February 2006. Enriched litter was added in March and November 2006. Five vessels of each type were harvested per sampling round, with the last collection in August 2007. The initial and final A-horizon observations are destructive samples. Over the experiment, the mean drainage concentration was 39 mg dissolved organic C/L in profiles containing the A horizon and 63 mg/L in litter plus Oe/Oa profiles. Drainage from five vessels per treatment was collected over 51 precipitation events. The authors do not report a separate P value for these two time-averaged means. Cumulative dissolved organic C export was 45 ± 7 versus 61 ± 12 g C/m² in the full and organic-only profiles over 17 months (mean ± SE). Fluxes use measured drainage and carbon concentrations. The authors’ difference of 16 g C/m² compares the outlets of separate profiles. Gross retention and contributions from specific soil layers depend on isotope mass-balance assumptions. Drainage Δ¹⁴C from the profiles containing mineral A-horizon soil was initially close to the bulk-soil value and reached approximately 200–400‰ during the final 12 months. Drainage from the organic-only profiles ranged from roughly 300 to 700‰ during the study. These are observed trajectories of volume-weighted composite samples. Throughfall also supplied radiocarbon-enriched carbon. The carbon concentration of the mineral A horizon averaged 3.5 ± 0.1% initially and 3.3 ± 0.1% at the end (mean ± SE, P = 0.08). The corresponding stock estimates were 3.0 ± 0.1 and 2.8 ± 0.1 kg C/m². Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰ at the final harvest (mean ± SE, P = 0.21). This solid-pool measurement has a different source and time coverage from the radiocarbon of dissolved carbon collected at the outlet.

## Findings

### F1: Oak Ridge mesocosms directly document carbon export beneath the mineral A horizon

minor / open / confirmed; issue key: oak-ridge-forest-a-horizon-and-dissolved-carbon.

The reconstructed profiles shared chestnut oak litter from Pine Ridge and Oe/Oa material from Walker Branch. The full profiles also contained 10 cm of Haw Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The mesocosms were installed beneath a mature deciduous forest canopy. Eight sets of five vessels per profile type supplied the destructive harvests. Mesocosms were placed in the field in February 2006. Enriched litter was added in March and November 2006. Five vessels of each type were harvested per sampling round, with the last collection in August 2007. The initial and final A-horizon observations are destructive samples. Over the experiment, the mean drainage concentration was 39 mg dissolved organic C/L in profiles containing the A horizon and 63 mg/L in litter plus Oe/Oa profiles. Drainage from five vessels per treatment was collected over 51 precipitation events. The authors do not report a separate P value for these two time-averaged means. Cumulative dissolved organic C export was 45 ± 7 versus 61 ± 12 g C/m² in the full and organic-only profiles over 17 months (mean ± SE). Fluxes use measured drainage and carbon concentrations. The authors’ difference of 16 g C/m² compares the outlets of separate profiles. Gross retention and contributions from specific soil layers depend on isotope mass-balance assumptions. Drainage Δ¹⁴C from the profiles containing mineral A-horizon soil was initially close to the bulk-soil value and reached approximately 200–400‰ during the final 12 months. Drainage from the organic-only profiles ranged from roughly 300 to 700‰ during the study. These are observed trajectories of volume-weighted composite samples. Throughfall also supplied radiocarbon-enriched carbon. The carbon concentration of the mineral A horizon averaged 3.5 ± 0.1% initially and 3.3 ± 0.1% at the end (mean ± SE, P = 0.08). The corresponding stock estimates were 3.0 ± 0.1 and 2.8 ± 0.1 kg C/m². Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰ at the final harvest (mean ± SE, P = 0.21). This solid-pool measurement has a different source and time coverage from the radiocarbon of dissolved carbon collected at the outlet.

## Recommended Actions And Acceptance Checks

### ACT1

Add the mesocosm comparisons for dissolved organic carbon export and the mineral soil carbon measurements.

- Verify the source of the A-horizon material and the independent destructive harvest units.
- Separate the measured drainage and carbon concentrations from the isotope-based estimate of retention. Preserve the interval and test for each bulk soil endpoint.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml; Native identity and source attestation | supports | The GOLD path identifies a temperate forest mineral A horizon. The frozen inventory has a hierarchy node and zero counted specimens. Fröberg et al. collected Fullerton-series A-horizon material at Haw Ridge, Tennessee, and used it beneath oak litter and Walker Branch organic soil in reconstructed field mesocosms. That material provides an independent example. |
| E2 | https://doi.org/10.1016/j.geoderma.2008.11.029; Sections 2.1–2.3 and Fig. 1 | supports | The reconstructed profiles shared chestnut oak litter from Pine Ridge and Oe/Oa material from Walker Branch. The full profiles also contained 10 cm of Haw Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The mesocosms were installed beneath a mature deciduous forest canopy. Eight sets of five vessels per profile type supplied the destructive harvests. |
| E3 | https://doi.org/10.1016/j.geoderma.2008.11.029; Sections 2.1–2.3 and Fig. 1 | supports | Mesocosms were placed in the field in February 2006. Enriched litter was added in March and November 2006. Five vessels of each type were harvested per sampling round, with the last collection in August 2007. The initial and final A-horizon observations are destructive samples. |
| E4 | https://doi.org/10.1016/j.geoderma.2008.11.029; Sections 2.3 and 3.2, DOC measurements | supports | Over the experiment, the mean drainage concentration was 39 mg dissolved organic C/L in profiles containing the A horizon and 63 mg/L in litter plus Oe/Oa profiles. Drainage from five vessels per treatment was collected over 51 precipitation events. The authors do not report a separate P value for these two time-averaged means. |
| E5 | https://doi.org/10.1016/j.geoderma.2008.11.029; Section 3.2, Fig. 4, Table 1 and section 4.2 | supports | Cumulative dissolved organic C export was 45 ± 7 versus 61 ± 12 g C/m² in the full and organic-only profiles over 17 months (mean ± SE). Fluxes use measured drainage and carbon concentrations. The authors’ difference of 16 g C/m² compares the outlets of separate profiles. Gross retention and contributions from specific soil layers depend on isotope mass-balance assumptions. |
| E6 | https://doi.org/10.1016/j.geoderma.2008.11.029; Sections 2.3 and 3.5 and Fig. 7 | supports | Drainage Δ¹⁴C from the profiles containing mineral A-horizon soil was initially close to the bulk-soil value and reached approximately 200–400‰ during the final 12 months. Drainage from the organic-only profiles ranged from roughly 300 to 700‰ during the study. These are observed trajectories of volume-weighted composite samples. Throughfall also supplied radiocarbon-enriched carbon. |
| E7 | https://doi.org/10.1016/j.geoderma.2008.11.029; Section 3.1 and Fig. 3, initial and final values | supports | The carbon concentration of the mineral A horizon averaged 3.5 ± 0.1% initially and 3.3 ± 0.1% at the end (mean ± SE, P = 0.08). The corresponding stock estimates were 3.0 ± 0.1 and 2.8 ± 0.1 kg C/m². |
| E8 | https://doi.org/10.1016/j.geoderma.2008.11.029; Section 3.4 and Fig. 6, full-profile mineral soil | supports | Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰ at the final harvest (mean ± SE, P = 0.21). This solid-pool measurement has a different source and time coverage from the radiocarbon of dissolved carbon collected at the outlet. |

## Limits And Additional Notes

- All profiles were experimentally assembled from materials collected at different sites within Oak Ridge. The resulting drainage and bulk-soil comparisons apply to mesocosms underneath one forest canopy.
- The dissolved-carbon flux is calculated from sampled drainage and measured concentrations. Inferring gross retention of roughly 44 g C/m² requires the assumption that DOC contributed by mineral soil shares the radiocarbon signature of its bulk carbon. CO₂ efflux totals include model interpolation and do not directly measure mineral-soil carbon mineralization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T223552Z-oak-ridge-forest-a-horizon-and-dissolved-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Dissolved carbon in forest mesocosms with and without the Haw Ridge mineral
  A horizon
started_at: '2026-12-17T22:34:06.498549Z'
finished_at: '2026-12-17T22:35:52.077786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original sampling schedule,
    mesocosm design, DOC means and cumulative export, and bulk A-horizon carbon and
    radiocarbon comparisons. They distinguished the two outlet measurements from the
    assumed source signatures used in the retention estimates.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Over 17 months, drainage from the mesocosms with mineral A-horizon soil carried
  a smaller mean concentration and cumulative amount of dissolved organic carbon than
  drainage from the litter and organic-horizon treatment. Direct measurements of bulk
  A-horizon carbon and its radiocarbon signature showed no significant change over
  this interval.
source:
  git_revision: e4c005f02efce02670f0d3a4bc6989dab56fb9e2
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: cfb068e1d9c2ba697acdf16be69e2b517bbc13625e527b308fe35914c5c4acbb
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T215003Z-chippewa-hardwood-a-horizon-and-earthworm-invasion/review.yaml
    sha256: 57507932d0d2400fb472fc2c67313db30f9284edab23c732a8ecc7ff11ae210a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Compare drainage below temperate-forest profiles containing mineral
    A-horizon soil with that below profiles containing only litter and forest-floor
    organic soil. Assess the collected mineral soil at the beginning and end of the
    experiment.
  selection: The GOLD path identifies a temperate forest mineral A horizon. The frozen
    inventory has a hierarchy node and zero counted specimens. Fröberg et al. collected
    Fullerton-series A-horizon material at Haw Ridge, Tennessee, and used it beneath
    oak litter and Walker Branch organic soil in reconstructed field mesocosms. That
    material provides an independent example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies a temperate forest mineral A horizon. The frozen
    inventory has a hierarchy node and zero counted specimens. Fröberg et al. collected
    Fullerton-series A-horizon material at Haw Ridge, Tennessee, and used it beneath
    oak litter and Walker Branch organic soil in reconstructed field mesocosms. That
    material provides an independent example.
  snapshot_sha256: cfb068e1d9c2ba697acdf16be69e2b517bbc13625e527b308fe35914c5c4acbb
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Sections 2.1–2.3 and Fig. 1
  summary: The reconstructed profiles shared chestnut oak litter from Pine Ridge and
    Oe/Oa material from Walker Branch. The full profiles also contained 10 cm of Haw
    Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The mesocosms
    were installed beneath a mature deciduous forest canopy. Eight sets of five vessels
    per profile type supplied the destructive harvests.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Sections 2.1–2.3 and Fig. 1
  summary: Mesocosms were placed in the field in February 2006. Enriched litter was
    added in March and November 2006. Five vessels of each type were harvested per
    sampling round, with the last collection in August 2007. The initial and final
    A-horizon observations are destructive samples.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Sections 2.3 and 3.2, DOC measurements
  summary: Over the experiment, the mean drainage concentration was 39 mg dissolved
    organic C/L in profiles containing the A horizon and 63 mg/L in litter plus Oe/Oa
    profiles. Drainage from five vessels per treatment was collected over 51 precipitation
    events. The authors do not report a separate P value for these two time-averaged
    means.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Section 3.2, Fig. 4, Table 1 and section 4.2
  summary: Cumulative dissolved organic C export was 45 ± 7 versus 61 ± 12 g C/m²
    in the full and organic-only profiles over 17 months (mean ± SE). Fluxes use measured
    drainage and carbon concentrations. The authors’ difference of 16 g C/m² compares
    the outlets of separate profiles. Gross retention and contributions from specific
    soil layers depend on isotope mass-balance assumptions.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Sections 2.3 and 3.5 and Fig. 7
  summary: Drainage Δ¹⁴C from the profiles containing mineral A-horizon soil was initially
    close to the bulk-soil value and reached approximately 200–400‰ during the final
    12 months. Drainage from the organic-only profiles ranged from roughly 300 to
    700‰ during the study. These are observed trajectories of volume-weighted composite
    samples. Throughfall also supplied radiocarbon-enriched carbon.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Section 3.1 and Fig. 3, initial and final values
  summary: The carbon concentration of the mineral A horizon averaged 3.5 ± 0.1% initially
    and 3.3 ± 0.1% at the end (mean ± SE, P = 0.08). The corresponding stock estimates
    were 3.0 ± 0.1 and 2.8 ± 0.1 kg C/m².
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1016/j.geoderma.2008.11.029
  locator: Section 3.4 and Fig. 6, full-profile mineral soil
  summary: Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰ at the
    final harvest (mean ± SE, P = 0.21). This solid-pool measurement has a different
    source and time coverage from the radiocarbon of dissolved carbon collected at
    the outlet.
  snapshot_sha256: 7aa19dbc78247c8e96b2d1c270564435e581da925136f98c5427f2553a8471e3
  accessed_at: '2026-12-17T22:35:52.077786Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/oak-ridge-forest-a-horizon-and-dissolved-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/oak-ridge-forest-a-horizon-and-dissolved-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/oak-ridge-forest-a-horizon-and-dissolved-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Dissolved carbon in forest mesocosms with and without the Haw Ridge mineral
    A horizon
  outcome: supported
  summary: The reconstructed profiles shared chestnut oak litter from Pine Ridge and
    Oe/Oa material from Walker Branch. The full profiles also contained 10 cm of Haw
    Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The mesocosms
    were installed beneath a mature deciduous forest canopy. Eight sets of five vessels
    per profile type supplied the destructive harvests. Mesocosms were placed in the
    field in February 2006. Enriched litter was added in March and November 2006.
    Five vessels of each type were harvested per sampling round, with the last collection
    in August 2007. The initial and final A-horizon observations are destructive samples.
    Over the experiment, the mean drainage concentration was 39 mg dissolved organic
    C/L in profiles containing the A horizon and 63 mg/L in litter plus Oe/Oa profiles.
    Drainage from five vessels per treatment was collected over 51 precipitation events.
    The authors do not report a separate P value for these two time-averaged means.
    Cumulative dissolved organic C export was 45 ± 7 versus 61 ± 12 g C/m² in the
    full and organic-only profiles over 17 months (mean ± SE). Fluxes use measured
    drainage and carbon concentrations. The authors’ difference of 16 g C/m² compares
    the outlets of separate profiles. Gross retention and contributions from specific
    soil layers depend on isotope mass-balance assumptions. Drainage Δ¹⁴C from the
    profiles containing mineral A-horizon soil was initially close to the bulk-soil
    value and reached approximately 200–400‰ during the final 12 months. Drainage
    from the organic-only profiles ranged from roughly 300 to 700‰ during the study.
    These are observed trajectories of volume-weighted composite samples. Throughfall
    also supplied radiocarbon-enriched carbon. The carbon concentration of the mineral
    A horizon averaged 3.5 ± 0.1% initially and 3.3 ± 0.1% at the end (mean ± SE,
    P = 0.08). The corresponding stock estimates were 3.0 ± 0.1 and 2.8 ± 0.1 kg C/m².
    Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰ at the final harvest
    (mean ± SE, P = 0.21). This solid-pool measurement has a different source and
    time coverage from the radiocarbon of dissolved carbon collected at the outlet.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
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
  issue_key: oak-ridge-forest-a-horizon-and-dissolved-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Oak Ridge mesocosms directly document carbon export beneath the mineral A
    horizon
  description: The reconstructed profiles shared chestnut oak litter from Pine Ridge
    and Oe/Oa material from Walker Branch. The full profiles also contained 10 cm
    of Haw Ridge mineral A-horizon soil from a Fullerton-series Typic Paleudult. The
    mesocosms were installed beneath a mature deciduous forest canopy. Eight sets
    of five vessels per profile type supplied the destructive harvests. Mesocosms
    were placed in the field in February 2006. Enriched litter was added in March
    and November 2006. Five vessels of each type were harvested per sampling round,
    with the last collection in August 2007. The initial and final A-horizon observations
    are destructive samples. Over the experiment, the mean drainage concentration
    was 39 mg dissolved organic C/L in profiles containing the A horizon and 63 mg/L
    in litter plus Oe/Oa profiles. Drainage from five vessels per treatment was collected
    over 51 precipitation events. The authors do not report a separate P value for
    these two time-averaged means. Cumulative dissolved organic C export was 45 ±
    7 versus 61 ± 12 g C/m² in the full and organic-only profiles over 17 months (mean
    ± SE). Fluxes use measured drainage and carbon concentrations. The authors’ difference
    of 16 g C/m² compares the outlets of separate profiles. Gross retention and contributions
    from specific soil layers depend on isotope mass-balance assumptions. Drainage
    Δ¹⁴C from the profiles containing mineral A-horizon soil was initially close to
    the bulk-soil value and reached approximately 200–400‰ during the final 12 months.
    Drainage from the organic-only profiles ranged from roughly 300 to 700‰ during
    the study. These are observed trajectories of volume-weighted composite samples.
    Throughfall also supplied radiocarbon-enriched carbon. The carbon concentration
    of the mineral A horizon averaged 3.5 ± 0.1% initially and 3.3 ± 0.1% at the end
    (mean ± SE, P = 0.08). The corresponding stock estimates were 3.0 ± 0.1 and 2.8
    ± 0.1 kg C/m². Bulk mineral A-horizon Δ¹⁴C was 123 ± 5‰ initially and 129 ± 7‰
    at the final harvest (mean ± SE, P = 0.21). This solid-pool measurement has a
    different source and time coverage from the radiocarbon of dissolved carbon collected
    at the outlet.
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
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the mesocosm comparisons for dissolved organic carbon export and
    the mineral soil carbon measurements.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the source of the A-horizon material and the independent destructive harvest
    units.
  - Separate the measured drainage and carbon concentrations from the isotope-based
    estimate of retention. Preserve the interval and test for each bulk soil endpoint.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- All profiles were experimentally assembled from materials collected at different
  sites within Oak Ridge. The resulting drainage and bulk-soil comparisons apply to
  mesocosms underneath one forest canopy.
- The dissolved-carbon flux is calculated from sampled drainage and measured concentrations.
  Inferring gross retention of roughly 44 g C/m² requires the assumption that DOC
  contributed by mineral soil shares the radiocarbon signature of its bulk carbon.
  CO₂ efflux totals include model interpolation and do not directly measure mineral-soil
  carbon mineralization.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T215003Z-chippewa-hardwood-a-horizon-and-earthworm-invasion
  relationship: follows_up
```
