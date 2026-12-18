# Review the Brandbjerg heather-soil field experiment

- Review: 20261217T235935Z-brandbjerg-heather-shrub-soil-nutrients
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T23:56:51.555947Z
- Finished UTC: 2026-12-17T23:59:35.452958Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Nighttime warming lowered the net winter change in microbial nitrogen and phosphorus in soil from heather patches. Soil from plots exposed to drought in the preceding summer lost less microbial carbon over the same winter.

## Scope And Provenance

Winter microbial N, P and C pool changes in unplanted field incubations of heather-patch soil.

Selection: At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and analyzed separately. The heather patches supply the shrubland soil here.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 74d44e58153712eb124685849c5c5e4f026eddf0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d4baa2c1f1 | data/habitats/terrestrial/shrubland_soil.yaml | generated | shrubland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d4baa2c1f1 | The native validation passed. |

## Scientific And Domain Assessments

### Winter changes in microbial nutrient pools of heather soil after field climate treatments at Brandbjerg

evidence: supported. Targets: habitatmech:GOLD.d4baa2c1f1.

At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and analyzed separately. The heather patches supply the shrubland soil here. The eight combinations of nighttime warming, summer drought and elevated atmospheric CO₂ were laid out in six blocks. Each block held two CO₂ octagons with four warming-by-drought plots each, giving 48 field plots. Each plot provided one initial heather-soil subsample and one unplanted heather-soil pot. The two additional planted pots served the separate plant experiment. The soil blocks included the existing litter and roots at collection. The investigators sorted out roots and litter for analysis. Treatments began in October 2005. The drought lasted five weeks from late June to early August 2006, when the top 20 cm contained about 5% water by volume in drought plots and 17% in other plots. The unplanted soil pots were buried level with the field soil from November 2006 to May 2007. The drought contrast during this winter incubation therefore concerns the preceding summer treatment. Passive warming raised temperature at 2 cm depth by approximately 1 °C. The investigators estimated microbial N, P and C by fumigation and extraction. They divided the final minus initial microbial pool per g soil organic matter by 187 days. A negative rate denotes a net loss from the measured microbial pool over that interval. The study did not separate gross production, uptake and turnover. Figure 2e shows approximately +1.2 and −2.5 µg microbial N g⁻¹ soil organic matter d⁻¹ in ambient and warming-only plots. Figure 2g shows approximately −0.55 and −2.5 µg microbial P g⁻¹ soil organic matter d⁻¹ in the same two arms. Results give full-factorial main effects of warming on these net rates, P=0.0156 for N and P=0.0122 for P. The authors also mark a drought-by-CO₂ tendency (P&lt;0.10) for P. In Figure 2h the ambient and drought-only means are approximately −47 and −37 µg microbial C g⁻¹ soil organic matter d⁻¹. All eight treatment combinations had negative mean net rates. The drought main effect across the factorial experiment (P=0.0189) indicates a smaller winter loss of microbial C after summer drought. The plotted means illustrate specific treatment arms. The reported P values test factors across the nested experiment. The one winter series and six blocks come from one mixed heathland. Soil incubated with live seedlings and soil from the grass patches were analyzed separately.

## Findings

### F1: Field treatments altered net winter nutrient-pool changes in heather-patch soil

minor / open / confirmed; issue key: brandbjerg-heather-shrub-soil-nutrients.

Nighttime warming lowered the net winter change in microbial nitrogen and phosphorus in soil from heather patches. Soil from plots exposed to drought in the preceding summer lost less microbial carbon over the same winter.

## Recommended Actions And Acceptance Checks

### ACT1

Add heather-soil warming and prior summer drought comparisons for the measured microbial N, P and C pools.

- Retain the two attested shrubland-soil paths, original three graphs and existing history.
- Match heather-soil plots, field pots and treatments to the measured time interval.
- Attribute P values to the factorial model and retain the negative net carbon rates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.d4baa2c1f1; Native definition and GOLD paths for shrubland soil. | supports | At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and analyzed separately. The heather patches supply the shrubland soil here. |
| E2 | DOI:10.1007/s11104-009-0118-7; Study area and field methods, pp. 383–385. | supports | The eight combinations of nighttime warming, summer drought and elevated atmospheric CO₂ were laid out in six blocks. Each block held two CO₂ octagons with four warming-by-drought plots each, giving 48 field plots. Each plot provided one initial heather-soil subsample and one unplanted heather-soil pot. The two additional planted pots served the separate plant experiment. The soil blocks included the existing litter and roots at collection. The investigators sorted out roots and litter for analysis. Treatments began in October 2005. The drought lasted five weeks from late June to early August 2006, when the top 20 cm contained about 5% water by volume in drought plots and 17% in other plots. The unplanted soil pots were buried level with the field soil from November 2006 to May 2007. The drought contrast during this winter incubation therefore concerns the preceding summer treatment. Passive warming raised temperature at 2 cm depth by approximately 1 °C. |
| E3 | DOI:10.1007/s11104-009-0118-7; Calculation on p. 386, Fig. 2e/g, Results on p. 389. | supports | The investigators estimated microbial N, P and C by fumigation and extraction. They divided the final minus initial microbial pool per g soil organic matter by 187 days. A negative rate denotes a net loss from the measured microbial pool over that interval. The study did not separate gross production, uptake and turnover. Figure 2e shows approximately +1.2 and −2.5 µg microbial N g⁻¹ soil organic matter d⁻¹ in ambient and warming-only plots. Figure 2g shows approximately −0.55 and −2.5 µg microbial P g⁻¹ soil organic matter d⁻¹ in the same two arms. Results give full-factorial main effects of warming on these net rates, P=0.0156 for N and P=0.0122 for P. The authors also mark a drought-by-CO₂ tendency (P&lt;0.10) for P. |
| E4 | DOI:10.1007/s11104-009-0118-7; Fig. 2h, Results on p. 389 and Discussion on p. 390. | supports | In Figure 2h the ambient and drought-only means are approximately −47 and −37 µg microbial C g⁻¹ soil organic matter d⁻¹. All eight treatment combinations had negative mean net rates. The drought main effect across the factorial experiment (P=0.0189) indicates a smaller winter loss of microbial C after summer drought. The plotted means illustrate specific treatment arms. The reported P values test factors across the nested experiment. The one winter series and six blocks come from one mixed heathland. Soil incubated with live seedlings and soil from the grass patches were analyzed separately. |

## Limits And Additional Notes

- The plotted means illustrate specific treatment arms. The reported P values test factors across the nested experiment. The one winter series and six blocks come from one mixed heathland. Soil incubated with live seedlings and soil from the grass patches were analyzed separately.
- The investigators estimated microbial N, P and C by fumigation and extraction. They divided the final minus initial microbial pool per g soil organic matter by 187 days. A negative rate denotes a net loss from the measured microbial pool over that interval. The study did not separate gross production, uptake and turnover.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T235935Z-brandbjerg-heather-shrub-soil-nutrients
kind: record
repository: CultureBotAI/HabitatMech
title: Review the Brandbjerg heather-soil field experiment
started_at: '2026-12-17T23:56:51.555947Z'
finished_at: '2026-12-17T23:59:35.452958Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the two native source paths and three prior studies,
    the published field allocation and denominator, the original Fig. 2 and an independent
    read of its three heather-soil panels.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Nighttime warming lowered the net winter change in microbial nitrogen and
  phosphorus in soil from heather patches. Soil from plots exposed to drought in the
  preceding summer lost less microbial carbon over the same winter.
source:
  git_revision: 74d44e58153712eb124685849c5c5e4f026eddf0
  state: git_commit
  inputs:
  - path: curation/causal_graphs/shrubland_soil.yaml
    sha256: f1f510e71bf2277b3e254a85228ca53209940a49f25183a72359ab5c3aa31224
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/shrubland_soil.yaml
    sha256: 56f163e4522cbf8105dfcf6d61eb08fed53b9a1e0768575ecfaa7bc556d72043
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261216T235258Z-valtorto-shrubland-soil-repellency/review.yaml
    sha256: ce2cda7f6280650d7e0173c907324a8daa24c00b5b9eda5488622b6efeec94c8
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.d4baa2c1f1
  label: shrubland soil
  path: data/habitats/terrestrial/shrubland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
scope:
  description: Winter microbial N, P and C pool changes in unplanted field incubations
    of heather-patch soil.
  selection: At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil
    below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining
    Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and
    analyzed separately. The heather patches supply the shrubland soil here.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d4baa2c1f1
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.d4baa2c1f1
  locator: Native definition and GOLD paths for shrubland soil.
  summary: At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil
    below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining
    Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and
    analyzed separately. The heather patches supply the shrubland soil here.
  snapshot_sha256: 56f163e4522cbf8105dfcf6d61eb08fed53b9a1e0768575ecfaa7bc556d72043
  accessed_at: '2026-12-17T23:59:35.452958Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s11104-009-0118-7
  locator: Study area and field methods, pp. 383–385.
  summary: The eight combinations of nighttime warming, summer drought and elevated
    atmospheric CO₂ were laid out in six blocks. Each block held two CO₂ octagons
    with four warming-by-drought plots each, giving 48 field plots. Each plot provided
    one initial heather-soil subsample and one unplanted heather-soil pot. The two
    additional planted pots served the separate plant experiment. The soil blocks
    included the existing litter and roots at collection. The investigators sorted
    out roots and litter for analysis. Treatments began in October 2005. The drought
    lasted five weeks from late June to early August 2006, when the top 20 cm contained
    about 5% water by volume in drought plots and 17% in other plots. The unplanted
    soil pots were buried level with the field soil from November 2006 to May 2007.
    The drought contrast during this winter incubation therefore concerns the preceding
    summer treatment. Passive warming raised temperature at 2 cm depth by approximately
    1 °C.
  snapshot_sha256: f7d4c2cdc527d04e488d4054b4b714bb5e712422a0b396d29908e720e9253621
  accessed_at: '2026-12-17T23:59:35.452958Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1007/s11104-009-0118-7
  locator: Calculation on p. 386, Fig. 2e/g, Results on p. 389.
  summary: The investigators estimated microbial N, P and C by fumigation and extraction.
    They divided the final minus initial microbial pool per g soil organic matter
    by 187 days. A negative rate denotes a net loss from the measured microbial pool
    over that interval. The study did not separate gross production, uptake and turnover.
    Figure 2e shows approximately +1.2 and −2.5 µg microbial N g⁻¹ soil organic matter
    d⁻¹ in ambient and warming-only plots. Figure 2g shows approximately −0.55 and
    −2.5 µg microbial P g⁻¹ soil organic matter d⁻¹ in the same two arms. Results
    give full-factorial main effects of warming on these net rates, P=0.0156 for N
    and P=0.0122 for P. The authors also mark a drought-by-CO₂ tendency (P<0.10) for
    P.
  snapshot_sha256: 774e7613bb2d4a2609b77a566a6962c96107130f5e73116a015076584e7106ce
  accessed_at: '2026-12-17T23:59:35.452958Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s11104-009-0118-7
  locator: Fig. 2h, Results on p. 389 and Discussion on p. 390.
  summary: In Figure 2h the ambient and drought-only means are approximately −47 and
    −37 µg microbial C g⁻¹ soil organic matter d⁻¹. All eight treatment combinations
    had negative mean net rates. The drought main effect across the factorial experiment
    (P=0.0189) indicates a smaller winter loss of microbial C after summer drought.
    The plotted means illustrate specific treatment arms. The reported P values test
    factors across the nested experiment. The one winter series and six blocks come
    from one mixed heathland. Soil incubated with live seedlings and soil from the
    grass patches were analyzed separately.
  snapshot_sha256: b026a031621e028439a512f894ee7ed003347aa534f54bf7375ad3c93678afd9
  accessed_at: '2026-12-17T23:59:35.452958Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/shrubland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brandbjerg-heather-shrub-soil-nutrients/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brandbjerg-heather-shrub-soil-nutrients/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/brandbjerg-heather-shrub-soil-nutrients/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Winter changes in microbial nutrient pools of heather soil after field climate
    treatments at Brandbjerg
  outcome: supported
  summary: At Brandbjerg, Denmark, the field team collected intact 0–5 cm topsoil
    below Calluna vulgaris shrubs in each experimental plot. The heather and the adjoining
    Deschampsia grass grew in a mixed temperate heath. Their soils were sampled and
    analyzed separately. The heather patches supply the shrubland soil here. The eight
    combinations of nighttime warming, summer drought and elevated atmospheric CO₂
    were laid out in six blocks. Each block held two CO₂ octagons with four warming-by-drought
    plots each, giving 48 field plots. Each plot provided one initial heather-soil
    subsample and one unplanted heather-soil pot. The two additional planted pots
    served the separate plant experiment. The soil blocks included the existing litter
    and roots at collection. The investigators sorted out roots and litter for analysis.
    Treatments began in October 2005. The drought lasted five weeks from late June
    to early August 2006, when the top 20 cm contained about 5% water by volume in
    drought plots and 17% in other plots. The unplanted soil pots were buried level
    with the field soil from November 2006 to May 2007. The drought contrast during
    this winter incubation therefore concerns the preceding summer treatment. Passive
    warming raised temperature at 2 cm depth by approximately 1 °C. The investigators
    estimated microbial N, P and C by fumigation and extraction. They divided the
    final minus initial microbial pool per g soil organic matter by 187 days. A negative
    rate denotes a net loss from the measured microbial pool over that interval. The
    study did not separate gross production, uptake and turnover. Figure 2e shows
    approximately +1.2 and −2.5 µg microbial N g⁻¹ soil organic matter d⁻¹ in ambient
    and warming-only plots. Figure 2g shows approximately −0.55 and −2.5 µg microbial
    P g⁻¹ soil organic matter d⁻¹ in the same two arms. Results give full-factorial
    main effects of warming on these net rates, P=0.0156 for N and P=0.0122 for P.
    The authors also mark a drought-by-CO₂ tendency (P<0.10) for P. In Figure 2h the
    ambient and drought-only means are approximately −47 and −37 µg microbial C g⁻¹
    soil organic matter d⁻¹. All eight treatment combinations had negative mean net
    rates. The drought main effect across the factorial experiment (P=0.0189) indicates
    a smaller winter loss of microbial C after summer drought. The plotted means illustrate
    specific treatment arms. The reported P values test factors across the nested
    experiment. The one winter series and six blocks come from one mixed heathland.
    Soil incubated with live seedlings and soil from the grass patches were analyzed
    separately.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: brandbjerg-heather-shrub-soil-nutrients
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field treatments altered net winter nutrient-pool changes in heather-patch
    soil
  description: Nighttime warming lowered the net winter change in microbial nitrogen
    and phosphorus in soil from heather patches. Soil from plots exposed to drought
    in the preceding summer lost less microbial carbon over the same winter.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add heather-soil warming and prior summer drought comparisons for the
    measured microbial N, P and C pools.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the two attested shrubland-soil paths, original three graphs and existing
    history.
  - Match heather-soil plots, field pots and treatments to the measured time interval.
  - Attribute P values to the factorial model and retain the negative net carbon rates.
  target_ids:
  - habitatmech:GOLD.d4baa2c1f1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shrubland_soil.yaml
    role: Authoritative study graph
limitations:
- The plotted means illustrate specific treatment arms. The reported P values test
  factors across the nested experiment. The one winter series and six blocks come
  from one mixed heathland. Soil incubated with live seedlings and soil from the grass
  patches were analyzed separately.
- The investigators estimated microbial N, P and C by fumigation and extraction. They
  divided the final minus initial microbial pool per g soil organic matter by 187
  days. A negative rate denotes a net loss from the measured microbial pool over that
  interval. The study did not separate gross production, uptake and turnover.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T235258Z-valtorto-shrubland-soil-repellency
  relationship: follows_up
```
