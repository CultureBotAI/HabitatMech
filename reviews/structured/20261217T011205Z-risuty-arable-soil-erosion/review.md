# Runoff and soil loss under simulated rainfall on arable Cambisol at Řisuty

- Review: 20261217T011205Z-risuty-arable-soil-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T01:09:16.036824Z
- Finished UTC: 2026-12-17T01:12:05.757958Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

On the same farm, direct seeding into a terminated cover crop reduced plot runoff at each maize growth stage and reduced sediment export compared with conventional maize. On prepared fallow, the second rainfall produced more runoff while mean sediment export was similar in both runs.

## Scope And Provenance

Soil and water exported from bounded cultivated plots during imposed field rainfall.

Selection: A cultivated arable Cambisol provided maize treatment plots and prepared bare fallow in the same agricultural field. The data are an independent example of the native soil habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1c00f62eefa68d0184e723c2d3a81b30ca506b5d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005742 | The native validation passed. |
| overlay | passed | True | ENVO:00005742 | The native validation passed. |
| strict | passed | True | ENVO:00005742 | The native validation passed. |

## Scientific And Domain Assessments

### Runoff and sediment export under arable management and successive simulated rain

evidence: supported. Targets: ENVO:00005742.

On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew on conventionally ploughed, downslope-seeded plots or was sown directly into a terminated cover crop. Runoff and transported soil were sampled below 2 × 8 m bounded plots under 60 mm/h simulated rain. Table 1 records 60 maize runs across all management regimes and stages in 2017–2021. The separate bare-fallow trials used vegetation-cleared soil tilled downslope and rolled. A first rainfall at the initial moisture condition was followed after a 15-minute pause by another rainfall on the same plot. Results report 71 successful bare-soil measurements across both conditions during 2016–2021. Figure 5 gives conventional versus direct-seeded mean plot runoff of 251 versus 160 L, 214 versus 36 L, and 275 versus 129 L at successive maize growth stages (BBCH 00–30, 31–60 and 61–99). Each stage mean includes initially dry and subsequent wet runs. Across stages and runs, conventional maize plots exported a reported mean of 2.7 kg of soil per 16 m² plot-run, compared with 0.1 kg under direct seeding into the terminated cover crop. Sediment concentration from filtered, dried samples and interval discharge gave the integrated mass at the plot outlet. In Table 3 the first runs on bare soil averaged 311.1 L of surface runoff per 16 m² plot (SD 77.8). The subsequent wet runs averaged 404.1 L (SD 49.4). Surface runoff began around the fourth minute of the initial runs and the first minute of the wet runs in the reported median time courses. Mean sediment export from bare plots was 8.3 kg per run in each rainfall condition at the printed precision. Table 3 reports SDs of 3.5 kg in the initial runs and 2.7 kg in the subsequent wet runs, with medians of 8.1 and 7.9 kg.

## Findings

### F1: Field rainfall tests measure runoff and transported soil from managed arable plots

minor / open / confirmed; issue key: risuty-arable-soil-erosion.

On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew on conventionally ploughed, downslope-seeded plots or was sown directly into a terminated cover crop. Runoff and transported soil were sampled below 2 × 8 m bounded plots under 60 mm/h simulated rain. Table 1 records 60 maize runs across all management regimes and stages in 2017–2021. The separate bare-fallow trials used vegetation-cleared soil tilled downslope and rolled. A first rainfall at the initial moisture condition was followed after a 15-minute pause by another rainfall on the same plot. Results report 71 successful bare-soil measurements across both conditions during 2016–2021. Figure 5 gives conventional versus direct-seeded mean plot runoff of 251 versus 160 L, 214 versus 36 L, and 275 versus 129 L at successive maize growth stages (BBCH 00–30, 31–60 and 61–99). Each stage mean includes initially dry and subsequent wet runs. Across stages and runs, conventional maize plots exported a reported mean of 2.7 kg of soil per 16 m² plot-run, compared with 0.1 kg under direct seeding into the terminated cover crop. Sediment concentration from filtered, dried samples and interval discharge gave the integrated mass at the plot outlet. In Table 3 the first runs on bare soil averaged 311.1 L of surface runoff per 16 m² plot (SD 77.8). The subsequent wet runs averaged 404.1 L (SD 49.4). Surface runoff began around the fourth minute of the initial runs and the first minute of the wet runs in the reported median time courses. Mean sediment export from bare plots was 8.3 kg per run in each rainfall condition at the printed precision. Table 3 reports SDs of 3.5 kg in the initial runs and 2.7 kg in the subsequent wet runs, with medians of 8.1 and 7.9 kg.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Řisuty field comparison of conventional and direct-seeded maize and the separate sequential rainfall tests on bare arable soil.

- Verify proper arable-soil placement and preservation of both previous graphs and history.
- Match all management/stage runoff means, bare-soil means and dispersion, plot geometry and sampling design to the original report.
- Generate one owner and check the closed schema, graph, evidence and scoped curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/arable_soil.yaml; Native identity and source attestation | supports | A cultivated arable Cambisol provided maize treatment plots and prepared bare fallow in the same agricultural field. The data are an independent example of the native soil habitat. |
| E2 | https://doi.org/10.3390/land12020431; Methods §§2.1–2.2 and Table 1, maize plots and management | supports | On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew on conventionally ploughed, downslope-seeded plots or was sown directly into a terminated cover crop. Runoff and transported soil were sampled below 2 × 8 m bounded plots under 60 mm/h simulated rain. Table 1 records 60 maize runs across all management regimes and stages in 2017–2021. |
| E3 | https://doi.org/10.3390/land12020431; Methods §§2.1–2.2 and Results §3.1, bare-fallow rainfall sequence | supports | The separate bare-fallow trials used vegetation-cleared soil tilled downslope and rolled. A first rainfall at the initial moisture condition was followed after a 15-minute pause by another rainfall on the same plot. Results report 71 successful bare-soil measurements across both conditions during 2016–2021. |
| E4 | https://doi.org/10.3390/land12020431; Figure 5 p. 9, values printed above the bars by crop stage | supports | Figure 5 gives conventional versus direct-seeded mean plot runoff of 251 versus 160 L, 214 versus 36 L, and 275 versus 129 L at successive maize growth stages (BBCH 00–30, 31–60 and 61–99). Each stage mean includes initially dry and subsequent wet runs. |
| E5 | https://doi.org/10.3390/land12020431; Results §3.5 and Figure 7, transported sediment, Methods §§2.2–2.3 | supports | Across stages and runs, conventional maize plots exported a reported mean of 2.7 kg of soil per 16 m² plot-run, compared with 0.1 kg under direct seeding into the terminated cover crop. Sediment concentration from filtered, dried samples and interval discharge gave the integrated mass at the plot outlet. |
| E6 | https://doi.org/10.3390/land12020431; Table 3 and Figures 3–4, bare-soil runoff and response times | supports | In Table 3 the first runs on bare soil averaged 311.1 L of surface runoff per 16 m² plot (SD 77.8). The subsequent wet runs averaged 404.1 L (SD 49.4). Surface runoff began around the fourth minute of the initial runs and the first minute of the wet runs in the reported median time courses. |
| E7 | https://doi.org/10.3390/land12020431; Table 3 p. 6, dry/wet plot sediment masses, means and SD | supports | Mean sediment export from bare plots was 8.3 kg per run in each rainfall condition at the printed precision. Table 3 reports SDs of 3.5 kg in the initial runs and 2.7 kg in the subsequent wet runs, with medians of 8.1 and 7.9 kg. |

## Limits And Additional Notes

- The experiment took place at one farm. The 60 maize runs in Table 1 span four management regimes and three crop growth stages in five seasons. The article does not give a random allocation, an independent field-site count for each arm, a usable per-arm sample count, or pair-specific uncertainty for Figure 5.
- The intervention contrasts field management packages. Conventional plots were deeply ploughed and seeded downslope. Direct seeding placed maize into a terminated, mulched cover. The field observations cannot isolate root activity, tillage, surface cover or row orientation as the sole cause.
- On each footprint the initial condition came first and the wet condition followed a 15-minute break. Runs continued for 30 minutes after runoff began. The second run includes antecedent rain and disturbance of the same surface. Table 1 lists 92 bare runs scheduled, whereas 71 successful measurements are described for bare soil across both conditions. Counting them as 71 independent pairs is unsupported.
- Figure 5 prints six absolute runoff values. An unweighted average of the stage bars does not reproduce the 66% reduction in §3.4, so the published per-stage values are retained. Abstract and conclusion use inconsistent area-based soil-loss magnitudes; §3.5 and Figure 7 give runoff-transported kilograms per plot. Soil loss and runoff were inferred from repeated outlet samples, not annual catchment export, bedload moved within the plot or directly measured infiltration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T011205Z-risuty-arable-soil-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Runoff and soil loss under simulated rainfall on arable Cambisol at Řisuty
started_at: '2026-12-17T01:09:16.036824Z'
finished_at: '2026-12-17T01:12:05.757958Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the original rendered figures and tables, outcome units,
    crop stages, plot procedures and interval integration. A second curator independently
    inspected the design and physical endpoint summaries.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: On the same farm, direct seeding into a terminated cover crop reduced plot
  runoff at each maize growth stage and reduced sediment export compared with conventional
  maize. On prepared fallow, the second rainfall produced more runoff while mean sediment
  export was similar in both runs.
source:
  git_revision: 1c00f62eefa68d0184e723c2d3a81b30ca506b5d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: 4804cfd52e1319b6d5dc694617a3c5811f7e7b6a4a1e04d939729360343369dc
    role: target
  - path: reviews/structured/20261215T180645Z-broadbalk-arable-topsoil/review.yaml
    sha256: 54c4fb341565247c347062dee253e6ef82ecacd534e130d010e1ecec9ac57574
    role: context
targets:
- target_id: ENVO:00005742
  label: arable soil
  path: data/habitats/terrestrial/arable_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
scope:
  description: Soil and water exported from bounded cultivated plots during imposed
    field rainfall.
  selection: A cultivated arable Cambisol provided maize treatment plots and prepared
    bare fallow in the same agricultural field. The data are an independent example
    of the native soil habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005742
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/arable_soil.yaml
  locator: Native identity and source attestation
  summary: A cultivated arable Cambisol provided maize treatment plots and prepared
    bare fallow in the same agricultural field. The data are an independent example
    of the native soil habitat.
  snapshot_sha256: 4804cfd52e1319b6d5dc694617a3c5811f7e7b6a4a1e04d939729360343369dc
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Methods §§2.1–2.2 and Table 1, maize plots and management
  summary: On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew on
    conventionally ploughed, downslope-seeded plots or was sown directly into a terminated
    cover crop. Runoff and transported soil were sampled below 2 × 8 m bounded plots
    under 60 mm/h simulated rain. Table 1 records 60 maize runs across all management
    regimes and stages in 2017–2021.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Methods §§2.1–2.2 and Results §3.1, bare-fallow rainfall sequence
  summary: The separate bare-fallow trials used vegetation-cleared soil tilled downslope
    and rolled. A first rainfall at the initial moisture condition was followed after
    a 15-minute pause by another rainfall on the same plot. Results report 71 successful
    bare-soil measurements across both conditions during 2016–2021.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Figure 5 p. 9, values printed above the bars by crop stage
  summary: Figure 5 gives conventional versus direct-seeded mean plot runoff of 251
    versus 160 L, 214 versus 36 L, and 275 versus 129 L at successive maize growth
    stages (BBCH 00–30, 31–60 and 61–99). Each stage mean includes initially dry and
    subsequent wet runs.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Results §3.5 and Figure 7, transported sediment, Methods §§2.2–2.3
  summary: Across stages and runs, conventional maize plots exported a reported mean
    of 2.7 kg of soil per 16 m² plot-run, compared with 0.1 kg under direct seeding
    into the terminated cover crop. Sediment concentration from filtered, dried samples
    and interval discharge gave the integrated mass at the plot outlet.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Table 3 and Figures 3–4, bare-soil runoff and response times
  summary: In Table 3 the first runs on bare soil averaged 311.1 L of surface runoff
    per 16 m² plot (SD 77.8). The subsequent wet runs averaged 404.1 L (SD 49.4).
    Surface runoff began around the fourth minute of the initial runs and the first
    minute of the wet runs in the reported median time courses.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.3390/land12020431
  locator: Table 3 p. 6, dry/wet plot sediment masses, means and SD
  summary: Mean sediment export from bare plots was 8.3 kg per run in each rainfall
    condition at the printed precision. Table 3 reports SDs of 3.5 kg in the initial
    runs and 2.7 kg in the subsequent wet runs, with medians of 8.1 and 7.9 kg.
  snapshot_sha256: eb494dc5c944d82a5d609323ad82d2002f3a1102738de81eefeee4a37a69e552
  accessed_at: '2026-12-17T01:12:05.757958Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/arable_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/risuty-arable-soil-erosion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/risuty-arable-soil-erosion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/risuty-arable-soil-erosion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005742
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Runoff and sediment export under arable management and successive simulated
    rain
  outcome: supported
  summary: On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew on
    conventionally ploughed, downslope-seeded plots or was sown directly into a terminated
    cover crop. Runoff and transported soil were sampled below 2 × 8 m bounded plots
    under 60 mm/h simulated rain. Table 1 records 60 maize runs across all management
    regimes and stages in 2017–2021. The separate bare-fallow trials used vegetation-cleared
    soil tilled downslope and rolled. A first rainfall at the initial moisture condition
    was followed after a 15-minute pause by another rainfall on the same plot. Results
    report 71 successful bare-soil measurements across both conditions during 2016–2021.
    Figure 5 gives conventional versus direct-seeded mean plot runoff of 251 versus
    160 L, 214 versus 36 L, and 275 versus 129 L at successive maize growth stages
    (BBCH 00–30, 31–60 and 61–99). Each stage mean includes initially dry and subsequent
    wet runs. Across stages and runs, conventional maize plots exported a reported
    mean of 2.7 kg of soil per 16 m² plot-run, compared with 0.1 kg under direct seeding
    into the terminated cover crop. Sediment concentration from filtered, dried samples
    and interval discharge gave the integrated mass at the plot outlet. In Table 3
    the first runs on bare soil averaged 311.1 L of surface runoff per 16 m² plot
    (SD 77.8). The subsequent wet runs averaged 404.1 L (SD 49.4). Surface runoff
    began around the fourth minute of the initial runs and the first minute of the
    wet runs in the reported median time courses. Mean sediment export from bare plots
    was 8.3 kg per run in each rainfall condition at the printed precision. Table
    3 reports SDs of 3.5 kg in the initial runs and 2.7 kg in the subsequent wet runs,
    with medians of 8.1 and 7.9 kg.
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
findings:
- finding_id: F1
  issue_key: risuty-arable-soil-erosion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field rainfall tests measure runoff and transported soil from managed arable
    plots
  description: On a 9% slope of the AGRA Řisuty farm in central Czechia, maize grew
    on conventionally ploughed, downslope-seeded plots or was sown directly into a
    terminated cover crop. Runoff and transported soil were sampled below 2 × 8 m
    bounded plots under 60 mm/h simulated rain. Table 1 records 60 maize runs across
    all management regimes and stages in 2017–2021. The separate bare-fallow trials
    used vegetation-cleared soil tilled downslope and rolled. A first rainfall at
    the initial moisture condition was followed after a 15-minute pause by another
    rainfall on the same plot. Results report 71 successful bare-soil measurements
    across both conditions during 2016–2021. Figure 5 gives conventional versus direct-seeded
    mean plot runoff of 251 versus 160 L, 214 versus 36 L, and 275 versus 129 L at
    successive maize growth stages (BBCH 00–30, 31–60 and 61–99). Each stage mean
    includes initially dry and subsequent wet runs. Across stages and runs, conventional
    maize plots exported a reported mean of 2.7 kg of soil per 16 m² plot-run, compared
    with 0.1 kg under direct seeding into the terminated cover crop. Sediment concentration
    from filtered, dried samples and interval discharge gave the integrated mass at
    the plot outlet. In Table 3 the first runs on bare soil averaged 311.1 L of surface
    runoff per 16 m² plot (SD 77.8). The subsequent wet runs averaged 404.1 L (SD
    49.4). Surface runoff began around the fourth minute of the initial runs and the
    first minute of the wet runs in the reported median time courses. Mean sediment
    export from bare plots was 8.3 kg per run in each rainfall condition at the printed
    precision. Table 3 reports SDs of 3.5 kg in the initial runs and 2.7 kg in the
    subsequent wet runs, with medians of 8.1 and 7.9 kg.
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
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Řisuty field comparison of conventional and direct-seeded maize
    and the separate sequential rainfall tests on bare arable soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify proper arable-soil placement and preservation of both previous graphs and
    history.
  - Match all management/stage runoff means, bare-soil means and dispersion, plot
    geometry and sampling design to the original report.
  - Generate one owner and check the closed schema, graph, evidence and scoped curation
    history.
  target_ids:
  - ENVO:00005742
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Authoritative study graph
limitations:
- The experiment took place at one farm. The 60 maize runs in Table 1 span four management
  regimes and three crop growth stages in five seasons. The article does not give
  a random allocation, an independent field-site count for each arm, a usable per-arm
  sample count, or pair-specific uncertainty for Figure 5.
- The intervention contrasts field management packages. Conventional plots were deeply
  ploughed and seeded downslope. Direct seeding placed maize into a terminated, mulched
  cover. The field observations cannot isolate root activity, tillage, surface cover
  or row orientation as the sole cause.
- On each footprint the initial condition came first and the wet condition followed
  a 15-minute break. Runs continued for 30 minutes after runoff began. The second
  run includes antecedent rain and disturbance of the same surface. Table 1 lists
  92 bare runs scheduled, whereas 71 successful measurements are described for bare
  soil across both conditions. Counting them as 71 independent pairs is unsupported.
- Figure 5 prints six absolute runoff values. An unweighted average of the stage bars
  does not reproduce the 66% reduction in §3.4, so the published per-stage values
  are retained. Abstract and conclusion use inconsistent area-based soil-loss magnitudes;
  §3.5 and Figure 7 give runoff-transported kilograms per plot. Soil loss and runoff
  were inferred from repeated outlet samples, not annual catchment export, bedload
  moved within the plot or directly measured infiltration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T180645Z-broadbalk-arable-topsoil
  relationship: The Broadbalk and acetylene graphs measure different soil responses.
    This field experiment addresses physical export of water and eroded soil during
    imposed rain.
```
