# Controlled flooding of Old Woman Creek marsh-transition soil and measured microbial pools

- Review: 20261219T175156Z-old-woman-creek-exchange-marsh-transition-soil-microbial-carbon
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-19T17:50:14.331590Z
- Finished UTC: 2026-12-19T17:51:56.803549Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

At day 36 microbial C means under flooding were lower at Mouth and higher at Red Trail than in field-moist controls. Potential β-glucosidase means were higher in both flooded series at each sampled date.

## Scope And Provenance

Two freshwater Old Woman Creek transition-zone sites from the public EXCHANGE Campaign 2 dataset.

Selection: The native habitat is explicitly the wetland–upland boundary of a freshwater marsh. The original studied the forest-retreat and marsh-migration A horizon at two Old Woman Creek sites. The other seven incubation sites were excluded.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e734b9e9028a6139530e78b4e179737ebb1402f3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| baseline | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| overlay | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |
| strict | passed | True | habitatmech:GOLD.04d1069c2d | The native validation passed. |

## Scientific And Domain Assessments

### Controlled flooding and microbial biomass and potential hydrolysis in freshwater marsh boundary soils

evidence: supported. Targets: habitatmech:GOLD.04d1069c2d.

Day et al. (2026), EXCHANGE Campaign 2 README and package metadata. The study sampled the A horizon of the forest-retreat and marsh-migration transition, using canopy opening and distressed trees to identify the ecotone. Six field soil grabs were collected along a transect per site in autumn 2023. Mouth (K008) and Red Trail (K011) are two sites within the same freshwater Old Woman Creek reserve on Lake Erie. The specimen key links destructive harvests on days 1, 7, 14, 21 and 36 to field-moist aerobic control or fully flooded anaerobic microcosms at 12 °C. Four source grabs per site supplied material to both treatments at each date. Mouth used field grabs 1, 3, 5 and 6, and Red Trail used 1, 2, 3 and 5. Each site supplied 40 assay samples across the two treatments and five harvests. These samples share four field sources. Inundation and aeration varied together. Day et al. (2026), data dictionary and Processed_Soil_MicrobialCN.csv, joined to the sample key. Microbial biomass C is the difference in salt-extractable C between fumigated and unfumigated portions, per gram of oven-dry soil. The values describe an operational biomass pool. Means and sample standard deviations here are calculated across the four field sources within each site, harvest and arm. At day 36, control and flooded microbial C means ± SD in µg C/g oven-dry soil were 395.7 ± 129.0 and 342.6 ± 169.6 at Mouth, and 260.1 ± 161.4 and 422.4 ± 39.1 at Red Trail. At day 1, control and flooded means were 487.5 and 638.1 at Mouth and 338.8 and 402.9 at Red Trail. By day 7 the flooded means lay below their controls at both sites. The descriptive day-36 differences therefore depend on site and harvest date. The deposit supplies no site-specific treatment significance test. Processed_Soil_MicrobialCN.csv reports fumigation-released N per gram of oven-dry soil. At day 36, control and flooded means ± sample SD were 70.8 ± 29.9 and 84.3 ± 42.3 µg N/g at Mouth, and 43.6 ± 23.7 and 84.2 ± 8.3 µg N/g at Red Trail. Both comparisons use four matching field source soils per arm. They describe microbial biomass N estimates at this harvest and do not measure N mineralization. In Processed_Soil_HydrolyticEnzymes.csv, mean potential β-glucosidase activity was higher in the flooded arm at both sites on all five harvest dates. At day 1, control and flooded means were 542.5 and 952.8 at Mouth and 544.7 and 965.6 at Red Trail. At day 36, control and flooded means ± sample SD were 585.7 ± 151.7 and 705.5 ± 358.8 at Mouth, and 513.5 ± 284.3 and 711.0 ± 306.6 at Red Trail, in nmol per g oven-dry soil per hour. These are substrate-assay potentials. The dataset supplies no site-specific pairwise P values or in-situ hydrolysis rates.

## Findings

### F1: The marsh-transition soil record lacks the EXCHANGE field-moist and flooded microbial biomass comparison

minor / open / confirmed; issue key: old-woman-creek-exchange-marsh-transition-soil-microbial-carbon.

Existing studies include net gas, water retention and a field biomass profile. The later reuseable field-derived dataset supplies matched microbial C and N estimates and potential β-glucosidase activity for two marsh-transition sites.

## Recommended Actions And Acceptance Checks

### ACT1

Append the controlled EXCHANGE Campaign 2 flooding comparison for the two Old Woman Creek marsh-transition soil sites. Preserve the five existing graphs, native identification, source rows and history.

- Confirm native record, two IDs and the four matched field grabs per site.
- Check the units, reported collection and harvest protocols, missing values and all treatment means against the linked original specimen rows.
- Use descriptive contrasts with calculated standard deviations, retaining the oxygen–flooding covariation and the operational assay interpretation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.15485/3030219; Experimental Design p. 3 and source key K008 and K011 | supports | Day et al. (2026), EXCHANGE Campaign 2 README and package metadata. The study sampled the A horizon of the forest-retreat and marsh-migration transition, using canopy opening and distressed trees to identify the ecotone. Six field soil grabs were collected along a transect per site in autumn 2023. Mouth (K008) and Red Trail (K011) are two sites within the same freshwater Old Woman Creek reserve on Lake Erie. The specimen key links destructive harvests on days 1, 7, 14, 21 and 36 to field-moist aerobic control or fully flooded anaerobic microcosms at 12 °C. Four source grabs per site supplied material to both treatments at each date. Mouth used field grabs 1, 3, 5 and 6, and Red Trail used 1, 2, 3 and 5. Each site supplied 40 assay samples across the two treatments and five harvests. These samples share four field sources. Inundation and aeration varied together. |
| E2 | https://doi.org/10.15485/3030219; Keyed microbial C and N observations at Mouth and Red Trail, days 1–36 | supports | Day et al. (2026), data dictionary and Processed_Soil_MicrobialCN.csv, joined to the sample key. Microbial biomass C is the difference in salt-extractable C between fumigated and unfumigated portions, per gram of oven-dry soil. The values describe an operational biomass pool. Means and sample standard deviations here are calculated across the four field sources within each site, harvest and arm. At day 36, control and flooded microbial C means ± SD in µg C/g oven-dry soil were 395.7 ± 129.0 and 342.6 ± 169.6 at Mouth, and 260.1 ± 161.4 and 422.4 ± 39.1 at Red Trail. At day 1, control and flooded means were 487.5 and 638.1 at Mouth and 338.8 and 402.9 at Red Trail. By day 7 the flooded means lay below their controls at both sites. The descriptive day-36 differences therefore depend on site and harvest date. The deposit supplies no site-specific treatment significance test. Processed_Soil_MicrobialCN.csv reports fumigation-released N per gram of oven-dry soil. At day 36, control and flooded means ± sample SD were 70.8 ± 29.9 and 84.3 ± 42.3 µg N/g at Mouth, and 43.6 ± 23.7 and 84.2 ± 8.3 µg N/g at Red Trail. Both comparisons use four matching field source soils per arm. They describe microbial biomass N estimates at this harvest and do not measure N mineralization. |
| E3 | https://doi.org/10.15485/3030219; Potential β-glucosidase column, both sites, five destructive harvests | supports | In Processed_Soil_HydrolyticEnzymes.csv, mean potential β-glucosidase activity was higher in the flooded arm at both sites on all five harvest dates. At day 1, control and flooded means were 542.5 and 952.8 at Mouth and 544.7 and 965.6 at Red Trail. At day 36, control and flooded means ± sample SD were 585.7 ± 151.7 and 705.5 ± 358.8 at Mouth, and 513.5 ± 284.3 and 711.0 ± 306.6 at Red Trail, in nmol per g oven-dry soil per hour. These are substrate-assay potentials. The dataset supplies no site-specific pairwise P values or in-situ hydrolysis rates. |

## Limits And Additional Notes

- The experiment deliberately changed inundation and oxygen status together.
- Four distinct source grabs per site supplied both arms and all harvests. The two sites lie in one reserve.
- Fumigation-extraction estimates operational biomass. Differences in potential enzyme activity do not establish a specific microbial producer or an in-situ reaction rate.
- The site-specific descriptive contrasts have no corresponding published P values in the dataset.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T175156Z-old-woman-creek-exchange-marsh-transition-soil-microbial-carbon
kind: record
repository: CultureBotAI/HabitatMech
title: Controlled flooding of Old Woman Creek marsh-transition soil and measured microbial
  pools
started_at: '2026-12-19T17:50:14.331590Z'
finished_at: '2026-12-19T17:51:56.803549Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: I checked the official package README, both site IDs, original
    field-grab IDs, individual harvests and assay definitions. I recomputed means
    and sample standard deviations from the deposited specimen-key joins.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: At day 36 microbial C means under flooding were lower at Mouth and higher
  at Red Trail than in field-moist controls. Potential β-glucosidase means were higher
  in both flooded series at each sampled date.
source:
  git_revision: e734b9e9028a6139530e78b4e179737ebb1402f3
  state: git_commit
  inputs:
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 82828425950765b84e579b86c06cd06cc89b814b6c500c8deb2633aca3fbb9f0
    role: target
  - path: reviews/structured/20261219T025605Z-atocas-bay-freshwater-marsh-edge-soil-microbial-biomass/review.yaml
    sha256: c12fc8a48ceeea69bc26e73de4ab44f587f518c2ce852babbbf439fb3fd17abd
    role: context
targets:
- target_id: habitatmech:GOLD.04d1069c2d
  label: wetland-upland transition freshwater marsh soil
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
scope:
  description: Two freshwater Old Woman Creek transition-zone sites from the public
    EXCHANGE Campaign 2 dataset.
  selection: The native habitat is explicitly the wetland–upland boundary of a freshwater
    marsh. The original studied the forest-retreat and marsh-migration A horizon at
    two Old Woman Creek sites. The other seven incubation sites were excluded.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.04d1069c2d
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Experimental Design p. 3 and source key K008 and K011
  summary: Day et al. (2026), EXCHANGE Campaign 2 README and package metadata. The
    study sampled the A horizon of the forest-retreat and marsh-migration transition,
    using canopy opening and distressed trees to identify the ecotone. Six field soil
    grabs were collected along a transect per site in autumn 2023. Mouth (K008) and
    Red Trail (K011) are two sites within the same freshwater Old Woman Creek reserve
    on Lake Erie. The specimen key links destructive harvests on days 1, 7, 14, 21
    and 36 to field-moist aerobic control or fully flooded anaerobic microcosms at
    12 °C. Four source grabs per site supplied material to both treatments at each
    date. Mouth used field grabs 1, 3, 5 and 6, and Red Trail used 1, 2, 3 and 5.
    Each site supplied 40 assay samples across the two treatments and five harvests.
    These samples share four field sources. Inundation and aeration varied together.
  snapshot_sha256: 3afaca10d90a9683a1708e3066b8aca727c2a6c72aec31fd91bd11c7f52e0b91
  accessed_at: '2026-12-19T17:51:56.803549Z'
  support: supports
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Keyed microbial C and N observations at Mouth and Red Trail, days 1–36
  summary: Day et al. (2026), data dictionary and Processed_Soil_MicrobialCN.csv,
    joined to the sample key. Microbial biomass C is the difference in salt-extractable
    C between fumigated and unfumigated portions, per gram of oven-dry soil. The values
    describe an operational biomass pool. Means and sample standard deviations here
    are calculated across the four field sources within each site, harvest and arm.
    At day 36, control and flooded microbial C means ± SD in µg C/g oven-dry soil
    were 395.7 ± 129.0 and 342.6 ± 169.6 at Mouth, and 260.1 ± 161.4 and 422.4 ± 39.1
    at Red Trail. At day 1, control and flooded means were 487.5 and 638.1 at Mouth
    and 338.8 and 402.9 at Red Trail. By day 7 the flooded means lay below their controls
    at both sites. The descriptive day-36 differences therefore depend on site and
    harvest date. The deposit supplies no site-specific treatment significance test.
    Processed_Soil_MicrobialCN.csv reports fumigation-released N per gram of oven-dry
    soil. At day 36, control and flooded means ± sample SD were 70.8 ± 29.9 and 84.3
    ± 42.3 µg N/g at Mouth, and 43.6 ± 23.7 and 84.2 ± 8.3 µg N/g at Red Trail. Both
    comparisons use four matching field source soils per arm. They describe microbial
    biomass N estimates at this harvest and do not measure N mineralization.
  snapshot_sha256: 157bc3dfcd01d5e9b876b5deefef3101dc543f602bd59b4c47def3dd0c94f351
  accessed_at: '2026-12-19T17:51:56.803549Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.15485/3030219
  locator: Potential β-glucosidase column, both sites, five destructive harvests
  summary: In Processed_Soil_HydrolyticEnzymes.csv, mean potential β-glucosidase activity
    was higher in the flooded arm at both sites on all five harvest dates. At day
    1, control and flooded means were 542.5 and 952.8 at Mouth and 544.7 and 965.6
    at Red Trail. At day 36, control and flooded means ± sample SD were 585.7 ± 151.7
    and 705.5 ± 358.8 at Mouth, and 513.5 ± 284.3 and 711.0 ± 306.6 at Red Trail,
    in nmol per g oven-dry soil per hour. These are substrate-assay potentials. The
    dataset supplies no site-specific pairwise P values or in-situ hydrolysis rates.
  snapshot_sha256: e5629df4dcc7c97069ad14597ab645c5270d9f0fb2f8d97be2a8076be1105536
  accessed_at: '2026-12-19T17:51:56.803549Z'
  support: supports
checks:
- check_id: C1
  name: baseline
  command: just validate data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C2
  name: overlay
  command: just validate-causal /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-exchange-marsh-transition-soil-microbial-carbon/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
- check_id: C3
  name: strict
  command: just validate-strict /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-exchange-marsh-transition-soil-microbial-carbon/projected.yaml
    --out /Users/marcin/agent-work/HabitatMech/cx-20261210-causal/.temp/soil-boston-floor-dust-1994/.temp/old-woman-creek-exchange-marsh-transition-soil-microbial-carbon/projected.tsv
    --workers 1
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  summary: The native validation passed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Controlled flooding and microbial biomass and potential hydrolysis in freshwater
    marsh boundary soils
  outcome: supported
  summary: Day et al. (2026), EXCHANGE Campaign 2 README and package metadata. The
    study sampled the A horizon of the forest-retreat and marsh-migration transition,
    using canopy opening and distressed trees to identify the ecotone. Six field soil
    grabs were collected along a transect per site in autumn 2023. Mouth (K008) and
    Red Trail (K011) are two sites within the same freshwater Old Woman Creek reserve
    on Lake Erie. The specimen key links destructive harvests on days 1, 7, 14, 21
    and 36 to field-moist aerobic control or fully flooded anaerobic microcosms at
    12 °C. Four source grabs per site supplied material to both treatments at each
    date. Mouth used field grabs 1, 3, 5 and 6, and Red Trail used 1, 2, 3 and 5.
    Each site supplied 40 assay samples across the two treatments and five harvests.
    These samples share four field sources. Inundation and aeration varied together.
    Day et al. (2026), data dictionary and Processed_Soil_MicrobialCN.csv, joined
    to the sample key. Microbial biomass C is the difference in salt-extractable C
    between fumigated and unfumigated portions, per gram of oven-dry soil. The values
    describe an operational biomass pool. Means and sample standard deviations here
    are calculated across the four field sources within each site, harvest and arm.
    At day 36, control and flooded microbial C means ± SD in µg C/g oven-dry soil
    were 395.7 ± 129.0 and 342.6 ± 169.6 at Mouth, and 260.1 ± 161.4 and 422.4 ± 39.1
    at Red Trail. At day 1, control and flooded means were 487.5 and 638.1 at Mouth
    and 338.8 and 402.9 at Red Trail. By day 7 the flooded means lay below their controls
    at both sites. The descriptive day-36 differences therefore depend on site and
    harvest date. The deposit supplies no site-specific treatment significance test.
    Processed_Soil_MicrobialCN.csv reports fumigation-released N per gram of oven-dry
    soil. At day 36, control and flooded means ± sample SD were 70.8 ± 29.9 and 84.3
    ± 42.3 µg N/g at Mouth, and 43.6 ± 23.7 and 84.2 ± 8.3 µg N/g at Red Trail. Both
    comparisons use four matching field source soils per arm. They describe microbial
    biomass N estimates at this harvest and do not measure N mineralization. In Processed_Soil_HydrolyticEnzymes.csv,
    mean potential β-glucosidase activity was higher in the flooded arm at both sites
    on all five harvest dates. At day 1, control and flooded means were 542.5 and
    952.8 at Mouth and 544.7 and 965.6 at Red Trail. At day 36, control and flooded
    means ± sample SD were 585.7 ± 151.7 and 705.5 ± 358.8 at Mouth, and 513.5 ± 284.3
    and 711.0 ± 306.6 at Red Trail, in nmol per g oven-dry soil per hour. These are
    substrate-assay potentials. The dataset supplies no site-specific pairwise P values
    or in-situ hydrolysis rates.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E3
findings:
- finding_id: F1
  issue_key: old-woman-creek-exchange-marsh-transition-soil-microbial-carbon
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The marsh-transition soil record lacks the EXCHANGE field-moist and flooded
    microbial biomass comparison
  description: Existing studies include net gas, water retention and a field biomass
    profile. The later reuseable field-derived dataset supplies matched microbial
    C and N estimates and potential β-glucosidase activity for two marsh-transition
    sites.
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
actions:
- action_id: ACT1
  description: Append the controlled EXCHANGE Campaign 2 flooding comparison for the
    two Old Woman Creek marsh-transition soil sites. Preserve the five existing graphs,
    native identification, source rows and history.
  finding_ids:
  - F1
  acceptance_checks:
  - Confirm native record, two IDs and the four matched field grabs per site.
  - Check the units, reported collection and harvest protocols, missing values and
    all treatment means against the linked original specimen rows.
  - Use descriptive contrasts with calculated standard deviations, retaining the oxygen–flooding
    covariation and the operational assay interpretation.
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Authoritative study graph
limitations:
- The experiment deliberately changed inundation and oxygen status together.
- Four distinct source grabs per site supplied both arms and all harvests. The two
  sites lie in one reserve.
- Fumigation-extraction estimates operational biomass. Differences in potential enzyme
  activity do not establish a specific microbial producer or an in-situ reaction rate.
- The site-specific descriptive contrasts have no corresponding published P values
  in the dataset.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261219T025605Z-atocas-bay-freshwater-marsh-edge-soil-microbial-biomass
  relationship: follows_up
```
