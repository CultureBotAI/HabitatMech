# Water potential and fracture of aggregates from Highfield grassland soil

- Review: 20261218T154357Z-highfield-grassland-bulk-soil-water-and-aggregate-fracture
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T15:41:03.219133Z
- Finished UTC: 2026-12-18T15:43:57.845449Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In Highfield grassland soil, 8–16 mm aggregates had geometric mean tensile strengths of 15.8, 20.1 and 25.9 kPa across three increasingly dry conditions. Management differences depended on the water potential and on whether the measurement was strength or energy to fracture.

## Scope And Provenance

Physical tests on aggregates and remolded soil from grassland plots, with continuous arable soil as a field comparator.

Selection: The frozen GOLD owner describes bulk soil from grasslands. At Highfield, three blocks per reseeded-grass plot supplied field soil from 6–15 cm. Investigators separated aggregates from this material. Continuous-arable plots provided a management comparator.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6e51d75f71ee7aca609f07211a92c5c078569cad.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.af0455b502 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml | generated | grassland bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.af0455b502 | The native validation passed. |

## Scientific And Domain Assessments

### Water potential and fracture of aggregates from Highfield grassland soil

evidence: supported. Targets: habitatmech:GOLD.af0455b502.

In March 2015, Obour et al. sampled three 2,750 cm³ blocks per plot at 6–15 cm in a Highfield silt loam. The investigators sampled blocks by soil depth and separated aggregate size classes from the blocks. Four randomized field blocks contained the grass, arable and ley-arable treatments after approximately 56 years of management. Batches of 15 aggregates within each size or water-potential class supplied the laboratory determinations. The farm and the field plots define the source replication. Air-dried grassland soil aggregates 8–16 mm across were resaturated then equilibrated to −100, −300 or −1000 hPa. Geometric mean tensile strength, calculated from the force at failure and effective aggregate diameter, rose from 15.8 through 20.1 to 25.9 kPa. Continuous-arable soil gave 15.3, 27.3 and 45.1 kPa. The management groups differed at −1000 hPa (P &lt; 0.05) and showed no detected strength difference at the two wetter settings. Table 3 reports management tests within each water potential. At −100 hPa, grass and arable aggregates required 1.64 and 0.62 J per kg of aggregate to fracture, respectively (P &lt; 0.05). At −300 hPa the geometric means were 1.68 and 1.36 J/kg, and at −1000 hPa they were 2.15 and 2.05 J/kg. The latter two management contrasts were nonsignificant. This endpoint integrates force over displacement to failure and divides the resulting energy by aggregate mass. For a separate portion of the Highfield soil from each plot, the gravimetric water content at the plastic limit was 0.34 in reseeded grass and 0.24 in continuous arable plots, in kg water per kg oven-dry soil (Table 1, distinct letters, P &lt; 0.05). The endpoint is the water content at which a thread of remolded soil began to crumble. The study compared established field management treatments and did not vary organic carbon independently.

## Findings

### F1: Grassland bulk soil lacks the Highfield water-potential and aggregate fracture measurements

minor / open / confirmed; issue key: highfield-grassland-bulk-soil-water-and-aggregate-fracture.

In Highfield grassland soil, 8–16 mm aggregates had geometric mean tensile strengths of 15.8, 20.1 and 25.9 kPa across three increasingly dry conditions. Management differences depended on the water potential and on whether the measurement was strength or energy to fracture.

## Recommended Actions And Acceptance Checks

### ACT1

Add the laboratory water-potential response and management comparisons for soil fracture energy and plastic limit.

- Verify the Highfield field treatments and the sampled bulk-soil blocks.
- Check the tensile strength and fracture energy in Table 3 at all three water potentials.
- Verify the independent plastic-limit measurement in Table 1 and distinguish plot replication from laboratory subsampling.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bulk_soil__c2e41395.yaml; Native GOLD grassland bulk-soil source and three existing study graphs | supports | The frozen GOLD owner describes bulk soil from grasslands. At Highfield, three blocks per reseeded-grass plot supplied field soil from 6–15 cm. Investigators separated aggregates from this material. Continuous-arable plots provided a management comparator. |
| E2 | https://doi.org/10.1016/j.still.2018.05.001; Sections 2.1–2.2 and 2.7.1, pp. 58–60, Highfield field layout, blocks, aggregate selection | supports | In March 2015, Obour et al. sampled three 2,750 cm³ blocks per plot at 6–15 cm in a Highfield silt loam. The investigators sampled blocks by soil depth and separated aggregate size classes from the blocks. Four randomized field blocks contained the grass, arable and ley-arable treatments after approximately 56 years of management. Batches of 15 aggregates within each size or water-potential class supplied the laboratory determinations. The farm and the field plots define the source replication. |
| E3 | https://doi.org/10.1016/j.still.2018.05.001; Sections 2.7.1, 2.8 and 3.3 and Table 3, pp. 59–61, A and G tensile strength in kPa | supports | Air-dried grassland soil aggregates 8–16 mm across were resaturated then equilibrated to −100, −300 or −1000 hPa. Geometric mean tensile strength, calculated from the force at failure and effective aggregate diameter, rose from 15.8 through 20.1 to 25.9 kPa. Continuous-arable soil gave 15.3, 27.3 and 45.1 kPa. The management groups differed at −1000 hPa (P &lt; 0.05) and showed no detected strength difference at the two wetter settings. Table 3 reports management tests within each water potential. |
| E4 | https://doi.org/10.1016/j.still.2018.05.001; Table 3 and Section 3.3, pp. 60–61, A and G mass-specific rupture energy, test letters and units | supports | At −100 hPa, grass and arable aggregates required 1.64 and 0.62 J per kg of aggregate to fracture, respectively (P &lt; 0.05). At −300 hPa the geometric means were 1.68 and 1.36 J/kg, and at −1000 hPa they were 2.15 and 2.05 J/kg. The latter two management contrasts were nonsignificant. This endpoint integrates force over displacement to failure and divides the resulting energy by aggregate mass. |
| E5 | https://doi.org/10.1016/j.still.2018.05.001; Table 1 and Section 2.5, p. 59, Highfield G and A plastic limit, footnote c and lower-case letters | supports | For a separate portion of the Highfield soil from each plot, the gravimetric water content at the plastic limit was 0.34 in reseeded grass and 0.24 in continuous arable plots, in kg water per kg oven-dry soil (Table 1, distinct letters, P &lt; 0.05). The endpoint is the water content at which a thread of remolded soil began to crumble. The study compared established field management treatments and did not vary organic carbon independently. |

## Limits And Additional Notes

- Fifteen aggregates per laboratory batch are subsamples within field plots. They do not increase the number of field blocks. Separate aggregates supplied destructive tests under each moisture condition.
- The paper reports management contrasts at each water potential. It gives no P value for the change between adjacent potentials in grass alone.
- These measurements characterize aggregates or remolded portions of 6–15 cm soil from one Highfield field experiment. Organic carbon covaried with management.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T154357Z-highfield-grassland-bulk-soil-water-and-aggregate-fracture
kind: record
repository: CultureBotAI/HabitatMech
title: Water potential and fracture of aggregates from Highfield grassland soil
started_at: '2026-12-18T15:41:03.219133Z'
finished_at: '2026-12-18T15:43:57.845449Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original measurements, their design and the associated
    field-work and laboratory methods. A second reader checked the tables, denominators
    and test letters.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In Highfield grassland soil, 8–16 mm aggregates had geometric mean tensile
  strengths of 15.8, 20.1 and 25.9 kPa across three increasingly dry conditions. Management
  differences depended on the water potential and on whether the measurement was strength
  or energy to fracture.
source:
  git_revision: 6e51d75f71ee7aca609f07211a92c5c078569cad
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
    sha256: 5763756aa21f0ddc29296246a06b602c99d1d6d7b1c85ff7a39979ab689693fa
    role: target
  - path: reviews/structured/20261217T144347Z-siziwang-grassland-bulk-soil-exudates/review.yaml
    sha256: 69f4d38d525c14fa098d5b7f627389c1d471e1506c950fd12342fa657f20c396
    role: context
targets:
- target_id: habitatmech:GOLD.af0455b502
  label: grassland bulk soil
  path: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
scope:
  description: Physical tests on aggregates and remolded soil from grassland plots,
    with continuous arable soil as a field comparator.
  selection: The frozen GOLD owner describes bulk soil from grasslands. At Highfield,
    three blocks per reseeded-grass plot supplied field soil from 6–15 cm. Investigators
    separated aggregates from this material. Continuous-arable plots provided a management
    comparator.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.af0455b502
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  locator: Native GOLD grassland bulk-soil source and three existing study graphs
  summary: The frozen GOLD owner describes bulk soil from grasslands. At Highfield,
    three blocks per reseeded-grass plot supplied field soil from 6–15 cm. Investigators
    separated aggregates from this material. Continuous-arable plots provided a management
    comparator.
  snapshot_sha256: 5763756aa21f0ddc29296246a06b602c99d1d6d7b1c85ff7a39979ab689693fa
  accessed_at: '2026-12-18T15:43:57.845449Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2018.05.001
  locator: Sections 2.1–2.2 and 2.7.1, pp. 58–60, Highfield field layout, blocks,
    aggregate selection
  summary: In March 2015, Obour et al. sampled three 2,750 cm³ blocks per plot at
    6–15 cm in a Highfield silt loam. The investigators sampled blocks by soil depth
    and separated aggregate size classes from the blocks. Four randomized field blocks
    contained the grass, arable and ley-arable treatments after approximately 56 years
    of management. Batches of 15 aggregates within each size or water-potential class
    supplied the laboratory determinations. The farm and the field plots define the
    source replication.
  snapshot_sha256: 6002718602386d6606ebfc1820af9c4d76e9acd4abbd6398cf8425c0f1b06b5e
  accessed_at: '2026-12-18T15:43:57.845449Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2018.05.001
  locator: Sections 2.7.1, 2.8 and 3.3 and Table 3, pp. 59–61, A and G tensile strength
    in kPa
  summary: Air-dried grassland soil aggregates 8–16 mm across were resaturated then
    equilibrated to −100, −300 or −1000 hPa. Geometric mean tensile strength, calculated
    from the force at failure and effective aggregate diameter, rose from 15.8 through
    20.1 to 25.9 kPa. Continuous-arable soil gave 15.3, 27.3 and 45.1 kPa. The management
    groups differed at −1000 hPa (P < 0.05) and showed no detected strength difference
    at the two wetter settings. Table 3 reports management tests within each water
    potential.
  snapshot_sha256: 6002718602386d6606ebfc1820af9c4d76e9acd4abbd6398cf8425c0f1b06b5e
  accessed_at: '2026-12-18T15:43:57.845449Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2018.05.001
  locator: Table 3 and Section 3.3, pp. 60–61, A and G mass-specific rupture energy,
    test letters and units
  summary: At −100 hPa, grass and arable aggregates required 1.64 and 0.62 J per kg
    of aggregate to fracture, respectively (P < 0.05). At −300 hPa the geometric means
    were 1.68 and 1.36 J/kg, and at −1000 hPa they were 2.15 and 2.05 J/kg. The latter
    two management contrasts were nonsignificant. This endpoint integrates force over
    displacement to failure and divides the resulting energy by aggregate mass.
  snapshot_sha256: 6002718602386d6606ebfc1820af9c4d76e9acd4abbd6398cf8425c0f1b06b5e
  accessed_at: '2026-12-18T15:43:57.845449Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2018.05.001
  locator: Table 1 and Section 2.5, p. 59, Highfield G and A plastic limit, footnote
    c and lower-case letters
  summary: For a separate portion of the Highfield soil from each plot, the gravimetric
    water content at the plastic limit was 0.34 in reseeded grass and 0.24 in continuous
    arable plots, in kg water per kg oven-dry soil (Table 1, distinct letters, P <
    0.05). The endpoint is the water content at which a thread of remolded soil began
    to crumble. The study compared established field management treatments and did
    not vary organic carbon independently.
  snapshot_sha256: 6002718602386d6606ebfc1820af9c4d76e9acd4abbd6398cf8425c0f1b06b5e
  accessed_at: '2026-12-18T15:43:57.845449Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__c2e41395.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/highfield-grassland-bulk-soil-water-and-aggregate-fracture/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/highfield-grassland-bulk-soil-water-and-aggregate-fracture/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-independent-sandstone-c384/.temp/highfield-grassland-bulk-soil-water-and-aggregate-fracture/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.af0455b502
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Water potential and fracture of aggregates from Highfield grassland soil
  outcome: supported
  summary: In March 2015, Obour et al. sampled three 2,750 cm³ blocks per plot at
    6–15 cm in a Highfield silt loam. The investigators sampled blocks by soil depth
    and separated aggregate size classes from the blocks. Four randomized field blocks
    contained the grass, arable and ley-arable treatments after approximately 56 years
    of management. Batches of 15 aggregates within each size or water-potential class
    supplied the laboratory determinations. The farm and the field plots define the
    source replication. Air-dried grassland soil aggregates 8–16 mm across were resaturated
    then equilibrated to −100, −300 or −1000 hPa. Geometric mean tensile strength,
    calculated from the force at failure and effective aggregate diameter, rose from
    15.8 through 20.1 to 25.9 kPa. Continuous-arable soil gave 15.3, 27.3 and 45.1
    kPa. The management groups differed at −1000 hPa (P < 0.05) and showed no detected
    strength difference at the two wetter settings. Table 3 reports management tests
    within each water potential. At −100 hPa, grass and arable aggregates required
    1.64 and 0.62 J per kg of aggregate to fracture, respectively (P < 0.05). At −300
    hPa the geometric means were 1.68 and 1.36 J/kg, and at −1000 hPa they were 2.15
    and 2.05 J/kg. The latter two management contrasts were nonsignificant. This endpoint
    integrates force over displacement to failure and divides the resulting energy
    by aggregate mass. For a separate portion of the Highfield soil from each plot,
    the gravimetric water content at the plastic limit was 0.34 in reseeded grass
    and 0.24 in continuous arable plots, in kg water per kg oven-dry soil (Table 1,
    distinct letters, P < 0.05). The endpoint is the water content at which a thread
    of remolded soil began to crumble. The study compared established field management
    treatments and did not vary organic carbon independently.
  target_ids:
  - habitatmech:GOLD.af0455b502
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: highfield-grassland-bulk-soil-water-and-aggregate-fracture
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Grassland bulk soil lacks the Highfield water-potential and aggregate fracture
    measurements
  description: In Highfield grassland soil, 8–16 mm aggregates had geometric mean
    tensile strengths of 15.8, 20.1 and 25.9 kPa across three increasingly dry conditions.
    Management differences depended on the water potential and on whether the measurement
    was strength or energy to fracture.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the laboratory water-potential response and management comparisons
    for soil fracture energy and plastic limit.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the Highfield field treatments and the sampled bulk-soil blocks.
  - Check the tensile strength and fracture energy in Table 3 at all three water potentials.
  - Verify the independent plastic-limit measurement in Table 1 and distinguish plot
    replication from laboratory subsampling.
  target_ids:
  - habitatmech:GOLD.af0455b502
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__c2e41395.yaml
    role: Authoritative study graph
limitations:
- Fifteen aggregates per laboratory batch are subsamples within field plots. They
  do not increase the number of field blocks. Separate aggregates supplied destructive
  tests under each moisture condition.
- The paper reports management contrasts at each water potential. It gives no P value
  for the change between adjacent potentials in grass alone.
- These measurements characterize aggregates or remolded portions of 6–15 cm soil
  from one Highfield field experiment. Organic carbon covaried with management.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T144347Z-siziwang-grassland-bulk-soil-exudates
  relationship: The Siziwang study describes grassland bulk-soil community measurements.
    Highfield tests physical fracture and plasticity in soil drawn from field blocks.
```
