# Farmyard manure and topsoil carbon at Broadbalk

- Review: 20261216T011819Z-broadbalk-manure-soil-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:16:59.975911Z
- Finished UTC: 2026-12-16T01:18:19.185949Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The long-running manured strip had more organic carbon in its surface soil than the unfertilized strip in 2015. The archive also records a decline in the mass of fine soil per unit area and fixed depth in the manured strip.

## Scope And Provenance

The manure-only strip 2.2 of the Broadbalk long-term wheat experiment in England, with strip 3 as the unfertilized comparison for the carbon-stock figure.

Selection: The topsoil itself was sampled on an arable strip treated with farmyard manure. Its identity matches the source class and complements the independent Swiss microbial community study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Topsoil organic carbon stock and fixed-depth soil mass on a long-term manured strip

evidence: supported. Targets: habitatmech:GOLD.f4b3e65e7c.

The archive identifies both treatment strips and the crop sections entering the mean. The plotted carbon-stock values are reported as bounds. The independent soil-weight table distinguishes observations in 1865 and 2000 from later assumed values.

## Findings

### F1: Topsoil organic carbon stock and fixed-depth soil mass on a long-term manured strip has direct field evidence

minor / open / confirmed; issue key: broadbalk-manure-soil-carbon.

The archive identifies both treatment strips and the crop sections entering the mean. The plotted carbon-stock values are reported as bounds. The independent soil-weight table distinguishes observations in 1865 and 2000 from later assumed values.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Broadbalk carbon-stock comparison and measured topsoil weights to the manure-fertilized soil record.

- Use observed years and identify the carbon values as bounds read from the published figure.
- Keep annual inputs qualified for fallow years and keep the separate Swiss study and historical source count.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/manure_fertilized.yaml; Native identity and source attestation | supports | The topsoil itself was sampled on an arable strip treated with farmyard manure. Its identity matches the source class and complements the independent Swiss microbial community study. |
| E2 | https://doi.org/10.23637/KeyRefOABKsoc-02; Rothamsted Research (2021). Broadbalk soil organic carbon content 1843–2015. Electronic Rothamsted Archive, Rothamsted Research, Harpenden, UK. Version 2.0, Methods and Table of Contents. | supports | Plot 2.2 received farmyard manure beginning in the 1843–44 cropping season. Fallows interrupted applications. Stocks incorporate the archive's adjustment for soil mass. |
| E3 | https://doi.org/10.23637/KeyRefOABKsoc-02; Rothamsted Research (2021), Broadbalk 0–23 cm soil organic carbon figure. Symbols at 2015 and legend. | supports | The 2015 stock is above 80 t C/ha in the plot manured since the start, and below 30 t C/ha in the plot without fertilizer or manure since 1852. |
| E4 | https://www.era.rothamsted.ac.uk/info/rbk1/soilphys; Macdonald and Poulton (2014), standard soil weights, 0–23 cm, plot 2.2 and notes. | supports | Measured oven-dry fine-earth mass in plot 2.2 declined from 2.78 million kg/ha in 1865 to 2.52 million kg/ha in 2000. The archive assumes the 2000 value for 2010. |

## Limits And Additional Notes

- This is a long-term contrast of fixed treatment strips. The mean of three crop sections does not supply independent randomized strip replicates.
- The stock calculation adjusts for soil mass. The archive estimated the initial 1843 stock, and no carbon accumulation rate is inferred here.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T011819Z-broadbalk-manure-soil-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Farmyard manure and topsoil carbon at Broadbalk
started_at: '2026-12-16T01:16:59.975911Z'
finished_at: '2026-12-16T01:18:19.185949Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original study results and checked their site, compartment
    and comparison against the generated record and prior review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: The long-running manured strip had more organic carbon in its surface soil
  than the unfertilized strip in 2015. The archive also records a decline in the mass
  of fine soil per unit area and fixed depth in the manured strip.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/manure_fertilized.yaml
    sha256: 5e5e1acc5ce91f746d60f550efd46181e0fe792541f3e5bf1132ef8169123801
    role: target
  - path: reviews/structured/20261210T194328Z-manure-soil-applied-graph-and-citation/review.yaml
    sha256: abf70e4838110a6f1352edfdefec5a2b6e95395f9510c610964d7cb8414958e5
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
  description: The manure-only strip 2.2 of the Broadbalk long-term wheat experiment
    in England, with strip 3 as the unfertilized comparison for the carbon-stock figure.
  selection: The topsoil itself was sampled on an arable strip treated with farmyard
    manure. Its identity matches the source class and complements the independent
    Swiss microbial community study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f4b3e65e7c
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/manure_fertilized.yaml
  locator: Native identity and source attestation
  summary: The topsoil itself was sampled on an arable strip treated with farmyard
    manure. Its identity matches the source class and complements the independent
    Swiss microbial community study.
  snapshot_sha256: 5e5e1acc5ce91f746d60f550efd46181e0fe792541f3e5bf1132ef8169123801
  accessed_at: '2026-12-16T01:18:19.185949Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.23637/KeyRefOABKsoc-02
  locator: Rothamsted Research (2021). Broadbalk soil organic carbon content 1843–2015.
    Electronic Rothamsted Archive, Rothamsted Research, Harpenden, UK. Version 2.0,
    Methods and Table of Contents.
  summary: Plot 2.2 received farmyard manure beginning in the 1843–44 cropping season.
    Fallows interrupted applications. Stocks incorporate the archive's adjustment
    for soil mass.
  snapshot_sha256: 1e1350b654af3759566895d93ce39c29749d75b1abb34b3c706ac209c271326a
  accessed_at: '2026-12-16T01:18:19.185949Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.23637/KeyRefOABKsoc-02
  locator: Rothamsted Research (2021), Broadbalk 0–23 cm soil organic carbon figure.
    Symbols at 2015 and legend.
  summary: The 2015 stock is above 80 t C/ha in the plot manured since the start,
    and below 30 t C/ha in the plot without fertilizer or manure since 1852.
  snapshot_sha256: bd02e337355c47d68b8c9161a07e1ed525a0906557864f87cbcc8920e7746749
  accessed_at: '2026-12-16T01:18:19.185949Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.era.rothamsted.ac.uk/info/rbk1/soilphys
  locator: Macdonald and Poulton (2014), standard soil weights, 0–23 cm, plot 2.2
    and notes.
  summary: Measured oven-dry fine-earth mass in plot 2.2 declined from 2.78 million
    kg/ha in 1865 to 2.52 million kg/ha in 2000. The archive assumes the 2000 value
    for 2010.
  snapshot_sha256: bb3f0197398e5e498cd26627226d475c06006a5e97b5ab3dbe09270e73e8e55e
  accessed_at: '2026-12-16T01:18:19.185949Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/broadbalk-manure-soil-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/broadbalk-manure-soil-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/broadbalk-manure-soil-carbon/projected.tsv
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
  topic: Topsoil organic carbon stock and fixed-depth soil mass on a long-term manured
    strip
  outcome: supported
  summary: The archive identifies both treatment strips and the crop sections entering
    the mean. The plotted carbon-stock values are reported as bounds. The independent
    soil-weight table distinguishes observations in 1865 and 2000 from later assumed
    values.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: broadbalk-manure-soil-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Topsoil organic carbon stock and fixed-depth soil mass on a long-term manured
    strip has direct field evidence
  description: The archive identifies both treatment strips and the crop sections
    entering the mean. The plotted carbon-stock values are reported as bounds. The
    independent soil-weight table distinguishes observations in 1865 and 2000 from
    later assumed values.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Broadbalk carbon-stock comparison and measured topsoil weights
    to the manure-fertilized soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Use observed years and identify the carbon values as bounds read from the published
    figure.
  - Keep annual inputs qualified for fallow years and keep the separate Swiss study
    and historical source count.
  target_ids:
  - habitatmech:GOLD.f4b3e65e7c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/manure_fertilized.yaml
    role: Authoritative study graph
limitations:
- This is a long-term contrast of fixed treatment strips. The mean of three crop sections
  does not supply independent randomized strip replicates.
- The stock calculation adjusts for soil mass. The archive estimated the initial 1843
  stock, and no carbon accumulation rate is inferred here.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T194328Z-manure-soil-applied-graph-and-citation
  relationship: The prior review documents the source identity and its existing qualifications.
```
