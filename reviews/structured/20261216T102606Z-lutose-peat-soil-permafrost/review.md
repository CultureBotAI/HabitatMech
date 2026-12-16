# Incubation temperature and carbon mineralization in deep permafrost peat from the Lutose plateau

- Review: 20261216T102606Z-lutose-peat-soil-permafrost
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T10:24:22.437217Z
- Finished UTC: 2026-12-16T10:26:06.486825Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Across all 11 permafrost layers of the intact plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated cumulative production by integrating measured gas production rates.

## Scope And Provenance

Temperature comparison confined to recovered, previously frozen deep peat from the single intact plateau core at Lutose.

Selection: The frozen source path Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Permafrost is GOLD node 5808. This study sampled peat permafrost in northern Alberta; the existing independent graph tested pond-water addition to peat from a Finnish palsa.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.dd598a891d | data/habitats/terrestrial/permafrost__91ef9b0b.yaml | generated | peat permafrost |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.dd598a891d | The native validation passed. |

## Scientific And Domain Assessments

### Cumulative carbon mineralization at two experimental temperatures in thawed permafrost peat

evidence: supported. Targets: habitatmech:GOLD.dd598a891d.

One core from the intact Lutose peat plateau in northern Alberta supplied the material. The authors classified 11 layers between 106 and 587 cm as permafrost peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before the separate glucose experiment. Across all 11 permafrost layers of the intact plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated cumulative production by integrating measured gas production rates. The 11 matched layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these layers had four jars and the other five had one, including the examples at 180 and 587 cm. The comparison concerns recovered peat after thaw under laboratory conditions and supplies no estimate of field emissions. The Alberta study also sampled the active layer and two adjacent thermokarst bogs. This assessment selects only the permafrost-peat group from the intact peat plateau core. A former bog developmental stage in the deep plateau profile does not make it a sample from either contemporary thermokarst bog site.

## Findings

### F1: The Lutose temperature comparison tests mineralization of deep permafrost peat independently of the retained pond-water treatment.

minor / open / confirmed; issue key: lutose-peat-soil-permafrost.

One core from the intact Lutose peat plateau in northern Alberta supplied the material. The authors classified 11 layers between 106 and 587 cm as permafrost peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before the separate glucose experiment. Across all 11 permafrost layers of the intact plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated cumulative production by integrating measured gas production rates. The 11 matched layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these layers had four jars and the other five had one, including the examples at 180 and 587 cm. The comparison concerns recovered peat after thaw under laboratory conditions and supplies no estimate of field emissions. The Alberta study also sampled the active layer and two adjacent thermokarst bogs. This assessment selects only the permafrost-peat group from the intact peat plateau core. A former bog developmental stage in the deep plateau profile does not make it a sample from either contemporary thermokarst bog site.

## Recommended Actions And Acceptance Checks

### ACT1

Add the paired 5 and 14 °C comparison of cumulative gas carbon for the 11 permafrost peat layers of the Lutose plateau core.

- Match site, peat type and layer identifiers before selecting day 714 in the temperature dataset.
- Verify the gas-carbon column, reported denominator, eleven pairwise directions and two numerical examples against the deposited values.
- Keep the Finnish graph, original event and all ownership fields unchanged.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/permafrost__91ef9b0b.yaml; Native identity and source attestation | supports | The frozen source path Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Permafrost is GOLD node 5808. This study sampled peat permafrost in northern Alberta; the existing independent graph tested pond-water addition to peat from a Finnish palsa. |
| E2 | https://doi.org/10.5281/zenodo.6326855; Deposited workbook, Peat properties (P5–P15); Mean dataset, day 714, rows 831–841 and 876–886; Replicate incubations. Column Cum_mgC_CO2andCH4_gsoilC. | supports | One core from the intact Lutose peat plateau in northern Alberta supplied the material. The authors classified 11 layers between 106 and 587 cm as permafrost peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before the separate glucose experiment. Across all 11 permafrost layers of the intact plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated cumulative production by integrating measured gas production rates. |
| E3 | https://doi.org/10.1029/2022JG006910; Methods §§2.1–2.4; Figure 1 and sampling design. | supports | One core from the intact Lutose peat plateau in northern Alberta supplied the material. The authors classified 11 layers between 106 and 587 cm as permafrost peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before the separate glucose experiment. The 11 matched layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these layers had four jars and the other five had one, including the examples at 180 and 587 cm. The comparison concerns recovered peat after thaw under laboratory conditions and supplies no estimate of field emissions. |

## Limits And Additional Notes

- The 11 matched layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these layers had four jars and the other five had one, including the examples at 180 and 587 cm. The comparison concerns recovered peat after thaw under laboratory conditions and supplies no estimate of field emissions.
- The Alberta study also sampled the active layer and two adjacent thermokarst bogs. This assessment selects only the permafrost-peat group from the intact peat plateau core. A former bog developmental stage in the deep plateau profile does not make it a sample from either contemporary thermokarst bog site.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T102606Z-lutose-peat-soil-permafrost
kind: record
repository: CultureBotAI/HabitatMech
title: Incubation temperature and carbon mineralization in deep permafrost peat from
  the Lutose plateau
started_at: '2026-12-16T10:24:22.437217Z'
finished_at: '2026-12-16T10:26:06.486825Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read the original Methods, checked the data-deposit checksum,
    and joined plateau peat type and depth to the matched day-714 cumulative gas-carbon
    values in the released workbook. A second reader independently reproduced the
    contrast and the jar counts.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Across all 11 permafrost layers of the intact plateau core, cumulative CO₂-C
  plus CH₄-C was higher at 14 °C than at 5 °C on day 714. At 180 cm, the 5 and 14
  °C values were 7.14 and 10.33 mg C per g initial soil C. At 587 cm they were 2.13
  and 4.45 in the same units. The authors calculated cumulative production by integrating
  measured gas production rates.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
    sha256: 2119f3535e5fbd7890ba329bfff37bd3626205dcbc37c835dbf4cb41ad26e245
    role: target
  - path: reviews/structured/20261212T092831Z-permafrost--91ef9b0b-applied-assessment/review.yaml
    sha256: f18a38368a6fecd8178514bd1bca5caf25d34b109ba03d9b86c0e761c70def64
    role: context
targets:
- target_id: habitatmech:GOLD.dd598a891d
  label: peat permafrost
  path: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
scope:
  description: Temperature comparison confined to recovered, previously frozen deep
    peat from the single intact plateau core at Lutose.
  selection: The frozen source path Environmental > Terrestrial > Soil > Peat > Permafrost
    is GOLD node 5808. This study sampled peat permafrost in northern Alberta; the
    existing independent graph tested pond-water addition to peat from a Finnish palsa.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.dd598a891d
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/permafrost__91ef9b0b.yaml
  locator: Native identity and source attestation
  summary: The frozen source path Environmental > Terrestrial > Soil > Peat > Permafrost
    is GOLD node 5808. This study sampled peat permafrost in northern Alberta; the
    existing independent graph tested pond-water addition to peat from a Finnish palsa.
  snapshot_sha256: 2119f3535e5fbd7890ba329bfff37bd3626205dcbc37c835dbf4cb41ad26e245
  accessed_at: '2026-12-16T10:26:06.486825Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5281/zenodo.6326855
  locator: Deposited workbook, Peat properties (P5–P15); Mean dataset, day 714, rows
    831–841 and 876–886; Replicate incubations. Column Cum_mgC_CO2andCH4_gsoilC.
  summary: One core from the intact Lutose peat plateau in northern Alberta supplied
    the material. The authors classified 11 layers between 106 and 587 cm as permafrost
    peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each
    homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before
    the separate glucose experiment. Across all 11 permafrost layers of the intact
    plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on
    day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial
    soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated
    cumulative production by integrating measured gas production rates.
  snapshot_sha256: 04273004320053d48b6f8e5352d08f9a7deed4196d3d3d9e9e6d3a705c316210
  accessed_at: '2026-12-16T10:26:06.486825Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2022JG006910
  locator: Methods §§2.1–2.4; Figure 1 and sampling design.
  summary: One core from the intact Lutose peat plateau in northern Alberta supplied
    the material. The authors classified 11 layers between 106 and 587 cm as permafrost
    peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each
    homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before
    the separate glucose experiment. The 11 matched layers come from one core. Each
    depth had one 5 °C jar. At 14 °C six of these layers had four jars and the other
    five had one, including the examples at 180 and 587 cm. The comparison concerns
    recovered peat after thaw under laboratory conditions and supplies no estimate
    of field emissions.
  snapshot_sha256: 6f3dd06c395a0bebee2de4e19bbd0702f39bdc61a70882b84e5e827233897590
  accessed_at: '2026-12-16T10:26:06.486825Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/permafrost__91ef9b0b.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lutose-peat-soil-permafrost/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lutose-peat-soil-permafrost/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-spent-mushroom-substrate-c384/.temp/lutose-peat-soil-permafrost/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.dd598a891d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Cumulative carbon mineralization at two experimental temperatures in thawed
    permafrost peat
  outcome: supported
  summary: One core from the intact Lutose peat plateau in northern Alberta supplied
    the material. The authors classified 11 layers between 106 and 587 cm as permafrost
    peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each
    homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before
    the separate glucose experiment. Across all 11 permafrost layers of the intact
    plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on
    day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial
    soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated
    cumulative production by integrating measured gas production rates. The 11 matched
    layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these
    layers had four jars and the other five had one, including the examples at 180
    and 587 cm. The comparison concerns recovered peat after thaw under laboratory
    conditions and supplies no estimate of field emissions. The Alberta study also
    sampled the active layer and two adjacent thermokarst bogs. This assessment selects
    only the permafrost-peat group from the intact peat plateau core. A former bog
    developmental stage in the deep plateau profile does not make it a sample from
    either contemporary thermokarst bog site.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: lutose-peat-soil-permafrost
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The Lutose temperature comparison tests mineralization of deep permafrost
    peat independently of the retained pond-water treatment.
  description: One core from the intact Lutose peat plateau in northern Alberta supplied
    the material. The authors classified 11 layers between 106 and 587 cm as permafrost
    peat; maximum active-layer depth at the site was 95 cm. Paired subsamples of each
    homogenized layer were incubated under anoxia at 5 and 14 °C for 714 days before
    the separate glucose experiment. Across all 11 permafrost layers of the intact
    plateau core, cumulative CO₂-C plus CH₄-C was higher at 14 °C than at 5 °C on
    day 714. At 180 cm, the 5 and 14 °C values were 7.14 and 10.33 mg C per g initial
    soil C. At 587 cm they were 2.13 and 4.45 in the same units. The authors calculated
    cumulative production by integrating measured gas production rates. The 11 matched
    layers come from one core. Each depth had one 5 °C jar. At 14 °C six of these
    layers had four jars and the other five had one, including the examples at 180
    and 587 cm. The comparison concerns recovered peat after thaw under laboratory
    conditions and supplies no estimate of field emissions. The Alberta study also
    sampled the active layer and two adjacent thermokarst bogs. This assessment selects
    only the permafrost-peat group from the intact peat plateau core. A former bog
    developmental stage in the deep plateau profile does not make it a sample from
    either contemporary thermokarst bog site.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the paired 5 and 14 °C comparison of cumulative gas carbon for
    the 11 permafrost peat layers of the Lutose plateau core.
  finding_ids:
  - F1
  acceptance_checks:
  - Match site, peat type and layer identifiers before selecting day 714 in the temperature
    dataset.
  - Verify the gas-carbon column, reported denominator, eleven pairwise directions
    and two numerical examples against the deposited values.
  - Keep the Finnish graph, original event and all ownership fields unchanged.
  target_ids:
  - habitatmech:GOLD.dd598a891d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/permafrost__91ef9b0b.yaml
    role: Authoritative study graph
limitations:
- The 11 matched layers come from one core. Each depth had one 5 °C jar. At 14 °C
  six of these layers had four jars and the other five had one, including the examples
  at 180 and 587 cm. The comparison concerns recovered peat after thaw under laboratory
  conditions and supplies no estimate of field emissions.
- The Alberta study also sampled the active layer and two adjacent thermokarst bogs.
  This assessment selects only the permafrost-peat group from the intact peat plateau
  core. A former bog developmental stage in the deep plateau profile does not make
  it a sample from either contemporary thermokarst bog site.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261212T092831Z-permafrost--91ef9b0b-applied-assessment
  relationship: The earlier scoped assessment retained the Finnish pond-water experiment.
    The Alberta study tests a different treatment using samples from one intact permafrost
    plateau.
```
