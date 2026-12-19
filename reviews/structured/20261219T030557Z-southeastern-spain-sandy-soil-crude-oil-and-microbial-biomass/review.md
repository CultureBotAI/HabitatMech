# Microbial biomass and respiration after crude petroleum was added to sandy soil

- Review: 20261219T030557Z-southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T03:04:16.662258Z
- Finished UTC: 2026-12-19T03:05:57.254446Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Crude petroleum lowered microbial biomass carbon in the first sandy-soil samples and increased cumulative carbon dioxide release during the subsequent respiration assay. The two measurements describe different responses to the same treatment.

## Scope And Provenance

Microbial biomass carbon and carbon dioxide released by whole sandy soil following crude-petroleum addition.

Selection: The laboratory crude-petroleum treatments of the sandy soil match the native habitat definition. The separate clayey soil falls outside this comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 251640d40873644f3af852e5a59fb38a4d34d183.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b689001db7 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml | generated | oil-contaminated sandy soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b689001db7 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass and respiration after crude petroleum was added to sandy soil

evidence: supported. Targets: habitatmech:GOLD.b689001db7.

Labud and colleagues compared two crude-petroleum additions, 5% and 10% by soil mass, with untreated sandy soil. They also studied other hydrocarbons and a second soil texture. The comparisons here use the sandy-soil crude-petroleum arms. One day after contamination, microbial biomass carbon was approximately 90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and 28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds the day-one least significant difference of 5.96 mg/kg printed under Figure 1. In the separate respiration assay of soil taken one day after contamination, cumulative carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg for untreated soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum. Figure 2 plots time since the start of the respiration assay. The bulk measurement cannot distinguish carbon from petroleum and native soil organic matter.

## Findings

### F1: The sandy-soil record has a bulk respiration experiment but lacks a biomass response to crude petroleum

minor / open / confirmed; issue key: southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass.

Labud and colleagues compared two crude-petroleum additions, 5% and 10% by soil mass, with untreated sandy soil. They also studied other hydrocarbons and a second soil texture. The comparisons here use the sandy-soil crude-petroleum arms. One day after contamination, microbial biomass carbon was approximately 90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and 28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds the day-one least significant difference of 5.96 mg/kg printed under Figure 1. In the separate respiration assay of soil taken one day after contamination, cumulative carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg for untreated soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum. Figure 2 plots time since the start of the respiration assay. The bulk measurement cannot distinguish carbon from petroleum and native soil organic matter.

## Recommended Actions And Acceptance Checks

### ACT1

Add the controlled sandy-soil comparison with separate endpoints for biomass carbon and bulk carbon dioxide release.

- Match the open and filled triangle series to the crude-petroleum treatments in both original figures.
- Distinguish the age of the sampled soil from elapsed time in the respiration assay.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml; Native identity and source attestation | supports | The laboratory crude-petroleum treatments of the sandy soil match the native habitat definition. The separate clayey soil falls outside this comparison. |
| E2 | https://doi.org/10.1016/j.chemosphere.2006.08.021; Abstract and Section 2.1, experimental design. | supports | Labud and colleagues compared two crude-petroleum additions, 5% and 10% by soil mass, with untreated sandy soil. They also studied other hydrocarbons and a second soil texture. The comparisons here use the sandy-soil crude-petroleum arms. |
| E3 | https://doi.org/10.1016/j.chemosphere.2006.08.021; Figure 1, upper panel, T1 control and petroleum series. Section 2.2, biomass-carbon assay. | supports | One day after contamination, microbial biomass carbon was approximately 90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and 28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds the day-one least significant difference of 5.96 mg/kg printed under Figure 1. |
| E4 | https://doi.org/10.1016/j.chemosphere.2006.08.021; Figure 2, upper left, T1 sandy soil, last plotted points for control and petroleum series. | supports | In the separate respiration assay of soil taken one day after contamination, cumulative carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg for untreated soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum. Figure 2 plots time since the start of the respiration assay. The bulk measurement cannot distinguish carbon from petroleum and native soil organic matter. |

## Limits And Additional Notes

- Biomass carbon estimates the combined microbial biomass of the soil. The experiment did not count individual cells or resolve organism-specific responses.
- The respiration panel reports cumulative carbon dioxide from whole soil. Its carbon sources were not traced. Biomass and respiration were separate endpoints, and the authors did not test whether one caused the other.
- The plotted quantities are approximate. The comparison concerns the sandy soil and the crude-petroleum arms of this experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T030557Z-southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass
kind: record
repository: CultureBotAI/HabitatMech
title: Microbial biomass and respiration after crude petroleum was added to sandy
  soil
started_at: '2026-12-19T03:04:16.662258Z'
finished_at: '2026-12-19T03:05:57.254446Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the study design and author-reported outcomes with
    the sandy-soil panels and treatment symbols in both publisher figures.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Crude petroleum lowered microbial biomass carbon in the first sandy-soil
  samples and increased cumulative carbon dioxide release during the subsequent respiration
  assay. The two measurements describe different responses to the same treatment.
source:
  git_revision: 251640d40873644f3af852e5a59fb38a4d34d183
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
    sha256: af4b4db74094c847c3279ce16325f7f51c51ec2a29d1bbf56f80e54d21240acf
    role: target
  - path: reviews/structured/20261218T075653Z-yangling-oil-sandy-soil-evaporation-and-infiltration/review.yaml
    sha256: 029ac537ae4bb770a10c253812ab6de666f0fd55e98653f334c2cf925558f82c
    role: context
targets:
- target_id: habitatmech:GOLD.b689001db7
  label: oil-contaminated sandy soil
  path: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
scope:
  description: Microbial biomass carbon and carbon dioxide released by whole sandy
    soil following crude-petroleum addition.
  selection: The laboratory crude-petroleum treatments of the sandy soil match the
    native habitat definition. The separate clayey soil falls outside this comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b689001db7
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  locator: Native identity and source attestation
  summary: The laboratory crude-petroleum treatments of the sandy soil match the native
    habitat definition. The separate clayey soil falls outside this comparison.
  snapshot_sha256: af4b4db74094c847c3279ce16325f7f51c51ec2a29d1bbf56f80e54d21240acf
  accessed_at: '2026-12-19T03:05:57.254446Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.chemosphere.2006.08.021
  locator: Abstract and Section 2.1, experimental design.
  summary: Labud and colleagues compared two crude-petroleum additions, 5% and 10%
    by soil mass, with untreated sandy soil. They also studied other hydrocarbons
    and a second soil texture. The comparisons here use the sandy-soil crude-petroleum
    arms.
  snapshot_sha256: 38e336d7d134df1ce40fab1499161f8c1af7a62129d994f1f76019e022a5e1b1
  accessed_at: '2026-12-19T03:05:57.254446Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.chemosphere.2006.08.021
  locator: Figure 1, upper panel, T1 control and petroleum series. Section 2.2, biomass-carbon
    assay.
  summary: One day after contamination, microbial biomass carbon was approximately
    90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and
    28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds
    the day-one least significant difference of 5.96 mg/kg printed under Figure 1.
  snapshot_sha256: 2aec587a976fb83771a2a3701594214c1bbc958eb6d8e178778baed98d338d5c
  accessed_at: '2026-12-19T03:05:57.254446Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.chemosphere.2006.08.021
  locator: Figure 2, upper left, T1 sandy soil, last plotted points for control and
    petroleum series.
  summary: In the separate respiration assay of soil taken one day after contamination,
    cumulative carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg
    for untreated soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum.
    Figure 2 plots time since the start of the respiration assay. The bulk measurement
    cannot distinguish carbon from petroleum and native soil organic matter.
  snapshot_sha256: 83a1bda100a06e390ec007287f9a8e84309c672f72dc9ce5570c2c9fc8fca5bb
  accessed_at: '2026-12-19T03:05:57.254446Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/oil_contaminated_sandy_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/tri-state-brain-field-review-c384/.temp/southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b689001db7
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass and respiration after crude petroleum was added to sandy
    soil
  outcome: supported
  summary: Labud and colleagues compared two crude-petroleum additions, 5% and 10%
    by soil mass, with untreated sandy soil. They also studied other hydrocarbons
    and a second soil texture. The comparisons here use the sandy-soil crude-petroleum
    arms. One day after contamination, microbial biomass carbon was approximately
    90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and
    28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds
    the day-one least significant difference of 5.96 mg/kg printed under Figure 1.
    In the separate respiration assay of soil taken one day after contamination, cumulative
    carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg for untreated
    soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum. Figure 2
    plots time since the start of the respiration assay. The bulk measurement cannot
    distinguish carbon from petroleum and native soil organic matter.
  target_ids:
  - habitatmech:GOLD.b689001db7
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: southeastern-spain-sandy-soil-crude-oil-and-microbial-biomass
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The sandy-soil record has a bulk respiration experiment but lacks a biomass
    response to crude petroleum
  description: Labud and colleagues compared two crude-petroleum additions, 5% and
    10% by soil mass, with untreated sandy soil. They also studied other hydrocarbons
    and a second soil texture. The comparisons here use the sandy-soil crude-petroleum
    arms. One day after contamination, microbial biomass carbon was approximately
    90 mg C/kg in the untreated sandy soil, 55 mg C/kg with 5% crude petroleum and
    28 mg C/kg with 10% crude petroleum. Each treatment-control difference exceeds
    the day-one least significant difference of 5.96 mg/kg printed under Figure 1.
    In the separate respiration assay of soil taken one day after contamination, cumulative
    carbon dioxide at the last plotted sample was about 500 mg CO₂-C/kg for untreated
    soil, 1,100 for 5% crude petroleum and 1,500 for 10% crude petroleum. Figure 2
    plots time since the start of the respiration assay. The bulk measurement cannot
    distinguish carbon from petroleum and native soil organic matter.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the controlled sandy-soil comparison with separate endpoints for
    biomass carbon and bulk carbon dioxide release.
  finding_ids:
  - F1
  acceptance_checks:
  - Match the open and filled triangle series to the crude-petroleum treatments in
    both original figures.
  - Distinguish the age of the sampled soil from elapsed time in the respiration assay.
  target_ids:
  - habitatmech:GOLD.b689001db7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_contaminated_sandy_soil.yaml
    role: Authoritative study graph
limitations:
- Biomass carbon estimates the combined microbial biomass of the soil. The experiment
  did not count individual cells or resolve organism-specific responses.
- The respiration panel reports cumulative carbon dioxide from whole soil. Its carbon
  sources were not traced. Biomass and respiration were separate endpoints, and the
  authors did not test whether one caused the other.
- The plotted quantities are approximate. The comparison concerns the sandy soil and
  the crude-petroleum arms of this experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T075653Z-yangling-oil-sandy-soil-evaporation-and-infiltration
  relationship: The earlier Yangling study measured physical infiltration and evaporation.
    The Spanish sandy-soil experiment independently measured a community biomass response
    to oil.
```
