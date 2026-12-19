# Review community lipid measurements from P20 and untreated Hongyuan meadow soil

- Review: 20261219T042724Z-hongyuan-meadow-soil-nutrients-and-community-lipids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T04:23:34.959805Z
- Finished UTC: 2026-12-19T04:27:24.692912Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The August 2013 soil samples from the Hongyuan P20 and unfertilized field plots supplied three enzyme assays and measurements of microbial phospholipid fatty acids. Total and general bacterial marker lipid amounts fell under P20, lipid richness rose, and fungal marker amounts shared a statistical group with the control.

## Scope And Provenance

Three of six randomized subplots per treatment were sampled. The five 0–10 cm soil samples per selected subplot were mixed. The shared control was used in the separately plotted N and P series. The plotted y axis gives nmol per g for lipid amounts without a wet or dry mass qualifier. Fatty acid markers estimate standing community biomass. Their richness counts distinguishable lipid types, and their concentrations do not measure carbon processing rates.

Selection: The source study sampled soil in a fenced Hongyuan alpine meadow. Its randomized P20 regimen and August 2013 control plots are the field material already identified on this meadow record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 536e3fe9aef05339fc22674c2a7cdbbee499db12.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000108 | data/habitats/terrestrial/meadow_ecosystem.yaml | generated | meadow ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000108 | The native validation passed. |
| overlay | passed | True | ENVO:00000108 | The native validation passed. |
| strict | passed | True | ENVO:00000108 | The native validation passed. |

## Scientific And Domain Assessments

### Community lipid patterns measured in alpine meadow soil after field fertilization

evidence: supported. Targets: ENVO:00000108.

The original figure shows lower total and general bacterial lipid amounts, higher lipid richness, and no resolved difference in fungal marker amount under P20.

## Findings

### F1: The Hongyuan P20 graph omits the community lipid measurements from the same field plots

minor / open / confirmed; issue key: hongyuan-meadow-soil-nutrients-and-community-lipids.

The original graph has three enzyme activities. The same original measured community lipids and lipid richness in the P20 and untreated plot composites. The experiment can support these direct material-specific observations.

## Recommended Actions And Acceptance Checks

### ACT1

Add four field soil lipid responses to the existing Hongyuan P20 graph and update its title and summary.

- Verify the four CK versus P20 pairs and their letters and units against the original panels.
- Preserve the separate P30 grouping discrepancies and three sampled subplots per arm.
- Preserve the existing P20 graph identifier, all earlier enzyme edges and the independent Stubai graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00000108; Existing Hongyuan P20 and Stubai graphs, independent BacDive meadow source assertion. | supports | The source study sampled soil in a fenced Hongyuan alpine meadow. Its randomized P20 regimen and August 2013 control plots are the field material already identified on this meadow record. |
| E2 | PMID:35310625; Publisher Fig. 5, blue bars and Duncan groups, panels A, B, C, D, F. | supports | Zi et al., Fig. 5A. The P20 plots averaged about 54 nmol total phospholipid fatty acids (PLFA) per g soil versus 81 in unfertilized plots (groups c and b). Bars show mean ± SE for three field plot composites. This lipid pool indexes the standing microbial community. Zi et al., Fig. 5B. The P20 plots averaged about 16.7 detected lipid types versus 13.3 in the untreated plots (groups b and c). Error bars are SE for three plot composites. Richness here counts observed PLFA types. The study considered 24 lipid types in total. Zi et al., Fig. 5C. General bacterial marker lipids averaged about 17 nmol per g soil under P20 versus 50 under CK (groups b and a). As a separate check on the article’s dose interpretation, the P30 mean of about 44 shares group a with CK, although the Results describe a significant rise at P30. Each group mean summarizes three plot composites. Zi et al., Fig. 5D. Fungal marker lipids averaged about 8.7 nmol per g soil under P20 versus 9.4 in the untreated plots, both in group b. The higher-dose P30 group averaged about 21.5 and carried group a. The plotted amounts index two lipids assigned to fungi. Field Sampling and Fig. 1 specify three selected plot composites per group and SE. |
| E3 | PMID:35310625; Design, Field Sampling, Data Analysis and Soil Microbial Biomass Results, Fig. 1 caption. | supports | Six field plots were allocated per regimen. Investigators sampled three of them in August 2013 and mixed five 0–10 cm soil samples within each plot. Multiple-comparison group letters apply within each nutrient series. |

## Limits And Additional Notes

- Three of six randomized subplots per treatment were sampled. The five 0–10 cm soil samples per selected subplot were mixed. The shared control was used in the separately plotted N and P series.
- The plotted y axis gives nmol per g for lipid amounts without a wet or dry mass qualifier. Fatty acid markers estimate standing community biomass. Their richness counts distinguishable lipid types, and their concentrations do not measure carbon processing rates.
- Fig. 5C and F do not give statistical separation for P30 versus the untreated bacterial marker group in either panel (a/a and ab/a), despite the broader claim in the Results. The graph edges concern the P20 comparison.
- The four new observations and three earlier enzyme endpoints come from the same randomly assigned regimens and plots.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T042724Z-hongyuan-meadow-soil-nutrients-and-community-lipids
kind: record
repository: CultureBotAI/HabitatMech
title: Review community lipid measurements from P20 and untreated Hongyuan meadow
  soil
started_at: '2026-12-19T04:23:34.959805Z'
finished_at: '2026-12-19T04:27:24.692912Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Figure 5 directly, compared the marked treatment groups
    with the statistical methods and the Results, cross-checked an independent reading,
    and kept the study’s three selected subplots as the sample unit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The August 2013 soil samples from the Hongyuan P20 and unfertilized field
  plots supplied three enzyme assays and measurements of microbial phospholipid fatty
  acids. Total and general bacterial marker lipid amounts fell under P20, lipid richness
  rose, and fungal marker amounts shared a statistical group with the control.
source:
  git_revision: 536e3fe9aef05339fc22674c2a7cdbbee499db12
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/meadow_ecosystem.yaml
    sha256: 75d985a0fa777584d8013827e67812ff9c93974f888826621f5e55714c6db54a
    role: target
  - path: reviews/structured/20261216T165431Z-stubai-meadow-rain-exclusion/review.yaml
    sha256: 890a3784ea53e6a2029b197403c5665e3a228d10555319c5ce970edbf27fb6f0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000108
  label: meadow ecosystem
  path: data/habitats/terrestrial/meadow_ecosystem.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
scope:
  description: Three of six randomized subplots per treatment were sampled. The five
    0–10 cm soil samples per selected subplot were mixed. The shared control was used
    in the separately plotted N and P series. The plotted y axis gives nmol per g
    for lipid amounts without a wet or dry mass qualifier. Fatty acid markers estimate
    standing community biomass. Their richness counts distinguishable lipid types,
    and their concentrations do not measure carbon processing rates.
  selection: The source study sampled soil in a fenced Hongyuan alpine meadow. Its
    randomized P20 regimen and August 2013 control plots are the field material already
    identified on this meadow record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000108
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00000108
  locator: Existing Hongyuan P20 and Stubai graphs, independent BacDive meadow source
    assertion.
  summary: The source study sampled soil in a fenced Hongyuan alpine meadow. Its randomized
    P20 regimen and August 2013 control plots are the field material already identified
    on this meadow record.
  snapshot_sha256: 75d985a0fa777584d8013827e67812ff9c93974f888826621f5e55714c6db54a
  accessed_at: '2026-12-19T04:27:24.692912Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: PMID:35310625
  locator: Publisher Fig. 5, blue bars and Duncan groups, panels A, B, C, D, F.
  summary: Zi et al., Fig. 5A. The P20 plots averaged about 54 nmol total phospholipid
    fatty acids (PLFA) per g soil versus 81 in unfertilized plots (groups c and b).
    Bars show mean ± SE for three field plot composites. This lipid pool indexes the
    standing microbial community. Zi et al., Fig. 5B. The P20 plots averaged about
    16.7 detected lipid types versus 13.3 in the untreated plots (groups b and c).
    Error bars are SE for three plot composites. Richness here counts observed PLFA
    types. The study considered 24 lipid types in total. Zi et al., Fig. 5C. General
    bacterial marker lipids averaged about 17 nmol per g soil under P20 versus 50
    under CK (groups b and a). As a separate check on the article’s dose interpretation,
    the P30 mean of about 44 shares group a with CK, although the Results describe
    a significant rise at P30. Each group mean summarizes three plot composites. Zi
    et al., Fig. 5D. Fungal marker lipids averaged about 8.7 nmol per g soil under
    P20 versus 9.4 in the untreated plots, both in group b. The higher-dose P30 group
    averaged about 21.5 and carried group a. The plotted amounts index two lipids
    assigned to fungi. Field Sampling and Fig. 1 specify three selected plot composites
    per group and SE.
  snapshot_sha256: efbcf52300919080e7f5d42d1f64010d9a1ecd895135cd71c33eb0d38b0bd88b
  accessed_at: '2026-12-19T04:27:24.692912Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: PMID:35310625
  locator: Design, Field Sampling, Data Analysis and Soil Microbial Biomass Results,
    Fig. 1 caption.
  summary: Six field plots were allocated per regimen. Investigators sampled three
    of them in August 2013 and mixed five 0–10 cm soil samples within each plot. Multiple-comparison
    group letters apply within each nutrient series.
  snapshot_sha256: 6bd271a6bb54b98c9f9a304e8b59c166e63caa3aa97eed97b65adbde2942795c
  accessed_at: '2026-12-19T04:27:24.692912Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/meadow_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hongyuan-meadow-soil-nutrients-and-community-lipids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hongyuan-meadow-soil-nutrients-and-community-lipids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-barro-colorado-a-horizon/.temp/hongyuan-meadow-soil-nutrients-and-community-lipids/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000108
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Community lipid patterns measured in alpine meadow soil after field fertilization
  outcome: supported
  summary: The original figure shows lower total and general bacterial lipid amounts,
    higher lipid richness, and no resolved difference in fungal marker amount under
    P20.
  target_ids:
  - ENVO:00000108
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hongyuan-meadow-soil-nutrients-and-community-lipids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Hongyuan P20 graph omits the community lipid measurements from the same
    field plots
  description: The original graph has three enzyme activities. The same original measured
    community lipids and lipid richness in the P20 and untreated plot composites.
    The experiment can support these direct material-specific observations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - ENVO:00000108
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add four field soil lipid responses to the existing Hongyuan P20 graph
    and update its title and summary.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the four CK versus P20 pairs and their letters and units against the original
    panels.
  - Preserve the separate P30 grouping discrepancies and three sampled subplots per
    arm.
  - Preserve the existing P20 graph identifier, all earlier enzyme edges and the independent
    Stubai graph.
  target_ids:
  - ENVO:00000108
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/meadow_ecosystem.yaml
    role: Authoritative study graph
limitations:
- Three of six randomized subplots per treatment were sampled. The five 0–10 cm soil
  samples per selected subplot were mixed. The shared control was used in the separately
  plotted N and P series.
- The plotted y axis gives nmol per g for lipid amounts without a wet or dry mass
  qualifier. Fatty acid markers estimate standing community biomass. Their richness
  counts distinguishable lipid types, and their concentrations do not measure carbon
  processing rates.
- Fig. 5C and F do not give statistical separation for P30 versus the untreated bacterial
  marker group in either panel (a/a and ab/a), despite the broader claim in the Results.
  The graph edges concern the P20 comparison.
- The four new observations and three earlier enzyme endpoints come from the same
  randomly assigned regimens and plots.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T165431Z-stubai-meadow-rain-exclusion
  relationship: Revisits the Hongyuan soil study on the same meadow record and preserves
    the independent Stubai rain-exclusion graph.
```
