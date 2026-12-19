# Watering schedule and carbon dioxide exchange in lichen-covered soil cores from El Espartal

- Review: 20261219T081552Z-el-espartal-biocrust-watering-and-carbon-exchange
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T08:14:41.222173Z
- Finished UTC: 2026-12-19T08:15:52.852324Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

With equal cumulative water, the cores receiving a larger pulse every third day had lower mean net carbon dioxide uptake and dark respiration than the daily-watered cores. The authors detected no flux difference on days when both groups were watered.

## Scope And Provenance

Early spring CO₂ exchange of crust-covered soil cores from El Espartal during a 12-day watering experiment.

Selection: The two GOLD paths identify biological soil crust. The El Espartal cores provide an independent study of that habitat.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000910 | data/habitats/terrestrial/soil_biocrust.yaml | generated | soil biocrust |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:01000910 | The native validation passed. |
| overlay | passed | True | ENVO:01000910 | The native validation passed. |
| strict | passed | True | ENVO:01000910 | The native validation passed. |

## Scientific And Domain Assessments

### El Espartal soil biocrust gas exchange

evidence: supported. Targets: ENVO:01000910.

With equal cumulative water, the cores receiving a larger pulse every third day had lower mean net carbon dioxide uptake and dark respiration than the daily-watered cores. The authors detected no flux difference on days when both groups were watered. The archived gas exchange observations were checked against the Figure 3 net uptake means.

## Findings

### F1: Soil biocrust has a controlled whole-core comparison of two watering schedules

minor / open / confirmed; issue key: el-espartal-biocrust-watering-and-carbon-exchange.

With equal cumulative water, the cores receiving a larger pulse every third day had lower mean net carbon dioxide uptake and dark respiration than the daily-watered cores. The authors detected no flux difference on days when both groups were watered. The archived gas exchange observations were checked against the Figure 3 net uptake means.

## Recommended Actions And Acceptance Checks

### ACT1

Add the early-spring watering treatment, its whole-core flux response and the shared-watering-day comparison.

- Reproduce the two mean net exchange rates from archived observations.
- Check the whole-core denominator, the light/dark calculation and the shared-watering-day nulls.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/soil_biocrust.yaml; Native identity and source attestation | supports | The two GOLD paths identify biological soil crust. The El Espartal cores provide an independent study of that habitat. |
| E2 | https://doi.org/10.7717/peerj.5904; Methods, Sample collection and experimental design. | supports | The 12 soil cores came from El Espartal near Madrid. Diploschistes diacapsis covered 80–100% of their surfaces. The crust and underlying soil remained together. |
| E3 | https://doi.org/10.7717/peerj.5904; Methods, Sample collection and experimental design and Measurements. | supports | At Móstoles, both schedules supplied 60 mm over 12 days in early spring. Each schedule had six cores. Five provided gas exchange measurements and one provided soil temperature. |
| E4 | https://doi.org/10.7717/peerj.5904; Results, Watering effects on CO₂ fluxes and Figure 3. | supports | Mean daytime net uptake was 0.35 versus 0.56 µmol CO₂ m⁻² s⁻¹ under the less and more frequent schedules, respectively. Both means reproduce from the 170 light measurements per schedule on five cores. |
| E5 | https://doi.org/10.7717/peerj.5904; Methods, Measurements and Results, Figure 3B. | supports | Across the measurement period, the authors report 13 ± 7% lower dark respiration under the less frequent schedule. The opaque chamber covered the entire soil core. |
| E6 | https://doi.org/10.7717/peerj.5904; Methods, paired light and dark measurements and Results, Figure 3B. | supports | The reported gross photosynthetic rate was 24 ± 8% lower under the less frequent schedule. The authors calculated it from paired light and dark measurements on each core. |
| E7 | https://doi.org/10.7717/peerj.5904; Results, Figure 4A–C and Table 1, day zero. | supports | On days when both groups received water, the study detected no between-group difference in net uptake (P = 0.391), dark respiration (P = 0.635) or estimated gross photosynthesis (P = 0.909). |
| E8 | https://doi.org/10.6084/m9.figshare.6169361.v1; fluxdata.txt, paired light and dark observations from the ten gas-exchange cores. | supports | Raw treatment and sample identifiers distinguish repeated readings from independent cores. The light observations reproduce the mean net uptake for each watering schedule. |

## Limits And Additional Notes

- Pulse size and interval changed together. The comparison estimates the effect of the schedule as a whole.
- The measurements include the underlying soil. Repeated chamber readings came from five cores per treatment, during daytime in early spring. The reported rates do not establish an annual carbon balance or isolate a single species.
- The paper reports a standard error of 0.06 for the daily-watered mean. A direct standard error across the 170 archived light readings is 0.0549. The graph reports the reproducible means. Repeated readings do not supply 170 independent replicates.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T081552Z-el-espartal-biocrust-watering-and-carbon-exchange
kind: record
repository: CultureBotAI/HabitatMech
title: Watering schedule and carbon dioxide exchange in lichen-covered soil cores
  from El Espartal
started_at: '2026-12-19T08:14:41.222173Z'
finished_at: '2026-12-19T08:15:52.852324Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked Figure 3, Figure 4, the material sampled and the repeated
    observations in Baldauf’s archived measurements (DOI 10.6084/m9.figshare.6169361.v1).
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: With equal cumulative water, the cores receiving a larger pulse every third
  day had lower mean net carbon dioxide uptake and dark respiration than the daily-watered
  cores. The authors detected no flux difference on days when both groups were watered.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: working_tree
  inputs:
  - path: curation/causal_graphs/soil_biocrust.yaml
    sha256: 535e132d4f99a02237cb632d48bd1c2721ae2d4e4a24840c3852da0a35e577a5
    role: context
  - path: data/habitats/terrestrial/soil_biocrust.yaml
    sha256: 435fa2c3913d289fca697e7c26308a05711e24a57d8e54c501b4d8a89fb47282
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261218T154501Z-mallee-cliffs-and-tapio-soil-biocrust-wind-erosion/review.yaml
    sha256: 30cad24ffd4fd4aa689241541d4713c78622fe3c92d918d380212d07baefee26
    role: context
targets:
- target_id: ENVO:01000910
  label: soil biocrust
  path: data/habitats/terrestrial/soil_biocrust.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
scope:
  description: Early spring CO₂ exchange of crust-covered soil cores from El Espartal
    during a 12-day watering experiment.
  selection: The two GOLD paths identify biological soil crust. The El Espartal cores
    provide an independent study of that habitat.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000910
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/soil_biocrust.yaml
  locator: Native identity and source attestation
  summary: The two GOLD paths identify biological soil crust. The El Espartal cores
    provide an independent study of that habitat.
  snapshot_sha256: 435fa2c3913d289fca697e7c26308a05711e24a57d8e54c501b4d8a89fb47282
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Methods, Sample collection and experimental design.
  summary: The 12 soil cores came from El Espartal near Madrid. Diploschistes diacapsis
    covered 80–100% of their surfaces. The crust and underlying soil remained together.
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Methods, Sample collection and experimental design and Measurements.
  summary: At Móstoles, both schedules supplied 60 mm over 12 days in early spring.
    Each schedule had six cores. Five provided gas exchange measurements and one provided
    soil temperature.
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Results, Watering effects on CO₂ fluxes and Figure 3.
  summary: Mean daytime net uptake was 0.35 versus 0.56 µmol CO₂ m⁻² s⁻¹ under the
    less and more frequent schedules, respectively. Both means reproduce from the
    170 light measurements per schedule on five cores.
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Methods, Measurements and Results, Figure 3B.
  summary: Across the measurement period, the authors report 13 ± 7% lower dark respiration
    under the less frequent schedule. The opaque chamber covered the entire soil core.
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Methods, paired light and dark measurements and Results, Figure 3B.
  summary: The reported gross photosynthetic rate was 24 ± 8% lower under the less
    frequent schedule. The authors calculated it from paired light and dark measurements
    on each core.
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.7717/peerj.5904
  locator: Results, Figure 4A–C and Table 1, day zero.
  summary: On days when both groups received water, the study detected no between-group
    difference in net uptake (P = 0.391), dark respiration (P = 0.635) or estimated
    gross photosynthesis (P = 0.909).
  snapshot_sha256: 338c4ea1a36826af226cc7778e46d8d3ebbeaf19f6cd255e171ecd9e3193db36
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.6084/m9.figshare.6169361.v1
  locator: fluxdata.txt, paired light and dark observations from the ten gas-exchange
    cores.
  summary: Raw treatment and sample identifiers distinguish repeated readings from
    independent cores. The light observations reproduce the mean net uptake for each
    watering schedule.
  snapshot_sha256: c3d7173975a4ba9ca2b4792f6add3e6c7605608790354271182b66dae769cd0a
  accessed_at: '2026-12-19T08:15:52.852324Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/soil_biocrust.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/el-espartal-biocrust-watering-and-carbon-exchange/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/el-espartal-biocrust-watering-and-carbon-exchange/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-aranjuez-rain-frequency/.temp/el-espartal-biocrust-watering-and-carbon-exchange/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:01000910
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: El Espartal soil biocrust gas exchange
  outcome: supported
  summary: With equal cumulative water, the cores receiving a larger pulse every third
    day had lower mean net carbon dioxide uptake and dark respiration than the daily-watered
    cores. The authors detected no flux difference on days when both groups were watered.
    The archived gas exchange observations were checked against the Figure 3 net uptake
    means.
  target_ids:
  - ENVO:01000910
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
findings:
- finding_id: F1
  issue_key: el-espartal-biocrust-watering-and-carbon-exchange
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Soil biocrust has a controlled whole-core comparison of two watering schedules
  description: With equal cumulative water, the cores receiving a larger pulse every
    third day had lower mean net carbon dioxide uptake and dark respiration than the
    daily-watered cores. The authors detected no flux difference on days when both
    groups were watered. The archived gas exchange observations were checked against
    the Figure 3 net uptake means.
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
  - E8
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the early-spring watering treatment, its whole-core flux response
    and the shared-watering-day comparison.
  finding_ids:
  - F1
  acceptance_checks:
  - Reproduce the two mean net exchange rates from archived observations.
  - Check the whole-core denominator, the light/dark calculation and the shared-watering-day
    nulls.
  target_ids:
  - ENVO:01000910
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_biocrust.yaml
    role: Authoritative study graph
limitations:
- Pulse size and interval changed together. The comparison estimates the effect of
  the schedule as a whole.
- The measurements include the underlying soil. Repeated chamber readings came from
  five cores per treatment, during daytime in early spring. The reported rates do
  not establish an annual carbon balance or isolate a single species.
- The paper reports a standard error of 0.06 for the daily-watered mean. A direct
  standard error across the 170 archived light readings is 0.0549. The graph reports
  the reproducible means. Repeated readings do not supply 170 independent replicates.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T154501Z-mallee-cliffs-and-tapio-soil-biocrust-wind-erosion
  relationship: The previous review describes wind erosion of Australian biocrusts.
```
