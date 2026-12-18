# Karst orchard soil, irrigation and extractable olive oil at Žman

- Review: 20261218T042326Z-dugi-otok-karst-orchard-soil-and-olive-oil-yield
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:21:51.577752Z
- Finished UTC: 2026-12-18T04:23:26.372296Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fruit from fully irrigated trees in this karst orchard yielded more oil per gram of centrifuged paste than fruit from rainfed trees in both years. The profile and field water capacity describe the soil in which the trees grew.

## Scope And Provenance

The soil profile and 2019–2020 Coratina olive trial at Žman.

Selection: Two GOLD paths attest orchard soil through nodes 5414 and 7683. The Croatian grove was an independent study site where the investigators characterized the soil supporting cultivated olive trees.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 68a917d4a5542592a8b40a0c0656fd809bd6e3d5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005772 | The native validation passed. |
| overlay | passed | True | ENVO:00005772 | The native validation passed. |
| strict | passed | True | ENVO:00005772 | The native validation passed. |

## Scientific And Domain Assessments

### Karst orchard soil and oil extraction yield under contrasting irrigation treatments

evidence: supported. Targets: ENVO:00005772.

The trial took place near Žman on Dugi otok in Coratina olive trees growing in improved karst soil. The modified horizon extended to 40 cm. The upper silty clay contained 35.6% coarse fragments and the deeper layer 61.8%. Site bulk density averaged 1.23 g/cm³. Estimated field water capacity after correction for coarse fragments was 17.8%, and the stated wilting point was 10.2%. The investigators compared four watering groups on twelve trees. Full irrigation supplied 800 L per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees received zero irrigation water. In each year the fruit from three trees per treatment was processed separately. The laboratory yield percentage is extracted oil mass divided by centrifuged paste mass, multiplied by 100. In 2019 the rainfed and fully irrigated means were 5.55 ± 0.76% and 9.31 ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32% and 10.11 ± 0.50%. The errors are standard deviations. Tukey letters differed between these treatments within each year.

## Findings

### F1: The Žman orchard trial supports a two-season irrigation comparison on characterized karst soil

minor / open / confirmed; issue key: dugi-otok-karst-orchard-soil-and-olive-oil-yield.

The trial took place near Žman on Dugi otok in Coratina olive trees growing in improved karst soil. The modified horizon extended to 40 cm. The upper silty clay contained 35.6% coarse fragments and the deeper layer 61.8%. Site bulk density averaged 1.23 g/cm³. Estimated field water capacity after correction for coarse fragments was 17.8%, and the stated wilting point was 10.2%. The investigators compared four watering groups on twelve trees. Full irrigation supplied 800 L per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees received zero irrigation water. In each year the fruit from three trees per treatment was processed separately. The laboratory yield percentage is extracted oil mass divided by centrifuged paste mass, multiplied by 100. In 2019 the rainfed and fully irrigated means were 5.55 ± 0.76% and 9.31 ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32% and 10.11 ± 0.50%. The errors are standard deviations. Tukey letters differed between these treatments within each year.

## Recommended Actions And Acceptance Checks

### ACT1

Add the site profile, soil water properties, metered irrigation and year-specific extraction yields.

- Verify the estimated field capacity, bulk density and coarse-fragment percentages in Methods.
- Check metered water and within-year yield means in Tables 1 and 3.
- Preserve the four existing orchard-soil graphs.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard_soil.yaml; Native identity and source attestation | supports | Two GOLD paths attest orchard soil through nodes 5414 and 7683. The Croatian grove was an independent study site where the investigators characterized the soil supporting cultivated olive trees. |
| E2 | https://doi.org/10.3390/foods11121767; §2.1, orchard soil profile | supports | The trial took place near Žman on Dugi otok in Coratina olive trees growing in improved karst soil. The modified horizon extended to 40 cm. The upper silty clay contained 35.6% coarse fragments and the deeper layer 61.8%. |
| E3 | https://doi.org/10.3390/foods11121767; §2.1, orchard soil physical properties | supports | Site bulk density averaged 1.23 g/cm³. Estimated field water capacity after correction for coarse fragments was 17.8%, and the stated wilting point was 10.2%. |
| E4 | https://doi.org/10.3390/foods11121767; §2.2 and Table 1, irrigation water per tree | supports | The investigators compared four watering groups on twelve trees. Full irrigation supplied 800 L per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees received zero irrigation water. |
| E5 | https://doi.org/10.3390/foods11121767; §2.3 and Equation 5, fruit harvest and processing | supports | In each year the fruit from three trees per treatment was processed separately. The laboratory yield percentage is extracted oil mass divided by centrifuged paste mass, multiplied by 100. |
| E6 | https://doi.org/10.3390/foods11121767; Table 3, oil yield row in both years and footnote | supports | In 2019 the rainfed and fully irrigated means were 5.55 ± 0.76% and 9.31 ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32% and 10.11 ± 0.50%. The errors are standard deviations. Tukey letters differed between these treatments within each year. |

## Limits And Additional Notes

- Three trees supplied oil samples per treatment in each season at one grove.
- Field water capacity characterizes the site. The experiment did not test its effect or report treatment-level soil moisture through time.
- The measured yield is oil mass per centrifuged paste mass. It does not establish production per tree or hectare.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T042326Z-dugi-otok-karst-orchard-soil-and-olive-oil-yield
kind: record
repository: CultureBotAI/HabitatMech
title: Karst orchard soil, irrigation and extractable olive oil at Žman
started_at: '2026-12-18T04:21:51.577752Z'
finished_at: '2026-12-18T04:23:26.372296Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the site description and the original table rows for
    both irrigation volumes and extraction yields, including the sampling unit and
    mass denominator.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Fruit from fully irrigated trees in this karst orchard yielded more oil per
  gram of centrifuged paste than fruit from rainfed trees in both years. The profile
  and field water capacity describe the soil in which the trees grew.
source:
  git_revision: 68a917d4a5542592a8b40a0c0656fd809bd6e3d5
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 33a62fbbd8db39f3c43b3bab36ef0ad1d427daf8bd056329122326d04632cf0c
    role: target
  - path: reviews/structured/20261217T052456Z-ithaca-orchard-soil-groundcover-physics/review.yaml
    sha256: 00a455e2446f23cc32764ce10d1d23eeb75f1faffeb06f7b82e14b9d2caf0335
    role: context
targets:
- target_id: ENVO:00005772
  label: orchard soil
  path: data/habitats/terrestrial/orchard_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
scope:
  description: The soil profile and 2019–2020 Coratina olive trial at Žman.
  selection: Two GOLD paths attest orchard soil through nodes 5414 and 7683. The Croatian
    grove was an independent study site where the investigators characterized the
    soil supporting cultivated olive trees.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard_soil.yaml
  locator: Native identity and source attestation
  summary: Two GOLD paths attest orchard soil through nodes 5414 and 7683. The Croatian
    grove was an independent study site where the investigators characterized the
    soil supporting cultivated olive trees.
  snapshot_sha256: 33a62fbbd8db39f3c43b3bab36ef0ad1d427daf8bd056329122326d04632cf0c
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/foods11121767
  locator: §2.1, orchard soil profile
  summary: The trial took place near Žman on Dugi otok in Coratina olive trees growing
    in improved karst soil. The modified horizon extended to 40 cm. The upper silty
    clay contained 35.6% coarse fragments and the deeper layer 61.8%.
  snapshot_sha256: 23da8d0da721d7eeb3091f8956880caa73173b778a05a720a23bcf5c6fc69147
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/foods11121767
  locator: §2.1, orchard soil physical properties
  summary: Site bulk density averaged 1.23 g/cm³. Estimated field water capacity after
    correction for coarse fragments was 17.8%, and the stated wilting point was 10.2%.
  snapshot_sha256: 23da8d0da721d7eeb3091f8956880caa73173b778a05a720a23bcf5c6fc69147
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3390/foods11121767
  locator: §2.2 and Table 1, irrigation water per tree
  summary: The investigators compared four watering groups on twelve trees. Full irrigation
    supplied 800 L per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees
    received zero irrigation water.
  snapshot_sha256: 23da8d0da721d7eeb3091f8956880caa73173b778a05a720a23bcf5c6fc69147
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3390/foods11121767
  locator: §2.3 and Equation 5, fruit harvest and processing
  summary: In each year the fruit from three trees per treatment was processed separately.
    The laboratory yield percentage is extracted oil mass divided by centrifuged paste
    mass, multiplied by 100.
  snapshot_sha256: 23da8d0da721d7eeb3091f8956880caa73173b778a05a720a23bcf5c6fc69147
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3390/foods11121767
  locator: Table 3, oil yield row in both years and footnote
  summary: In 2019 the rainfed and fully irrigated means were 5.55 ± 0.76% and 9.31
    ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32% and 10.11 ± 0.50%.
    The errors are standard deviations. Tukey letters differed between these treatments
    within each year.
  snapshot_sha256: 23da8d0da721d7eeb3091f8956880caa73173b778a05a720a23bcf5c6fc69147
  accessed_at: '2026-12-18T04:23:26.372296Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/dugi-otok-karst-orchard-soil-and-olive-oil-yield/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/dugi-otok-karst-orchard-soil-and-olive-oil-yield/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/dugi-otok-karst-orchard-soil-and-olive-oil-yield/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Karst orchard soil and oil extraction yield under contrasting irrigation
    treatments
  outcome: supported
  summary: The trial took place near Žman on Dugi otok in Coratina olive trees growing
    in improved karst soil. The modified horizon extended to 40 cm. The upper silty
    clay contained 35.6% coarse fragments and the deeper layer 61.8%. Site bulk density
    averaged 1.23 g/cm³. Estimated field water capacity after correction for coarse
    fragments was 17.8%, and the stated wilting point was 10.2%. The investigators
    compared four watering groups on twelve trees. Full irrigation supplied 800 L
    per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees received zero
    irrigation water. In each year the fruit from three trees per treatment was processed
    separately. The laboratory yield percentage is extracted oil mass divided by centrifuged
    paste mass, multiplied by 100. In 2019 the rainfed and fully irrigated means were
    5.55 ± 0.76% and 9.31 ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32%
    and 10.11 ± 0.50%. The errors are standard deviations. Tukey letters differed
    between these treatments within each year.
  target_ids:
  - ENVO:00005772
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: dugi-otok-karst-orchard-soil-and-olive-oil-yield
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Žman orchard trial supports a two-season irrigation comparison on characterized
    karst soil
  description: The trial took place near Žman on Dugi otok in Coratina olive trees
    growing in improved karst soil. The modified horizon extended to 40 cm. The upper
    silty clay contained 35.6% coarse fragments and the deeper layer 61.8%. Site bulk
    density averaged 1.23 g/cm³. Estimated field water capacity after correction for
    coarse fragments was 17.8%, and the stated wilting point was 10.2%. The investigators
    compared four watering groups on twelve trees. Full irrigation supplied 800 L
    per tree in 2019 and 1,800 L per tree in 2020. The rainfed trees received zero
    irrigation water. In each year the fruit from three trees per treatment was processed
    separately. The laboratory yield percentage is extracted oil mass divided by centrifuged
    paste mass, multiplied by 100. In 2019 the rainfed and fully irrigated means were
    5.55 ± 0.76% and 9.31 ± 0.95%. In 2020 the corresponding means were 5.58 ± 0.32%
    and 10.11 ± 0.50%. The errors are standard deviations. Tukey letters differed
    between these treatments within each year.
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
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the site profile, soil water properties, metered irrigation and
    year-specific extraction yields.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the estimated field capacity, bulk density and coarse-fragment percentages
    in Methods.
  - Check metered water and within-year yield means in Tables 1 and 3.
  - Preserve the four existing orchard-soil graphs.
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
limitations:
- Three trees supplied oil samples per treatment in each season at one grove.
- Field water capacity characterizes the site. The experiment did not test its effect
  or report treatment-level soil moisture through time.
- The measured yield is oil mass per centrifuged paste mass. It does not establish
  production per tree or hectare.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T052456Z-ithaca-orchard-soil-groundcover-physics
  relationship: The Ithaca groundcover study concerned an apple orchard. The Žman
    olive experiment supplies independent evidence on a different soil and treatment.
```
