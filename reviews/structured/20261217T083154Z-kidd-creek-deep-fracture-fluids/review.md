# Noble gases distinguish deep fracture waters at Kidd Creek

- Review: 20261217T083154Z-kidd-creek-deep-fracture-fluids
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T08:30:37.228683Z
- Finished UTC: 2026-12-17T08:31:54.355480Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Argon isotope ratios differed between fracture waters at 2.4 and 2.9 km at Kidd Creek. Repeat sampling at the shallower level found a lower radiogenic argon signature. Residence times inferred from the noble gases also differed between the sampled fluids.

## Scope And Provenance

Fluids discharging from bedrock fractures at two levels beneath Kidd Creek, Ontario.

Selection: Kilometre-deep fractures in continental crystalline rocks provide a field example of the native deep terrestrial subsurface environment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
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

### Noble gas signatures and inferred residence times of deep fracture water

evidence: supported. Targets: habitatmech:GOLD.151ba43519.

The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000 at 2.9 km. The two levels intersected different fracture systems. Depth was not manipulated. At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100 in the earlier sampling to 15,100 in the follow-up. The team interprets the change during continued discharge as a change in the mixture of fluids reaching the boreholes. At 2.4 km the authors’ recalculated mean residence time for the earlier fluid was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km they estimated 1,741 Ma. These averages combine radiogenic noble gas systems under production and porosity assumptions; they describe mixtures of fracture water.

## Findings

### F1: Deep fracture waters at Kidd Creek have measured spatial and temporal isotope contrasts

minor / open / confirmed; issue key: kidd-creek-deep-fracture-fluids.

The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000 at 2.9 km. The two levels intersected different fracture systems. Depth was not manipulated. At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100 in the earlier sampling to 15,100 in the follow-up. The team interprets the change during continued discharge as a change in the mixture of fluids reaching the boreholes. At 2.4 km the authors’ recalculated mean residence time for the earlier fluid was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km they estimated 1,741 Ma. These averages combine radiogenic noble gas systems under production and porosity assumptions; they describe mixtures of fracture water.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two-level field comparison, the resampling result and the model-dependent fluid residence times.

- Confirm the borehole repetitions and ratios in Tables 1 and 4.
- Verify both sets of 2.4 km estimates and the 2.9 km estimate against Table 9, including the recalculation of the original sample.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/deep_subsurface.yaml; Native identity and source attestation | supports | Kilometre-deep fractures in continental crystalline rocks provide a field example of the native deep terrestrial subsurface environment. |
| E2 | https://doi.org/10.1016/j.gca.2017.10.022; Section 2 and Table 1, Kidd Creek sample dates and boreholes | supports | Warr and colleagues sampled fracture fluids through boreholes at 2.4 and 2.9 km depth in the Canadian Shield at Kidd Creek. They sampled two boreholes per level, with two collections from each of the deeper boreholes. |
| E3 | https://doi.org/10.1016/j.gca.2017.10.022; Section 4.5 and Table 4, argon isotope ratios | supports | The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000 at 2.9 km. The two levels intersected different fracture systems. Depth was not manipulated. |
| E4 | https://doi.org/10.1016/j.gca.2017.10.022; Section 4.5 and discussion of resampling after 44 months | supports | At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100 in the earlier sampling to 15,100 in the follow-up. The team interprets the change during continued discharge as a change in the mixture of fluids reaching the boreholes. |
| E5 | https://doi.org/10.1016/j.gca.2017.10.022; Section 4.10 and Table 9 including its footnotes, residence times in Ma | supports | At 2.4 km the authors’ recalculated mean residence time for the earlier fluid was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km they estimated 1,741 Ma. These averages combine radiogenic noble gas systems under production and porosity assumptions; they describe mixtures of fracture water. |

## Limits And Additional Notes

- Collections at each depth came from two boreholes. The data do not establish a depth dependence across continental aquifers.
- Mixing of water from different parts of the fracture network is an interpretation. Estimates of mean residence time are sensitive to the assumed bulk porosity and do not date the host rock or its microorganisms.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T083154Z-kidd-creek-deep-fracture-fluids
kind: record
repository: CultureBotAI/HabitatMech
title: Noble gases distinguish deep fracture waters at Kidd Creek
started_at: '2026-12-17T08:30:37.228683Z'
finished_at: '2026-12-17T08:31:54.355480Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original accepted manuscript and checked its sampling
    dates, isotope measurements and recalculated residence times in Tables 1, 4 and
    9.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Argon isotope ratios differed between fracture waters at 2.4 and 2.9 km at
  Kidd Creek. Repeat sampling at the shallower level found a lower radiogenic argon
  signature. Residence times inferred from the noble gases also differed between the
  sampled fluids.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: target
  - path: reviews/structured/20261212T014454Z-deep-subsurface-citations-and-marker-response/review.yaml
    sha256: d49a350cd42a5cc492d61add73603655eeca65d157727b43a14a4b603af5ab74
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
  description: Fluids discharging from bedrock fractures at two levels beneath Kidd
    Creek, Ontario.
  selection: Kilometre-deep fractures in continental crystalline rocks provide a field
    example of the native deep terrestrial subsurface environment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.151ba43519
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/deep_subsurface.yaml
  locator: Native identity and source attestation
  summary: Kilometre-deep fractures in continental crystalline rocks provide a field
    example of the native deep terrestrial subsurface environment.
  snapshot_sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
  accessed_at: '2026-12-17T08:31:54.355480Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2017.10.022
  locator: Section 2 and Table 1, Kidd Creek sample dates and boreholes
  summary: Warr and colleagues sampled fracture fluids through boreholes at 2.4 and
    2.9 km depth in the Canadian Shield at Kidd Creek. They sampled two boreholes
    per level, with two collections from each of the deeper boreholes.
  snapshot_sha256: 86092761b11bbb3fe9d2079e4eb4776b5828e2305219c1ccc8258485338c6e3b
  accessed_at: '2026-12-17T08:31:54.355480Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2017.10.022
  locator: Section 4.5 and Table 4, argon isotope ratios
  summary: The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000
    at 2.9 km. The two levels intersected different fracture systems. Depth was not
    manipulated.
  snapshot_sha256: 86092761b11bbb3fe9d2079e4eb4776b5828e2305219c1ccc8258485338c6e3b
  accessed_at: '2026-12-17T08:31:54.355480Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2017.10.022
  locator: Section 4.5 and discussion of resampling after 44 months
  summary: At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100 in the
    earlier sampling to 15,100 in the follow-up. The team interprets the change during
    continued discharge as a change in the mixture of fluids reaching the boreholes.
  snapshot_sha256: 86092761b11bbb3fe9d2079e4eb4776b5828e2305219c1ccc8258485338c6e3b
  accessed_at: '2026-12-17T08:31:54.355480Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.gca.2017.10.022
  locator: Section 4.10 and Table 9 including its footnotes, residence times in Ma
  summary: At 2.4 km the authors’ recalculated mean residence time for the earlier
    fluid was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km
    they estimated 1,741 Ma. These averages combine radiogenic noble gas systems under
    production and porosity assumptions; they describe mixtures of fracture water.
  snapshot_sha256: 86092761b11bbb3fe9d2079e4eb4776b5828e2305219c1ccc8258485338c6e3b
  accessed_at: '2026-12-17T08:31:54.355480Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-deep-fracture-fluids/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.151ba43519
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-deep-fracture-fluids/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/kidd-creek-deep-fracture-fluids/projected.tsv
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
  topic: Noble gas signatures and inferred residence times of deep fracture water
  outcome: supported
  summary: The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000
    at 2.9 km. The two levels intersected different fracture systems. Depth was not
    manipulated. At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100
    in the earlier sampling to 15,100 in the follow-up. The team interprets the change
    during continued discharge as a change in the mixture of fluids reaching the boreholes.
    At 2.4 km the authors’ recalculated mean residence time for the earlier fluid
    was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km they estimated
    1,741 Ma. These averages combine radiogenic noble gas systems under production
    and porosity assumptions; they describe mixtures of fracture water.
  target_ids:
  - habitatmech:GOLD.151ba43519
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: kidd-creek-deep-fracture-fluids
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Deep fracture waters at Kidd Creek have measured spatial and temporal isotope
    contrasts
  description: The gas samples had mean ⁴⁰Ar/³⁶Ar ratios of 15,100 at 2.4 km and 102,000
    at 2.9 km. The two levels intersected different fracture systems. Depth was not
    manipulated. At the 2.4 km level, the average ⁴⁰Ar/³⁶Ar ratio fell from 31,100
    in the earlier sampling to 15,100 in the follow-up. The team interprets the change
    during continued discharge as a change in the mixture of fluids reaching the boreholes.
    At 2.4 km the authors’ recalculated mean residence time for the earlier fluid
    was 1,240 Ma and the value for the later sampling was 387 Ma. At 2.9 km they estimated
    1,741 Ma. These averages combine radiogenic noble gas systems under production
    and porosity assumptions; they describe mixtures of fracture water.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.151ba43519
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two-level field comparison, the resampling result and the model-dependent
    fluid residence times.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the borehole repetitions and ratios in Tables 1 and 4.
  - Verify both sets of 2.4 km estimates and the 2.9 km estimate against Table 9,
    including the recalculation of the original sample.
  target_ids:
  - habitatmech:GOLD.151ba43519
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Authoritative study graph
limitations:
- Collections at each depth came from two boreholes. The data do not establish a depth
  dependence across continental aquifers.
- Mixing of water from different parts of the fracture network is an interpretation.
  Estimates of mean residence time are sensitive to the assumed bulk porosity and
  do not date the host rock or its microorganisms.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T014454Z-deep-subsurface-citations-and-marker-response
  relationship: The earlier graph concerns a laboratory incubation of Finnish fracture
    fluid. Here the measurements distinguish naturally discharging waters in Canadian
    bedrock.
```
