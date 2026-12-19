# Incubation temperature and gas release from mineral cores of three Hudson Bay Lowlands palsas

- Review: 20261219T104042Z-peawanuck-palsa-mineral-core-and-incubation-temperature
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T10:39:36.461580Z
- Finished UTC: 2026-12-19T10:40:42.926160Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four mineral intervals below the peat and frost table of three Ontario palsas had higher day-225 headspace carbon dioxide and methane amounts at 14 °C than at 4 °C. These individual measurements share a field profile at S4P1 and have no reported mineral-only statistical test.

## Scope And Provenance

Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67 cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and the frost table. The four intervals come from three separate palsa profiles.

Selection: The frozen GOLD node 7691 specifies mineral soil cores beneath a palsa peat cap. Kirkwood’s field ledger locates all four admitted intervals below both the frost table and the observed peat boundary.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e11656967ed6f8eb9ce78749a3d7d0403ca1696b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d732aac660 | data/habitats/terrestrial/mineral_soil_core.yaml | generated | palsa mineral soil core |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.d732aac660 | The native validation passed. |

## Scientific And Domain Assessments

### Incubation temperature and gas release from mineral cores of three Hudson Bay Lowlands palsas

evidence: supported. Targets: habitatmech:GOLD.d732aac660.

Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67 cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and the frost table. The four intervals come from three separate palsa profiles. Kirkwood et al. compared anoxic portions of these field intervals at 4 and 14 °C for 225 days (§2.2–2.3 and dataset). These are measurements of headspace gas normalized to sample mass. The archived amounts in µg/g differ from the daily production rates calculated for the published peat comparisons. The day-225 CO₂ amounts at 4 versus 14 °C were 118.855 versus 281.169 µg/g in S1P1 56–67 cm, 234.670 versus 553.759 in S3P1 82–91.5 cm, 175.311 versus 225.663 in S4P1 54–60 cm, and 123.989 versus 228.169 in S4P1 60–70 cm. The author workbook gives these paired values in the Anaerobic incubation data sheet, column Y, rows 32/89, 20/77, 51/109 and 52/110. Values were higher in the warmer arm for each interval. The day-225 CH₄ amounts at 4 versus 14 °C were 0.05401 versus 0.07968 µg/g in S1P1 56–67 cm, 1.07774 versus 10.02786 in S3P1 82–91.5 cm, 0.01530 versus 0.09514 in S4P1 54–60 cm, and 0.11779 versus 0.64588 in S4P1 60–70 cm. The author workbook gives these paired values in the Anaerobic incubation data sheet, column X, rows 32/89, 20/77, 51/109 and 52/110. It gives one endpoint for each temperature and interval.

## Findings

### F1: An earlier mineral-core assessment did not include the depth-confirmed Peawanuck incubation pairs

minor / open / confirmed; issue key: peawanuck-palsa-mineral-core-and-incubation-temperature.

The existing Stordalen and Wolf Creek graphs have different source materials and comparisons. The published Peawanuck peat-group tests do not describe this mineral subset.

## Recommended Actions And Acceptance Checks

### ACT1

Append the temperature comparison on four depth-confirmed mineral-core intervals from three Peawanuck palsas.

- Preserve the four earlier graphs and historical events.
- Join palsa and frost-table depth plus mineral boundary before admitting a workbook row.
- Retain the eight original day-225 endpoints per gas, study duration, units, dependence, exclusions and absence of mineral-specific tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil_core.yaml; Reviewed habitat definition, GOLD node 7691 and four prior graphs | supports | The frozen GOLD node 7691 specifies mineral soil cores beneath a palsa peat cap. Kirkwood’s field ledger locates all four admitted intervals below both the frost table and the observed peat boundary. |
| E2 | doi:10.22215/etd/2024-16357; Kirkwood dissertation, Supplementary Information for Chapter 4, SI Table 4.1, printed p. 191 (PDF page 206); palsa rows and core-depth, peat-depth, sampled-to-mineral and frost-table columns. | supports | Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67 cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and the frost table. The four intervals come from three separate palsa profiles. |
| E3 | doi:10.1029/2021GB006954; Methods §§2.2–2.3 and Results §3.1 | supports | Kirkwood et al. compared anoxic portions of these field intervals at 4 and 14 °C for 225 days (§2.2–2.3 and dataset). These are measurements of headspace gas normalized to sample mass. The archived amounts in µg/g differ from the daily production rates calculated for the published peat comparisons. |
| E4 | doi:10.6084/m9.figshare.14546823.v1; Anaerobic incubation data, Y32/Y89, Y20/Y77, Y51/Y109 and Y52/Y110; headers in rows 2–3 and 60–61 | supports | The day-225 CO₂ amounts at 4 versus 14 °C were 118.855 versus 281.169 µg/g in S1P1 56–67 cm, 234.670 versus 553.759 in S3P1 82–91.5 cm, 175.311 versus 225.663 in S4P1 54–60 cm, and 123.989 versus 228.169 in S4P1 60–70 cm. The author workbook gives these paired values in the Anaerobic incubation data sheet, column Y, rows 32/89, 20/77, 51/109 and 52/110. Values were higher in the warmer arm for each interval. |
| E5 | doi:10.6084/m9.figshare.14546823.v1; Anaerobic incubation data, X32/X89, X20/X77, X51/X109 and X52/X110; metadata T1/T2 | supports | The day-225 CH₄ amounts at 4 versus 14 °C were 0.05401 versus 0.07968 µg/g in S1P1 56–67 cm, 1.07774 versus 10.02786 in S3P1 82–91.5 cm, 0.01530 versus 0.09514 in S4P1 54–60 cm, and 0.11779 versus 0.64588 in S4P1 60–70 cm. The author workbook gives these paired values in the Anaerobic incubation data sheet, column X, rows 32/89, 20/77, 51/109 and 52/110. It gives one endpoint for each temperature and interval. |
| E6 | reviews/structured/20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction/review.yaml; Stordalen palsa mineral core carbon extraction, retained review | supports | The Stordalen study measured extractable carbon; the Peawanuck comparison follows different field material and directly imposed temperature. |

## Limits And Additional Notes

- The four mineral intervals represent three field profiles. The two S4P1 intervals share a core. The workbook reports one value per interval and temperature and does not identify independent jar or chamber counts, mineral-specific variance, or a test on this subset.
- S1P1 45–56 cm lies above the field-logged peat base. At S2P2 the reported peat, frost and core depths all equal 39 cm, so the thickness of the archived 39+ interval in mineral soil is unresolved. Both rows are excluded. The workbook does not define grain sizes for IS or SD.
- All eight accepted rows have numeric observations in columns B–Y. The excluded S2P2 cold row contains eight spreadsheet errors in P–W and a numeric zero for day-225 methane. No missing cells were treated as zero. The µg/g workbook heading does not specify dry or fresh mass.
- The endpoint is gas in closed laboratory incubations after 225 days. Published peat-group tests, daily rates, field emissions and community-specific sources are outside this comparison.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T104042Z-peawanuck-palsa-mineral-core-and-incubation-temperature
kind: record
repository: CultureBotAI/HabitatMech
title: Incubation temperature and gas release from mineral cores of three Hudson Bay
  Lowlands palsas
started_at: '2026-12-19T10:39:36.461580Z'
finished_at: '2026-12-19T10:40:42.926160Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The field log, original article and author workbook were cross-checked
    by site, sample depths and temperature. The gas amounts were independently read
    from the workbook.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four mineral intervals below the peat and frost table of three Ontario palsas
  had higher day-225 headspace carbon dioxide and methane amounts at 14 °C than at
  4 °C. These individual measurements share a field profile at S4P1 and have no reported
  mineral-only statistical test.
source:
  git_revision: e11656967ed6f8eb9ce78749a3d7d0403ca1696b
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil_core.yaml
    sha256: 779bc395186e1c43f4afff4d44d030719250af03b792479784a18ab64d827c07
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction/review.yaml
    sha256: d0e5962f06b5a75ed64fdbb17730fc6fb7b1af76b721e823ed9629e08df8fa00
    role: context
targets:
- target_id: habitatmech:GOLD.d732aac660
  label: palsa mineral soil core
  path: data/habitats/terrestrial/mineral_soil_core.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
scope:
  description: Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table
    depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67
    cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and
    the frost table. The four intervals come from three separate palsa profiles.
  selection: The frozen GOLD node 7691 specifies mineral soil cores beneath a palsa
    peat cap. Kirkwood’s field ledger locates all four admitted intervals below both
    the frost table and the observed peat boundary.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d732aac660
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil_core.yaml
  locator: Reviewed habitat definition, GOLD node 7691 and four prior graphs
  summary: The frozen GOLD node 7691 specifies mineral soil cores beneath a palsa
    peat cap. Kirkwood’s field ledger locates all four admitted intervals below both
    the frost table and the observed peat boundary.
  snapshot_sha256: 779bc395186e1c43f4afff4d44d030719250af03b792479784a18ab64d827c07
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: doi:10.22215/etd/2024-16357
  locator: Kirkwood dissertation, Supplementary Information for Chapter 4, SI Table
    4.1, printed p. 191 (PDF page 206); palsa rows and core-depth, peat-depth, sampled-to-mineral
    and frost-table columns.
  summary: Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table
    depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67
    cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and
    the frost table. The four intervals come from three separate palsa profiles.
  snapshot_sha256: 6435a958db80d647427eb3ac599dbe74f49619eedd4da91c294c320da851866e
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: doi:10.1029/2021GB006954
  locator: Methods §§2.2–2.3 and Results §3.1
  summary: Kirkwood et al. compared anoxic portions of these field intervals at 4
    and 14 °C for 225 days (§2.2–2.3 and dataset). These are measurements of headspace
    gas normalized to sample mass. The archived amounts in µg/g differ from the daily
    production rates calculated for the published peat comparisons.
  snapshot_sha256: 7e951383ccc4d35caf0bba62818770a359d9144365e0dd31c123df7f09330c13
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: doi:10.6084/m9.figshare.14546823.v1
  locator: Anaerobic incubation data, Y32/Y89, Y20/Y77, Y51/Y109 and Y52/Y110; headers
    in rows 2–3 and 60–61
  summary: The day-225 CO₂ amounts at 4 versus 14 °C were 118.855 versus 281.169 µg/g
    in S1P1 56–67 cm, 234.670 versus 553.759 in S3P1 82–91.5 cm, 175.311 versus 225.663
    in S4P1 54–60 cm, and 123.989 versus 228.169 in S4P1 60–70 cm. The author workbook
    gives these paired values in the Anaerobic incubation data sheet, column Y, rows
    32/89, 20/77, 51/109 and 52/110. Values were higher in the warmer arm for each
    interval.
  snapshot_sha256: d96c8b4423b81fe87d1d451bc6984fcd5d4b00fce6dcbb878c81461f55cee85c
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: doi:10.6084/m9.figshare.14546823.v1
  locator: Anaerobic incubation data, X32/X89, X20/X77, X51/X109 and X52/X110; metadata
    T1/T2
  summary: The day-225 CH₄ amounts at 4 versus 14 °C were 0.05401 versus 0.07968 µg/g
    in S1P1 56–67 cm, 1.07774 versus 10.02786 in S3P1 82–91.5 cm, 0.01530 versus 0.09514
    in S4P1 54–60 cm, and 0.11779 versus 0.64588 in S4P1 60–70 cm. The author workbook
    gives these paired values in the Anaerobic incubation data sheet, column X, rows
    32/89, 20/77, 51/109 and 52/110. It gives one endpoint for each temperature and
    interval.
  snapshot_sha256: d96c8b4423b81fe87d1d451bc6984fcd5d4b00fce6dcbb878c81461f55cee85c
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction/review.yaml
  locator: Stordalen palsa mineral core carbon extraction, retained review
  summary: The Stordalen study measured extractable carbon; the Peawanuck comparison
    follows different field material and directly imposed temperature.
  snapshot_sha256: d0e5962f06b5a75ed64fdbb17730fc6fb7b1af76b721e823ed9629e08df8fa00
  accessed_at: '2026-12-19T10:40:42.926160Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil_core.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peawanuck-palsa-mineral-core-and-incubation-temperature/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peawanuck-palsa-mineral-core-and-incubation-temperature/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-scallop-gill-silt/.temp/peawanuck-palsa-mineral-core-and-incubation-temperature/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d732aac660
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Incubation temperature and gas release from mineral cores of three Hudson
    Bay Lowlands palsas
  outcome: supported
  summary: Near Peawanuck, Ontario, the investigator recorded peat, core and frost-table
    depths at each palsa. The field ledger (SI Table 4.1, p. 191) places S1P1 56–67
    cm, S3P1 82–91.5 cm, and S4P1 54–60 and 60–70 cm below both the peat base and
    the frost table. The four intervals come from three separate palsa profiles. Kirkwood
    et al. compared anoxic portions of these field intervals at 4 and 14 °C for 225
    days (§2.2–2.3 and dataset). These are measurements of headspace gas normalized
    to sample mass. The archived amounts in µg/g differ from the daily production
    rates calculated for the published peat comparisons. The day-225 CO₂ amounts at
    4 versus 14 °C were 118.855 versus 281.169 µg/g in S1P1 56–67 cm, 234.670 versus
    553.759 in S3P1 82–91.5 cm, 175.311 versus 225.663 in S4P1 54–60 cm, and 123.989
    versus 228.169 in S4P1 60–70 cm. The author workbook gives these paired values
    in the Anaerobic incubation data sheet, column Y, rows 32/89, 20/77, 51/109 and
    52/110. Values were higher in the warmer arm for each interval. The day-225 CH₄
    amounts at 4 versus 14 °C were 0.05401 versus 0.07968 µg/g in S1P1 56–67 cm, 1.07774
    versus 10.02786 in S3P1 82–91.5 cm, 0.01530 versus 0.09514 in S4P1 54–60 cm, and
    0.11779 versus 0.64588 in S4P1 60–70 cm. The author workbook gives these paired
    values in the Anaerobic incubation data sheet, column X, rows 32/89, 20/77, 51/109
    and 52/110. It gives one endpoint for each temperature and interval.
  target_ids:
  - habitatmech:GOLD.d732aac660
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: peawanuck-palsa-mineral-core-and-incubation-temperature
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: An earlier mineral-core assessment did not include the depth-confirmed Peawanuck
    incubation pairs
  description: The existing Stordalen and Wolf Creek graphs have different source
    materials and comparisons. The published Peawanuck peat-group tests do not describe
    this mineral subset.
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
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the temperature comparison on four depth-confirmed mineral-core
    intervals from three Peawanuck palsas.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the four earlier graphs and historical events.
  - Join palsa and frost-table depth plus mineral boundary before admitting a workbook
    row.
  - Retain the eight original day-225 endpoints per gas, study duration, units, dependence,
    exclusions and absence of mineral-specific tests.
  target_ids:
  - habitatmech:GOLD.d732aac660
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil_core.yaml
    role: Authoritative study graph
limitations:
- The four mineral intervals represent three field profiles. The two S4P1 intervals
  share a core. The workbook reports one value per interval and temperature and does
  not identify independent jar or chamber counts, mineral-specific variance, or a
  test on this subset.
- S1P1 45–56 cm lies above the field-logged peat base. At S2P2 the reported peat,
  frost and core depths all equal 39 cm, so the thickness of the archived 39+ interval
  in mineral soil is unresolved. Both rows are excluded. The workbook does not define
  grain sizes for IS or SD.
- All eight accepted rows have numeric observations in columns B–Y. The excluded S2P2
  cold row contains eight spreadsheet errors in P–W and a numeric zero for day-225
  methane. No missing cells were treated as zero. The µg/g workbook heading does not
  specify dry or fresh mass.
- The endpoint is gas in closed laboratory incubations after 225 days. Published peat-group
  tests, daily rates, field emissions and community-specific sources are outside this
  comparison.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T021130Z-stordalen-2018-palsa-mineral-carbon-extraction
  relationship: The Stordalen study measured extractable carbon; the Peawanuck comparison
    follows different field material and directly imposed temperature.
```
