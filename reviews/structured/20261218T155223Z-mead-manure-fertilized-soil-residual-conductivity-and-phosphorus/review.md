# Residual soil phosphorus and conductivity after cattle manure application at Mead

- Review: 20261218T155223Z-mead-manure-fertilized-soil-residual-conductivity-and-phosphorus
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T15:49:42.114031Z
- Finished UTC: 2026-12-18T15:52:23.378763Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Four years after the last annual application targeting crop nitrogen demand, the surface soil contained 77.5 mg/kg Bray-1 extractable phosphorus, compared with 49.2 mg/kg in untreated plots. The same pair did not differ by the reported least significant difference at 45–60 cm.

## Scope And Provenance

Noncomposted manure treatments, untreated plots and soil chemistry after applications ceased.

Selection: The frozen GOLD owner is manure-fertilized soil. The field study compared noncomposted beef cattle feedlot manure and untreated plots of Sharpsburg silty clay loam near Mead, Nebraska.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a08283ebd16f4ada5a5f250e498b84a0d0af0e76.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f4b3e65e7c | data/habitats/terrestrial/manure_fertilized.yaml | generated | manure-fertilized soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f4b3e65e7c | The native validation passed. |

## Scientific And Domain Assessments

### Residual soil phosphorus and conductivity after cattle manure application at Mead

evidence: supported. Targets: habitatmech:GOLD.f4b3e65e7c.

The randomized complete-block trial had four field blocks, each with ten treatments. The selected noncomposted manure treatment received annual applications in autumn 1992–1995 to meet crop nitrogen demand. A separate annual arm targeted crop phosphorus demand and received supplemental inorganic nitrogen. Untreated check plots received neither. The investigators sampled the same plots after corn harvest in 1997, 1998 and 1999. Years and depths were repeated observations. Averaged over 1997–1999, electrical conductivity in 1:1 soil/water at 0–15 cm was 0.323 dS/m in plots with prior annual nitrogen-based manure, 0.287 with annual phosphorus-based manure and 0.294 in untreated plots. The nitrogen-based minus untreated difference of 0.029 dS/m exceeds the reported 5% least significant difference of 0.026. At 15–30 cm the means were 0.272, 0.267 and 0.268 dS/m, with overall treatment P = 0.3151. For the annual nitrogen-based, annual phosphorus-based and untreated arms, surface soil pH averaged 6.50, 6.34 and 6.43 over the three seasons. The overall treatment test across all ten arms gave P = 0.0001. Neither annual manure arm differed from untreated soil by the 5% least significant difference of 0.17. At 15–30 cm, the same arm means were 6.33, 6.40 and 6.36, with overall treatment P = 0.2416. The measurements used a 1:1 soil/water ratio. In autumn 1999, four years after the final annual application, surface Bray-1 phosphorus was 77.5, 50.3 and 49.2 mg/kg in the nitrogen-based, phosphorus-based and untreated arms. At 45–60 cm the means were 10.2, 8.8 and 7.3 mg/kg. The nitrogen-based minus untreated difference of 28.3 mg/kg at 0–15 cm exceeds the least significant difference of 25.9. The 2.9 mg/kg difference at 45–60 cm falls below its 3.1 mg/kg threshold. At 60–90 cm the authors report no significant treatment effect. These measurements quantify extractable P in solid soil. The proposed downward transport was inferred from the profiles.

## Findings

### F1: Manure-fertilized soil lacks the post-application residual chemistry measured at Mead

minor / open / confirmed; issue key: mead-manure-fertilized-soil-residual-conductivity-and-phosphorus.

Four years after the last annual application targeting crop nitrogen demand, the surface soil contained 77.5 mg/kg Bray-1 extractable phosphorus, compared with 49.2 mg/kg in untreated plots. The same pair did not differ by the reported least significant difference at 45–60 cm.

## Recommended Actions And Acceptance Checks

### ACT1

Add depth-specific residual phosphorus, conductivity and pH comparisons from the Mead field trial.

- Check field allocation and the last annual manure application.
- Verify the depth-specific conductivity and pH comparisons.
- Compare the phosphorus means with each depth-specific threshold.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/manure_fertilized.yaml; Native GOLD manure-fertilized soil and three earlier graphs | supports | The frozen GOLD owner is manure-fertilized soil. The field study compared noncomposted beef cattle feedlot manure and untreated plots of Sharpsburg silty clay loam near Mead, Nebraska. |
| E2 | https://doi.org/10.2134/agronj2004.4420; Methods pp. 442–443, Table 1 and residual soil sampling | supports | The randomized complete-block trial had four field blocks, each with ten treatments. The selected noncomposted manure treatment received annual applications in autumn 1992–1995 to meet crop nitrogen demand. A separate annual arm targeted crop phosphorus demand and received supplemental inorganic nitrogen. Untreated check plots received neither. The investigators sampled the same plots after corn harvest in 1997, 1998 and 1999. Years and depths were repeated observations. |
| E3 | https://doi.org/10.2134/agronj2004.4420; Tables 4 and 5, pp. 444–445, annual manure and untreated rows, EC column and depth-specific tests | supports | Averaged over 1997–1999, electrical conductivity in 1:1 soil/water at 0–15 cm was 0.323 dS/m in plots with prior annual nitrogen-based manure, 0.287 with annual phosphorus-based manure and 0.294 in untreated plots. The nitrogen-based minus untreated difference of 0.029 dS/m exceeds the reported 5% least significant difference of 0.026. At 15–30 cm the means were 0.272, 0.267 and 0.268 dS/m, with overall treatment P = 0.3151. |
| E4 | https://doi.org/10.2134/agronj2004.4420; Tables 4 and 5, pp. 444–445, same rows, 1:1 soil/water pH and 5% threshold | supports | For the annual nitrogen-based, annual phosphorus-based and untreated arms, surface soil pH averaged 6.50, 6.34 and 6.43 over the three seasons. The overall treatment test across all ten arms gave P = 0.0001. Neither annual manure arm differed from untreated soil by the 5% least significant difference of 0.17. At 15–30 cm, the same arm means were 6.33, 6.40 and 6.36, with overall treatment P = 0.2416. The measurements used a 1:1 soil/water ratio. |
| E5 | https://doi.org/10.2134/agronj2004.4420; Table 7, p. 446, annual manure and check rows, Bray-1 P and depth-specific 5% thresholds | supports | In autumn 1999, four years after the final annual application, surface Bray-1 phosphorus was 77.5, 50.3 and 49.2 mg/kg in the nitrogen-based, phosphorus-based and untreated arms. At 45–60 cm the means were 10.2, 8.8 and 7.3 mg/kg. The nitrogen-based minus untreated difference of 28.3 mg/kg at 0–15 cm exceeds the least significant difference of 25.9. The 2.9 mg/kg difference at 45–60 cm falls below its 3.1 mg/kg threshold. At 60–90 cm the authors report no significant treatment effect. These measurements quantify extractable P in solid soil. The proposed downward transport was inferred from the profiles. |

## Limits And Additional Notes

- The four field blocks were at one Nebraska site. Repeated years and soil depths do not add field replication.
- Manure amounts and supplemental fertilizer varied with the assigned nutrient target. An independent elemental nitrogen or phosphorus effect was not estimated.
- Tables 4 and 5 pool three years for conductivity and pH. Table 7 reports phosphorus in soil only for 1999. Direct water flux and the source of phosphorus at depth were not tested by tracer.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T155223Z-mead-manure-fertilized-soil-residual-conductivity-and-phosphorus
kind: record
repository: CultureBotAI/HabitatMech
title: Residual soil phosphorus and conductivity after cattle manure application at
  Mead
started_at: '2026-12-18T15:49:42.114031Z'
finished_at: '2026-12-18T15:52:23.378763Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original full paper and tables. A second reader verified
    the retained means, test thresholds and field units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Four years after the last annual application targeting crop nitrogen demand,
  the surface soil contained 77.5 mg/kg Bray-1 extractable phosphorus, compared with
  49.2 mg/kg in untreated plots. The same pair did not differ by the reported least
  significant difference at 45–60 cm.
source:
  git_revision: a08283ebd16f4ada5a5f250e498b84a0d0af0e76
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/manure_fertilized.yaml
    sha256: da586c248e5f0b9d1e0015746fe485c752845128dd56bbdfa7ee07dc24039f88
    role: target
  - path: reviews/structured/20261216T170613Z-lethbridge-manured-soil-hydrology/review.yaml
    sha256: ded8b12ae95de33bee003a973cf8894490a7038cbd380add6f43eaa044ac78ce
    role: context
targets:
- target_id: habitatmech:GOLD.f4b3e65e7c
  label: manure-fertilized soil
  path: data/habitats/terrestrial/manure_fertilized.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
scope:
  description: Noncomposted manure treatments, untreated plots and soil chemistry
    after applications ceased.
  selection: The frozen GOLD owner is manure-fertilized soil. The field study compared
    noncomposted beef cattle feedlot manure and untreated plots of Sharpsburg silty
    clay loam near Mead, Nebraska.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f4b3e65e7c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/manure_fertilized.yaml
  locator: Native GOLD manure-fertilized soil and three earlier graphs
  summary: The frozen GOLD owner is manure-fertilized soil. The field study compared
    noncomposted beef cattle feedlot manure and untreated plots of Sharpsburg silty
    clay loam near Mead, Nebraska.
  snapshot_sha256: da586c248e5f0b9d1e0015746fe485c752845128dd56bbdfa7ee07dc24039f88
  accessed_at: '2026-12-18T15:52:23.378763Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2004.4420
  locator: Methods pp. 442–443, Table 1 and residual soil sampling
  summary: The randomized complete-block trial had four field blocks, each with ten
    treatments. The selected noncomposted manure treatment received annual applications
    in autumn 1992–1995 to meet crop nitrogen demand. A separate annual arm targeted
    crop phosphorus demand and received supplemental inorganic nitrogen. Untreated
    check plots received neither. The investigators sampled the same plots after corn
    harvest in 1997, 1998 and 1999. Years and depths were repeated observations.
  snapshot_sha256: bdc009728d65850727e49ffbeb421efef74e8ad5a9a397fd2e20af8d9c275995
  accessed_at: '2026-12-18T15:52:23.378763Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2004.4420
  locator: Tables 4 and 5, pp. 444–445, annual manure and untreated rows, EC column
    and depth-specific tests
  summary: Averaged over 1997–1999, electrical conductivity in 1:1 soil/water at 0–15
    cm was 0.323 dS/m in plots with prior annual nitrogen-based manure, 0.287 with
    annual phosphorus-based manure and 0.294 in untreated plots. The nitrogen-based
    minus untreated difference of 0.029 dS/m exceeds the reported 5% least significant
    difference of 0.026. At 15–30 cm the means were 0.272, 0.267 and 0.268 dS/m, with
    overall treatment P = 0.3151.
  snapshot_sha256: bdc009728d65850727e49ffbeb421efef74e8ad5a9a397fd2e20af8d9c275995
  accessed_at: '2026-12-18T15:52:23.378763Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2004.4420
  locator: Tables 4 and 5, pp. 444–445, same rows, 1:1 soil/water pH and 5% threshold
  summary: For the annual nitrogen-based, annual phosphorus-based and untreated arms,
    surface soil pH averaged 6.50, 6.34 and 6.43 over the three seasons. The overall
    treatment test across all ten arms gave P = 0.0001. Neither annual manure arm
    differed from untreated soil by the 5% least significant difference of 0.17. At
    15–30 cm, the same arm means were 6.33, 6.40 and 6.36, with overall treatment
    P = 0.2416. The measurements used a 1:1 soil/water ratio.
  snapshot_sha256: bdc009728d65850727e49ffbeb421efef74e8ad5a9a397fd2e20af8d9c275995
  accessed_at: '2026-12-18T15:52:23.378763Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.2134/agronj2004.4420
  locator: Table 7, p. 446, annual manure and check rows, Bray-1 P and depth-specific
    5% thresholds
  summary: In autumn 1999, four years after the final annual application, surface
    Bray-1 phosphorus was 77.5, 50.3 and 49.2 mg/kg in the nitrogen-based, phosphorus-based
    and untreated arms. At 45–60 cm the means were 10.2, 8.8 and 7.3 mg/kg. The nitrogen-based
    minus untreated difference of 28.3 mg/kg at 0–15 cm exceeds the least significant
    difference of 25.9. The 2.9 mg/kg difference at 45–60 cm falls below its 3.1 mg/kg
    threshold. At 60–90 cm the authors report no significant treatment effect. These
    measurements quantify extractable P in solid soil. The proposed downward transport
    was inferred from the profiles.
  snapshot_sha256: bdc009728d65850727e49ffbeb421efef74e8ad5a9a397fd2e20af8d9c275995
  accessed_at: '2026-12-18T15:52:23.378763Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/manure_fertilized.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mead-manure-fertilized-soil-residual-conductivity-and-phosphorus/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mead-manure-fertilized-soil-residual-conductivity-and-phosphorus/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/mead-manure-fertilized-soil-residual-conductivity-and-phosphorus/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Residual soil phosphorus and conductivity after cattle manure application
    at Mead
  outcome: supported
  summary: The randomized complete-block trial had four field blocks, each with ten
    treatments. The selected noncomposted manure treatment received annual applications
    in autumn 1992–1995 to meet crop nitrogen demand. A separate annual arm targeted
    crop phosphorus demand and received supplemental inorganic nitrogen. Untreated
    check plots received neither. The investigators sampled the same plots after corn
    harvest in 1997, 1998 and 1999. Years and depths were repeated observations. Averaged
    over 1997–1999, electrical conductivity in 1:1 soil/water at 0–15 cm was 0.323
    dS/m in plots with prior annual nitrogen-based manure, 0.287 with annual phosphorus-based
    manure and 0.294 in untreated plots. The nitrogen-based minus untreated difference
    of 0.029 dS/m exceeds the reported 5% least significant difference of 0.026. At
    15–30 cm the means were 0.272, 0.267 and 0.268 dS/m, with overall treatment P
    = 0.3151. For the annual nitrogen-based, annual phosphorus-based and untreated
    arms, surface soil pH averaged 6.50, 6.34 and 6.43 over the three seasons. The
    overall treatment test across all ten arms gave P = 0.0001. Neither annual manure
    arm differed from untreated soil by the 5% least significant difference of 0.17.
    At 15–30 cm, the same arm means were 6.33, 6.40 and 6.36, with overall treatment
    P = 0.2416. The measurements used a 1:1 soil/water ratio. In autumn 1999, four
    years after the final annual application, surface Bray-1 phosphorus was 77.5,
    50.3 and 49.2 mg/kg in the nitrogen-based, phosphorus-based and untreated arms.
    At 45–60 cm the means were 10.2, 8.8 and 7.3 mg/kg. The nitrogen-based minus untreated
    difference of 28.3 mg/kg at 0–15 cm exceeds the least significant difference of
    25.9. The 2.9 mg/kg difference at 45–60 cm falls below its 3.1 mg/kg threshold.
    At 60–90 cm the authors report no significant treatment effect. These measurements
    quantify extractable P in solid soil. The proposed downward transport was inferred
    from the profiles.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: mead-manure-fertilized-soil-residual-conductivity-and-phosphorus
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Manure-fertilized soil lacks the post-application residual chemistry measured
    at Mead
  description: Four years after the last annual application targeting crop nitrogen
    demand, the surface soil contained 77.5 mg/kg Bray-1 extractable phosphorus, compared
    with 49.2 mg/kg in untreated plots. The same pair did not differ by the reported
    least significant difference at 45–60 cm.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add depth-specific residual phosphorus, conductivity and pH comparisons
    from the Mead field trial.
  finding_ids:
  - F1
  acceptance_checks:
  - Check field allocation and the last annual manure application.
  - Verify the depth-specific conductivity and pH comparisons.
  - Compare the phosphorus means with each depth-specific threshold.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
limitations:
- The four field blocks were at one Nebraska site. Repeated years and soil depths
  do not add field replication.
- Manure amounts and supplemental fertilizer varied with the assigned nutrient target.
  An independent elemental nitrogen or phosphorus effect was not estimated.
- Tables 4 and 5 pool three years for conductivity and pH. Table 7 reports phosphorus
  in soil only for 1999. Direct water flux and the source of phosphorus at depth were
  not tested by tracer.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T170613Z-lethbridge-manured-soil-hydrology
  relationship: Lethbridge concerns water infiltration and storage under long-term
    manure application. Mead concerns residual chemistry after applications ceased.
```
