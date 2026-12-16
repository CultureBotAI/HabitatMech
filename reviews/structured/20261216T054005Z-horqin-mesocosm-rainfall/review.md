# Rainfall frequency changes surface-soil carbon pools and microbial lipid concentrations in grassland mesocosms

- Review: 20261216T054005Z-horqin-mesocosm-rainfall
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:38:34.945852Z
- Finished UTC: 2026-12-16T05:40:05.591737Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At equal seasonal water input, seven rain events instead of fourteen reduced total soil carbon per unit area and total microbial phospholipid fatty acids per gram in lightly and moderately degraded grassland soils. The severely degraded soil showed a smaller dissolved organic carbon pool.

## Scope And Provenance

Surface soil from intact plant–soil monoliths enclosed in cylinders and embedded outdoors in Jilin Province. Lightly, moderately and severely degraded grassland supplied the soil.

Selection: The measured sample was soil from an experimental mesocosm. It matches the maintained soil-material definition. The current graph reports a separate Wageningen amendment study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.3e86b794ef | data/habitats/engineered/soil__cbcc9126.yaml | generated | mesocosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.3e86b794ef | The native validation passed. |

## Scientific And Domain Assessments

### Responses of mesocosm soil to fewer, larger rainfall events

evidence: supported. Targets: habitatmech:GOLD.3e86b794ef.

The main figures identify which comparisons within each degradation class reached significance. The upper 10 cm supplied the samples. The carbon measurements and lipid markers have different denominators and reflect separate outcomes.

## Findings

### F1: The Horqin experiment supports a rainfall-frequency response in contained surface soil

minor / open / confirmed; issue key: horqin-mesocosm-rainfall.

The main figures identify which comparisons within each degradation class reached significance. The upper 10 cm supplied the samples. The carbon measurements and lipid markers have different denominators and reflect separate outcomes.

## Recommended Actions And Acceptance Checks

### ACT1

Add the randomized rainfall comparison to the mesocosm soil record.

- Trace the 304 mm seasonal allocation, the 7- and 14-event schedules and the 0–10 cm sampling layer to the Methods.
- Check class-specific contrasts against Figures 1a, 1c and 2a, keeping the total carbon pool distinct from dissolved organic carbon and microbial lipid concentrations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__cbcc9126.yaml; Native identity and source attestation | supports | The measured sample was soil from an experimental mesocosm. It matches the maintained soil-material definition. The current graph reports a separate Wageningen amendment study. |
| E2 | https://doi.org/10.3390/agronomy15040977; Methods 2.2–2.6, Results 3.1–3.2, Figures 1a, 1c and 2a. | supports | The researchers tracked carbon pools and microbial phospholipid fatty acids in 0–10 cm soil from grassland monoliths after varying the frequency of simulated rainfall. |

## Limits And Additional Notes

- The manipulation changed event size and frequency together. The three degradation classes came from different sites.
- The paper reports five replicates per treatment combination. Its overview also mentions 60 collected monoliths. Only the reported treatment replication is used here.
- The figures resolve group-specific effects more narrowly than the abstract. Lipid concentrations indicate a measured pool of microbial markers. They do not measure respiration or establish mediation of the carbon response.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T054005Z-horqin-mesocosm-rainfall
kind: record
repository: CultureBotAI/HabitatMech
title: Rainfall frequency changes surface-soil carbon pools and microbial lipid concentrations
  in grassland mesocosms
started_at: '2026-12-16T05:38:34.945852Z'
finished_at: '2026-12-16T05:40:05.591737Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods and compared the treatment marks and
    measurement units in Figures 1 and 2 with the text and abstract.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At equal seasonal water input, seven rain events instead of fourteen reduced
  total soil carbon per unit area and total microbial phospholipid fatty acids per
  gram in lightly and moderately degraded grassland soils. The severely degraded soil
  showed a smaller dissolved organic carbon pool.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__cbcc9126.yaml
    sha256: 4b0ffe5b8627ed0b436c45b8835305a9b1dcfbe195be8d86cf3b6a6b25512a3c
    role: target
  - path: reviews/structured/20261211T123832Z-mesocosm-soil-rebased/review.yaml
    sha256: 7e1993b401496e63b66fc39a74c1e72a0abe4766bb8d672a489785cc7b032f8d
    role: context
targets:
- target_id: habitatmech:GOLD.3e86b794ef
  label: mesocosm soil
  path: data/habitats/engineered/soil__cbcc9126.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
scope:
  description: Surface soil from intact plant–soil monoliths enclosed in cylinders
    and embedded outdoors in Jilin Province. Lightly, moderately and severely degraded
    grassland supplied the soil.
  selection: The measured sample was soil from an experimental mesocosm. It matches
    the maintained soil-material definition. The current graph reports a separate
    Wageningen amendment study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.3e86b794ef
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__cbcc9126.yaml
  locator: Native identity and source attestation
  summary: The measured sample was soil from an experimental mesocosm. It matches
    the maintained soil-material definition. The current graph reports a separate
    Wageningen amendment study.
  snapshot_sha256: 4b0ffe5b8627ed0b436c45b8835305a9b1dcfbe195be8d86cf3b6a6b25512a3c
  accessed_at: '2026-12-16T05:40:05.591737Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/agronomy15040977
  locator: Methods 2.2–2.6, Results 3.1–3.2, Figures 1a, 1c and 2a.
  summary: The researchers tracked carbon pools and microbial phospholipid fatty acids
    in 0–10 cm soil from grassland monoliths after varying the frequency of simulated
    rainfall.
  snapshot_sha256: 51a7e3d3e7c50fa82a0b44c3a90bf6263ab3d981145257364afefa0713d2ce85
  accessed_at: '2026-12-16T05:40:05.591737Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__cbcc9126.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/horqin-mesocosm-rainfall/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/horqin-mesocosm-rainfall/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/horqin-mesocosm-rainfall/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Responses of mesocosm soil to fewer, larger rainfall events
  outcome: supported
  summary: The main figures identify which comparisons within each degradation class
    reached significance. The upper 10 cm supplied the samples. The carbon measurements
    and lipid markers have different denominators and reflect separate outcomes.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: horqin-mesocosm-rainfall
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Horqin experiment supports a rainfall-frequency response in contained
    surface soil
  description: The main figures identify which comparisons within each degradation
    class reached significance. The upper 10 cm supplied the samples. The carbon measurements
    and lipid markers have different denominators and reflect separate outcomes.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the randomized rainfall comparison to the mesocosm soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Trace the 304 mm seasonal allocation, the 7- and 14-event schedules and the 0–10
    cm sampling layer to the Methods.
  - Check class-specific contrasts against Figures 1a, 1c and 2a, keeping the total
    carbon pool distinct from dissolved organic carbon and microbial lipid concentrations.
  target_ids:
  - habitatmech:GOLD.3e86b794ef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__cbcc9126.yaml
    role: Authoritative study graph
limitations:
- The manipulation changed event size and frequency together. The three degradation
  classes came from different sites.
- The paper reports five replicates per treatment combination. Its overview also mentions
  60 collected monoliths. Only the reported treatment replication is used here.
- The figures resolve group-specific effects more narrowly than the abstract. Lipid
  concentrations indicate a measured pool of microbial markers. They do not measure
  respiration or establish mediation of the carbon response.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T123832Z-mesocosm-soil-rebased
  relationship: The earlier review establishes the identity of the contained soil
    and assesses the Wageningen amendment trial. The Horqin trial adds independent
    rainfall evidence for that material.
```
