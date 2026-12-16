# Winter snow removal and subsequent nitrate concentrations in forest mineral soil at Coulissenhieb II

- Review: 20261216T090339Z-fichtelgebirge-mineral-soil-frost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T09:01:33.275887Z
- Finished UTC: 2026-12-16T09:03:39.858391Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Snow removal at Coulissenhieb II lowered winter temperature at 15 cm. Later in the year, nitrate concentrations were higher at 20 cm in the same treatment. Annual nitrate flux did not show a significant increase.

## Scope And Provenance

At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues periodically removed snow from three 20 × 20 m plots in a mature Norway spruce stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10 cm organic layer above the mineral soil.

Selection: The GOLD path identifies temperate forest mineral soil. The 15 cm temperature and 20 cm solution measurements in the temperate spruce Podzol are both beneath the measured organic layer.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ff82e6ad1b | data/habitats/terrestrial/mineral_soil__5474c25b.yaml | generated | temperate forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.ff82e6ad1b | The native validation passed. |

## Scientific And Domain Assessments

### Winter snow removal and two depth-specific responses in temperate forest mineral soil

evidence: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues periodically removed snow from three 20 × 20 m plots in a mature Norway spruce stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10 cm organic layer above the mineral soil. Figure 6.1 and the soil-temperature results in the archived chapter. From 28 December to 1 April the mean at 15 cm was −0.1 °C in snow-removal plots and +1.1 °C in controls. The authors report frost penetration to about 15 cm in treated plots. Temperature at 25 cm showed no treatment difference. Figure 6.4 and the soil-solution results. Nitrate concentrations in soil water collected at 20 cm rose in the previously snow-cleared plots relative to controls during late summer and autumn 2006. The repeated-measures analysis for the 20 cm series reports P = 0.02. The study used three suction cups at that depth per plot. The nitrate response was delayed. Nitrate-N flux at 20 cm over the following year showed no significant treatment difference. Net nitrogen mineralization in the sampled upper mineral soil during the first three months after thaw also showed no detectable response.

## Findings

### F1: The Coulissenhieb II experiment documents a mineral-soil response to winter snow removal independent of the existing California warming study

minor / open / confirmed; issue key: fichtelgebirge-mineral-soil-frost.

At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues periodically removed snow from three 20 × 20 m plots in a mature Norway spruce stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10 cm organic layer above the mineral soil. Figure 6.1 and the soil-temperature results in the archived chapter. From 28 December to 1 April the mean at 15 cm was −0.1 °C in snow-removal plots and +1.1 °C in controls. The authors report frost penetration to about 15 cm in treated plots. Temperature at 25 cm showed no treatment difference. Figure 6.4 and the soil-solution results. Nitrate concentrations in soil water collected at 20 cm rose in the previously snow-cleared plots relative to controls during late summer and autumn 2006. The repeated-measures analysis for the 20 cm series reports P = 0.02. The study used three suction cups at that depth per plot. The nitrate response was delayed. Nitrate-N flux at 20 cm over the following year showed no significant treatment difference. Net nitrogen mineralization in the sampled upper mineral soil during the first three months after thaw also showed no detectable response.

## Recommended Actions And Acceptance Checks

### ACT1

Add the 15 cm winter temperature and delayed 20 cm nitrate concentration observations from the six-plot field experiment.

- Verify the chapter identity against the publisher and read the site profile, thermometry, treatment dates, suction-cup depths, repeated-measures results and annual flux table.
- Read the complete regenerated owner and compare its existing warming graph and history with the original.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__5474c25b.yaml; Native identity and source attestation | supports | The GOLD path identifies temperate forest mineral soil. The 15 cm temperature and 20 cm solution measurements in the temperate spruce Podzol are both beneath the measured organic layer. |
| E2 | https://doi.org/10.1111/j.1365-2486.2008.01753.x; Author-archived chapter 6, original study by Hentschel et al., Global Change Biology 15, 825–836. Chapter pp. 137–145 and 152, Figures 6.1, 6.3 and 6.4, Table 6.2. | supports | Six field plots, temperature sensors and suction cups distinguish the immediate soil thermal response from the subsequent nitrate concentration response. The authors measured net mineralization separately. |

## Limits And Additional Notes

- The nitrate response was delayed. Nitrate-N flux at 20 cm over the following year showed no significant treatment difference. Net nitrogen mineralization in the sampled upper mineral soil during the first three months after thaw also showed no detectable response.
- Repeated sampling dates and multiple suction cups within plots are subsamples. The study did not measure a microbial mediator of the delayed 20 cm concentration change.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T090339Z-fichtelgebirge-mineral-soil-frost
kind: record
repository: CultureBotAI/HabitatMech
title: Winter snow removal and subsequent nitrate concentrations in forest mineral
  soil at Coulissenhieb II
started_at: '2026-12-16T09:01:33.275887Z'
finished_at: '2026-12-16T09:03:39.858391Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Matched the university-repository chapter title, author list,
    journal, volume and pages against the Wiley publication. Checked the values, compartments
    and units in the chapter and retained plot-level replication.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Snow removal at Coulissenhieb II lowered winter temperature at 15 cm. Later
  in the year, nitrate concentrations were higher at 20 cm in the same treatment.
  Annual nitrate flux did not show a significant increase.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
    sha256: b7624013f63261b25c542b354dde652c6f7724d45fa758d86456dcdbf59e2dda
    role: target
  - path: reviews/structured/20261212T092259Z-mineral-soil--5474c25b-applied-assessment/review.yaml
    sha256: bdb542ca872c8c89921ad18a2602427156d5a2aba3c4e20782e93f0740666714
    role: context
targets:
- target_id: habitatmech:GOLD.ff82e6ad1b
  label: temperate forest mineral soil
  path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
scope:
  description: At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues
    periodically removed snow from three 20 × 20 m plots in a mature Norway spruce
    stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10
    cm organic layer above the mineral soil.
  selection: The GOLD path identifies temperate forest mineral soil. The 15 cm temperature
    and 20 cm solution measurements in the temperate spruce Podzol are both beneath
    the measured organic layer.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ff82e6ad1b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  locator: Native identity and source attestation
  summary: The GOLD path identifies temperate forest mineral soil. The 15 cm temperature
    and 20 cm solution measurements in the temperate spruce Podzol are both beneath
    the measured organic layer.
  snapshot_sha256: b7624013f63261b25c542b354dde652c6f7724d45fa758d86456dcdbf59e2dda
  accessed_at: '2026-12-16T09:03:39.858391Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/j.1365-2486.2008.01753.x
  locator: Author-archived chapter 6, original study by Hentschel et al., Global Change
    Biology 15, 825–836. Chapter pp. 137–145 and 152, Figures 6.1, 6.3 and 6.4, Table
    6.2.
  summary: Six field plots, temperature sensors and suction cups distinguish the immediate
    soil thermal response from the subsequent nitrate concentration response. The
    authors measured net mineralization separately.
  snapshot_sha256: 83bbbe4856ab8d75f9ada89af07f8031ed1998c50d1016472258b5d70aa3d44a
  accessed_at: '2026-12-16T09:03:39.858391Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fichtelgebirge-mineral-soil-frost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fichtelgebirge-mineral-soil-frost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/fichtelgebirge-mineral-soil-frost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Winter snow removal and two depth-specific responses in temperate forest
    mineral soil
  outcome: supported
  summary: At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues
    periodically removed snow from three 20 × 20 m plots in a mature Norway spruce
    stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10
    cm organic layer above the mineral soil. Figure 6.1 and the soil-temperature results
    in the archived chapter. From 28 December to 1 April the mean at 15 cm was −0.1
    °C in snow-removal plots and +1.1 °C in controls. The authors report frost penetration
    to about 15 cm in treated plots. Temperature at 25 cm showed no treatment difference.
    Figure 6.4 and the soil-solution results. Nitrate concentrations in soil water
    collected at 20 cm rose in the previously snow-cleared plots relative to controls
    during late summer and autumn 2006. The repeated-measures analysis for the 20
    cm series reports P = 0.02. The study used three suction cups at that depth per
    plot. The nitrate response was delayed. Nitrate-N flux at 20 cm over the following
    year showed no significant treatment difference. Net nitrogen mineralization in
    the sampled upper mineral soil during the first three months after thaw also showed
    no detectable response.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E2
findings:
- finding_id: F1
  issue_key: fichtelgebirge-mineral-soil-frost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Coulissenhieb II experiment documents a mineral-soil response to winter
    snow removal independent of the existing California warming study
  description: At Coulissenhieb II in the German Fichtelgebirge, Hentschel and colleagues
    periodically removed snow from three 20 × 20 m plots in a mature Norway spruce
    stand and followed three snow-covered control plots. The Haplic Podzol had a 6–10
    cm organic layer above the mineral soil. Figure 6.1 and the soil-temperature results
    in the archived chapter. From 28 December to 1 April the mean at 15 cm was −0.1
    °C in snow-removal plots and +1.1 °C in controls. The authors report frost penetration
    to about 15 cm in treated plots. Temperature at 25 cm showed no treatment difference.
    Figure 6.4 and the soil-solution results. Nitrate concentrations in soil water
    collected at 20 cm rose in the previously snow-cleared plots relative to controls
    during late summer and autumn 2006. The repeated-measures analysis for the 20
    cm series reports P = 0.02. The study used three suction cups at that depth per
    plot. The nitrate response was delayed. Nitrate-N flux at 20 cm over the following
    year showed no significant treatment difference. Net nitrogen mineralization in
    the sampled upper mineral soil during the first three months after thaw also showed
    no detectable response.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the 15 cm winter temperature and delayed 20 cm nitrate concentration
    observations from the six-plot field experiment.
  finding_ids:
  - F1
  acceptance_checks:
  - Verify the chapter identity against the publisher and read the site profile, thermometry,
    treatment dates, suction-cup depths, repeated-measures results and annual flux
    table.
  - Read the complete regenerated owner and compare its existing warming graph and
    history with the original.
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    role: Authoritative study graph
limitations:
- The nitrate response was delayed. Nitrate-N flux at 20 cm over the following year
  showed no significant treatment difference. Net nitrogen mineralization in the sampled
  upper mineral soil during the first three months after thaw also showed no detectable
  response.
- Repeated sampling dates and multiple suction cups within plots are subsamples. The
  study did not measure a microbial mediator of the delayed 20 cm concentration change.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T092259Z-mineral-soil--5474c25b-applied-assessment
  relationship: The prior review covers a soil-warming experiment at Blodgett in California.
    This separate German study compares snow-cleared and snow-covered plots.
```
