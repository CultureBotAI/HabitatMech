# Water additions, extractable nitrate and ferrous iron in Bisley forest soil

- Review: 20261218T160924Z-bisley-tropical-forest-bulk-soil-water-and-redox-chemistry
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T16:06:38.764838Z
- Finished UTC: 2026-12-18T16:09:24.486253Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 24 days of daily water additions, extractable nitrate was 44% of the concentration in the fluctuating and control treatments. Extractable Fe(II) rose late in the continuously watered plots, while the soil-air oxygen comparison showed no detectable treatment effect.

## Scope And Provenance

Plot-level surface soil moisture, nitrate and ferrous iron and co-located soil air during the 24-day trial.

Selection: The authors sampled bulk surface soil from an upland valley in the Bisley watershed of the Luquillo Experimental Forest, Puerto Rico. They describe this Ultisol in a humid tropical forest and classify the site as subtropical wet forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c594089266cf6150e844ac9420b6901d4249a5b4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e2ed60169c | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml | generated | tropical forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.e2ed60169c | The native validation passed. |

## Scientific And Domain Assessments

### Water additions, extractable nitrate and ferrous iron in Bisley forest soil

evidence: supported. Targets: habitatmech:GOLD.e2ed60169c.

In October 2010 the investigators assigned 18 plots within one 20 × 30 m area to continuous daily watering, intermittent watering or ambient rainfall. The intermittent treatment had two eight-day watering periods separated by eight days of throughfall exclusion. The experimental units were plots. Three 0–20 cm cores formed each plot composite before treatment and at eight-day intervals. The authors did not specify the allocation method or report an arm-specific plot count. Volumetric water content integrated over the upper 20 cm was already slightly but significantly higher in the daily-water plots before the experiment. Daily watering kept those soils above field capacity. During the middle eight-day interval Figure 1 shows means of about 0.55 m³/m³ in those plots and near 0.40 m³/m³ in the intermittent and ambient plots. The latter two treatments showed a decline and subsequent recovery. The investigators found no increase under intermittent watering relative to the ambient plots. The three treatments had similar initial extractable nitrate. By the final sampling, nitrate approximately doubled in the ambient and intermittent groups. In surface soil from the daily-water plots the final nitrate concentration was 44% of that in the other groups (treatment contrast P &lt; 0.05). Figure 2B expresses KCl-extractable nitrate nitrogen relative to pretreatment in µg N/g soil. The 44% refers to final concentrations across treatments. In the daily-water plots, HCl-extractable Fe(II) in 0–20 cm soil rose 98% in the final sampling interval. The authors identify days 18–25 in the text and report a treatment-by-time interaction (P &lt; 0.05). Figure 2D places the penultimate observation near day 17 and the final one at day 25. The plotted means represent changes from pretreatment, approximately −40 to +260 µg Fe(II)/g soil in these plots. The ambient and intermittent treatments showed little change during that interval. Soil-air oxygen at 10 cm showed no significant difference attributable to either watering treatment. The fitted nonlinear rise over time was similar across all three groups (P &lt; 0.05). The sensors measured oxygen in the soil atmosphere at 30-minute intervals. Figure 2A plots changes from pretreatment and reports standard errors. These readings leave the oxygen distribution within individual aggregates unresolved.

## Findings

### F1: Tropical forest bulk soil lacks the tested Bisley water effects on solid-soil nitrate and Fe(II)

minor / open / confirmed; issue key: bisley-tropical-forest-bulk-soil-water-and-redox-chemistry.

After 24 days of daily water additions, extractable nitrate was 44% of the concentration in the fluctuating and control treatments. Extractable Fe(II) rose late in the continuously watered plots, while the soil-air oxygen comparison showed no detectable treatment effect.

## Recommended Actions And Acceptance Checks

### ACT1

Add field-tested moisture, nitrate and Fe(II) responses with the measured soil-air oxygen comparison.

- Check the shared field area, assigned water regimes and pretreatment moisture.
- Verify the nitrate denominator and iron interval against Fig. 2 and the Results.
- Check the soil-air oxygen comparison independently of the time effect and preserve all three existing graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml; Native tropical forest bulk-soil record and three prior graphs | supports | The authors sampled bulk surface soil from an upland valley in the Bisley watershed of the Luquillo Experimental Forest, Puerto Rico. They describe this Ultisol in a humid tropical forest and classify the site as subtropical wet forest. |
| E2 | https://doi.org/10.1007/s10021-012-9631-2; Materials and methods, pp. 578–580, Experimental design and Data collection | supports | In October 2010 the investigators assigned 18 plots within one 20 × 30 m area to continuous daily watering, intermittent watering or ambient rainfall. The intermittent treatment had two eight-day watering periods separated by eight days of throughfall exclusion. The experimental units were plots. Three 0–20 cm cores formed each plot composite before treatment and at eight-day intervals. The authors did not specify the allocation method or report an arm-specific plot count. |
| E3 | https://doi.org/10.1007/s10021-012-9631-2; Fig. 1 and Moisture dynamics, p. 580, volumetric water fraction in 0–20 cm | supports | Volumetric water content integrated over the upper 20 cm was already slightly but significantly higher in the daily-water plots before the experiment. Daily watering kept those soils above field capacity. During the middle eight-day interval Figure 1 shows means of about 0.55 m³/m³ in those plots and near 0.40 m³/m³ in the intermittent and ambient plots. The latter two treatments showed a decline and subsequent recovery. The investigators found no increase under intermittent watering relative to the ambient plots. |
| E4 | https://doi.org/10.1007/s10021-012-9631-2; Fig. 2B and Variation among redox species, pp. 580–581, extractable soil nitrate | supports | The three treatments had similar initial extractable nitrate. By the final sampling, nitrate approximately doubled in the ambient and intermittent groups. In surface soil from the daily-water plots the final nitrate concentration was 44% of that in the other groups (treatment contrast P &lt; 0.05). Figure 2B expresses KCl-extractable nitrate nitrogen relative to pretreatment in µg N/g soil. The 44% refers to final concentrations across treatments. |
| E5 | https://doi.org/10.1007/s10021-012-9631-2; Fig. 2D and text, p. 581, HCl-extractable soil Fe(II), late interval | supports | In the daily-water plots, HCl-extractable Fe(II) in 0–20 cm soil rose 98% in the final sampling interval. The authors identify days 18–25 in the text and report a treatment-by-time interaction (P &lt; 0.05). Figure 2D places the penultimate observation near day 17 and the final one at day 25. The plotted means represent changes from pretreatment, approximately −40 to +260 µg Fe(II)/g soil in these plots. The ambient and intermittent treatments showed little change during that interval. |
| E6 | https://doi.org/10.1007/s10021-012-9631-2; Fig. 2A and text, pp. 580–581, 10-cm soil atmosphere and additive time model | supports | Soil-air oxygen at 10 cm showed no significant difference attributable to either watering treatment. The fitted nonlinear rise over time was similar across all three groups (P &lt; 0.05). The sensors measured oxygen in the soil atmosphere at 30-minute intervals. Figure 2A plots changes from pretreatment and reports standard errors. These readings leave the oxygen distribution within individual aggregates unresolved. |

## Limits And Additional Notes

- Plots came from one upland valley. The article states the total of 18 plots but gives no randomization procedure or explicit plot counts for individual arms. Within-plot soil cores and repeated visits are subsamples.
- Continuous-treatment plots started wetter. The nitrate and iron assays measure extractable material in solid soil. Figure 2F and 2H instead show water sampled at 10 cm by lysimeter.
- Figure 2 shows departures from pretreatment and the text gives percentages using different denominators. Oxygen was measured in bulk soil air at 10 cm, which does not resolve individual micropores.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T160924Z-bisley-tropical-forest-bulk-soil-water-and-redox-chemistry
kind: record
repository: CultureBotAI/HabitatMech
title: Water additions, extractable nitrate and ferrous iron in Bisley forest soil
started_at: '2026-12-18T16:06:38.764838Z'
finished_at: '2026-12-18T16:09:24.486253Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original figures and their measured matrices, times,
    normalizations and reported tests. A second reader checked the sampling and the
    three chemistry contrasts against the same primary source.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 24 days of daily water additions, extractable nitrate was 44% of the
  concentration in the fluctuating and control treatments. Extractable Fe(II) rose
  late in the continuously watered plots, while the soil-air oxygen comparison showed
  no detectable treatment effect.
source:
  git_revision: c594089266cf6150e844ac9420b6901d4249a5b4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
    sha256: 6e0095557d0836675650e5d6ea33690fc504b009bb7312f18801442a2a1f100f
    role: target
  - path: reviews/structured/20261216T231132Z-panama-tropical-bulk-soil-radiocarbon/review.yaml
    sha256: 8a9854dd7ccadd1056b55986b4376f28cbf7dd7e015d41545fc7e6f89bdfd6ea
    role: context
targets:
- target_id: habitatmech:GOLD.e2ed60169c
  label: tropical forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
scope:
  description: Plot-level surface soil moisture, nitrate and ferrous iron and co-located
    soil air during the 24-day trial.
  selection: The authors sampled bulk surface soil from an upland valley in the Bisley
    watershed of the Luquillo Experimental Forest, Puerto Rico. They describe this
    Ultisol in a humid tropical forest and classify the site as subtropical wet forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.e2ed60169c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  locator: Native tropical forest bulk-soil record and three prior graphs
  summary: The authors sampled bulk surface soil from an upland valley in the Bisley
    watershed of the Luquillo Experimental Forest, Puerto Rico. They describe this
    Ultisol in a humid tropical forest and classify the site as subtropical wet forest.
  snapshot_sha256: 6e0095557d0836675650e5d6ea33690fc504b009bb7312f18801442a2a1f100f
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-012-9631-2
  locator: Materials and methods, pp. 578–580, Experimental design and Data collection
  summary: In October 2010 the investigators assigned 18 plots within one 20 × 30
    m area to continuous daily watering, intermittent watering or ambient rainfall.
    The intermittent treatment had two eight-day watering periods separated by eight
    days of throughfall exclusion. The experimental units were plots. Three 0–20 cm
    cores formed each plot composite before treatment and at eight-day intervals.
    The authors did not specify the allocation method or report an arm-specific plot
    count.
  snapshot_sha256: dbe483786d5f325dd183a7255f9ae1b47498d8a057f42b87c1345ee7367e12c2
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-012-9631-2
  locator: Fig. 1 and Moisture dynamics, p. 580, volumetric water fraction in 0–20
    cm
  summary: Volumetric water content integrated over the upper 20 cm was already slightly
    but significantly higher in the daily-water plots before the experiment. Daily
    watering kept those soils above field capacity. During the middle eight-day interval
    Figure 1 shows means of about 0.55 m³/m³ in those plots and near 0.40 m³/m³ in
    the intermittent and ambient plots. The latter two treatments showed a decline
    and subsequent recovery. The investigators found no increase under intermittent
    watering relative to the ambient plots.
  snapshot_sha256: dbe483786d5f325dd183a7255f9ae1b47498d8a057f42b87c1345ee7367e12c2
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-012-9631-2
  locator: Fig. 2B and Variation among redox species, pp. 580–581, extractable soil
    nitrate
  summary: The three treatments had similar initial extractable nitrate. By the final
    sampling, nitrate approximately doubled in the ambient and intermittent groups.
    In surface soil from the daily-water plots the final nitrate concentration was
    44% of that in the other groups (treatment contrast P < 0.05). Figure 2B expresses
    KCl-extractable nitrate nitrogen relative to pretreatment in µg N/g soil. The
    44% refers to final concentrations across treatments.
  snapshot_sha256: dbe483786d5f325dd183a7255f9ae1b47498d8a057f42b87c1345ee7367e12c2
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-012-9631-2
  locator: Fig. 2D and text, p. 581, HCl-extractable soil Fe(II), late interval
  summary: In the daily-water plots, HCl-extractable Fe(II) in 0–20 cm soil rose 98%
    in the final sampling interval. The authors identify days 18–25 in the text and
    report a treatment-by-time interaction (P < 0.05). Figure 2D places the penultimate
    observation near day 17 and the final one at day 25. The plotted means represent
    changes from pretreatment, approximately −40 to +260 µg Fe(II)/g soil in these
    plots. The ambient and intermittent treatments showed little change during that
    interval.
  snapshot_sha256: dbe483786d5f325dd183a7255f9ae1b47498d8a057f42b87c1345ee7367e12c2
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1007/s10021-012-9631-2
  locator: Fig. 2A and text, pp. 580–581, 10-cm soil atmosphere and additive time
    model
  summary: Soil-air oxygen at 10 cm showed no significant difference attributable
    to either watering treatment. The fitted nonlinear rise over time was similar
    across all three groups (P < 0.05). The sensors measured oxygen in the soil atmosphere
    at 30-minute intervals. Figure 2A plots changes from pretreatment and reports
    standard errors. These readings leave the oxygen distribution within individual
    aggregates unresolved.
  snapshot_sha256: dbe483786d5f325dd183a7255f9ae1b47498d8a057f42b87c1345ee7367e12c2
  accessed_at: '2026-12-18T16:09:24.486253Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__e63bcfb7.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bisley-tropical-forest-bulk-soil-water-and-redox-chemistry/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bisley-tropical-forest-bulk-soil-water-and-redox-chemistry/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/bisley-tropical-forest-bulk-soil-water-and-redox-chemistry/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water additions, extractable nitrate and ferrous iron in Bisley forest soil
  outcome: supported
  summary: In October 2010 the investigators assigned 18 plots within one 20 × 30
    m area to continuous daily watering, intermittent watering or ambient rainfall.
    The intermittent treatment had two eight-day watering periods separated by eight
    days of throughfall exclusion. The experimental units were plots. Three 0–20 cm
    cores formed each plot composite before treatment and at eight-day intervals.
    The authors did not specify the allocation method or report an arm-specific plot
    count. Volumetric water content integrated over the upper 20 cm was already slightly
    but significantly higher in the daily-water plots before the experiment. Daily
    watering kept those soils above field capacity. During the middle eight-day interval
    Figure 1 shows means of about 0.55 m³/m³ in those plots and near 0.40 m³/m³ in
    the intermittent and ambient plots. The latter two treatments showed a decline
    and subsequent recovery. The investigators found no increase under intermittent
    watering relative to the ambient plots. The three treatments had similar initial
    extractable nitrate. By the final sampling, nitrate approximately doubled in the
    ambient and intermittent groups. In surface soil from the daily-water plots the
    final nitrate concentration was 44% of that in the other groups (treatment contrast
    P < 0.05). Figure 2B expresses KCl-extractable nitrate nitrogen relative to pretreatment
    in µg N/g soil. The 44% refers to final concentrations across treatments. In the
    daily-water plots, HCl-extractable Fe(II) in 0–20 cm soil rose 98% in the final
    sampling interval. The authors identify days 18–25 in the text and report a treatment-by-time
    interaction (P < 0.05). Figure 2D places the penultimate observation near day
    17 and the final one at day 25. The plotted means represent changes from pretreatment,
    approximately −40 to +260 µg Fe(II)/g soil in these plots. The ambient and intermittent
    treatments showed little change during that interval. Soil-air oxygen at 10 cm
    showed no significant difference attributable to either watering treatment. The
    fitted nonlinear rise over time was similar across all three groups (P < 0.05).
    The sensors measured oxygen in the soil atmosphere at 30-minute intervals. Figure
    2A plots changes from pretreatment and reports standard errors. These readings
    leave the oxygen distribution within individual aggregates unresolved.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: bisley-tropical-forest-bulk-soil-water-and-redox-chemistry
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Tropical forest bulk soil lacks the tested Bisley water effects on solid-soil
    nitrate and Fe(II)
  description: After 24 days of daily water additions, extractable nitrate was 44%
    of the concentration in the fluctuating and control treatments. Extractable Fe(II)
    rose late in the continuously watered plots, while the soil-air oxygen comparison
    showed no detectable treatment effect.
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
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field-tested moisture, nitrate and Fe(II) responses with the measured
    soil-air oxygen comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Check the shared field area, assigned water regimes and pretreatment moisture.
  - Verify the nitrate denominator and iron interval against Fig. 2 and the Results.
  - Check the soil-air oxygen comparison independently of the time effect and preserve
    all three existing graphs.
  target_ids:
  - habitatmech:GOLD.e2ed60169c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e63bcfb7.yaml
    role: Authoritative study graph
limitations:
- Plots came from one upland valley. The article states the total of 18 plots but
  gives no randomization procedure or explicit plot counts for individual arms. Within-plot
  soil cores and repeated visits are subsamples.
- Continuous-treatment plots started wetter. The nitrate and iron assays measure extractable
  material in solid soil. Figure 2F and 2H instead show water sampled at 10 cm by
  lysimeter.
- Figure 2 shows departures from pretreatment and the text gives percentages using
  different denominators. Oxygen was measured in bulk soil air at 10 cm, which does
  not resolve individual micropores.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T231132Z-panama-tropical-bulk-soil-radiocarbon
  relationship: The Panama warming study concerns radiocarbon. The Puerto Rico field
    study tests water treatments on nitrate and ferrous iron.
```
