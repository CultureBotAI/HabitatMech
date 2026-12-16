# Lime addition, soil pH and extractable cadmium in a flooded Xiangtan rice paddy

- Review: 20261216T031602Z-xiangtan-paddy-soil-liming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T03:12:14.976789Z
- Finished UTC: 2026-12-16T03:16:02.009182Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At rice maturity, limed plots had higher rhizosphere soil pH and less DTPA-extractable cadmium than unlimed plots under the same flooding regime. Each treatment had three replicate field plots.

## Scope And Provenance

The rice rhizosphere within cadmium-contaminated, continuously flooded field plots in Xiangtan County, Hunan, in the 2015 rice growing season.

Selection: The native habitat is contaminated paddy field soil. The authors measured baseline total cadmium in the paddy soil and sampled its rice rhizosphere following field treatment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8dbd5ff857 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml | generated | contaminated paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8dbd5ff857 | The native validation passed. |

## Scientific And Domain Assessments

### Matched flooded field plots testing lime in cadmium-contaminated paddy soil

evidence: supported. Targets: habitatmech:GOLD.8dbd5ff857.

The matched contrast changes lime application while keeping flooding and sampling stage constant. Table 3 gives rhizosphere pH and extractable cadmium. The extraction measures an operationally defined soil fraction.

## Findings

### F1: A replicated flooded-paddy trial directly tests liming effects on rhizosphere pH and extractable cadmium

minor / open / confirmed; issue key: xiangtan-paddy-soil-liming.

The matched contrast changes lime application while keeping flooding and sampling stage constant. Table 3 gives rhizosphere pH and extractable cadmium. The extraction measures an operationally defined soil fraction.

## Recommended Actions And Acceptance Checks

### ACT1

Record the effect of field liming on maturity-stage soil pH and DTPA-extractable cadmium around rice roots in flooded plots.

- Compare only the continuously flooded treatments with and without lime at rice maturity. Use the soil compartment sampled from rice roots.
- Keep the DTPA extraction endpoint distinct from total soil cadmium, groundwater concentration and metal removal from the paddy.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/contaminated_paddy_field_soil.yaml; Native identity and source attestation | supports | The native habitat is contaminated paddy field soil. The authors measured baseline total cadmium in the paddy soil and sampled its rice rhizosphere following field treatment. |
| E2 | https://doi.org/10.3390/ijerph16030498; Field setup and sampling sections, Tables 1–3 and Results section 3.2. Maturity-stage comparison between flooded plots with and without lime. | supports | Randomly arranged field plots received lime or no lime under the same continuous flooding regime. The authors separated soil adhering to the rice roots and measured pH and DTPA-extractable cadmium. |

## Limits And Additional Notes

- This comparison is specific to one contaminated field, rice cultivar and growing season. The soil sampled at harvest was shaken from rice roots.
- DTPA-extractable cadmium describes the fraction recovered by an analytical extraction. A decrease does not quantify a loss of total cadmium. The paper reports a percentage using more precision than the rounded Table 3 means.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T031602Z-xiangtan-paddy-soil-liming
kind: record
repository: CultureBotAI/HabitatMech
title: Lime addition, soil pH and extractable cadmium in a flooded Xiangtan rice paddy
started_at: '2026-12-16T03:12:14.976789Z'
finished_at: '2026-12-16T03:16:02.009182Z'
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
summary: At rice maturity, limed plots had higher rhizosphere soil pH and less DTPA-extractable
  cadmium than unlimed plots under the same flooding regime. Each treatment had three
  replicate field plots.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
    sha256: 1622c319758301c8f9949ee091a8f15995f06bf0fb072dbfbbe5406b719ad4d3
    role: target
  - path: reviews/structured/20261211T163040Z-contaminated-paddy-soil-arsenic-assays/review.yaml
    sha256: a4901866f535c5e751f4694b74311e0c2e74c5d543245983b20a2a59410caa3b
    role: context
targets:
- target_id: habitatmech:GOLD.8dbd5ff857
  label: contaminated paddy field soil
  path: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
scope:
  description: The rice rhizosphere within cadmium-contaminated, continuously flooded
    field plots in Xiangtan County, Hunan, in the 2015 rice growing season.
  selection: The native habitat is contaminated paddy field soil. The authors measured
    baseline total cadmium in the paddy soil and sampled its rice rhizosphere following
    field treatment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8dbd5ff857
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  locator: Native identity and source attestation
  summary: The native habitat is contaminated paddy field soil. The authors measured
    baseline total cadmium in the paddy soil and sampled its rice rhizosphere following
    field treatment.
  snapshot_sha256: 1622c319758301c8f9949ee091a8f15995f06bf0fb072dbfbbe5406b719ad4d3
  accessed_at: '2026-12-16T03:16:02.009182Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3390/ijerph16030498
  locator: Field setup and sampling sections, Tables 1–3 and Results section 3.2.
    Maturity-stage comparison between flooded plots with and without lime.
  summary: Randomly arranged field plots received lime or no lime under the same continuous
    flooding regime. The authors separated soil adhering to the rice roots and measured
    pH and DTPA-extractable cadmium.
  snapshot_sha256: ee6c14cce9f9df22d5372c98e6d58c873ac63d670e09569012b97cbfa86ab1f2
  accessed_at: '2026-12-16T03:16:02.009182Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/contaminated_paddy_field_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/xiangtan-paddy-soil-liming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/xiangtan-paddy-soil-liming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/xiangtan-paddy-soil-liming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Matched flooded field plots testing lime in cadmium-contaminated paddy soil
  outcome: supported
  summary: The matched contrast changes lime application while keeping flooding and
    sampling stage constant. Table 3 gives rhizosphere pH and extractable cadmium.
    The extraction measures an operationally defined soil fraction.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: xiangtan-paddy-soil-liming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A replicated flooded-paddy trial directly tests liming effects on rhizosphere
    pH and extractable cadmium
  description: The matched contrast changes lime application while keeping flooding
    and sampling stage constant. Table 3 gives rhizosphere pH and extractable cadmium.
    The extraction measures an operationally defined soil fraction.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Record the effect of field liming on maturity-stage soil pH and DTPA-extractable
    cadmium around rice roots in flooded plots.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare only the continuously flooded treatments with and without lime at rice
    maturity. Use the soil compartment sampled from rice roots.
  - Keep the DTPA extraction endpoint distinct from total soil cadmium, groundwater
    concentration and metal removal from the paddy.
  target_ids:
  - habitatmech:GOLD.8dbd5ff857
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/contaminated_paddy_field_soil.yaml
    role: Authoritative study graph
limitations:
- This comparison is specific to one contaminated field, rice cultivar and growing
  season. The soil sampled at harvest was shaken from rice roots.
- DTPA-extractable cadmium describes the fraction recovered by an analytical extraction.
  A decrease does not quantify a loss of total cadmium. The paper reports a percentage
  using more precision than the rounded Table 3 means.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T163040Z-contaminated-paddy-soil-arsenic-assays
  relationship: The prior review documents the source identity and its existing qualifications.
```
