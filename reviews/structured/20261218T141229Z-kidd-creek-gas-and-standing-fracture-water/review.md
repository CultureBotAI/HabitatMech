# Gas sampling and modelled fracture-water residence times at Kidd Creek

- Review: 20261218T141229Z-kidd-creek-gas-and-standing-fracture-water
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T14:11:38.952008Z
- Finished UTC: 2026-12-18T14:12:29.292099Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Argon ratios were measured in gas at both mine levels. Standing water in the deeper boreholes supplied no water sample. The estimated water residence times use reconstructed dissolved-gas inventories.

## Scope And Provenance

Check the exact sampled phase, boreholes, dates, isotope ratios and residence-time assumptions in the existing field graph.

Selection: The graph labels the sampled material at both levels as fracture waters, although only free gas could be collected at 2.9 km.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d8607bb66fcd713a977dd60ff37d57b83882e8be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.151ba43519 | data/habitats/terrestrial/deep_subsurface.yaml | generated | deep terrestrial subsurface environment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.151ba43519 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.151ba43519 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.151ba43519 | The native validation passed. |

## Scientific And Domain Assessments

### Sampled gas, inferred water inventories and observations at repeatedly sampled boreholes

evidence: supported. Targets: habitatmech:GOLD.151ba43519.

Table 1 identifies two boreholes at each level and two visits per deeper borehole. Table 4 gives mean gas isotope ratios of 15,100 and 102,000. Table 9 gives model estimates of 1,240, 387 and 1,741 Ma with published uncertainties.

## Findings

### F1: The common site node identifies the deeper samples as fracture waters

minor / open / confirmed; issue key: kidd-creek-gas-and-standing-fracture-water.

Section 2.3 reports only free gas could be collected from the deeper boreholes. The current site and model labels imply direct sampling of liquid from both levels.

## Recommended Actions And Acceptance Checks

### ACT1

Identify the gas phase on the three field edges and describe the inferred dissolved inventories on the computational edge.

- Verify the boreholes, sampling dates and gas ratios against Tables 1 and 4.
- Keep the isotope observations distinct from the modelled water residence times and their uncertainty in Table 9.
- Retain all earlier evidence identifiers, the unrelated graph, the original source rows and the complete curation history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/deep_subsurface.yaml; kidd_creek_deep_fracture_fluid_tracers | supports | The shared field node explicitly describes samples of water at both levels. |
| E2 | reviews/structured/20261217T083154Z-kidd-creek-deep-fracture-fluids/review.yaml; Initial Kidd Creek review | supports | The existing four-edge graph distinguishes measured isotope ratios from model residence times. |
| E3 | DOI:10.1016/j.gca.2017.10.022; Section 2.3, field sampling, and Table 1. Sections 3 and 4.5, Table 4, argon columns and average rows. Section 4.5 and Table 4, comparison to the earlier 2.4-km sampling. Sections 4.9–4.10, Appendix C and Table 9, mean fluid residence time. | supports | The authors sampled free gas at both levels and reconstructed the inventories used in their dissolved-gas models. Their Methods specifically identify standing water and the absence of a water sample at 2.9 km. |

## Limits And Additional Notes

- The two levels intersect different fracture systems. The design provides no independent manipulation of depth.
- The deeper series consists of two collections from each of two boreholes.
- Dissolved inventories and residence times depend on gas–water equilibration, retention of the noble gases, production and porosity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T141229Z-kidd-creek-gas-and-standing-fracture-water
kind: record
repository: CultureBotAI/HabitatMech
title: Gas sampling and modelled fracture-water residence times at Kidd Creek
started_at: '2026-12-18T14:11:38.952008Z'
finished_at: '2026-12-18T14:12:29.292099Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The accepted original and an independent reading of the sample
    dates, sampled phases and model assumptions were checked against each native edge.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Argon ratios were measured in gas at both mine levels. Standing water in
  the deeper boreholes supplied no water sample. The estimated water residence times
  use reconstructed dissolved-gas inventories.
source:
  git_revision: d8607bb66fcd713a977dd60ff37d57b83882e8be
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 3df4a884c8ed8608a1a8cf3661b6f36ba7184ad798052b086cd86420573f38ea
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261217T083154Z-kidd-creek-deep-fracture-fluids/review.yaml
    sha256: 6e27edad1657216821417e3bbec3a788f9967631ee338862204f9a9c2f241248
    role: context
targets:
- target_id: habitatmech:GOLD.151ba43519
  label: deep terrestrial subsurface environment
  path: data/habitats/terrestrial/deep_subsurface.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Authoritative study graph
scope:
  description: Check the exact sampled phase, boreholes, dates, isotope ratios and
    residence-time assumptions in the existing field graph.
  selection: The graph labels the sampled material at both levels as fracture waters,
    although only free gas could be collected at 2.9 km.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.151ba43519
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/deep_subsurface.yaml
  locator: kidd_creek_deep_fracture_fluid_tracers
  summary: The shared field node explicitly describes samples of water at both levels.
  snapshot_sha256: 0d6595477813015b13c683ac8d0cf57c2f6ad98bb8978c3d3741f91016ebe07b
  accessed_at: '2026-12-18T14:12:29.292099Z'
  support: supports
- evidence_id: E2
  kind: prior_review
  reference: reviews/structured/20261217T083154Z-kidd-creek-deep-fracture-fluids/review.yaml
  locator: Initial Kidd Creek review
  summary: The existing four-edge graph distinguishes measured isotope ratios from
    model residence times.
  snapshot_sha256: 6e27edad1657216821417e3bbec3a788f9967631ee338862204f9a9c2f241248
  accessed_at: '2026-12-18T14:12:29.292099Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.1016/j.gca.2017.10.022
  locator: Section 2.3, field sampling, and Table 1. Sections 3 and 4.5, Table 4,
    argon columns and average rows. Section 4.5 and Table 4, comparison to the earlier
    2.4-km sampling. Sections 4.9–4.10, Appendix C and Table 9, mean fluid residence
    time.
  summary: The authors sampled free gas at both levels and reconstructed the inventories
    used in their dissolved-gas models. Their Methods specifically identify standing
    water and the absence of a water sample at 2.9 km.
  snapshot_sha256: 86092761b11bbb3fe9d2079e4eb4776b5828e2305219c1ccc8258485338c6e3b
  accessed_at: '2026-12-18T14:12:29.292099Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/deep_subsurface.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.151ba43519
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-gas-and-standing-fracture-water/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.151ba43519
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-gas-and-standing-fracture-water/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-gas-and-standing-fracture-water/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.151ba43519
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Sampled gas, inferred water inventories and observations at repeatedly sampled
    boreholes
  outcome: supported
  summary: Table 1 identifies two boreholes at each level and two visits per deeper
    borehole. Table 4 gives mean gas isotope ratios of 15,100 and 102,000. Table 9
    gives model estimates of 1,240, 387 and 1,741 Ma with published uncertainties.
  target_ids:
  - habitatmech:GOLD.151ba43519
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: kidd-creek-gas-and-standing-fracture-water
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The common site node identifies the deeper samples as fracture waters
  description: Section 2.3 reports only free gas could be collected from the deeper
    boreholes. The current site and model labels imply direct sampling of liquid from
    both levels.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.151ba43519
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify the gas phase on the three field edges and describe the inferred
    dissolved inventories on the computational edge.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the boreholes, sampling dates and gas ratios against Tables 1 and 4.
  - Keep the isotope observations distinct from the modelled water residence times
    and their uncertainty in Table 9.
  - Retain all earlier evidence identifiers, the unrelated graph, the original source
    rows and the complete curation history.
  target_ids:
  - habitatmech:GOLD.151ba43519
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Authoritative study graph
limitations:
- The two levels intersect different fracture systems. The design provides no independent
  manipulation of depth.
- The deeper series consists of two collections from each of two boreholes.
- Dissolved inventories and residence times depend on gas–water equilibration, retention
  of the noble gases, production and porosity.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T083154Z-kidd-creek-deep-fracture-fluids
  relationship: Refines sample provenance and model interpretation for the original
    four-edge graph.
```
