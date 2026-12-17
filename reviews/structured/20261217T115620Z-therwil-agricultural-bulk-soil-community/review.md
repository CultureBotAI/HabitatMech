# Review field rain exclusion and whole-community responses in agricultural bulk soil

- Review: 20261217T115620Z-therwil-agricultural-bulk-soil-community
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-17T11:50:55.600333Z
- Finished UTC: 2026-12-17T11:56:20.897040Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Under complete spring and summer rain exclusion, between-row wheat soil was drier and its fungal community composition differed from rainfed controls. The corresponding growing-season test for prokaryotic composition was non-significant.

## Scope And Provenance

Assess the field soil-water measurement and composition of the two communities in inter-row samples.

Selection: The native GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Agricultural land &gt; Bulk soil reports 96 organism assertions. Between-row sampling in wheat plots provided a physical bulk-soil compartment distinct from samples of adhering soil and roots. Two earlier graphs concern mineral nitrogen and the Highfield grass-to-arable soil aggregate comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7b3ef59697f83c279250f54e3788bfac193fffa7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.041f853bab | data/habitats/terrestrial/bulk_soil__e5568696.yaml | generated | agricultural bulk soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.041f853bab | The native validation passed. |

## Scientific And Domain Assessments

### Rain exclusion and microbial community composition in agricultural bulk soil at Therwil

evidence: supported. Targets: habitatmech:GOLD.041f853bab.

Kost and colleagues paired rainfed and rain-sheltered subplots on opposite sides of winter-wheat plots at the DOK long-term trial in Therwil, Switzerland. There were four replicate plots in each of three farming systems and two water regimes, for 24 subplots. The shelters were installed in November 2021 and received limited watering over winter. From 1 April through 14 July 2022, the sheltered subplots received no rain or irrigation. Both arms received 36 mm of water after harvest and shelter removal. At stem elongation, flowering and grain ripening, the researchers collected three soil cores per subplot between wheat rows, to 15 cm depth. Roots and their adhering soil were sampled separately. The same plots were observed over time. Independent field replicates are the four paired plots per farming system. The paper gives no random placement of the shelter within its plot. The original Results summarize gravimetric soil water during the drought as 26% in controls versus 9% under shelters. Figure 2 gives water mass per dry soil mass. The shelters also warmed soil at 5 cm by 1.6 ± 0.4 °C and reduced photosynthetically active radiation by 28 ± 2%. Moisture had converged between treatments at the second post-rewetting survey, eleven weeks after harvest. For the inter-row bulk soil during the three wheat growth stages, the fungal community composition differed between water regimes (Table 1, Bray–Curtis PERMANOVA, F = 5.4, R² = 0.057, P = 0.0001). The water-by-farming-system and water-by-date interactions had P = 0.3042 and 0.0550. These statistics describe variation in relative community composition across the season. They do not quantify a loss of fungal individuals. The corresponding bulk-soil prokaryotic composition test gave F = 1.4, R² = 0.015, P = 0.1297. The water-by-farming-system and water-by-date interactions gave P = 0.5698 and 0.6629. This is the prespecified compartment-specific PERMANOVA. A separate constrained discriminant analysis separated samples by water regime, so the non-significant PERMANOVA does not exclude differences under other analyses. The article treats the July harvest and common rewetting as a separate phase with samples at one and eleven weeks. Its text describes lasting community differences, with the PERMANOVA for those later samples assigned to Supplementary Table S6. The curated estimates are the growing-season Table 1 results. The field chamber measurements integrated other sources of respiration and have no corresponding bulk-soil-specific flux estimate.

## Findings

### F1: Agricultural bulk soil lacks the 2022 Therwil paired field study of seasonal rain exclusion

minor / open / confirmed; issue key: therwil-agricultural-bulk-soil-community.

Under complete spring and summer rain exclusion, between-row wheat soil was drier and its fungal community composition differed from rainfed controls. The corresponding growing-season test for prokaryotic composition was non-significant.

## Recommended Actions And Acceptance Checks

### ACT1

Add field rain-exclusion effects on gravimetric water and microbial community composition in inter-row soil.

- Preserve the existing Cardinale and Highfield graphs and 96 native GOLD assertions.
- Distinguish the paired treatments, the three soil cores within each subplot, and repeated sampling dates.
- Retain both the fungal result and the non-significant prokaryotic PERMANOVA.
- Distinguish preharvest tests from the post-rewetting phase and measured water from whole-site CO₂ exchange.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | habitatmech:GOLD.041f853bab; Native agricultural bulk soil and earlier field studies. | supports | The native GOLD leaf Environmental &gt; Terrestrial &gt; Soil &gt; Agricultural land &gt; Bulk soil reports 96 organism assertions. Between-row sampling in wheat plots provided a physical bulk-soil compartment distinct from samples of adhering soil and roots. Two earlier graphs concern mineral nitrogen and the Highfield grass-to-arable soil aggregate comparison. |
| E2 | https://doi.org/10.1016/j.ejsobi.2024.103690; Experimental design, sampling method, soil water (Figure 2 and Results 3.1). | supports | Kost and colleagues paired rainfed and rain-sheltered subplots on opposite sides of winter-wheat plots at the DOK long-term trial in Therwil, Switzerland. There were four replicate plots in each of three farming systems and two water regimes, for 24 subplots. The shelters were installed in November 2021 and received limited watering over winter. From 1 April through 14 July 2022, the sheltered subplots received no rain or irrigation. Both arms received 36 mm of water after harvest and shelter removal. At stem elongation, flowering and grain ripening, the researchers collected three soil cores per subplot between wheat rows, to 15 cm depth. Roots and their adhering soil were sampled separately. The same plots were observed over time. Independent field replicates are the four paired plots per farming system. The paper gives no random placement of the shelter within its plot. The original Results summarize gravimetric soil water during the drought as 26% in controls versus 9% under shelters. Figure 2 gives water mass per dry soil mass. The shelters also warmed soil at 5 cm by 1.6 ± 0.4 °C and reduced photosynthetically active radiation by 28 ± 2%. Moisture had converged between treatments at the second post-rewetting survey, eleven weeks after harvest. |
| E3 | https://doi.org/10.1016/j.ejsobi.2024.103690; Table 1 and Results 3.5–3.6, inter-row bulk soil during stem elongation, flowering and ripening. | supports | For the inter-row bulk soil during the three wheat growth stages, the fungal community composition differed between water regimes (Table 1, Bray–Curtis PERMANOVA, F = 5.4, R² = 0.057, P = 0.0001). The water-by-farming-system and water-by-date interactions had P = 0.3042 and 0.0550. These statistics describe variation in relative community composition across the season. They do not quantify a loss of fungal individuals. The corresponding bulk-soil prokaryotic composition test gave F = 1.4, R² = 0.015, P = 0.1297. The water-by-farming-system and water-by-date interactions gave P = 0.5698 and 0.6629. This is the prespecified compartment-specific PERMANOVA. A separate constrained discriminant analysis separated samples by water regime, so the non-significant PERMANOVA does not exclude differences under other analyses. |
| E4 | 20261216T070408Z-highfield-agricultural-aggregate-stability; Highfield agricultural bulk soil previously assessed. | supports | The previous Highfield review covered soil dispersion. A separate farm-soil graph at Therwil measured a fungal lipid marker in 2017. The 2021–22 study installed shelters in different locations to avoid effects of the earlier experiment. |

## Limits And Additional Notes

- At stem elongation, flowering and grain ripening, the researchers collected three soil cores per subplot between wheat rows, to 15 cm depth. Roots and their adhering soil were sampled separately. The same plots were observed over time. Independent field replicates are the four paired plots per farming system. The paper gives no random placement of the shelter within its plot.
- The article treats the July harvest and common rewetting as a separate phase with samples at one and eleven weeks. Its text describes lasting community differences, with the PERMANOVA for those later samples assigned to Supplementary Table S6. The curated estimates are the growing-season Table 1 results. The field chamber measurements integrated other sources of respiration and have no corresponding bulk-soil-specific flux estimate.
- The previous Highfield review covered soil dispersion. A separate farm-soil graph at Therwil measured a fungal lipid marker in 2017. The 2021–22 study installed shelters in different locations to avoid effects of the earlier experiment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T115620Z-therwil-agricultural-bulk-soil-community
kind: record
repository: CultureBotAI/HabitatMech
title: Review field rain exclusion and whole-community responses in agricultural bulk
  soil
started_at: '2026-12-17T11:50:55.600333Z'
finished_at: '2026-12-17T11:56:20.897040Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I read the investigator-published field design, the PDF of Table
    1, and the separate results after common rewetting. I checked both community rows,
    interactions, soil compartment and treatment unit.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Under complete spring and summer rain exclusion, between-row wheat soil was
  drier and its fungal community composition differed from rainfed controls. The corresponding
  growing-season test for prokaryotic composition was non-significant.
source:
  git_revision: 7b3ef59697f83c279250f54e3788bfac193fffa7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__e5568696.yaml
    sha256: 6d4a88947bb84f9516e78db9947a4523451960e28e9e046acb89e8a2d49c47b1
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
  - path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
    sha256: 876b61b5f3de49bb3357918893edcc4c0e0b110e024bdcaaabd0d744d5cee0ec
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
  - path: reviews/structured/20261216T070408Z-highfield-agricultural-aggregate-stability/review.yaml
    sha256: e9b88047c0c215a9b34935c03f923e97fad94b0669958fb069ab15a4a368c023
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.041f853bab
  label: agricultural bulk soil
  path: data/habitats/terrestrial/bulk_soil__e5568696.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
scope:
  description: Assess the field soil-water measurement and composition of the two
    communities in inter-row samples.
  selection: The native GOLD leaf Environmental > Terrestrial > Soil > Agricultural
    land > Bulk soil reports 96 organism assertions. Between-row sampling in wheat
    plots provided a physical bulk-soil compartment distinct from samples of adhering
    soil and roots. Two earlier graphs concern mineral nitrogen and the Highfield
    grass-to-arable soil aggregate comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.041f853bab
evidence:
- evidence_id: E1
  kind: record_content
  reference: habitatmech:GOLD.041f853bab
  locator: Native agricultural bulk soil and earlier field studies.
  summary: The native GOLD leaf Environmental > Terrestrial > Soil > Agricultural
    land > Bulk soil reports 96 organism assertions. Between-row sampling in wheat
    plots provided a physical bulk-soil compartment distinct from samples of adhering
    soil and roots. Two earlier graphs concern mineral nitrogen and the Highfield
    grass-to-arable soil aggregate comparison.
  snapshot_sha256: 876b61b5f3de49bb3357918893edcc4c0e0b110e024bdcaaabd0d744d5cee0ec
  accessed_at: '2026-12-17T11:56:20.897040Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1016/j.ejsobi.2024.103690
  locator: Experimental design, sampling method, soil water (Figure 2 and Results
    3.1).
  summary: Kost and colleagues paired rainfed and rain-sheltered subplots on opposite
    sides of winter-wheat plots at the DOK long-term trial in Therwil, Switzerland.
    There were four replicate plots in each of three farming systems and two water
    regimes, for 24 subplots. The shelters were installed in November 2021 and received
    limited watering over winter. From 1 April through 14 July 2022, the sheltered
    subplots received no rain or irrigation. Both arms received 36 mm of water after
    harvest and shelter removal. At stem elongation, flowering and grain ripening,
    the researchers collected three soil cores per subplot between wheat rows, to
    15 cm depth. Roots and their adhering soil were sampled separately. The same plots
    were observed over time. Independent field replicates are the four paired plots
    per farming system. The paper gives no random placement of the shelter within
    its plot. The original Results summarize gravimetric soil water during the drought
    as 26% in controls versus 9% under shelters. Figure 2 gives water mass per dry
    soil mass. The shelters also warmed soil at 5 cm by 1.6 ± 0.4 °C and reduced photosynthetically
    active radiation by 28 ± 2%. Moisture had converged between treatments at the
    second post-rewetting survey, eleven weeks after harvest.
  snapshot_sha256: 07a3afd497a9c9f17eb98d70e4968e580a20664f0c62a6ff2385a9d476f8607b
  accessed_at: '2026-12-17T11:56:20.897040Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.ejsobi.2024.103690
  locator: Table 1 and Results 3.5–3.6, inter-row bulk soil during stem elongation,
    flowering and ripening.
  summary: For the inter-row bulk soil during the three wheat growth stages, the fungal
    community composition differed between water regimes (Table 1, Bray–Curtis PERMANOVA,
    F = 5.4, R² = 0.057, P = 0.0001). The water-by-farming-system and water-by-date
    interactions had P = 0.3042 and 0.0550. These statistics describe variation in
    relative community composition across the season. They do not quantify a loss
    of fungal individuals. The corresponding bulk-soil prokaryotic composition test
    gave F = 1.4, R² = 0.015, P = 0.1297. The water-by-farming-system and water-by-date
    interactions gave P = 0.5698 and 0.6629. This is the prespecified compartment-specific
    PERMANOVA. A separate constrained discriminant analysis separated samples by water
    regime, so the non-significant PERMANOVA does not exclude differences under other
    analyses.
  snapshot_sha256: a0ad3350328fbbb6275de7176f32c77918a2600f1627111a3e96454ffa47d963
  accessed_at: '2026-12-17T11:56:20.897040Z'
  support: supports
- evidence_id: E4
  kind: prior_review
  reference: 20261216T070408Z-highfield-agricultural-aggregate-stability
  locator: Highfield agricultural bulk soil previously assessed.
  summary: The previous Highfield review covered soil dispersion. A separate farm-soil
    graph at Therwil measured a fungal lipid marker in 2017. The 2021–22 study installed
    shelters in different locations to avoid effects of the earlier experiment.
  snapshot_sha256: e9b88047c0c215a9b34935c03f923e97fad94b0669958fb069ab15a4a368c023
  accessed_at: '2026-12-17T11:56:20.897040Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/bulk_soil__e5568696.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/therwil-agricultural-bulk-soil-community/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/therwil-agricultural-bulk-soil-community/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-alligator-rain-c384/.temp/therwil-agricultural-bulk-soil-community/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.041f853bab
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Rain exclusion and microbial community composition in agricultural bulk soil
    at Therwil
  outcome: supported
  summary: Kost and colleagues paired rainfed and rain-sheltered subplots on opposite
    sides of winter-wheat plots at the DOK long-term trial in Therwil, Switzerland.
    There were four replicate plots in each of three farming systems and two water
    regimes, for 24 subplots. The shelters were installed in November 2021 and received
    limited watering over winter. From 1 April through 14 July 2022, the sheltered
    subplots received no rain or irrigation. Both arms received 36 mm of water after
    harvest and shelter removal. At stem elongation, flowering and grain ripening,
    the researchers collected three soil cores per subplot between wheat rows, to
    15 cm depth. Roots and their adhering soil were sampled separately. The same plots
    were observed over time. Independent field replicates are the four paired plots
    per farming system. The paper gives no random placement of the shelter within
    its plot. The original Results summarize gravimetric soil water during the drought
    as 26% in controls versus 9% under shelters. Figure 2 gives water mass per dry
    soil mass. The shelters also warmed soil at 5 cm by 1.6 ± 0.4 °C and reduced photosynthetically
    active radiation by 28 ± 2%. Moisture had converged between treatments at the
    second post-rewetting survey, eleven weeks after harvest. For the inter-row bulk
    soil during the three wheat growth stages, the fungal community composition differed
    between water regimes (Table 1, Bray–Curtis PERMANOVA, F = 5.4, R² = 0.057, P
    = 0.0001). The water-by-farming-system and water-by-date interactions had P =
    0.3042 and 0.0550. These statistics describe variation in relative community composition
    across the season. They do not quantify a loss of fungal individuals. The corresponding
    bulk-soil prokaryotic composition test gave F = 1.4, R² = 0.015, P = 0.1297. The
    water-by-farming-system and water-by-date interactions gave P = 0.5698 and 0.6629.
    This is the prespecified compartment-specific PERMANOVA. A separate constrained
    discriminant analysis separated samples by water regime, so the non-significant
    PERMANOVA does not exclude differences under other analyses. The article treats
    the July harvest and common rewetting as a separate phase with samples at one
    and eleven weeks. Its text describes lasting community differences, with the PERMANOVA
    for those later samples assigned to Supplementary Table S6. The curated estimates
    are the growing-season Table 1 results. The field chamber measurements integrated
    other sources of respiration and have no corresponding bulk-soil-specific flux
    estimate.
  target_ids:
  - habitatmech:GOLD.041f853bab
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
findings:
- finding_id: F1
  issue_key: therwil-agricultural-bulk-soil-community
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Agricultural bulk soil lacks the 2022 Therwil paired field study of seasonal
    rain exclusion
  description: Under complete spring and summer rain exclusion, between-row wheat
    soil was drier and its fungal community composition differed from rainfed controls.
    The corresponding growing-season test for prokaryotic composition was non-significant.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  target_ids:
  - habitatmech:GOLD.041f853bab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Add field rain-exclusion effects on gravimetric water and microbial
    community composition in inter-row soil.
  finding_ids:
  - F1
  acceptance_checks:
  - Preserve the existing Cardinale and Highfield graphs and 96 native GOLD assertions.
  - Distinguish the paired treatments, the three soil cores within each subplot, and
    repeated sampling dates.
  - Retain both the fungal result and the non-significant prokaryotic PERMANOVA.
  - Distinguish preharvest tests from the post-rewetting phase and measured water
    from whole-site CO₂ exchange.
  target_ids:
  - habitatmech:GOLD.041f853bab
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__e5568696.yaml
    role: Authoritative study graph
limitations:
- At stem elongation, flowering and grain ripening, the researchers collected three
  soil cores per subplot between wheat rows, to 15 cm depth. Roots and their adhering
  soil were sampled separately. The same plots were observed over time. Independent
  field replicates are the four paired plots per farming system. The paper gives no
  random placement of the shelter within its plot.
- The article treats the July harvest and common rewetting as a separate phase with
  samples at one and eleven weeks. Its text describes lasting community differences,
  with the PERMANOVA for those later samples assigned to Supplementary Table S6. The
  curated estimates are the growing-season Table 1 results. The field chamber measurements
  integrated other sources of respiration and have no corresponding bulk-soil-specific
  flux estimate.
- The previous Highfield review covered soil dispersion. A separate farm-soil graph
  at Therwil measured a fungal lipid marker in 2017. The 2021–22 study installed shelters
  in different locations to avoid effects of the earlier experiment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T070408Z-highfield-agricultural-aggregate-stability
  relationship: The previous Highfield review covered soil dispersion. A separate
    farm-soil graph at Therwil measured a fungal lipid marker in 2017. The 2021–22
    study installed shelters in different locations to avoid effects of the earlier
    experiment.
```
