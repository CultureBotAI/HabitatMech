# Review carbon partitioning in the Trocha Unión 5 forest-floor soil

- Review: 20261217T154833Z-kosnipata-tropical-forest-organic-soil-priming
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T15:44:53.799261Z
- Finished UTC: 2026-12-17T15:48:33.093263Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

In organic soil collected at Trocha Unión 5, glycine produced a larger estimated seven-day increase in native carbon mineralization than hemicellulose. Similar amounts of carbon from the two added substrates were respired. Contains data supplied by UK Centre for Ecology &amp; Hydrology. © UK Centre for Ecology &amp; Hydrology. Investigator dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd.

## Scope And Provenance

Review a seven-day comparison of native and added substrate carbon release in the organic soil of one Peruvian montane forest.

Selection: GOLD 6017 attests the tropical forest O horizon as the organic soil layer. The source path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; O horizon/Organic layer, and the sole parent is ENVO:03600030. The forest-floor organic layer in this separate Peruvian field collection matches the native material definition.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 86fe677895d0a106a672bf3fb15d035212cb2974.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.1683146938 | The native validation passed. |

## Scientific And Domain Assessments

### Carbon released from added substrates and native organic matter in Peruvian forest-floor soil

evidence: supported. Targets: habitatmech:GOLD.1683146938.

In January 2012, Whitaker and colleagues sampled the full organic soil layer from five randomly located 40 × 40 cm subplots within a 1 ha forest plot at Trocha Unión 5 in the Peruvian Andes (TRU-05, 2,520 m). The layer depth reported for this location was 13.6 cm. It was one of ten forest locations in the study. Each of the five subplot soils supplied portions for matched glycine, hemicellulose and water-only treatments. The authors measured CO₂ and its carbon isotope composition at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was reconstructed from fitted per-bottle respiration trajectories. The added substrates supplied equal mass of carbon and glycine also supplied nitrogen. At Trocha Unión 5, cumulative CO₂–C release from the water controls averaged 86.28 ± 9.28 at 24 hours and 517.88 ± 64.75 µg C g⁻¹ dry soil at 168 hours (recalculated mean ± SE across the same five subplot soils, Basal24 and Basal168). At day seven the estimated substrate-derived CO₂–C averaged 295.93 ± 29.34 for glycine and 308.33 ± 44.35 µg C g⁻¹ dry soil for hemicellulose (Subs168, mean ± SE, five subplot replicates). The authors used the CO₂ isotope ratio to partition added substrate C from native C. At 24 hours, the additional native C respired from glycine and hemicellulose soil portions averaged +98.35 ± 9.79 and −20.43 ± 5.00 µg C g⁻¹ dry soil. At 168 hours the corresponding estimates were +663.01 ± 59.55 and +19.85 ± 21.43 (Prime24 and Prime168, mean ± SE, five subplots). Positive values indicate additional native C release relative to the water control. The small positive 168-hour hemicellulose estimate has SE greater than its mean. Primed C is total C respired in the amended portion minus control respiration and isotope-attributed substrate respiration. Table 4 tests the soil × substrate × time interaction across the entire experiment (primed C, F = 2.14, P &lt; 0.0001; substrate-derived C, F = 0.94, P = 0.604). The site-specific values are descriptive. The experiment leaves the physical and biological pools supplying the native increment unresolved. The earlier Hawaiian nitrogen-transformation and Ecuadorian organic-layer phosphorus-stock studies remain intact. The later native follow-up resolved the Ecuador phosphorus finding (F7).

## Findings

### F1: The tropical forest O horizon lacks the Trocha Unión organic-soil carbon partitioning experiment

minor / open / confirmed; issue key: kosnipata-tropical-forest-organic-soil-priming.

In organic soil collected at Trocha Unión 5, glycine produced a larger estimated seven-day increase in native carbon mineralization than hemicellulose. Similar amounts of carbon from the two added substrates were respired. Contains data supplied by UK Centre for Ecology &amp; Hydrology. © UK Centre for Ecology &amp; Hydrology. Investigator dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd.

## Recommended Actions And Acceptance Checks

### ACT1

Add the field material, experimental contrast, control respiration and isotope-partitioned carbon release.

- Preserve both earlier studies and the current native source attributes.
- Distinguish the five subplot samples from the other nine study sites.
- Keep the day-seven substrate-derived and additional native carbon terms, control and time-dependent limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.1683146938; GOLD node 6017, organic soil material and earlier studies. | supports | GOLD 6017 attests the tropical forest O horizon as the organic soil layer. The source path is Environmental &gt; Terrestrial &gt; Soil &gt; Tropical forest &gt; O horizon/Organic layer, and the sole parent is ENVO:03600030. The forest-floor organic layer in this separate Peruvian field collection matches the native material definition. |
| E2 | https://doi.org/10.3389/fmicb.2014.00720; Methods, Tables 1–2 and 4, Figures 1–3. | supports | In January 2012, Whitaker and colleagues sampled the full organic soil layer from five randomly located 40 × 40 cm subplots within a 1 ha forest plot at Trocha Unión 5 in the Peruvian Andes (TRU-05, 2,520 m). The layer depth reported for this location was 13.6 cm. It was one of ten forest locations in the study. Each of the five subplot soils supplied portions for matched glycine, hemicellulose and water-only treatments. The authors measured CO₂ and its carbon isotope composition at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was reconstructed from fitted per-bottle respiration trajectories. The added substrates supplied equal mass of carbon and glycine also supplied nitrogen. Primed C is total C respired in the amended portion minus control respiration and isotope-attributed substrate respiration. Table 4 tests the soil × substrate × time interaction across the entire experiment (primed C, F = 2.14, P &lt; 0.0001; substrate-derived C, F = 0.94, P = 0.604). The site-specific values are descriptive. The experiment leaves the physical and biological pools supplying the native increment unresolved. |
| E3 | https://doi.org/10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd; 13C_Peru_fluxes.csv, TRU-05 replicates 1–5 and matched water-control, glycine and hemicellulose entries. | supports | At Trocha Unión 5, cumulative CO₂–C release from the water controls averaged 86.28 ± 9.28 at 24 hours and 517.88 ± 64.75 µg C g⁻¹ dry soil at 168 hours (recalculated mean ± SE across the same five subplot soils, Basal24 and Basal168). At day seven the estimated substrate-derived CO₂–C averaged 295.93 ± 29.34 for glycine and 308.33 ± 44.35 µg C g⁻¹ dry soil for hemicellulose (Subs168, mean ± SE, five subplot replicates). The authors used the CO₂ isotope ratio to partition added substrate C from native C. At 24 hours, the additional native C respired from glycine and hemicellulose soil portions averaged +98.35 ± 9.79 and −20.43 ± 5.00 µg C g⁻¹ dry soil. At 168 hours the corresponding estimates were +663.01 ± 59.55 and +19.85 ± 21.43 (Prime24 and Prime168, mean ± SE, five subplots). Positive values indicate additional native C release relative to the water control. The small positive 168-hour hemicellulose estimate has SE greater than its mean. Contains data supplied by UK Centre for Ecology &amp; Hydrology. © UK Centre for Ecology &amp; Hydrology. Investigator dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd. |
| E4 | 20261216T050457Z-andean-organic-horizon-phosphorus; Previous Ecuador field phosphorus-stock study. | supports | The earlier Hawaiian nitrogen-transformation and Ecuadorian organic-layer phosphorus-stock studies remain intact. The later native follow-up resolved the Ecuador phosphorus finding (F7). |

## Limits And Additional Notes

- Primed C is total C respired in the amended portion minus control respiration and isotope-attributed substrate respiration. Table 4 tests the soil × substrate × time interaction across the entire experiment (primed C, F = 2.14, P &lt; 0.0001; substrate-derived C, F = 0.94, P = 0.604). The site-specific values are descriptive. The experiment leaves the physical and biological pools supplying the native increment unresolved.
- Each of the five subplot soils supplied portions for matched glycine, hemicellulose and water-only treatments. The authors measured CO₂ and its carbon isotope composition at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was reconstructed from fitted per-bottle respiration trajectories. The added substrates supplied equal mass of carbon and glycine also supplied nitrogen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T154833Z-kosnipata-tropical-forest-organic-soil-priming
kind: record
repository: CultureBotAI/HabitatMech
title: Review carbon partitioning in the Trocha Unión 5 forest-floor soil
started_at: '2026-12-17T15:44:53.799261Z'
finished_at: '2026-12-17T15:48:33.093263Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the investigators’ article, archive metadata, sample
    identifiers, respiration columns and units. The original data archive contains
    checksums for each of the three CSV files. Five complete subplot records per treatment
    reproduce the selected means and sample standard errors. A second reader independently
    reproduced both day-seven carbon fractions in both treatments and confirmed the
    field sampling and statistical interpretations.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: In organic soil collected at Trocha Unión 5, glycine produced a larger estimated
  seven-day increase in native carbon mineralization than hemicellulose. Similar amounts
  of carbon from the two added substrates were respired. Contains data supplied by
  UK Centre for Ecology & Hydrology. © UK Centre for Ecology & Hydrology. Investigator
  dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd.
source:
  git_revision: 86fe677895d0a106a672bf3fb15d035212cb2974
  state: git_commit
  inputs:
  - path: curation/causal_graphs/o_horizon_organic_layer.yaml
    sha256: 5026fa31cc2a5dd5332a76e869f62b60fa186a5a884058f9b98f48a6d8409aaf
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
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: ffc5ad8416f173cbea90824133575f41df9fe70b3ad514bc86fb5a896f886640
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
  - path: reviews/structured/20261216T050457Z-andean-organic-horizon-phosphorus/review.yaml
    sha256: e920152ed41d2157b86ad6de33ebbc20115b4a51e9d357bba96c2a740ff6960b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
scope:
  description: Review a seven-day comparison of native and added substrate carbon
    release in the organic soil of one Peruvian montane forest.
  selection: GOLD 6017 attests the tropical forest O horizon as the organic soil layer.
    The source path is Environmental > Terrestrial > Soil > Tropical forest > O horizon/Organic
    layer, and the sole parent is ENVO:03600030. The forest-floor organic layer in
    this separate Peruvian field collection matches the native material definition.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.1683146938
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.1683146938
  locator: GOLD node 6017, organic soil material and earlier studies.
  summary: GOLD 6017 attests the tropical forest O horizon as the organic soil layer.
    The source path is Environmental > Terrestrial > Soil > Tropical forest > O horizon/Organic
    layer, and the sole parent is ENVO:03600030. The forest-floor organic layer in
    this separate Peruvian field collection matches the native material definition.
  snapshot_sha256: ffc5ad8416f173cbea90824133575f41df9fe70b3ad514bc86fb5a896f886640
  accessed_at: '2026-12-17T15:48:33.093263Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2014.00720
  locator: Methods, Tables 1–2 and 4, Figures 1–3.
  summary: In January 2012, Whitaker and colleagues sampled the full organic soil
    layer from five randomly located 40 × 40 cm subplots within a 1 ha forest plot
    at Trocha Unión 5 in the Peruvian Andes (TRU-05, 2,520 m). The layer depth reported
    for this location was 13.6 cm. It was one of ten forest locations in the study.
    Each of the five subplot soils supplied portions for matched glycine, hemicellulose
    and water-only treatments. The authors measured CO₂ and its carbon isotope composition
    at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was
    reconstructed from fitted per-bottle respiration trajectories. The added substrates
    supplied equal mass of carbon and glycine also supplied nitrogen. Primed C is
    total C respired in the amended portion minus control respiration and isotope-attributed
    substrate respiration. Table 4 tests the soil × substrate × time interaction across
    the entire experiment (primed C, F = 2.14, P < 0.0001; substrate-derived C, F
    = 0.94, P = 0.604). The site-specific values are descriptive. The experiment leaves
    the physical and biological pools supplying the native increment unresolved.
  snapshot_sha256: 17e3f1f62a6a4daed3380f63d40513de822ffcb9ee019d872cd5e6707671881a
  accessed_at: '2026-12-17T15:48:33.093263Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd
  locator: 13C_Peru_fluxes.csv, TRU-05 replicates 1–5 and matched water-control, glycine
    and hemicellulose entries.
  summary: At Trocha Unión 5, cumulative CO₂–C release from the water controls averaged
    86.28 ± 9.28 at 24 hours and 517.88 ± 64.75 µg C g⁻¹ dry soil at 168 hours (recalculated
    mean ± SE across the same five subplot soils, Basal24 and Basal168). At day seven
    the estimated substrate-derived CO₂–C averaged 295.93 ± 29.34 for glycine and
    308.33 ± 44.35 µg C g⁻¹ dry soil for hemicellulose (Subs168, mean ± SE, five subplot
    replicates). The authors used the CO₂ isotope ratio to partition added substrate
    C from native C. At 24 hours, the additional native C respired from glycine and
    hemicellulose soil portions averaged +98.35 ± 9.79 and −20.43 ± 5.00 µg C g⁻¹
    dry soil. At 168 hours the corresponding estimates were +663.01 ± 59.55 and +19.85
    ± 21.43 (Prime24 and Prime168, mean ± SE, five subplots). Positive values indicate
    additional native C release relative to the water control. The small positive
    168-hour hemicellulose estimate has SE greater than its mean. Contains data supplied
    by UK Centre for Ecology & Hydrology. © UK Centre for Ecology & Hydrology. Investigator
    dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd.
  snapshot_sha256: 4a0b7c8765b2b0378e981c6bba57573e6a48ca7abac07a780a2d7fe902ece913
  accessed_at: '2026-12-17T15:48:33.093263Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T050457Z-andean-organic-horizon-phosphorus
  locator: Previous Ecuador field phosphorus-stock study.
  summary: The earlier Hawaiian nitrogen-transformation and Ecuadorian organic-layer
    phosphorus-stock studies remain intact. The later native follow-up resolved the
    Ecuador phosphorus finding (F7).
  snapshot_sha256: e920152ed41d2157b86ad6de33ebbc20115b4a51e9d357bba96c2a740ff6960b
  accessed_at: '2026-12-17T15:48:33.093263Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/o_horizon_organic_layer.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kosnipata-tropical-forest-organic-soil-priming/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kosnipata-tropical-forest-organic-soil-priming/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/kosnipata-tropical-forest-organic-soil-priming/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1683146938
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Carbon released from added substrates and native organic matter in Peruvian
    forest-floor soil
  outcome: supported
  summary: In January 2012, Whitaker and colleagues sampled the full organic soil
    layer from five randomly located 40 × 40 cm subplots within a 1 ha forest plot
    at Trocha Unión 5 in the Peruvian Andes (TRU-05, 2,520 m). The layer depth reported
    for this location was 13.6 cm. It was one of ten forest locations in the study.
    Each of the five subplot soils supplied portions for matched glycine, hemicellulose
    and water-only treatments. The authors measured CO₂ and its carbon isotope composition
    at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was
    reconstructed from fitted per-bottle respiration trajectories. The added substrates
    supplied equal mass of carbon and glycine also supplied nitrogen. At Trocha Unión
    5, cumulative CO₂–C release from the water controls averaged 86.28 ± 9.28 at 24
    hours and 517.88 ± 64.75 µg C g⁻¹ dry soil at 168 hours (recalculated mean ± SE
    across the same five subplot soils, Basal24 and Basal168). At day seven the estimated
    substrate-derived CO₂–C averaged 295.93 ± 29.34 for glycine and 308.33 ± 44.35
    µg C g⁻¹ dry soil for hemicellulose (Subs168, mean ± SE, five subplot replicates).
    The authors used the CO₂ isotope ratio to partition added substrate C from native
    C. At 24 hours, the additional native C respired from glycine and hemicellulose
    soil portions averaged +98.35 ± 9.79 and −20.43 ± 5.00 µg C g⁻¹ dry soil. At 168
    hours the corresponding estimates were +663.01 ± 59.55 and +19.85 ± 21.43 (Prime24
    and Prime168, mean ± SE, five subplots). Positive values indicate additional native
    C release relative to the water control. The small positive 168-hour hemicellulose
    estimate has SE greater than its mean. Primed C is total C respired in the amended
    portion minus control respiration and isotope-attributed substrate respiration.
    Table 4 tests the soil × substrate × time interaction across the entire experiment
    (primed C, F = 2.14, P < 0.0001; substrate-derived C, F = 0.94, P = 0.604). The
    site-specific values are descriptive. The experiment leaves the physical and biological
    pools supplying the native increment unresolved. The earlier Hawaiian nitrogen-transformation
    and Ecuadorian organic-layer phosphorus-stock studies remain intact. The later
    native follow-up resolved the Ecuador phosphorus finding (F7).
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: kosnipata-tropical-forest-organic-soil-priming
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The tropical forest O horizon lacks the Trocha Unión organic-soil carbon
    partitioning experiment
  description: In organic soil collected at Trocha Unión 5, glycine produced a larger
    estimated seven-day increase in native carbon mineralization than hemicellulose.
    Similar amounts of carbon from the two added substrates were respired. Contains
    data supplied by UK Centre for Ecology & Hydrology. © UK Centre for Ecology &
    Hydrology. Investigator dataset DOI 10.5285/cc264d08-ba89-42f0-a7cf-9c9477e1e2bd.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add the field material, experimental contrast, control respiration
    and isotope-partitioned carbon release.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve both earlier studies and the current native source attributes.
  - Distinguish the five subplot samples from the other nine study sites.
  - Keep the day-seven substrate-derived and additional native carbon terms, control
    and time-dependent limits.
  target_ids:
  - habitatmech:GOLD.1683146938
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative study graph
limitations:
- Primed C is total C respired in the amended portion minus control respiration and
  isotope-attributed substrate respiration. Table 4 tests the soil × substrate × time
  interaction across the entire experiment (primed C, F = 2.14, P < 0.0001; substrate-derived
  C, F = 0.94, P = 0.604). The site-specific values are descriptive. The experiment
  leaves the physical and biological pools supplying the native increment unresolved.
- Each of the five subplot soils supplied portions for matched glycine, hemicellulose
  and water-only treatments. The authors measured CO₂ and its carbon isotope composition
  at 24, 48 and 168 hours in a seven-day laboratory experiment. Carbon release was
  reconstructed from fitted per-bottle respiration trajectories. The added substrates
  supplied equal mass of carbon and glycine also supplied nitrogen.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050457Z-andean-organic-horizon-phosphorus
  relationship: The earlier Hawaiian nitrogen-transformation and Ecuadorian organic-layer
    phosphorus-stock studies remain intact. The later native follow-up resolved the
    Ecuador phosphorus finding (F7).
```
