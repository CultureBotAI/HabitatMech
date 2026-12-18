# Carbon-normalized respiration in North Slope tundra soil and added litter

- Review: 20261218T041937Z-north-slope-soil-and-litter-carbon-normalization
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T04:17:44.588317Z
- Finished UTC: 2026-12-18T04:19:37.530066Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Leaf litter in organic soil and fine-root litter in mineral soil each increased the headspace CO₂ production rate per gram of combined soil and litter carbon at the one-month measurement. Each horizon was compared with its own no-litter control. The CO₂ measurement combined carbon from soil and litter.

## Scope And Provenance

Two measured responses in the North Slope litter-addition graph of the tundra bulk-soil owner. Its other three edges and two separate graphs retain their original scientific content.

Selection: The existing five-edge laboratory graph describes CO₂ production from the two soils after litter addition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 88d7207aa61b9b9e6a6873a8eae81d57d5910e38.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.660a97fe3c | data/habitats/terrestrial/bulk_soil__9c49c281.yaml | generated | tundra bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.660a97fe3c | The native validation passed. |

## Scientific And Domain Assessments

### Carbon source, denominator and sampling interval in root-free Alaskan tundra soils

evidence: supported. Targets: habitatmech:GOLD.660a97fe3c.

The authors estimated CO₂ production from three headspace concentrations over eight hours. They normalized each slope to the organic carbon in the soil plus carbon in any added litter. Soil-derived and litter-derived CO₂ were measured together. Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted mean CO₂ production rate rose from about 13.5 without litter to 17.4 with leaf litter (F₁,₅ = 18.11, P = 0.007). Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted mean CO₂ production rate rose from about 5.3 without litter to 7.3 with fine-root litter (F₁,₅ = 18.89, P = 0.007). The vertical axis of Figure 2.1a gives micromoles of CO₂ per gram of carbon per hour. Chapter 2 Methods on p. 14 gives a daily rate. The plotted values retain the figure scale, so a conversion to an absolute daily rate is unresolved. Nine field sites formed three groups associated with alder, birch and willow. Within each group, cores from three sites were pooled separately by shrub cover and soil horizon. The three shrub species supplied replication in the model. The 288 microcosms provided 24 treatment means after averaging technical replicates. Published Figure 1a for the same experiment confirms the four plotted means and the hourly axis.

## Findings

### F1: The measured respiration rates combine carbon from the soil and litter

minor / open / confirmed; issue key: north-slope-soil-and-litter-carbon-normalization.

The graph description attributes CO₂ production to the soil, and both response nodes omit the total-carbon denominator. The primary study measured an incubation rate after one month. Its Methods and figure use different time units.

## Recommended Actions And Acceptance Checks

### ACT1

Identify combined soil and litter carbon as the denominator and source pool for the measured North Slope respiration rates, and record the printed time-unit discrepancy.

- Retain all three graphs and every stable node and edge identifier.
- Bind both responses to the combined organic carbon in the soil and any added litter.
- Keep the two within-horizon effects and report the contradictory time units printed in the source.
- Retain the thesis citation on each edge and identify the journal figure as a second report of the same experiment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/bulk_soil__9c49c281.yaml; North Slope graph description, two response nodes and two outcome edges | supports | Two measured responses in the North Slope litter-addition graph of the tundra bulk-soil owner. Its other three edges and two separate graphs retain their original scientific content. |
| E2 | https://openscholar.uga.edu/record/19335; Phillips, chapter 2, experiment 1, pp. 11–15, 17–18 and Figure 2.1a (p. 28) | supports | The authors estimated CO₂ production from three headspace concentrations over eight hours. They normalized each slope to the organic carbon in the soil plus carbon in any added litter. Soil-derived and litter-derived CO₂ were measured together. The vertical axis of Figure 2.1a gives micromoles of CO₂ per gram of carbon per hour. Chapter 2 Methods on p. 14 gives a daily rate. The plotted values retain the figure scale, so a conversion to an absolute daily rate is unresolved. |
| E3 | https://openscholar.uga.edu/record/19335; Chapter 2 experimental design and Results, Figure 2.1a | supports | Nine field sites formed three groups associated with alder, birch and willow. Within each group, cores from three sites were pooled separately by shrub cover and soil horizon. The three shrub species supplied replication in the model. The 288 microcosms provided 24 treatment means after averaging technical replicates. Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted mean CO₂ production rate rose from about 13.5 without litter to 17.4 with leaf litter (F₁,₅ = 18.11, P = 0.007). Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted mean CO₂ production rate rose from about 5.3 without litter to 7.3 with fine-root litter (F₁,₅ = 18.89, P = 0.007). |
| E4 | reviews/structured/20261216T051118Z-brooks-range-tundra-bulk-soil/review.yaml; Brooks Range litter trial, finding F1 | supports | The earlier review correctly separated litter treatments by horizon and identified the pooled field origins. |
| E5 | DOI:10.1016/j.pedobi.2018.11.002; Phillips and Wurzburger (2019), Figure 1a, litter contrast within each horizon | supports | Published Figure 1a for the same experiment confirms the four plotted means and the hourly axis. |

## Limits And Additional Notes

- The vertical axis of Figure 2.1a gives micromoles of CO₂ per gram of carbon per hour. Chapter 2 Methods on p. 14 gives a daily rate. The plotted values retain the figure scale, so a conversion to an absolute daily rate is unresolved.
- The gas assay did not apportion CO₂ between amended litter and pre-existing soil organic matter. The two horizons received different litter types.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T041937Z-north-slope-soil-and-litter-carbon-normalization
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon-normalized respiration in North Slope tundra soil and added litter
started_at: '2026-12-18T04:17:44.588317Z'
finished_at: '2026-12-18T04:19:37.530066Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator examined the dissertation’s experimental design,
    Methods and original figure and compared each selected field with the current
    native graph. A second reader independently verified the plotted values and units.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Leaf litter in organic soil and fine-root litter in mineral soil each increased
  the headspace CO₂ production rate per gram of combined soil and litter carbon at
  the one-month measurement. Each horizon was compared with its own no-litter control.
  The CO₂ measurement combined carbon from soil and litter.
source:
  git_revision: 88d7207aa61b9b9e6a6873a8eae81d57d5910e38
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: 9c5302ef35593c9699bae98b12b149641cbd63108bba9fb7c03602691bede64b
    role: target
  - path: reviews/structured/20261216T051118Z-brooks-range-tundra-bulk-soil/review.yaml
    sha256: a452daaa49f88876fa6eec4b165ae3bdd6ed35f6736e7e1e4077b5e86bc70c97
    role: context
  - path: reviews/structured/20261217T005213Z-abisko-tundra-bulk-soil-nitrogen-tracers/review.yaml
    sha256: a56ccbe195d44bc55f8196ea1093e48b006f4a6af1a9fb121267918a899e659d
    role: context
targets:
- target_id: habitatmech:GOLD.660a97fe3c
  label: tundra bulk soil
  path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
scope:
  description: Two measured responses in the North Slope litter-addition graph of
    the tundra bulk-soil owner. Its other three edges and two separate graphs retain
    their original scientific content.
  selection: The existing five-edge laboratory graph describes CO₂ production from
    the two soils after litter addition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.660a97fe3c
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/bulk_soil__9c49c281.yaml
  locator: North Slope graph description, two response nodes and two outcome edges
  summary: Two measured responses in the North Slope litter-addition graph of the
    tundra bulk-soil owner. Its other three edges and two separate graphs retain their
    original scientific content.
  snapshot_sha256: 1fae0edb3e3dcc0cb0e3af0fda558374a52c902f24eb7ec4a28ce6edd1dcde01
  accessed_at: '2026-12-18T04:19:37.530066Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://openscholar.uga.edu/record/19335
  locator: Phillips, chapter 2, experiment 1, pp. 11–15, 17–18 and Figure 2.1a (p.
    28)
  summary: The authors estimated CO₂ production from three headspace concentrations
    over eight hours. They normalized each slope to the organic carbon in the soil
    plus carbon in any added litter. Soil-derived and litter-derived CO₂ were measured
    together. The vertical axis of Figure 2.1a gives micromoles of CO₂ per gram of
    carbon per hour. Chapter 2 Methods on p. 14 gives a daily rate. The plotted values
    retain the figure scale, so a conversion to an absolute daily rate is unresolved.
  snapshot_sha256: b110cfb86cafb82f22c3c9fbd95bfcb8972e9c4a490124cea4c14b0e0363bbf8
  accessed_at: '2026-12-18T04:19:37.530066Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://openscholar.uga.edu/record/19335
  locator: Chapter 2 experimental design and Results, Figure 2.1a
  summary: Nine field sites formed three groups associated with alder, birch and willow.
    Within each group, cores from three sites were pooled separately by shrub cover
    and soil horizon. The three shrub species supplied replication in the model. The
    288 microcosms provided 24 treatment means after averaging technical replicates.
    Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted mean
    CO₂ production rate rose from about 13.5 without litter to 17.4 with leaf litter
    (F₁,₅ = 18.11, P = 0.007). Phillips, chapter 2, Figure 2.1a and Results. After
    one month the plotted mean CO₂ production rate rose from about 5.3 without litter
    to 7.3 with fine-root litter (F₁,₅ = 18.89, P = 0.007).
  snapshot_sha256: b110cfb86cafb82f22c3c9fbd95bfcb8972e9c4a490124cea4c14b0e0363bbf8
  accessed_at: '2026-12-18T04:19:37.530066Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261216T051118Z-brooks-range-tundra-bulk-soil/review.yaml
  locator: Brooks Range litter trial, finding F1
  summary: The earlier review correctly separated litter treatments by horizon and
    identified the pooled field origins.
  snapshot_sha256: a452daaa49f88876fa6eec4b165ae3bdd6ed35f6736e7e1e4077b5e86bc70c97
  accessed_at: '2026-12-18T04:19:37.530066Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.1016/j.pedobi.2018.11.002
  locator: Phillips and Wurzburger (2019), Figure 1a, litter contrast within each
    horizon
  summary: Published Figure 1a for the same experiment confirms the four plotted means
    and the hourly axis.
  snapshot_sha256: 398e178ffc796c141794feaacc2ceb8981ede769e4bb9e961a445eea65a06461
  accessed_at: '2026-12-18T04:19:37.530066Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/north-slope-soil-and-litter-carbon-normalization/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/north-slope-soil-and-litter-carbon-normalization/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/north-slope-soil-and-litter-carbon-normalization/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon source, denominator and sampling interval in root-free Alaskan tundra
    soils
  outcome: supported
  summary: The authors estimated CO₂ production from three headspace concentrations
    over eight hours. They normalized each slope to the organic carbon in the soil
    plus carbon in any added litter. Soil-derived and litter-derived CO₂ were measured
    together. Phillips, chapter 2, Figure 2.1a and Results. After one month the plotted
    mean CO₂ production rate rose from about 13.5 without litter to 17.4 with leaf
    litter (F₁,₅ = 18.11, P = 0.007). Phillips, chapter 2, Figure 2.1a and Results.
    After one month the plotted mean CO₂ production rate rose from about 5.3 without
    litter to 7.3 with fine-root litter (F₁,₅ = 18.89, P = 0.007). The vertical axis
    of Figure 2.1a gives micromoles of CO₂ per gram of carbon per hour. Chapter 2
    Methods on p. 14 gives a daily rate. The plotted values retain the figure scale,
    so a conversion to an absolute daily rate is unresolved. Nine field sites formed
    three groups associated with alder, birch and willow. Within each group, cores
    from three sites were pooled separately by shrub cover and soil horizon. The three
    shrub species supplied replication in the model. The 288 microcosms provided 24
    treatment means after averaging technical replicates. Published Figure 1a for
    the same experiment confirms the four plotted means and the hourly axis.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: north-slope-soil-and-litter-carbon-normalization
  category: representation
  severity: minor
  status: open
  certainty: confirmed
  title: The measured respiration rates combine carbon from the soil and litter
  description: The graph description attributes CO₂ production to the soil, and both
    response nodes omit the total-carbon denominator. The primary study measured an
    incubation rate after one month. Its Methods and figure use different time units.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Identify combined soil and litter carbon as the denominator and source
    pool for the measured North Slope respiration rates, and record the printed time-unit
    discrepancy.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain all three graphs and every stable node and edge identifier.
  - Bind both responses to the combined organic carbon in the soil and any added litter.
  - Keep the two within-horizon effects and report the contradictory time units printed
    in the source.
  - Retain the thesis citation on each edge and identify the journal figure as a second
    report of the same experiment.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative study graph
limitations:
- The vertical axis of Figure 2.1a gives micromoles of CO₂ per gram of carbon per
  hour. Chapter 2 Methods on p. 14 gives a daily rate. The plotted values retain the
  figure scale, so a conversion to an absolute daily rate is unresolved.
- The gas assay did not apportion CO₂ between amended litter and pre-existing soil
  organic matter. The two horizons received different litter types.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T051118Z-brooks-range-tundra-bulk-soil
  relationship: Reexamines the source of evolved carbon, the rate denominator and
    the printed time unit in chapter 2 of the same thesis.
```
