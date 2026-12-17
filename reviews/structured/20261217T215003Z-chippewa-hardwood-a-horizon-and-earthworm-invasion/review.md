# Mineral A-horizon thickness, density and organic matter across four earthworm invasion fronts

- Review: 20261217T215003Z-chippewa-hardwood-a-horizon-and-earthworm-invasion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T21:48:43.148327Z
- Finished UTC: 2026-12-17T21:50:03.759169Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A horizons were generally thicker where local earthworm biomass was greater. Dry bulk density tracked biomass at two stands. Organic matter percentage declined across the biomass gradient, while the estimated amount per ground area increased.

## Scope And Provenance

Four cold-temperate, sugar-maple-dominated hardwood stands on silty clay loam near Leech Lake in Chippewa National Forest, Minnesota, each contained a natural earthworm invasion front. The investigators identified the mineral A horizon in field cores.

Selection: GOLD 6008 describes a temperate forest A horizon or topsoil and carries no native occurrence count. The Minnesota field cores are an independently documented example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field liming.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 31f876d1d6486d3d1b62545de53c02e62973f217.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.673a4b9b7b | data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml | generated | temperate forest soil A horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.673a4b9b7b | The native validation passed. |

## Scientific And Domain Assessments

### Earthworm biomass and physical properties of the mineral A horizon

evidence: supported. Targets: habitatmech:GOLD.673a4b9b7b.

Three transects of 15 locations ran across a selected forest-floor transition in each stand. The exposure was local mean total earthworm biomass from surveys in autumn 1999 and 2000, in grams ash-free dry mass per square metre. Positions and stands supplied an observational comparison. A horizons were generally thicker at positions with greater local earthworm biomass in both years. Cores provided 96 thickness observations in 1999 and 179 in 2000. The biomass term had P&lt;0.0001 in each year. Both full models had R²=0.53 and a significant site-by-biomass interaction (Table 2). Figure 4 shows the 1999 relationships. A-horizon dry bulk density ranged from 0.15 to 1.1 g/cm³ in 105 samples in 2000. Density increased with earthworm biomass overall (P&lt;0.0001, full-model R²=0.45). Figure 3 shows positive associations at Ottertail (n=24, R²=0.58, P&lt;0.0001) and Section 19 (n=27, R²=0.17, P=0.03). No association was detected at Blackduck or Two Points (n=27 each). The 93 A-horizon samples analyzed by loss on ignition in 1999 contained 11–54% organic matter by mass. This percentage declined with increasing local earthworm biomass (P=0.01, full-model R²=0.23). The calculated amount of organic matter per ground area in the A horizon increased with local earthworm biomass (P=0.007, full-model R²=0.40). It combines horizon thickness, dry bulk density and organic matter percentage. The paper prints an anomalous areal mass unit, so only the direction and model are reported.

## Findings

### F1: Field evidence about earthworm biomass and A-horizon morphology is missing

minor / open / confirmed; issue key: chippewa-hardwood-a-horizon-and-earthworm-invasion.

A horizons were generally thicker where local earthworm biomass was greater. Dry bulk density tracked biomass at two stands. Organic matter percentage declined across the biomass gradient, while the estimated amount per ground area increased.

## Recommended Actions And Acceptance Checks

### ACT1

Append spatial A-horizon comparisons from the four forest stands.

- Verify stand identity, horizon sampling and the two-year biomass exposure.
- Check the two positive density associations and two undetected relationships.
- Distinguish organic matter percentage from calculated amount per area and preserve both previous studies.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.673a4b9b7b; GOLD 6008 temperate forest mineral A horizon, with two existing graphs. | supports | GOLD 6008 describes a temperate forest A horizon or topsoil and carries no native occurrence count. The Minnesota field cores are an independently documented example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field liming. |
| E2 | DOI:10.1007/s10021-005-0066-x; Hale et al. (2005), pp. 913–918, Table 2 and Figures 1, 3 and 4. | supports | Three transects of 15 locations ran across a selected forest-floor transition in each stand. The exposure was local mean total earthworm biomass from surveys in autumn 1999 and 2000, in grams ash-free dry mass per square metre. Positions and stands supplied an observational comparison. A horizons were generally thicker at positions with greater local earthworm biomass in both years. Cores provided 96 thickness observations in 1999 and 179 in 2000. The biomass term had P&lt;0.0001 in each year. Both full models had R²=0.53 and a significant site-by-biomass interaction (Table 2). Figure 4 shows the 1999 relationships. A-horizon dry bulk density ranged from 0.15 to 1.1 g/cm³ in 105 samples in 2000. Density increased with earthworm biomass overall (P&lt;0.0001, full-model R²=0.45). Figure 3 shows positive associations at Ottertail (n=24, R²=0.58, P&lt;0.0001) and Section 19 (n=27, R²=0.17, P=0.03). No association was detected at Blackduck or Two Points (n=27 each). The 93 A-horizon samples analyzed by loss on ignition in 1999 contained 11–54% organic matter by mass. This percentage declined with increasing local earthworm biomass (P=0.01, full-model R²=0.23). The calculated amount of organic matter per ground area in the A horizon increased with local earthworm biomass (P=0.007, full-model R²=0.40). It combines horizon thickness, dry bulk density and organic matter percentage. The paper prints an anomalous areal mass unit, so only the direction and model are reported. |
| E3 | reviews/structured/20261216T094812Z-allegheny-temperate-a-horizon-liming/review.yaml; Allegheny mineral A-horizon field liming and the earlier Steigerwald assay. | supports | GOLD 6008 describes a temperate forest A horizon or topsoil and carries no native occurrence count. The Minnesota field cores are an independently documented example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field liming. |

## Limits And Additional Notes

- The predictor is local, two-year mean biomass along four natural invasion fronts. Core sampling coverage varied by year. The observational design cannot isolate a treatment effect, a specific earthworm species or direct carbon transfer.
- Reported model R² values include site effects. The calculated A-horizon organic matter amount gives no whole-profile carbon budget.
- GOLD 6008 describes a temperate forest A horizon or topsoil and carries no native occurrence count. The Minnesota field cores are an independently documented example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field liming.
- The University of Minnesota investigator collection supplied the journal PDF. The original, its text, the figure rendering and local readings remain in the private case. Only public bibliographic metadata is eligible for library registration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T215003Z-chippewa-hardwood-a-horizon-and-earthworm-invasion
kind: record
repository: CultureBotAI/HabitatMech
title: Mineral A-horizon thickness, density and organic matter across four earthworm
  invasion fronts
started_at: '2026-12-17T21:48:43.148327Z'
finished_at: '2026-12-17T21:50:03.759169Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers checked the original field sampling, Table 2 multiple
    regressions and Figure 3 site-specific results.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A horizons were generally thicker where local earthworm biomass was greater.
  Dry bulk density tracked biomass at two stands. Organic matter percentage declined
  across the biomass gradient, while the estimated amount per ground area increased.
source:
  git_revision: 31f876d1d6486d3d1b62545de53c02e62973f217
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
    sha256: 07a0dc056e83c2fa0b06c5847f8e18637dfa929f503db25ff35a1963fbb69476
    role: target
  - path: reviews/structured/20261211T151057Z-temperate-tropical-forest-a-horizon-experiments/review.yaml
    sha256: dcc3a6537b4f4993ac47518cac24cbbdc66a76c8c5470a131b206aec00d9c03a
    role: context
  - path: reviews/structured/20261216T094812Z-allegheny-temperate-a-horizon-liming/review.yaml
    sha256: a114c7eb044b3f17232e9bcff47395ae6261d5a7ab4984b22e8b0266de64e6c7
    role: context
targets:
- target_id: habitatmech:GOLD.673a4b9b7b
  label: temperate forest soil A horizon
  path: data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
scope:
  description: Four cold-temperate, sugar-maple-dominated hardwood stands on silty
    clay loam near Leech Lake in Chippewa National Forest, Minnesota, each contained
    a natural earthworm invasion front. The investigators identified the mineral A
    horizon in field cores.
  selection: GOLD 6008 describes a temperate forest A horizon or topsoil and carries
    no native occurrence count. The Minnesota field cores are an independently documented
    example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field
    liming.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.673a4b9b7b
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.673a4b9b7b
  locator: GOLD 6008 temperate forest mineral A horizon, with two existing graphs.
  summary: GOLD 6008 describes a temperate forest A horizon or topsoil and carries
    no native occurrence count. The Minnesota field cores are an independently documented
    example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field
    liming.
  snapshot_sha256: 07a0dc056e83c2fa0b06c5847f8e18637dfa929f503db25ff35a1963fbb69476
  accessed_at: '2026-12-17T21:50:03.759169Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1007/s10021-005-0066-x
  locator: Hale et al. (2005), pp. 913–918, Table 2 and Figures 1, 3 and 4.
  summary: Three transects of 15 locations ran across a selected forest-floor transition
    in each stand. The exposure was local mean total earthworm biomass from surveys
    in autumn 1999 and 2000, in grams ash-free dry mass per square metre. Positions
    and stands supplied an observational comparison. A horizons were generally thicker
    at positions with greater local earthworm biomass in both years. Cores provided
    96 thickness observations in 1999 and 179 in 2000. The biomass term had P<0.0001
    in each year. Both full models had R²=0.53 and a significant site-by-biomass interaction
    (Table 2). Figure 4 shows the 1999 relationships. A-horizon dry bulk density ranged
    from 0.15 to 1.1 g/cm³ in 105 samples in 2000. Density increased with earthworm
    biomass overall (P<0.0001, full-model R²=0.45). Figure 3 shows positive associations
    at Ottertail (n=24, R²=0.58, P<0.0001) and Section 19 (n=27, R²=0.17, P=0.03).
    No association was detected at Blackduck or Two Points (n=27 each). The 93 A-horizon
    samples analyzed by loss on ignition in 1999 contained 11–54% organic matter by
    mass. This percentage declined with increasing local earthworm biomass (P=0.01,
    full-model R²=0.23). The calculated amount of organic matter per ground area in
    the A horizon increased with local earthworm biomass (P=0.007, full-model R²=0.40).
    It combines horizon thickness, dry bulk density and organic matter percentage.
    The paper prints an anomalous areal mass unit, so only the direction and model
    are reported.
  snapshot_sha256: 7ac37c43f9a20240a66c3a00b8a68738fe72d4ec8595f8a64d8cb78185c66fc6
  accessed_at: '2026-12-17T21:50:03.759169Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261216T094812Z-allegheny-temperate-a-horizon-liming/review.yaml
  locator: Allegheny mineral A-horizon field liming and the earlier Steigerwald assay.
  summary: GOLD 6008 describes a temperate forest A horizon or topsoil and carries
    no native occurrence count. The Minnesota field cores are an independently documented
    example. Previous graphs cover a Steigerwald inhibitor assay and Allegheny field
    liming.
  snapshot_sha256: a114c7eb044b3f17232e9bcff47395ae6261d5a7ab4984b22e8b0266de64e6c7
  accessed_at: '2026-12-17T21:50:03.759169Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil_a_horizon.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chippewa-hardwood-a-horizon-and-earthworm-invasion/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chippewa-hardwood-a-horizon-and-earthworm-invasion/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/chippewa-hardwood-a-horizon-and-earthworm-invasion/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Earthworm biomass and physical properties of the mineral A horizon
  outcome: supported
  summary: Three transects of 15 locations ran across a selected forest-floor transition
    in each stand. The exposure was local mean total earthworm biomass from surveys
    in autumn 1999 and 2000, in grams ash-free dry mass per square metre. Positions
    and stands supplied an observational comparison. A horizons were generally thicker
    at positions with greater local earthworm biomass in both years. Cores provided
    96 thickness observations in 1999 and 179 in 2000. The biomass term had P<0.0001
    in each year. Both full models had R²=0.53 and a significant site-by-biomass interaction
    (Table 2). Figure 4 shows the 1999 relationships. A-horizon dry bulk density ranged
    from 0.15 to 1.1 g/cm³ in 105 samples in 2000. Density increased with earthworm
    biomass overall (P<0.0001, full-model R²=0.45). Figure 3 shows positive associations
    at Ottertail (n=24, R²=0.58, P<0.0001) and Section 19 (n=27, R²=0.17, P=0.03).
    No association was detected at Blackduck or Two Points (n=27 each). The 93 A-horizon
    samples analyzed by loss on ignition in 1999 contained 11–54% organic matter by
    mass. This percentage declined with increasing local earthworm biomass (P=0.01,
    full-model R²=0.23). The calculated amount of organic matter per ground area in
    the A horizon increased with local earthworm biomass (P=0.007, full-model R²=0.40).
    It combines horizon thickness, dry bulk density and organic matter percentage.
    The paper prints an anomalous areal mass unit, so only the direction and model
    are reported.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: chippewa-hardwood-a-horizon-and-earthworm-invasion
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Field evidence about earthworm biomass and A-horizon morphology is missing
  description: A horizons were generally thicker where local earthworm biomass was
    greater. Dry bulk density tracked biomass at two stands. Organic matter percentage
    declined across the biomass gradient, while the estimated amount per ground area
    increased.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append spatial A-horizon comparisons from the four forest stands.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify stand identity, horizon sampling and the two-year biomass exposure.
  - Check the two positive density associations and two undetected relationships.
  - Distinguish organic matter percentage from calculated amount per area and preserve
    both previous studies.
  target_ids:
  - habitatmech:GOLD.673a4b9b7b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil_a_horizon.yaml
    role: Authoritative study graph
limitations:
- The predictor is local, two-year mean biomass along four natural invasion fronts.
  Core sampling coverage varied by year. The observational design cannot isolate a
  treatment effect, a specific earthworm species or direct carbon transfer.
- Reported model R² values include site effects. The calculated A-horizon organic
  matter amount gives no whole-profile carbon budget.
- GOLD 6008 describes a temperate forest A horizon or topsoil and carries no native
  occurrence count. The Minnesota field cores are an independently documented example.
  Previous graphs cover a Steigerwald inhibitor assay and Allegheny field liming.
- The University of Minnesota investigator collection supplied the journal PDF. The
  original, its text, the figure rendering and local readings remain in the private
  case. Only public bibliographic metadata is eligible for library registration.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T094812Z-allegheny-temperate-a-horizon-liming
  relationship: Follows the Allegheny liming review and retains the separate Steigerwald
    inhibitor assay.
```
