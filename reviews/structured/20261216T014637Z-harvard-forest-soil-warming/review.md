# Long-term warming and carbon stocks in Harvard Forest soil

- Review: 20261216T014637Z-harvard-forest-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T01:44:49.973749Z
- Finished UTC: 2026-12-16T01:46:37.676067Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors attributed a 31% decrease in forest-floor carbon stock to warming over 26 years. Direct measurements detected no statistically significant stock change across the upper 30 cm of mineral soil.

## Scope And Provenance

A soil-heating experiment in a mixed hardwood stand in central Massachusetts that began in 1991 and continued for 26 years.

Selection: Both the organic forest floor and mineral soil were sampled within the field plots. They are components of the soil profile at Harvard Forest.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ba5d1d890a3856e0d32874571887075c1546415e.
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

### Directly measured soil carbon stock response by horizon under experimental warming

evidence: supported. Targets: ENVO:00001998.

Heating and control plots received identical cable installations. The reported loss from the forest floor was 800 ± 300 g C/m². Mineral-soil loss inferred separately by carbon balance is outside the direct stock comparison.

## Findings

### F1: Directly measured soil carbon stock response by horizon under experimental warming has direct field evidence

minor / open / confirmed; issue key: harvard-forest-soil-warming.

Heating and control plots received identical cable installations. The reported loss from the forest floor was 800 ± 300 g C/m². Mineral-soil loss inferred separately by carbon balance is outside the direct stock comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the 26-year field comparison of forest-floor and mineral-soil carbon stocks to the soil record.

- Use the unpowered cable controls as the reference for the thermal treatment.
- Distinguish the forest-floor stock change from direct mineral-soil measurements and modeled estimates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil.yaml; Native identity and source attestation | supports | Both the organic forest floor and mineral soil were sampled within the field plots. They are components of the soil profile at Harvard Forest. |
| E2 | https://doi.org/10.1126/science.aan2874; Melillo et al. (2017), Science 358, 101–105, experimental design and direct carbon stock measurements. | supports | Six randomized blocks contained heated plots, unpowered cable controls and undisturbed plots. The reported stock comparison uses the matched cable controls and distinguishes the forest floor from the underlying mineral soil. |

## Limits And Additional Notes

- The response is from one mixed hardwood stand in central Massachusetts.
- A statistically unresolved mineral-soil treatment difference leaves its magnitude uncertain. The upper 30 cm excludes deeper soil.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T014637Z-harvard-forest-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Long-term warming and carbon stocks in Harvard Forest soil
started_at: '2026-12-16T01:44:49.973749Z'
finished_at: '2026-12-16T01:46:37.676067Z'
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
summary: The authors attributed a 31% decrease in forest-floor carbon stock to warming
  over 26 years. Direct measurements detected no statistically significant stock change
  across the upper 30 cm of mineral soil.
source:
  git_revision: ba5d1d890a3856e0d32874571887075c1546415e
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/soil.yaml
    sha256: ae4c22d236b7069ec91a2cdf3e51e6177c8b6511cc8db982d3506584891f1a6e
    role: target
  - path: reviews/structured/20261215T110601Z-soil-synthesis-six-evidence-proposal/review.yaml
    sha256: 22ef9fc60d8056e98d8171dbb9728ecd306528d4a51d1f54a51753dd7ac4b7c8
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
  description: A soil-heating experiment in a mixed hardwood stand in central Massachusetts
    that began in 1991 and continued for 26 years.
  selection: Both the organic forest floor and mineral soil were sampled within the
    field plots. They are components of the soil profile at Harvard Forest.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00001998
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil.yaml
  locator: Native identity and source attestation
  summary: Both the organic forest floor and mineral soil were sampled within the
    field plots. They are components of the soil profile at Harvard Forest.
  snapshot_sha256: ae4c22d236b7069ec91a2cdf3e51e6177c8b6511cc8db982d3506584891f1a6e
  accessed_at: '2026-12-16T01:46:37.676067Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1126/science.aan2874
  locator: Melillo et al. (2017), Science 358, 101–105, experimental design and direct
    carbon stock measurements.
  summary: Six randomized blocks contained heated plots, unpowered cable controls
    and undisturbed plots. The reported stock comparison uses the matched cable controls
    and distinguishes the forest floor from the underlying mineral soil.
  snapshot_sha256: 96b9d966509855b51b596e3f350d702578f9f706f4a316f2b42b8db55e3bc62b
  accessed_at: '2026-12-16T01:46:37.676067Z'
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
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-forest-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00001998
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-forest-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/harvard-forest-soil-warming/projected.tsv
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
  topic: Directly measured soil carbon stock response by horizon under experimental
    warming
  outcome: supported
  summary: Heating and control plots received identical cable installations. The reported
    loss from the forest floor was 800 ± 300 g C/m². Mineral-soil loss inferred separately
    by carbon balance is outside the direct stock comparison.
  target_ids:
  - ENVO:00001998
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: harvard-forest-soil-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Directly measured soil carbon stock response by horizon under experimental
    warming has direct field evidence
  description: Heating and control plots received identical cable installations. The
    reported loss from the forest floor was 800 ± 300 g C/m². Mineral-soil loss inferred
    separately by carbon balance is outside the direct stock comparison.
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
  description: Add the 26-year field comparison of forest-floor and mineral-soil carbon
    stocks to the soil record.
  finding_ids:
  - F1
  acceptance_checks:
  - Use the unpowered cable controls as the reference for the thermal treatment.
  - Distinguish the forest-floor stock change from direct mineral-soil measurements
    and modeled estimates.
  target_ids:
  - ENVO:00001998
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil.yaml
    role: Authoritative study graph
limitations:
- The response is from one mixed hardwood stand in central Massachusetts.
- A statistically unresolved mineral-soil treatment difference leaves its magnitude
  uncertain. The upper 30 cm excludes deeper soil.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T110601Z-soil-synthesis-six-evidence-proposal
  relationship: The prior review documents the source identity and its existing qualifications.
```
