# Cover-crop grazing and microbial lipid markers in Smith/Walker Ranch soil

- Review: 20261219T170845Z-smith-walker-ranch-soil-cover-crop-grazing
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:06:40.681245Z
- Finished UTC: 2026-12-19T17:08:45.499171Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Additional cover-crop grazing was followed by higher Gram-negative bacterial lipid markers in summer 2015 and higher actinomycete-assigned markers in spring 2016. The Gram-negative marker contrast was not significant in fall 2015.

## Scope And Provenance

Experimental soil from a grazed wheat and cover-crop system on Smith/Walker Ranch is an example of the native livestock-ranch soil habitat. The GOLD source does not identify this particular ranch.

Selection: Experimental soil from a grazed wheat and cover-crop system on Smith/Walker Ranch is an example of the native livestock-ranch soil habitat. The GOLD source does not identify this particular ranch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6bced627964f6558309f2007da6853cf9dbf336d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b102e734ce | data/habitats/terrestrial/ranch_soil.yaml | generated | ranch soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b102e734ce | The native validation passed. |

## Scientific And Domain Assessments

### Microbial lipid concentrations in grazed and ungrazed cover-crop plots

evidence: supported. Targets: habitatmech:GOLD.b102e734ce.

Additional cover-crop grazing was followed by higher Gram-negative bacterial lipid markers in summer 2015 and higher actinomycete-assigned markers in spring 2016. The Gram-negative marker contrast was not significant in fall 2015.

## Findings

### F1: The Smith/Walker Ranch field trial measured season-specific lipid marker differences

minor / open / confirmed; issue key: smith-walker-ranch-soil-cover-crop-grazing.

Additional cover-crop grazing was followed by higher Gram-negative bacterial lipid markers in summer 2015 and higher actinomycete-assigned markers in spring 2016. The Gram-negative marker contrast was not significant in fall 2015.

## Recommended Actions And Acceptance Checks

### ACT1

Add the ranch-soil field experiment with two observed marker differences and the fall null.

- Compare all three contrasts with their original Table 1 columns, units, letter groups and dates.
- Verify the field depth, plot design and grazing-paddock caveat.
- Regenerate the ranch record and confirm its four previous studies and their evidence remain unchanged.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/ranch_soil.yaml; Native identity and source attestation | supports | Experimental soil from a grazed wheat and cover-crop system on Smith/Walker Ranch is an example of the native livestock-ranch soil habitat. The GOLD source does not identify this particular ranch. |
| E2 | https://doi.org/10.1002/agg2.20538; Sections 2.1 and 2.3, study site and 0–7.5 cm soil material | supports | Soil was sampled at the Texas A&amp;M Smith/Walker Ranch near Vernon, Texas. The investigators composited cores from the top 7.5 cm of the plant rooting zone within treatment plots to measure phospholipid fatty acids. |
| E3 | https://doi.org/10.1002/agg2.20538; Sections 2.1–2.2, field design and grazing paddocks | supports | Four management treatments were assigned in four randomized blocks. Both no-till cover-crop treatments were chemically terminated. In one treatment cattle also grazed the cover crop. Grazing paddocks covered 4,000 m², while the individual treatment plots covered 2,000 m². |
| E4 | https://doi.org/10.1002/agg2.20538; Table 1, summer 2015, Gram-negative column | supports | At the summer 2015 harvest, the Gram-negative bacterial lipid-marker concentrations in grazed and ungrazed cover-crop treatments were 359 and 262 ng/g soil. Table 1 assigns groups a and b under the within-season protected LSD test at 0.05. |
| E5 | https://doi.org/10.1002/agg2.20538; Table 1, fall 2015, Gram-negative column | supports | At the fall 2015 sampling, the two corresponding Gram-negative lipid-marker means were 500 and 437 ng/g soil, respectively. Both belong to group a. The table identifies no significant grazing difference for this season. |
| E6 | https://doi.org/10.1002/agg2.20538; Table 1, spring 2016, actinomycetes column | supports | In spring 2016 the actinomycete-assigned lipid-marker concentrations were 166 ng/g in the grazed cover-crop treatment and 131 ng/g in the ungrazed cover-crop treatment. Table 1 assigns groups a and b. The reported concentrations are the primary comparison. |

## Limits And Additional Notes

- The measurements are concentrations of group-assigned lipid markers in composite soil samples. They do not count cells, identify species, or distinguish biomass from community changes.
- Four 2,000 m² plots were allocated per treatment. Grazing used 4,000 m² paddocks. The number of independently grazed paddocks in each round is unspecified.
- The spring 2016 percentage difference in the narrative uses a different denominator from a change relative to the ungrazed mean. The graph retains the tabulated values, units and letter groups. Season-specific tests do not establish a treatment-by-time interaction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T170845Z-smith-walker-ranch-soil-cover-crop-grazing
kind: record
repository: CultureBotAI/HabitatMech
title: Cover-crop grazing and microbial lipid markers in Smith/Walker Ranch soil
started_at: '2026-12-19T17:06:40.681245Z'
finished_at: '2026-12-19T17:08:45.499171Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked each group in Table 1 against the publisher PDF and
    the publisher HTML, including the durations, field replication and sampling depth.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Additional cover-crop grazing was followed by higher Gram-negative bacterial
  lipid markers in summer 2015 and higher actinomycete-assigned markers in spring
  2016. The Gram-negative marker contrast was not significant in fall 2015.
source:
  git_revision: 6bced627964f6558309f2007da6853cf9dbf336d
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/ranch_soil.yaml
    sha256: f61d25762ce763f0a816a74a161efa9e7f9db31f3a6d1eaeffb348961530ce1b
    role: target
  - path: reviews/structured/20261218T052253Z-browns-valley-and-nicasio-field-soil-respiration/review.yaml
    sha256: e29beda70641109d531448056e011dd6bebe6d99c3826f98438a81489242a8cb
    role: context
targets:
- target_id: habitatmech:GOLD.b102e734ce
  label: ranch soil
  path: data/habitats/terrestrial/ranch_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
scope:
  description: Experimental soil from a grazed wheat and cover-crop system on Smith/Walker
    Ranch is an example of the native livestock-ranch soil habitat. The GOLD source
    does not identify this particular ranch.
  selection: Experimental soil from a grazed wheat and cover-crop system on Smith/Walker
    Ranch is an example of the native livestock-ranch soil habitat. The GOLD source
    does not identify this particular ranch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b102e734ce
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/ranch_soil.yaml
  locator: Native identity and source attestation
  summary: Experimental soil from a grazed wheat and cover-crop system on Smith/Walker
    Ranch is an example of the native livestock-ranch soil habitat. The GOLD source
    does not identify this particular ranch.
  snapshot_sha256: f61d25762ce763f0a816a74a161efa9e7f9db31f3a6d1eaeffb348961530ce1b
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1002/agg2.20538
  locator: Sections 2.1 and 2.3, study site and 0–7.5 cm soil material
  summary: Soil was sampled at the Texas A&M Smith/Walker Ranch near Vernon, Texas.
    The investigators composited cores from the top 7.5 cm of the plant rooting zone
    within treatment plots to measure phospholipid fatty acids.
  snapshot_sha256: f146a182cc637b28d839d913d01374722095ff4a8faac4345ebc8fddb1f77b71
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1002/agg2.20538
  locator: Sections 2.1–2.2, field design and grazing paddocks
  summary: Four management treatments were assigned in four randomized blocks. Both
    no-till cover-crop treatments were chemically terminated. In one treatment cattle
    also grazed the cover crop. Grazing paddocks covered 4,000 m², while the individual
    treatment plots covered 2,000 m².
  snapshot_sha256: f146a182cc637b28d839d913d01374722095ff4a8faac4345ebc8fddb1f77b71
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1002/agg2.20538
  locator: Table 1, summer 2015, Gram-negative column
  summary: At the summer 2015 harvest, the Gram-negative bacterial lipid-marker concentrations
    in grazed and ungrazed cover-crop treatments were 359 and 262 ng/g soil. Table
    1 assigns groups a and b under the within-season protected LSD test at 0.05.
  snapshot_sha256: f146a182cc637b28d839d913d01374722095ff4a8faac4345ebc8fddb1f77b71
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1002/agg2.20538
  locator: Table 1, fall 2015, Gram-negative column
  summary: At the fall 2015 sampling, the two corresponding Gram-negative lipid-marker
    means were 500 and 437 ng/g soil, respectively. Both belong to group a. The table
    identifies no significant grazing difference for this season.
  snapshot_sha256: f146a182cc637b28d839d913d01374722095ff4a8faac4345ebc8fddb1f77b71
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1002/agg2.20538
  locator: Table 1, spring 2016, actinomycetes column
  summary: In spring 2016 the actinomycete-assigned lipid-marker concentrations were
    166 ng/g in the grazed cover-crop treatment and 131 ng/g in the ungrazed cover-crop
    treatment. Table 1 assigns groups a and b. The reported concentrations are the
    primary comparison.
  snapshot_sha256: f146a182cc637b28d839d913d01374722095ff4a8faac4345ebc8fddb1f77b71
  accessed_at: '2026-12-19T17:08:45.499171Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/ranch_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/smith-walker-ranch-soil-cover-crop-grazing/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/smith-walker-ranch-soil-cover-crop-grazing/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-wageningen-wheat-bed/.temp/smith-walker-ranch-soil-cover-crop-grazing/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Microbial lipid concentrations in grazed and ungrazed cover-crop plots
  outcome: supported
  summary: Additional cover-crop grazing was followed by higher Gram-negative bacterial
    lipid markers in summer 2015 and higher actinomycete-assigned markers in spring
    2016. The Gram-negative marker contrast was not significant in fall 2015.
  target_ids:
  - habitatmech:GOLD.b102e734ce
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: smith-walker-ranch-soil-cover-crop-grazing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Smith/Walker Ranch field trial measured season-specific lipid marker
    differences
  description: Additional cover-crop grazing was followed by higher Gram-negative
    bacterial lipid markers in summer 2015 and higher actinomycete-assigned markers
    in spring 2016. The Gram-negative marker contrast was not significant in fall
    2015.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the ranch-soil field experiment with two observed marker differences
    and the fall null.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare all three contrasts with their original Table 1 columns, units, letter
    groups and dates.
  - Verify the field depth, plot design and grazing-paddock caveat.
  - Regenerate the ranch record and confirm its four previous studies and their evidence
    remain unchanged.
  target_ids:
  - habitatmech:GOLD.b102e734ce
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Authoritative study graph
limitations:
- The measurements are concentrations of group-assigned lipid markers in composite
  soil samples. They do not count cells, identify species, or distinguish biomass
  from community changes.
- Four 2,000 m² plots were allocated per treatment. Grazing used 4,000 m² paddocks.
  The number of independently grazed paddocks in each round is unspecified.
- The spring 2016 percentage difference in the narrative uses a different denominator
  from a change relative to the ungrazed mean. The graph retains the tabulated values,
  units and letter groups. Season-specific tests do not establish a treatment-by-time
  interaction.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T052253Z-browns-valley-and-nicasio-field-soil-respiration
  relationship: The earlier California ranch-soil experiment measured field respiration
    under compost addition. The Texas trial tested cover-crop grazing and measured
    lipid groups.
```
