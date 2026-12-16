# Lake-water temperature, level and pH during the 2017 unrest at Poás volcano

- Review: 20261216T052613Z-poas-geothermal-acid-lake-unrest
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:22:43.125228Z
- Finished UTC: 2026-12-16T05:26:13.538728Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017. Section 2.2.5, p. 6. The lake surface rose 1 m between March 28 and April 11 and another 0.5 m by April 13. The authors reported no rain during this interval. Section 2.2.5, p. 7. The authors described lake-water pH as nearly stable during the recorded warming. They reported pH 1.44 on March 28 and 1.39 on April 13.

## Scope And Provenance

Laguna Caliente occupied the active crater of Poás volcano in Costa Rica. The observations refer to the acidic lake present in March and April 2017. Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory team reported direct lake measurements through April 13. These repeated observations come from one lake.

Selection: Laguna Caliente occupied the active crater of Poás volcano in Costa Rica. The observations refer to the acidic lake present in March and April 2017.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.21e53e7981 | data/habitats/aquatic/acid_lake.yaml | generated | geothermal acid lake |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Closed baseline | passed | True | habitatmech:GOLD.21e53e7981 | The graphless record passed closed validation. |
| Strict baseline | passed | True | habitatmech:GOLD.21e53e7981 | The existing record passed strict validation. |
| Causal overlay | passed | True | habitatmech:GOLD.21e53e7981 | The four-edge proposal passed native overlay validation. |
| Projected record | passed | True | habitatmech:GOLD.21e53e7981 | Only the reviewed owner changed in the native projection. The resulting record passed strict validation. |

## Scientific And Domain Assessments

### Heated acidic crater lake at Poás

identity: supported. Targets: habitatmech:GOLD.21e53e7981.

Laguna Caliente occupied the active crater of Poás volcano in Costa Rica. The observations refer to the acidic lake present in March and April 2017.

### Time and site of observation

graph: supported. Targets: habitatmech:GOLD.21e53e7981.

Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory team reported direct lake measurements through April 13. These repeated observations come from one lake.

### Measured lake temperature, level and acidity

quantity: supported. Targets: habitatmech:GOLD.21e53e7981.

Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017. Section 2.2.5, p. 6. The lake surface rose 1 m between March 28 and April 11 and another 0.5 m by April 13. The authors reported no rain during this interval. Section 2.2.5, p. 7. The authors described lake-water pH as nearly stable during the recorded warming. They reported pH 1.44 on March 28 and 1.39 on April 13.

### One-site field series

scope: supported. Targets: habitatmech:GOLD.21e53e7981.

The record supports temporal co-occurrence in a single lake. Heat and fluid inputs from below were interpreted from monitoring data. Their individual contributions were not measured by this comparison. The paper gives no sample count within each visit, measurement uncertainty, instrument specification for these lake observations, or absolute elevation datum for the level changes. The 93 °C spring was 180 m south of the lake. Measurements after lake reformation in January 2018 concern a later water body. Both fall outside this series.

## Findings

### F1: Lake-water temperature, level and pH during the 2017 unrest at Poás volcano

minor / open / confirmed; issue key: poas-geothermal-acid-lake-unrest-observations.

Laguna Caliente occupied the active crater of Poás volcano in Costa Rica. The observations refer to the acidic lake present in March and April 2017. Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory team reported direct lake measurements through April 13. These repeated observations come from one lake.

## Recommended Actions And Acceptance Checks

### A1

Add the direct field observations with explicit temporal predicates.

- Retain the historical source intent finding and the distinct sediment child.
- Validate the forced canary, append-only history and all four field evidence items.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/acid_lake.yaml; Habitat definition, source attestation and status | supports | The ungrounded reviewed owner represents the thermal-springs acid-lake path. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Exact acid-lake path and its separate sediment child | supports | Frozen nodes 6886 and 6887 share the lake path, with zero direct memberships. The sediment child has a separate identifier. |
| E3 | https://doi.org/10.3389/feart.2018.00160; Results §2.2.5, pp. 6–7 | supports | Laguna Caliente occupied the active crater of Poás volcano in Costa Rica. The observations refer to the acidic lake present in March and April 2017. Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory team reported direct lake measurements through April 13. These repeated observations come from one lake. |
| E4 | https://doi.org/10.3389/feart.2018.00160; Results §2.2.5, four direct lake-temperature observations | supports | Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017. |
| E5 | https://doi.org/10.3389/feart.2018.00160; Results §2.2.5, two consecutive lake-level increments | supports | Section 2.2.5, p. 6. The lake surface rose 1 m between March 28 and April 11 and another 0.5 m by April 13. The authors reported no rain during this interval. |
| E6 | https://doi.org/10.3389/feart.2018.00160; Results §2.2.5, first and last lake pH | supports | Section 2.2.5, p. 7. The authors described lake-water pH as nearly stable during the recorded warming. They reported pH 1.44 on March 28 and 1.39 on April 13. |
| E7 | reviews/structured/20261011T212744Z-acid_lake/review.yaml; Independent October F1 on source intent and parent scope | supports | The original source-intent finding remains open and this site example cannot adjudicate its mapping. |

## Limits And Additional Notes

- The record supports temporal co-occurrence in a single lake. Heat and fluid inputs from below were interpreted from monitoring data. Their individual contributions were not measured by this comparison.
- The paper gives no sample count within each visit, measurement uncertainty, instrument specification for these lake observations, or absolute elevation datum for the level changes.
- The 93 °C spring was 180 m south of the lake. Measurements after lake reformation in January 2018 concern a later water body. Both fall outside this series.
- The legacy notes attached to the October decision and definition cite unrelated studies. This graph review has no decision or definition edit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T052613Z-poas-geothermal-acid-lake-unrest
kind: record
repository: CultureBotAI/HabitatMech
title: Lake-water temperature, level and pH during the 2017 unrest at Poás volcano
started_at: '2026-12-16T05:22:43.125228Z'
finished_at: '2026-12-16T05:26:13.538728Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected original study and source-identity records,
    retained the earlier record context, and checked the proposed native projection.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/aquatic/acid_lake.yaml
    sha256: 951e2f338da3832c223f17dc38897dd13a3c99c692e9ba84c75ed3adae25b7af
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/structured/20261011T212744Z-acid_lake/review.yaml
    sha256: 6b42cac93d9eb97f3c0bdfdc5d9a1e2c771759bda92e9d6d00c23b7fcd687186
    role: context
  - path: reviews/structured/20261012T125036Z-sediment__8e884524/review.yaml
    sha256: 6bbe4ec702ab29836ccaba273adcc641691a963f44d5052e91ab5cd6fbbf5f7e
    role: context
targets:
- target_id: habitatmech:GOLD.21e53e7981
  path: data/habitats/aquatic/acid_lake.yaml
  kind: generated
  label: geothermal acid lake
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_lake.yaml
    role: Authoritative causal graph for the geothermal acid lake owner
scope:
  description: Laguna Caliente occupied the active crater of Poás volcano in Costa
    Rica. The observations refer to the acidic lake present in March and April 2017.
    Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory
    team reported direct lake measurements through April 13. These repeated observations
    come from one lake.
  selection: Laguna Caliente occupied the active crater of Poás volcano in Costa Rica.
    The observations refer to the acidic lake present in March and April 2017.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.21e53e7981
summary: Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on
  March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017. Section
  2.2.5, p. 6. The lake surface rose 1 m between March 28 and April 11 and another
  0.5 m by April 13. The authors reported no rain during this interval. Section 2.2.5,
  p. 7. The authors described lake-water pH as nearly stable during the recorded warming.
  They reported pH 1.44 on March 28 and 1.39 on April 13.
checks:
- check_id: C1
  name: Closed baseline
  command: just validate data/habitats/aquatic/acid_lake.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.21e53e7981
  summary: The graphless record passed closed validation.
- check_id: C2
  name: Strict baseline
  command: just validate-strict data/habitats/aquatic/acid_lake.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.21e53e7981
  summary: The existing record passed strict validation.
- check_id: C3
  name: Causal overlay
  command: just validate-causal .temp/poas-geothermal-acid-lake/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.21e53e7981
  summary: The four-edge proposal passed native overlay validation.
- check_id: C4
  name: Projected record
  command: just validate-strict .temp/poas-geothermal-acid-lake/acid_lake.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.21e53e7981
  summary: Only the reviewed owner changed in the native projection. The resulting
    record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/acid_lake.yaml
  locator: Habitat definition, source attestation and status
  summary: The ungrounded reviewed owner represents the thermal-springs acid-lake
    path.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
  snapshot_sha256: 951e2f338da3832c223f17dc38897dd13a3c99c692e9ba84c75ed3adae25b7af
- evidence_id: E2
  kind: database
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact acid-lake path and its separate sediment child
  summary: Frozen nodes 6886 and 6887 share the lake path, with zero direct memberships.
    The sediment child has a separate identifier.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
  snapshot_sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/feart.2018.00160
  locator: Results §2.2.5, pp. 6–7
  summary: Laguna Caliente occupied the active crater of Poás volcano in Costa Rica.
    The observations refer to the acidic lake present in March and April 2017. Section
    2.2 documents volcanic unrest beginning in late March 2017. The observatory team
    reported direct lake measurements through April 13. These repeated observations
    come from one lake.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/feart.2018.00160
  locator: Results §2.2.5, four direct lake-temperature observations
  summary: Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on
    March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/feart.2018.00160
  locator: Results §2.2.5, two consecutive lake-level increments
  summary: Section 2.2.5, p. 6. The lake surface rose 1 m between March 28 and April
    11 and another 0.5 m by April 13. The authors reported no rain during this interval.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/feart.2018.00160
  locator: Results §2.2.5, first and last lake pH
  summary: Section 2.2.5, p. 7. The authors described lake-water pH as nearly stable
    during the recorded warming. They reported pH 1.44 on March 28 and 1.39 on April
    13.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
- evidence_id: E7
  kind: record_content
  reference: reviews/structured/20261011T212744Z-acid_lake/review.yaml
  locator: Independent October F1 on source intent and parent scope
  summary: The original source-intent finding remains open and this site example cannot
    adjudicate its mapping.
  support: supports
  accessed_at: '2026-12-16T05:26:13.533557Z'
  snapshot_sha256: 6b42cac93d9eb97f3c0bdfdc5d9a1e2c771759bda92e9d6d00c23b7fcd687186
assessments:
- assessment_id: A1
  area: identity
  topic: Heated acidic crater lake at Poás
  outcome: supported
  target_ids:
  - habitatmech:GOLD.21e53e7981
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: Laguna Caliente occupied the active crater of Poás volcano in Costa Rica.
    The observations refer to the acidic lake present in March and April 2017.
- assessment_id: A2
  area: graph
  topic: Time and site of observation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.21e53e7981
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: Section 2.2 documents volcanic unrest beginning in late March 2017. The
    observatory team reported direct lake measurements through April 13. These repeated
    observations come from one lake.
- assessment_id: A3
  area: quantity
  topic: Measured lake temperature, level and acidity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.21e53e7981
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Section 2.2.5, p. 6. Water temperatures at Laguna Caliente were 35 °C on
    March 28, 41 °C on April 4, 54 °C on April 10 and 64 °C on April 13, 2017. Section
    2.2.5, p. 6. The lake surface rose 1 m between March 28 and April 11 and another
    0.5 m by April 13. The authors reported no rain during this interval. Section
    2.2.5, p. 7. The authors described lake-water pH as nearly stable during the recorded
    warming. They reported pH 1.44 on March 28 and 1.39 on April 13.
- assessment_id: A4
  area: scope
  topic: One-site field series
  outcome: supported
  target_ids:
  - habitatmech:GOLD.21e53e7981
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: The record supports temporal co-occurrence in a single lake. Heat and fluid
    inputs from below were interpreted from monitoring data. Their individual contributions
    were not measured by this comparison. The paper gives no sample count within each
    visit, measurement uncertainty, instrument specification for these lake observations,
    or absolute elevation datum for the level changes. The 93 °C spring was 180 m
    south of the lake. Measurements after lake reformation in January 2018 concern
    a later water body. Both fall outside this series.
findings:
- finding_id: F1
  issue_key: poas-geothermal-acid-lake-unrest-observations
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Lake-water temperature, level and pH during the 2017 unrest at Poás volcano
  description: Laguna Caliente occupied the active crater of Poás volcano in Costa
    Rica. The observations refer to the acidic lake present in March and April 2017.
    Section 2.2 documents volcanic unrest beginning in late March 2017. The observatory
    team reported direct lake measurements through April 13. These repeated observations
    come from one lake.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  target_ids:
  - habitatmech:GOLD.21e53e7981
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_lake.yaml
    role: Authoritative causal graph for the geothermal acid lake owner
actions:
- action_id: A1
  description: Add the direct field observations with explicit temporal predicates.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.21e53e7981
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_lake.yaml
    role: Authoritative causal graph for the geothermal acid lake owner
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Retain the historical source intent finding and the distinct sediment child.
  - Validate the forced canary, append-only history and all four field evidence items.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261011T212744Z-acid_lake
  relationship: Prior source identity review. Its open F1 has independent acceptance
    criteria.
limitations:
- The record supports temporal co-occurrence in a single lake. Heat and fluid inputs
  from below were interpreted from monitoring data. Their individual contributions
  were not measured by this comparison.
- The paper gives no sample count within each visit, measurement uncertainty, instrument
  specification for these lake observations, or absolute elevation datum for the level
  changes.
- The 93 °C spring was 180 m south of the lake. Measurements after lake reformation
  in January 2018 concern a later water body. Both fall outside this series.
- The legacy notes attached to the October decision and definition cite unrelated
  studies. This graph review has no decision or definition edit.
```
