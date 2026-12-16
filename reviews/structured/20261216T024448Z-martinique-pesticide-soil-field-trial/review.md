# Chlordecone concentrations declined during a field remediation trial in Martinique

- Review: 20261216T024448Z-martinique-pesticide-soil-field-trial
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T02:42:19.939739Z
- Finished UTC: 2026-12-16T02:44:48.314141Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

During iron-based field remediation, parent chlordecone in plot PA declined from 1.50 mg/kg at treatment start to 0.39 mg/kg on day 37 in the Table 7 time series. An assayed transformation product rose above its reporting limit during the same period.

## Scope And Provenance

Formerly pesticide-treated plantation soil in Martinique. The second phase of the field trial followed one contaminated Nitisol plot (PA) through 37 days of treatment.

Selection: Prior pesticide application had left measurable chlordecone in the 0–40 cm soil layer. This is a sampled contaminated soil, matching the native record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8ebd2ee3c5 | data/habitats/terrestrial/pesticide.yaml | generated | pesticide-contaminated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.8ebd2ee3c5 | The native validation passed. |

## Scientific And Domain Assessments

### Measured changes in legacy pesticide residues in a field-treated soil

evidence: supported. Targets: habitatmech:GOLD.8ebd2ee3c5.

The measured soil series supports a decline in the parent compound and the appearance of a transformation product. This one-plot series does not establish how much each component of the field treatment contributed.

## Findings

### F1: Repeated samples of treated plantation soil show a decline in parent chlordecone and appearance of a transformation product

minor / open / confirmed; issue key: martinique-pesticide-soil-field-trial.

The measured soil series supports a decline in the parent compound and the appearance of a transformation product. This one-plot series does not establish how much each component of the field treatment contributed.

## Recommended Actions And Acceptance Checks

### ACT1

Add the plot-specific pesticide concentration and transformation evidence from Martinique.

- Use Table 7 consistently for the PA time series and keep measurements from the other trial plots separate.
- Treat product detection as evidence of transformation and leave total mineralization and risk outside the graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/pesticide.yaml; Native identity and source attestation | supports | Prior pesticide application had left measurable chlordecone in the 0–40 cm soil layer. This is a sampled contaminated soil, matching the native record. |
| E2 | https://doi.org/10.1007/s11356-020-07603-z; Mouvet et al. (2020), Experimental plot and remediation treatments, second-phase plot PA, Table 7 and discussion. Author-deposited manuscript HAL-02527259. | supports | Table 7 directly reports a time series of parent chlordecone and transformation products in the iron-treated soil. The second-phase plot is identified separately from the neighboring trials. |

## Limits And Additional Notes

- Plot PA received a combined field treatment that included soil disturbance and water management. Repeated samples from the same plot do not independently replicate the treatment.
- Table 7 gives a day-zero mean of 1.50 mg/kg. The Conclusions give an initial value of 1.35 mg/kg. The graph uses the measurements in the same table for every date.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T024448Z-martinique-pesticide-soil-field-trial
kind: record
repository: CultureBotAI/HabitatMech
title: Chlordecone concentrations declined during a field remediation trial in Martinique
started_at: '2026-12-16T02:42:19.939739Z'
finished_at: '2026-12-16T02:44:48.314141Z'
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
summary: During iron-based field remediation, parent chlordecone in plot PA declined
  from 1.50 mg/kg at treatment start to 0.39 mg/kg on day 37 in the Table 7 time series.
  An assayed transformation product rose above its reporting limit during the same
  period.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/pesticide.yaml
    sha256: dea24aeb195d04741557583e8d57a5e4a9e3b05fd1254e809e7121fdac28aaab
    role: target
  - path: reviews/structured/20261211T203247Z-pesticide-soil-identity-atrazine-response/review.yaml
    sha256: dd092c3ee081a545426da22d6b58b78bfffc15ebf937d41a3bc49885aa63add7
    role: context
targets:
- target_id: habitatmech:GOLD.8ebd2ee3c5
  label: pesticide-contaminated soil
  path: data/habitats/terrestrial/pesticide.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
scope:
  description: Formerly pesticide-treated plantation soil in Martinique. The second
    phase of the field trial followed one contaminated Nitisol plot (PA) through 37
    days of treatment.
  selection: Prior pesticide application had left measurable chlordecone in the 0–40
    cm soil layer. This is a sampled contaminated soil, matching the native record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/pesticide.yaml
  locator: Native identity and source attestation
  summary: Prior pesticide application had left measurable chlordecone in the 0–40
    cm soil layer. This is a sampled contaminated soil, matching the native record.
  snapshot_sha256: dea24aeb195d04741557583e8d57a5e4a9e3b05fd1254e809e7121fdac28aaab
  accessed_at: '2026-12-16T02:44:48.314141Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1007/s11356-020-07603-z
  locator: Mouvet et al. (2020), Experimental plot and remediation treatments, second-phase
    plot PA, Table 7 and discussion. Author-deposited manuscript HAL-02527259.
  summary: Table 7 directly reports a time series of parent chlordecone and transformation
    products in the iron-treated soil. The second-phase plot is identified separately
    from the neighboring trials.
  snapshot_sha256: 776726562c6e985eed7be4e4ed75cee370bcd93936986722bf82c690fa777524
  accessed_at: '2026-12-16T02:44:48.314141Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/pesticide.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/martinique-pesticide-soil-field-trial/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/martinique-pesticide-soil-field-trial/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-floodplain-lake-sediment-c384/.temp/martinique-pesticide-soil-field-trial/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured changes in legacy pesticide residues in a field-treated soil
  outcome: supported
  summary: The measured soil series supports a decline in the parent compound and
    the appearance of a transformation product. This one-plot series does not establish
    how much each component of the field treatment contributed.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: martinique-pesticide-soil-field-trial
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Repeated samples of treated plantation soil show a decline in parent chlordecone
    and appearance of a transformation product
  description: The measured soil series supports a decline in the parent compound
    and the appearance of a transformation product. This one-plot series does not
    establish how much each component of the field treatment contributed.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the plot-specific pesticide concentration and transformation evidence
    from Martinique.
  finding_ids:
  - F1
  acceptance_checks:
  - Use Table 7 consistently for the PA time series and keep measurements from the
    other trial plots separate.
  - Treat product detection as evidence of transformation and leave total mineralization
    and risk outside the graph.
  target_ids:
  - habitatmech:GOLD.8ebd2ee3c5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pesticide.yaml
    role: Authoritative study graph
limitations:
- Plot PA received a combined field treatment that included soil disturbance and water
  management. Repeated samples from the same plot do not independently replicate the
  treatment.
- Table 7 gives a day-zero mean of 1.50 mg/kg. The Conclusions give an initial value
  of 1.35 mg/kg. The graph uses the measurements in the same table for every date.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T203247Z-pesticide-soil-identity-atrazine-response
  relationship: The prior review documents the source identity and its existing qualifications.
```
