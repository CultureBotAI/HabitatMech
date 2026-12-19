# Recoverable soil fungi across land uses at two elevations in Choachí páramo

- Review: 20261219T024019Z-choachi-paramo-land-use-and-soil-microbial-counts
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T02:38:58.970604Z
- Finished UTC: 2026-12-19T02:40:19.098610Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two recoverable fungal groups had numerically higher counts in native soil at Choachí. The published comparisons detected no significant difference by land use or elevation.

## Scope And Provenance

Colony counts for two functional groups of fungi in topsoil from six areas of Choachí páramo.

Selection: The native GOLD soil is defined by high-elevation páramo. The sampled areas are in that ecosystem and include native vegetation and established agricultural uses.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e069fc7501fe17ec3e34a2278c6221dde0751159.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.f792fe3780 | The native validation passed. |

## Scientific And Domain Assessments

### Recoverable soil fungi across land uses at two elevations in Choachí páramo

evidence: supported. Targets: habitatmech:GOLD.f792fe3780.

Farfán and colleagues sampled the upper 30 cm of soil in July 2018 under native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and 2,970 m. Each land use occupied one mapped area per elevation. Three composite samples of ten subsamples each were collected per area. At 3,100 m, the phosphate-solubilizing fungal count was approximately 16,000 CFU per g dry soil under native páramo vegetation and approximately 2,500 under potato cultivation. At 2,970 m the native soil gave approximately 20,000 CFU/g. All six bars in Figure 3C share both comparison letters. The displayed counts describe the sampled soil and the authors detected no land-use or elevation difference. Figure 3E shows approximately 120,000 CFU of cellulose-degrading fungi per g dry soil in the native páramo at each elevation. The corresponding pasture means were about 27,000 at 3,100 m and 8,000 at 2,970 m. The potato-soil means lie near the baseline. All six bars share the same land-use and elevation letters.

## Findings

### F1: The existing hydrolase graph omits the separate fungal measurements in Figure 3

minor / open / confirmed; issue key: choachi-paramo-land-use-and-soil-microbial-counts.

Farfán and colleagues sampled the upper 30 cm of soil in July 2018 under native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and 2,970 m. Each land use occupied one mapped area per elevation. Three composite samples of ten subsamples each were collected per area. At 3,100 m, the phosphate-solubilizing fungal count was approximately 16,000 CFU per g dry soil under native páramo vegetation and approximately 2,500 under potato cultivation. At 2,970 m the native soil gave approximately 20,000 CFU/g. All six bars in Figure 3C share both comparison letters. The displayed counts describe the sampled soil and the authors detected no land-use or elevation difference. Figure 3E shows approximately 120,000 CFU of cellulose-degrading fungi per g dry soil in the native páramo at each elevation. The corresponding pasture means were about 27,000 at 3,100 m and 8,000 at 2,970 m. The potato-soil means lie near the baseline. All six bars share the same land-use and elevation letters.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the observed fungal counts, units and nonsignificant comparisons separately from the published hydrolase assays.

- Read the Figure 3C and 3E comparisons against both the legend and the Results.
- Retain all four existing studies or graph entries and their measurements.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paramo_soil.yaml; Native identity and source attestation | supports | The native GOLD soil is defined by high-elevation páramo. The sampled areas are in that ecosystem and include native vegetation and established agricultural uses. |
| E2 | https://doi.org/10.15446/acag.v69n2.82206; Methods, Experimental design and soil sampling; Table 1 and Figure 1. | supports | Farfán and colleagues sampled the upper 30 cm of soil in July 2018 under native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100 and 2,970 m. Each land use occupied one mapped area per elevation. Three composite samples of ten subsamples each were collected per area. |
| E3 | https://doi.org/10.15446/acag.v69n2.82206; Figure 3C, p. 112, phosphate-solubilizing fungi, and microbiological analysis Results. | supports | At 3,100 m, the phosphate-solubilizing fungal count was approximately 16,000 CFU per g dry soil under native páramo vegetation and approximately 2,500 under potato cultivation. At 2,970 m the native soil gave approximately 20,000 CFU/g. All six bars in Figure 3C share both comparison letters. The displayed counts describe the sampled soil and the authors detected no land-use or elevation difference. |
| E4 | https://doi.org/10.15446/acag.v69n2.82206; Figure 3E, p. 112, cellulose-degrading fungi and figure legend. Abstract and Results. | supports | Figure 3E shows approximately 120,000 CFU of cellulose-degrading fungi per g dry soil in the native páramo at each elevation. The corresponding pasture means were about 27,000 at 3,100 m and 8,000 at 2,970 m. The potato-soil means lie near the baseline. All six bars share the same land-use and elevation letters. |

## Limits And Additional Notes

- Land use was observed, and each land-use/elevation combination was represented by one mapped area. Samples from that area do not independently replicate land-use history.
- Counts are recoverable colonies in the authors’ assays. They do not measure all soil fungi, in situ cellulose decomposition or phosphate flux.
- The Discussion states that microorganisms differed significantly. The abstract, the Results and every letter in Figure 3C and 3E support a nonsignificant comparison. The near-baseline bars cannot establish absence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T024019Z-choachi-paramo-land-use-and-soil-microbial-counts
kind: record
repository: CultureBotAI/HabitatMech
title: Recoverable soil fungi across land uses at two elevations in Choachí páramo
started_at: '2026-12-19T02:38:58.970604Z'
finished_at: '2026-12-19T02:40:19.098610Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the original Figures 1 and 3, plotted axes, shared
    comparison letters, area replication and the contradictory statement in the Discussion.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two recoverable fungal groups had numerically higher counts in native soil
  at Choachí. The published comparisons detected no significant difference by land
  use or elevation.
source:
  git_revision: e069fc7501fe17ec3e34a2278c6221dde0751159
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: 090a6771c36258724789c19e16f96bde785bf179240b41f4b9bbaae29978eb37
    role: target
  - path: reviews/structured/20261217T111535Z-choachi-paramo-soil-assay-node-types/review.yaml
    sha256: 059790df1176b8ed149677a6b3a71a8c138e1e2b85e50a033773416a9ff1c494
    role: context
targets:
- target_id: habitatmech:GOLD.f792fe3780
  label: paramo soil
  path: data/habitats/terrestrial/paramo_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
scope:
  description: Colony counts for two functional groups of fungi in topsoil from six
    areas of Choachí páramo.
  selection: The native GOLD soil is defined by high-elevation páramo. The sampled
    areas are in that ecosystem and include native vegetation and established agricultural
    uses.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.f792fe3780
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paramo_soil.yaml
  locator: Native identity and source attestation
  summary: The native GOLD soil is defined by high-elevation páramo. The sampled areas
    are in that ecosystem and include native vegetation and established agricultural
    uses.
  snapshot_sha256: 090a6771c36258724789c19e16f96bde785bf179240b41f4b9bbaae29978eb37
  accessed_at: '2026-12-19T02:40:19.098610Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Methods, Experimental design and soil sampling; Table 1 and Figure 1.
  summary: Farfán and colleagues sampled the upper 30 cm of soil in July 2018 under
    native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100
    and 2,970 m. Each land use occupied one mapped area per elevation. Three composite
    samples of ten subsamples each were collected per area.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-19T02:40:19.098610Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Figure 3C, p. 112, phosphate-solubilizing fungi, and microbiological analysis
    Results.
  summary: At 3,100 m, the phosphate-solubilizing fungal count was approximately 16,000
    CFU per g dry soil under native páramo vegetation and approximately 2,500 under
    potato cultivation. At 2,970 m the native soil gave approximately 20,000 CFU/g.
    All six bars in Figure 3C share both comparison letters. The displayed counts
    describe the sampled soil and the authors detected no land-use or elevation difference.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-19T02:40:19.098610Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.15446/acag.v69n2.82206
  locator: Figure 3E, p. 112, cellulose-degrading fungi and figure legend. Abstract
    and Results.
  summary: Figure 3E shows approximately 120,000 CFU of cellulose-degrading fungi
    per g dry soil in the native páramo at each elevation. The corresponding pasture
    means were about 27,000 at 3,100 m and 8,000 at 2,970 m. The potato-soil means
    lie near the baseline. All six bars share the same land-use and elevation letters.
  snapshot_sha256: 8948f43f0b830b49b212fe13986a07941e4636b29f57a1c73ead038a8f6ff518
  accessed_at: '2026-12-19T02:40:19.098610Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/paramo_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/choachi-paramo-land-use-and-soil-microbial-counts/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/choachi-paramo-land-use-and-soil-microbial-counts/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-muscle-field-review-c384/.temp/choachi-paramo-land-use-and-soil-microbial-counts/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Recoverable soil fungi across land uses at two elevations in Choachí páramo
  outcome: supported
  summary: Farfán and colleagues sampled the upper 30 cm of soil in July 2018 under
    native páramo vegetation, grazed pasture and recently harvested potatoes at 3,100
    and 2,970 m. Each land use occupied one mapped area per elevation. Three composite
    samples of ten subsamples each were collected per area. At 3,100 m, the phosphate-solubilizing
    fungal count was approximately 16,000 CFU per g dry soil under native páramo vegetation
    and approximately 2,500 under potato cultivation. At 2,970 m the native soil gave
    approximately 20,000 CFU/g. All six bars in Figure 3C share both comparison letters.
    The displayed counts describe the sampled soil and the authors detected no land-use
    or elevation difference. Figure 3E shows approximately 120,000 CFU of cellulose-degrading
    fungi per g dry soil in the native páramo at each elevation. The corresponding
    pasture means were about 27,000 at 3,100 m and 8,000 at 2,970 m. The potato-soil
    means lie near the baseline. All six bars share the same land-use and elevation
    letters.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: choachi-paramo-land-use-and-soil-microbial-counts
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing hydrolase graph omits the separate fungal measurements in Figure
    3
  description: Farfán and colleagues sampled the upper 30 cm of soil in July 2018
    under native páramo vegetation, grazed pasture and recently harvested potatoes
    at 3,100 and 2,970 m. Each land use occupied one mapped area per elevation. Three
    composite samples of ten subsamples each were collected per area. At 3,100 m,
    the phosphate-solubilizing fungal count was approximately 16,000 CFU per g dry
    soil under native páramo vegetation and approximately 2,500 under potato cultivation.
    At 2,970 m the native soil gave approximately 20,000 CFU/g. All six bars in Figure
    3C share both comparison letters. The displayed counts describe the sampled soil
    and the authors detected no land-use or elevation difference. Figure 3E shows
    approximately 120,000 CFU of cellulose-degrading fungi per g dry soil in the native
    páramo at each elevation. The corresponding pasture means were about 27,000 at
    3,100 m and 8,000 at 2,970 m. The potato-soil means lie near the baseline. All
    six bars share the same land-use and elevation letters.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the observed fungal counts, units and nonsignificant comparisons
    separately from the published hydrolase assays.
  finding_ids:
  - F1
  acceptance_checks:
  - Read the Figure 3C and 3E comparisons against both the legend and the Results.
  - Retain all four existing studies or graph entries and their measurements.
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Authoritative study graph
limitations:
- Land use was observed, and each land-use/elevation combination was represented by
  one mapped area. Samples from that area do not independently replicate land-use
  history.
- Counts are recoverable colonies in the authors’ assays. They do not measure all
  soil fungi, in situ cellulose decomposition or phosphate flux.
- The Discussion states that microorganisms differed significantly. The abstract,
  the Results and every letter in Figure 3C and 3E support a nonsignificant comparison.
  The near-baseline bars cannot establish absence.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T111535Z-choachi-paramo-soil-assay-node-types
  relationship: The previous Choachí review concerns enzyme activity. Colony counts
    come from the same field samples and publication.
```
