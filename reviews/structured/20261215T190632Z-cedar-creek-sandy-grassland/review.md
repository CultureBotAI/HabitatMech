# Plant diversity and soil carbon in the Cedar Creek grassland restoration experiment

- Review: 20261215T190632Z-cedar-creek-sandy-grassland
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T19:05:23.374516Z
- Finished UTC: 2026-12-15T19:06:32.632947Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

A randomized field experiment compared changes in soil carbon across plant diversity treatments on sandy soil. Measured surface concentrations and estimated stocks to 60 cm both rose more in sixteen-species plots than in monocultures across 22 growing seasons.

## Scope And Provenance

Sandy grassland soil in the Cedar Creek restoration experiment in Minnesota, 1994–2015.

Selection: The authors identify the substrate as more than 90% sand and provide repeated soil measurements in randomly assigned plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.71d0a34937 | data/habitats/terrestrial/sandy_grassland_soil.yaml | generated | sandy grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.71d0a34937 | The native validation passed. |

## Scientific And Domain Assessments

### Experimental richness, measured concentration and estimated profile stocks

evidence: supported. Targets: habitatmech:GOLD.71d0a34937.

The experimental treatment supports a site-specific effect of planted richness. The concentration and stock measurements cover different depth intervals, and the latter also depends on the authors’ bulk-density assumptions.

## Findings

### F1: The sandy grassland soil record lacks the Cedar Creek field comparison of planted diversity

minor / open / confirmed; issue key: cedar-creek-sandy-grassland.

The existing Oklahoma graph describes a laboratory pH assay. The Cedar Creek field experiment separately documents soil carbon changes across planted richness treatments in restored sandy grassland.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Cedar Creek planting treatment, measured carbon concentrations in the upper 20 cm and estimated stocks in the upper 60 cm.

- Retain the existing assay graph and its evidence.
- Match the 1994 and 2015 endpoint means to the correct treatment, depth, units and number of plots.
- State how the authors estimated profile stocks and identify direct concentration measurements separately.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sandy_grassland_soil.yaml; GOLD source path and existing Oklahoma pH assay graph | supports | The native owner is sandy grassland soil. Its existing graph describes a separate experiment. |
| E2 | https://doi.org/10.1038/s41467-019-08636-w; Discussion and Methods, experimental design, soil carbon measurement and stock calculations | supports | The original field study documents the sandy soil, five randomized richness treatments, repeated carbon concentration measurements, and stock estimation. |
| E3 | https://doi.org/10.1038/s41467-019-08636-w; Author supplement, Tables 2–6 and 13 | supports | The tables identify treatment-specific sample sizes, mean carbon concentrations, profile stocks and fitted richness effects, plus the bulk-density data used in the stock calculation. |

## Limits And Additional Notes

- The experiment began after soil removal on a previously farmed field. Weeding and annual spring burning were part of the management regime.
- Supplementary Tables 1–3 report 152 plots from the 168 plots in the initial design.
- The Methods date bulk-density sampling to June 2017, while the heading of Supplementary Table 13 says 2018. The stock estimates are those published by the authors.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T190632Z-cedar-creek-sandy-grassland
kind: record
repository: CultureBotAI/HabitatMech
title: Plant diversity and soil carbon in the Cedar Creek grassland restoration experiment
started_at: '2026-12-15T19:05:23.374516Z'
finished_at: '2026-12-15T19:06:32.632947Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the site and randomization in the published
    article, traced both outcome series to Supplementary Tables 2–6, and compared
    the bulk-density dates in the Methods and Table 13.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: A randomized field experiment compared changes in soil carbon across plant
  diversity treatments on sandy soil. Measured surface concentrations and estimated
  stocks to 60 cm both rose more in sixteen-species plots than in monocultures across
  22 growing seasons.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/sandy_grassland_soil.yaml
    sha256: d13ab14c4134f33b5840d035e296a50da91a085402ddf79fc6e3304d119d77dc
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261211T145056Z-texture-qualified-soil-experiments/review.yaml
    sha256: e4bc4534d24f326d2ad00be2c98f91a34b080a773a32a22bece6f8a5828a6832
    role: context
targets:
- target_id: habitatmech:GOLD.71d0a34937
  label: sandy grassland soil
  path: data/habitats/terrestrial/sandy_grassland_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
scope:
  description: Sandy grassland soil in the Cedar Creek restoration experiment in Minnesota,
    1994–2015.
  selection: The authors identify the substrate as more than 90% sand and provide
    repeated soil measurements in randomly assigned plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.71d0a34937
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sandy_grassland_soil.yaml
  locator: GOLD source path and existing Oklahoma pH assay graph
  summary: The native owner is sandy grassland soil. Its existing graph describes
    a separate experiment.
  snapshot_sha256: d13ab14c4134f33b5840d035e296a50da91a085402ddf79fc6e3304d119d77dc
  accessed_at: '2026-12-15T19:06:32.632947Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-08636-w
  locator: Discussion and Methods, experimental design, soil carbon measurement and
    stock calculations
  summary: The original field study documents the sandy soil, five randomized richness
    treatments, repeated carbon concentration measurements, and stock estimation.
  snapshot_sha256: f69257f9e37aae300d960fcb1f63646aeb9b8c80af8c6145b96020cf0a5f2e60
  accessed_at: '2026-12-15T19:06:32.632947Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-019-08636-w
  locator: Author supplement, Tables 2–6 and 13
  summary: The tables identify treatment-specific sample sizes, mean carbon concentrations,
    profile stocks and fitted richness effects, plus the bulk-density data used in
    the stock calculation.
  snapshot_sha256: 71408f4245d208ada9b9638285f454020ccfb9ca201d3f2defe58adcfcfe9854
  accessed_at: '2026-12-15T19:06:32.632947Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/sandy_grassland_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cedar-creek-sandy-grassland/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cedar-creek-sandy-grassland/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/cedar-creek-sandy-grassland/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.71d0a34937
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Experimental richness, measured concentration and estimated profile stocks
  outcome: supported
  summary: The experimental treatment supports a site-specific effect of planted richness.
    The concentration and stock measurements cover different depth intervals, and
    the latter also depends on the authors’ bulk-density assumptions.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: cedar-creek-sandy-grassland
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sandy grassland soil record lacks the Cedar Creek field comparison of
    planted diversity
  description: The existing Oklahoma graph describes a laboratory pH assay. The Cedar
    Creek field experiment separately documents soil carbon changes across planted
    richness treatments in restored sandy grassland.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Cedar Creek planting treatment, measured carbon concentrations
    in the upper 20 cm and estimated stocks in the upper 60 cm.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the existing assay graph and its evidence.
  - Match the 1994 and 2015 endpoint means to the correct treatment, depth, units
    and number of plots.
  - State how the authors estimated profile stocks and identify direct concentration
    measurements separately.
  target_ids:
  - habitatmech:GOLD.71d0a34937
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_grassland_soil.yaml
    role: Authoritative study graph
limitations:
- The experiment began after soil removal on a previously farmed field. Weeding and
  annual spring burning were part of the management regime.
- Supplementary Tables 1–3 report 152 plots from the 168 plots in the initial design.
- The Methods date bulk-density sampling to June 2017, while the heading of Supplementary
  Table 13 says 2018. The stock estimates are those published by the authors.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T145056Z-texture-qualified-soil-experiments
  relationship: Earlier review of the laboratory pH assay for sandy grassland soil
```
