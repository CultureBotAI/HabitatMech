# Mineralization of labelled glucose and palmitic acid in bulk soil from a German beech forest

- Review: 20261220T084655Z-northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T08:37:05.878801Z
- Finished UTC: 2026-12-20T08:46:55.677062Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At the end of the incubation the proportion of each labelled substrate mineralized was higher for glucose than for palmitic acid in the bulk soil of each sampled depth at the loess site. Both proportions were smaller in subsoil. These are descriptive estimates from the published trajectories.

## Scope And Provenance

Herre et al. followed the fraction of added substrate carbon recovered as respired carbon dioxide during an 82-day laboratory comparison of glucose and palmitic acid. The observations here are from the bulk soil of the loess-derived beech forest, at two sampled depths.

Selection: Herre et al. sampled bulk and rhizosphere soil separately at 0–10 and 30–50 cm in April 2017 at three northern German beech stands. The LS panels represent a Luvisol on loess at one of these stands. Figure 3 separates the bulk soil incubations with carbon-14-labelled glucose or palmitic acid from the corresponding rhizosphere incubations. Both substrates were followed for 82 days.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5e43b178628d4cc633c7319244b5caee5d6c9fd9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcf29a5536 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml | generated | forest bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.bcf29a5536 | The native validation passed. |

## Scientific And Domain Assessments

### How much of the applied glucose and palmitic acid carbon was mineralized in the two sampled depths of bulk forest soil from the loess site?

evidence: supported. Targets: habitatmech:GOLD.bcf29a5536.

At the end of the incubation the proportion of each labelled substrate mineralized was higher for glucose than for palmitic acid in the bulk soil of each sampled depth at the loess site. Both proportions were smaller in subsoil. These are descriptive estimates from the published trajectories.

## Findings

### F1: The existing forest bulk soil studies do not give substrate-specific labelled carbon mineralization at the two sampled depths of the loess forest.

minor / open / confirmed; issue key: northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization.

The study reports distinct cumulative recoveries for the two added carbon substrates and separates bulk-soil observations by depth. These results are directly available from the original figure.

## Recommended Actions And Acceptance Checks

### ACT1

Add the figure-specific measured substrate carbon mineralization in the loess forest bulk soil and retain its depth, input denominator and replication limits.

- Confirm the sampled stand, depth, bulk versus rhizosphere legend, two added substrates, terminal sampling time, recovery denominator and plotted approximate estimates.
- Check that no aggregate range was assigned to an individual soil and that the replicated enzyme assays did not supply a replicate count for the tracer curves.
- Preserve the three previous owner graphs, earlier history, source assertions, all nodes and edges. Verify only this one owner changes after native projection.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml; Habitat definition, source assertions and three previously curated studies | supports | Herre et al. followed the fraction of added substrate carbon recovered as respired carbon dioxide during an 82-day laboratory comparison of glucose and palmitic acid. The observations here are from the bulk soil of the loess-derived beech forest, at two sampled depths. |
| E2 | https://doi.org/10.1016/j.soilbio.2022.108775; Publisher sampling-sites section and abstract; Figure 3, middle upper and lower panels labelled LS, legend, endpoint at 82 days | supports | Herre et al. sampled bulk and rhizosphere soil separately at 0–10 and 30–50 cm in April 2017 at three northern German beech stands. The LS panels represent a Luvisol on loess at one of these stands. Figure 3 separates the bulk soil incubations with carbon-14-labelled glucose or palmitic acid from the corresponding rhizosphere incubations. Both substrates were followed for 82 days. |
| E3 | https://doi.org/10.1016/j.soilbio.2022.108775; Figure 3, upper middle panel labelled LS, 0–10 cm, blue solid circles for glucose and blue dashed triangles for palmitic acid, terminal day 82, ordinate in percent of substrate input | supports | At day 82 in the loess-site 0–10 cm bulk soil, the approximate proportions of each input recovered as carbon dioxide were 66–67% for glucose and 52% for palmitic acid. These graphical estimates use the final blue circle and blue triangle in the upper middle panel of Figure 3. Each percentage is relative to its own added substrate. |
| E4 | https://doi.org/10.1016/j.soilbio.2022.108775; Figure 3, lower middle panel labelled LS, 30–50 cm, last blue solid circle and dashed triangle, terminal day 82, ordinate in percent of substrate input | supports | At day 82 in the loess-site 30–50 cm bulk soil, approximately 49% of the glucose input and 10% of the palmitic acid input had mineralized (Figure 3, lower middle panel, blue circle and triangle). The displayed trajectories have no error bars or pairwise statistical test. The depth comparison is descriptive and applies to this sampled stand. |

## Limits And Additional Notes

- Figure 3 presents a time series for each material and substrate without visible uncertainty or a pairwise test. Independent incubation counts could not be established from the accessible primary material. The n of three in supplementary Table 3 belongs to separate enzyme outcomes.
- The single loess-derived forest represents one field source. The sampled depth, individual soil properties and field site cannot be assigned independent causal effects. Values are from incubated bulk-soil material.
- Tracer-derived substrate mineralization is distinct from mineralization of native soil carbon, priming relative to controls, isotope incorporation into microbial biomass and an in-situ flux. The figure does not identify microbial contributors.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T084655Z-northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization
kind: record
repository: CultureBotAI/HabitatMech
title: Mineralization of labelled glucose and palmitic acid in bulk soil from a German
  beech forest
started_at: '2026-12-20T08:37:05.878801Z'
finished_at: '2026-12-20T08:46:55.677062Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the sampling description and abstract in the publisher
    preview and inspected the high-resolution original Figures 1–3 and supplementary
    tables. Checked the color and plotting symbols, calibrated each loess endpoint
    against the vertical axis and compared the source compartments.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At the end of the incubation the proportion of each labelled substrate mineralized
  was higher for glucose than for palmitic acid in the bulk soil of each sampled depth
  at the loess site. Both proportions were smaller in subsoil. These are descriptive
  estimates from the published trajectories.
source:
  git_revision: 5e43b178628d4cc633c7319244b5caee5d6c9fd9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
    sha256: cc5c0ca02d504f7c069fbfd01ea9d9b90761637f16fcab227d56b849951b6623
    role: target
  - path: reviews/structured/20261218T061702Z-zhaotuan-forest-bulk-soil-biomass/review.yaml
    sha256: 75cd0bef971cc1bb507d00efd86c162763dd09124166ddd54936bfe203517771
    role: context
targets:
- target_id: habitatmech:GOLD.bcf29a5536
  label: forest bulk soil
  path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
scope:
  description: Herre et al. followed the fraction of added substrate carbon recovered
    as respired carbon dioxide during an 82-day laboratory comparison of glucose and
    palmitic acid. The observations here are from the bulk soil of the loess-derived
    beech forest, at two sampled depths.
  selection: Herre et al. sampled bulk and rhizosphere soil separately at 0–10 and
    30–50 cm in April 2017 at three northern German beech stands. The LS panels represent
    a Luvisol on loess at one of these stands. Figure 3 separates the bulk soil incubations
    with carbon-14-labelled glucose or palmitic acid from the corresponding rhizosphere
    incubations. Both substrates were followed for 82 days.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcf29a5536
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  locator: Habitat definition, source assertions and three previously curated studies
  summary: Herre et al. followed the fraction of added substrate carbon recovered
    as respired carbon dioxide during an 82-day laboratory comparison of glucose and
    palmitic acid. The observations here are from the bulk soil of the loess-derived
    beech forest, at two sampled depths.
  snapshot_sha256: cc5c0ca02d504f7c069fbfd01ea9d9b90761637f16fcab227d56b849951b6623
  accessed_at: '2026-12-20T08:46:55.677062Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108775
  locator: Publisher sampling-sites section and abstract; Figure 3, middle upper and
    lower panels labelled LS, legend, endpoint at 82 days
  summary: Herre et al. sampled bulk and rhizosphere soil separately at 0–10 and 30–50
    cm in April 2017 at three northern German beech stands. The LS panels represent
    a Luvisol on loess at one of these stands. Figure 3 separates the bulk soil incubations
    with carbon-14-labelled glucose or palmitic acid from the corresponding rhizosphere
    incubations. Both substrates were followed for 82 days.
  snapshot_sha256: 1be0ba7f2d4dc5fc423950554cd02aaa5e76fe646e1afc8dfb91cdb15be859a3
  accessed_at: '2026-12-20T08:46:55.677062Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108775
  locator: Figure 3, upper middle panel labelled LS, 0–10 cm, blue solid circles for
    glucose and blue dashed triangles for palmitic acid, terminal day 82, ordinate
    in percent of substrate input
  summary: At day 82 in the loess-site 0–10 cm bulk soil, the approximate proportions
    of each input recovered as carbon dioxide were 66–67% for glucose and 52% for
    palmitic acid. These graphical estimates use the final blue circle and blue triangle
    in the upper middle panel of Figure 3. Each percentage is relative to its own
    added substrate.
  snapshot_sha256: b17e8346f4cff8e1477960d40beb8c0850d99888a88c222ca8e91344c5447194
  accessed_at: '2026-12-20T08:46:55.677062Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2022.108775
  locator: Figure 3, lower middle panel labelled LS, 30–50 cm, last blue solid circle
    and dashed triangle, terminal day 82, ordinate in percent of substrate input
  summary: At day 82 in the loess-site 30–50 cm bulk soil, approximately 49% of the
    glucose input and 10% of the palmitic acid input had mineralized (Figure 3, lower
    middle panel, blue circle and triangle). The displayed trajectories have no error
    bars or pairwise statistical test. The depth comparison is descriptive and applies
    to this sampled stand.
  snapshot_sha256: b17e8346f4cff8e1477960d40beb8c0850d99888a88c222ca8e91344c5447194
  accessed_at: '2026-12-20T08:46:55.677062Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How much of the applied glucose and palmitic acid carbon was mineralized
    in the two sampled depths of bulk forest soil from the loess site?
  outcome: supported
  summary: At the end of the incubation the proportion of each labelled substrate
    mineralized was higher for glucose than for palmitic acid in the bulk soil of
    each sampled depth at the loess site. Both proportions were smaller in subsoil.
    These are descriptive estimates from the published trajectories.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: northern-german-beech-forest-bulk-soil-and-labelled-carbon-mineralization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The existing forest bulk soil studies do not give substrate-specific labelled
    carbon mineralization at the two sampled depths of the loess forest.
  description: The study reports distinct cumulative recoveries for the two added
    carbon substrates and separates bulk-soil observations by depth. These results
    are directly available from the original figure.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the figure-specific measured substrate carbon mineralization in
    the loess forest bulk soil and retain its depth, input denominator and replication
    limits.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the sampled stand, depth, bulk versus rhizosphere legend, two added substrates,
    terminal sampling time, recovery denominator and plotted approximate estimates.
  - Check that no aggregate range was assigned to an individual soil and that the
    replicated enzyme assays did not supply a replicate count for the tracer curves.
  - Preserve the three previous owner graphs, earlier history, source assertions,
    all nodes and edges. Verify only this one owner changes after native projection.
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative study graph
limitations:
- Figure 3 presents a time series for each material and substrate without visible
  uncertainty or a pairwise test. Independent incubation counts could not be established
  from the accessible primary material. The n of three in supplementary Table 3 belongs
  to separate enzyme outcomes.
- The single loess-derived forest represents one field source. The sampled depth,
  individual soil properties and field site cannot be assigned independent causal
  effects. Values are from incubated bulk-soil material.
- Tracer-derived substrate mineralization is distinct from mineralization of native
  soil carbon, priming relative to controls, isotope incorporation into microbial
  biomass and an in-situ flux. The figure does not identify microbial contributors.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T061702Z-zhaotuan-forest-bulk-soil-biomass
  relationship: follows_up
```
