# Review microbial and mineral nitrogen responses in watered reserve meadow soil

- Review: 20261217T132752Z-gahai-reserve-meadow-soil-rainfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T13:25:47.230504Z
- Finished UTC: 2026-12-17T13:27:52.491441Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Gahai, plots receiving 25 mm of supplemental rain each week had a higher microbial biomass nitrogen assay index and a smaller mineral nitrogen stock than ambient plots. On 30 June the covered cores showed a net gain of mineral nitrogen in ambient plots and a net loss in the weekly plots.

## Scope And Provenance

Compare ambient and weekly supplemented reserve meadow soil while preserving the combined changes in water amount and timing.

Selection: GOLD node 5617 places meadow soil within a nature reserve. Xu and colleagues describe the study field as wet meadow with meadow soil in Gahai-Zecha National Nature Reserve on the Qinghai-Tibetan Plateau. The upper 20 cm at the study field was sandy loam.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5777647848fdfb1b42342f8cac4e292815e58b3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c2022a596f | data/habitats/terrestrial/meadow__e0d5e5ec.yaml | generated | nature reserve meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.c2022a596f | The native validation passed. |

## Scientific And Domain Assessments

### Rainfall supplementation, microbial biomass nitrogen and mineral nitrogen in Gahai reserve meadow soil

evidence: supported. Targets: habitatmech:GOLD.c2022a596f.

In 2019 the investigators established fifteen 2 × 2 m plots in one reserve meadow, three per watering regime, with 2 m between plots. The ambient controls received natural rainfall. From 27 May to early October the weekly treatment received 19 additional 25 mm events, totalling 475 mm. The other schedules added 225, 150 and 100 mm every two, three and four weeks, respectively. The selected comparison combines total added water and event frequency. Treatment randomization was unspecified. Table 1 reports the microbial biomass nitrogen assay index as 0.08 ± 0.00 under ambient rain and 0.10 ± 0.00 with weekly supplementation, in the published unit abs·g⁻¹. The values are means and standard errors rounded to two decimals. The B and A groups differ at P &lt; 0.05. The paper describes a fumigation-extraction estimate but gives no mass conversion for this table unit. The other schedules do not follow a monotonic trend. Figure 3 gives an estimated mineral nitrogen stock of approximately 12.7 g N m⁻² under ambient rain and 8.5 g N m⁻² under weekly watering. The figure shows the combined mineral stock and its ammonium-N and nitrate-N components. The mineral nitrogen bars carry distinct letters A and D and plot means with SD across three plots. The figure gives one soil stock per treatment. In both bottom panels of Figure 4 on 30 June, the 15-day net mineralization rate was positive in ambient plots and negative in weekly watered plots. This is the change in summed extractable ammonium-N and nitrate-N during field incubation, with roots and direct rainfall excluded from the covered cores. The article labels the panels 0–10 and 10–20 cm but the caption describes averaging across depths. The panel axes and Methods also disagree between g and mg N kg⁻¹ d⁻¹. Both panels support the direction of the difference. Table 3 gives F = 6.713, P &lt; 0.01 for the overall treatment-by-depth term. The covered-core result describes net change in the extractable mineral nitrogen pool over the measurement interval. Microbial assimilation, gross mineralization and nitrogen fixation were not independently quantified. Three plots per arm were followed at a single meadow. The figure and unit discrepancies limit interpretation of absolute rates at each depth.

## Findings

### F1: Nature reserve meadow soil lacks the Gahai rainfall comparison for microbial biomass nitrogen and mineral nitrogen

minor / open / confirmed; issue key: gahai-reserve-meadow-soil-rainfall.

At Gahai, plots receiving 25 mm of supplemental rain each week had a higher microbial biomass nitrogen assay index and a smaller mineral nitrogen stock than ambient plots. On 30 June the covered cores showed a net gain of mineral nitrogen in ambient plots and a net loss in the weekly plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the soil microbial biomass nitrogen index, areal mineral nitrogen stock and sign of late-June net mineralization after weekly rain supplementation.

- Preserve the earlier low-nitrogen and mowing studies and their history.
- Retain the reported Table 1 units, number of field plots and shared changes in amount and frequency.
- Use the net mineralization sign supported by both June panels and retain their unit and depth limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.c2022a596f; Frozen GOLD meadow soil of a nature reserve and native owner. | supports | GOLD node 5617 places meadow soil within a nature reserve. Xu and colleagues describe the study field as wet meadow with meadow soil in Gahai-Zecha National Nature Reserve on the Qinghai-Tibetan Plateau. The upper 20 cm at the study field was sandy loam. |
| E2 | https://doi.org/10.1038/s41598-023-39267-3; Original study area, field experiment and soil core Methods. | supports | In 2019 the investigators established fifteen 2 × 2 m plots in one reserve meadow, three per watering regime, with 2 m between plots. The ambient controls received natural rainfall. From 27 May to early October the weekly treatment received 19 additional 25 mm events, totalling 475 mm. The other schedules added 225, 150 and 100 mm every two, three and four weeks, respectively. The selected comparison combines total added water and event frequency. Treatment randomization was unspecified. |
| E3 | https://doi.org/10.1038/s41598-023-39267-3; Original Table 1, Figures 3–4 and Table 3. | supports | Table 1 reports the microbial biomass nitrogen assay index as 0.08 ± 0.00 under ambient rain and 0.10 ± 0.00 with weekly supplementation, in the published unit abs·g⁻¹. The values are means and standard errors rounded to two decimals. The B and A groups differ at P &lt; 0.05. The paper describes a fumigation-extraction estimate but gives no mass conversion for this table unit. The other schedules do not follow a monotonic trend. Figure 3 gives an estimated mineral nitrogen stock of approximately 12.7 g N m⁻² under ambient rain and 8.5 g N m⁻² under weekly watering. The figure shows the combined mineral stock and its ammonium-N and nitrate-N components. The mineral nitrogen bars carry distinct letters A and D and plot means with SD across three plots. The figure gives one soil stock per treatment. In both bottom panels of Figure 4 on 30 June, the 15-day net mineralization rate was positive in ambient plots and negative in weekly watered plots. This is the change in summed extractable ammonium-N and nitrate-N during field incubation, with roots and direct rainfall excluded from the covered cores. The article labels the panels 0–10 and 10–20 cm but the caption describes averaging across depths. The panel axes and Methods also disagree between g and mg N kg⁻¹ d⁻¹. Both panels support the direction of the difference. Table 3 gives F = 6.713, P &lt; 0.01 for the overall treatment-by-depth term. |
| E4 | 20261216T111830Z-drentsche-meadow-measurement-types; Drentsche Aa graph measurement-type correction. | supports | Prior studies concern low nitrogen additions in reserve meadow soil and mowing at Drentsche Aa. Their graphs and the later measurement-type correction remain part of the record. |

## Limits And Additional Notes

- The covered-core result describes net change in the extractable mineral nitrogen pool over the measurement interval. Microbial assimilation, gross mineralization and nitrogen fixation were not independently quantified. Three plots per arm were followed at a single meadow. The figure and unit discrepancies limit interpretation of absolute rates at each depth.
- In 2019 the investigators established fifteen 2 × 2 m plots in one reserve meadow, three per watering regime, with 2 m between plots. The ambient controls received natural rainfall. From 27 May to early October the weekly treatment received 19 additional 25 mm events, totalling 475 mm. The other schedules added 225, 150 and 100 mm every two, three and four weeks, respectively. The selected comparison combines total added water and event frequency. Treatment randomization was unspecified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T132752Z-gahai-reserve-meadow-soil-rainfall
kind: record
repository: CultureBotAI/HabitatMech
title: Review microbial and mineral nitrogen responses in watered reserve meadow soil
started_at: '2026-12-17T13:25:47.230504Z'
finished_at: '2026-12-17T13:27:52.491441Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the field methods, Table 1, Figures 3–4 and Table 3.
    An independent reader checked the three matched outcomes, replication and conflicting
    units and depth statements.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Gahai, plots receiving 25 mm of supplemental rain each week had a higher
  microbial biomass nitrogen assay index and a smaller mineral nitrogen stock than
  ambient plots. On 30 June the covered cores showed a net gain of mineral nitrogen
  in ambient plots and a net loss in the weekly plots.
source:
  git_revision: c5777647848fdfb1b42342f8cac4e292815e58b3
  state: git_commit
  inputs:
  - path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    sha256: 87283b1ee4b4dfda4e988ab5d0065e7c3b0c2235044ec500ecc9c06881578a5b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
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
  - path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
    sha256: 9c55f7195850b14cfdcdcc465d7f0837ca7a5982884452d5573f1a6fea6c8c59
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T111830Z-drentsche-meadow-measurement-types/review.yaml
    sha256: 3c69a5e69a1255e19989f4cc081b73e6cde42c7a4bd50af315a9138165bb8ac5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.c2022a596f
  label: nature reserve meadow soil
  path: data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
scope:
  description: Compare ambient and weekly supplemented reserve meadow soil while preserving
    the combined changes in water amount and timing.
  selection: GOLD node 5617 places meadow soil within a nature reserve. Xu and colleagues
    describe the study field as wet meadow with meadow soil in Gahai-Zecha National
    Nature Reserve on the Qinghai-Tibetan Plateau. The upper 20 cm at the study field
    was sandy loam.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c2022a596f
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.c2022a596f
  locator: Frozen GOLD meadow soil of a nature reserve and native owner.
  summary: GOLD node 5617 places meadow soil within a nature reserve. Xu and colleagues
    describe the study field as wet meadow with meadow soil in Gahai-Zecha National
    Nature Reserve on the Qinghai-Tibetan Plateau. The upper 20 cm at the study field
    was sandy loam.
  snapshot_sha256: 9c55f7195850b14cfdcdcc465d7f0837ca7a5982884452d5573f1a6fea6c8c59
  accessed_at: '2026-12-17T13:27:52.491441Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-023-39267-3
  locator: Original study area, field experiment and soil core Methods.
  summary: In 2019 the investigators established fifteen 2 × 2 m plots in one reserve
    meadow, three per watering regime, with 2 m between plots. The ambient controls
    received natural rainfall. From 27 May to early October the weekly treatment received
    19 additional 25 mm events, totalling 475 mm. The other schedules added 225, 150
    and 100 mm every two, three and four weeks, respectively. The selected comparison
    combines total added water and event frequency. Treatment randomization was unspecified.
  snapshot_sha256: 58da4334522486fa6fa8568c1beb39aa8583242995d3ef7fc1a1ecaccef22eea
  accessed_at: '2026-12-17T13:27:52.491441Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-023-39267-3
  locator: Original Table 1, Figures 3–4 and Table 3.
  summary: Table 1 reports the microbial biomass nitrogen assay index as 0.08 ± 0.00
    under ambient rain and 0.10 ± 0.00 with weekly supplementation, in the published
    unit abs·g⁻¹. The values are means and standard errors rounded to two decimals.
    The B and A groups differ at P < 0.05. The paper describes a fumigation-extraction
    estimate but gives no mass conversion for this table unit. The other schedules
    do not follow a monotonic trend. Figure 3 gives an estimated mineral nitrogen
    stock of approximately 12.7 g N m⁻² under ambient rain and 8.5 g N m⁻² under weekly
    watering. The figure shows the combined mineral stock and its ammonium-N and nitrate-N
    components. The mineral nitrogen bars carry distinct letters A and D and plot
    means with SD across three plots. The figure gives one soil stock per treatment.
    In both bottom panels of Figure 4 on 30 June, the 15-day net mineralization rate
    was positive in ambient plots and negative in weekly watered plots. This is the
    change in summed extractable ammonium-N and nitrate-N during field incubation,
    with roots and direct rainfall excluded from the covered cores. The article labels
    the panels 0–10 and 10–20 cm but the caption describes averaging across depths.
    The panel axes and Methods also disagree between g and mg N kg⁻¹ d⁻¹. Both panels
    support the direction of the difference. Table 3 gives F = 6.713, P < 0.01 for
    the overall treatment-by-depth term.
  snapshot_sha256: 32469ce707ffb903d2ebf48c377af9924345e189bddfd4eb4743a133e0e6867a
  accessed_at: '2026-12-17T13:27:52.491441Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T111830Z-drentsche-meadow-measurement-types
  locator: Drentsche Aa graph measurement-type correction.
  summary: Prior studies concern low nitrogen additions in reserve meadow soil and
    mowing at Drentsche Aa. Their graphs and the later measurement-type correction
    remain part of the record.
  snapshot_sha256: 3c69a5e69a1255e19989f4cc081b73e6cde42c7a4bd50af315a9138165bb8ac5
  accessed_at: '2026-12-17T13:27:52.491441Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow__e0d5e5ec.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/gahai-reserve-meadow-soil-rainfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/gahai-reserve-meadow-soil-rainfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/gahai-reserve-meadow-soil-rainfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c2022a596f
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rainfall supplementation, microbial biomass nitrogen and mineral nitrogen
    in Gahai reserve meadow soil
  outcome: supported
  summary: In 2019 the investigators established fifteen 2 × 2 m plots in one reserve
    meadow, three per watering regime, with 2 m between plots. The ambient controls
    received natural rainfall. From 27 May to early October the weekly treatment received
    19 additional 25 mm events, totalling 475 mm. The other schedules added 225, 150
    and 100 mm every two, three and four weeks, respectively. The selected comparison
    combines total added water and event frequency. Treatment randomization was unspecified.
    Table 1 reports the microbial biomass nitrogen assay index as 0.08 ± 0.00 under
    ambient rain and 0.10 ± 0.00 with weekly supplementation, in the published unit
    abs·g⁻¹. The values are means and standard errors rounded to two decimals. The
    B and A groups differ at P < 0.05. The paper describes a fumigation-extraction
    estimate but gives no mass conversion for this table unit. The other schedules
    do not follow a monotonic trend. Figure 3 gives an estimated mineral nitrogen
    stock of approximately 12.7 g N m⁻² under ambient rain and 8.5 g N m⁻² under weekly
    watering. The figure shows the combined mineral stock and its ammonium-N and nitrate-N
    components. The mineral nitrogen bars carry distinct letters A and D and plot
    means with SD across three plots. The figure gives one soil stock per treatment.
    In both bottom panels of Figure 4 on 30 June, the 15-day net mineralization rate
    was positive in ambient plots and negative in weekly watered plots. This is the
    change in summed extractable ammonium-N and nitrate-N during field incubation,
    with roots and direct rainfall excluded from the covered cores. The article labels
    the panels 0–10 and 10–20 cm but the caption describes averaging across depths.
    The panel axes and Methods also disagree between g and mg N kg⁻¹ d⁻¹. Both panels
    support the direction of the difference. Table 3 gives F = 6.713, P < 0.01 for
    the overall treatment-by-depth term. The covered-core result describes net change
    in the extractable mineral nitrogen pool over the measurement interval. Microbial
    assimilation, gross mineralization and nitrogen fixation were not independently
    quantified. Three plots per arm were followed at a single meadow. The figure and
    unit discrepancies limit interpretation of absolute rates at each depth.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: gahai-reserve-meadow-soil-rainfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Nature reserve meadow soil lacks the Gahai rainfall comparison for microbial
    biomass nitrogen and mineral nitrogen
  description: At Gahai, plots receiving 25 mm of supplemental rain each week had
    a higher microbial biomass nitrogen assay index and a smaller mineral nitrogen
    stock than ambient plots. On 30 June the covered cores showed a net gain of mineral
    nitrogen in ambient plots and a net loss in the weekly plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the soil microbial biomass nitrogen index, areal mineral nitrogen
    stock and sign of late-June net mineralization after weekly rain supplementation.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier low-nitrogen and mowing studies and their history.
  - Retain the reported Table 1 units, number of field plots and shared changes in
    amount and frequency.
  - Use the net mineralization sign supported by both June panels and retain their
    unit and depth limitations.
  target_ids:
  - habitatmech:GOLD.c2022a596f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow__e0d5e5ec.yaml
    role: Authoritative study graph
limitations:
- The covered-core result describes net change in the extractable mineral nitrogen
  pool over the measurement interval. Microbial assimilation, gross mineralization
  and nitrogen fixation were not independently quantified. Three plots per arm were
  followed at a single meadow. The figure and unit discrepancies limit interpretation
  of absolute rates at each depth.
- In 2019 the investigators established fifteen 2 × 2 m plots in one reserve meadow,
  three per watering regime, with 2 m between plots. The ambient controls received
  natural rainfall. From 27 May to early October the weekly treatment received 19
  additional 25 mm events, totalling 475 mm. The other schedules added 225, 150 and
  100 mm every two, three and four weeks, respectively. The selected comparison combines
  total added water and event frequency. Treatment randomization was unspecified.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T111830Z-drentsche-meadow-measurement-types
  relationship: Prior studies concern low nitrogen additions in reserve meadow soil
    and mowing at Drentsche Aa. Their graphs and the later measurement-type correction
    remain part of the record.
```
