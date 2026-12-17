# Review the reciprocal field transplant of Bronx urban forest soil

- Review: 20261217T164434Z-new-york-urban-forest-soil-transplants
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T16:41:36.710775Z
- Finished UTC: 2026-12-17T16:44:34.116285Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Intact urban-origin forest soil accumulated more nitrate than rural-origin soil in both receiving environments over eight months. Comparisons between receiving environments within soil origin were nonsignificant.

## Scope And Provenance

Assess net mineralization and nitrification in transplanted urban forest soil.

Selection: The native Urban forest GOLD path places the soil in a wooded metropolitan stand. The 1990 experiment sampled urban oak forest soil in three Bronx parks. The rural Connecticut soils provided the independent region of origin and incubation context.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 470c3561aacfa35f04e5f0020cd0371a293b0d8f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.47755865da | data/habitats/terrestrial/urban_forest.yaml | generated | urban forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.47755865da | The native validation passed. |

## Scientific And Domain Assessments

### Nitrogen mineralization in urban forest soil cores transplanted between the Bronx and Connecticut

evidence: supported. Targets: habitatmech:GOLD.47755865da.

Four 20 × 20 m oak-forest plots in the Bronx comprised two plots at the New York Botanical Garden Forest and one each at Van Cortlandt and Pelham Bay parks. Four rural plots spanned two Connecticut state forests. The comparison used eight plots within this single urban–rural transect. Four further suburban plots supplied native cores only. In April–December 1990 the investigators compared soil from the top 5 cm in its native and reciprocal forest environment. Each of the eight plots contained four randomly selected quadrats. Figure 3 specifies 32 field-incubated cores per receiving land-use type per sampling period. Four successive intervals lasted 50–60 days each. Matched initial samples supplied extractable nitrate and ammonium baselines. In the spring interval, urban-origin and rural-origin soil accumulated 228 ± 78 and 26 ± 4 µg nitrate-N g⁻¹ organic matter in the Bronx plots. In the Connecticut plots the corresponding means were 195 ± 42 and 43 ± 10. Total net inorganic N in the same order was 368 ± 76 and 172 ± 35 in the Bronx, and 348 ± 26 and 215 ± 25 in Connecticut, in µg N g⁻¹ organic matter. Table 5 gives means ± SE across the four plots per land-use type. The four quadrats per plot are subsamples. Over the four field-incubation intervals, net nitrate accumulation in urban-origin soil was 6.3 times that in rural-origin soil in the Bronx plots (least-squares means P = 0.003) and 5.4 times that in rural receiving plots (P = 0.002). Table 4 reports source-by-receiving-environment interaction P = 0.0009 for cumulative net nitrification. Changing receiving environment within either soil origin gave no significant nitrate difference. Across the eight months, urban-origin cores accumulated 83% more total inorganic N than rural-origin cores at the urban sites (P = 0.043 in the detailed Results). They accumulated 87% more at the rural sites (P = 0.08). Table 4 gives interaction P = 0.009. The comparisons between receiving environments within each soil origin were nonsignificant. The combined endpoint is the change in extracted ammonium-N plus nitrate-N. The Figure 3 caption misprints the pairwise significance inequality and its axis gives a different mass denominator from seasonal Table 5. The cumulative comparisons use the Results ratios and explicit probabilities. The abstract lists the probabilities for the two total-N comparisons in a different order. Organic-matter quality, prior deposition, earthworms and urban temperatures could contribute to site history. The study did not independently assign those factors or directly measure gross microbial turnover.

## Findings

### F1: Urban forest soil needs the source-matched Bronx reciprocal transplant evidence

minor / open / confirmed; issue key: new-york-urban-forest-soil-transplants.

Intact urban-origin forest soil accumulated more nitrate than rural-origin soil in both receiving environments over eight months. Comparisons between receiving environments within soil origin were nonsignificant.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field transplant and its origin-specific nitrogen transformations.

- Preserve all three earlier studies and their history.
- Distinguish source and receiving environment, four plot means, quadrat subsamples and repeated intervals.
- Use seasonal units from Table 5 and the treatment-specific Results tests, retaining discrepancies and nulls.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.47755865da; Native urban forest soil identity and GOLD source. | supports | The native Urban forest GOLD path places the soil in a wooded metropolitan stand. The 1990 experiment sampled urban oak forest soil in three Bronx parks. The rural Connecticut soils provided the independent region of origin and incubation context. |
| E2 | https://doi.org/10.1023/A:1024040219752; Methods pp. 161–166 and Figures 1–2. | supports | Four 20 × 20 m oak-forest plots in the Bronx comprised two plots at the New York Botanical Garden Forest and one each at Van Cortlandt and Pelham Bay parks. Four rural plots spanned two Connecticut state forests. The comparison used eight plots within this single urban–rural transect. Four further suburban plots supplied native cores only. In April–December 1990 the investigators compared soil from the top 5 cm in its native and reciprocal forest environment. Each of the eight plots contained four randomly selected quadrats. Figure 3 specifies 32 field-incubated cores per receiving land-use type per sampling period. Four successive intervals lasted 50–60 days each. Matched initial samples supplied extractable nitrate and ammonium baselines. |
| E3 | https://doi.org/10.1023/A:1024040219752; Figure 3, Tables 4–5 and Results pp. 168–170. | supports | In the spring interval, urban-origin and rural-origin soil accumulated 228 ± 78 and 26 ± 4 µg nitrate-N g⁻¹ organic matter in the Bronx plots. In the Connecticut plots the corresponding means were 195 ± 42 and 43 ± 10. Total net inorganic N in the same order was 368 ± 76 and 172 ± 35 in the Bronx, and 348 ± 26 and 215 ± 25 in Connecticut, in µg N g⁻¹ organic matter. Table 5 gives means ± SE across the four plots per land-use type. The four quadrats per plot are subsamples. Over the four field-incubation intervals, net nitrate accumulation in urban-origin soil was 6.3 times that in rural-origin soil in the Bronx plots (least-squares means P = 0.003) and 5.4 times that in rural receiving plots (P = 0.002). Table 4 reports source-by-receiving-environment interaction P = 0.0009 for cumulative net nitrification. Changing receiving environment within either soil origin gave no significant nitrate difference. Across the eight months, urban-origin cores accumulated 83% more total inorganic N than rural-origin cores at the urban sites (P = 0.043 in the detailed Results). They accumulated 87% more at the rural sites (P = 0.08). Table 4 gives interaction P = 0.009. The comparisons between receiving environments within each soil origin were nonsignificant. The combined endpoint is the change in extracted ammonium-N plus nitrate-N. The Figure 3 caption misprints the pairwise significance inequality and its axis gives a different mass denominator from seasonal Table 5. The cumulative comparisons use the Results ratios and explicit probabilities. The abstract lists the probabilities for the two total-N comparisons in a different order. Organic-matter quality, prior deposition, earthworms and urban temperatures could contribute to site history. The study did not independently assign those factors or directly measure gross microbial turnover. |
| E4 | 20261216T174302Z-tocil-urban-forest-trampling; Tocil experimental foot traffic and prior urban forest soil sources. | supports | Three earlier studies tracked added labeled N in Baltimore, an amendment response and soil resistance after foot traffic at Tocil. This independent reciprocal field transplant measured net changes in ammonium and nitrate. The prior source-citation correction remains resolved; the Tocil study keeps its own review and history. |

## Limits And Additional Notes

- The Figure 3 caption misprints the pairwise significance inequality and its axis gives a different mass denominator from seasonal Table 5. The cumulative comparisons use the Results ratios and explicit probabilities. The abstract lists the probabilities for the two total-N comparisons in a different order. Organic-matter quality, prior deposition, earthworms and urban temperatures could contribute to site history. The study did not independently assign those factors or directly measure gross microbial turnover.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T164434Z-new-york-urban-forest-soil-transplants
kind: record
repository: CultureBotAI/HabitatMech
title: Review the reciprocal field transplant of Bronx urban forest soil
started_at: '2026-12-17T16:41:36.710775Z'
finished_at: '2026-12-17T16:44:34.116285Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read both original copies, the original experimental design,
    Figure 3, Tables 4–5 and the treatment-specific tests in the Results. I checked
    the site and date denominators and the discrepancy in the abstract. A second reader
    independently verified the seasonal means, source-specific cumulative nitrate
    comparisons, replication and within-source nulls.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Intact urban-origin forest soil accumulated more nitrate than rural-origin
  soil in both receiving environments over eight months. Comparisons between receiving
  environments within soil origin were nonsignificant.
source:
  git_revision: 470c3561aacfa35f04e5f0020cd0371a293b0d8f
  state: git_commit
  inputs:
  - path: curation/causal_graphs/urban_forest.yaml
    sha256: 551a82c5f7fa23610c87627558d7ef729716d646ee270e6bc74908939e66263d
    role: context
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
  - path: data/habitats/terrestrial/urban_forest.yaml
    sha256: a4804e55e500a007f0ae8bb9273603e26c57ccfd3b84f1586b973dee6fddf49b
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T174302Z-tocil-urban-forest-trampling/review.yaml
    sha256: b9f6392cd74695a78990041c0b338ad288c9456b6e04da8ea29a77e21f7b3e5c
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.47755865da
  label: urban forest soil
  path: data/habitats/terrestrial/urban_forest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
scope:
  description: Assess net mineralization and nitrification in transplanted urban forest
    soil.
  selection: The native Urban forest GOLD path places the soil in a wooded metropolitan
    stand. The 1990 experiment sampled urban oak forest soil in three Bronx parks.
    The rural Connecticut soils provided the independent region of origin and incubation
    context.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.47755865da
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.47755865da
  locator: Native urban forest soil identity and GOLD source.
  summary: The native Urban forest GOLD path places the soil in a wooded metropolitan
    stand. The 1990 experiment sampled urban oak forest soil in three Bronx parks.
    The rural Connecticut soils provided the independent region of origin and incubation
    context.
  snapshot_sha256: a4804e55e500a007f0ae8bb9273603e26c57ccfd3b84f1586b973dee6fddf49b
  accessed_at: '2026-12-17T16:44:34.116285Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1023/A:1024040219752
  locator: Methods pp. 161–166 and Figures 1–2.
  summary: Four 20 × 20 m oak-forest plots in the Bronx comprised two plots at the
    New York Botanical Garden Forest and one each at Van Cortlandt and Pelham Bay
    parks. Four rural plots spanned two Connecticut state forests. The comparison
    used eight plots within this single urban–rural transect. Four further suburban
    plots supplied native cores only. In April–December 1990 the investigators compared
    soil from the top 5 cm in its native and reciprocal forest environment. Each of
    the eight plots contained four randomly selected quadrats. Figure 3 specifies
    32 field-incubated cores per receiving land-use type per sampling period. Four
    successive intervals lasted 50–60 days each. Matched initial samples supplied
    extractable nitrate and ammonium baselines.
  snapshot_sha256: 2de4368f70098f5b6cafd95e9a93ed4e113fd4d933ef75ae00a3872fff367d23
  accessed_at: '2026-12-17T16:44:34.116285Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1023/A:1024040219752
  locator: Figure 3, Tables 4–5 and Results pp. 168–170.
  summary: In the spring interval, urban-origin and rural-origin soil accumulated
    228 ± 78 and 26 ± 4 µg nitrate-N g⁻¹ organic matter in the Bronx plots. In the
    Connecticut plots the corresponding means were 195 ± 42 and 43 ± 10. Total net
    inorganic N in the same order was 368 ± 76 and 172 ± 35 in the Bronx, and 348
    ± 26 and 215 ± 25 in Connecticut, in µg N g⁻¹ organic matter. Table 5 gives means
    ± SE across the four plots per land-use type. The four quadrats per plot are subsamples.
    Over the four field-incubation intervals, net nitrate accumulation in urban-origin
    soil was 6.3 times that in rural-origin soil in the Bronx plots (least-squares
    means P = 0.003) and 5.4 times that in rural receiving plots (P = 0.002). Table
    4 reports source-by-receiving-environment interaction P = 0.0009 for cumulative
    net nitrification. Changing receiving environment within either soil origin gave
    no significant nitrate difference. Across the eight months, urban-origin cores
    accumulated 83% more total inorganic N than rural-origin cores at the urban sites
    (P = 0.043 in the detailed Results). They accumulated 87% more at the rural sites
    (P = 0.08). Table 4 gives interaction P = 0.009. The comparisons between receiving
    environments within each soil origin were nonsignificant. The combined endpoint
    is the change in extracted ammonium-N plus nitrate-N. The Figure 3 caption misprints
    the pairwise significance inequality and its axis gives a different mass denominator
    from seasonal Table 5. The cumulative comparisons use the Results ratios and explicit
    probabilities. The abstract lists the probabilities for the two total-N comparisons
    in a different order. Organic-matter quality, prior deposition, earthworms and
    urban temperatures could contribute to site history. The study did not independently
    assign those factors or directly measure gross microbial turnover.
  snapshot_sha256: 62d4fdd38267ee284a1f4c3548adb19f364f9cb234c4cd22a698e37056939c9c
  accessed_at: '2026-12-17T16:44:34.116285Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T174302Z-tocil-urban-forest-trampling
  locator: Tocil experimental foot traffic and prior urban forest soil sources.
  summary: Three earlier studies tracked added labeled N in Baltimore, an amendment
    response and soil resistance after foot traffic at Tocil. This independent reciprocal
    field transplant measured net changes in ammonium and nitrate. The prior source-citation
    correction remains resolved; the Tocil study keeps its own review and history.
  snapshot_sha256: b9f6392cd74695a78990041c0b338ad288c9456b6e04da8ea29a77e21f7b3e5c
  accessed_at: '2026-12-17T16:44:34.116285Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/urban_forest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/new-york-urban-forest-soil-transplants/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/new-york-urban-forest-soil-transplants/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/new-york-urban-forest-soil-transplants/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.47755865da
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Nitrogen mineralization in urban forest soil cores transplanted between the
    Bronx and Connecticut
  outcome: supported
  summary: Four 20 × 20 m oak-forest plots in the Bronx comprised two plots at the
    New York Botanical Garden Forest and one each at Van Cortlandt and Pelham Bay
    parks. Four rural plots spanned two Connecticut state forests. The comparison
    used eight plots within this single urban–rural transect. Four further suburban
    plots supplied native cores only. In April–December 1990 the investigators compared
    soil from the top 5 cm in its native and reciprocal forest environment. Each of
    the eight plots contained four randomly selected quadrats. Figure 3 specifies
    32 field-incubated cores per receiving land-use type per sampling period. Four
    successive intervals lasted 50–60 days each. Matched initial samples supplied
    extractable nitrate and ammonium baselines. In the spring interval, urban-origin
    and rural-origin soil accumulated 228 ± 78 and 26 ± 4 µg nitrate-N g⁻¹ organic
    matter in the Bronx plots. In the Connecticut plots the corresponding means were
    195 ± 42 and 43 ± 10. Total net inorganic N in the same order was 368 ± 76 and
    172 ± 35 in the Bronx, and 348 ± 26 and 215 ± 25 in Connecticut, in µg N g⁻¹ organic
    matter. Table 5 gives means ± SE across the four plots per land-use type. The
    four quadrats per plot are subsamples. Over the four field-incubation intervals,
    net nitrate accumulation in urban-origin soil was 6.3 times that in rural-origin
    soil in the Bronx plots (least-squares means P = 0.003) and 5.4 times that in
    rural receiving plots (P = 0.002). Table 4 reports source-by-receiving-environment
    interaction P = 0.0009 for cumulative net nitrification. Changing receiving environment
    within either soil origin gave no significant nitrate difference. Across the eight
    months, urban-origin cores accumulated 83% more total inorganic N than rural-origin
    cores at the urban sites (P = 0.043 in the detailed Results). They accumulated
    87% more at the rural sites (P = 0.08). Table 4 gives interaction P = 0.009. The
    comparisons between receiving environments within each soil origin were nonsignificant.
    The combined endpoint is the change in extracted ammonium-N plus nitrate-N. The
    Figure 3 caption misprints the pairwise significance inequality and its axis gives
    a different mass denominator from seasonal Table 5. The cumulative comparisons
    use the Results ratios and explicit probabilities. The abstract lists the probabilities
    for the two total-N comparisons in a different order. Organic-matter quality,
    prior deposition, earthworms and urban temperatures could contribute to site history.
    The study did not independently assign those factors or directly measure gross
    microbial turnover.
  target_ids:
  - habitatmech:GOLD.47755865da
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: new-york-urban-forest-soil-transplants
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Urban forest soil needs the source-matched Bronx reciprocal transplant evidence
  description: Intact urban-origin forest soil accumulated more nitrate than rural-origin
    soil in both receiving environments over eight months. Comparisons between receiving
    environments within soil origin were nonsignificant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.47755865da
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field transplant and its origin-specific nitrogen transformations.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve all three earlier studies and their history.
  - Distinguish source and receiving environment, four plot means, quadrat subsamples
    and repeated intervals.
  - Use seasonal units from Table 5 and the treatment-specific Results tests, retaining
    discrepancies and nulls.
  target_ids:
  - habitatmech:GOLD.47755865da
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/urban_forest.yaml
    role: Authoritative study graph
limitations:
- The Figure 3 caption misprints the pairwise significance inequality and its axis
  gives a different mass denominator from seasonal Table 5. The cumulative comparisons
  use the Results ratios and explicit probabilities. The abstract lists the probabilities
  for the two total-N comparisons in a different order. Organic-matter quality, prior
  deposition, earthworms and urban temperatures could contribute to site history.
  The study did not independently assign those factors or directly measure gross microbial
  turnover.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T174302Z-tocil-urban-forest-trampling
  relationship: Three earlier studies tracked added labeled N in Baltimore, an amendment
    response and soil resistance after foot traffic at Tocil. This independent reciprocal
    field transplant measured net changes in ammonium and nitrate. The prior source-citation
    correction remains resolved; the Tocil study keeps its own review and history.
```
