# Straw mulch delayed runoff and reduced sediment loss in two Valencian orchards

- Review: 20261218T064508Z-valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:42:52.772979Z
- Finished UTC: 2026-12-18T06:45:08.261748Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Straw delayed ponding and runoff initiation and reduced runoff sediment concentrations in both orchard experiments. In persimmon plots the investigators also measured a lower event sediment yield.

## Scope And Provenance

Paired mulched and bare surface soil plots in clementine and persimmon orchards, with separate event sizes and timings.

Selection: Both primary studies sampled soil between orchard trees in Canals, Spain. The native owner identifies orchard soil.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7300095532f100907aa202be37757bc672b1b6f9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005772 | data/habitats/terrestrial/orchard_soil.yaml | generated | orchard soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | ENVO:00005772 | The native validation passed. |
| overlay | passed | True | ENVO:00005772 | The native validation passed. |
| strict | passed | True | ENVO:00005772 | The native validation passed. |

## Scientific And Domain Assessments

### Straw cover, runoff and sediment export from orchard soil

evidence: supported. Targets: ENVO:00005772.

In Canals, Valencia, Keesstra and colleagues compared 20 neighboring pairs of bare and straw-covered soil plots in a clementine orchard. Mean straw cover in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour over circular 0.28 m² plots. In the clementine plots, Table 2 gives mean ponding times of 32 and 51.7 seconds for bare and mulched soil, respectively. Runoff began at 59 and 127.5 seconds and reached the outlet at 98.1 and 194 seconds. The abstract gives slightly different runoff-onset values. These means come from the table. Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil and 3.6 g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L and straw plot values from 2.3 to 4.8 g/L. In a 15-year-old persimmon orchard in Canals, Cerdà and colleagues ran 40 one-hour simulations in July 2014. Twenty adjacent pairs of 2 m² plots received 78 mm/h. Barley straw was added to one plot per pair three days beforehand at 75 g/m². Mean cover was 61.6% on mulched plots and 2.5% on bare plots. Table 1 gives persimmon mean ponding time as 64.0 seconds on bare soil and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds and reached the outlet at 418.6 and 1,221.6 seconds, respectively. In the persimmon experiment the proportion of applied water recovered as runoff averaged about 60% on bare soil and 29% with straw. Runoff contained about 10.9 and 1.0 g/L of sediment, respectively. The persimmon authors report roughly 1,014 g of dry sediment per bare plot and 47 g per straw-covered plot over the one-hour event. Each plot covered 2 m². This is exported sediment collected at a plot outlet.

## Findings

### F1: The record lacks measured rainfall responses to straw cover in clementine and persimmon orchards

minor / open / confirmed; issue key: valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss.

In Canals, Valencia, Keesstra and colleagues compared 20 neighboring pairs of bare and straw-covered soil plots in a clementine orchard. Mean straw cover in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour over circular 0.28 m² plots. In the clementine plots, Table 2 gives mean ponding times of 32 and 51.7 seconds for bare and mulched soil, respectively. Runoff began at 59 and 127.5 seconds and reached the outlet at 98.1 and 194 seconds. The abstract gives slightly different runoff-onset values. These means come from the table. Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil and 3.6 g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L and straw plot values from 2.3 to 4.8 g/L. In a 15-year-old persimmon orchard in Canals, Cerdà and colleagues ran 40 one-hour simulations in July 2014. Twenty adjacent pairs of 2 m² plots received 78 mm/h. Barley straw was added to one plot per pair three days beforehand at 75 g/m². Mean cover was 61.6% on mulched plots and 2.5% on bare plots. Table 1 gives persimmon mean ponding time as 64.0 seconds on bare soil and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds and reached the outlet at 418.6 and 1,221.6 seconds, respectively. In the persimmon experiment the proportion of applied water recovered as runoff averaged about 60% on bare soil and 29% with straw. Runoff contained about 10.9 and 1.0 g/L of sediment, respectively. The persimmon authors report roughly 1,014 g of dry sediment per bare plot and 47 g per straw-covered plot over the one-hour event. Each plot covered 2 m². This is exported sediment collected at a plot outlet.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two paired field experiments with the orchard, event and plot denominators on their respective comparisons.

- Read both original tables and compare the abstract to the clementine timing data.
- Verify the rainfall depth, area, volume and corresponding erosion units separately at each site.
- Keep sediment concentration distinct from dry mass exported per plot.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/orchard_soil.yaml; Native identity and source attestation | supports | Both primary studies sampled soil between orchard trees in Canals, Spain. The native owner identifies orchard soil. |
| E2 | https://doi.org/10.1016/j.catena.2018.11.007; Clementine Methods §§2–3 and Table 1 | supports | In Canals, Valencia, Keesstra and colleagues compared 20 neighboring pairs of bare and straw-covered soil plots in a clementine orchard. Mean straw cover in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour over circular 0.28 m² plots. |
| E3 | https://doi.org/10.1016/j.catena.2018.11.007; Clementine Table 2, mean Tp, Tr and Tro; Results §4.2.1 | supports | In the clementine plots, Table 2 gives mean ponding times of 32 and 51.7 seconds for bare and mulched soil, respectively. Runoff began at 59 and 127.5 seconds and reached the outlet at 98.1 and 194 seconds. The abstract gives slightly different runoff-onset values. These means come from the table. |
| E4 | https://doi.org/10.1016/j.catena.2018.11.007; Clementine Results §4.2.3, concentrations and ranges | supports | Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil and 3.6 g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L and straw plot values from 2.3 to 4.8 g/L. |
| E5 | https://doi.org/10.1071/SR15092; Persimmon Methods, site and rainfall simulation; Table 1 | supports | In a 15-year-old persimmon orchard in Canals, Cerdà and colleagues ran 40 one-hour simulations in July 2014. Twenty adjacent pairs of 2 m² plots received 78 mm/h. Barley straw was added to one plot per pair three days beforehand at 75 g/m². Mean cover was 61.6% on mulched plots and 2.5% on bare plots. |
| E6 | https://doi.org/10.1071/SR15092; Persimmon Table 1, final average row | supports | Table 1 gives persimmon mean ponding time as 64.0 seconds on bare soil and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds and reached the outlet at 418.6 and 1,221.6 seconds, respectively. |
| E7 | https://doi.org/10.1071/SR15092; Persimmon Results, runoff coefficient and concentration; Tables 2–3 | supports | In the persimmon experiment the proportion of applied water recovered as runoff averaged about 60% on bare soil and 29% with straw. Runoff contained about 10.9 and 1.0 g/L of sediment, respectively. |
| E8 | https://doi.org/10.1071/SR15092; Persimmon abstract, sediment yield results and statistical summary | supports | The persimmon authors report roughly 1,014 g of dry sediment per bare plot and 47 g per straw-covered plot over the one-hour event. Each plot covered 2 m². This is exported sediment collected at a plot outlet. |

## Limits And Additional Notes

- The clementine manuscript describes 38.8 mm on a 0.28 m² plot, equivalent to about 10.9 L, but reports 40 L per plot in its runoff calculation. Absolute runoff volume, absolute sediment yield and area-normalized erosion rates from that experiment are omitted.
- The persimmon treatment used larger plots, heavier rainfall and more straw cover. Each comparison is within one orchard and event.
- The reported delays and sediment reductions do not resolve the relative contributions of raindrop interception, infiltration and flow resistance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T064508Z-valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss
kind: record
repository: CultureBotAI/HabitatMech
title: Straw mulch delayed runoff and reduced sediment loss in two Valencian orchards
started_at: '2026-12-18T06:42:52.772979Z'
finished_at: '2026-12-18T06:45:08.261748Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the two author manuscripts, compared timing and sediment
    values within each orchard, and independently checked the rainfall-depth to volume
    conversion.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Straw delayed ponding and runoff initiation and reduced runoff sediment concentrations
  in both orchard experiments. In persimmon plots the investigators also measured
  a lower event sediment yield.
source:
  git_revision: 7300095532f100907aa202be37757bc672b1b6f9
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/orchard_soil.yaml
    sha256: 2ec0c4d48e040206826d63ed75f9b7fe5e5e4a28880d6b7990ec13776718b6a4
    role: target
  - path: reviews/structured/20261218T042326Z-dugi-otok-karst-orchard-soil-and-olive-oil-yield/review.yaml
    sha256: eb9d51401ffdf74679f612f13b538ff54e74ae5f0bbc14a925157a6b4453613a
    role: context
targets:
- target_id: ENVO:00005772
  label: orchard soil
  path: data/habitats/terrestrial/orchard_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
scope:
  description: Paired mulched and bare surface soil plots in clementine and persimmon
    orchards, with separate event sizes and timings.
  selection: Both primary studies sampled soil between orchard trees in Canals, Spain.
    The native owner identifies orchard soil.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005772
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/orchard_soil.yaml
  locator: Native identity and source attestation
  summary: Both primary studies sampled soil between orchard trees in Canals, Spain.
    The native owner identifies orchard soil.
  snapshot_sha256: 2ec0c4d48e040206826d63ed75f9b7fe5e5e4a28880d6b7990ec13776718b6a4
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2018.11.007
  locator: Clementine Methods §§2–3 and Table 1
  summary: In Canals, Valencia, Keesstra and colleagues compared 20 neighboring pairs
    of bare and straw-covered soil plots in a clementine orchard. Mean straw cover
    in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour over
    circular 0.28 m² plots.
  snapshot_sha256: 677b225b32ab1ac2e0660c5d784c34c3347fde6e1aefde69199066188f6e3f40
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2018.11.007
  locator: Clementine Table 2, mean Tp, Tr and Tro; Results §4.2.1
  summary: In the clementine plots, Table 2 gives mean ponding times of 32 and 51.7
    seconds for bare and mulched soil, respectively. Runoff began at 59 and 127.5
    seconds and reached the outlet at 98.1 and 194 seconds. The abstract gives slightly
    different runoff-onset values. These means come from the table.
  snapshot_sha256: 677b225b32ab1ac2e0660c5d784c34c3347fde6e1aefde69199066188f6e3f40
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/j.catena.2018.11.007
  locator: Clementine Results §4.2.3, concentrations and ranges
  summary: Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil
    and 3.6 g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L
    and straw plot values from 2.3 to 4.8 g/L.
  snapshot_sha256: 677b225b32ab1ac2e0660c5d784c34c3347fde6e1aefde69199066188f6e3f40
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1071/SR15092
  locator: Persimmon Methods, site and rainfall simulation; Table 1
  summary: In a 15-year-old persimmon orchard in Canals, Cerdà and colleagues ran
    40 one-hour simulations in July 2014. Twenty adjacent pairs of 2 m² plots received
    78 mm/h. Barley straw was added to one plot per pair three days beforehand at
    75 g/m². Mean cover was 61.6% on mulched plots and 2.5% on bare plots.
  snapshot_sha256: b463b75e9b6360d768f207b2851600e2d3d8577d45a4e41d13d95700c7ee1fc4
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1071/SR15092
  locator: Persimmon Table 1, final average row
  summary: Table 1 gives persimmon mean ponding time as 64.0 seconds on bare soil
    and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds and
    reached the outlet at 418.6 and 1,221.6 seconds, respectively.
  snapshot_sha256: b463b75e9b6360d768f207b2851600e2d3d8577d45a4e41d13d95700c7ee1fc4
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1071/SR15092
  locator: Persimmon Results, runoff coefficient and concentration; Tables 2–3
  summary: In the persimmon experiment the proportion of applied water recovered as
    runoff averaged about 60% on bare soil and 29% with straw. Runoff contained about
    10.9 and 1.0 g/L of sediment, respectively.
  snapshot_sha256: b463b75e9b6360d768f207b2851600e2d3d8577d45a4e41d13d95700c7ee1fc4
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1071/SR15092
  locator: Persimmon abstract, sediment yield results and statistical summary
  summary: The persimmon authors report roughly 1,014 g of dry sediment per bare plot
    and 47 g per straw-covered plot over the one-hour event. Each plot covered 2 m².
    This is exported sediment collected at a plot outlet.
  snapshot_sha256: b463b75e9b6360d768f207b2851600e2d3d8577d45a4e41d13d95700c7ee1fc4
  accessed_at: '2026-12-18T06:45:08.261748Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/orchard_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-transition-basalt-evidence-c384/.temp/valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00005772
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Straw cover, runoff and sediment export from orchard soil
  outcome: supported
  summary: In Canals, Valencia, Keesstra and colleagues compared 20 neighboring pairs
    of bare and straw-covered soil plots in a clementine orchard. Mean straw cover
    in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour over
    circular 0.28 m² plots. In the clementine plots, Table 2 gives mean ponding times
    of 32 and 51.7 seconds for bare and mulched soil, respectively. Runoff began at
    59 and 127.5 seconds and reached the outlet at 98.1 and 194 seconds. The abstract
    gives slightly different runoff-onset values. These means come from the table.
    Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil and 3.6
    g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L and straw
    plot values from 2.3 to 4.8 g/L. In a 15-year-old persimmon orchard in Canals,
    Cerdà and colleagues ran 40 one-hour simulations in July 2014. Twenty adjacent
    pairs of 2 m² plots received 78 mm/h. Barley straw was added to one plot per pair
    three days beforehand at 75 g/m². Mean cover was 61.6% on mulched plots and 2.5%
    on bare plots. Table 1 gives persimmon mean ponding time as 64.0 seconds on bare
    soil and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds
    and reached the outlet at 418.6 and 1,221.6 seconds, respectively. In the persimmon
    experiment the proportion of applied water recovered as runoff averaged about
    60% on bare soil and 29% with straw. Runoff contained about 10.9 and 1.0 g/L of
    sediment, respectively. The persimmon authors report roughly 1,014 g of dry sediment
    per bare plot and 47 g per straw-covered plot over the one-hour event. Each plot
    covered 2 m². This is exported sediment collected at a plot outlet.
  target_ids:
  - ENVO:00005772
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
  issue_key: valencia-orchard-soil-straw-mulch-runoff-and-sediment-loss
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The record lacks measured rainfall responses to straw cover in clementine
    and persimmon orchards
  description: In Canals, Valencia, Keesstra and colleagues compared 20 neighboring
    pairs of bare and straw-covered soil plots in a clementine orchard. Mean straw
    cover in treated plots was 50.1% (Table 1). They applied 38.8 mm/h for one hour
    over circular 0.28 m² plots. In the clementine plots, Table 2 gives mean ponding
    times of 32 and 51.7 seconds for bare and mulched soil, respectively. Runoff began
    at 59 and 127.5 seconds and reached the outlet at 98.1 and 194 seconds. The abstract
    gives slightly different runoff-onset values. These means come from the table.
    Clementine runoff sediment concentrations averaged 16.7 g/L on bare soil and 3.6
    g/L on straw-covered soil. Bare plot values ranged from 12.3 to 20.1 g/L and straw
    plot values from 2.3 to 4.8 g/L. In a 15-year-old persimmon orchard in Canals,
    Cerdà and colleagues ran 40 one-hour simulations in July 2014. Twenty adjacent
    pairs of 2 m² plots received 78 mm/h. Barley straw was added to one plot per pair
    three days beforehand at 75 g/m². Mean cover was 61.6% on mulched plots and 2.5%
    on bare plots. Table 1 gives persimmon mean ponding time as 64.0 seconds on bare
    soil and 309.1 seconds with barley straw. Runoff began at 262.3 and 815.3 seconds
    and reached the outlet at 418.6 and 1,221.6 seconds, respectively. In the persimmon
    experiment the proportion of applied water recovered as runoff averaged about
    60% on bare soil and 29% with straw. Runoff contained about 10.9 and 1.0 g/L of
    sediment, respectively. The persimmon authors report roughly 1,014 g of dry sediment
    per bare plot and 47 g per straw-covered plot over the one-hour event. Each plot
    covered 2 m². This is exported sediment collected at a plot outlet.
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
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the two paired field experiments with the orchard, event and plot
    denominators on their respective comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Read both original tables and compare the abstract to the clementine timing data.
  - Verify the rainfall depth, area, volume and corresponding erosion units separately
    at each site.
  - Keep sediment concentration distinct from dry mass exported per plot.
  target_ids:
  - ENVO:00005772
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/orchard_soil.yaml
    role: Authoritative study graph
limitations:
- The clementine manuscript describes 38.8 mm on a 0.28 m² plot, equivalent to about
  10.9 L, but reports 40 L per plot in its runoff calculation. Absolute runoff volume,
  absolute sediment yield and area-normalized erosion rates from that experiment are
  omitted.
- The persimmon treatment used larger plots, heavier rainfall and more straw cover.
  Each comparison is within one orchard and event.
- The reported delays and sediment reductions do not resolve the relative contributions
  of raindrop interception, infiltration and flow resistance.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261218T042326Z-dugi-otok-karst-orchard-soil-and-olive-oil-yield
  relationship: The previous review concerns a separate olive orchard irrigation study.
```
