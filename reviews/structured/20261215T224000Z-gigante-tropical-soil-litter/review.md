# A field litter-transfer experiment on tropical forest soil

- Review: 20261215T224000Z-gigante-tropical-soil-litter
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T22:37:59.357749Z
- Finished UTC: 2026-12-15T22:40:00.507880Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Gigante, litter addition increased mean soil respiration by 43% compared with controls during treatment years two through five. Removal reduced mean respiration by 20% over the corresponding period.

## Scope And Provenance

Bare-soil respiration measurements inside fifteen tropical forest plots on Gigante Peninsula, Panama.

Selection: The source owner includes lowland tropical forest soil. The field litter transfer supplies an experiment distinct from the existing glucose-amendment assay.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.afbd4f90f7 | data/habitats/terrestrial/tropical_forest_soil.yaml | generated | tropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.afbd4f90f7 | The native validation passed. |

## Scientific And Domain Assessments

### Litter supply and mineral-soil respiration

evidence: supported. Targets: habitatmech:GOLD.afbd4f90f7.

The stratified randomised field experiment supports opposite effects of litter addition and removal relative to controls. The response emerged after the first year and varied across months.

## Findings

### F1: The tropical forest soil graph lacks an ecosystem-scale litter input experiment

minor / open / confirmed; issue key: gigante-tropical-soil-litter.

The existing graph concerns the delivery schedule of added glucose. This independent field study altered litter inputs and measured soil respiration over several years.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two field litter treatments and measured respiration contrasts using the ambient plots as the comparator.

- Identify the five plot replicates per treatment and the stratified design.
- Keep aggregate changes and month-specific significance separate.
- Measure bare-soil CO₂ efflux and avoid assigning the carbon to an unmeasured pool.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/tropical_forest_soil.yaml; Definition, source path and existing glucose experiment | supports | This native record represents tropical forest soil. |
| E2 | https://doi.org/10.1371/journal.pone.0001299; Methods, site description and soil respiration measurements, Results and Figures 1–2 | supports | The original paper describes stratified treatment assignment and reports the field respiration responses to litter addition and removal. |
| E3 | https://doi.org/10.1371/journal.pone.0001299; Curator transcription of treatment scope, effect estimates and timing | supports | The time-averaged treatment effects were +43% and −20%, with different month-specific significance patterns. |

## Limits And Additional Notes

- The observed flux includes multiple biological sources. The authors’ hypothesis about priming of older soil carbon was not directly tested by source tracing.
- The mean treatment response covers the second through fifth treatment year at one forest site.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T224000Z-gigante-tropical-soil-litter
kind: record
repository: CultureBotAI/HabitatMech
title: A field litter-transfer experiment on tropical forest soil
started_at: '2026-12-15T22:37:59.357749Z'
finished_at: '2026-12-15T22:40:00.507880Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original open-access article. Checked plot assignment,
    litter transfer, chamber surface preparation, figure captions and the temporal
    scope of the mean contrasts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Gigante, litter addition increased mean soil respiration by 43% compared
  with controls during treatment years two through five. Removal reduced mean respiration
  by 20% over the corresponding period.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: 26193244af0bd8ed640877e5f1b4ec275c484b3a61fcf46a54e8b5947faf295d
    role: target
  - path: reviews/structured/20261211T145825Z-climate-qualified-forest-soil-experiments/review.yaml
    sha256: 75f623e173593dbbb30b178071e01fd7fd5568c1855dfb88660d4beb8c53a388
    role: context
targets:
- target_id: habitatmech:GOLD.afbd4f90f7
  label: tropical forest soil
  path: data/habitats/terrestrial/tropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Bare-soil respiration measurements inside fifteen tropical forest plots
    on Gigante Peninsula, Panama.
  selection: The source owner includes lowland tropical forest soil. The field litter
    transfer supplies an experiment distinct from the existing glucose-amendment assay.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.afbd4f90f7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/tropical_forest_soil.yaml
  locator: Definition, source path and existing glucose experiment
  summary: This native record represents tropical forest soil.
  snapshot_sha256: 26193244af0bd8ed640877e5f1b4ec275c484b3a61fcf46a54e8b5947faf295d
  accessed_at: '2026-12-15T22:40:00.507880Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0001299
  locator: Methods, site description and soil respiration measurements, Results and
    Figures 1–2
  summary: The original paper describes stratified treatment assignment and reports
    the field respiration responses to litter addition and removal.
  snapshot_sha256: 287e195423cb8322c679907da8237c22e79c126bffb1be24c35bb3c92a28efa9
  accessed_at: '2026-12-15T22:40:00.507880Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0001299
  locator: Curator transcription of treatment scope, effect estimates and timing
  summary: The time-averaged treatment effects were +43% and −20%, with different
    month-specific significance patterns.
  snapshot_sha256: 765d48c4711607830e237790d5521fd67b8d0a189483400c56dee1da5c88da04
  accessed_at: '2026-12-15T22:40:00.507880Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/tropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gigante-tropical-soil-litter/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gigante-tropical-soil-litter/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/gigante-tropical-soil-litter/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Litter supply and mineral-soil respiration
  outcome: supported
  summary: The stratified randomised field experiment supports opposite effects of
    litter addition and removal relative to controls. The response emerged after the
    first year and varied across months.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: gigante-tropical-soil-litter
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest soil graph lacks an ecosystem-scale litter input experiment
  description: The existing graph concerns the delivery schedule of added glucose.
    This independent field study altered litter inputs and measured soil respiration
    over several years.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two field litter treatments and measured respiration contrasts
    using the ambient plots as the comparator.
  finding_ids:
  - F1
  acceptance_checks:
  - Identify the five plot replicates per treatment and the stratified design.
  - Keep aggregate changes and month-specific significance separate.
  - Measure bare-soil CO₂ efflux and avoid assigning the carbon to an unmeasured pool.
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The observed flux includes multiple biological sources. The authors’ hypothesis
  about priming of older soil carbon was not directly tested by source tracing.
- The mean treatment response covers the second through fifth treatment year at one
  forest site.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T145825Z-climate-qualified-forest-soil-experiments
  relationship: The prior review assesses the independent glucose-addition experiment
    on the same native soil owner.
```
