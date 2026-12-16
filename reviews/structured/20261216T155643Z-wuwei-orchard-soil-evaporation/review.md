# Field soil evaporation under maize straw in a drip-irrigated apple orchard

- Review: 20261216T155643Z-wuwei-orchard-soil-evaporation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T15:54:59.005864Z
- Finished UTC: 2026-12-16T15:56:43.447037Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At Shiyanghe Experimental Station, Wuwei, Gansu, China, the researchers compared ground-cover treatments in a 0.4-hectare planting of 3-year-old Fuji apple trees during the 2021 growing season. All treatments had drip irrigation. Maize straw covered the ground on both sides of each tree row to a nominal depth of 10 cm. The comparison plots were hand-weeded and the soil was left uncovered. Each treatment occupied three plots with 41 or 42 trees per plot. The paper reports random placement of measuring devices and does not specify random treatment allocation. Across 87 observed daily intervals in 2021, mean soil evaporation was 1.3 ± 0.4 mm/day under maize straw and 1.7 ± 0.4 mm/day on the uncovered soil. The paper summarizes daily variability using standard deviations and reports P &lt; 0.05 for the straw and uncovered comparison. Evaporation summed over those observations was approximately 110 and 146 mm, respectively.

## Scope And Provenance

Assess one 2021 field comparison at Shiyanghe Experimental Station.

Selection: ENVO identifies the orchard as land planted with trees or shrubs for food production. This record has a BacDive Grove-Orchard occurrence of 26 strains and a PREGO orchard occurrence of 27 taxa. The December grounding decisions place the GOLD soil observations under ENVO:00005772. The Wuwei field experiment is independent of the native organism and taxon counts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000115 | data/habitats/terrestrial/orchard.yaml | generated | orchard |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00000115 | The native validation passed. |
| overlay | passed | True | ENVO:00000115 | The native validation passed. |
| strict | passed | True | ENVO:00000115 | The native validation passed. |

## Scientific And Domain Assessments

### Measured orchard-floor water loss after a ground-cover intervention

evidence: supported. Targets: ENVO:00000115.

Field microlysimeters measured evaporation from the orchard soil surface. Each treatment had 15 instruments, weighed at 08:00 to derive 24-hour water loss per unit surface area. The investigators retained the surface cover on instruments in mulched plots. Within-plot instrument counts and exact distances from trees and irrigation emitters were unspecified. Across 87 observed daily intervals in 2021, mean soil evaporation was 1.3 ± 0.4 mm/day under maize straw and 1.7 ± 0.4 mm/day on the uncovered soil. The paper summarizes daily variability using standard deviations and reports P &lt; 0.05 for the straw and uncovered comparison. Evaporation summed over those observations was approximately 110 and 146 mm, respectively. The 87 intervals are repeated measurements within one orchard. Rainfall and irrigation interrupted the weighing record. The totals apply to the observed intervals. The method measured soil-surface evaporation; tree transpiration, whole-orchard evapotranspiration and groundwater recharge were outside this comparison. The diurnal temperature and water-content observations, plastic film comparison and weather regressions were examined separately in the paper.

## Findings

### F1: The orchard record lacks a measured field response to ground-cover management

minor / open / confirmed; issue key: wuwei-orchard-soil-evaporation.

The earlier Zhang et al. graph describes a laboratory inhibitor experiment on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor evaporation under field management.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Wuwei field comparison of soil evaporation under maize straw and bare orchard rows.

- Retain the Hangzhou tea-orchard incubation, source-specific counts, hierarchy and prior events.
- Validate the three plots per treatment, 15 instruments per treatment, 87 observations and published means and totals.
- Check the exact regenerated orchard and the scope of every new field-study citation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard.yaml; ENVO orchard environment, BacDive and PREGO source material | supports | ENVO identifies the orchard as land planted with trees or shrubs for food production. This record has a BacDive Grove-Orchard occurrence of 26 strains and a PREGO orchard occurrence of 27 taxa. The December grounding decisions place the GOLD soil observations under ENVO:00005772. The Wuwei field experiment is independent of the native organism and taxon counts. |
| E2 | curation/causal_graphs/orchard.yaml; Existing Hangzhou graph | supports | The earlier Zhang et al. graph describes a laboratory inhibitor experiment on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor evaporation under field management. |
| E3 | reviews/structured/20261211T194410Z-orchard-environment-sampled-soil-dcd/review.yaml; Prior native review of the orchard environment | supports | The earlier Zhang et al. graph describes a laboratory inhibitor experiment on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor evaporation under field management. |
| E4 | DOI:10.15302/J-FASE-2024563; Sections 2.1, 2.3, 2.5, 3.2 and 4.1; Figures 4 and 5a | supports | At Shiyanghe Experimental Station, Wuwei, Gansu, China, the researchers compared ground-cover treatments in a 0.4-hectare planting of 3-year-old Fuji apple trees during the 2021 growing season. All treatments had drip irrigation. Maize straw covered the ground on both sides of each tree row to a nominal depth of 10 cm. The comparison plots were hand-weeded and the soil was left uncovered. Each treatment occupied three plots with 41 or 42 trees per plot. The paper reports random placement of measuring devices and does not specify random treatment allocation. Field microlysimeters measured evaporation from the orchard soil surface. Each treatment had 15 instruments, weighed at 08:00 to derive 24-hour water loss per unit surface area. The investigators retained the surface cover on instruments in mulched plots. Within-plot instrument counts and exact distances from trees and irrigation emitters were unspecified. Across 87 observed daily intervals in 2021, mean soil evaporation was 1.3 ± 0.4 mm/day under maize straw and 1.7 ± 0.4 mm/day on the uncovered soil. The paper summarizes daily variability using standard deviations and reports P &lt; 0.05 for the straw and uncovered comparison. Evaporation summed over those observations was approximately 110 and 146 mm, respectively. |

## Limits And Additional Notes

- ENVO identifies the orchard as land planted with trees or shrubs for food production. This record has a BacDive Grove-Orchard occurrence of 26 strains and a PREGO orchard occurrence of 27 taxa. The December grounding decisions place the GOLD soil observations under ENVO:00005772. The Wuwei field experiment is independent of the native organism and taxon counts.
- The 87 intervals are repeated measurements within one orchard. Rainfall and irrigation interrupted the weighing record. The totals apply to the observed intervals. The method measured soil-surface evaporation; tree transpiration, whole-orchard evapotranspiration and groundwater recharge were outside this comparison. The diurnal temperature and water-content observations, plastic film comparison and weather regressions were examined separately in the paper.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T155643Z-wuwei-orchard-soil-evaporation
kind: record
repository: CultureBotAI/HabitatMech
title: Field soil evaporation under maize straw in a drip-irrigated apple orchard
started_at: '2026-12-16T15:54:59.005864Z'
finished_at: '2026-12-16T15:56:43.447037Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: A separate reader checked the original Methods, Results and
    Figure 5a against the cultivar, irrigation, plot counts, daily measurement basis,
    number of observations, published treatment means and statistical comparison.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At Shiyanghe Experimental Station, Wuwei, Gansu, China, the researchers compared
  ground-cover treatments in a 0.4-hectare planting of 3-year-old Fuji apple trees
  during the 2021 growing season. All treatments had drip irrigation. Maize straw
  covered the ground on both sides of each tree row to a nominal depth of 10 cm. The
  comparison plots were hand-weeded and the soil was left uncovered. Each treatment
  occupied three plots with 41 or 42 trees per plot. The paper reports random placement
  of measuring devices and does not specify random treatment allocation. Across 87
  observed daily intervals in 2021, mean soil evaporation was 1.3 ± 0.4 mm/day under
  maize straw and 1.7 ± 0.4 mm/day on the uncovered soil. The paper summarizes daily
  variability using standard deviations and reports P < 0.05 for the straw and uncovered
  comparison. Evaporation summed over those observations was approximately 110 and
  146 mm, respectively.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard.yaml
    sha256: 4a9d0fad920cd0ddfee7901cb62c2129b79a706319e36bd337612ef487b7894f
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: reviews/structured/20261211T194410Z-orchard-environment-sampled-soil-dcd/review.yaml
    sha256: 72a1f3f12b6e63e057c31858ae478371df02ad477605fc92f28d62b029ec188b
    role: context
targets:
- target_id: ENVO:00000115
  label: orchard
  path: data/habitats/terrestrial/orchard.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard.yaml
    role: Authoritative study graph
scope:
  description: Assess one 2021 field comparison at Shiyanghe Experimental Station.
  selection: ENVO identifies the orchard as land planted with trees or shrubs for
    food production. This record has a BacDive Grove-Orchard occurrence of 26 strains
    and a PREGO orchard occurrence of 27 taxa. The December grounding decisions place
    the GOLD soil observations under ENVO:00005772. The Wuwei field experiment is
    independent of the native organism and taxon counts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000115
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard.yaml
  locator: ENVO orchard environment, BacDive and PREGO source material
  summary: ENVO identifies the orchard as land planted with trees or shrubs for food
    production. This record has a BacDive Grove-Orchard occurrence of 26 strains and
    a PREGO orchard occurrence of 27 taxa. The December grounding decisions place
    the GOLD soil observations under ENVO:00005772. The Wuwei field experiment is
    independent of the native organism and taxon counts.
  snapshot_sha256: 4a9d0fad920cd0ddfee7901cb62c2129b79a706319e36bd337612ef487b7894f
  accessed_at: '2026-12-16T15:56:43.447037Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/orchard.yaml
  locator: Existing Hangzhou graph
  summary: The earlier Zhang et al. graph describes a laboratory inhibitor experiment
    on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor
    evaporation under field management.
  snapshot_sha256: 93111f7fa8d733710439e3ed4c3e20740c6fa731967ca8fda082c9b00e63f690
  accessed_at: '2026-12-16T15:56:43.447037Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: reviews/structured/20261211T194410Z-orchard-environment-sampled-soil-dcd/review.yaml
  locator: Prior native review of the orchard environment
  summary: The earlier Zhang et al. graph describes a laboratory inhibitor experiment
    on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor
    evaporation under field management.
  snapshot_sha256: 72a1f3f12b6e63e057c31858ae478371df02ad477605fc92f28d62b029ec188b
  accessed_at: '2026-12-16T15:56:43.447037Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.15302/J-FASE-2024563
  locator: Sections 2.1, 2.3, 2.5, 3.2 and 4.1; Figures 4 and 5a
  summary: At Shiyanghe Experimental Station, Wuwei, Gansu, China, the researchers
    compared ground-cover treatments in a 0.4-hectare planting of 3-year-old Fuji
    apple trees during the 2021 growing season. All treatments had drip irrigation.
    Maize straw covered the ground on both sides of each tree row to a nominal depth
    of 10 cm. The comparison plots were hand-weeded and the soil was left uncovered.
    Each treatment occupied three plots with 41 or 42 trees per plot. The paper reports
    random placement of measuring devices and does not specify random treatment allocation.
    Field microlysimeters measured evaporation from the orchard soil surface. Each
    treatment had 15 instruments, weighed at 08:00 to derive 24-hour water loss per
    unit surface area. The investigators retained the surface cover on instruments
    in mulched plots. Within-plot instrument counts and exact distances from trees
    and irrigation emitters were unspecified. Across 87 observed daily intervals in
    2021, mean soil evaporation was 1.3 ± 0.4 mm/day under maize straw and 1.7 ± 0.4
    mm/day on the uncovered soil. The paper summarizes daily variability using standard
    deviations and reports P < 0.05 for the straw and uncovered comparison. Evaporation
    summed over those observations was approximately 110 and 146 mm, respectively.
  snapshot_sha256: a20260670e425e284c731f0b4b51c79a2795714e466fa9d339477d25c0f213db
  accessed_at: '2026-12-16T15:56:43.447037Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/orchard.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wuwei-orchard-soil-evaporation/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wuwei-orchard-soil-evaporation/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-w3-stein-forefield-c384/.temp/wuwei-orchard-soil-evaporation/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00000115
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Measured orchard-floor water loss after a ground-cover intervention
  outcome: supported
  summary: Field microlysimeters measured evaporation from the orchard soil surface.
    Each treatment had 15 instruments, weighed at 08:00 to derive 24-hour water loss
    per unit surface area. The investigators retained the surface cover on instruments
    in mulched plots. Within-plot instrument counts and exact distances from trees
    and irrigation emitters were unspecified. Across 87 observed daily intervals in
    2021, mean soil evaporation was 1.3 ± 0.4 mm/day under maize straw and 1.7 ± 0.4
    mm/day on the uncovered soil. The paper summarizes daily variability using standard
    deviations and reports P < 0.05 for the straw and uncovered comparison. Evaporation
    summed over those observations was approximately 110 and 146 mm, respectively.
    The 87 intervals are repeated measurements within one orchard. Rainfall and irrigation
    interrupted the weighing record. The totals apply to the observed intervals. The
    method measured soil-surface evaporation; tree transpiration, whole-orchard evapotranspiration
    and groundwater recharge were outside this comparison. The diurnal temperature
    and water-content observations, plastic film comparison and weather regressions
    were examined separately in the paper.
  target_ids:
  - ENVO:00000115
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: wuwei-orchard-soil-evaporation
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The orchard record lacks a measured field response to ground-cover management
  description: The earlier Zhang et al. graph describes a laboratory inhibitor experiment
    on soil removed from a tea orchard in Hangzhou. It does not measure orchard-floor
    evaporation under field management.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - ENVO:00000115
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Wuwei field comparison of soil evaporation under maize straw
    and bare orchard rows.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the Hangzhou tea-orchard incubation, source-specific counts, hierarchy
    and prior events.
  - Validate the three plots per treatment, 15 instruments per treatment, 87 observations
    and published means and totals.
  - Check the exact regenerated orchard and the scope of every new field-study citation.
  target_ids:
  - ENVO:00000115
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard.yaml
    role: Authoritative study graph
limitations:
- ENVO identifies the orchard as land planted with trees or shrubs for food production.
  This record has a BacDive Grove-Orchard occurrence of 26 strains and a PREGO orchard
  occurrence of 27 taxa. The December grounding decisions place the GOLD soil observations
  under ENVO:00005772. The Wuwei field experiment is independent of the native organism
  and taxon counts.
- The 87 intervals are repeated measurements within one orchard. Rainfall and irrigation
  interrupted the weighing record. The totals apply to the observed intervals. The
  method measured soil-surface evaporation; tree transpiration, whole-orchard evapotranspiration
  and groundwater recharge were outside this comparison. The diurnal temperature and
  water-content observations, plastic film comparison and weather regressions were
  examined separately in the paper.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261211T194410Z-orchard-environment-sampled-soil-dcd
  relationship: The December assessment established the scope of the Hangzhou sampled-soil
    incubation on the orchard environment.
```
