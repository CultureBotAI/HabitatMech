# Laboratory aging increased the exchange capacity of black locust biochar

- Review: 20261216T072231Z-black-locust-biochar-oxidation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T07:20:43.380671Z
- Finished UTC: 2026-12-16T07:22:31.523380Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

After four months, the char alone had higher potential cation exchange capacity at 70 °C than at 30 °C and a lower pH in water. Adding the char also increased the exchange capacity of a Cerrado subsoil relative to the soil-only control in the 70 °C treatment.

## Scope And Provenance

Black locust wood charcoal, tested alone and as an amendment to a Brazilian Cerrado subsoil.

Selection: The ENVO record denotes charcoal used as a soil amendment. The study used the same charcoal in particle-only incubations and in a char–soil mixture.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:2000007 | data/habitats/engineered/biochar.yaml | generated | biochar |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:2000007 | The native validation passed. |
| overlay | passed | True | ENVO:2000007 | The native validation passed. |
| strict | passed | True | ENVO:2000007 | The native validation passed. |

## Scientific And Domain Assessments

### Effects of laboratory aging temperature and biochar addition on potential cation exchange capacity

evidence: supported. Targets: ENVO:2000007.

Table 1 identifies the char-only treatment, subsoil controls and amended subsoil. Distinct letter groups support the specified contrasts. The authors measured potential cation exchange capacity at pH 7.

## Findings

### F1: A controlled charcoal-aging experiment supplies chemical responses for the biochar record

minor / open / confirmed; issue key: black-locust-biochar-oxidation.

Table 1 identifies the char-only treatment, subsoil controls and amended subsoil. Distinct letter groups support the specified contrasts. The authors measured potential cation exchange capacity at pH 7.

## Recommended Actions And Acceptance Checks

### ACT1

Add the temperature comparison for char particles and the paired subsoil amendment comparison.

- Compare the unamended, uninoculated char treatments in the upper half of Table 1.
- Check the 70 °C soil-only and amended rows, their significance groups, and the table footnotes.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/biochar.yaml; Native identity and source attestation | supports | The ENVO record denotes charcoal used as a soil amendment. The study used the same charcoal in particle-only incubations and in a char–soil mixture. |
| E2 | https://doi.org/10.1016/j.orggeochem.2006.06.022; Cheng et al. (2006), methods 2.1–2.2, Table 1, results 3.1. | supports | The authors measured potential cation exchange capacity and pH separately in black locust wood char and in subsoil amended with the same char. |

## Limits And Additional Notes

- The four-month incubations used one wood char and one subsoil. The 70 °C treatment was an accelerated laboratory condition.
- The exchange-capacity measurements do not directly measure crop uptake, nutrient leaching or field fertility.
- A footnote on the 30 °C soil-plus-char row refers to material before incubation. Only the unambiguous 70 °C mixture contrast is included.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T072231Z-black-locust-biochar-oxidation
kind: record
repository: CultureBotAI/HabitatMech
title: Laboratory aging increased the exchange capacity of black locust biochar
started_at: '2026-12-16T07:20:43.380671Z'
finished_at: '2026-12-16T07:22:31.523380Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original methods and compared the charcoal-only rows,
    subsoil controls, reported dispersions and significance groups in Table 1.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: After four months, the char alone had higher potential cation exchange capacity
  at 70 °C than at 30 °C and a lower pH in water. Adding the char also increased the
  exchange capacity of a Cerrado subsoil relative to the soil-only control in the
  70 °C treatment.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/biochar.yaml
    sha256: b888348b53cb2957684b25cc7410c1ac7c76c19df712e664fb549358376b0a68
    role: target
  - path: reviews/structured/20261211T205152Z-biochar-recovered-particle-composition/review.yaml
    sha256: eb0ecf1bfee7575d319ce670356c27988bf98d465e6b3eec82df3d8e8f1748f0
    role: context
targets:
- target_id: ENVO:2000007
  label: biochar
  path: data/habitats/engineered/biochar.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biochar.yaml
    role: Authoritative study graph
scope:
  description: Black locust wood charcoal, tested alone and as an amendment to a Brazilian
    Cerrado subsoil.
  selection: The ENVO record denotes charcoal used as a soil amendment. The study
    used the same charcoal in particle-only incubations and in a char–soil mixture.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:2000007
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/biochar.yaml
  locator: Native identity and source attestation
  summary: The ENVO record denotes charcoal used as a soil amendment. The study used
    the same charcoal in particle-only incubations and in a char–soil mixture.
  snapshot_sha256: b888348b53cb2957684b25cc7410c1ac7c76c19df712e664fb549358376b0a68
  accessed_at: '2026-12-16T07:22:31.523380Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.orggeochem.2006.06.022
  locator: Cheng et al. (2006), methods 2.1–2.2, Table 1, results 3.1.
  summary: The authors measured potential cation exchange capacity and pH separately
    in black locust wood char and in subsoil amended with the same char.
  snapshot_sha256: f796e488fa053b34cd71fe2f1c6e0029c4f970509f15fe5a6fb4c362e4f78fdf
  accessed_at: '2026-12-16T07:22:31.523380Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/biochar.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/black-locust-biochar-oxidation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/black-locust-biochar-oxidation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/black-locust-biochar-oxidation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:2000007
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Effects of laboratory aging temperature and biochar addition on potential
    cation exchange capacity
  outcome: supported
  summary: Table 1 identifies the char-only treatment, subsoil controls and amended
    subsoil. Distinct letter groups support the specified contrasts. The authors measured
    potential cation exchange capacity at pH 7.
  target_ids:
  - ENVO:2000007
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: black-locust-biochar-oxidation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A controlled charcoal-aging experiment supplies chemical responses for the
    biochar record
  description: Table 1 identifies the char-only treatment, subsoil controls and amended
    subsoil. Distinct letter groups support the specified contrasts. The authors measured
    potential cation exchange capacity at pH 7.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - ENVO:2000007
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biochar.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the temperature comparison for char particles and the paired subsoil
    amendment comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Compare the unamended, uninoculated char treatments in the upper half of Table
    1.
  - Check the 70 °C soil-only and amended rows, their significance groups, and the
    table footnotes.
  target_ids:
  - ENVO:2000007
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biochar.yaml
    role: Authoritative study graph
limitations:
- The four-month incubations used one wood char and one subsoil. The 70 °C treatment
  was an accelerated laboratory condition.
- The exchange-capacity measurements do not directly measure crop uptake, nutrient
  leaching or field fertility.
- A footnote on the 30 °C soil-plus-char row refers to material before incubation.
  Only the unambiguous 70 °C mixture contrast is included.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T205152Z-biochar-recovered-particle-composition
  relationship: The earlier study assessed bacterial composition on recovered manure-derived
    char particles. The wood-char experiment measures chemical responses to aging
    and soil amendment.
```
