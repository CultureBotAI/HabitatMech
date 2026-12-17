# Review the field histories and incubated carbon outcomes of Hermitage clay topsoil

- Review: 20261217T120413Z-hermitage-clay-soil-agricultural-land
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:59:17.184013Z
- Finished UTC: 2026-12-17T12:04:13.072514Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Among plots with burnt stubble and no added nitrogen, conventionally tilled soil had higher microbial biomass carbon than no-till soil after ten days of incubation. In conventionally tilled plots with no added nitrogen, soil from the stubble-retention treatment released more CO₂-C during 126 days of incubation than soil from burnt-stubble plots.

## Scope And Provenance

Assess the two ex situ carbon measurements of soil from the Hermitage factorial field trial.

Selection: The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Agricultural land reports 11 organism assertions. The definition describes farming on clay-textured land. Cropped Hermitage soil contained 63% clay. The prior Zhang and Kingsthorpe graphs examined separate inhibitor and irrigation studies.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e552cd035489063aa02bf395bea079c3c11b69d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9f684e44fb | data/habitats/terrestrial/agricultural_land__d3a12788.yaml | generated | clay-soil agricultural land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.9f684e44fb | The native validation passed. |

## Scientific And Domain Assessments

### Incubated microbial biomass carbon and CO₂-C release after long-term field management of Hermitage clay soil

evidence: supported. Targets: habitatmech:GOLD.9f684e44fb.

The Hermitage long-term cropping trial in Queensland, Australia, began in 1968. Its surface Vertisol contained 63% clay (standard error 1.2 percentage points, Table 1). Conventional tillage and no tillage, retained and burnt crop stubble, and annual urea nitrogen at 0 or 90 kg N/ha were crossed in four randomized field blocks. In early May 2014, the investigators sampled three field plots per treatment. Each of 24 plot composites combined 12–15 cores from 0–10 cm. They incubated the processed soil under common laboratory conditions. Cores, incubation subsamples and assay dates share their field plot of origin. After ten days of incubation, soil from conventionally tilled plots had microbial biomass C of 304.1 mg C/kg soil, compared with 232.7 mg C/kg for no tillage, with stubble burnt and no urea nitrogen in both arms (Table 4). Microbial biomass C was estimated by fumigation–extraction. The day-ten least significant difference was 44.8 mg/kg. Results §3.4 reports a tillage main effect at P &lt; 0.01 across the factorial trial. At 126 days, Figure 1c gives approximately 395 mg CO₂-C/kg soil for retained stubble and 244 mg CO₂-C/kg for burnt stubble, both under conventional tillage with no added nitrogen. The researchers measured cumulative carbon dioxide released by incubated soil. Bars are means ± standard error for three field composites per treatment. The day-126 least significant difference was 76 mg/kg. The full range for eight treatments was 244–410 mg CO₂-C/kg. The tillage-by-stubble interaction had P &lt; 0.001 and the three-way interaction with nitrogen was non-significant. Both outcomes are laboratory measurements of soils with a long field-management history. The cumulative gas measurement sums carbon dioxide released per kilogram of soil. The field flux, individual microbial contributions, and the residence times of different carbon pools cannot be read from those measurements.

## Findings

### F1: The clay-soil agricultural land record lacks the Hermitage field-management and incubation study

minor / open / confirmed; issue key: hermitage-clay-soil-agricultural-land.

Among plots with burnt stubble and no added nitrogen, conventionally tilled soil had higher microbial biomass carbon than no-till soil after ten days of incubation. In conventionally tilled plots with no added nitrogen, soil from the stubble-retention treatment released more CO₂-C during 126 days of incubation than soil from burnt-stubble plots.

## Recommended Actions And Acceptance Checks

### ACT1

Add the Hermitage field design and the two incubated carbon measurements of the sampled clay soil.

- Retain the 11 organism assertions and both earlier field graphs.
- Keep the field block count and per-plot core compositing distinct from laboratory sampling dates.
- Retain the matched comparisons and separate the field treatments from each laboratory outcome.
- Preserve the units, day-126 statistical result and the reported null three-way interaction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.9f684e44fb; Native GOLD clay-soil agricultural land, soil texture and previous graphs. | supports | The native GOLD path Environmental &gt; Terrestrial &gt; Soil &gt; Clay &gt; Agricultural land reports 11 organism assertions. The definition describes farming on clay-textured land. Cropped Hermitage soil contained 63% clay. The prior Zhang and Kingsthorpe graphs examined separate inhibitor and irrigation studies. |
| E2 | https://doi.org/10.1016/j.still.2017.08.005; Sections 2.1–2.2, 2.6 and 3.4, Tables 1 and 4, Hermitage. | supports | The Hermitage long-term cropping trial in Queensland, Australia, began in 1968. Its surface Vertisol contained 63% clay (standard error 1.2 percentage points, Table 1). Conventional tillage and no tillage, retained and burnt crop stubble, and annual urea nitrogen at 0 or 90 kg N/ha were crossed in four randomized field blocks. In early May 2014, the investigators sampled three field plots per treatment. Each of 24 plot composites combined 12–15 cores from 0–10 cm. They incubated the processed soil under common laboratory conditions. Cores, incubation subsamples and assay dates share their field plot of origin. After ten days of incubation, soil from conventionally tilled plots had microbial biomass C of 304.1 mg C/kg soil, compared with 232.7 mg C/kg for no tillage, with stubble burnt and no urea nitrogen in both arms (Table 4). Microbial biomass C was estimated by fumigation–extraction. The day-ten least significant difference was 44.8 mg/kg. Results §3.4 reports a tillage main effect at P &lt; 0.01 across the factorial trial. |
| E3 | https://doi.org/10.1016/j.still.2017.08.005; Figure 1c and section 3.2, 126-day cumulative carbon release. | supports | At 126 days, Figure 1c gives approximately 395 mg CO₂-C/kg soil for retained stubble and 244 mg CO₂-C/kg for burnt stubble, both under conventional tillage with no added nitrogen. The researchers measured cumulative carbon dioxide released by incubated soil. Bars are means ± standard error for three field composites per treatment. The day-126 least significant difference was 76 mg/kg. The full range for eight treatments was 244–410 mg CO₂-C/kg. The tillage-by-stubble interaction had P &lt; 0.001 and the three-way interaction with nitrogen was non-significant. Both outcomes are laboratory measurements of soils with a long field-management history. The cumulative gas measurement sums carbon dioxide released per kilogram of soil. The field flux, individual microbial contributions, and the residence times of different carbon pools cannot be read from those measurements. |
| E4 | 20261216T135418Z-kingsthorpe-clay-wheat-irrigation; Earlier Kingsthorpe irrigation study. | supports | The Kingsthorpe study measured nitrous oxide in a separate irrigated field. Here, the long-term field trial preceded soil collection and ex situ assays in 2014. |

## Limits And Additional Notes

- In early May 2014, the investigators sampled three field plots per treatment. Each of 24 plot composites combined 12–15 cores from 0–10 cm. They incubated the processed soil under common laboratory conditions. Cores, incubation subsamples and assay dates share their field plot of origin.
- Both outcomes are laboratory measurements of soils with a long field-management history. The cumulative gas measurement sums carbon dioxide released per kilogram of soil. The field flux, individual microbial contributions, and the residence times of different carbon pools cannot be read from those measurements.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T120413Z-hermitage-clay-soil-agricultural-land
kind: record
repository: CultureBotAI/HabitatMech
title: Review the field histories and incubated carbon outcomes of Hermitage clay
  topsoil
started_at: '2026-12-17T11:59:17.184013Z'
finished_at: '2026-12-17T12:04:13.072514Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the field design, Hermitage texture in Table 1, measured
    Table 4 biomass and original Figure 1c against the primary Results. An independent
    reader checked the units, field replicates, table values and figure bars.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Among plots with burnt stubble and no added nitrogen, conventionally tilled
  soil had higher microbial biomass carbon than no-till soil after ten days of incubation.
  In conventionally tilled plots with no added nitrogen, soil from the stubble-retention
  treatment released more CO₂-C during 126 days of incubation than soil from burnt-stubble
  plots.
source:
  git_revision: e552cd035489063aa02bf395bea079c3c11b69d9
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    sha256: d26d7df85ddc0854a535086c652f1ee8ad1c4a172e915b6c736a9525ed8e828e
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
    sha256: 7398bfef8f7aa8a3373bd9f7652a448947aa5ca25418fd59b93569807ae187e9
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: reviews/structured/20261216T135418Z-kingsthorpe-clay-wheat-irrigation/review.yaml
    sha256: 2792172dd1ea462896cc4d0199264470527199028353d237fec17f76ba250a30
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.9f684e44fb
  label: clay-soil agricultural land
  path: data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
scope:
  description: Assess the two ex situ carbon measurements of soil from the Hermitage
    factorial field trial.
  selection: The native GOLD path Environmental > Terrestrial > Soil > Clay > Agricultural
    land reports 11 organism assertions. The definition describes farming on clay-textured
    land. Cropped Hermitage soil contained 63% clay. The prior Zhang and Kingsthorpe
    graphs examined separate inhibitor and irrigation studies.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9f684e44fb
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.9f684e44fb
  locator: Native GOLD clay-soil agricultural land, soil texture and previous graphs.
  summary: The native GOLD path Environmental > Terrestrial > Soil > Clay > Agricultural
    land reports 11 organism assertions. The definition describes farming on clay-textured
    land. Cropped Hermitage soil contained 63% clay. The prior Zhang and Kingsthorpe
    graphs examined separate inhibitor and irrigation studies.
  snapshot_sha256: 7398bfef8f7aa8a3373bd9f7652a448947aa5ca25418fd59b93569807ae187e9
  accessed_at: '2026-12-17T12:04:13.072514Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2017.08.005
  locator: Sections 2.1–2.2, 2.6 and 3.4, Tables 1 and 4, Hermitage.
  summary: The Hermitage long-term cropping trial in Queensland, Australia, began
    in 1968. Its surface Vertisol contained 63% clay (standard error 1.2 percentage
    points, Table 1). Conventional tillage and no tillage, retained and burnt crop
    stubble, and annual urea nitrogen at 0 or 90 kg N/ha were crossed in four randomized
    field blocks. In early May 2014, the investigators sampled three field plots per
    treatment. Each of 24 plot composites combined 12–15 cores from 0–10 cm. They
    incubated the processed soil under common laboratory conditions. Cores, incubation
    subsamples and assay dates share their field plot of origin. After ten days of
    incubation, soil from conventionally tilled plots had microbial biomass C of 304.1
    mg C/kg soil, compared with 232.7 mg C/kg for no tillage, with stubble burnt and
    no urea nitrogen in both arms (Table 4). Microbial biomass C was estimated by
    fumigation–extraction. The day-ten least significant difference was 44.8 mg/kg.
    Results §3.4 reports a tillage main effect at P < 0.01 across the factorial trial.
  snapshot_sha256: eb3df8dc04dbdeacb25d8b88861a58fbd3d29dcdfc133c07a22a2552430f9df8
  accessed_at: '2026-12-17T12:04:13.072514Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.still.2017.08.005
  locator: Figure 1c and section 3.2, 126-day cumulative carbon release.
  summary: At 126 days, Figure 1c gives approximately 395 mg CO₂-C/kg soil for retained
    stubble and 244 mg CO₂-C/kg for burnt stubble, both under conventional tillage
    with no added nitrogen. The researchers measured cumulative carbon dioxide released
    by incubated soil. Bars are means ± standard error for three field composites
    per treatment. The day-126 least significant difference was 76 mg/kg. The full
    range for eight treatments was 244–410 mg CO₂-C/kg. The tillage-by-stubble interaction
    had P < 0.001 and the three-way interaction with nitrogen was non-significant.
    Both outcomes are laboratory measurements of soils with a long field-management
    history. The cumulative gas measurement sums carbon dioxide released per kilogram
    of soil. The field flux, individual microbial contributions, and the residence
    times of different carbon pools cannot be read from those measurements.
  snapshot_sha256: 1ceaa4f0f7235c359e849a9b41e31f9f11c9bb2f4ded99cec4a17e2b597f31eb
  accessed_at: '2026-12-17T12:04:13.072514Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T135418Z-kingsthorpe-clay-wheat-irrigation
  locator: Earlier Kingsthorpe irrigation study.
  summary: The Kingsthorpe study measured nitrous oxide in a separate irrigated field.
    Here, the long-term field trial preceded soil collection and ex situ assays in
    2014.
  snapshot_sha256: 2792172dd1ea462896cc4d0199264470527199028353d237fec17f76ba250a30
  accessed_at: '2026-12-17T12:04:13.072514Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/agricultural_land__d3a12788.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hermitage-clay-soil-agricultural-land/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hermitage-clay-soil-agricultural-land/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/hermitage-clay-soil-agricultural-land/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Incubated microbial biomass carbon and CO₂-C release after long-term field
    management of Hermitage clay soil
  outcome: supported
  summary: The Hermitage long-term cropping trial in Queensland, Australia, began
    in 1968. Its surface Vertisol contained 63% clay (standard error 1.2 percentage
    points, Table 1). Conventional tillage and no tillage, retained and burnt crop
    stubble, and annual urea nitrogen at 0 or 90 kg N/ha were crossed in four randomized
    field blocks. In early May 2014, the investigators sampled three field plots per
    treatment. Each of 24 plot composites combined 12–15 cores from 0–10 cm. They
    incubated the processed soil under common laboratory conditions. Cores, incubation
    subsamples and assay dates share their field plot of origin. After ten days of
    incubation, soil from conventionally tilled plots had microbial biomass C of 304.1
    mg C/kg soil, compared with 232.7 mg C/kg for no tillage, with stubble burnt and
    no urea nitrogen in both arms (Table 4). Microbial biomass C was estimated by
    fumigation–extraction. The day-ten least significant difference was 44.8 mg/kg.
    Results §3.4 reports a tillage main effect at P < 0.01 across the factorial trial.
    At 126 days, Figure 1c gives approximately 395 mg CO₂-C/kg soil for retained stubble
    and 244 mg CO₂-C/kg for burnt stubble, both under conventional tillage with no
    added nitrogen. The researchers measured cumulative carbon dioxide released by
    incubated soil. Bars are means ± standard error for three field composites per
    treatment. The day-126 least significant difference was 76 mg/kg. The full range
    for eight treatments was 244–410 mg CO₂-C/kg. The tillage-by-stubble interaction
    had P < 0.001 and the three-way interaction with nitrogen was non-significant.
    Both outcomes are laboratory measurements of soils with a long field-management
    history. The cumulative gas measurement sums carbon dioxide released per kilogram
    of soil. The field flux, individual microbial contributions, and the residence
    times of different carbon pools cannot be read from those measurements.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: hermitage-clay-soil-agricultural-land
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The clay-soil agricultural land record lacks the Hermitage field-management
    and incubation study
  description: Among plots with burnt stubble and no added nitrogen, conventionally
    tilled soil had higher microbial biomass carbon than no-till soil after ten days
    of incubation. In conventionally tilled plots with no added nitrogen, soil from
    the stubble-retention treatment released more CO₂-C during 126 days of incubation
    than soil from burnt-stubble plots.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the Hermitage field design and the two incubated carbon measurements
    of the sampled clay soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Retain the 11 organism assertions and both earlier field graphs.
  - Keep the field block count and per-plot core compositing distinct from laboratory
    sampling dates.
  - Retain the matched comparisons and separate the field treatments from each laboratory
    outcome.
  - Preserve the units, day-126 statistical result and the reported null three-way
    interaction.
  target_ids:
  - habitatmech:GOLD.9f684e44fb
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__d3a12788.yaml
    role: Authoritative study graph
limitations:
- In early May 2014, the investigators sampled three field plots per treatment. Each
  of 24 plot composites combined 12–15 cores from 0–10 cm. They incubated the processed
  soil under common laboratory conditions. Cores, incubation subsamples and assay
  dates share their field plot of origin.
- Both outcomes are laboratory measurements of soils with a long field-management
  history. The cumulative gas measurement sums carbon dioxide released per kilogram
  of soil. The field flux, individual microbial contributions, and the residence times
  of different carbon pools cannot be read from those measurements.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T135418Z-kingsthorpe-clay-wheat-irrigation
  relationship: The Kingsthorpe study measured nitrous oxide in a separate irrigated
    field. Here, the long-term field trial preceded soil collection and ex situ assays
    in 2014.
```
