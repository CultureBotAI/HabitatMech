# Boreal mineral soil chemistry seventeen years after ploughing at Karkkila

- Review: 20261215T215305Z-karkkila-boreal-mineral-soil
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T21:51:36.030364Z
- Finished UTC: 2026-12-15T21:53:05.200188Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In one Finnish spruce plot, the exposed BC horizon had lower total CaO and MgO and higher zirconium than the undisturbed BC horizon seventeen years after ploughing.

## Scope And Provenance

The Karkkila disturbance comparison in Lindroos and Ilvesniemi (2023), restricted to sampled BC mineral material.

Selection: The record describes boreal forest mineral soil. The spruce plot contained a mineral BC transition horizon. Its undisturbed and exposed portions supplied actual soil samples.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cf61f100c6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml | generated | boreal forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cf61f100c6 | The native validation passed. |

## Scientific And Domain Assessments

### Composition of a BC horizon exposed by forest ploughing

evidence: supported. Targets: habitatmech:GOLD.cf61f100c6.

X-ray fluorescence showed lower CaO and MgO and higher zirconium in the sampled exposed material. One soil composite per condition supports a site-specific comparison.

## Findings

### F1: The boreal mineral soil record lacks the field chemistry comparison for a ploughed BC horizon

minor / open / confirmed; issue key: karkkila-boreal-mineral-soil.

The existing study concerns fertilization and later respiration in eluvial mineral soil. Karkkila provides a separate in-field comparison of mineral composition following forest management.

## Recommended Actions And Acceptance Checks

### ACT1

Add the three measured compositional differences between exposed and undisturbed Karkkila BC material.

- Preserve the earlier E-horizon experiment.
- Report the seventeen-year endpoint and the single composite per condition.
- Restrict outcomes to X-ray fluorescence concentrations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml; Native definition, source attestation and existing graph | supports | The record describes boreal forest mineral soil. The spruce plot contained a mineral BC transition horizon. Its undisturbed and exposed portions supplied actual soil samples. |
| E2 | https://doi.org/10.14214/sf.10648; Publisher-deposited article identity | supports | Weathering rates of Ca and Mg related to granitic and gabbro mineralogy in boreal forest soils and the effect of mechanical soil disturbance on weathering release |
| E3 | https://silvafennica.fi/article/10648; Lindroos and Ilvesniemi, methods 2.1 and 2.2, Figures 1 and 2, results 3.2. | supports | X-ray fluorescence showed lower CaO and MgO and higher zirconium in the sampled exposed material. One soil composite per condition supports a site-specific comparison. |

## Limits And Additional Notes

- Eight to eleven subsamples were pooled per condition within one plot.
- Concentrations were sampled at the endpoint. The comparison supplies neither a cation release flux nor a replicated treatment estimate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T215305Z-karkkila-boreal-mineral-soil
kind: record
repository: CultureBotAI/HabitatMech
title: Boreal mineral soil chemistry seventeen years after ploughing at Karkkila
started_at: '2026-12-15T21:51:36.030364Z'
finished_at: '2026-12-15T21:53:05.200188Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the mineral soil record and its earlier scientific
    review with the paper's Karkkila site, experimental layout, sampling design and
    measured endpoints.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In one Finnish spruce plot, the exposed BC horizon had lower total CaO and
  MgO and higher zirconium than the undisturbed BC horizon seventeen years after ploughing.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    sha256: 21a107e9ceacdd03355b37a09c94e9322bdeb0b05f9b51c570bfecdf0bef7cc0
    role: target
  - path: reviews/structured/20261212T124146Z-forest-subsoils-current-applied-followup/review.yaml
    sha256: 411e4bf96d4bd6b8255e5ec139be47cef8f45acd4272d184aac46e763a410368
    role: context
targets:
- target_id: habitatmech:GOLD.cf61f100c6
  label: boreal forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
scope:
  description: The Karkkila disturbance comparison in Lindroos and Ilvesniemi (2023),
    restricted to sampled BC mineral material.
  selection: The record describes boreal forest mineral soil. The spruce plot contained
    a mineral BC transition horizon. Its undisturbed and exposed portions supplied
    actual soil samples.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cf61f100c6
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  locator: Native definition, source attestation and existing graph
  summary: The record describes boreal forest mineral soil. The spruce plot contained
    a mineral BC transition horizon. Its undisturbed and exposed portions supplied
    actual soil samples.
  snapshot_sha256: 21a107e9ceacdd03355b37a09c94e9322bdeb0b05f9b51c570bfecdf0bef7cc0
  accessed_at: '2026-12-15T21:53:05.200188Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.14214/sf.10648
  locator: Publisher-deposited article identity
  summary: Weathering rates of Ca and Mg related to granitic and gabbro mineralogy
    in boreal forest soils and the effect of mechanical soil disturbance on weathering
    release
  snapshot_sha256: 17c6b75bf68e59e967b5c373b303184fb54e70f6cadeb5c9c02c4bb31b6f0c50
  accessed_at: '2026-12-15T21:53:05.200188Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://silvafennica.fi/article/10648
  locator: Lindroos and Ilvesniemi, methods 2.1 and 2.2, Figures 1 and 2, results
    3.2.
  summary: X-ray fluorescence showed lower CaO and MgO and higher zirconium in the
    sampled exposed material. One soil composite per condition supports a site-specific
    comparison.
  snapshot_sha256: 3d84138acb0f409dc94ccc393daf2c6a29332502fb8edcb5734629921f235b4b
  accessed_at: '2026-12-15T21:53:05.200188Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/karkkila-boreal-mineral-soil/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/karkkila-boreal-mineral-soil/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/karkkila-boreal-mineral-soil/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Composition of a BC horizon exposed by forest ploughing
  outcome: supported
  summary: X-ray fluorescence showed lower CaO and MgO and higher zirconium in the
    sampled exposed material. One soil composite per condition supports a site-specific
    comparison.
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: karkkila-boreal-mineral-soil
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The boreal mineral soil record lacks the field chemistry comparison for a
    ploughed BC horizon
  description: The existing study concerns fertilization and later respiration in
    eluvial mineral soil. Karkkila provides a separate in-field comparison of mineral
    composition following forest management.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the three measured compositional differences between exposed and
    undisturbed Karkkila BC material.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the earlier E-horizon experiment.
  - Report the seventeen-year endpoint and the single composite per condition.
  - Restrict outcomes to X-ray fluorescence concentrations.
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Authoritative study graph
limitations:
- Eight to eleven subsamples were pooled per condition within one plot.
- Concentrations were sampled at the endpoint. The comparison supplies neither a cation
  release flux nor a replicated treatment estimate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T124146Z-forest-subsoils-current-applied-followup
  relationship: The earlier review bounded the nutrient-fertigation experiment. The
    Karkkila field comparison measured a different horizon, disturbance and endpoint.
```
