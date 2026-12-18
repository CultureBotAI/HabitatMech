# Review surface meadow-soil nutrient pools in a Tianzhu split-plot experiment

- Review: 20261218T072103Z-tianzhu-meadow-soil-trampling-and-nutrient-pools
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T07:18:00.440009Z
- Finished UTC: 2026-12-18T07:21:03.583829Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At average simulated rainfall, heavy simulated sheep and yak trampling lowered total phosphorus and raised extractable potassium in surface meadow soil. Total potassium showed no detectable difference between these arms.

## Scope And Provenance

Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under an alpine meadow at the Tianzhu field station in Gansu, China. The soil profile was approximately 120 cm thick. Treatment endpoints were sampled in late September 2016 after two growing seasons.

Selection: The ENVO identity is soil which is part of a meadow. Two GOLD meadow soil paths and a PREGO meadow soil attestation support that identity. The investigators identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field station. Earlier owner graphs describe drought effects on carbon pools, chalk application and field plant richness.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 124448d446749e9c0eb05572806c9e5cb2fc9a25.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005761 | data/habitats/terrestrial/meadow_soil.yaml | generated | meadow soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005761 | The native validation passed. |
| overlay | passed | True | ENVO:00005761 | The native validation passed. |
| strict | passed | True | ENVO:00005761 | The native validation passed. |

## Scientific And Domain Assessments

### Assigned trampling and soil phosphorus and potassium concentrations under a common rainfall level

evidence: supported. Targets: ENVO:00005761.

Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under an alpine meadow at the Tianzhu field station in Gansu, China. The soil profile was approximately 120 cm thick. Treatment endpoints were sampled in late September 2016 after two growing seasons. In the randomized split-plot experiment, rainfall was assigned to 22 m² main plots and simulated trampling to 2 m² subplots, with three field replicates per combination. The reported contrasts use 70 mm/month rainfall and compare the contemporary untrampled control, heavy sheep simulation and heavy yak simulation. Per subplot and depth three samples were collected, each combining six soil cores. At 0–10 cm under 70 mm/month rainfall, total soil phosphorus in the untrampled, heavy sheep and heavy yak treatments was 0.920 ± 0.023, 0.780 ± 0.009 and 0.796 ± 0.006 g/kg respectively (means ± SE, Table 4). Acid digestion and colorimetry measured the total soil pool. Duncan groups A, C and C distinguish both heavy treatments from the control at P &lt; 0.05. The overall surface-soil trampling-by-rainfall interaction was significant (F = 4.76, P &lt; 0.01, Table 1). At the same depth and rainfall, ammonium acetate-extractable soil potassium was 359.01 ± 5.09, 445.61 ± 0.85 and 448.70 ± 10.11 mg/kg in untrampled, heavy sheep and heavy yak subplots (means ± SE, flame photometry, Table 7). Duncan groups C, A and A distinguish both heavy treatments from the control at P &lt; 0.05. Total soil potassium at 0–10 cm and 70 mm/month rainfall was 20.50 ± 1.49, 20.02 ± 0.83 and 19.40 ± 1.06 g/kg in the untrampled, heavy sheep and heavy yak treatments (means ± SE, Table 6). The total potassium assay used alkali fusion and flame photometry. All three means shared Duncan group A. The surface-soil trampling main effect was nonsignificant (F = 0.32, Table 1).

## Findings

### F1: Three prior graphs leave the response of surface meadow-soil nutrient pools to trampling unmeasured

minor / open / confirmed; issue key: tianzhu-meadow-soil-trampling-and-nutrient-pools.

At average simulated rainfall, heavy simulated sheep and yak trampling lowered total phosphorus and raised extractable potassium in surface meadow soil. Total potassium showed no detectable difference between these arms.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled Tianzhu surface-soil comparisons with their field units, analytical pools, rainfall stratum and null total-potassium result.

- Retain the native attestations and three earlier meadow-soil graphs.
- Keep field subplots and within-plot samples distinct at the common rainfall level.
- Verify the total P, total K and extractable K concentrations and significance groups against Tables 4, 6 and 7.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00005761; Original record and source attestations | supports | The ENVO identity is soil which is part of a meadow. Two GOLD meadow soil paths and a PREGO meadow soil attestation support that identity. The investigators identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field station. Earlier owner graphs describe drought effects on carbon pools, chalk application and field plant richness. |
| E2 | DOI:10.5846/stxb201801050029; Methods §§1.1–1.4 and Tables 1, 4, 6 and 7 | supports | Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under an alpine meadow at the Tianzhu field station in Gansu, China. The soil profile was approximately 120 cm thick. Treatment endpoints were sampled in late September 2016 after two growing seasons. In the randomized split-plot experiment, rainfall was assigned to 22 m² main plots and simulated trampling to 2 m² subplots, with three field replicates per combination. The reported contrasts use 70 mm/month rainfall and compare the contemporary untrampled control, heavy sheep simulation and heavy yak simulation. Per subplot and depth three samples were collected, each combining six soil cores. At 0–10 cm under 70 mm/month rainfall, total soil phosphorus in the untrampled, heavy sheep and heavy yak treatments was 0.920 ± 0.023, 0.780 ± 0.009 and 0.796 ± 0.006 g/kg respectively (means ± SE, Table 4). Acid digestion and colorimetry measured the total soil pool. Duncan groups A, C and C distinguish both heavy treatments from the control at P &lt; 0.05. The overall surface-soil trampling-by-rainfall interaction was significant (F = 4.76, P &lt; 0.01, Table 1). At the same depth and rainfall, ammonium acetate-extractable soil potassium was 359.01 ± 5.09, 445.61 ± 0.85 and 448.70 ± 10.11 mg/kg in untrampled, heavy sheep and heavy yak subplots (means ± SE, flame photometry, Table 7). Duncan groups C, A and A distinguish both heavy treatments from the control at P &lt; 0.05. Total soil potassium at 0–10 cm and 70 mm/month rainfall was 20.50 ± 1.49, 20.02 ± 0.83 and 19.40 ± 1.06 g/kg in the untrampled, heavy sheep and heavy yak treatments (means ± SE, Table 6). The total potassium assay used alkali fusion and flame photometry. All three means shared Duncan group A. The surface-soil trampling main effect was nonsignificant (F = 0.32, Table 1). |
| E3 | reviews/structured/20261217T122116Z-jena-meadow-soil-richness-and-respiration/review.yaml; Jena meadow soil review | supports | The ENVO identity is soil which is part of a meadow. Two GOLD meadow soil paths and a PREGO meadow soil attestation support that identity. The investigators identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field station. Earlier owner graphs describe drought effects on carbon pools, chalk application and field plant richness. |

## Limits And Additional Notes

- Field replication was three subplots per treatment combination across rainfall main plots. Cores and composites are nested within those subplots. The endpoints are concentrations in soil after treatment. Nutrient export and mineralization rates were not measured by these assays.
- The assessed contrast concerns average rainfall. Total P had a significant rainfall-by-trampling interaction. Only within-row comparisons at the same rainfall and depth are used.
- The published Tables 3 and 5 give identical arrays for available nitrogen and available phosphorus. Neither array contributes a concentration to this graph.
- The journal distributes the primary PDF and HTML. Permissions for redistribution were not established. The source files and local text extracts remain private. The separately written factual reading records measured endpoints and source locators.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T072103Z-tianzhu-meadow-soil-trampling-and-nutrient-pools
kind: record
repository: CultureBotAI/HabitatMech
title: Review surface meadow-soil nutrient pools in a Tianzhu split-plot experiment
started_at: '2026-12-18T07:18:00.440009Z'
finished_at: '2026-12-18T07:21:03.583829Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the original field layout,
    paper tables, treatment contrasts, means, units and within-row tests.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At average simulated rainfall, heavy simulated sheep and yak trampling lowered
  total phosphorus and raised extractable potassium in surface meadow soil. Total
  potassium showed no detectable difference between these arms.
source:
  git_revision: 124448d446749e9c0eb05572806c9e5cb2fc9a25
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/meadow_soil.yaml
    sha256: c57557009aa083a47ba72d06b4e5bf94c573ce8a7f4c04f91b032e40c4b76b37
    role: target
  - path: reviews/structured/20261217T122116Z-jena-meadow-soil-richness-and-respiration/review.yaml
    sha256: 18f83f64263adbb8ab08ff5d591df3f298694540fbc43ac51e1cb8320aac9531
    role: context
targets:
- target_id: ENVO:00005761
  label: meadow soil
  path: data/habitats/terrestrial/meadow_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
scope:
  description: Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under
    an alpine meadow at the Tianzhu field station in Gansu, China. The soil profile
    was approximately 120 cm thick. Treatment endpoints were sampled in late September
    2016 after two growing seasons.
  selection: The ENVO identity is soil which is part of a meadow. Two GOLD meadow
    soil paths and a PREGO meadow soil attestation support that identity. The investigators
    identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field
    station. Earlier owner graphs describe drought effects on carbon pools, chalk
    application and field plant richness.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005761
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00005761
  locator: Original record and source attestations
  summary: The ENVO identity is soil which is part of a meadow. Two GOLD meadow soil
    paths and a PREGO meadow soil attestation support that identity. The investigators
    identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field
    station. Earlier owner graphs describe drought effects on carbon pools, chalk
    application and field plant richness.
  snapshot_sha256: c57557009aa083a47ba72d06b4e5bf94c573ce8a7f4c04f91b032e40c4b76b37
  accessed_at: '2026-12-18T07:21:03.583829Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.5846/stxb201801050029
  locator: Methods §§1.1–1.4 and Tables 1, 4, 6 and 7
  summary: Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under an
    alpine meadow at the Tianzhu field station in Gansu, China. The soil profile was
    approximately 120 cm thick. Treatment endpoints were sampled in late September
    2016 after two growing seasons. In the randomized split-plot experiment, rainfall
    was assigned to 22 m² main plots and simulated trampling to 2 m² subplots, with
    three field replicates per combination. The reported contrasts use 70 mm/month
    rainfall and compare the contemporary untrampled control, heavy sheep simulation
    and heavy yak simulation. Per subplot and depth three samples were collected,
    each combining six soil cores. At 0–10 cm under 70 mm/month rainfall, total soil
    phosphorus in the untrampled, heavy sheep and heavy yak treatments was 0.920 ±
    0.023, 0.780 ± 0.009 and 0.796 ± 0.006 g/kg respectively (means ± SE, Table 4).
    Acid digestion and colorimetry measured the total soil pool. Duncan groups A,
    C and C distinguish both heavy treatments from the control at P < 0.05. The overall
    surface-soil trampling-by-rainfall interaction was significant (F = 4.76, P <
    0.01, Table 1). At the same depth and rainfall, ammonium acetate-extractable soil
    potassium was 359.01 ± 5.09, 445.61 ± 0.85 and 448.70 ± 10.11 mg/kg in untrampled,
    heavy sheep and heavy yak subplots (means ± SE, flame photometry, Table 7). Duncan
    groups C, A and A distinguish both heavy treatments from the control at P < 0.05.
    Total soil potassium at 0–10 cm and 70 mm/month rainfall was 20.50 ± 1.49, 20.02
    ± 0.83 and 19.40 ± 1.06 g/kg in the untrampled, heavy sheep and heavy yak treatments
    (means ± SE, Table 6). The total potassium assay used alkali fusion and flame
    photometry. All three means shared Duncan group A. The surface-soil trampling
    main effect was nonsignificant (F = 0.32, Table 1).
  snapshot_sha256: 2f99d917aa6dd6f4491f5f5830ec457de04d72d5ebdd877742ee12e6a68e015a
  accessed_at: '2026-12-18T07:21:03.583829Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T122116Z-jena-meadow-soil-richness-and-respiration/review.yaml
  locator: Jena meadow soil review
  summary: The ENVO identity is soil which is part of a meadow. Two GOLD meadow soil
    paths and a PREGO meadow soil attestation support that identity. The investigators
    identified subalpine meadow soil beneath an alpine meadow at the Tianzhu field
    station. Earlier owner graphs describe drought effects on carbon pools, chalk
    application and field plant richness.
  snapshot_sha256: 18f83f64263adbb8ab08ff5d591df3f298694540fbc43ac51e1cb8320aac9531
  accessed_at: '2026-12-18T07:21:03.583829Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tianzhu-meadow-soil-trampling-and-nutrient-pools/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tianzhu-meadow-soil-trampling-and-nutrient-pools/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/tianzhu-meadow-soil-trampling-and-nutrient-pools/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005761
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Assigned trampling and soil phosphorus and potassium concentrations under
    a common rainfall level
  outcome: supported
  summary: Chai et al. sampled the upper 0–10 cm of subalpine meadow soil under an
    alpine meadow at the Tianzhu field station in Gansu, China. The soil profile was
    approximately 120 cm thick. Treatment endpoints were sampled in late September
    2016 after two growing seasons. In the randomized split-plot experiment, rainfall
    was assigned to 22 m² main plots and simulated trampling to 2 m² subplots, with
    three field replicates per combination. The reported contrasts use 70 mm/month
    rainfall and compare the contemporary untrampled control, heavy sheep simulation
    and heavy yak simulation. Per subplot and depth three samples were collected,
    each combining six soil cores. At 0–10 cm under 70 mm/month rainfall, total soil
    phosphorus in the untrampled, heavy sheep and heavy yak treatments was 0.920 ±
    0.023, 0.780 ± 0.009 and 0.796 ± 0.006 g/kg respectively (means ± SE, Table 4).
    Acid digestion and colorimetry measured the total soil pool. Duncan groups A,
    C and C distinguish both heavy treatments from the control at P < 0.05. The overall
    surface-soil trampling-by-rainfall interaction was significant (F = 4.76, P <
    0.01, Table 1). At the same depth and rainfall, ammonium acetate-extractable soil
    potassium was 359.01 ± 5.09, 445.61 ± 0.85 and 448.70 ± 10.11 mg/kg in untrampled,
    heavy sheep and heavy yak subplots (means ± SE, flame photometry, Table 7). Duncan
    groups C, A and A distinguish both heavy treatments from the control at P < 0.05.
    Total soil potassium at 0–10 cm and 70 mm/month rainfall was 20.50 ± 1.49, 20.02
    ± 0.83 and 19.40 ± 1.06 g/kg in the untrampled, heavy sheep and heavy yak treatments
    (means ± SE, Table 6). The total potassium assay used alkali fusion and flame
    photometry. All three means shared Duncan group A. The surface-soil trampling
    main effect was nonsignificant (F = 0.32, Table 1).
  target_ids:
  - ENVO:00005761
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: tianzhu-meadow-soil-trampling-and-nutrient-pools
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Three prior graphs leave the response of surface meadow-soil nutrient pools
    to trampling unmeasured
  description: At average simulated rainfall, heavy simulated sheep and yak trampling
    lowered total phosphorus and raised extractable potassium in surface meadow soil.
    Total potassium showed no detectable difference between these arms.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00005761
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled Tianzhu surface-soil comparisons with their field
    units, analytical pools, rainfall stratum and null total-potassium result.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the native attestations and three earlier meadow-soil graphs.
  - Keep field subplots and within-plot samples distinct at the common rainfall level.
  - Verify the total P, total K and extractable K concentrations and significance
    groups against Tables 4, 6 and 7.
  target_ids:
  - ENVO:00005761
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_soil.yaml
    role: Authoritative study graph
limitations:
- Field replication was three subplots per treatment combination across rainfall main
  plots. Cores and composites are nested within those subplots. The endpoints are
  concentrations in soil after treatment. Nutrient export and mineralization rates
  were not measured by these assays.
- The assessed contrast concerns average rainfall. Total P had a significant rainfall-by-trampling
  interaction. Only within-row comparisons at the same rainfall and depth are used.
- The published Tables 3 and 5 give identical arrays for available nitrogen and available
  phosphorus. Neither array contributes a concentration to this graph.
- The journal distributes the primary PDF and HTML. Permissions for redistribution
  were not established. The source files and local text extracts remain private. The
  separately written factual reading records measured endpoints and source locators.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T122116Z-jena-meadow-soil-richness-and-respiration
  relationship: Adds a separate field manipulation with different nutrient-pool endpoints
    to the existing Jena meadow-soil review.
```
