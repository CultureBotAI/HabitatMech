# Rapid carbon dioxide release when dried grassland soil was rewetted in laboratory microcosms

- Review: 20261216T105837Z-grassland-microcosm-rewetting
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:56:45.382326Z
- Finished UTC: 2026-12-16T10:58:37.832721Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Rewetting dried grassland soil produced a carbon dioxide pulse whose highest measured rate was already present at the six-minute reading. On average, the soil released 41% of its four-day total during the first day.

## Scope And Provenance

Fraser and colleagues maintained small samples of surface soil from four permanent grassland sites through four drying and rewetting cycles over 28 days. In each cycle they dried the soil for three days, restored it to 45% of water-holding capacity and monitored carbon dioxide release from the individual experimental units. The untreated soil series had three replicates per soil.

Selection: The native habitat is soil held in a controlled microcosm. These soil-only units contained field soil maintained through a 28-day experimental moisture regime.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.b1d707114a | data/habitats/engineered/soil__5796ed83.yaml | generated | microcosm soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.b1d707114a | The native validation passed. |

## Scientific And Domain Assessments

### Timing of carbon dioxide release during repeated drying and rewetting of soil microcosms

evidence: supported. Targets: habitatmech:GOLD.b1d707114a.

Fraser and colleagues maintained small samples of surface soil from four permanent grassland sites through four drying and rewetting cycles over 28 days. In each cycle they dried the soil for three days, restored it to 45% of water-holding capacity and monitored carbon dioxide release from the individual experimental units. The untreated soil series had three replicates per soil. The highest measured carbon dioxide release rate after rewetting was already present at the first six-minute observation. Subsequent readings decreased. The measurement interval therefore bounds the timing of the maximum but does not identify its exact time (Figure 2 and Results). On average, 41% of the carbon dioxide measured in the 96 hours after rewetting was released in the first 24 hours, according to the numerical comparison in the Results. This describes the timing of cumulative gas release in the laboratory soil series. Carbon dioxide evolution is a net gas-release measurement. This time series alone cannot quantify contributions from living cells, extracellular reactions or abiotic processes, or predict emissions after a particular field rainstorm.

## Findings

### F1: Repeated rewetting of grassland soil microcosms produced a rapid measurable pulse of carbon dioxide

minor / open / confirmed; issue key: grassland-microcosm-rewetting.

Fraser and colleagues maintained small samples of surface soil from four permanent grassland sites through four drying and rewetting cycles over 28 days. In each cycle they dried the soil for three days, restored it to 45% of water-holding capacity and monitored carbon dioxide release from the individual experimental units. The untreated soil series had three replicates per soil. The highest measured carbon dioxide release rate after rewetting was already present at the first six-minute observation. Subsequent readings decreased. The measurement interval therefore bounds the timing of the maximum but does not identify its exact time (Figure 2 and Results). On average, 41% of the carbon dioxide measured in the 96 hours after rewetting was released in the first 24 hours, according to the numerical comparison in the Results. This describes the timing of cumulative gas release in the laboratory soil series. Carbon dioxide evolution is a net gas-release measurement. This time series alone cannot quantify contributions from living cells, extracellular reactions or abiotic processes, or predict emissions after a particular field rainstorm.

## Recommended Actions And Acceptance Checks

### ACT1

Add the observed early rate and first-day share of cumulative carbon dioxide release from the unamended grassland soils.

- Verify the soil origin, independent units and repeated moisture treatment against the Methods.
- Check the six-minute sampling limit and the first-day percentage against the Results, distinguishing instantaneous rates from cumulative release.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/engineered/soil__5796ed83.yaml; Native identity and source attestation | supports | The native habitat is soil held in a controlled microcosm. These soil-only units contained field soil maintained through a 28-day experimental moisture regime. |
| E2 | https://doi.org/10.1016/j.soilbio.2016.06.032; Methods for repeated drying and rewetting, Results paragraph on timing after wet-up and Figure 2. | supports | The paper documents the soil-filled experimental units, the temporal resolution and the proportion of gas recovered in the first day. |

## Limits And Additional Notes

- Carbon dioxide evolution is a net gas-release measurement. This time series alone cannot quantify contributions from living cells, extracellular reactions or abiotic processes, or predict emissions after a particular field rainstorm.
- The numerical 41% comparison uses the 96-hour denominator stated in the Results. The Figure 2 caption labels its full plotted wet period as 94 hours.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T105837Z-grassland-microcosm-rewetting
kind: record
repository: CultureBotAI/HabitatMech
title: Rapid carbon dioxide release when dried grassland soil was rewetted in laboratory
  microcosms
started_at: '2026-12-16T10:56:45.382326Z'
finished_at: '2026-12-16T10:58:37.832721Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the independent soil units, measurement cadence and
    numerical Results against the Figure 2 caption, and kept the attribution of gas
    sources outside the timed response.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Rewetting dried grassland soil produced a carbon dioxide pulse whose highest
  measured rate was already present at the six-minute reading. On average, the soil
  released 41% of its four-day total during the first day.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/engineered/soil__5796ed83.yaml
    sha256: feaedae5f55f31fa4e6b9b015d1739ea10ed57da952e57501561eba20bd062fd
    role: target
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
targets:
- target_id: habitatmech:GOLD.b1d707114a
  label: microcosm soil
  path: data/habitats/engineered/soil__5796ed83.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
scope:
  description: Fraser and colleagues maintained small samples of surface soil from
    four permanent grassland sites through four drying and rewetting cycles over 28
    days. In each cycle they dried the soil for three days, restored it to 45% of
    water-holding capacity and monitored carbon dioxide release from the individual
    experimental units. The untreated soil series had three replicates per soil.
  selection: The native habitat is soil held in a controlled microcosm. These soil-only
    units contained field soil maintained through a 28-day experimental moisture regime.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.b1d707114a
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/engineered/soil__5796ed83.yaml
  locator: Native identity and source attestation
  summary: The native habitat is soil held in a controlled microcosm. These soil-only
    units contained field soil maintained through a 28-day experimental moisture regime.
  snapshot_sha256: feaedae5f55f31fa4e6b9b015d1739ea10ed57da952e57501561eba20bd062fd
  accessed_at: '2026-12-16T10:58:37.832721Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.06.032
  locator: Methods for repeated drying and rewetting, Results paragraph on timing
    after wet-up and Figure 2.
  summary: The paper documents the soil-filled experimental units, the temporal resolution
    and the proportion of gas recovered in the first day.
  snapshot_sha256: c0e071dfda26362119acc35e82cc0aeb7daa3a007b18956604ddb3a316239027
  accessed_at: '2026-12-16T10:58:37.832721Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/engineered/soil__5796ed83.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/grassland-microcosm-rewetting/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/grassland-microcosm-rewetting/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-post27-environmental-four/.temp/grassland-microcosm-rewetting/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b1d707114a
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Timing of carbon dioxide release during repeated drying and rewetting of
    soil microcosms
  outcome: supported
  summary: Fraser and colleagues maintained small samples of surface soil from four
    permanent grassland sites through four drying and rewetting cycles over 28 days.
    In each cycle they dried the soil for three days, restored it to 45% of water-holding
    capacity and monitored carbon dioxide release from the individual experimental
    units. The untreated soil series had three replicates per soil. The highest measured
    carbon dioxide release rate after rewetting was already present at the first six-minute
    observation. Subsequent readings decreased. The measurement interval therefore
    bounds the timing of the maximum but does not identify its exact time (Figure
    2 and Results). On average, 41% of the carbon dioxide measured in the 96 hours
    after rewetting was released in the first 24 hours, according to the numerical
    comparison in the Results. This describes the timing of cumulative gas release
    in the laboratory soil series. Carbon dioxide evolution is a net gas-release measurement.
    This time series alone cannot quantify contributions from living cells, extracellular
    reactions or abiotic processes, or predict emissions after a particular field
    rainstorm.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: grassland-microcosm-rewetting
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Repeated rewetting of grassland soil microcosms produced a rapid measurable
    pulse of carbon dioxide
  description: Fraser and colleagues maintained small samples of surface soil from
    four permanent grassland sites through four drying and rewetting cycles over 28
    days. In each cycle they dried the soil for three days, restored it to 45% of
    water-holding capacity and monitored carbon dioxide release from the individual
    experimental units. The untreated soil series had three replicates per soil. The
    highest measured carbon dioxide release rate after rewetting was already present
    at the first six-minute observation. Subsequent readings decreased. The measurement
    interval therefore bounds the timing of the maximum but does not identify its
    exact time (Figure 2 and Results). On average, 41% of the carbon dioxide measured
    in the 96 hours after rewetting was released in the first 24 hours, according
    to the numerical comparison in the Results. This describes the timing of cumulative
    gas release in the laboratory soil series. Carbon dioxide evolution is a net gas-release
    measurement. This time series alone cannot quantify contributions from living
    cells, extracellular reactions or abiotic processes, or predict emissions after
    a particular field rainstorm.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the observed early rate and first-day share of cumulative carbon
    dioxide release from the unamended grassland soils.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the soil origin, independent units and repeated moisture treatment against
    the Methods.
  - Check the six-minute sampling limit and the first-day percentage against the Results,
    distinguishing instantaneous rates from cumulative release.
  target_ids:
  - habitatmech:GOLD.b1d707114a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__5796ed83.yaml
    role: Authoritative study graph
limitations:
- Carbon dioxide evolution is a net gas-release measurement. This time series alone
  cannot quantify contributions from living cells, extracellular reactions or abiotic
  processes, or predict emissions after a particular field rainstorm.
- The numerical 41% comparison uses the 96-hour denominator stated in the Results.
  The Figure 2 caption labels its full plotted wet period as 94 hours.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T130430Z-thirty-soil-owners-applied-scientific-followup
  relationship: The prior review covered a planted soil microcosm and its detritus
    treatment. This independent grassland soil experiment directly measured gas release
    during wetting.
```
