# Cultivation direction, runoff and soil loss from the Woburn arable plots

- Review: 20261218T050918Z-woburn-arable-land-runoff-and-soil-loss
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T05:07:22.150528Z
- Finished UTC: 2026-12-18T05:09:18.198547Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On the Woburn arable plots, across-slope cultivation reduced mean event runoff and the number of events carrying measurable soil. It reduced mean event soil loss within the minimal-tillage treatment. The later data archive contains a large gully event whose inclusion changes the ten-year across-slope mean.

## Scope And Provenance

Assess the original Woburn arable-plot erosion experiment and use the Rothamsted event archive to check annual variability.

Selection: ENVO arable land includes terrestrial land repeatedly cultivated for crops. The sole frozen GOLD organism assertion belongs to its Arable &gt; Agricultural land path. The eight cultivated plots at Great Hill in England are an independent measured example.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f9e98389775ef39abbd4c73c042948e0fa943c9a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001177 | data/habitats/terrestrial/arable_land.yaml | generated | arable land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01001177 | The native validation passed. |
| overlay | passed | True | ENVO:01001177 | The native validation passed. |
| strict | passed | True | ENVO:01001177 | The native validation passed. |

## Scientific And Domain Assessments

### Cultivation direction, runoff and soil loss from the Woburn arable plots

evidence: supported. Targets: ENVO:01001177.

Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope on soils derived from Lower Greensand. Each of two blocks contained one plot per tillage-by-direction combination. Collection tanks at the foot of each enclosed plot received runoff and eroded soil; collectors were in place for 1989–98. Table 3 distinguishes crop years from collection dates. The minimally tilled plots retained crop residues; conventionally tilled plots had residues removed. Within each tillage treatment, one plot in each block was cultivated across the slope and one up and down the slope. Thus two independent plots received each combination, with repeated erosion events measured on each plot. Table 4 gives mean ± SD runoff of 0.82 ± 1.26 mm per plot event across the slope and 1.32 ± 1.35 mm up and down the slope. Each direction pooled 248 observations from four plots. The published comparison found P &lt; 0.05. Under minimal tillage with residues retained, mean event soil loss was 67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope (mean ± SD, 126 measurements on two plots per arm, P &lt; 0.05). Pooled across tillage types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant. Over the ten-year collection series, across-slope plots recorded sediment in 33 ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across four plots per direction, P &lt; 0.01). Each count records events with measurable sediment. Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70 t/ha across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5). The authors found no significant direction effect on this cumulative quantity. Dividing these ten-year means by ten gives long-term annual averages of 0.642 and 1.648 t/ha/year. The public Rothamsted event data yield an across-slope mean of 9.288 t/ha and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means of four plot sums of reported values per direction (248 and 249 recorded soil-loss cells of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in event 11, which archive note 30 attributes to a gully. Leaving this value out brings the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The article gives no row-level explanation for this discrepancy. Quinton, Glendining, Coleman and Ostler (2024), Electronic Rothamsted Archive. In 1995 the collected sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha up and down the slope. Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha. These are arithmetic means of four plot totals per direction, pooled across cultivation systems. Each selected year had five dated events and complete soil-loss observations for all eight plots. These calendar-year contrasts are descriptive.

## Findings

### F1: Erosion and runoff were measured by event on the Woburn arable plots

minor / open / confirmed; issue key: woburn-arable-land-runoff-and-soil-loss.

Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope on soils derived from Lower Greensand. Each of two blocks contained one plot per tillage-by-direction combination. Collection tanks at the foot of each enclosed plot received runoff and eroded soil; collectors were in place for 1989–98. Table 3 distinguishes crop years from collection dates. The minimally tilled plots retained crop residues; conventionally tilled plots had residues removed. Within each tillage treatment, one plot in each block was cultivated across the slope and one up and down the slope. Thus two independent plots received each combination, with repeated erosion events measured on each plot. Table 4 gives mean ± SD runoff of 0.82 ± 1.26 mm per plot event across the slope and 1.32 ± 1.35 mm up and down the slope. Each direction pooled 248 observations from four plots. The published comparison found P &lt; 0.05. Under minimal tillage with residues retained, mean event soil loss was 67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope (mean ± SD, 126 measurements on two plots per arm, P &lt; 0.05). Pooled across tillage types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant. Over the ten-year collection series, across-slope plots recorded sediment in 33 ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across four plots per direction, P &lt; 0.01). Each count records events with measurable sediment. Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70 t/ha across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5). The authors found no significant direction effect on this cumulative quantity. Dividing these ten-year means by ten gives long-term annual averages of 0.642 and 1.648 t/ha/year. The public Rothamsted event data yield an across-slope mean of 9.288 t/ha and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means of four plot sums of reported values per direction (248 and 249 recorded soil-loss cells of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in event 11, which archive note 30 attributes to a gully. Leaving this value out brings the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The article gives no row-level explanation for this discrepancy. Quinton, Glendining, Coleman and Ostler (2024), Electronic Rothamsted Archive. In 1995 the collected sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha up and down the slope. Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha. These are arithmetic means of four plot totals per direction, pooled across cultivation systems. Each selected year had five dated events and complete soil-loss observations for all eight plots. These calendar-year contrasts are descriptive.

## Recommended Actions And Acceptance Checks

### ACT1

Add the cultivation-direction experiment with measured runoff and soil export on arable land.

- Verify field material, two-block allocation, experimental boundaries and water/soil observation periods.
- Recalculate the calendar-year soil losses from all eight plots and distinguish the grouped repeated-event tests from the whole-period plot tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_land.yaml; Native identity and source attestation | supports | ENVO arable land includes terrestrial land repeatedly cultivated for crops. The sole frozen GOLD organism assertion belongs to its Arable &gt; Agricultural land path. The eight cultivated plots at Great Hill in England are an independent measured example. |
| E2 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Methods and Tables 2–3 | supports | Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope on soils derived from Lower Greensand. Each of two blocks contained one plot per tillage-by-direction combination. Collection tanks at the foot of each enclosed plot received runoff and eroded soil; collectors were in place for 1989–98. Table 3 distinguishes crop years from collection dates. |
| E3 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Methods and Table 2 | supports | The minimally tilled plots retained crop residues; conventionally tilled plots had residues removed. Within each tillage treatment, one plot in each block was cultivated across the slope and one up and down the slope. Thus two independent plots received each combination, with repeated erosion events measured on each plot. |
| E4 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Table 4; Results, effects of treatments | supports | Table 4 gives mean ± SD runoff of 0.82 ± 1.26 mm per plot event across the slope and 1.32 ± 1.35 mm up and down the slope. Each direction pooled 248 observations from four plots. The published comparison found P &lt; 0.05. |
| E5 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Table 4; Results, effects of treatments | supports | Under minimal tillage with residues retained, mean event soil loss was 67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope (mean ± SD, 126 measurements on two plots per arm, P &lt; 0.05). Pooled across tillage types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant. |
| E6 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Table 5; Results, number of erosion events | supports | Over the ten-year collection series, across-slope plots recorded sediment in 33 ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across four plots per direction, P &lt; 0.01). Each count records events with measurable sediment. |
| E7 | https://doi.org/10.1111/j.1475-2743.2004.tb00379.x; Table 5; Discussion, soil erosion rates | supports | Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70 t/ha across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5). The authors found no significant direction effect on this cumulative quantity. Dividing these ten-year means by ten gives long-term annual averages of 0.642 and 1.648 t/ha/year. |
| E8 | https://doi.org/10.23637/wrn20-sed-01; Erosion data, event 11, plot 2; note 30; sum of reported event losses by plot; Table 5 of the 2004 article | supports | The public Rothamsted event data yield an across-slope mean of 9.288 t/ha and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means of four plot sums of reported values per direction (248 and 249 recorded soil-loss cells of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in event 11, which archive note 30 attributes to a gully. Leaving this value out brings the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The article gives no row-level explanation for this discrepancy. |
| E9 | https://doi.org/10.23637/wrn20-sed-01; Original e-RA event archive, plot and event data; annual sums of soil loss | supports | Quinton, Glendining, Coleman and Ostler (2024), Electronic Rothamsted Archive. In 1995 the collected sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha up and down the slope. Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha. These are arithmetic means of four plot totals per direction, pooled across cultivation systems. Each selected year had five dated events and complete soil-loss observations for all eight plots. These calendar-year contrasts are descriptive. |

## Limits And Additional Notes

- Erosion and runoff measurements came from eight enclosed plots at one farm. The four treatment combinations had two plots each. A maximum of 63 erosion events was observed in 1989–98. Repeated plot–event records and calendar years share the same plots. The dry sediment and runoff that reached each collector represent export from the individual plot. The study did not directly measure changes in runoff velocity or infiltration caused by the cultivation direction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T050918Z-woburn-arable-land-runoff-and-soil-loss
kind: record
repository: CultureBotAI/HabitatMech
title: Cultivation direction, runoff and soil loss from the Woburn arable plots
started_at: '2026-12-18T05:07:22.150528Z'
finished_at: '2026-12-18T05:09:18.198547Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original Tables 4 and 5. The curator
    independently reduced the public event data, distinguished events from field replication,
    and checked the blocked layout and contrasting periods.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On the Woburn arable plots, across-slope cultivation reduced mean event runoff
  and the number of events carrying measurable soil. It reduced mean event soil loss
  within the minimal-tillage treatment. The later data archive contains a large gully
  event whose inclusion changes the ten-year across-slope mean.
source:
  git_revision: f9e98389775ef39abbd4c73c042948e0fa943c9a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_land.yaml
    sha256: a3a0757d1afe11f6d386c8805a3339d50ef49a9def658a39f3e79e1f1d4c584f
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T063358Z-highfield-arable-land-carbon/review.yaml
    sha256: fa6458fa66c5c806b3fbc40e58544f366ca01dee100753c7a59020c10817a62c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:01001177
  label: arable land
  path: data/habitats/terrestrial/arable_land.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
scope:
  description: Assess the original Woburn arable-plot erosion experiment and use the
    Rothamsted event archive to check annual variability.
  selection: ENVO arable land includes terrestrial land repeatedly cultivated for
    crops. The sole frozen GOLD organism assertion belongs to its Arable > Agricultural
    land path. The eight cultivated plots at Great Hill in England are an independent
    measured example.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01001177
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_land.yaml
  locator: Native identity and source attestation
  summary: ENVO arable land includes terrestrial land repeatedly cultivated for crops.
    The sole frozen GOLD organism assertion belongs to its Arable > Agricultural land
    path. The eight cultivated plots at Great Hill in England are an independent measured
    example.
  snapshot_sha256: a3a0757d1afe11f6d386c8805a3339d50ef49a9def658a39f3e79e1f1d4c584f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Methods and Tables 2–3
  summary: Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope
    on soils derived from Lower Greensand. Each of two blocks contained one plot per
    tillage-by-direction combination. Collection tanks at the foot of each enclosed
    plot received runoff and eroded soil; collectors were in place for 1989–98. Table
    3 distinguishes crop years from collection dates.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Methods and Table 2
  summary: The minimally tilled plots retained crop residues; conventionally tilled
    plots had residues removed. Within each tillage treatment, one plot in each block
    was cultivated across the slope and one up and down the slope. Thus two independent
    plots received each combination, with repeated erosion events measured on each
    plot.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Table 4; Results, effects of treatments
  summary: Table 4 gives mean ± SD runoff of 0.82 ± 1.26 mm per plot event across
    the slope and 1.32 ± 1.35 mm up and down the slope. Each direction pooled 248
    observations from four plots. The published comparison found P < 0.05.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Table 4; Results, effects of treatments
  summary: Under minimal tillage with residues retained, mean event soil loss was
    67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope (mean
    ± SD, 126 measurements on two plots per arm, P < 0.05). Pooled across tillage
    types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Table 5; Results, number of erosion events
  summary: Over the ten-year collection series, across-slope plots recorded sediment
    in 33 ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across
    four plots per direction, P < 0.01). Each count records events with measurable
    sediment.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1111/j.1475-2743.2004.tb00379.x
  locator: Table 5; Discussion, soil erosion rates
  summary: Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70
    t/ha across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5).
    The authors found no significant direction effect on this cumulative quantity.
    Dividing these ten-year means by ten gives long-term annual averages of 0.642
    and 1.648 t/ha/year.
  snapshot_sha256: 33fa93a5a1e8966536bd82eba826c2cc90b24e09fcf1b3d28e0892eb4682573f
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.23637/wrn20-sed-01
  locator: Erosion data, event 11, plot 2; note 30; sum of reported event losses by
    plot; Table 5 of the 2004 article
  summary: The public Rothamsted event data yield an across-slope mean of 9.288 t/ha
    and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means of four
    plot sums of reported values per direction (248 and 249 recorded soil-loss cells
    of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in event
    11, which archive note 30 attributes to a gully. Leaving this value out brings
    the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The article
    gives no row-level explanation for this discrepancy.
  snapshot_sha256: bb0a1147a3876c444bfe4d49bcd449d593d749e1afe9b82962729376f0086843
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.23637/wrn20-sed-01
  locator: Original e-RA event archive, plot and event data; annual sums of soil loss
  summary: Quinton, Glendining, Coleman and Ostler (2024), Electronic Rothamsted Archive.
    In 1995 the collected sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha
    up and down the slope. Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha.
    These are arithmetic means of four plot totals per direction, pooled across cultivation
    systems. Each selected year had five dated events and complete soil-loss observations
    for all eight plots. These calendar-year contrasts are descriptive.
  snapshot_sha256: bb0a1147a3876c444bfe4d49bcd449d593d749e1afe9b82962729376f0086843
  accessed_at: '2026-12-18T05:09:18.198547Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_land.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/woburn-arable-land-runoff-and-soil-loss/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/woburn-arable-land-runoff-and-soil-loss/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/woburn-arable-land-runoff-and-soil-loss/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01001177
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cultivation direction, runoff and soil loss from the Woburn arable plots
  outcome: supported
  summary: Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope
    on soils derived from Lower Greensand. Each of two blocks contained one plot per
    tillage-by-direction combination. Collection tanks at the foot of each enclosed
    plot received runoff and eroded soil; collectors were in place for 1989–98. Table
    3 distinguishes crop years from collection dates. The minimally tilled plots retained
    crop residues; conventionally tilled plots had residues removed. Within each tillage
    treatment, one plot in each block was cultivated across the slope and one up and
    down the slope. Thus two independent plots received each combination, with repeated
    erosion events measured on each plot. Table 4 gives mean ± SD runoff of 0.82 ±
    1.26 mm per plot event across the slope and 1.32 ± 1.35 mm up and down the slope.
    Each direction pooled 248 observations from four plots. The published comparison
    found P < 0.05. Under minimal tillage with residues retained, mean event soil
    loss was 67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope
    (mean ± SD, 126 measurements on two plots per arm, P < 0.05). Pooled across tillage
    types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant.
    Over the ten-year collection series, across-slope plots recorded sediment in 33
    ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across four
    plots per direction, P < 0.01). Each count records events with measurable sediment.
    Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70 t/ha
    across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5). The
    authors found no significant direction effect on this cumulative quantity. Dividing
    these ten-year means by ten gives long-term annual averages of 0.642 and 1.648
    t/ha/year. The public Rothamsted event data yield an across-slope mean of 9.288
    t/ha and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means
    of four plot sums of reported values per direction (248 and 249 recorded soil-loss
    cells of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in
    event 11, which archive note 30 attributes to a gully. Leaving this value out
    brings the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The
    article gives no row-level explanation for this discrepancy. Quinton, Glendining,
    Coleman and Ostler (2024), Electronic Rothamsted Archive. In 1995 the collected
    sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha up and down the slope.
    Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha. These are arithmetic
    means of four plot totals per direction, pooled across cultivation systems. Each
    selected year had five dated events and complete soil-loss observations for all
    eight plots. These calendar-year contrasts are descriptive.
  target_ids:
  - ENVO:01001177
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
findings:
- finding_id: F1
  issue_key: woburn-arable-land-runoff-and-soil-loss
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Erosion and runoff were measured by event on the Woburn arable plots
  description: Eight Great Hill II/III plots at Woburn, England spanned a 7–13% slope
    on soils derived from Lower Greensand. Each of two blocks contained one plot per
    tillage-by-direction combination. Collection tanks at the foot of each enclosed
    plot received runoff and eroded soil; collectors were in place for 1989–98. Table
    3 distinguishes crop years from collection dates. The minimally tilled plots retained
    crop residues; conventionally tilled plots had residues removed. Within each tillage
    treatment, one plot in each block was cultivated across the slope and one up and
    down the slope. Thus two independent plots received each combination, with repeated
    erosion events measured on each plot. Table 4 gives mean ± SD runoff of 0.82 ±
    1.26 mm per plot event across the slope and 1.32 ± 1.35 mm up and down the slope.
    Each direction pooled 248 observations from four plots. The published comparison
    found P < 0.05. Under minimal tillage with residues retained, mean event soil
    loss was 67 ± 202 kg/ha across the slope and 245 ± 571 kg/ha up and down the slope
    (mean ± SD, 126 measurements on two plots per arm, P < 0.05). Pooled across tillage
    types, the corresponding 148 versus 262 kg/ha direction contrast was nonsignificant.
    Over the ten-year collection series, across-slope plots recorded sediment in 33
    ± 6 events, compared with 52 ± 8 on up-and-downslope plots (mean ± SD across four
    plots per direction, P < 0.01). Each count records events with measurable sediment.
    Mean cumulative soil loss across four plots per direction was 6.42 ± 5.70 t/ha
    across slope and 16.48 ± 10.48 t/ha up and down slope (mean ± SD, Table 5). The
    authors found no significant direction effect on this cumulative quantity. Dividing
    these ten-year means by ten gives long-term annual averages of 0.642 and 1.648
    t/ha/year. The public Rothamsted event data yield an across-slope mean of 9.288
    t/ha and an up-and-downslope mean of 16.478 t/ha over 1989–98. These are means
    of four plot sums of reported values per direction (248 and 249 recorded soil-loss
    cells of 252, respectively). On 3 February 1990 plot 2 exported 11.480 t/ha in
    event 11, which archive note 30 attributes to a gully. Leaving this value out
    brings the across-slope mean to 6.418 t/ha, reproducing the published 6.42. The
    article gives no row-level explanation for this discrepancy. Quinton, Glendining,
    Coleman and Ostler (2024), Electronic Rothamsted Archive. In 1995 the collected
    sediment summed to 145.2 kg/ha across slope and 869.6 kg/ha up and down the slope.
    Corresponding means in 1998 were 584.7 and 1,851.1 kg/ha. These are arithmetic
    means of four plot totals per direction, pooled across cultivation systems. Each
    selected year had five dated events and complete soil-loss observations for all
    eight plots. These calendar-year contrasts are descriptive.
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
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the cultivation-direction experiment with measured runoff and soil
    export on arable land.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify field material, two-block allocation, experimental boundaries and water/soil
    observation periods.
  - Recalculate the calendar-year soil losses from all eight plots and distinguish
    the grouped repeated-event tests from the whole-period plot tests.
  target_ids:
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Authoritative study graph
limitations:
- Erosion and runoff measurements came from eight enclosed plots at one farm. The
  four treatment combinations had two plots each. A maximum of 63 erosion events was
  observed in 1989–98. Repeated plot–event records and calendar years share the same
  plots. The dry sediment and runoff that reached each collector represent export
  from the individual plot. The study did not directly measure changes in runoff velocity
  or infiltration caused by the cultivation direction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T063358Z-highfield-arable-land-carbon
  relationship: follows_up
```
