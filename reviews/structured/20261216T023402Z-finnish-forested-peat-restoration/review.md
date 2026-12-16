# Water table and methane exchange in restored Finnish spruce swamp peatlands

- Review: 20261216T023402Z-finnish-forested-peat-restoration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:31:06.538892Z
- Finished UTC: 2026-12-16T02:34:02.242413Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At three formerly drained spruce swamps, managers blocked ditches with peat 11–17 years before sampling. Compared with two sites that remained drained, the restored sites had a shallower mean water table and higher estimated surface methane flux during one growing season.

## Scope And Provenance

Peat under Norway spruce swamp forest in southern Finland. The seven sites span three management histories and were sampled during the 2012 growing season.

Selection: The original study identifies the forested peatlands, their vegetation and how the drainage ditches were managed. The generated habitat represents peat in a forested peatland.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35031d7053 | data/habitats/terrestrial/forest.yaml | generated | forested peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.35031d7053 | The native validation passed. |

## Scientific And Domain Assessments

### Water level and methane exchange in managed forest peat

evidence: supported. Targets: habitatmech:GOLD.35031d7053.

The original study directly measures water levels and surface methane exchange in forest peatlands under documented drainage histories. Its spatial comparison does not measure the change within a site from before to after restoration.

## Findings

### F1: Forest peatlands with blocked ditches had shallower water tables and higher seasonal methane flux

minor / open / confirmed; issue key: finnish-forested-peat-restoration.

The original study directly measures water levels and surface methane exchange in forest peatlands under documented drainage histories. Its spatial comparison does not measure the change within a site from before to after restoration.

## Recommended Actions And Acceptance Checks

### ACT1

Add the water-level and methane-flux comparisons from restored forested peatlands.

- Keep 2012 growing-season flux estimates separate from an annual budget or a peat methane production rate.
- Retain the identities of the three management groups, the observation period and the use of area weighting.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest.yaml; Native identity and source attestation | supports | The original study identifies the forested peatlands, their vegetation and how the drainage ditches were managed. The generated habitat represents peat in a forested peatland. |
| E2 | https://doi.org/10.19189/MaP.2015.OMB.202; Koskinen et al. (2016), Methods, Results, Figure 3 and Table 3. | supports | The field study compared three rewetted, two drained and two undrained spruce mires. Water levels came from wells, and the area-weighted field methane fluxes were estimated from chamber measurements. |

## Limits And Additional Notes

- The seven study sites had different prior management. Baseline observations from before ditch blocking were unavailable, and tree mortality varied among the restored sites.
- Area-weighted flux describes net exchange from the sampled peatland surfaces, including ditches and vegetation. It does not isolate microbial methane production.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T023402Z-finnish-forested-peat-restoration
kind: record
repository: CultureBotAI/HabitatMech
title: Water table and methane exchange in restored Finnish spruce swamp peatlands
started_at: '2026-12-16T02:31:06.538892Z'
finished_at: '2026-12-16T02:34:02.242413Z'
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
summary: At three formerly drained spruce swamps, managers blocked ditches with peat
  11–17 years before sampling. Compared with two sites that remained drained, the
  restored sites had a shallower mean water table and higher estimated surface methane
  flux during one growing season.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/forest.yaml
    sha256: 39fd617d9867a80c4d19bdd6a4ce90fb16198950a4f33859051d579d2b760264
    role: target
  - path: reviews/structured/20261212T113842Z-forest-peat-current-applied-followup/review.yaml
    sha256: 909e040e627acff764bbf7e00f07f11a5110f88be17d13ad07e6c791d32b1ca2
    role: context
targets:
- target_id: habitatmech:GOLD.35031d7053
  label: forested peat soil
  path: data/habitats/terrestrial/forest.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
scope:
  description: Peat under Norway spruce swamp forest in southern Finland. The seven
    sites span three management histories and were sampled during the 2012 growing
    season.
  selection: The original study identifies the forested peatlands, their vegetation
    and how the drainage ditches were managed. The generated habitat represents peat
    in a forested peatland.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35031d7053
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest.yaml
  locator: Native identity and source attestation
  summary: The original study identifies the forested peatlands, their vegetation
    and how the drainage ditches were managed. The generated habitat represents peat
    in a forested peatland.
  snapshot_sha256: 39fd617d9867a80c4d19bdd6a4ce90fb16198950a4f33859051d579d2b760264
  accessed_at: '2026-12-16T02:34:02.242413Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.19189/MaP.2015.OMB.202
  locator: Koskinen et al. (2016), Methods, Results, Figure 3 and Table 3.
  summary: The field study compared three rewetted, two drained and two undrained
    spruce mires. Water levels came from wells, and the area-weighted field methane
    fluxes were estimated from chamber measurements.
  snapshot_sha256: 4b45c55dc4fa91594f5f9ae9488276c6edb095bee33aeaf412ebd77630c098eb
  accessed_at: '2026-12-16T02:34:02.242413Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/forest.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/finnish-forested-peat-restoration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/finnish-forested-peat-restoration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/finnish-forested-peat-restoration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water level and methane exchange in managed forest peat
  outcome: supported
  summary: The original study directly measures water levels and surface methane exchange
    in forest peatlands under documented drainage histories. Its spatial comparison
    does not measure the change within a site from before to after restoration.
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: finnish-forested-peat-restoration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Forest peatlands with blocked ditches had shallower water tables and higher
    seasonal methane flux
  description: The original study directly measures water levels and surface methane
    exchange in forest peatlands under documented drainage histories. Its spatial
    comparison does not measure the change within a site from before to after restoration.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the water-level and methane-flux comparisons from restored forested
    peatlands.
  finding_ids:
  - F1
  acceptance_checks:
  - Keep 2012 growing-season flux estimates separate from an annual budget or a peat
    methane production rate.
  - Retain the identities of the three management groups, the observation period and
    the use of area weighting.
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Authoritative study graph
limitations:
- The seven study sites had different prior management. Baseline observations from
  before ditch blocking were unavailable, and tree mortality varied among the restored
  sites.
- Area-weighted flux describes net exchange from the sampled peatland surfaces, including
  ditches and vegetation. It does not isolate microbial methane production.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T113842Z-forest-peat-current-applied-followup
  relationship: The prior review documents the source identity and its existing qualifications.
```
