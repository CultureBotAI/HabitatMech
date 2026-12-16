# Added throughfall, soil moisture and CO₂ efflux in three subtropical forest stands

- Review: 20261216T012532Z-dinghushan-subtropical-forest-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:23:50.906546Z
- Finished UTC: 2026-12-16T01:25:32.866465Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Redirecting throughfall onto field plots raised moisture in the upper 5 cm of soil in all three stands. Soil CO₂ efflux increased detectably in the pine stand only.

## Scope And Provenance

Three specific subtropical forest stands at Dinghushan in southern China, studied for three years from 2007 to 2009.

Selection: In each stand the authors measured forest soil in place. This is independent of the existing glucose-delivery experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.5276c32abd | data/habitats/terrestrial/subtropical_forest_soil.yaml | generated | subtropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.5276c32abd | The native validation passed. |

## Scientific And Domain Assessments

### Stand-specific field responses of surface soil to added precipitation

evidence: supported. Targets: habitatmech:GOLD.5276c32abd.

Table 3 supplies separate control and treatment means for pine, mixed and broadleaf stands. Within-stand treatments were replicated across three blocks, with repeated chamber measurements.

## Findings

### F1: Stand-specific field responses of surface soil to added precipitation has direct field evidence

minor / open / confirmed; issue key: dinghushan-subtropical-forest-soil.

Table 3 supplies separate control and treatment means for pine, mixed and broadleaf stands. Within-stand treatments were replicated across three blocks, with repeated chamber measurements.

## Recommended Actions And Acceptance Checks

### ACT1

Add the distinct throughfall, soil moisture and respiration comparisons at Dinghushan.

- Keep the three stand comparisons distinct and express water content in volumetric percent.
- Scope the observed change in CO₂ efflux to the pine stand and preserve the earlier glucose experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/subtropical_forest_soil.yaml; Native identity and source attestation | supports | In each stand the authors measured forest soil in place. This is independent of the existing glucose-delivery experiment. |
| E2 | https://doi.org/10.1371/journal.pone.0041493; Deng et al. (2012), field design, soil measurements and Table 3 (2007–2009). | supports | Paired treatment and control plots in three blocks at each stand separated measured moisture in the top 5 cm from soil respiration measured with chambers. The table gives a different respiration result among stands. |

## Limits And Additional Notes

- Each vegetation type is represented by one stand. The experiment supports treatment contrasts within these stands.
- Soil surface CO₂ efflux integrates multiple sources. It does not independently identify a microbial mechanism or a root contribution.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T012532Z-dinghushan-subtropical-forest-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Added throughfall, soil moisture and CO₂ efflux in three subtropical forest
  stands
started_at: '2026-12-16T01:23:50.906546Z'
finished_at: '2026-12-16T01:25:32.866465Z'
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
summary: Redirecting throughfall onto field plots raised moisture in the upper 5 cm
  of soil in all three stands. Soil CO₂ efflux increased detectably in the pine stand
  only.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: cc2c7607f395b79ce9e21504132c2ca2007e80f89f14da20e9290f01ed99dd27
    role: target
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
targets:
- target_id: habitatmech:GOLD.5276c32abd
  label: subtropical forest soil
  path: data/habitats/terrestrial/subtropical_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Three specific subtropical forest stands at Dinghushan in southern
    China, studied for three years from 2007 to 2009.
  selection: In each stand the authors measured forest soil in place. This is independent
    of the existing glucose-delivery experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.5276c32abd
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/subtropical_forest_soil.yaml
  locator: Native identity and source attestation
  summary: In each stand the authors measured forest soil in place. This is independent
    of the existing glucose-delivery experiment.
  snapshot_sha256: cc2c7607f395b79ce9e21504132c2ca2007e80f89f14da20e9290f01ed99dd27
  accessed_at: '2026-12-16T01:25:32.866465Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0041493
  locator: Deng et al. (2012), field design, soil measurements and Table 3 (2007–2009).
  summary: Paired treatment and control plots in three blocks at each stand separated
    measured moisture in the top 5 cm from soil respiration measured with chambers.
    The table gives a different respiration result among stands.
  snapshot_sha256: da7708661f8b65096a76860a9b7ecd660a3f7d8f2c3224a0a89eb1e23753a94a
  accessed_at: '2026-12-16T01:25:32.866465Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/subtropical_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/dinghushan-subtropical-forest-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/dinghushan-subtropical-forest-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/dinghushan-subtropical-forest-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Stand-specific field responses of surface soil to added precipitation
  outcome: supported
  summary: Table 3 supplies separate control and treatment means for pine, mixed and
    broadleaf stands. Within-stand treatments were replicated across three blocks,
    with repeated chamber measurements.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: dinghushan-subtropical-forest-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Stand-specific field responses of surface soil to added precipitation has
    direct field evidence
  description: Table 3 supplies separate control and treatment means for pine, mixed
    and broadleaf stands. Within-stand treatments were replicated across three blocks,
    with repeated chamber measurements.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the distinct throughfall, soil moisture and respiration comparisons
    at Dinghushan.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep the three stand comparisons distinct and express water content in volumetric
    percent.
  - Scope the observed change in CO₂ efflux to the pine stand and preserve the earlier
    glucose experiment.
  target_ids:
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Authoritative study graph
limitations:
- Each vegetation type is represented by one stand. The experiment supports treatment
  contrasts within these stands.
- Soil surface CO₂ efflux integrates multiple sources. It does not independently identify
  a microbial mechanism or a root contribution.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130307Z-eighty-two-soil-owners-applied-followup
  relationship: The prior review documents the source identity and its existing qualifications.
```
