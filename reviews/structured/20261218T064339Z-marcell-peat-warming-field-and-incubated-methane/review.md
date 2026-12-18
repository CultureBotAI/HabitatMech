# Review the field temperature and laboratory gas endpoints from the S1 bog warming experiment

- Review: 20261218T064339Z-marcell-peat-warming-field-and-incubated-methane
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-18T06:41:45.381352Z
- Finished UTC: 2026-12-18T06:43:39.632047Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 3 and the investigators’ field CSV report net CH₄ flux in µmol CH₄ m⁻² s⁻¹ from 1.2 m collars under an opaque dome. On 18 June 2015, four readings at a deep peat temperature of 1.80 °C averaged 0.01725, and four at 11.95 °C averaged 0.16320 in the same units. The file contains 41 nonmissing readings across ten distinct temperatures that day and provides no plot or collar IDs. The authors fit separate exponential regressions for the snow-free visits. The selected means describe measurements at the two recorded temperatures. At a common 20 °C after thirteen months of field heating, the 20–30 cm samples from the two ambient and two +9 °C plots averaged 0.350 and 0.285 µmol CH₄-C g⁻¹ dry peat d⁻¹ and 14.245 and 17.065 µmol CO₂-C g⁻¹ dry peat d⁻¹. The authors reported no correlation of those rates with earlier field warming across the gradient. The legacy dataset contains 47 numerical plot–depth records out of 50 listed, including ten at 20–30 cm.

## Scope And Provenance

At the S1 bog in Minnesota, ten 12 m plots received five belowground heating targets from ambient to +9 °C in 2.25 °C steps, with two plots per target. The field flux model used each observation’s mean peat temperature from 1 to 2 m below the hollow surface. The deep heating period included September 2014 and June 2015 peat collections, roughly four and thirteen months after heating began. In September 2014 and June 2015 the investigators collected peat at 20–30, 50–75, 100–125, 125–150 and 175–200 cm below hollows in each field plot. Ten-day anaerobic incubations contained peat and porewater from the same plot and depth. Incubation temperatures were within 1 °C of the collection temperature at that depth. The treatment contrast therefore combines field history with the temperature maintained during incubation.

Selection: The frozen GOLD material is bog peat soil. The study used peat collected from the single S1 bog in Minnesota.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 095d6dd3fbbd65fc2d9fec574637b544562e66ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.cdd860b392 | The native validation passed. |

## Scientific And Domain Assessments

### Field warming, net surface methane and carbon dioxide flux and depth-specific peat gas accumulation

graph: concern. Targets: habitatmech:GOLD.cdd860b392.

For 20–30 cm peat, ambient plots 6 and 19 and +9 °C plots 10 and 17 provide two plot values per arm and month. September mean CH₄-C rates were 0.850 and 1.085 µmol C g⁻¹ soil d⁻¹ at local assay temperatures of 12.5 and 16.5 °C. In June the corresponding means were 0.010 and 0.635 with ambient samples at 2 and 4 °C and warmed samples at 12 °C. CO₂-C means were 5.475 and 7.405 in September, then 3.58 and 10.66 in June, in the same units. The P &lt; 0.001 temperature relationships cover the fitted shallow-peat series. The two selected field groups have no reported pairwise P value. In the 175–200 cm interval, September ambient and +9 °C plots averaged 0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C g⁻¹ soil d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair averaged 0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was frozen at both 125–150 and 175–200 cm and lacks a June value. The deep series had 39 and 38 usable plot–depth records in September and June. Figure 4b tested the deep seasonal methane series separately. The reported null over deep peat does not provide a test of either selected depth pair.

## Findings

### F1: One field-treatment node conflates deep field temperature with the local incubation temperature of peat from different depths

minor / open / confirmed; issue key: marcell-peat-warming-field-and-incubated-methane.

The field heating is an experimental treatment. Field fluxes were regressed on measured 1–2 m peat temperature. Incubations used each sample’s local temperature or a common temperature. Availability varies by plot, date and depth. The archived measurements resolve these distinct denominators and include the uncollected frozen samples.

## Recommended Actions And Acceptance Checks

### ACT1

Represent the assigned warming, measured deep peat temperature and near-local incubation conditions separately. Bind the observed surface fluxes and incubation gas rates to their own measured data, sampling counts and statistical comparisons.

- Check original field temperatures, six visit groups and the near-surface and deep incubation contrast.
- Recompute gas rates in the zero and +9 °C plots at the local and common incubation temperatures.
- Preserve the four other bog-peat studies and the original source scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | DOI:10.1038/ncomms13723; Results and Methods, Figures 2–4 and Supplementary Figures 1–3 | supports | At the S1 bog in Minnesota, ten 12 m plots received five belowground heating targets from ambient to +9 °C in 2.25 °C steps, with two plots per target. The field flux model used each observation’s mean peat temperature from 1 to 2 m below the hollow surface. The deep heating period included September 2014 and June 2015 peat collections, roughly four and thirteen months after heating began. In September 2014 and June 2015 the investigators collected peat at 20–30, 50–75, 100–125, 125–150 and 175–200 cm below hollows in each field plot. Ten-day anaerobic incubations contained peat and porewater from the same plot and depth. Incubation temperatures were within 1 °C of the collection temperature at that depth. The treatment contrast therefore combines field history with the temperature maintained during incubation. |
| E2 | DOI:10.3334/CDIAC/spruce.026; Figure 3, Date_sampled, Soil_temp_100_200_cm and CH4_flux | supports | Figure 3 and the investigators’ field CSV report net CH₄ flux in µmol CH₄ m⁻² s⁻¹ from 1.2 m collars under an opaque dome. On 18 June 2015, four readings at a deep peat temperature of 1.80 °C averaged 0.01725, and four at 11.95 °C averaged 0.16320 in the same units. The file contains 41 nonmissing readings across ten distinct temperatures that day and provides no plot or collar IDs. The authors fit separate exponential regressions for the snow-free visits. The selected means describe measurements at the two recorded temperatures. On 8 April 2015 the 18 nonmissing chamber readings cover ten distinct deep peat temperatures. Mean archived CH₄ flux at 2.56 and 10.81 °C was 0.010 and 0.0185 µmol CH₄ m⁻² s⁻¹. The investigators found no significant temperature relationship during the December and April snow- and ice-covered visits. |
| E3 | DOI:10.3334/CDIAC/spruce.026; Supplementary Figure 1, 18 June 2015 field visit | supports | The dark CO₂ flux showed no detectable regression on the mean deep-peat temperature at any of the sampling times. The June 18 source table contains 20 numerical CO₂ fluxes. At 1.80 and 11.95 °C the two readings in each group averaged 4.57 and 3.63 µmol CO₂ m⁻² s⁻¹, respectively. Flux reflects surface exchange over an intact collar. |
| E4 | DOI:10.3334/CDIAC/spruce.026; Figure 4, plots 6, 19, 10 and 17, 25 and 200 cm, September 2014 and June 2015 | supports | For 20–30 cm peat, ambient plots 6 and 19 and +9 °C plots 10 and 17 provide two plot values per arm and month. September mean CH₄-C rates were 0.850 and 1.085 µmol C g⁻¹ soil d⁻¹ at local assay temperatures of 12.5 and 16.5 °C. In June the corresponding means were 0.010 and 0.635 with ambient samples at 2 and 4 °C and warmed samples at 12 °C. CO₂-C means were 5.475 and 7.405 in September, then 3.58 and 10.66 in June, in the same units. The P &lt; 0.001 temperature relationships cover the fitted shallow-peat series. The two selected field groups have no reported pairwise P value. In the 175–200 cm interval, September ambient and +9 °C plots averaged 0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C g⁻¹ soil d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair averaged 0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was frozen at both 125–150 and 175–200 cm and lacks a June value. The deep series had 39 and 38 usable plot–depth records in September and June. Figure 4b tested the deep seasonal methane series separately. The reported null over deep peat does not provide a test of either selected depth pair. |
| E5 | DOI:10.3334/CDIAC/spruce.026; Supplementary Figure 2, 25 and 200 cm and the same four plot IDs | supports | In the 175–200 cm interval, September ambient and +9 °C plots averaged 0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C g⁻¹ soil d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair averaged 0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was frozen at both 125–150 and 175–200 cm and lacks a June value. The deep series had 39 and 38 usable plot–depth records in September and June. Figure 4b tested the deep seasonal methane series separately. The reported null over deep peat does not provide a test of either selected depth pair. |
| E6 | DOI:10.3334/CDIAC/spruce.026; Supplementary Figure 3, plot-level gas rates after incubation at a common temperature | supports | At a common 20 °C after thirteen months of field heating, the 20–30 cm samples from the two ambient and two +9 °C plots averaged 0.350 and 0.285 µmol CH₄-C g⁻¹ dry peat d⁻¹ and 14.245 and 17.065 µmol CO₂-C g⁻¹ dry peat d⁻¹. The authors reported no correlation of those rates with earlier field warming across the gradient. The legacy dataset contains 47 numerical plot–depth records out of 50 listed, including ten at 20–30 cm. |

## Limits And Additional Notes

- The chamber flux integrates net exchange and transport through an intact peat surface. The 10-day peat incubations measure gas accumulation under their assigned conditions. Repeated collar readings and peat depths do not increase the number of independent plots. The experiment provides two field replicates per heating target in one bog.
- The field CH₄ source table supplies measured temperature and visit, without a plot identifier. The selected field means are grouped by recorded temperature.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T064339Z-marcell-peat-warming-field-and-incubated-methane
kind: record
repository: CultureBotAI/HabitatMech
title: Review the field temperature and laboratory gas endpoints from the S1 bog warming
  experiment
started_at: '2026-12-18T06:41:45.381352Z'
finished_at: '2026-12-18T06:43:39.632047Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Read Wilson et al., the linked ORNL supporting-data guide and
    individual source rows. Compared the independent reduction for the two selected
    depth groups with a second reader.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Figure 3 and the investigators’ field CSV report net CH₄ flux in µmol CH₄
  m⁻² s⁻¹ from 1.2 m collars under an opaque dome. On 18 June 2015, four readings
  at a deep peat temperature of 1.80 °C averaged 0.01725, and four at 11.95 °C averaged
  0.16320 in the same units. The file contains 41 nonmissing readings across ten distinct
  temperatures that day and provides no plot or collar IDs. The authors fit separate
  exponential regressions for the snow-free visits. The selected means describe measurements
  at the two recorded temperatures. At a common 20 °C after thirteen months of field
  heating, the 20–30 cm samples from the two ambient and two +9 °C plots averaged
  0.350 and 0.285 µmol CH₄-C g⁻¹ dry peat d⁻¹ and 14.245 and 17.065 µmol CO₂-C g⁻¹
  dry peat d⁻¹. The authors reported no correlation of those rates with earlier field
  warming across the gradient. The legacy dataset contains 47 numerical plot–depth
  records out of 50 listed, including ten at 20–30 cm.
source:
  git_revision: 095d6dd3fbbd65fc2d9fec574637b544562e66ef
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bog_peat_soil.yaml
    sha256: 7e57f41dc07f9468529cbae90568721bb67cad91d577e120a0a81c388c44b52f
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
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: 42affb23cbb39043f3feef3bf725893e5238aa5309329f04b6721128831c5095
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
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: reviews/structured/20261217T222943Z-spruce-bog-peat-warming-and-methane-production/review.yaml
    sha256: 29a50c789765873a5901dc5fc2a3cabdc6ae4b25df0bd8e222b869d2493b78cc
    role: context
  - path: reviews/structured/20261218T033709Z-victor-bog-peat-surface-headspace-carbon-dioxide/review.yaml
    sha256: 7904df8c15b2d314510ce56d34cb6e089af9052b7596a0b26a243653af1d6ea0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.cdd860b392
  label: bog peat soil
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
scope:
  description: At the S1 bog in Minnesota, ten 12 m plots received five belowground
    heating targets from ambient to +9 °C in 2.25 °C steps, with two plots per target.
    The field flux model used each observation’s mean peat temperature from 1 to 2
    m below the hollow surface. The deep heating period included September 2014 and
    June 2015 peat collections, roughly four and thirteen months after heating began.
    In September 2014 and June 2015 the investigators collected peat at 20–30, 50–75,
    100–125, 125–150 and 175–200 cm below hollows in each field plot. Ten-day anaerobic
    incubations contained peat and porewater from the same plot and depth. Incubation
    temperatures were within 1 °C of the collection temperature at that depth. The
    treatment contrast therefore combines field history with the temperature maintained
    during incubation.
  selection: The frozen GOLD material is bog peat soil. The study used peat collected
    from the single S1 bog in Minnesota.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.cdd860b392
evidence:
- evidence_id: E1
  kind: primary_source
  reference: DOI:10.1038/ncomms13723
  locator: Results and Methods, Figures 2–4 and Supplementary Figures 1–3
  summary: At the S1 bog in Minnesota, ten 12 m plots received five belowground heating
    targets from ambient to +9 °C in 2.25 °C steps, with two plots per target. The
    field flux model used each observation’s mean peat temperature from 1 to 2 m below
    the hollow surface. The deep heating period included September 2014 and June 2015
    peat collections, roughly four and thirteen months after heating began. In September
    2014 and June 2015 the investigators collected peat at 20–30, 50–75, 100–125,
    125–150 and 175–200 cm below hollows in each field plot. Ten-day anaerobic incubations
    contained peat and porewater from the same plot and depth. Incubation temperatures
    were within 1 °C of the collection temperature at that depth. The treatment contrast
    therefore combines field history with the temperature maintained during incubation.
  snapshot_sha256: 8aeb7bc81b2a7927f45d1be647215038151bfa074d85627f6d5f89eb9bcbe8b3
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: DOI:10.3334/CDIAC/spruce.026
  locator: Figure 3, Date_sampled, Soil_temp_100_200_cm and CH4_flux
  summary: Figure 3 and the investigators’ field CSV report net CH₄ flux in µmol CH₄
    m⁻² s⁻¹ from 1.2 m collars under an opaque dome. On 18 June 2015, four readings
    at a deep peat temperature of 1.80 °C averaged 0.01725, and four at 11.95 °C averaged
    0.16320 in the same units. The file contains 41 nonmissing readings across ten
    distinct temperatures that day and provides no plot or collar IDs. The authors
    fit separate exponential regressions for the snow-free visits. The selected means
    describe measurements at the two recorded temperatures. On 8 April 2015 the 18
    nonmissing chamber readings cover ten distinct deep peat temperatures. Mean archived
    CH₄ flux at 2.56 and 10.81 °C was 0.010 and 0.0185 µmol CH₄ m⁻² s⁻¹. The investigators
    found no significant temperature relationship during the December and April snow-
    and ice-covered visits.
  snapshot_sha256: 00e0a849296017090857e0fc450e57f91d6d233ed1dc743a034008a5f0d301ad
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: DOI:10.3334/CDIAC/spruce.026
  locator: Supplementary Figure 1, 18 June 2015 field visit
  summary: The dark CO₂ flux showed no detectable regression on the mean deep-peat
    temperature at any of the sampling times. The June 18 source table contains 20
    numerical CO₂ fluxes. At 1.80 and 11.95 °C the two readings in each group averaged
    4.57 and 3.63 µmol CO₂ m⁻² s⁻¹, respectively. Flux reflects surface exchange over
    an intact collar.
  snapshot_sha256: 82f2618199ed95f7e34eca121fe293dff262f0bd5db5a364be6acbf5a17f088e
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3334/CDIAC/spruce.026
  locator: Figure 4, plots 6, 19, 10 and 17, 25 and 200 cm, September 2014 and June
    2015
  summary: For 20–30 cm peat, ambient plots 6 and 19 and +9 °C plots 10 and 17 provide
    two plot values per arm and month. September mean CH₄-C rates were 0.850 and 1.085
    µmol C g⁻¹ soil d⁻¹ at local assay temperatures of 12.5 and 16.5 °C. In June the
    corresponding means were 0.010 and 0.635 with ambient samples at 2 and 4 °C and
    warmed samples at 12 °C. CO₂-C means were 5.475 and 7.405 in September, then 3.58
    and 10.66 in June, in the same units. The P < 0.001 temperature relationships
    cover the fitted shallow-peat series. The two selected field groups have no reported
    pairwise P value. In the 175–200 cm interval, September ambient and +9 °C plots
    averaged 0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C
    g⁻¹ soil d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair
    averaged 0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was
    frozen at both 125–150 and 175–200 cm and lacks a June value. The deep series
    had 39 and 38 usable plot–depth records in September and June. Figure 4b tested
    the deep seasonal methane series separately. The reported null over deep peat
    does not provide a test of either selected depth pair.
  snapshot_sha256: fee6d4e2bc628692f14120463f6d91e571c31cc81dc03b266c78bf3985f388a3
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: DOI:10.3334/CDIAC/spruce.026
  locator: Supplementary Figure 2, 25 and 200 cm and the same four plot IDs
  summary: In the 175–200 cm interval, September ambient and +9 °C plots averaged
    0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C g⁻¹ soil
    d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair averaged
    0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was frozen at
    both 125–150 and 175–200 cm and lacks a June value. The deep series had 39 and
    38 usable plot–depth records in September and June. Figure 4b tested the deep
    seasonal methane series separately. The reported null over deep peat does not
    provide a test of either selected depth pair.
  snapshot_sha256: 9702caee6ff9bb3a1427cbf3247b2f54e99572412cb37d2de9a95bed6ec77123
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: DOI:10.3334/CDIAC/spruce.026
  locator: Supplementary Figure 3, plot-level gas rates after incubation at a common
    temperature
  summary: At a common 20 °C after thirteen months of field heating, the 20–30 cm
    samples from the two ambient and two +9 °C plots averaged 0.350 and 0.285 µmol
    CH₄-C g⁻¹ dry peat d⁻¹ and 14.245 and 17.065 µmol CO₂-C g⁻¹ dry peat d⁻¹. The
    authors reported no correlation of those rates with earlier field warming across
    the gradient. The legacy dataset contains 47 numerical plot–depth records out
    of 50 listed, including ten at 20–30 cm.
  snapshot_sha256: 53f0e1d76f575b21bf8d863bdfd12b26318e4cf6a0dde684bfb141da6e196056
  accessed_at: '2026-12-18T06:43:39.632047Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bog_peat_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-peat-warming-field-and-incubated-methane/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-peat-warming-field-and-incubated-methane/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/marcell-peat-warming-field-and-incubated-methane/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: graph
  topic: Field warming, net surface methane and carbon dioxide flux and depth-specific
    peat gas accumulation
  outcome: concern
  summary: For 20–30 cm peat, ambient plots 6 and 19 and +9 °C plots 10 and 17 provide
    two plot values per arm and month. September mean CH₄-C rates were 0.850 and 1.085
    µmol C g⁻¹ soil d⁻¹ at local assay temperatures of 12.5 and 16.5 °C. In June the
    corresponding means were 0.010 and 0.635 with ambient samples at 2 and 4 °C and
    warmed samples at 12 °C. CO₂-C means were 5.475 and 7.405 in September, then 3.58
    and 10.66 in June, in the same units. The P < 0.001 temperature relationships
    cover the fitted shallow-peat series. The two selected field groups have no reported
    pairwise P value. In the 175–200 cm interval, September ambient and +9 °C plots
    averaged 0.130 and 0.215 µmol CH₄-C g⁻¹ soil d⁻¹, and 3.645 and 5.840 µmol CO₂-C
    g⁻¹ soil d⁻¹. For June, ambient plot 6 supplied 0.010 and 0.510; the +9 °C pair
    averaged 0.010 and 0.715 for CH₄-C and CO₂-C respectively. Ambient plot 19 was
    frozen at both 125–150 and 175–200 cm and lacks a June value. The deep series
    had 39 and 38 usable plot–depth records in September and June. Figure 4b tested
    the deep seasonal methane series separately. The reported null over deep peat
    does not provide a test of either selected depth pair.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
findings:
- finding_id: F1
  issue_key: marcell-peat-warming-field-and-incubated-methane
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: One field-treatment node conflates deep field temperature with the local
    incubation temperature of peat from different depths
  description: The field heating is an experimental treatment. Field fluxes were regressed
    on measured 1–2 m peat temperature. Incubations used each sample’s local temperature
    or a common temperature. Availability varies by plot, date and depth. The archived
    measurements resolve these distinct denominators and include the uncollected frozen
    samples.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Represent the assigned warming, measured deep peat temperature and
    near-local incubation conditions separately. Bind the observed surface fluxes
    and incubation gas rates to their own measured data, sampling counts and statistical
    comparisons.
  finding_ids:
  - F1
  acceptance_checks:
  - Check original field temperatures, six visit groups and the near-surface and deep
    incubation contrast.
  - Recompute gas rates in the zero and +9 °C plots at the local and common incubation
    temperatures.
  - Preserve the four other bog-peat studies and the original source scope.
  target_ids:
  - habitatmech:GOLD.cdd860b392
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Authoritative study graph
limitations:
- The chamber flux integrates net exchange and transport through an intact peat surface.
  The 10-day peat incubations measure gas accumulation under their assigned conditions.
  Repeated collar readings and peat depths do not increase the number of independent
  plots. The experiment provides two field replicates per heating target in one bog.
- The field CH₄ source table supplies measured temperature and visit, without a plot
  identifier. The selected field means are grouped by recorded temperature.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261217T222943Z-spruce-bog-peat-warming-and-methane-production
  relationship: Uses the deposited measurements from this same bog study to distinguish
    the field and incubation temperatures and verify the actual numbers of plots.
```
