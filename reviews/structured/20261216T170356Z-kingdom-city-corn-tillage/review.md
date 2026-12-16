# Natural-rainfall erosion in tilled and no-till Missouri corn plots

- Review: 20261216T170356Z-kingdom-city-corn-tillage
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T17:02:41.559551Z
- Finished UTC: 2026-12-16T17:03:56.993713Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Ghidey and Alberts studied natural-rainfall erosion near Kingdom City, Missouri, on Mexico silt loam over a claypan. The 3.2 × 27.4 m plots had slopes of 3.0–3.5%. Four randomized blocks each contained seven crop and management combinations. The selected two arms grew continuous corn. Conventional management included spring moldboard plowing, disking, planting and weed cultivation. No-till used a coulter to open a narrow planting strip. During the first 30 days after planting, the average soil loss under no-till was about 89% lower than under conventional management. Table 2 gives 0.80 and 7.12, respectively (groups c and a). Table 2 and the adjacent figure axes print Mg h⁻¹ for period or cumulative loss even though the Methods give a plot-integrated collection. The relative comparison 1 − 0.80/7.12 does not require resolving that unit abbreviation.

## Scope And Provenance

Assess the continuous-corn no-till and conventional arms of the field experiment at Kingdom City during the seedbed period.

Selection: This maintained ENVO agricultural ecosystem is the managed land system. PREGO reports 31 taxon associations, of which the ranked inventory displays 25. The cultivated corn plots at the Missouri research farm are an independent field example. The earlier agricultural-soil split distinguished the material from the ecosystem.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000077 | data/habitats/terrestrial/agricultural_ecosystem.yaml | generated | agricultural ecosystem |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000077 | The native validation passed. |
| overlay | passed | True | ENVO:00000077 | The native validation passed. |
| strict | passed | True | ENVO:00000077 | The native validation passed. |

## Scientific And Domain Assessments

### Soil loss and surface runoff in the corn seedbed during the first month after planting

evidence: supported. Targets: ENVO:00000077.

During the first 30 days after planting, the average soil loss under no-till was about 89% lower than under conventional management. Table 2 gives 0.80 and 7.12, respectively (groups c and a). Table 2 and the adjacent figure axes print Mg h⁻¹ for period or cumulative loss even though the Methods give a plot-integrated collection. The relative comparison 1 − 0.80/7.12 does not require resolving that unit abbreviation. For the same continuous-corn seedbed comparison Table 1 reports average runoff of 23.9 mm under no-till (group a) and 22.1 mm under conventional management (ab). They share a group at the 5% criterion. This test cannot establish an increase or equivalence in seedbed runoff. The significant tillage response reported after averaging over crops, and annual runoff results, have different denominators. The records cover the 1983–1994 tillage years in the same field plots, excluding the 1982 establishment year. Replication is four plots per treatment. Repeated years, runoff events and tank subsamples do not add independent field plots. Tank volumes and gravimetric sediment concentrations were used to calculate plot loss. Some collections combined rain events. Neither the residue cover nor the disturbance component was varied independently within the selected contrast.

## Findings

### F1: The agricultural ecosystem record lacks the randomized corn seedbed tillage comparison

minor / open / confirmed; issue key: kingdom-city-corn-tillage.

The existing Ryals and Silver graph concerns one compost application in grazed California grasslands. It provides no field tillage contrast for soil export and runoff from a row-crop seedbed. The independent native definition finding remains open.

## Recommended Actions And Acceptance Checks

### ACT1

Add the separate measured soil-loss and runoff comparisons in continuous corn under no-till and conventional management.

- Preserve the California compost graph, prior finding history, frozen PREGO evidence and agricultural-soil distinction.
- Verify both original tables, the physical units and exact grouping letters for the same crop and stage, and the distinction from pooled crop responses.
- Verify canary bytes, narrow source-file changes, schema and evidence checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/agricultural_ecosystem.yaml; Agricultural ecosystem owner and PREGO source attestation | supports | This maintained ENVO agricultural ecosystem is the managed land system. PREGO reports 31 taxon associations, of which the ranked inventory displays 25. The cultivated corn plots at the Missouri research farm are an independent field example. The earlier agricultural-soil split distinguished the material from the ecosystem. |
| E2 | curation/causal_graphs/agricultural_ecosystem.yaml; Earlier California grazed-grassland compost trial | supports | The existing Ryals and Silver graph concerns one compost application in grazed California grasslands. It provides no field tillage contrast for soil export and runoff from a row-crop seedbed. The independent native definition finding remains open. |
| E3 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; F30 compost coverage and F31 definition residual | supports | The earlier assessment resolved the compost evidence gap and left the agricultural ecosystem definition finding open. |
| E4 | https://doi.org/10.1080/00224561.1998.12457201; Ghidey and Alberts (1998), pp. 65–69, original Methods and Tables 1–2, continuous corn seedbed cells | supports | Ghidey and Alberts studied natural-rainfall erosion near Kingdom City, Missouri, on Mexico silt loam over a claypan. The 3.2 × 27.4 m plots had slopes of 3.0–3.5%. Four randomized blocks each contained seven crop and management combinations. The selected two arms grew continuous corn. Conventional management included spring moldboard plowing, disking, planting and weed cultivation. No-till used a coulter to open a narrow planting strip. During the first 30 days after planting, the average soil loss under no-till was about 89% lower than under conventional management. Table 2 gives 0.80 and 7.12, respectively (groups c and a). Table 2 and the adjacent figure axes print Mg h⁻¹ for period or cumulative loss even though the Methods give a plot-integrated collection. The relative comparison 1 − 0.80/7.12 does not require resolving that unit abbreviation. For the same continuous-corn seedbed comparison Table 1 reports average runoff of 23.9 mm under no-till (group a) and 22.1 mm under conventional management (ab). They share a group at the 5% criterion. This test cannot establish an increase or equivalence in seedbed runoff. The significant tillage response reported after averaging over crops, and annual runoff results, have different denominators. |

## Limits And Additional Notes

- This maintained ENVO agricultural ecosystem is the managed land system. PREGO reports 31 taxon associations, of which the ranked inventory displays 25. The cultivated corn plots at the Missouri research farm are an independent field example. The earlier agricultural-soil split distinguished the material from the ecosystem.
- The records cover the 1983–1994 tillage years in the same field plots, excluding the 1982 establishment year. Replication is four plots per treatment. Repeated years, runoff events and tank subsamples do not add independent field plots. Tank volumes and gravimetric sediment concentrations were used to calculate plot loss. Some collections combined rain events. Neither the residue cover nor the disturbance component was varied independently within the selected contrast.
- The definition finding and previously resolved compost graph finding have separate histories. This study adds measured field endpoints for a single managed site.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T170356Z-kingdom-city-corn-tillage
kind: record
repository: CultureBotAI/HabitatMech
title: Natural-rainfall erosion in tilled and no-till Missouri corn plots
started_at: '2026-12-16T17:02:41.559551Z'
finished_at: '2026-12-16T17:03:56.993713Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: An independent reader checked the printed table images. In continuous
    corn the seedbed means for conventional and no-till were 22.1 (ab) and 23.9 (a)
    mm of runoff, with a shared group. Soil loss was 7.12 (a) and 0.80 (c). The table
    prints Mg h⁻¹ while the study measures erosional mass loss per area. The four
    randomized blocks each included all seven treatments. Planting to 30 days after
    planting was the common seedbed interval across management arms. Repeated observations
    were on the same plots during 1983–1994.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Ghidey and Alberts studied natural-rainfall erosion near Kingdom City, Missouri,
  on Mexico silt loam over a claypan. The 3.2 × 27.4 m plots had slopes of 3.0–3.5%.
  Four randomized blocks each contained seven crop and management combinations. The
  selected two arms grew continuous corn. Conventional management included spring
  moldboard plowing, disking, planting and weed cultivation. No-till used a coulter
  to open a narrow planting strip. During the first 30 days after planting, the average
  soil loss under no-till was about 89% lower than under conventional management.
  Table 2 gives 0.80 and 7.12, respectively (groups c and a). Table 2 and the adjacent
  figure axes print Mg h⁻¹ for period or cumulative loss even though the Methods give
  a plot-integrated collection. The relative comparison 1 − 0.80/7.12 does not require
  resolving that unit abbreviation.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/agricultural_ecosystem.yaml
    sha256: 8b3f401a903205f9866297890174b9f82fd42516c93f88051b7425242e4185e3
    role: target
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261211T141738Z-rangeland-field-compost-responses/review.yaml
    sha256: 1b57bf5ebce97583453d57d304ec256320e26ec4a8ec36a18533fb0c7f40a8d9
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: ENVO:00000077
  label: agricultural ecosystem
  path: data/habitats/terrestrial/agricultural_ecosystem.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
scope:
  description: Assess the continuous-corn no-till and conventional arms of the field
    experiment at Kingdom City during the seedbed period.
  selection: This maintained ENVO agricultural ecosystem is the managed land system.
    PREGO reports 31 taxon associations, of which the ranked inventory displays 25.
    The cultivated corn plots at the Missouri research farm are an independent field
    example. The earlier agricultural-soil split distinguished the material from the
    ecosystem.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000077
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/agricultural_ecosystem.yaml
  locator: Agricultural ecosystem owner and PREGO source attestation
  summary: This maintained ENVO agricultural ecosystem is the managed land system.
    PREGO reports 31 taxon associations, of which the ranked inventory displays 25.
    The cultivated corn plots at the Missouri research farm are an independent field
    example. The earlier agricultural-soil split distinguished the material from the
    ecosystem.
  snapshot_sha256: 8b3f401a903205f9866297890174b9f82fd42516c93f88051b7425242e4185e3
  accessed_at: '2026-12-16T17:03:56.993713Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/agricultural_ecosystem.yaml
  locator: Earlier California grazed-grassland compost trial
  summary: The existing Ryals and Silver graph concerns one compost application in
    grazed California grasslands. It provides no field tillage contrast for soil export
    and runoff from a row-crop seedbed. The independent native definition finding
    remains open.
  snapshot_sha256: af778cb6e78eb6cf8e67e08ab3337f2c8c0cafd8899912aaa27d26e9694cd3af
  accessed_at: '2026-12-16T17:03:56.993713Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: F30 compost coverage and F31 definition residual
  summary: The earlier assessment resolved the compost evidence gap and left the agricultural
    ecosystem definition finding open.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-16T17:03:56.993713Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1080/00224561.1998.12457201
  locator: Ghidey and Alberts (1998), pp. 65–69, original Methods and Tables 1–2,
    continuous corn seedbed cells
  summary: Ghidey and Alberts studied natural-rainfall erosion near Kingdom City,
    Missouri, on Mexico silt loam over a claypan. The 3.2 × 27.4 m plots had slopes
    of 3.0–3.5%. Four randomized blocks each contained seven crop and management combinations.
    The selected two arms grew continuous corn. Conventional management included spring
    moldboard plowing, disking, planting and weed cultivation. No-till used a coulter
    to open a narrow planting strip. During the first 30 days after planting, the
    average soil loss under no-till was about 89% lower than under conventional management.
    Table 2 gives 0.80 and 7.12, respectively (groups c and a). Table 2 and the adjacent
    figure axes print Mg h⁻¹ for period or cumulative loss even though the Methods
    give a plot-integrated collection. The relative comparison 1 − 0.80/7.12 does
    not require resolving that unit abbreviation. For the same continuous-corn seedbed
    comparison Table 1 reports average runoff of 23.9 mm under no-till (group a) and
    22.1 mm under conventional management (ab). They share a group at the 5% criterion.
    This test cannot establish an increase or equivalence in seedbed runoff. The significant
    tillage response reported after averaging over crops, and annual runoff results,
    have different denominators.
  snapshot_sha256: 8579f57d23c43dee9fb11a27dcc3ba549e5280d3de7f1f802a477657160ec236
  accessed_at: '2026-12-16T17:03:56.993713Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_ecosystem.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/kingdom-city-corn-tillage/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/kingdom-city-corn-tillage/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/kingdom-city-corn-tillage/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000077
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Soil loss and surface runoff in the corn seedbed during the first month after
    planting
  outcome: supported
  summary: During the first 30 days after planting, the average soil loss under no-till
    was about 89% lower than under conventional management. Table 2 gives 0.80 and
    7.12, respectively (groups c and a). Table 2 and the adjacent figure axes print
    Mg h⁻¹ for period or cumulative loss even though the Methods give a plot-integrated
    collection. The relative comparison 1 − 0.80/7.12 does not require resolving that
    unit abbreviation. For the same continuous-corn seedbed comparison Table 1 reports
    average runoff of 23.9 mm under no-till (group a) and 22.1 mm under conventional
    management (ab). They share a group at the 5% criterion. This test cannot establish
    an increase or equivalence in seedbed runoff. The significant tillage response
    reported after averaging over crops, and annual runoff results, have different
    denominators. The records cover the 1983–1994 tillage years in the same field
    plots, excluding the 1982 establishment year. Replication is four plots per treatment.
    Repeated years, runoff events and tank subsamples do not add independent field
    plots. Tank volumes and gravimetric sediment concentrations were used to calculate
    plot loss. Some collections combined rain events. Neither the residue cover nor
    the disturbance component was varied independently within the selected contrast.
  target_ids:
  - ENVO:00000077
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kingdom-city-corn-tillage
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The agricultural ecosystem record lacks the randomized corn seedbed tillage
    comparison
  description: The existing Ryals and Silver graph concerns one compost application
    in grazed California grasslands. It provides no field tillage contrast for soil
    export and runoff from a row-crop seedbed. The independent native definition finding
    remains open.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the separate measured soil-loss and runoff comparisons in continuous
    corn under no-till and conventional management.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the California compost graph, prior finding history, frozen PREGO evidence
    and agricultural-soil distinction.
  - Verify both original tables, the physical units and exact grouping letters for
    the same crop and stage, and the distinction from pooled crop responses.
  - Verify canary bytes, narrow source-file changes, schema and evidence checks.
  target_ids:
  - ENVO:00000077
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_ecosystem.yaml
    role: Authoritative study graph
limitations:
- This maintained ENVO agricultural ecosystem is the managed land system. PREGO reports
  31 taxon associations, of which the ranked inventory displays 25. The cultivated
  corn plots at the Missouri research farm are an independent field example. The earlier
  agricultural-soil split distinguished the material from the ecosystem.
- The records cover the 1983–1994 tillage years in the same field plots, excluding
  the 1982 establishment year. Replication is four plots per treatment. Repeated years,
  runoff events and tank subsamples do not add independent field plots. Tank volumes
  and gravimetric sediment concentrations were used to calculate plot loss. Some collections
  combined rain events. Neither the residue cover nor the disturbance component was
  varied independently within the selected contrast.
- The definition finding and previously resolved compost graph finding have separate
  histories. This study adds measured field endpoints for a single managed site.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T141738Z-rangeland-field-compost-responses
  relationship: The earlier assessment concerns the separate California grazed-grassland
    compost field trial.
```
