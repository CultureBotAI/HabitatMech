# Review warming responses in mineral soil from Jaun pasture

- Review: 20261217T142636Z-jaun-pasture-mineral-soil-warming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T14:24:58.909949Z
- Finished UTC: 2026-12-17T14:26:36.704869Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In unamended Jaun pasture soil, warmer incubation increased cumulative respiration. The lipid biomass contrast between the coolest and warmest soils changed direction between days 168 and 359.

## Scope And Provenance

Assess the temperature response of the unamended pasture mineral soil using the original panels and archived sampling units.

Selection: GOLD ecosystem node 8079 attests Environmental &gt; Terrestrial &gt; Soil &gt; Pasture &gt; Mineral soil. The curated definition specifies the soil beneath the pasture root mat and turf. The source inventory has one node and zero organisms. The frozen BioSample and environmental-triad tables have no keyed rows. The previous studies treat Johnstown Castle carbon additions and Ruakura field loosening.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ebcabb24423fd8e1c25f450078247da9f20c9774.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.debc272058 | data/habitats/terrestrial/mineral_soil__e91dd415.yaml | generated | pasture mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.debc272058 | The native validation passed. |

## Scientific And Domain Assessments

### Temperature effects on respiration and lipid biomass markers in Jaun pasture mineral soil

evidence: supported. Targets: habitatmech:GOLD.debc272058.

In July 2020 Püntener and colleagues removed the upper 5 cm of densely rooted pasture turf near Jaun, Switzerland, and sampled 5–10 cm mineral soil beneath it. This pasture had persisted for at least approximately 160 years. All sampled pasture soil came from one approximately 1 m² area. Roots were removed, the soil was homogenized and the material was stored for ten months. The investigators incubated the homogenized pasture mineral soil at constant temperatures of 12.5, 16.5 or 20.5 °C. The selected comparison uses only jars without added litter. Conductivity measurements from successive carbon dioxide traps supplied the estimates of cumulative CO₂–C. The authors describe a 360-day incubation, with day 359 recorded for the final sampling in supplementary Table S1 and both deposited workbooks. At the final sampling the pasture circles in Fig. 1a show approximately 1.1, 4.3 and 7.7 g cumulative CO₂–C per kg soil at 12.5, 16.5 and 20.5 °C, respectively. The figure shows means and SE. The investigators’ workbook contains seven distinct pasture control jars per temperature at day zero and two nonmissing final measurements per temperature. The reported temperature tests (P &lt; 0.001 for each warmer regime versus 12.5 °C) include both the pasture and forest soils. In the no-litter pasture soil at 12.5 versus 20.5 °C, the summed microbial lipid marker concentrations in Fig. 5b were about 380 versus 225 µg per g dry soil on day 168. On day 359 the corresponding plotted concentrations were about 230 versus 305 µg per g. These estimates use the full heights of the stacked phospholipid fatty acid groups. The investigators’ archive contains one lipid analysis per temperature at day 168 and two at day 359. The panel provides no interval or pairwise significance test. The results concern laboratory responses of soil from one pasture collection. The two outcomes used separate measurement schedules. Concentrations of grouped phospholipid fatty acid markers estimate community biomass and do not enumerate cells. The plotted sum uses the authors’ marker groups. The archive’s worksheet Sum includes a different group of columns. The general warming percentages in the abstract do not quantify the endpoint contrast for the unamended pasture jars.

## Findings

### F1: Pasture mineral soil lacks the measured Jaun respiration and lipid marker responses to temperature

minor / open / confirmed; issue key: jaun-pasture-mineral-soil-warming.

In unamended Jaun pasture soil, warmer incubation increased cumulative respiration. The lipid biomass contrast between the coolest and warmest soils changed direction between days 168 and 359.

## Recommended Actions And Acceptance Checks

### ACT1

Add the sampled mineral soil, incubation temperatures and measured cumulative carbon dioxide and microbial lipid endpoints.

- Preserve the existing two studies and their prior review.
- Retain the turf removal, one field patch, storage and jar counts.
- Give both lipid dates, the actual marker scale and the scope of the temperature tests.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.debc272058; GOLD pasture mineral soil path and native definition. | supports | GOLD ecosystem node 8079 attests Environmental &gt; Terrestrial &gt; Soil &gt; Pasture &gt; Mineral soil. The curated definition specifies the soil beneath the pasture root mat and turf. The source inventory has one node and zero organisms. The frozen BioSample and environmental-triad tables have no keyed rows. The previous studies treat Johnstown Castle carbon additions and Ruakura field loosening. |
| E2 | https://doi.org/10.5194/soil-12-599-2026; Methods §§2.1–2.3 and S1 sampling schedule. | supports | In July 2020 Püntener and colleagues removed the upper 5 cm of densely rooted pasture turf near Jaun, Switzerland, and sampled 5–10 cm mineral soil beneath it. This pasture had persisted for at least approximately 160 years. All sampled pasture soil came from one approximately 1 m² area. Roots were removed, the soil was homogenized and the material was stored for ten months. The investigators incubated the homogenized pasture mineral soil at constant temperatures of 12.5, 16.5 or 20.5 °C. The selected comparison uses only jars without added litter. Conductivity measurements from successive carbon dioxide traps supplied the estimates of cumulative CO₂–C. The authors describe a 360-day incubation, with day 359 recorded for the final sampling in supplementary Table S1 and both deposited workbooks. |
| E3 | https://doi.org/10.5194/soil-12-599-2026; Figures 1a, 5b, Results §§3.1 and 3.4, with data archive 10.5281/zenodo.20094476. | supports | At the final sampling the pasture circles in Fig. 1a show approximately 1.1, 4.3 and 7.7 g cumulative CO₂–C per kg soil at 12.5, 16.5 and 20.5 °C, respectively. The figure shows means and SE. The investigators’ workbook contains seven distinct pasture control jars per temperature at day zero and two nonmissing final measurements per temperature. The reported temperature tests (P &lt; 0.001 for each warmer regime versus 12.5 °C) include both the pasture and forest soils. In the no-litter pasture soil at 12.5 versus 20.5 °C, the summed microbial lipid marker concentrations in Fig. 5b were about 380 versus 225 µg per g dry soil on day 168. On day 359 the corresponding plotted concentrations were about 230 versus 305 µg per g. These estimates use the full heights of the stacked phospholipid fatty acid groups. The investigators’ archive contains one lipid analysis per temperature at day 168 and two at day 359. The panel provides no interval or pairwise significance test. |
| E4 | 20261215T222708Z-ruakura-pasture-soil-macroporosity; Ruakura pasture macroporosity review. | supports | The earlier Ruakura review and field compaction study followed the Johnstown Castle carbon-addition experiment. |

## Limits And Additional Notes

- The results concern laboratory responses of soil from one pasture collection. The two outcomes used separate measurement schedules. Concentrations of grouped phospholipid fatty acid markers estimate community biomass and do not enumerate cells. The plotted sum uses the authors’ marker groups. The archive’s worksheet Sum includes a different group of columns. The general warming percentages in the abstract do not quantify the endpoint contrast for the unamended pasture jars.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T142636Z-jaun-pasture-mineral-soil-warming
kind: record
repository: CultureBotAI/HabitatMech
title: Review warming responses in mineral soil from Jaun pasture
started_at: '2026-12-17T14:24:58.909949Z'
finished_at: '2026-12-17T14:26:36.704869Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the two original panels, their units and sample-specific
    denominators against the deposited tables. A second reader independently checked
    the main contrasts and the reversal at the final lipid harvest.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In unamended Jaun pasture soil, warmer incubation increased cumulative respiration.
  The lipid biomass contrast between the coolest and warmest soils changed direction
  between days 168 and 359.
source:
  git_revision: ebcabb24423fd8e1c25f450078247da9f20c9774
  state: git_commit
  inputs:
  - path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    sha256: 2704c625533d05676da529c0ec1cc8636fc12d58add8cb14a009f74142afeb31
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
  - path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
    sha256: 482f2af463fccf8b31700adc9aaaada3489360d7ced4e1ee1416550706edb302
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
  - path: reviews/structured/20261215T222708Z-ruakura-pasture-soil-macroporosity/review.yaml
    sha256: 462abfb7e3d0f1c94e566fa2c9784233759c647606f2727ca5bd72985909bfb3
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.debc272058
  label: pasture mineral soil
  path: data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
scope:
  description: Assess the temperature response of the unamended pasture mineral soil
    using the original panels and archived sampling units.
  selection: GOLD ecosystem node 8079 attests Environmental > Terrestrial > Soil >
    Pasture > Mineral soil. The curated definition specifies the soil beneath the
    pasture root mat and turf. The source inventory has one node and zero organisms.
    The frozen BioSample and environmental-triad tables have no keyed rows. The previous
    studies treat Johnstown Castle carbon additions and Ruakura field loosening.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.debc272058
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.debc272058
  locator: GOLD pasture mineral soil path and native definition.
  summary: GOLD ecosystem node 8079 attests Environmental > Terrestrial > Soil > Pasture
    > Mineral soil. The curated definition specifies the soil beneath the pasture
    root mat and turf. The source inventory has one node and zero organisms. The frozen
    BioSample and environmental-triad tables have no keyed rows. The previous studies
    treat Johnstown Castle carbon additions and Ruakura field loosening.
  snapshot_sha256: 482f2af463fccf8b31700adc9aaaada3489360d7ced4e1ee1416550706edb302
  accessed_at: '2026-12-17T14:26:36.704869Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.5194/soil-12-599-2026
  locator: Methods §§2.1–2.3 and S1 sampling schedule.
  summary: In July 2020 Püntener and colleagues removed the upper 5 cm of densely
    rooted pasture turf near Jaun, Switzerland, and sampled 5–10 cm mineral soil beneath
    it. This pasture had persisted for at least approximately 160 years. All sampled
    pasture soil came from one approximately 1 m² area. Roots were removed, the soil
    was homogenized and the material was stored for ten months. The investigators
    incubated the homogenized pasture mineral soil at constant temperatures of 12.5,
    16.5 or 20.5 °C. The selected comparison uses only jars without added litter.
    Conductivity measurements from successive carbon dioxide traps supplied the estimates
    of cumulative CO₂–C. The authors describe a 360-day incubation, with day 359 recorded
    for the final sampling in supplementary Table S1 and both deposited workbooks.
  snapshot_sha256: 25976838b619a8c39347aea87574cb85961175cddaaccac7e4a9540b0540ed90
  accessed_at: '2026-12-17T14:26:36.704869Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/soil-12-599-2026
  locator: Figures 1a, 5b, Results §§3.1 and 3.4, with data archive 10.5281/zenodo.20094476.
  summary: At the final sampling the pasture circles in Fig. 1a show approximately
    1.1, 4.3 and 7.7 g cumulative CO₂–C per kg soil at 12.5, 16.5 and 20.5 °C, respectively.
    The figure shows means and SE. The investigators’ workbook contains seven distinct
    pasture control jars per temperature at day zero and two nonmissing final measurements
    per temperature. The reported temperature tests (P < 0.001 for each warmer regime
    versus 12.5 °C) include both the pasture and forest soils. In the no-litter pasture
    soil at 12.5 versus 20.5 °C, the summed microbial lipid marker concentrations
    in Fig. 5b were about 380 versus 225 µg per g dry soil on day 168. On day 359
    the corresponding plotted concentrations were about 230 versus 305 µg per g. These
    estimates use the full heights of the stacked phospholipid fatty acid groups.
    The investigators’ archive contains one lipid analysis per temperature at day
    168 and two at day 359. The panel provides no interval or pairwise significance
    test.
  snapshot_sha256: f865893ce021218c277ad9a0cdacb7887cbf45f284c4860e1b05ff502a881620
  accessed_at: '2026-12-17T14:26:36.704869Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261215T222708Z-ruakura-pasture-soil-macroporosity
  locator: Ruakura pasture macroporosity review.
  summary: The earlier Ruakura review and field compaction study followed the Johnstown
    Castle carbon-addition experiment.
  snapshot_sha256: 462abfb7e3d0f1c94e566fa2c9784233759c647606f2727ca5bd72985909bfb3
  accessed_at: '2026-12-17T14:26:36.704869Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/mineral_soil__e91dd415.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jaun-pasture-mineral-soil-warming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jaun-pasture-mineral-soil-warming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/jaun-pasture-mineral-soil-warming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.debc272058
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Temperature effects on respiration and lipid biomass markers in Jaun pasture
    mineral soil
  outcome: supported
  summary: In July 2020 Püntener and colleagues removed the upper 5 cm of densely
    rooted pasture turf near Jaun, Switzerland, and sampled 5–10 cm mineral soil beneath
    it. This pasture had persisted for at least approximately 160 years. All sampled
    pasture soil came from one approximately 1 m² area. Roots were removed, the soil
    was homogenized and the material was stored for ten months. The investigators
    incubated the homogenized pasture mineral soil at constant temperatures of 12.5,
    16.5 or 20.5 °C. The selected comparison uses only jars without added litter.
    Conductivity measurements from successive carbon dioxide traps supplied the estimates
    of cumulative CO₂–C. The authors describe a 360-day incubation, with day 359 recorded
    for the final sampling in supplementary Table S1 and both deposited workbooks.
    At the final sampling the pasture circles in Fig. 1a show approximately 1.1, 4.3
    and 7.7 g cumulative CO₂–C per kg soil at 12.5, 16.5 and 20.5 °C, respectively.
    The figure shows means and SE. The investigators’ workbook contains seven distinct
    pasture control jars per temperature at day zero and two nonmissing final measurements
    per temperature. The reported temperature tests (P < 0.001 for each warmer regime
    versus 12.5 °C) include both the pasture and forest soils. In the no-litter pasture
    soil at 12.5 versus 20.5 °C, the summed microbial lipid marker concentrations
    in Fig. 5b were about 380 versus 225 µg per g dry soil on day 168. On day 359
    the corresponding plotted concentrations were about 230 versus 305 µg per g. These
    estimates use the full heights of the stacked phospholipid fatty acid groups.
    The investigators’ archive contains one lipid analysis per temperature at day
    168 and two at day 359. The panel provides no interval or pairwise significance
    test. The results concern laboratory responses of soil from one pasture collection.
    The two outcomes used separate measurement schedules. Concentrations of grouped
    phospholipid fatty acid markers estimate community biomass and do not enumerate
    cells. The plotted sum uses the authors’ marker groups. The archive’s worksheet
    Sum includes a different group of columns. The general warming percentages in
    the abstract do not quantify the endpoint contrast for the unamended pasture jars.
  target_ids:
  - habitatmech:GOLD.debc272058
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: jaun-pasture-mineral-soil-warming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Pasture mineral soil lacks the measured Jaun respiration and lipid marker
    responses to temperature
  description: In unamended Jaun pasture soil, warmer incubation increased cumulative
    respiration. The lipid biomass contrast between the coolest and warmest soils
    changed direction between days 168 and 359.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.debc272058
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the sampled mineral soil, incubation temperatures and measured
    cumulative carbon dioxide and microbial lipid endpoints.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing two studies and their prior review.
  - Retain the turf removal, one field patch, storage and jar counts.
  - Give both lipid dates, the actual marker scale and the scope of the temperature
    tests.
  target_ids:
  - habitatmech:GOLD.debc272058
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__e91dd415.yaml
    role: Authoritative study graph
limitations:
- The results concern laboratory responses of soil from one pasture collection. The
  two outcomes used separate measurement schedules. Concentrations of grouped phospholipid
  fatty acid markers estimate community biomass and do not enumerate cells. The plotted
  sum uses the authors’ marker groups. The archive’s worksheet Sum includes a different
  group of columns. The general warming percentages in the abstract do not quantify
  the endpoint contrast for the unamended pasture jars.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261215T222708Z-ruakura-pasture-soil-macroporosity
  relationship: The earlier Ruakura review and field compaction study followed the
    Johnstown Castle carbon-addition experiment.
```
