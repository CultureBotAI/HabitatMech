# Carbon content and hot-water-extractable carbon in Czech Cambisol field trials

- Review: 20261215T233312Z-czech-cambisol-field-fertilization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T23:31:46.313212Z
- Finished UTC: 2026-12-15T23:33:12.883666Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soil organic carbon content and hot-water-extractable carbon increased under the combined fertilizer treatment compared with unfertilized plots across four sites.

## Scope And Provenance

Four Czech agricultural Cambisol field trials, sampled after barley harvest in 2022.

Selection: All four experimental soils were identified by the researchers as Cambisols and had long-term randomized treatment plots.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002235 | data/habitats/terrestrial/cambisol.yaml | generated | cambisol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00002235 | The native validation passed. |
| overlay | passed | True | ENVO:00002235 | The native validation passed. |
| strict | passed | True | ENVO:00002235 | The native validation passed. |

## Scientific And Domain Assessments

### Combined fertilization and two measured soil carbon fractions

evidence: supported. Targets: ENVO:00002235.

Readings of Table 3 support both treatment contrasts. Each outcome is expressed relative to the corresponding site mean and has distinct statistical groupings for the selected treatments.

## Findings

### F1: A randomized multisite field study extends Cambisol evidence to soil carbon

minor / open / confirmed; issue key: czech-cambisol-field-fertilization.

The site-qualified fertilizer evidence addresses a different outcome from the existing lead-amendment study.

## Recommended Actions And Acceptance Checks

### ACT1

Append the combined fertilization treatment and two site-normalized soil carbon outcomes from the Czech Cambisol field trials.

- Preserve the existing graph for the lead-amendment study.
- Attribute the response to the combined treatment and preserve the unfertilized comparator.
- Represent the relative values as dimensionless ratios and distinguish the hot-water extract from soil porewater.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/cambisol.yaml; ENVO identity, definition and existing graph | supports | The habitat is the Cambisol soil class. |
| E2 | https://doi.org/10.3390/agronomy13122960; Balík et al. (2023), methods, results and Table 3 | supports | Four long-term Cambisol experiments provide replicated field comparisons and site-normalized measures of soil organic carbon and hot-water-extractable carbon. |

## Limits And Additional Notes

- The combined treatment varies both manure and mineral inputs relative to the control.
- The soil carbon measurements describe concentrations in sampled material after long-term field treatment.
- The hot-water assay measures extractable carbon. Carbon persistence and microbial mineralization were not directly measured by this assay.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T233312Z-czech-cambisol-field-fertilization
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon content and hot-water-extractable carbon in Czech Cambisol field trials
started_at: '2026-12-15T23:31:46.313212Z'
finished_at: '2026-12-15T23:33:12.883666Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original article, field and laboratory methods, section
    3 and Table 3, including the normalization rule, replication and Tukey group designations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soil organic carbon content and hot-water-extractable carbon increased under
  the combined fertilizer treatment compared with unfertilized plots across four sites.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/cambisol.yaml
    sha256: 28963fc115b6ec0b8b82284fe450f2055e2fee109d029247238b0f324503324d
    role: target
  - path: reviews/structured/20261212T112128Z-vegetable-cambisol-current-applied-followup/review.yaml
    sha256: d5d4381d6f9f2e7af1e6c26a242fc94fe2d439f0e74603b99bee65857103893c
    role: context
targets:
- target_id: ENVO:00002235
  label: cambisol
  path: data/habitats/terrestrial/cambisol.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
scope:
  description: Four Czech agricultural Cambisol field trials, sampled after barley
    harvest in 2022.
  selection: All four experimental soils were identified by the researchers as Cambisols
    and had long-term randomized treatment plots.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002235
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/cambisol.yaml
  locator: ENVO identity, definition and existing graph
  summary: The habitat is the Cambisol soil class.
  snapshot_sha256: 28963fc115b6ec0b8b82284fe450f2055e2fee109d029247238b0f324503324d
  accessed_at: '2026-12-15T23:33:12.883666Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy13122960
  locator: Balík et al. (2023), methods, results and Table 3
  summary: Four long-term Cambisol experiments provide replicated field comparisons
    and site-normalized measures of soil organic carbon and hot-water-extractable
    carbon.
  snapshot_sha256: 27c11a26d14eb3e568448eddfe0a8a9adf1e459b7e3d202302831d59741c07a7
  accessed_at: '2026-12-15T23:33:12.883666Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/cambisol.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/czech-cambisol-field-fertilization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/czech-cambisol-field-fertilization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/czech-cambisol-field-fertilization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002235
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Combined fertilization and two measured soil carbon fractions
  outcome: supported
  summary: Readings of Table 3 support both treatment contrasts. Each outcome is expressed
    relative to the corresponding site mean and has distinct statistical groupings
    for the selected treatments.
  target_ids:
  - ENVO:00002235
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: czech-cambisol-field-fertilization
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A randomized multisite field study extends Cambisol evidence to soil carbon
  description: The site-qualified fertilizer evidence addresses a different outcome
    from the existing lead-amendment study.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the combined fertilization treatment and two site-normalized
    soil carbon outcomes from the Czech Cambisol field trials.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing graph for the lead-amendment study.
  - Attribute the response to the combined treatment and preserve the unfertilized
    comparator.
  - Represent the relative values as dimensionless ratios and distinguish the hot-water
    extract from soil porewater.
  target_ids:
  - ENVO:00002235
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cambisol.yaml
    role: Authoritative study graph
limitations:
- The combined treatment varies both manure and mineral inputs relative to the control.
- The soil carbon measurements describe concentrations in sampled material after long-term
  field treatment.
- The hot-water assay measures extractable carbon. Carbon persistence and microbial
  mineralization were not directly measured by this assay.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T112128Z-vegetable-cambisol-current-applied-followup
  relationship: The earlier review checks the lead-amendment graph on this Cambisol
    owner.
```
