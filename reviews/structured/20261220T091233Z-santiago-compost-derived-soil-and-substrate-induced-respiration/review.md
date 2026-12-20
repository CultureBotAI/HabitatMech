# Substrate-induced respiration in compost-derived soil with contrasting mineral formulations in Santiago

- Review: 20261220T091233Z-santiago-compost-derived-soil-and-substrate-induced-respiration
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-20T09:02:28.349269Z
- Finished UTC: 2026-12-20T09:12:33.280555Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Soils in the four mineral mixtures differed in substrate-induced CO₂-C release. The across-date mean ranged from 27.49 to 55.36 μg CO₂-C per gram of soil per hour. In the same containers the all-mixture mean increased from 27.42 initially to 50.08 at 18 months. The repeated-measures test found no detectable mixture-by-time interaction.

## Scope And Provenance

Maass et al. compared four mineral mixtures in planted soils constructed with the same 30% green-waste compost input by volume. The six-hour assay measured the respiratory response of soils collected repeatedly from the growing horizon.

Selection: At a Santiago brownfield, 24 containers received four constructed growing soils with 30% green-waste compost by volume. The control combined sand and gravel. The other formulations contained crushed concrete with sand, with sand and excavated subsoil, or with excavated subsoil. Within each of two irrigation rows each mixture was randomly assigned to three containers. The authors planted lavender in all containers.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0bff5952c705456b9eea885bf4bd38f795076224.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005747 | data/habitats/terrestrial/compost_soil.yaml | generated | compost soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005747 | The native validation passed. |
| overlay | passed | True | ENVO:00005747 | The native validation passed. |
| strict | passed | True | ENVO:00005747 | The native validation passed. |

## Scientific And Domain Assessments

### How did the soil community respiration potential vary among randomized mineral formulations and over repeated collections?

evidence: supported. Targets: ENVO:00005747.

Soils in the four mineral mixtures differed in substrate-induced CO₂-C release. The across-date mean ranged from 27.49 to 55.36 μg CO₂-C per gram of soil per hour. In the same containers the all-mixture mean increased from 27.42 initially to 50.08 at 18 months. The repeated-measures test found no detectable mixture-by-time interaction.

## Findings

### F1: The five existing studies lack the Santiago mineral-formulation experiment on substrate-induced respiration.

minor / open / confirmed; issue key: santiago-compost-derived-soil-and-substrate-induced-respiration.

The compost-derived material and the measured community response are explicit. The four recipes support a compound formulation comparison in the planted soil. The repeated collections support a separate time comparison.

## Recommended Actions And Acceptance Checks

### ACT1

Add the tested compound formulations and the separate hourly respiration comparisons across formulations and dates.

- Confirm the constructed soil and material ratios from the original Table 1 and sampling Methods.
- Match Fig. 3B and the separately reported mixture and date means against Table 4, retaining the soil mass and hourly denominator.
- Check preservation of the five older graphs, all owner fields, historical events and every other generated habitat.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/compost_soil.yaml; Habitat definition, source assertions and five previously curated studies | supports | Maass et al. compared four mineral mixtures in planted soils constructed with the same 30% green-waste compost input by volume. The six-hour assay measured the respiratory response of soils collected repeatedly from the growing horizon. |
| E2 | https://doi.org/10.1111/sum.70300; Methods 2.1–2.2 and Table 1, mixture compositions and arrangement of the 24 planted containers | supports | At a Santiago brownfield, 24 containers received four constructed growing soils with 30% green-waste compost by volume. The control combined sand and gravel. The other formulations contained crushed concrete with sand, with sand and excavated subsoil, or with excavated subsoil. Within each of two irrigation rows each mixture was randomly assigned to three containers. The authors planted lavender in all containers. |
| E3 | https://doi.org/10.1111/sum.70300; Methods 2.3.2; Results 3.2.1, mixture mean and SD; Figure 3B, hourly rate; Table 4, SIR treatment row | supports | Results 3.2.1 and Figure 3B give substrate-induced respiration averaged across sampling dates and irrigation regimes. Mean ± SD was 31.39 ± 6.64 for control C, 27.49 ± 7.92 for sand–concrete A, 38.81 ± 12.09 for intermediate TAE and 55.36 ± 21.42 for excavated-subsoil–concrete TE, in μg CO₂-C per gram of soil per hour. Table 4 reports a mixture effect (F₃,₁₆ = 62.67, P &lt; 0.001). This compares complete formulations using the community response to the ten separately assayed carbon substrates over six hours. |
| E4 | https://doi.org/10.1111/sum.70300; Methods 2.1–2.4, four collections, five-point composites and technical assay replication | supports | The team collected 0–30 cm composite soil samples at 0, 6, 12 and 18 months. Five locations in one quadrant contributed to each container sample. Three analytical wells per sample assessed each substrate response. The experimental units were the 24 containers, with four visits to each. |
| E5 | https://doi.org/10.1111/sum.70300; Results 3.2.1, t0 and t3 means and SD; Figure 3B; Table 4, SIR time, mixture × time and irrigation rows | supports | Across mixtures and irrigation groups, the reported rate was 27.42 ± 8.25 initially and 50.08 ± 22.43 μg CO₂-C per gram of soil per hour at month 18 (means ± SD). The intermediate date means ranged from 37.21 to 38.36. Table 4 found a time effect (P &lt; 0.001), with no detected mixture-by-time interaction (P = 0.109) or irrigation main effect (P = 0.589). The irrigation levels each occupied one row. Time included both seasonal change and establishment of the planted soils. |

## Limits And Additional Notes

- All soils contained the same compost input. The randomized factors were composite mineral formulations within each row, so an isolated mineral-specific or compost-dose effect is not resolved.
- The irrigation treatments occupied one row apiece. Container and date replication do not independently replicate irrigation rows or cities.
- Hourly CO₂-C release during the substrate panel is an assay potential. Its time averages do not measure cumulative field carbon loss, microbial biomass, carbon use efficiency or the contribution of an individual taxon.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T091233Z-santiago-compost-derived-soil-and-substrate-induced-respiration
kind: record
repository: CultureBotAI/HabitatMech
title: Substrate-induced respiration in compost-derived soil with contrasting mineral
  formulations in Santiago
started_at: '2026-12-20T09:02:28.349269Z'
finished_at: '2026-12-20T09:12:33.280555Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Checked the publisher Methods, original Figure 3B, Table 1,
    Table 4 and printed Results against the independent source assessment. Kept the
    technical wells, four dates, 24 containers and two spatial irrigation rows distinct.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Soils in the four mineral mixtures differed in substrate-induced CO₂-C release.
  The across-date mean ranged from 27.49 to 55.36 μg CO₂-C per gram of soil per hour.
  In the same containers the all-mixture mean increased from 27.42 initially to 50.08
  at 18 months. The repeated-measures test found no detectable mixture-by-time interaction.
source:
  git_revision: 0bff5952c705456b9eea885bf4bd38f795076224
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/compost_soil.yaml
    sha256: 37bcf8776be94c6b5478eb88c3de059af6c185f9272179701653f2caa3ae54f9
    role: target
  - path: reviews/structured/20261219T175734Z-queens-constructed-compost-soil-planting-and-microbial-biomass/review.yaml
    sha256: 70c543e4219ebf8334e8befbc91fc6951d848419179b6ac13533c3bf39914508
    role: context
targets:
- target_id: ENVO:00005747
  label: compost soil
  path: data/habitats/terrestrial/compost_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
scope:
  description: Maass et al. compared four mineral mixtures in planted soils constructed
    with the same 30% green-waste compost input by volume. The six-hour assay measured
    the respiratory response of soils collected repeatedly from the growing horizon.
  selection: At a Santiago brownfield, 24 containers received four constructed growing
    soils with 30% green-waste compost by volume. The control combined sand and gravel.
    The other formulations contained crushed concrete with sand, with sand and excavated
    subsoil, or with excavated subsoil. Within each of two irrigation rows each mixture
    was randomly assigned to three containers. The authors planted lavender in all
    containers.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005747
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/compost_soil.yaml
  locator: Habitat definition, source assertions and five previously curated studies
  summary: Maass et al. compared four mineral mixtures in planted soils constructed
    with the same 30% green-waste compost input by volume. The six-hour assay measured
    the respiratory response of soils collected repeatedly from the growing horizon.
  snapshot_sha256: 37bcf8776be94c6b5478eb88c3de059af6c185f9272179701653f2caa3ae54f9
  accessed_at: '2026-12-20T09:12:33.280555Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70300
  locator: Methods 2.1–2.2 and Table 1, mixture compositions and arrangement of the
    24 planted containers
  summary: At a Santiago brownfield, 24 containers received four constructed growing
    soils with 30% green-waste compost by volume. The control combined sand and gravel.
    The other formulations contained crushed concrete with sand, with sand and excavated
    subsoil, or with excavated subsoil. Within each of two irrigation rows each mixture
    was randomly assigned to three containers. The authors planted lavender in all
    containers.
  snapshot_sha256: da500a81ba37a56b238af98d7b60a97e335b303d2fd1ab24894e89895c450408
  accessed_at: '2026-12-20T09:12:33.280555Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70300
  locator: Methods 2.3.2; Results 3.2.1, mixture mean and SD; Figure 3B, hourly rate;
    Table 4, SIR treatment row
  summary: Results 3.2.1 and Figure 3B give substrate-induced respiration averaged
    across sampling dates and irrigation regimes. Mean ± SD was 31.39 ± 6.64 for control
    C, 27.49 ± 7.92 for sand–concrete A, 38.81 ± 12.09 for intermediate TAE and 55.36
    ± 21.42 for excavated-subsoil–concrete TE, in μg CO₂-C per gram of soil per hour.
    Table 4 reports a mixture effect (F₃,₁₆ = 62.67, P < 0.001). This compares complete
    formulations using the community response to the ten separately assayed carbon
    substrates over six hours.
  snapshot_sha256: 2194a18092cd716648f84313e6fc17e418d4d077e2850883a0b599edd1a56635
  accessed_at: '2026-12-20T09:12:33.280555Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70300
  locator: Methods 2.1–2.4, four collections, five-point composites and technical
    assay replication
  summary: The team collected 0–30 cm composite soil samples at 0, 6, 12 and 18 months.
    Five locations in one quadrant contributed to each container sample. Three analytical
    wells per sample assessed each substrate response. The experimental units were
    the 24 containers, with four visits to each.
  snapshot_sha256: 5a4ea8d2a50161f2453197fc9915d047eb31a0099892aa9cf5cc2dd2999e4a87
  accessed_at: '2026-12-20T09:12:33.280555Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/sum.70300
  locator: Results 3.2.1, t0 and t3 means and SD; Figure 3B; Table 4, SIR time, mixture
    × time and irrigation rows
  summary: Across mixtures and irrigation groups, the reported rate was 27.42 ± 8.25
    initially and 50.08 ± 22.43 μg CO₂-C per gram of soil per hour at month 18 (means
    ± SD). The intermediate date means ranged from 37.21 to 38.36. Table 4 found a
    time effect (P < 0.001), with no detected mixture-by-time interaction (P = 0.109)
    or irrigation main effect (P = 0.589). The irrigation levels each occupied one
    row. Time included both seasonal change and establishment of the planted soils.
  snapshot_sha256: 2194a18092cd716648f84313e6fc17e418d4d077e2850883a0b599edd1a56635
  accessed_at: '2026-12-20T09:12:33.280555Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/compost_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/santiago-compost-derived-soil-and-substrate-induced-respiration/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/santiago-compost-derived-soil-and-substrate-induced-respiration/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/santiago-compost-derived-soil-and-substrate-induced-respiration/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005747
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: How did the soil community respiration potential vary among randomized mineral
    formulations and over repeated collections?
  outcome: supported
  summary: Soils in the four mineral mixtures differed in substrate-induced CO₂-C
    release. The across-date mean ranged from 27.49 to 55.36 μg CO₂-C per gram of
    soil per hour. In the same containers the all-mixture mean increased from 27.42
    initially to 50.08 at 18 months. The repeated-measures test found no detectable
    mixture-by-time interaction.
  target_ids:
  - ENVO:00005747
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: santiago-compost-derived-soil-and-substrate-induced-respiration
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The five existing studies lack the Santiago mineral-formulation experiment
    on substrate-induced respiration.
  description: The compost-derived material and the measured community response are
    explicit. The four recipes support a compound formulation comparison in the planted
    soil. The repeated collections support a separate time comparison.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the tested compound formulations and the separate hourly respiration
    comparisons across formulations and dates.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm the constructed soil and material ratios from the original Table 1 and
    sampling Methods.
  - Match Fig. 3B and the separately reported mixture and date means against Table
    4, retaining the soil mass and hourly denominator.
  - Check preservation of the five older graphs, all owner fields, historical events
    and every other generated habitat.
  target_ids:
  - ENVO:00005747
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/compost_soil.yaml
    role: Authoritative study graph
limitations:
- All soils contained the same compost input. The randomized factors were composite
  mineral formulations within each row, so an isolated mineral-specific or compost-dose
  effect is not resolved.
- The irrigation treatments occupied one row apiece. Container and date replication
  do not independently replicate irrigation rows or cities.
- Hourly CO₂-C release during the substrate panel is an assay potential. Its time
  averages do not measure cumulative field carbon loss, microbial biomass, carbon
  use efficiency or the contribution of an individual taxon.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T175734Z-queens-constructed-compost-soil-planting-and-microbial-biomass
  relationship: follows_up
```
