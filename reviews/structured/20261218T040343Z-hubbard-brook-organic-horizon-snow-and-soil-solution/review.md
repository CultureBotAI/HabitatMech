# Winter snow removal changes nitrate and acid-neutralizing capacity in Hubbard Brook Oa-horizon drainage

- Review: 20261218T040343Z-hubbard-brook-organic-horizon-snow-and-soil-solution
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:02:35.938586Z
- Finished UTC: 2026-12-18T04:03:43.282541Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Snow removal raised nitrate concentrations in water draining the organic horizon under both sugar maple and yellow birch. Acid-neutralizing capacity decreased significantly under maple. The birch acid-neutralizing-capacity comparison was inconclusive.

## Scope And Provenance

The field experiment concerns soil solution draining the Oa horizon of four northern-hardwood stands over two winters. Samplers collected water beneath the organic forest floor.

Selection: The frozen GOLD path identifies the temperate forest O horizon and has zero occurrence assertions. The New Hampshire experiment is an independently documented field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai natural spring thaw.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 77dceb2b061f77b143ebc404c80ea9b56e0a0303.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.7c2bcf233e | data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml | generated | temperate forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.7c2bcf233e | The native validation passed. |

## Scientific And Domain Assessments

### Manipulated winter snowpack and measured organic-horizon drainage chemistry

evidence: supported. Targets: habitatmech:GOLD.7c2bcf233e.

Each of two sugar maple stands and two yellow birch stands contained a 10 × 10 m treatment plot and a same-sized reference plot. Early-winter snow was reduced on treated plots through early February during 1997–98 and 1998–99. The reference plots accumulated snow naturally. The investigators collected drainage on 37 dates. Treatment allocation within the four paired stands was not described as random. Nitrate was measured by ion chromatography and acid-neutralizing capacity by titration. The authors combined duplicate collectors by collected volume, then weighted annual chemistry by daily water flux estimated with BROOK90. Each Table 2 mean ± SE summarizes four plot-years from two plots per vegetation type and treatment observed over two years. An extra set of collectors was added to one birch treatment plot in 1998. For sugar maple Oa drainage, annual volume-weighted nitrate concentrations were 34.5 ± 5.8 µmol/L in reference plots and 111 ± 12.1 µmol/L in treated plots (Table 2, within-maple P = 0.0012). For yellow birch Oa drainage, annual volume-weighted nitrate concentrations were 16.6 ± 5.0 µmol/L in reference plots and 47.2 ± 6.7 µmol/L in treated plots (Table 2, within-birch P = 0.011). The vegetation-by-treatment interaction for nitrate was P = 0.013 in Table 1. For sugar maple Oa drainage, annual volume-weighted acid-neutralizing capacity was −2.9 ± 6.1 µmol of charge/L in reference plots and −46.9 ± 2.4 in treated plots (Table 2, P = 0.0005). Equipment failure ended the Gran titrations after August 1999. For yellow birch Oa drainage, annual volume-weighted acid-neutralizing capacity was −92.9 ± 12.1 µmol of charge/L in reference plots and −47.0 ± 37.7 in treated plots (Table 2, P = 0.29). This within-birch contrast did not reach significance. The vegetation-by-treatment interaction for acid-neutralizing capacity was P = 0.045 in Table 1.

## Findings

### F1: The organic-horizon record lacks drainage chemistry evidence from a snow-removal experiment

minor / open / confirmed; issue key: hubbard-brook-organic-horizon-snow-and-soil-solution.

Snow removal raised nitrate concentrations in water draining the organic horizon under both sugar maple and yellow birch. Acid-neutralizing capacity decreased significantly under maple. The birch acid-neutralizing-capacity comparison was inconclusive.

## Recommended Actions And Acceptance Checks

### ACT1

Append the snow-removal experiment with its separate maple and birch Oa drainage observations.

- Verify four species-specific concentration or charge-capacity comparisons, their units and field replication.
- Keep modeled water weighting and the separate annual export estimates explicit.
- Preserve the three existing native studies, history and source counts.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml; Source attestation and previous O-horizon studies. | supports | The frozen GOLD path identifies the temperate forest O horizon and has zero occurrence assertions. The New Hampshire experiment is an independently documented field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai natural spring thaw. |
| E2 | DOI:10.2136/sssaj2003.1897; Fitzhugh et al. (2003) pp. 1898–1900 and Tables 1–2, pp. 1901–1902. | supports | Nitrate was measured by ion chromatography and acid-neutralizing capacity by titration. The authors combined duplicate collectors by collected volume, then weighted annual chemistry by daily water flux estimated with BROOK90. Each Table 2 mean ± SE summarizes four plot-years from two plots per vegetation type and treatment observed over two years. An extra set of collectors was added to one birch treatment plot in 1998. For sugar maple Oa drainage, annual volume-weighted nitrate concentrations were 34.5 ± 5.8 µmol/L in reference plots and 111 ± 12.1 µmol/L in treated plots (Table 2, within-maple P = 0.0012). For yellow birch Oa drainage, annual volume-weighted nitrate concentrations were 16.6 ± 5.0 µmol/L in reference plots and 47.2 ± 6.7 µmol/L in treated plots (Table 2, within-birch P = 0.011). The vegetation-by-treatment interaction for nitrate was P = 0.013 in Table 1. For sugar maple Oa drainage, annual volume-weighted acid-neutralizing capacity was −2.9 ± 6.1 µmol of charge/L in reference plots and −46.9 ± 2.4 in treated plots (Table 2, P = 0.0005). Equipment failure ended the Gran titrations after August 1999. For yellow birch Oa drainage, annual volume-weighted acid-neutralizing capacity was −92.9 ± 12.1 µmol of charge/L in reference plots and −47.0 ± 37.7 in treated plots (Table 2, P = 0.29). This within-birch contrast did not reach significance. The vegetation-by-treatment interaction for acid-neutralizing capacity was P = 0.045 in Table 1. |
| E3 | reviews/structured/20261217T125658Z-changbai-forest-organic-horizon-spring-thaw/review.yaml; Changbai F1 and earlier organic-horizon studies. | supports | The frozen GOLD path identifies the temperate forest O horizon and has zero occurrence assertions. The New Hampshire experiment is an independently documented field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai natural spring thaw. |

## Limits And Additional Notes

- Table 2 prints one centered “Sugar maple” heading across both groups. Its caption lists maple then birch, Table 1 gives compatible marginal means and the Results identify the significant acid-neutralizing-capacity decrease under maple. Annual concentrations summarize assayed solution chemistry using modeled water-flux weights. The separate export estimates in Table 3 received no statistical test. The experiment does not isolate root mortality, nitrification or physical disturbance as mediators.
- Each of two sugar maple stands and two yellow birch stands contained a 10 × 10 m treatment plot and a same-sized reference plot. Early-winter snow was reduced on treated plots through early February during 1997–98 and 1998–99. The reference plots accumulated snow naturally. The investigators collected drainage on 37 dates. Treatment allocation within the four paired stands was not described as random.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T040343Z-hubbard-brook-organic-horizon-snow-and-soil-solution
kind: record
repository: CultureBotAI/HabitatMech
title: Winter snow removal changes nitrate and acid-neutralizing capacity in Hubbard
  Brook Oa-horizon drainage
started_at: '2026-12-18T04:02:35.938586Z'
finished_at: '2026-12-18T04:03:43.282541Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Two readers independently checked the tabulated observations,
    original figure rendering, vegetation assignment, modeled weighting and experimental
    units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Snow removal raised nitrate concentrations in water draining the organic
  horizon under both sugar maple and yellow birch. Acid-neutralizing capacity decreased
  significantly under maple. The birch acid-neutralizing-capacity comparison was inconclusive.
source:
  git_revision: 77dceb2b061f77b143ebc404c80ea9b56e0a0303
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
    sha256: 8d4f9bc080f356b94fd847db3f1572264652a95c174c0fb0dd34eb5c34c5e876
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T125658Z-changbai-forest-organic-horizon-spring-thaw/review.yaml
    sha256: 618652c399eb0d8eb7b196c17a44532135cd458de82469345e23f86ab3657e5b
    role: context
targets:
- target_id: habitatmech:GOLD.7c2bcf233e
  label: temperate forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
scope:
  description: The field experiment concerns soil solution draining the Oa horizon
    of four northern-hardwood stands over two winters. Samplers collected water beneath
    the organic forest floor.
  selection: The frozen GOLD path identifies the temperate forest O horizon and has
    zero occurrence assertions. The New Hampshire experiment is an independently documented
    field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai
    natural spring thaw.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.7c2bcf233e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  locator: Source attestation and previous O-horizon studies.
  summary: The frozen GOLD path identifies the temperate forest O horizon and has
    zero occurrence assertions. The New Hampshire experiment is an independently documented
    field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai
    natural spring thaw.
  snapshot_sha256: 8d4f9bc080f356b94fd847db3f1572264652a95c174c0fb0dd34eb5c34c5e876
  accessed_at: '2026-12-18T04:03:43.282541Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.2136/sssaj2003.1897
  locator: Fitzhugh et al. (2003) pp. 1898–1900 and Tables 1–2, pp. 1901–1902.
  summary: Nitrate was measured by ion chromatography and acid-neutralizing capacity
    by titration. The authors combined duplicate collectors by collected volume, then
    weighted annual chemistry by daily water flux estimated with BROOK90. Each Table
    2 mean ± SE summarizes four plot-years from two plots per vegetation type and
    treatment observed over two years. An extra set of collectors was added to one
    birch treatment plot in 1998. For sugar maple Oa drainage, annual volume-weighted
    nitrate concentrations were 34.5 ± 5.8 µmol/L in reference plots and 111 ± 12.1
    µmol/L in treated plots (Table 2, within-maple P = 0.0012). For yellow birch Oa
    drainage, annual volume-weighted nitrate concentrations were 16.6 ± 5.0 µmol/L
    in reference plots and 47.2 ± 6.7 µmol/L in treated plots (Table 2, within-birch
    P = 0.011). The vegetation-by-treatment interaction for nitrate was P = 0.013
    in Table 1. For sugar maple Oa drainage, annual volume-weighted acid-neutralizing
    capacity was −2.9 ± 6.1 µmol of charge/L in reference plots and −46.9 ± 2.4 in
    treated plots (Table 2, P = 0.0005). Equipment failure ended the Gran titrations
    after August 1999. For yellow birch Oa drainage, annual volume-weighted acid-neutralizing
    capacity was −92.9 ± 12.1 µmol of charge/L in reference plots and −47.0 ± 37.7
    in treated plots (Table 2, P = 0.29). This within-birch contrast did not reach
    significance. The vegetation-by-treatment interaction for acid-neutralizing capacity
    was P = 0.045 in Table 1.
  snapshot_sha256: 922e1ca76d3b978d2b83c708e5c1cafd67d92124bbb3a78f265f116b50e97964
  accessed_at: '2026-12-18T04:03:43.282541Z'
  support: supports
- evidence_id: E3
  kind: prior_review
  reference: reviews/structured/20261217T125658Z-changbai-forest-organic-horizon-spring-thaw/review.yaml
  locator: Changbai F1 and earlier organic-horizon studies.
  summary: The frozen GOLD path identifies the temperate forest O horizon and has
    zero occurrence assertions. The New Hampshire experiment is an independently documented
    field example. Earlier graphs address Harvard warming, Woods Lake liming and Changbai
    natural spring thaw.
  snapshot_sha256: 618652c399eb0d8eb7b196c17a44532135cd458de82469345e23f86ab3657e5b
  accessed_at: '2026-12-18T04:03:43.282541Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic__a8bed45b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-organic-horizon-snow-and-soil-solution/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-organic-horizon-snow-and-soil-solution/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/hubbard-brook-organic-horizon-snow-and-soil-solution/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Manipulated winter snowpack and measured organic-horizon drainage chemistry
  outcome: supported
  summary: Each of two sugar maple stands and two yellow birch stands contained a
    10 × 10 m treatment plot and a same-sized reference plot. Early-winter snow was
    reduced on treated plots through early February during 1997–98 and 1998–99. The
    reference plots accumulated snow naturally. The investigators collected drainage
    on 37 dates. Treatment allocation within the four paired stands was not described
    as random. Nitrate was measured by ion chromatography and acid-neutralizing capacity
    by titration. The authors combined duplicate collectors by collected volume, then
    weighted annual chemistry by daily water flux estimated with BROOK90. Each Table
    2 mean ± SE summarizes four plot-years from two plots per vegetation type and
    treatment observed over two years. An extra set of collectors was added to one
    birch treatment plot in 1998. For sugar maple Oa drainage, annual volume-weighted
    nitrate concentrations were 34.5 ± 5.8 µmol/L in reference plots and 111 ± 12.1
    µmol/L in treated plots (Table 2, within-maple P = 0.0012). For yellow birch Oa
    drainage, annual volume-weighted nitrate concentrations were 16.6 ± 5.0 µmol/L
    in reference plots and 47.2 ± 6.7 µmol/L in treated plots (Table 2, within-birch
    P = 0.011). The vegetation-by-treatment interaction for nitrate was P = 0.013
    in Table 1. For sugar maple Oa drainage, annual volume-weighted acid-neutralizing
    capacity was −2.9 ± 6.1 µmol of charge/L in reference plots and −46.9 ± 2.4 in
    treated plots (Table 2, P = 0.0005). Equipment failure ended the Gran titrations
    after August 1999. For yellow birch Oa drainage, annual volume-weighted acid-neutralizing
    capacity was −92.9 ± 12.1 µmol of charge/L in reference plots and −47.0 ± 37.7
    in treated plots (Table 2, P = 0.29). This within-birch contrast did not reach
    significance. The vegetation-by-treatment interaction for acid-neutralizing capacity
    was P = 0.045 in Table 1.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hubbard-brook-organic-horizon-snow-and-soil-solution
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The organic-horizon record lacks drainage chemistry evidence from a snow-removal
    experiment
  description: Snow removal raised nitrate concentrations in water draining the organic
    horizon under both sugar maple and yellow birch. Acid-neutralizing capacity decreased
    significantly under maple. The birch acid-neutralizing-capacity comparison was
    inconclusive.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the snow-removal experiment with its separate maple and birch
    Oa drainage observations.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify four species-specific concentration or charge-capacity comparisons, their
    units and field replication.
  - Keep modeled water weighting and the separate annual export estimates explicit.
  - Preserve the three existing native studies, history and source counts.
  target_ids:
  - habitatmech:GOLD.7c2bcf233e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic__a8bed45b.yaml
    role: Authoritative study graph
limitations:
- Table 2 prints one centered “Sugar maple” heading across both groups. Its caption
  lists maple then birch, Table 1 gives compatible marginal means and the Results
  identify the significant acid-neutralizing-capacity decrease under maple. Annual
  concentrations summarize assayed solution chemistry using modeled water-flux weights.
  The separate export estimates in Table 3 received no statistical test. The experiment
  does not isolate root mortality, nitrification or physical disturbance as mediators.
- Each of two sugar maple stands and two yellow birch stands contained a 10 × 10 m
  treatment plot and a same-sized reference plot. Early-winter snow was reduced on
  treated plots through early February during 1997–98 and 1998–99. The reference plots
  accumulated snow naturally. The investigators collected drainage on 37 dates. Treatment
  allocation within the four paired stands was not described as random.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T125658Z-changbai-forest-organic-horizon-spring-thaw
  relationship: Preserves the Changbai natural thaw observations and the preceding
    organic-horizon studies.
```
