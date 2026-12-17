# Grazing history and soil microbial biomass in semi-native pasture at Buck Island Ranch

- Review: 20261217T114723Z-buck-island-ranch-soil-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:44:53.280190Z
- Finished UTC: 2026-12-17T11:47:23.642926Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In two June surveys at Buck Island Ranch, soil in heavily grazed bahiagrass patches contained more microbial biomass carbon and nitrogen than soil from pasture where cattle had been excluded since 1996. These are local comparisons among selected patches within one ranch.

## Scope And Provenance

Microbial biomass carbon and nitrogen in surface soil sampled after winter grazing in semi-native pasture.

Selection: The GOLD leaf specifies soil on a livestock ranch. Wang and colleagues studied bahiagrass pasture soil on an identified cattle ranch in Highlands County, Florida. The ranch does not identify the subjects underlying the GOLD inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ae293067598ea62d40c6c9a920f04ddac36d8423.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b102e734ce | data/habitats/terrestrial/ranch_soil.yaml | generated | ranch soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |

## Scientific And Domain Assessments

### Grazing history and microbial biomass carbon and nitrogen in ranch pasture soil

evidence: supported. Targets: habitatmech:GOLD.b102e734ce.

On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized semi-native pasture at Buck Island Ranch, Florida, following its winter grazing seasons. Each observation combined twelve soil cores taken to 20 cm depth within a 1 m² bahiagrass quadrat. At each visit, ten quadrats per grazing condition were sampled along transects with 5 m between plot centers. Heavily grazed patches had visibly clipped leaf blades. The comparison pastures had excluded cattle since 1996. All plots were at least 1 m from visible manure. Soil microbial biomass C in grazed and ungrazed patches averaged 292.14 and 209.62 µg C/g soil in June 2002, then 697.91 and 331.73 µg C/g soil in June 2003. Table 1 marks the within-date ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively. Soil microbial biomass N in grazed and ungrazed patches averaged 64.47 and 37.04 µg N/g soil in June 2002, then 104.70 and 51.80 µg N/g soil in June 2003. Both comparisons used ten quadrat composites per arm. Table 1 marks P ≤ 0.05 and P ≤ 0.01, respectively.

## Findings

### F1: Grazed patches at Buck Island Ranch contained more microbial biomass carbon and nitrogen in two surveys

minor / open / confirmed; issue key: buck-island-ranch-soil-microbial-biomass.

On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized semi-native pasture at Buck Island Ranch, Florida, following its winter grazing seasons. Each observation combined twelve soil cores taken to 20 cm depth within a 1 m² bahiagrass quadrat. At each visit, ten quadrats per grazing condition were sampled along transects with 5 m between plot centers. Heavily grazed patches had visibly clipped leaf blades. The comparison pastures had excluded cattle since 1996. All plots were at least 1 m from visible manure. Soil microbial biomass C in grazed and ungrazed patches averaged 292.14 and 209.62 µg C/g soil in June 2002, then 697.91 and 331.73 µg C/g soil in June 2003. Table 1 marks the within-date ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively. Soil microbial biomass N in grazed and ungrazed patches averaged 64.47 and 37.04 µg N/g soil in June 2002, then 104.70 and 51.80 µg N/g soil in June 2003. Both comparisons used ten quadrat composites per arm. Table 1 marks P ≤ 0.05 and P ≤ 0.01, respectively.

## Recommended Actions And Acceptance Checks

### ACT1

Add the repeated Buck Island Ranch comparison of soil microbial carbon and nitrogen pools.

- Confirm the native ranch-soil boundary, pasture identity, two June visits and quadrat sampling hierarchy.
- Read both biomass rows, units and significance levels in Table 1, checking their attribution to the semi-native pasture.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/ranch_soil.yaml; Native identity and source attestation | supports | The GOLD leaf specifies soil on a livestock ranch. Wang and colleagues studied bahiagrass pasture soil on an identified cattle ranch in Highlands County, Florida. The ranch does not identify the subjects underlying the GOLD inventory. |
| E2 | https://doi.org/10.1016/j.soilbio.2005.12.019; Section 2.1, semi-native pasture and the two June field sampling dates | supports | On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized semi-native pasture at Buck Island Ranch, Florida, following its winter grazing seasons. Each observation combined twelve soil cores taken to 20 cm depth within a 1 m² bahiagrass quadrat. |
| E3 | https://doi.org/10.1016/j.soilbio.2005.12.019; Sections 2.1–2.2 and Table 1 footnotes, plot selection and composite samples | supports | At each visit, ten quadrats per grazing condition were sampled along transects with 5 m between plot centers. Heavily grazed patches had visibly clipped leaf blades. The comparison pastures had excluded cattle since 1996. All plots were at least 1 m from visible manure. |
| E4 | https://doi.org/10.1016/j.soilbio.2005.12.019; Table 1, semi-native pasture microbial C row and June comparison labels | supports | Soil microbial biomass C in grazed and ungrazed patches averaged 292.14 and 209.62 µg C/g soil in June 2002, then 697.91 and 331.73 µg C/g soil in June 2003. Table 1 marks the within-date ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively. |
| E5 | https://doi.org/10.1016/j.soilbio.2005.12.019; Table 1, semi-native pasture microbial N row and June comparison labels | supports | Soil microbial biomass N in grazed and ungrazed patches averaged 64.47 and 37.04 µg N/g soil in June 2002, then 104.70 and 51.80 µg N/g soil in June 2003. Both comparisons used ten quadrat composites per arm. Table 1 marks P ≤ 0.05 and P ≤ 0.01, respectively. |

## Limits And Additional Notes

- Grazed patches were selected by visible signs of cattle grazing and compared with patches in ungrazed pasture. Ten quadrat composites per condition are spatial samples at this ranch. The study did not randomly assign ten separate paddocks per condition or establish that the same quadrats were relocated in both years.
- The carbon and nitrogen assays estimate standing microbial biomass pools per gram soil. The study does not assign the pool differences to a specific nutrient source or measure microbial growth rates. Bulk soil moisture differed weakly by grazing condition in June 2003 (P ≤ 0.10).
- The reported comparisons and P values apply within each June survey. The November 2002 samples came from a different, improved pasture. No treatment-by-year test, ranch-wide average or result from that third survey is inferred here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T114723Z-buck-island-ranch-soil-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Grazing history and soil microbial biomass in semi-native pasture at Buck Island
  Ranch
started_at: '2026-12-17T11:44:53.280190Z'
finished_at: '2026-12-17T11:47:23.642926Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the journal Table 1 against Methods, the visible table
    units and existing ranch-soil studies. An independent reader verified the within-date
    comparisons and the spatial unit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In two June surveys at Buck Island Ranch, soil in heavily grazed bahiagrass
  patches contained more microbial biomass carbon and nitrogen than soil from pasture
  where cattle had been excluded since 1996. These are local comparisons among selected
  patches within one ranch.
source:
  git_revision: ae293067598ea62d40c6c9a920f04ddac36d8423
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/ranch_soil.yaml
    sha256: 3076218163f12a89fd4a83b0636b5af0d6405227643cd01edf262c5d2afc07ca
    role: target
  - path: reviews/structured/20261216T010437Z-north-texas-ranch-soil-comparison/review.yaml
    sha256: 6e90316ddd8b5402e048d20f7ed33be8ebd4229a2bb4c362a0218b600f66ca61
    role: context
targets:
- target_id: habitatmech:GOLD.b102e734ce
  label: ranch soil
  path: data/habitats/terrestrial/ranch_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
scope:
  description: Microbial biomass carbon and nitrogen in surface soil sampled after
    winter grazing in semi-native pasture.
  selection: The GOLD leaf specifies soil on a livestock ranch. Wang and colleagues
    studied bahiagrass pasture soil on an identified cattle ranch in Highlands County,
    Florida. The ranch does not identify the subjects underlying the GOLD inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b102e734ce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/ranch_soil.yaml
  locator: Native identity and source attestation
  summary: The GOLD leaf specifies soil on a livestock ranch. Wang and colleagues
    studied bahiagrass pasture soil on an identified cattle ranch in Highlands County,
    Florida. The ranch does not identify the subjects underlying the GOLD inventory.
  snapshot_sha256: 3076218163f12a89fd4a83b0636b5af0d6405227643cd01edf262c5d2afc07ca
  accessed_at: '2026-12-17T11:47:23.642926Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.12.019
  locator: Section 2.1, semi-native pasture and the two June field sampling dates
  summary: On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized
    semi-native pasture at Buck Island Ranch, Florida, following its winter grazing
    seasons. Each observation combined twelve soil cores taken to 20 cm depth within
    a 1 m² bahiagrass quadrat.
  snapshot_sha256: 2c47db4e47b45acc62194a874a8de38ebecb9717f2c0e9a5937c5c3677fc6889
  accessed_at: '2026-12-17T11:47:23.642926Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.12.019
  locator: Sections 2.1–2.2 and Table 1 footnotes, plot selection and composite samples
  summary: At each visit, ten quadrats per grazing condition were sampled along transects
    with 5 m between plot centers. Heavily grazed patches had visibly clipped leaf
    blades. The comparison pastures had excluded cattle since 1996. All plots were
    at least 1 m from visible manure.
  snapshot_sha256: 2c47db4e47b45acc62194a874a8de38ebecb9717f2c0e9a5937c5c3677fc6889
  accessed_at: '2026-12-17T11:47:23.642926Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.12.019
  locator: Table 1, semi-native pasture microbial C row and June comparison labels
  summary: Soil microbial biomass C in grazed and ungrazed patches averaged 292.14
    and 209.62 µg C/g soil in June 2002, then 697.91 and 331.73 µg C/g soil in June
    2003. Table 1 marks the within-date ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively.
  snapshot_sha256: 2c47db4e47b45acc62194a874a8de38ebecb9717f2c0e9a5937c5c3677fc6889
  accessed_at: '2026-12-17T11:47:23.642926Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2005.12.019
  locator: Table 1, semi-native pasture microbial N row and June comparison labels
  summary: Soil microbial biomass N in grazed and ungrazed patches averaged 64.47
    and 37.04 µg N/g soil in June 2002, then 104.70 and 51.80 µg N/g soil in June
    2003. Both comparisons used ten quadrat composites per arm. Table 1 marks P ≤
    0.05 and P ≤ 0.01, respectively.
  snapshot_sha256: 2c47db4e47b45acc62194a874a8de38ebecb9717f2c0e9a5937c5c3677fc6889
  accessed_at: '2026-12-17T11:47:23.642926Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/ranch_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/buck-island-ranch-soil-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/buck-island-ranch-soil-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/buck-island-ranch-soil-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Grazing history and microbial biomass carbon and nitrogen in ranch pasture
    soil
  outcome: supported
  summary: On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized
    semi-native pasture at Buck Island Ranch, Florida, following its winter grazing
    seasons. Each observation combined twelve soil cores taken to 20 cm depth within
    a 1 m² bahiagrass quadrat. At each visit, ten quadrats per grazing condition were
    sampled along transects with 5 m between plot centers. Heavily grazed patches
    had visibly clipped leaf blades. The comparison pastures had excluded cattle since
    1996. All plots were at least 1 m from visible manure. Soil microbial biomass
    C in grazed and ungrazed patches averaged 292.14 and 209.62 µg C/g soil in June
    2002, then 697.91 and 331.73 µg C/g soil in June 2003. Table 1 marks the within-date
    ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively. Soil microbial biomass
    N in grazed and ungrazed patches averaged 64.47 and 37.04 µg N/g soil in June
    2002, then 104.70 and 51.80 µg N/g soil in June 2003. Both comparisons used ten
    quadrat composites per arm. Table 1 marks P ≤ 0.05 and P ≤ 0.01, respectively.
  target_ids:
  - habitatmech:GOLD.b102e734ce
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: buck-island-ranch-soil-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Grazed patches at Buck Island Ranch contained more microbial biomass carbon
    and nitrogen in two surveys
  description: On 6 June 2002 and 3 June 2003, investigators sampled the unfertilized
    semi-native pasture at Buck Island Ranch, Florida, following its winter grazing
    seasons. Each observation combined twelve soil cores taken to 20 cm depth within
    a 1 m² bahiagrass quadrat. At each visit, ten quadrats per grazing condition were
    sampled along transects with 5 m between plot centers. Heavily grazed patches
    had visibly clipped leaf blades. The comparison pastures had excluded cattle since
    1996. All plots were at least 1 m from visible manure. Soil microbial biomass
    C in grazed and ungrazed patches averaged 292.14 and 209.62 µg C/g soil in June
    2002, then 697.91 and 331.73 µg C/g soil in June 2003. Table 1 marks the within-date
    ANOVA comparisons P ≤ 0.05 and P ≤ 0.01, respectively. Soil microbial biomass
    N in grazed and ungrazed patches averaged 64.47 and 37.04 µg N/g soil in June
    2002, then 104.70 and 51.80 µg N/g soil in June 2003. Both comparisons used ten
    quadrat composites per arm. Table 1 marks P ≤ 0.05 and P ≤ 0.01, respectively.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the repeated Buck Island Ranch comparison of soil microbial carbon
    and nitrogen pools.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the native ranch-soil boundary, pasture identity, two June visits and
    quadrat sampling hierarchy.
  - Read both biomass rows, units and significance levels in Table 1, checking their
    attribution to the semi-native pasture.
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
limitations:
- Grazed patches were selected by visible signs of cattle grazing and compared with
  patches in ungrazed pasture. Ten quadrat composites per condition are spatial samples
  at this ranch. The study did not randomly assign ten separate paddocks per condition
  or establish that the same quadrats were relocated in both years.
- The carbon and nitrogen assays estimate standing microbial biomass pools per gram
  soil. The study does not assign the pool differences to a specific nutrient source
  or measure microbial growth rates. Bulk soil moisture differed weakly by grazing
  condition in June 2003 (P ≤ 0.10).
- The reported comparisons and P values apply within each June survey. The November
  2002 samples came from a different, improved pasture. No treatment-by-year test,
  ranch-wide average or result from that third survey is inferred here.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T010437Z-north-texas-ranch-soil-comparison
  relationship: follows_up
```
