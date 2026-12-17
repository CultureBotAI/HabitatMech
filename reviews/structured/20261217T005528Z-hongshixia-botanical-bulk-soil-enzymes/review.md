# Bulk-soil moisture and enzyme activity across five pine stands at Hongshixia Sandy Botanical Garden

- Review: 20261217T005528Z-hongshixia-botanical-bulk-soil-enzymes
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T00:54:07.315785Z
- Finished UTC: 2026-12-17T00:55:28.702152Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Bulk soil in the three older pine stands was wetter than in the two younger stands. Across samples, wetter soil had higher measured carbon-acquiring enzyme activity. The pattern comes from a chronosequence with differences in canopy cover and planting density.

## Scope And Provenance

Bulk soil sampled from Mongolian Scots pine plantations of five ages within Hongshixia Sandy Botanical Garden near Yulin, China.

Selection: The field site was inside the botanical garden. The published tables identify bulk soil separately from soil sampled at roots in each stand.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 791be1edea010d4644cd3828d651ff66a199b67a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.4a93adc46e | data/habitats/terrestrial/bulk_soil__72bc946c.yaml | generated | botanical garden bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.4a93adc46e | The native validation passed. |

## Scientific And Domain Assessments

### Stand age, soil water and extracellular enzyme activity in field-collected garden bulk soil

evidence: supported. Targets: habitatmech:GOLD.4a93adc46e.

Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to 59 years. Table S2 reports four soil samples per group. Mean bulk-soil moisture was 4.76% and 4.72% in the 15- and 30-year stands. The 41-, 49- and 59-year stands had higher means (7.12%, 6.22% and 7.30%), all in the other significance group. Bulk-soil moisture was positively correlated with the logarithm of the summed β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776). With the carbon term scaled to one, the nitrogen and phosphorus terms were 2.53 and 1.83 in the 15-year stand, and 1.66 and 1.24 in the 59-year stand. These are ratios of log-transformed activities.

## Findings

### F1: Soil moisture and carbon-acquiring enzyme activity varied together across garden pine stands

minor / open / confirmed; issue key: hongshixia-botanical-bulk-soil-enzymes.

Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to 59 years. Table S2 reports four soil samples per group. Mean bulk-soil moisture was 4.76% and 4.72% in the 15- and 30-year stands. The 41-, 49- and 59-year stands had higher means (7.12%, 6.22% and 7.30%), all in the other significance group. Bulk-soil moisture was positively correlated with the logarithm of the summed β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776). With the carbon term scaled to one, the nitrogen and phosphorus terms were 2.53 and 1.83 in the 15-year stand, and 1.66 and 1.24 in the 59-year stand. These are ratios of log-transformed activities.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the observed stand moisture contrast, bulk-soil enzyme association and relative enzyme activities.

- Verify that each selected value comes from bulk soil in the garden.
- Read moisture means in ascending stand age and record the age groups.
- Represent the enzyme correlation and the log-transformed ratios with their original units and definitions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__72bc946c.yaml; Native identity and source attestation | supports | The field site was inside the botanical garden. The published tables identify bulk soil separately from soil sampled at roots in each stand. |
| E2 | https://doi.org/10.1016/j.jenvman.2021.114215; Tables S1–S2. Plantation age and separately sampled soil fractions. | supports | Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to 59 years. Table S2 reports four soil samples per group. |
| E3 | https://doi.org/10.1016/j.jenvman.2021.114215; Table S2. Bulk soil row for moisture, in percent. Table S3 gives the joint analysis. | supports | Mean bulk-soil moisture was 4.76% and 4.72% in the 15- and 30-year stands. The 41-, 49- and 59-year stands had higher means (7.12%, 6.22% and 7.30%), all in the other significance group. |
| E4 | https://doi.org/10.1016/j.jenvman.2021.114215; Table S6. Bulk-soil moisture and log-transformed sum of carbon-acquiring enzyme activities. | supports | Bulk-soil moisture was positively correlated with the logarithm of the summed β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776). |
| E5 | https://doi.org/10.1016/j.jenvman.2021.114215; Table S4. Relative log-transformed carbon-, nitrogen- and phosphorus-acquiring enzyme activities in bulk soil. | supports | With the carbon term scaled to one, the nitrogen and phosphorus terms were 2.53 and 1.83 in the 15-year stand, and 1.66 and 1.24 in the 59-year stand. These are ratios of log-transformed activities. |

## Limits And Additional Notes

- The five ages represent different plantations. Stand density and canopy cover also differed.
- The enzyme assays measured potential activities. The field comparison cannot isolate the effect of changing moisture or measure in situ carbon flux.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T005528Z-hongshixia-botanical-bulk-soil-enzymes
kind: record
repository: CultureBotAI/HabitatMech
title: Bulk-soil moisture and enzyme activity across five pine stands at Hongshixia
  Sandy Botanical Garden
started_at: '2026-12-17T00:54:07.315785Z'
finished_at: '2026-12-17T00:55:28.702152Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher's field-site description, the five plantation
    ages and the authors' original supplementary tables S1–S6. Read bulk soil entries
    directly for each comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Bulk soil in the three older pine stands was wetter than in the two younger
  stands. Across samples, wetter soil had higher measured carbon-acquiring enzyme
  activity. The pattern comes from a chronosequence with differences in canopy cover
  and planting density.
source:
  git_revision: 791be1edea010d4644cd3828d651ff66a199b67a
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
    sha256: 33b937a32499f42d30c3fc2beb4f1efdbdd0b8947f959e3e5da2832eb9a336ca
    role: target
  - path: reviews/structured/20261216T114757Z-xishuangbanna-botanical-bulk-soil/review.yaml
    sha256: c11526f44ca00605d7d8d09726f8c366072ffc2d900af3d1661cd7b0cb298099
    role: context
targets:
- target_id: habitatmech:GOLD.4a93adc46e
  label: botanical garden bulk soil
  path: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
scope:
  description: Bulk soil sampled from Mongolian Scots pine plantations of five ages
    within Hongshixia Sandy Botanical Garden near Yulin, China.
  selection: The field site was inside the botanical garden. The published tables
    identify bulk soil separately from soil sampled at roots in each stand.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.4a93adc46e
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  locator: Native identity and source attestation
  summary: The field site was inside the botanical garden. The published tables identify
    bulk soil separately from soil sampled at roots in each stand.
  snapshot_sha256: 33b937a32499f42d30c3fc2beb4f1efdbdd0b8947f959e3e5da2832eb9a336ca
  accessed_at: '2026-12-17T00:55:28.702152Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2021.114215
  locator: Tables S1–S2. Plantation age and separately sampled soil fractions.
  summary: Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian
    Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to
    59 years. Table S2 reports four soil samples per group.
  snapshot_sha256: 383678905e149a04326da5ce18f527cb21a04210cecc2164d91cdb1d542979c1
  accessed_at: '2026-12-17T00:55:28.702152Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2021.114215
  locator: Table S2. Bulk soil row for moisture, in percent. Table S3 gives the joint
    analysis.
  summary: Mean bulk-soil moisture was 4.76% and 4.72% in the 15- and 30-year stands.
    The 41-, 49- and 59-year stands had higher means (7.12%, 6.22% and 7.30%), all
    in the other significance group.
  snapshot_sha256: 383678905e149a04326da5ce18f527cb21a04210cecc2164d91cdb1d542979c1
  accessed_at: '2026-12-17T00:55:28.702152Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2021.114215
  locator: Table S6. Bulk-soil moisture and log-transformed sum of carbon-acquiring
    enzyme activities.
  summary: Bulk-soil moisture was positively correlated with the logarithm of the
    summed β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776).
  snapshot_sha256: 383678905e149a04326da5ce18f527cb21a04210cecc2164d91cdb1d542979c1
  accessed_at: '2026-12-17T00:55:28.702152Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.jenvman.2021.114215
  locator: Table S4. Relative log-transformed carbon-, nitrogen- and phosphorus-acquiring
    enzyme activities in bulk soil.
  summary: With the carbon term scaled to one, the nitrogen and phosphorus terms were
    2.53 and 1.83 in the 15-year stand, and 1.66 and 1.24 in the 59-year stand. These
    are ratios of log-transformed activities.
  snapshot_sha256: 383678905e149a04326da5ce18f527cb21a04210cecc2164d91cdb1d542979c1
  accessed_at: '2026-12-17T00:55:28.702152Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__72bc946c.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hongshixia-botanical-bulk-soil-enzymes/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hongshixia-botanical-bulk-soil-enzymes/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/hongshixia-botanical-bulk-soil-enzymes/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Stand age, soil water and extracellular enzyme activity in field-collected
    garden bulk soil
  outcome: supported
  summary: Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian
    Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to
    59 years. Table S2 reports four soil samples per group. Mean bulk-soil moisture
    was 4.76% and 4.72% in the 15- and 30-year stands. The 41-, 49- and 59-year stands
    had higher means (7.12%, 6.22% and 7.30%), all in the other significance group.
    Bulk-soil moisture was positively correlated with the logarithm of the summed
    β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776). With the carbon
    term scaled to one, the nitrogen and phosphorus terms were 2.53 and 1.83 in the
    15-year stand, and 1.66 and 1.24 in the 59-year stand. These are ratios of log-transformed
    activities.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: hongshixia-botanical-bulk-soil-enzymes
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Soil moisture and carbon-acquiring enzyme activity varied together across
    garden pine stands
  description: Bi and colleagues compared bulk soil and rhizosphere soil under Mongolian
    Scots pine at Hongshixia Sandy Botanical Garden. The five stands spanned 15 to
    59 years. Table S2 reports four soil samples per group. Mean bulk-soil moisture
    was 4.76% and 4.72% in the 15- and 30-year stands. The 41-, 49- and 59-year stands
    had higher means (7.12%, 6.22% and 7.30%), all in the other significance group.
    Bulk-soil moisture was positively correlated with the logarithm of the summed
    β-glucosidase and β-cellobiosidase activities (Pearson r = 0.776). With the carbon
    term scaled to one, the nitrogen and phosphorus terms were 2.53 and 1.83 in the
    15-year stand, and 1.66 and 1.24 in the 59-year stand. These are ratios of log-transformed
    activities.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the observed stand moisture contrast, bulk-soil enzyme association
    and relative enzyme activities.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify that each selected value comes from bulk soil in the garden.
  - Read moisture means in ascending stand age and record the age groups.
  - Represent the enzyme correlation and the log-transformed ratios with their original
    units and definitions.
  target_ids:
  - habitatmech:GOLD.4a93adc46e
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__72bc946c.yaml
    role: Authoritative study graph
limitations:
- The five ages represent different plantations. Stand density and canopy cover also
  differed.
- The enzyme assays measured potential activities. The field comparison cannot isolate
  the effect of changing moisture or measure in situ carbon flux.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T114757Z-xishuangbanna-botanical-bulk-soil
  relationship: The Xishuangbanna study tested litter in mesocosms. The Hongshixia
    study sampled soils in existing plantations and measured their enzyme activities.
```
