# Ground chalk changes pH and exchangeable calcium and aluminium in Woburn farm topsoil

- Review: 20261218T024605Z-woburn-farm-soil-chalk-and-cations
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T02:44:04.841782Z
- Finished UTC: 2026-12-18T02:46:05.830365Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ground chalk raised the measured pH and exchangeable calcium of arable topsoil at Woburn. At the two higher chalk rates, none of the eight plot samples in either group had exchangeable aluminium at or above the archive’s detection limit.

## Scope And Provenance

In Stackyard Field at Woburn Experimental Farm, England, the investigators sampled the 0–23 cm plough layer of sandy arable soil under spring barley on 15 September 1967.

Selection: GOLD reports 113 organism assertions and PREGO 461 taxon assertions for this native farm-soil class. Woburn is an independently documented arable-soil example. Prior studies cover nitrogen pools, experimental rain exclusion, field traffic and an in-ground vegetable garden.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fc6bbaac5a9dbdef58c08f31e4a39c3d6db999d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005749 | The native validation passed. |
| overlay | passed | True | ENVO:00005749 | The native validation passed. |
| strict | passed | True | ENVO:00005749 | The native validation passed. |

## Scientific And Domain Assessments

### Randomized field liming, archived soil cation reassays and analytical limits

evidence: supported. Targets: ENVO:00005749.

The 32 whole plots formed a randomized 4 × 2 × 2 factorial in two blocks, with four chalk levels, two phosphate levels and two potassium levels. Cumulative chalk by sampling was 0, 5, 12 or 19 t CaCO₃/ha. Each lime mean summarizes eight plots, two per P × K combination. Twelve to twenty cores per plot supplied one composite sample. At 0, 5, 12 and 19 t CaCO₃/ha the arithmetic means of the eight plot pH readings were 5.025, 6.2625, 7.2125 and 7.525. Soil pH was measured in a 1:2.5 soil-to-water suspension. Using the same four lime levels and plot identities, the 2019 ammonium-nitrate reanalysis of archived topsoil gave mean exchangeable calcium of 836.5, 1,224.9, 1,529.6 and 1,819.0 mg/kg dry soil. The original archive also contains a separate ammonium-acetate assay. At or above the 0.330 mg Al/kg dry soil detection limit, the counts from the ammonium-nitrate extracts were 8, 7, 0 and 0 plots out of eight at the four respective chalk levels. Unlimed values ranged from 13.818 to 31.311 mg/kg. The archive replaces negative instrumental estimates with zero. Holland et al. Table 2 reports a 1967 omnibus lime effect of P&lt;0.001 for pH, Ca and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime interactions were P&lt;0.001 for pH and Ca and P=0.663 for Al. The site-specific marginal means and detection counts were calculated from the Woburn datasets.

## Findings

### F1: The farm-soil record lacks a direct measured liming response

minor / open / confirmed; issue key: woburn-farm-soil-chalk-and-cations.

Ground chalk raised the measured pH and exchangeable calcium of arable topsoil at Woburn. At the two higher chalk rates, none of the eight plot samples in either group had exchangeable aluminium at or above the archive’s detection limit.

## Recommended Actions And Acceptance Checks

### ACT1

Append the Woburn field experiment with separate descriptions of field sampling and archived cation reanalysis.

- Match the same 32 topsoil plots across the two named datasets.
- Verify chalk units, soil pH, ammonium-nitrate-extractable cation units and the blank-based detection limit.
- Preserve all four graphs and keep the two-site significance tests separate from the Woburn means.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/farm_soil.yaml; Native farm soil and four previous study graphs. | supports | GOLD reports 113 organism assertions and PREGO 461 taxon assertions for this native farm-soil class. Woburn is an independently documented arable-soil example. Prior studies cover nitrogen pools, experimental rain exclusion, field traffic and an in-ground vegetable garden. |
| E2 | DOI:10.23637/wcs10-soil-02; Glendining et al. (2024), 02-WLTLSOIL soil_data.csv, Woburn 0–23 cm plots collected 15 September 1967. | supports | In Stackyard Field at Woburn Experimental Farm, England, the investigators sampled the 0–23 cm plough layer of sandy arable soil under spring barley on 15 September 1967. The 32 whole plots formed a randomized 4 × 2 × 2 factorial in two blocks, with four chalk levels, two phosphate levels and two potassium levels. Cumulative chalk by sampling was 0, 5, 12 or 19 t CaCO₃/ha. Each lime mean summarizes eight plots, two per P × K combination. Twelve to twenty cores per plot supplied one composite sample. At 0, 5, 12 and 19 t CaCO₃/ha the arithmetic means of the eight plot pH readings were 5.025, 6.2625, 7.2125 and 7.525. Soil pH was measured in a 1:2.5 soil-to-water suspension. |
| E3 | DOI:10.23637/wsc10-wltlcation-01; Thomas et al. (2023), 01-WLTLCATION soil_data.csv, detection_limit_data.csv and README. | supports | Using the same four lime levels and plot identities, the 2019 ammonium-nitrate reanalysis of archived topsoil gave mean exchangeable calcium of 836.5, 1,224.9, 1,529.6 and 1,819.0 mg/kg dry soil. The original archive also contains a separate ammonium-acetate assay. At or above the 0.330 mg Al/kg dry soil detection limit, the counts from the ammonium-nitrate extracts were 8, 7, 0 and 0 plots out of eight at the four respective chalk levels. Unlimed values ranged from 13.818 to 31.311 mg/kg. The archive replaces negative instrumental estimates with zero. |
| E4 | DOI:10.1007/s10705-020-10117-2; Holland et al. (2021), 1967 sites-and-lime model, Table 2. | supports | Holland et al. Table 2 reports a 1967 omnibus lime effect of P&lt;0.001 for pH, Ca and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime interactions were P&lt;0.001 for pH and Ca and P=0.663 for Al. The site-specific marginal means and detection counts were calculated from the Woburn datasets. |
| E5 | reviews/structured/20261217T060706Z-urbana-farm-soil-amendment-and-infiltration/review.yaml; Urbana field amendment and four retained graphs. | supports | GOLD reports 113 organism assertions and PREGO 461 taxon assertions for this native farm-soil class. Woburn is an independently documented arable-soil example. Prior studies cover nitrogen pools, experimental rain exclusion, field traffic and an in-ground vegetable garden. |

## Limits And Additional Notes

- Holland et al. Table 2 reports a 1967 omnibus lime effect of P&lt;0.001 for pH, Ca and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime interactions were P&lt;0.001 for pH and Ca and P=0.663 for Al. The site-specific marginal means and detection counts were calculated from the Woburn datasets.
- Glendining, M., Holland, J., McGrath, S., Goulding, K. (2024), Woburn long-term liming experiment soil chemical properties 1962–1996, Electronic Rothamsted Archive, Rothamsted Research, Harpenden, UK, DOI 10.23637/wcs10-soil-02. Thomas, C., Holland, J., Glendining, M., Haefele, S. (2023), Woburn long-term liming experiment exchangeable cations re-analysed, same archive, DOI 10.23637/wsc10-wltlcation-01. Rothamsted Research distributes both datasets under CC BY 4.0. The Holland et al. paper also carries CC BY 4.0. Treatment summaries and detection counts are curator calculations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T024605Z-woburn-farm-soil-chalk-and-cations
kind: record
repository: CultureBotAI/HabitatMech
title: Ground chalk changes pH and exchangeable calcium and aluminium in Woburn farm
  topsoil
started_at: '2026-12-18T02:44:04.841782Z'
finished_at: '2026-12-18T02:46:05.830365Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked field allocation, the archive detection
    limit, and the two-site model. The original plot identifiers were independently
    joined across the two archives.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ground chalk raised the measured pH and exchangeable calcium of arable topsoil
  at Woburn. At the two higher chalk rates, none of the eight plot samples in either
  group had exchangeable aluminium at or above the archive’s detection limit.
source:
  git_revision: fc6bbaac5a9dbdef58c08f31e4a39c3d6db999d4
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: 2292c5dc93fc20da557d3b6087a8e95de884b524c1f90f9cb789c93c59c5cf04
    role: target
  - path: reviews/structured/20261217T060706Z-urbana-farm-soil-amendment-and-infiltration/review.yaml
    sha256: 75639461f81af67fdcb3484262c3fc0360ece32f81d744f1b00b0bdb36c9d926
    role: context
targets:
- target_id: ENVO:00005749
  label: farm soil
  path: data/habitats/terrestrial/farm_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
scope:
  description: In Stackyard Field at Woburn Experimental Farm, England, the investigators
    sampled the 0–23 cm plough layer of sandy arable soil under spring barley on 15
    September 1967.
  selection: GOLD reports 113 organism assertions and PREGO 461 taxon assertions for
    this native farm-soil class. Woburn is an independently documented arable-soil
    example. Prior studies cover nitrogen pools, experimental rain exclusion, field
    traffic and an in-ground vegetable garden.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005749
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/farm_soil.yaml
  locator: Native farm soil and four previous study graphs.
  summary: GOLD reports 113 organism assertions and PREGO 461 taxon assertions for
    this native farm-soil class. Woburn is an independently documented arable-soil
    example. Prior studies cover nitrogen pools, experimental rain exclusion, field
    traffic and an in-ground vegetable garden.
  snapshot_sha256: 2292c5dc93fc20da557d3b6087a8e95de884b524c1f90f9cb789c93c59c5cf04
  accessed_at: '2026-12-18T02:46:05.830365Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.23637/wcs10-soil-02
  locator: Glendining et al. (2024), 02-WLTLSOIL soil_data.csv, Woburn 0–23 cm plots
    collected 15 September 1967.
  summary: In Stackyard Field at Woburn Experimental Farm, England, the investigators
    sampled the 0–23 cm plough layer of sandy arable soil under spring barley on 15
    September 1967. The 32 whole plots formed a randomized 4 × 2 × 2 factorial in
    two blocks, with four chalk levels, two phosphate levels and two potassium levels.
    Cumulative chalk by sampling was 0, 5, 12 or 19 t CaCO₃/ha. Each lime mean summarizes
    eight plots, two per P × K combination. Twelve to twenty cores per plot supplied
    one composite sample. At 0, 5, 12 and 19 t CaCO₃/ha the arithmetic means of the
    eight plot pH readings were 5.025, 6.2625, 7.2125 and 7.525. Soil pH was measured
    in a 1:2.5 soil-to-water suspension.
  snapshot_sha256: ef530f3321019d6437297ecd102b1563d7e8d639c37bfc8ee4e2e7c14c94322e
  accessed_at: '2026-12-18T02:46:05.830365Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.23637/wsc10-wltlcation-01
  locator: Thomas et al. (2023), 01-WLTLCATION soil_data.csv, detection_limit_data.csv
    and README.
  summary: Using the same four lime levels and plot identities, the 2019 ammonium-nitrate
    reanalysis of archived topsoil gave mean exchangeable calcium of 836.5, 1,224.9,
    1,529.6 and 1,819.0 mg/kg dry soil. The original archive also contains a separate
    ammonium-acetate assay. At or above the 0.330 mg Al/kg dry soil detection limit,
    the counts from the ammonium-nitrate extracts were 8, 7, 0 and 0 plots out of
    eight at the four respective chalk levels. Unlimed values ranged from 13.818 to
    31.311 mg/kg. The archive replaces negative instrumental estimates with zero.
  snapshot_sha256: dceec607c39ff8b3bb00ff5ee4484c3d1b21cf60e38e346e1b2c4d4236bcdee1
  accessed_at: '2026-12-18T02:46:05.830365Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.1007/s10705-020-10117-2
  locator: Holland et al. (2021), 1967 sites-and-lime model, Table 2.
  summary: Holland et al. Table 2 reports a 1967 omnibus lime effect of P<0.001 for
    pH, Ca and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime interactions
    were P<0.001 for pH and Ca and P=0.663 for Al. The site-specific marginal means
    and detection counts were calculated from the Woburn datasets.
  snapshot_sha256: 72a0ec012f0f996a52035c6fce63f142f5d221a49338867ad7eb43dc932ab358
  accessed_at: '2026-12-18T02:46:05.830365Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261217T060706Z-urbana-farm-soil-amendment-and-infiltration/review.yaml
  locator: Urbana field amendment and four retained graphs.
  summary: GOLD reports 113 organism assertions and PREGO 461 taxon assertions for
    this native farm-soil class. Woburn is an independently documented arable-soil
    example. Prior studies cover nitrogen pools, experimental rain exclusion, field
    traffic and an in-ground vegetable garden.
  snapshot_sha256: 75639461f81af67fdcb3484262c3fc0360ece32f81d744f1b00b0bdb36c9d926
  accessed_at: '2026-12-18T02:46:05.830365Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/farm_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/woburn-farm-soil-chalk-and-cations/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/woburn-farm-soil-chalk-and-cations/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/woburn-farm-soil-chalk-and-cations/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005749
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Randomized field liming, archived soil cation reassays and analytical limits
  outcome: supported
  summary: The 32 whole plots formed a randomized 4 × 2 × 2 factorial in two blocks,
    with four chalk levels, two phosphate levels and two potassium levels. Cumulative
    chalk by sampling was 0, 5, 12 or 19 t CaCO₃/ha. Each lime mean summarizes eight
    plots, two per P × K combination. Twelve to twenty cores per plot supplied one
    composite sample. At 0, 5, 12 and 19 t CaCO₃/ha the arithmetic means of the eight
    plot pH readings were 5.025, 6.2625, 7.2125 and 7.525. Soil pH was measured in
    a 1:2.5 soil-to-water suspension. Using the same four lime levels and plot identities,
    the 2019 ammonium-nitrate reanalysis of archived topsoil gave mean exchangeable
    calcium of 836.5, 1,224.9, 1,529.6 and 1,819.0 mg/kg dry soil. The original archive
    also contains a separate ammonium-acetate assay. At or above the 0.330 mg Al/kg
    dry soil detection limit, the counts from the ammonium-nitrate extracts were 8,
    7, 0 and 0 plots out of eight at the four respective chalk levels. Unlimed values
    ranged from 13.818 to 31.311 mg/kg. The archive replaces negative instrumental
    estimates with zero. Holland et al. Table 2 reports a 1967 omnibus lime effect
    of P<0.001 for pH, Ca and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime
    interactions were P<0.001 for pH and Ca and P=0.663 for Al. The site-specific
    marginal means and detection counts were calculated from the Woburn datasets.
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: woburn-farm-soil-chalk-and-cations
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The farm-soil record lacks a direct measured liming response
  description: Ground chalk raised the measured pH and exchangeable calcium of arable
    topsoil at Woburn. At the two higher chalk rates, none of the eight plot samples
    in either group had exchangeable aluminium at or above the archive’s detection
    limit.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the Woburn field experiment with separate descriptions of field
    sampling and archived cation reanalysis.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the same 32 topsoil plots across the two named datasets.
  - Verify chalk units, soil pH, ammonium-nitrate-extractable cation units and the
    blank-based detection limit.
  - Preserve all four graphs and keep the two-site significance tests separate from
    the Woburn means.
  target_ids:
  - ENVO:00005749
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Authoritative study graph
limitations:
- Holland et al. Table 2 reports a 1967 omnibus lime effect of P<0.001 for pH, Ca
  and Al in the joint analysis of Woburn and Rothamsted. Site-by-lime interactions
  were P<0.001 for pH and Ca and P=0.663 for Al. The site-specific marginal means
  and detection counts were calculated from the Woburn datasets.
- Glendining, M., Holland, J., McGrath, S., Goulding, K. (2024), Woburn long-term
  liming experiment soil chemical properties 1962–1996, Electronic Rothamsted Archive,
  Rothamsted Research, Harpenden, UK, DOI 10.23637/wcs10-soil-02. Thomas, C., Holland,
  J., Glendining, M., Haefele, S. (2023), Woburn long-term liming experiment exchangeable
  cations re-analysed, same archive, DOI 10.23637/wsc10-wltlcation-01. Rothamsted
  Research distributes both datasets under CC BY 4.0. The Holland et al. paper also
  carries CC BY 4.0. Treatment summaries and detection counts are curator calculations.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T060706Z-urbana-farm-soil-amendment-and-infiltration
  relationship: Preserves the Urbana experiment and three preceding farm-soil studies.
```
