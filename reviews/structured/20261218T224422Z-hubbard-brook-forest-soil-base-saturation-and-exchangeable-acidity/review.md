# Exchangeable aluminum, calcium and cation exchange capacity after the Hubbard Brook watershed treatment

- Review: 20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T22:42:06.225576Z
- Finished UTC: 2026-12-18T22:44:22.434787Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After wollastonite addition, exchangeable aluminum declined in the Oa and upper mineral soil, the 2006 mineral calcium peak subsided, and exchange capacities changed in opposite directions in the two organic layers.

## Scope And Provenance

Hubbard Brook Watershed 1, New Hampshire, with observations in 1998 before addition and in four later years through 2010.

Selection: The mixed northern hardwood forest provides a temperate forest-soil site with a full-profile survey that complements the existing plantation-gap experiment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 73e9ef22a33c1b0f66149f4a4bbeb57eca91f005.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.fa541933af | The native validation passed. |

## Scientific And Domain Assessments

### Depth and duration of changes in the soil exchange complex

evidence: supported. Targets: habitatmech:GOLD.fa541933af.

Table 2. Between 1998 and 2010, mean exchangeable aluminum declined from 9.6 to 3.4 kmol of charge per hectare in the Oa horizon and from 30.5 to 22.2 in the top 10 cm of mineral soil. The baseline and final means differed within each of these horizons (P &lt; 0.05). In the combined Oi and Oe horizons, all five survey means shared the same significance letter. Table 2. In 0–10 cm mineral soil, mean exchangeable calcium increased from 3.2 kmol of charge per hectare in 1998 to 8.6 in 2006. The 2010 mean of 3.7 shared the baseline significance letter. Mean base saturation was 12%, 28% and 19% in the same three years, respectively. Each of those base-saturation means differed from the other two (P &lt; 0.05). Table 2. From 1998 to 2010 the mean effective cation exchange capacity increased from 6.3 to 13.0 kmol of charge per hectare in the combined Oi and Oe horizons, while the Oa horizon declined from 21.0 to 10.1. The two years differed within each horizon (P &lt; 0.05). The reported tests compare years separately within each horizon.

## Findings

### F1: Mineral calcium and exchangeable acidity have distinct time courses across the soil profile

minor / open / confirmed; issue key: hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity.

The existing pH and surface calcium edges omit the measured aluminum, base saturation and exchange-capacity responses of deeper soil.

## Recommended Actions And Acceptance Checks

### ACT1

Extend the field graph with the horizon-specific aluminum, mineral calcium and exchange-capacity comparisons in Table 2.

- Re-read Table 2 and compare within-row significance letters.
- Preserve the four prior edges and the other three graphs.
- Distinguish repeated sampling in a single watershed from treatment replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/temperate_forest_soil.yaml; Existing Hubbard Brook graph and three other soil studies | supports | The target graph previously measured forest-floor pH and calcium and upper mineral pH. |
| E2 | https://doi.org/10.2136/sssaj2014.03.0114; Johnson et al. 2014, Methods and Table 2 on p. 1463 | supports | After wollastonite addition, exchangeable aluminum declined in the Oa and upper mineral soil, the 2006 mineral calcium peak subsided, and exchange capacities changed in opposite directions in the two organic layers. |
| E3 | https://doi.org/10.2136/sssaj2014.03.0114; Means, standard errors and row-wise Tukey groups from the five sampling years in Table 2 | supports | Table 2. Between 1998 and 2010, mean exchangeable aluminum declined from 9.6 to 3.4 kmol of charge per hectare in the Oa horizon and from 30.5 to 22.2 in the top 10 cm of mineral soil. The baseline and final means differed within each of these horizons (P &lt; 0.05). In the combined Oi and Oe horizons, all five survey means shared the same significance letter. Table 2. In 0–10 cm mineral soil, mean exchangeable calcium increased from 3.2 kmol of charge per hectare in 1998 to 8.6 in 2006. The 2010 mean of 3.7 shared the baseline significance letter. Mean base saturation was 12%, 28% and 19% in the same three years, respectively. Each of those base-saturation means differed from the other two (P &lt; 0.05). Table 2. From 1998 to 2010 the mean effective cation exchange capacity increased from 6.3 to 13.0 kmol of charge per hectare in the combined Oi and Oe horizons, while the Oa horizon declined from 21.0 to 10.1. The two years differed within each horizon (P &lt; 0.05). The reported tests compare years separately within each horizon. |

## Limits And Additional Notes

- The study followed one treated watershed before and after application. Sampling locations give spatial coverage within each campaign.
- Different significance letters refer to survey years within each property and horizon.
- The authors discuss possibly deeper mineral sampling in 2000 and shallower sampling in 2010.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T224422Z-hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity
kind: record
repository: CultureBotAI/HabitatMech
title: Exchangeable aluminum, calcium and cation exchange capacity after the Hubbard
  Brook watershed treatment
started_at: '2026-12-18T22:42:06.225576Z'
finished_at: '2026-12-18T22:44:22.434787Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I re-extracted the five survey means, their uncertainties and
    statistical letters for all three horizons from the original Table 2 and compared
    them with the four native edges.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After wollastonite addition, exchangeable aluminum declined in the Oa and
  upper mineral soil, the 2006 mineral calcium peak subsided, and exchange capacities
  changed in opposite directions in the two organic layers.
source:
  git_revision: 73e9ef22a33c1b0f66149f4a4bbeb57eca91f005
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: 436fcd40b70e61c9559e6b93e5a0f916afa841e356a057d72b70f92ae1ae7bbe
    role: target
  - path: reviews/structured/20261216T000248Z-hubbard-brook-forest-soil-calcium/review.yaml
    sha256: 0a54a695a1f321e5be2703bb3756bbf000ddab31e156acdde398fb1dcd5d69f0
    role: context
  - path: reviews/structured/20261218T092734Z-hunsruck-laacher-see-temperate-forest-soil-runoff-and-erosion/review.yaml
    sha256: 65a4366e6f48cd82c7fd6660d6240b165099588cf28005b2839348856206f0bc
    role: context
targets:
- target_id: habitatmech:GOLD.fa541933af
  label: temperate forest soil
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
scope:
  description: Hubbard Brook Watershed 1, New Hampshire, with observations in 1998
    before addition and in four later years through 2010.
  selection: The mixed northern hardwood forest provides a temperate forest-soil site
    with a full-profile survey that complements the existing plantation-gap experiment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.fa541933af
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/temperate_forest_soil.yaml
  locator: Existing Hubbard Brook graph and three other soil studies
  summary: The target graph previously measured forest-floor pH and calcium and upper
    mineral pH.
  snapshot_sha256: 436fcd40b70e61c9559e6b93e5a0f916afa841e356a057d72b70f92ae1ae7bbe
  accessed_at: '2026-12-18T22:44:22.434787Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2014.03.0114
  locator: Johnson et al. 2014, Methods and Table 2 on p. 1463
  summary: After wollastonite addition, exchangeable aluminum declined in the Oa and
    upper mineral soil, the 2006 mineral calcium peak subsided, and exchange capacities
    changed in opposite directions in the two organic layers.
  snapshot_sha256: 86418c035aa2d089f29474e917e4bd9994c81f77d89f1629680bbc571132853e
  accessed_at: '2026-12-18T22:44:22.434787Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.2136/sssaj2014.03.0114
  locator: Means, standard errors and row-wise Tukey groups from the five sampling
    years in Table 2
  summary: Table 2. Between 1998 and 2010, mean exchangeable aluminum declined from
    9.6 to 3.4 kmol of charge per hectare in the Oa horizon and from 30.5 to 22.2
    in the top 10 cm of mineral soil. The baseline and final means differed within
    each of these horizons (P < 0.05). In the combined Oi and Oe horizons, all five
    survey means shared the same significance letter. Table 2. In 0–10 cm mineral
    soil, mean exchangeable calcium increased from 3.2 kmol of charge per hectare
    in 1998 to 8.6 in 2006. The 2010 mean of 3.7 shared the baseline significance
    letter. Mean base saturation was 12%, 28% and 19% in the same three years, respectively.
    Each of those base-saturation means differed from the other two (P < 0.05). Table
    2. From 1998 to 2010 the mean effective cation exchange capacity increased from
    6.3 to 13.0 kmol of charge per hectare in the combined Oi and Oe horizons, while
    the Oa horizon declined from 21.0 to 10.1. The two years differed within each
    horizon (P < 0.05). The reported tests compare years separately within each horizon.
  snapshot_sha256: 8aed98bce7b97f823e326032c21656e02f158d98e51e15130c3253e8646257b2
  accessed_at: '2026-12-18T22:44:22.434787Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/temperate_forest_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-freshwater-vernal-ravenna-c384/.temp/hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Depth and duration of changes in the soil exchange complex
  outcome: supported
  summary: Table 2. Between 1998 and 2010, mean exchangeable aluminum declined from
    9.6 to 3.4 kmol of charge per hectare in the Oa horizon and from 30.5 to 22.2
    in the top 10 cm of mineral soil. The baseline and final means differed within
    each of these horizons (P < 0.05). In the combined Oi and Oe horizons, all five
    survey means shared the same significance letter. Table 2. In 0–10 cm mineral
    soil, mean exchangeable calcium increased from 3.2 kmol of charge per hectare
    in 1998 to 8.6 in 2006. The 2010 mean of 3.7 shared the baseline significance
    letter. Mean base saturation was 12%, 28% and 19% in the same three years, respectively.
    Each of those base-saturation means differed from the other two (P < 0.05). Table
    2. From 1998 to 2010 the mean effective cation exchange capacity increased from
    6.3 to 13.0 kmol of charge per hectare in the combined Oi and Oe horizons, while
    the Oa horizon declined from 21.0 to 10.1. The two years differed within each
    horizon (P < 0.05). The reported tests compare years separately within each horizon.
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: hubbard-brook-forest-soil-base-saturation-and-exchangeable-acidity
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: Mineral calcium and exchangeable acidity have distinct time courses across
    the soil profile
  description: The existing pH and surface calcium edges omit the measured aluminum,
    base saturation and exchange-capacity responses of deeper soil.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Extend the field graph with the horizon-specific aluminum, mineral
    calcium and exchange-capacity comparisons in Table 2.
  finding_ids:
  - F1
  acceptance_checks:
  - Re-read Table 2 and compare within-row significance letters.
  - Preserve the four prior edges and the other three graphs.
  - Distinguish repeated sampling in a single watershed from treatment replication.
  target_ids:
  - habitatmech:GOLD.fa541933af
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Authoritative study graph
limitations:
- The study followed one treated watershed before and after application. Sampling
  locations give spatial coverage within each campaign.
- Different significance letters refer to survey years within each property and horizon.
- The authors discuss possibly deeper mineral sampling in 2000 and shallower sampling
  in 2010.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T000248Z-hubbard-brook-forest-soil-calcium
  relationship: Extends the same watershed experiment with its horizon-specific exchange
    chemistry.
```
