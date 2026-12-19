# Pore geometry, microbial communities and carbon mineralization in La Cage wheat-field soil

- Review: 20261219T201715Z-la-cage-soil-structure-and-microbial-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T20:16:12.233398Z
- Finished UTC: 2026-12-19T20:17:15.024986Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After 127 days, sieved soil had the highest microbial biomass. Lipid-marker ratios and profiles differed among physical preparations.

## Scope And Provenance

The three microbial comparisons at the endpoint of the La Cage incubation.

Selection: Portions from a single wheat field were retained intact, sieved, or dispersed and repacked. The two disturbed groups were brought to the intact bulk density before incubation. Portions of each structure received water alone, fructose or vanillin. The study used three specimens per structure and amendment combination.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base abf8453479f42f12c07698809f42bab128d82c4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00001998 | data/habitats/terrestrial/soil.yaml | generated | soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00001998 | The native validation passed. |
| overlay | passed | True | ENVO:00001998 | The native validation passed. |
| strict | passed | True | ENVO:00001998 | The native validation passed. |

## Scientific And Domain Assessments

### Microbial biomass and community lipid markers after soil physical treatments

evidence: concern. Targets: ENVO:00001998.

After 127 days, sieved soil had the highest microbial biomass. Lipid-marker ratios and profiles differed among physical preparations.

## Findings

### F1: The soil structure study measured a microbial biomass response and lipid composition in the treated soil

minor / open / confirmed; issue key: la-cage-soil-structure-and-microbial-community.

After 127 days, sieved soil had the highest microbial biomass. Lipid-marker ratios and profiles differed among physical preparations.

## Recommended Actions And Acceptance Checks

### ACT1

Add the reported microbial biomass, lipid-marker ratio and phospholipid-profile responses to the La Cage soil structure graph.

- Preserve existing six edges and keep each new outcome linked to the experimental structure treatment.
- Distinguish the molecular ratio from a ratio of cell numbers.
- Bind the tests and the independent soil and imaging units to the original study.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | ENVO:00001998; la_cage_wheat_soil_pore_geometry_and_carbon_mineralization | supports | The six current edges cover site design, physical pore structure and carbon fate. |
| E2 | DOI:10.1016/j.ejsobi.2013.06.005; Original article pp. 83–86, Methods 2.5 and 2.9, Results 3.3, Fig. 4. Same original study reproduced in Juarez’s dissertation, Ch. III pp. 94, 98 and 103, Fig. III.4. | supports | After 127 days, sieved soil had the highest microbial biomass. Lipid-marker ratios and profiles differed among physical preparations. |

## Limits And Additional Notes

- One source field and three incubation specimens per physical structure and amendment combination.
- The authors did not report raw means for the biomass comparison.
- Pore imaging used other specimens. The structure treatment changed more than one physical feature. The measured community endpoints do not establish mediation of carbon fate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T201715Z-la-cage-soil-structure-and-microbial-community
kind: record
repository: CultureBotAI/HabitatMech
title: Pore geometry, microbial communities and carbon mineralization in La Cage wheat-field
  soil
started_at: '2026-12-19T20:16:12.233398Z'
finished_at: '2026-12-19T20:17:15.024986Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Compared the measurements and statistics in Juarez et al., Methods
    §§2.5 and 2.9, Results §3.3 and Fig. 4, against the same original experiment in
    Chapter III of the investigator’s dissertation. An independent reader cross-checked
    all three comparisons.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After 127 days, sieved soil had the highest microbial biomass. Lipid-marker
  ratios and profiles differed among physical preparations.
source:
  git_revision: abf8453479f42f12c07698809f42bab128d82c4f
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: 3239bbf0311bfc225b6f45f6029b2251fdb9b5fe316b48acc01a7f51570b835b
    role: target
  - path: reviews/structured/20261218T124635Z-forest-subsoil-sorbed-and-dissolved-carbon-mineralization/review.yaml
    sha256: 09b32225aad17349a36fba1d098a22156c80c85f58346d91051de23ce72ab193
    role: context
  - path: reviews/structured/20261219T001843Z-xian-loess-soil-inundation-and-pressure/review.yaml
    sha256: 85e5bbbea1a66ffbef01a08ffaa3a15e3d8b7ee7f7d32b29b7a54204044f6f01
    role: context
  - path: reviews/structured/20261219T171508Z-austrian-field-soils-and-isotope-traced-growth-after-rewetting/review.yaml
    sha256: ba64258e685c39cf9f2d4aacfced37bc49508eeeaecda63ee8ff111f67d993aa
    role: context
  - path: reviews/structured/20261219T192305Z-la-cage-soil-pore-geometry-and-carbon-mineralization/review.yaml
    sha256: eba45258628b83aa90749f4ddee77b20de5682a98009d003ecc14a64b2885f49
    role: context
  - path: reviews/structured/20261219T200819Z-harvard-forest-soil-warming-and-microbial-carbon-use/review.yaml
    sha256: 82a9aeaf4939881ef4476202e259cc2dda5069dc5b8249b364c83c15087e5f53
    role: context
targets:
- target_id: ENVO:00001998
  label: soil
  path: data/habitats/terrestrial/soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
scope:
  description: The three microbial comparisons at the endpoint of the La Cage incubation.
  selection: Portions from a single wheat field were retained intact, sieved, or dispersed
    and repacked. The two disturbed groups were brought to the intact bulk density
    before incubation. Portions of each structure received water alone, fructose or
    vanillin. The study used three specimens per structure and amendment combination.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: ENVO:00001998
  locator: la_cage_wheat_soil_pore_geometry_and_carbon_mineralization
  summary: The six current edges cover site design, physical pore structure and carbon
    fate.
  snapshot_sha256: 01311e3945ab61101b89037d37da4fe5af023309bd4c752cae3b235df13fa78f
  accessed_at: '2026-12-19T20:17:15.024986Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.1016/j.ejsobi.2013.06.005
  locator: Original article pp. 83–86, Methods 2.5 and 2.9, Results 3.3, Fig. 4. Same
    original study reproduced in Juarez’s dissertation, Ch. III pp. 94, 98 and 103,
    Fig. III.4.
  summary: After 127 days, sieved soil had the highest microbial biomass. Lipid-marker
    ratios and profiles differed among physical preparations.
  snapshot_sha256: fc5e90a0ec7a5a8dcea1af61f927e93604847fe579bf19b3de788aa7e610d3e4
  accessed_at: '2026-12-19T20:17:15.024986Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/la-cage-soil-structure-and-microbial-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/la-cage-soil-structure-and-microbial-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-la-cage-pore-geometry/.temp/la-cage-soil-structure-and-microbial-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial biomass and community lipid markers after soil physical treatments
  outcome: concern
  summary: After 127 days, sieved soil had the highest microbial biomass. Lipid-marker
    ratios and profiles differed among physical preparations.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: la-cage-soil-structure-and-microbial-community
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The soil structure study measured a microbial biomass response and lipid
    composition in the treated soil
  description: After 127 days, sieved soil had the highest microbial biomass. Lipid-marker
    ratios and profiles differed among physical preparations.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the reported microbial biomass, lipid-marker ratio and phospholipid-profile
    responses to the La Cage soil structure graph.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve existing six edges and keep each new outcome linked to the experimental
    structure treatment.
  - Distinguish the molecular ratio from a ratio of cell numbers.
  - Bind the tests and the independent soil and imaging units to the original study.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- One source field and three incubation specimens per physical structure and amendment
  combination.
- The authors did not report raw means for the biomass comparison.
- Pore imaging used other specimens. The structure treatment changed more than one
  physical feature. The measured community endpoints do not establish mediation of
  carbon fate.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T200819Z-harvard-forest-soil-warming-and-microbial-carbon-use
  relationship: follows_up
```
