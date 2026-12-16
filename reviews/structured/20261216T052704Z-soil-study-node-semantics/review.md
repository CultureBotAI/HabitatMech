# Node types for soil materials, measured environmental quantities and community responses

- Review: 20261216T052704Z-soil-study-node-semantics
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-16T05:21:43.412312Z
- Finished UTC: 2026-12-16T05:27:04.291123Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Thirteen node types require correction across six soil studies. Twelve nodes describe soil properties, sampled material or community responses but carry the cellular STATE type. Kuorevesi assigns an exposure type to two sampled strata. The Ecuador nutrient and Ansai rainfall graphs already represent their treatments and measured soil responses accurately.

## Scope And Provenance

Node type semantics in eight named study graphs. The Chesapeake, Agali, Lincoln, Brooks Range and Fairbanks graphs cover every use of STATE in the 236-owner frozen soil focus at the placed revision. The Kuorevesi, Ansai and Ecuador studies were independently checked for treatment, material and measurement roles.

Selection: The eight graph documents, their record projections, original saved reviews and relevant native source contributions match the same targets at d670c9dd2ac9073e02f32152e060252faf60474a.
Coverage: full; 8 reviewed / 8 in the declared population.
Source: git_commit at Git base fe3c6bdc62d2d6202657829311a1c51d5891bee2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |
| habitatmech:GOLD.aa6bf27e0e | data/habitats/terrestrial/trees_stand.yaml | generated | riparian tree stand soil |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |
| habitatmech:GOLD.660a97fe3c | data/habitats/terrestrial/bulk_soil__9c49c281.yaml | generated | tundra bulk soil |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |
| habitatmech:GOLD.e7812ea290 | data/habitats/terrestrial/physical.yaml | generated | physical soil crust |
| habitatmech:GOLD.1683146938 | data/habitats/terrestrial/o_horizon_organic_layer.yaml | generated | tropical forest soil O horizon |
| habitatmech:GOLD.853ee40b1d | data/habitats/engineered/soil_microcosm.yaml | generated | soil microcosm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Reviewed and placed study inputs | passed | True | habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.aa6bf27e0e, habitatmech:GOLD.b43776b642, habitatmech:GOLD.660a97fe3c, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.e7812ea290, habitatmech:GOLD.1683146938, habitatmech:GOLD.853ee40b1d | All eight record, overlay and prior review digests, owner-specific source rows and complete schema, inventory and path map agreed with the placed tree. |
| Frozen soil focus inventory | passed | True | habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.aa6bf27e0e, habitatmech:GOLD.b43776b642, habitatmech:GOLD.660a97fe3c, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.e7812ea290, habitatmech:GOLD.1683146938, habitatmech:GOLD.853ee40b1d | All 236 source-pinned records were inspected for STATE. Twelve nodes occurred across five owners. |
| Finding lineage | passed | True | habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.aa6bf27e0e, habitatmech:GOLD.b43776b642, habitatmech:GOLD.660a97fe3c, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.e7812ea290, habitatmech:GOLD.1683146938, habitatmech:GOLD.853ee40b1d | Read canonical finding histories from 2807 reviewed source bundles and 3327 placed bundles. Each new finding has a distinct family. No earlier disposition is proposed. |
| Native projection | passed | True | habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.aa6bf27e0e, habitatmech:GOLD.b43776b642, habitatmech:GOLD.660a97fe3c, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.e7812ea290, habitatmech:GOLD.1683146938, habitatmech:GOLD.853ee40b1d | Six of 3,218 concepts have proposed node changes. Every path, older history entry, edge, predicate and evidence item is preserved. |
| Strict projected records and native overlays | passed | True | habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.aa6bf27e0e, habitatmech:GOLD.b43776b642, habitatmech:GOLD.660a97fe3c, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.e7812ea290, habitatmech:GOLD.1683146938, habitatmech:GOLD.853ee40b1d | The eight projected records passed closed validation. All six affected overlays passed the native overlay and target checks. |

## Scientific And Domain Assessments

### Chesapeake Bay marsh–forest transition

representation: concern. Targets: habitatmech:GOLD.0bf8cdd127.

Soil profiles were sampled in five vegetation zones at four coastal sites. Whole-profile and depth-stratified organic carbon stocks are areal soil measurements. The transects compare positions in space. chesapeake_profiles denotes HABITAT (current STATE). chesapeake_total denotes ENVIRONMENTAL_PARAMETER (current STATE). chesapeake_depth denotes ENVIRONMENTAL_PARAMETER (current STATE).

### Agali riparian alder stand

representation: concern. Targets: habitatmech:GOLD.aa6bf27e0e.

The field experiment measured water content and net methane emission from the flooded soil. Relative sequence abundance describes the composition of its sampled surface-soil community. Both studies observed the same flooding experiment. agali_wet denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_methane denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_composition denotes COMMUNITY (current STATE). The new label for agali_composition is “Surface-soil bacterial community with higher read shares of Geomonas and Pelotalea during flooding”.

### Lincoln pasture soil

representation: concern. Targets: habitatmech:GOLD.b43776b642.

The trial measured cumulative nitrous oxide nitrogen emission per unit surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These quantities have distinct denominators. lincoln_pasture_gas denotes ENVIRONMENTAL_PARAMETER (current STATE). lincoln_pasture_nitrate denotes ENVIRONMENTAL_PARAMETER (current STATE).

### North Slope tundra bulk soil

representation: concern. Targets: habitatmech:GOLD.660a97fe3c.

Phillips observed heterotrophic CO₂ production in root-free organic and mineral soils amended with different types of litter. The graph labels refer to respiration by the assemblage. Its rate was estimated from changes in chamber CO₂. toolik_litter_organic denotes COMMUNITY_PROCESS (current STATE). toolik_litter_mineral denotes COMMUNITY_PROCESS (current STATE).

### Kuorevesi boreal forest furrow

representation: concern. Targets: habitatmech:GOLD.fd21f91e1f.

The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations in centrifuged water. kuorevesi_furrow_b1_strata denotes HABITAT (current ENVIRONMENTAL_FACTOR).

### Ansai physical soil crust

representation: supported. Targets: habitatmech:GOLD.e7812ea290.

The existing types fit the rainfall treatment and the measured plot responses. Infiltration was calculated from rainfall less runoff, and erosion rate from the mass of sediment collected per area and time. The treatment, habitat and measured soil outcome already carry the corresponding native types.

### Ecuadorian forest O horizon

representation: supported. Targets: habitatmech:GOLD.1683146938.

The combined nutrient treatment and the areal P stock of the complete Oi, Oe and Oa horizon already have appropriate node types. Table S2 reports untransformed stocks and ranges for April 2009. The treatment, habitat and measured soil outcome already carry the corresponding native types.

### Fairbanks soil microcosms

representation: concern. Targets: habitatmech:GOLD.853ee40b1d.

At day 180 the authors compared extractable PCB congeners against untreated live soil. They detected greater disappearance of several congeners with willow roots and no statistically detectable excess loss with spruce. Both outcomes are measured soil chemical contrasts. fairbanks_pcb_willow denotes ENVIRONMENTAL_PARAMETER (current STATE). fairbanks_pcb_spruce denotes ENVIRONMENTAL_PARAMETER (current STATE).

## Findings

### F1: Chesapeake Bay marsh–forest transition graph misclassifies study nodes

minor / open / confirmed; issue key: 0bf8cdd127-chesapeake-soil-study-node-types.

Soil profiles were sampled in five vegetation zones at four coastal sites. Whole-profile and depth-stratified organic carbon stocks are areal soil measurements. The transects compare positions in space. chesapeake_profiles denotes HABITAT (current STATE). chesapeake_total denotes ENVIRONMENTAL_PARAMETER (current STATE). chesapeake_depth denotes ENVIRONMENTAL_PARAMETER (current STATE).

### F2: Agali riparian alder stand graph misclassifies study nodes

minor / open / confirmed; issue key: aa6bf27e0e-agali-soil-study-node-types.

The field experiment measured water content and net methane emission from the flooded soil. Relative sequence abundance describes the composition of its sampled surface-soil community. Both studies observed the same flooding experiment. agali_wet denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_methane denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_composition denotes COMMUNITY (current STATE). The new label for agali_composition is “Surface-soil bacterial community with higher read shares of Geomonas and Pelotalea during flooding”.

### F3: Lincoln pasture soil graph misclassifies study nodes

minor / open / confirmed; issue key: b43776b642-lincoln-soil-study-node-types.

The trial measured cumulative nitrous oxide nitrogen emission per unit surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These quantities have distinct denominators. lincoln_pasture_gas denotes ENVIRONMENTAL_PARAMETER (current STATE). lincoln_pasture_nitrate denotes ENVIRONMENTAL_PARAMETER (current STATE).

### F4: North Slope tundra bulk soil graph misclassifies study nodes

minor / open / confirmed; issue key: 660a97fe3c-north-soil-study-node-types.

Phillips observed heterotrophic CO₂ production in root-free organic and mineral soils amended with different types of litter. The graph labels refer to respiration by the assemblage. Its rate was estimated from changes in chamber CO₂. toolik_litter_organic denotes COMMUNITY_PROCESS (current STATE). toolik_litter_mineral denotes COMMUNITY_PROCESS (current STATE).

### F5: Kuorevesi boreal forest furrow graph misclassifies the sampled B1 strata

minor / open / confirmed; issue key: fd21f91e1f-kuorevesi-soil-study-node-types.

The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations in centrifuged water. kuorevesi_furrow_b1_strata denotes HABITAT (current ENVIRONMENTAL_FACTOR).

### F6: Fairbanks soil microcosms graph misclassifies study nodes

minor / open / confirmed; issue key: 853ee40b1d-fairbanks-soil-study-node-types.

At day 180 the authors compared extractable PCB congeners against untreated live soil. They detected greater disappearance of several congeners with willow roots and no statistically detectable excess loss with spruce. Both outcomes are measured soil chemical contrasts. fairbanks_pcb_willow denotes ENVIRONMENTAL_PARAMETER (current STATE). fairbanks_pcb_spruce denotes ENVIRONMENTAL_PARAMETER (current STATE).

## Recommended Actions And Acceptance Checks

### ACT1

Apply the specified Chesapeake Bay marsh–forest transition node types.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

### ACT2

Apply the specified Agali riparian alder stand node types. Update the assemblage label to preserve the relative read-share comparison.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

### ACT3

Apply the specified Lincoln pasture soil node types.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

### ACT4

Apply the specified North Slope tundra bulk soil node types.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

### ACT5

Apply the specified Kuorevesi boreal forest furrow node types.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

### ACT6

Apply the specified Fairbanks soil microcosms node types.

- Check each stable node identifier and new type against the review.
- Confirm identical evidence, edges and older graphs, append one revision event, force the record canary and validate the overlay, record and session history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum permissible values | supports | STATE denotes a cellular bioenergetic or molecular state. The schema supplies distinct types for habitats, environmental measurements, microbial assemblages and community processes. |
| E2 | curation/causal_graphs/salt_marsh.yaml; nodes in chesapeake_marsh_forest_transition_soil_carbon_stocks | supports | Soil profiles were sampled in five vegetation zones at four coastal sites. Whole-profile and depth-stratified organic carbon stocks are areal soil measurements. The transects compare positions in space. |
| E3 | https://doi.org/10.1029/2021GL092420; Sections 2.1–2.2 and 3.1, Figure 2d; vegetation zones, soil coring, partition at 10 cm and carbon stocks per unit area. | supports | Soil profiles were sampled in five vegetation zones at four coastal sites. Whole-profile and depth-stratified organic carbon stocks are areal soil measurements. The transects compare positions in space. |
| E4 | curation/causal_graphs/trees_stand.yaml; nodes in agali_riparian_alder_soil_flood_methane_and_bacterial_response | supports | The field experiment measured water content and net methane emission from the flooded soil. Relative sequence abundance describes the composition of its sampled surface-soil community. Both studies observed the same flooding experiment. |
| E5 | https://doi.org/10.1038/s41598-020-60058-7; Field flooding design and results for soil moisture and measured soil-surface gas exchange, Figures 1 and 4. | supports | The flooding paper measured soil water content and net methane emission at the soil surface. |
| E6 | https://doi.org/10.1093/femsec/fiaf109; Site, temporal comparisons within plots and Figure 3B. Read shares of Geomonas and Pelotalea increased in the flooded plot. | supports | The community study reported higher relative read shares of Geomonas and Pelotalea in surface soil during flooding. Figure 3B reports within-plot comparisons. |
| E7 | curation/causal_graphs/agricultural_land__3b8e1d48.yaml; nodes in lincoln_pasture_bovine_urine_nitrous_oxide_and_soil_nitrate | supports | The trial measured cumulative nitrous oxide nitrogen emission per unit surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These quantities have distinct denominators. |
| E8 | https://doi.org/10.3390/agriculture11050443; Sections 2.1–2.2 and 3.2, Table 1 soil nitrate N and Figure 7 cumulative emissions. | supports | The trial measured cumulative nitrous oxide nitrogen emission per unit surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These quantities have distinct denominators. |
| E9 | curation/causal_graphs/bulk_soil__9c49c281.yaml; nodes in north_slope_root_free_tundra_soil_litter_respiration | supports | Phillips observed heterotrophic CO₂ production in root-free organic and mineral soils amended with different types of litter. The graph labels refer to respiration by the assemblage. Its rate was estimated from changes in chamber CO₂. |
| E10 | https://openscholar.uga.edu/record/19335; Chapter 2, Experiment 1, pp. 11–18 and Figure 2.1a on p. 28. | supports | Phillips observed heterotrophic CO₂ production in root-free organic and mineral soils amended with different types of litter. The graph labels refer to respiration by the assemblage. Its rate was estimated from changes in chamber CO₂. |
| E11 | curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml; nodes in kuorevesi_forest_furrow_b1_phosphorus_and_organic_carbon | supports | The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations in centrifuged water. |
| E12 | https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf; Methods on sampled furrow B1 strata, Figure 1 and Table 5, Kuorevesi K2. | supports | The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations in centrifuged water. |
| E13 | curation/causal_graphs/physical.yaml; nodes in ansai_physical_crust_rainfall_simulation | supports | The existing types fit the rainfall treatment and the measured plot responses. Infiltration was calculated from rainfall less runoff, and erosion rate from the mass of sediment collected per area and time. |
| E14 | https://doi.org/10.3389/fenvs.2022.905045; Methods for runoff, infiltration and sheet erosion rates, and Figure 2. | supports | The existing types fit the rainfall treatment and the measured plot responses. Infiltration was calculated from rainfall less runoff, and erosion rate from the mass of sediment collected per area and time. |
| E15 | curation/causal_graphs/o_horizon_organic_layer.yaml; nodes in numex_homeier2012_organic_horizon_phosphorus | supports | The combined nutrient treatment and the areal P stock of the complete Oi, Oe and Oa horizon already have appropriate node types. Table S2 reports untransformed stocks and ranges for April 2009. |
| E16 | https://doi.org/10.1371/journal.pone.0047128; Methods for the organic layer and Figure 1b. | supports | The paper identifies the sampled complete organic layer and the combined nutrient treatment. Figure 1b reports the phosphorus-stock response. |
| E17 | https://doi.org/10.1371/journal.pone.0047128.s003; Original Table S2, April 2009 whole organic-layer P stocks. | supports | Table S2 records untransformed organic-horizon phosphorus stocks and ranges for the April 2009 sampling. |
| E18 | curation/causal_graphs/soil_microcosm.yaml; nodes in fairbanks_soil_microcosm_pcb_root_amendment | supports | At day 180 the authors compared extractable PCB congeners against untreated live soil. They detected greater disappearance of several congeners with willow roots and no statistically detectable excess loss with spruce. Both outcomes are measured soil chemical contrasts. |
| E19 | https://doi.org/10.1016/j.chemosphere.2011.04.058; Methods 2.1–2.4 and Results 3.1, Figures 1–2; endpoint assay on the spiked soil. | supports | At day 180 the authors compared extractable PCB congeners against untreated live soil. They detected greater disappearance of several congeners with willow roots and no statistically detectable excess loss with spruce. Both outcomes are measured soil chemical contrasts. |

## Limits And Additional Notes

- The whole-focus scan addressed only the uses of STATE. The substantive node review covered the eight selected studies.
- The original scientific studies, sampling designs, statistical results and existing evidence limitations are retained. The six findings concern graph representation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T052704Z-soil-study-node-semantics
kind: batch
repository: CultureBotAI/HabitatMech
title: Node types for soil materials, measured environmental quantities and community
  responses
started_at: '2026-12-16T05:21:43.412312Z'
finished_at: '2026-12-16T05:27:04.291123Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the retained originals and current published
    study reviews with the schema. The curator previously authored the Ecuador organic-horizon
    graph and independently confirmed its types here. A separate curator checked the
    Kuorevesi material contrast and its measurement compartments.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Thirteen node types require correction across six soil studies. Twelve nodes
  describe soil properties, sampled material or community responses but carry the
  cellular STATE type. Kuorevesi assigns an exposure type to two sampled strata. The
  Ecuador nutrient and Ansai rainfall graphs already represent their treatments and
  measured soil responses accurately.
source:
  git_revision: fe3c6bdc62d2d6202657829311a1c51d5891bee2
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    sha256: 9d96c030edf670d4c1974c896ec77e388898054bc4a35c21ac494d954174ee80
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    sha256: ee6f10182fa772ca9ce22ebf230ac7f96d337a926d40cedc8ffb729b086022c4
    role: context
  - path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    sha256: c4897b0a1c0a8f039a2f8ddf0253c2753c6d598c1d6ce10c86b1fa2d8eb1b10c
    role: context
  - path: curation/causal_graphs/o_horizon_organic_layer.yaml
    sha256: 5026fa31cc2a5dd5332a76e869f62b60fa186a5a884058f9b98f48a6d8409aaf
    role: context
  - path: curation/causal_graphs/physical.yaml
    sha256: c861ee7bc0bfd7f135c387b9dd3b3af9563cd6c55956c587a1402bf0976a5a99
    role: context
  - path: curation/causal_graphs/salt_marsh.yaml
    sha256: e81b9c67a9c1d86530d45a6d86f970ab57ba26a729a0f1216fc896ed7123ef23
    role: context
  - path: curation/causal_graphs/soil_microcosm.yaml
    sha256: e4693883a902a1527d3811c7e5c4161df97862381ac46c047410a851495c6f78
    role: context
  - path: curation/causal_graphs/trees_stand.yaml
    sha256: b1570021d544ef96f4a0049779243cba8f01d84eca97501e327eb7c98d1f55e6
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
  - path: data/habitats/engineered/soil_microcosm.yaml
    sha256: 0e6a0a7d49ce81b11d40696ee84fed94adac6ae356155e1df60b577256c818c2
    role: target
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 60d2e41078859936dd426c899ef10e3b8c9b9256064111758dbc2b94e7faff6a
    role: target
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: 2cf42134558dd40a5a1906883e61b10e4a553d2f1dab386c3848e8a692bf3205
    role: target
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: 6018f5a81ba65549d5e420f8246e18345c4a1e824b8da33fb6e399f95450d7be
    role: target
  - path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
    sha256: ffc5ad8416f173cbea90824133575f41df9fe70b3ad514bc86fb5a896f886640
    role: target
  - path: data/habitats/terrestrial/physical.yaml
    sha256: d720644db2f229917e740d196b47f466c8a67b3a95e8c89f7f7a7111cda4fac7
    role: target
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: b88387d7f5f2be9f4a3869e59bede083fd4ca8de2228b92561e580a68f06551c
    role: target
  - path: data/habitats/terrestrial/trees_stand.yaml
    sha256: b25de25c824a8bb58763892c34be85edcc94b0f008e25f3df4cb8cdc5c916481
    role: target
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261216T035301Z-fairbanks-soil-microcosm-willow/review.yaml
    sha256: 9f248601d4ea51813193e649c3b47813c8cdb306256a508cb50c96d2fe76464a
    role: context
  - path: reviews/structured/20261216T050005Z-lincoln-pasture-irrigation/review.yaml
    sha256: 771726347b2e1a12debc1a354ed0b8f28013427ed38621869ad4958afdd48e14
    role: context
  - path: reviews/structured/20261216T050353Z-agali-riparian-forest-flood/review.yaml
    sha256: cb76cafc5c4b7e368b218729513eadb22c18086821017f4905e8c467d3caac37
    role: context
  - path: reviews/structured/20261216T050457Z-andean-organic-horizon-phosphorus/review.yaml
    sha256: e920152ed41d2157b86ad6de33ebbc20115b4a51e9d357bba96c2a740ff6960b
    role: context
  - path: reviews/structured/20261216T050457Z-ansai-physical-soil-crust-rainfall/review.yaml
    sha256: a7b5e4f28232fb10369acf112f4babc7d753cdebb12d24b35a034ed78460f3a6
    role: context
  - path: reviews/structured/20261216T050536Z-kuorevesi-boreal-b-horizon/review.yaml
    sha256: ffb99dc693f0cc3accc9315e9f3306efa606c327b71c887bd41b8ee55379573a
    role: context
  - path: reviews/structured/20261216T051118Z-brooks-range-tundra-bulk-soil/review.yaml
    sha256: a452daaa49f88876fa6eec4b165ae3bdd6ed35f6736e7e1e4077b5e86bc70c97
    role: context
  - path: reviews/structured/20261216T051524Z-chesapeake-marsh-forest-soil/review.yaml
    sha256: 3d106110757a66aedfaf774272a194cbe9a0a013865a4c128c363a4a0167946f
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: habitatmech:GOLD.0bf8cdd127
  label: wetland-upland transition salt marsh soil
  path: data/habitats/terrestrial/salt_marsh.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.aa6bf27e0e
  label: riparian tree stand soil
  path: data/habitats/terrestrial/trees_stand.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.b43776b642
  label: pasture agricultural soil
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.660a97fe3c
  label: tundra bulk soil
  path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.fd21f91e1f
  label: boreal forest soil B horizon
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.e7812ea290
  label: physical soil crust
  path: data/habitats/terrestrial/physical.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/physical.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.1683146938
  label: tropical forest soil O horizon
  path: data/habitats/terrestrial/o_horizon_organic_layer.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizon_organic_layer.yaml
    role: Authoritative causal graph overlay
- target_id: habitatmech:GOLD.853ee40b1d
  label: soil microcosm
  path: data/habitats/engineered/soil_microcosm.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative causal graph overlay
scope:
  description: Node type semantics in eight named study graphs. The Chesapeake, Agali,
    Lincoln, Brooks Range and Fairbanks graphs cover every use of STATE in the 236-owner
    frozen soil focus at the placed revision. The Kuorevesi, Ansai and Ecuador studies
    were independently checked for treatment, material and measurement roles.
  selection: The eight graph documents, their record projections, original saved reviews
    and relevant native source contributions match the same targets at d670c9dd2ac9073e02f32152e060252faf60474a.
  coverage: full
  population_size: 8
  reviewed_target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
evidence:
- evidence_id: E1
  kind: authority
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum permissible values
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: STATE denotes a cellular bioenergetic or molecular state. The schema supplies
    distinct types for habitats, environmental measurements, microbial assemblages
    and community processes.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E2
  kind: record_content
  reference: curation/causal_graphs/salt_marsh.yaml
  locator: nodes in chesapeake_marsh_forest_transition_soil_carbon_stocks
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: Soil profiles were sampled in five vegetation zones at four coastal sites.
    Whole-profile and depth-stratified organic carbon stocks are areal soil measurements.
    The transects compare positions in space.
  snapshot_sha256: e81b9c67a9c1d86530d45a6d86f970ab57ba26a729a0f1216fc896ed7123ef23
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2021GL092420
  locator: Sections 2.1–2.2 and 3.1, Figure 2d; vegetation zones, soil coring, partition
    at 10 cm and carbon stocks per unit area.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: Soil profiles were sampled in five vegetation zones at four coastal sites.
    Whole-profile and depth-stratified organic carbon stocks are areal soil measurements.
    The transects compare positions in space.
  snapshot_sha256: 5cf97c0c249f84cfec222eeb8f8956204f6e914556b52fb794e415796748b839
- evidence_id: E4
  kind: record_content
  reference: curation/causal_graphs/trees_stand.yaml
  locator: nodes in agali_riparian_alder_soil_flood_methane_and_bacterial_response
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The field experiment measured water content and net methane emission from
    the flooded soil. Relative sequence abundance describes the composition of its
    sampled surface-soil community. Both studies observed the same flooding experiment.
  snapshot_sha256: b1570021d544ef96f4a0049779243cba8f01d84eca97501e327eb7c98d1f55e6
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60058-7
  locator: Field flooding design and results for soil moisture and measured soil-surface
    gas exchange, Figures 1 and 4.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The flooding paper measured soil water content and net methane emission
    at the soil surface.
  snapshot_sha256: f2a8dbaa7d1aefe262b42c6432201d16814aa5d36015ca20fc169ad0f4fb58de
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiaf109
  locator: Site, temporal comparisons within plots and Figure 3B. Read shares of Geomonas
    and Pelotalea increased in the flooded plot.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The community study reported higher relative read shares of Geomonas and
    Pelotalea in surface soil during flooding. Figure 3B reports within-plot comparisons.
  snapshot_sha256: 25a9582646f93debbff2a9628bebc9f5f049d679e51ed85791ab2c1c233fc2f7
- evidence_id: E7
  kind: record_content
  reference: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
  locator: nodes in lincoln_pasture_bovine_urine_nitrous_oxide_and_soil_nitrate
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The trial measured cumulative nitrous oxide nitrogen emission per unit
    surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These
    quantities have distinct denominators.
  snapshot_sha256: 9d96c030edf670d4c1974c896ec77e388898054bc4a35c21ac494d954174ee80
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.3390/agriculture11050443
  locator: Sections 2.1–2.2 and 3.2, Table 1 soil nitrate N and Figure 7 cumulative
    emissions.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The trial measured cumulative nitrous oxide nitrogen emission per unit
    surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These
    quantities have distinct denominators.
  snapshot_sha256: e7afca117c7d0886c4f2254c553e4b264bbbb40d3545e04f13547285462b3c54
- evidence_id: E9
  kind: record_content
  reference: curation/causal_graphs/bulk_soil__9c49c281.yaml
  locator: nodes in north_slope_root_free_tundra_soil_litter_respiration
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: Phillips observed heterotrophic CO₂ production in root-free organic and
    mineral soils amended with different types of litter. The graph labels refer to
    respiration by the assemblage. Its rate was estimated from changes in chamber
    CO₂.
  snapshot_sha256: c4897b0a1c0a8f039a2f8ddf0253c2753c6d598c1d6ce10c86b1fa2d8eb1b10c
- evidence_id: E10
  kind: primary_source
  reference: https://openscholar.uga.edu/record/19335
  locator: Chapter 2, Experiment 1, pp. 11–18 and Figure 2.1a on p. 28.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: Phillips observed heterotrophic CO₂ production in root-free organic and
    mineral soils amended with different types of litter. The graph labels refer to
    respiration by the assemblage. Its rate was estimated from changes in chamber
    CO₂.
  snapshot_sha256: b110cfb86cafb82f22c3c9fbd95bfcb8972e9c4a490124cea4c14b0e0363bbf8
- evidence_id: E11
  kind: record_content
  reference: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
  locator: nodes in kuorevesi_forest_furrow_b1_phosphorus_and_organic_carbon
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil
    strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations
    in centrifuged water.
  snapshot_sha256: ee6f10182fa772ca9ce22ebf230ac7f96d337a926d40cedc8ffb729b086022c4
- evidence_id: E12
  kind: primary_source
  reference: https://www.borenv.net/BER/archive/pdfs/ber13/ber13-553.pdf
  locator: Methods on sampled furrow B1 strata, Figure 1 and Table 5, Kuorevesi K2.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil
    strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations
    in centrifuged water.
  snapshot_sha256: 6207dfd6d9c09b5632926bd842ba361d1ef96e8336a51b7a89d91bca30b4f699
- evidence_id: E13
  kind: record_content
  reference: curation/causal_graphs/physical.yaml
  locator: nodes in ansai_physical_crust_rainfall_simulation
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The existing types fit the rainfall treatment and the measured plot responses.
    Infiltration was calculated from rainfall less runoff, and erosion rate from the
    mass of sediment collected per area and time.
  snapshot_sha256: c861ee7bc0bfd7f135c387b9dd3b3af9563cd6c55956c587a1402bf0976a5a99
- evidence_id: E14
  kind: primary_source
  reference: https://doi.org/10.3389/fenvs.2022.905045
  locator: Methods for runoff, infiltration and sheet erosion rates, and Figure 2.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The existing types fit the rainfall treatment and the measured plot responses.
    Infiltration was calculated from rainfall less runoff, and erosion rate from the
    mass of sediment collected per area and time.
  snapshot_sha256: a1f2017b23667d4478d419eb64d3cf951e58d3e78b6a4d081c0bc21e8499cf98
- evidence_id: E15
  kind: record_content
  reference: curation/causal_graphs/o_horizon_organic_layer.yaml
  locator: nodes in numex_homeier2012_organic_horizon_phosphorus
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The combined nutrient treatment and the areal P stock of the complete Oi,
    Oe and Oa horizon already have appropriate node types. Table S2 reports untransformed
    stocks and ranges for April 2009.
  snapshot_sha256: 5026fa31cc2a5dd5332a76e869f62b60fa186a5a884058f9b98f48a6d8409aaf
- evidence_id: E16
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128
  locator: Methods for the organic layer and Figure 1b.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: The paper identifies the sampled complete organic layer and the combined
    nutrient treatment. Figure 1b reports the phosphorus-stock response.
  snapshot_sha256: 4de864732874eb1c2909e2909ba459564726fe4a701b91d8d28132365c862819
- evidence_id: E17
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0047128.s003
  locator: Original Table S2, April 2009 whole organic-layer P stocks.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: Table S2 records untransformed organic-horizon phosphorus stocks and ranges
    for the April 2009 sampling.
  snapshot_sha256: c0b9363055e80df32648fa532f805ada8d5cae6bc9094b74d207debcd22a0e83
- evidence_id: E18
  kind: record_content
  reference: curation/causal_graphs/soil_microcosm.yaml
  locator: nodes in fairbanks_soil_microcosm_pcb_root_amendment
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: At day 180 the authors compared extractable PCB congeners against untreated
    live soil. They detected greater disappearance of several congeners with willow
    roots and no statistically detectable excess loss with spruce. Both outcomes are
    measured soil chemical contrasts.
  snapshot_sha256: e4693883a902a1527d3811c7e5c4161df97862381ac46c047410a851495c6f78
- evidence_id: E19
  kind: primary_source
  reference: https://doi.org/10.1016/j.chemosphere.2011.04.058
  locator: Methods 2.1–2.4 and Results 3.1, Figures 1–2; endpoint assay on the spiked
    soil.
  accessed_at: '2026-12-16T05:27:04.291123Z'
  support: supports
  summary: At day 180 the authors compared extractable PCB congeners against untreated
    live soil. They detected greater disappearance of several congeners with willow
    roots and no statistically detectable excess loss with spruce. Both outcomes are
    measured soil chemical contrasts.
  snapshot_sha256: 86f97b9872b02f90f5d26dae615a833bab8e7b259b30b0a933106791f76f311b
assessments:
- assessment_id: A1
  area: representation
  topic: Chesapeake Bay marsh–forest transition
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Soil profiles were sampled in five vegetation zones at four coastal sites.
    Whole-profile and depth-stratified organic carbon stocks are areal soil measurements.
    The transects compare positions in space. chesapeake_profiles denotes HABITAT
    (current STATE). chesapeake_total denotes ENVIRONMENTAL_PARAMETER (current STATE).
    chesapeake_depth denotes ENVIRONMENTAL_PARAMETER (current STATE).
- assessment_id: A2
  area: representation
  topic: Agali riparian alder stand
  outcome: concern
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: The field experiment measured water content and net methane emission from
    the flooded soil. Relative sequence abundance describes the composition of its
    sampled surface-soil community. Both studies observed the same flooding experiment.
    agali_wet denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_methane denotes
    ENVIRONMENTAL_PARAMETER (current STATE). agali_composition denotes COMMUNITY (current
    STATE). The new label for agali_composition is “Surface-soil bacterial community
    with higher read shares of Geomonas and Pelotalea during flooding”.
- assessment_id: A3
  area: representation
  topic: Lincoln pasture soil
  outcome: concern
  target_ids:
  - habitatmech:GOLD.b43776b642
  evidence_ids:
  - E1
  - E7
  - E8
  summary: The trial measured cumulative nitrous oxide nitrogen emission per unit
    surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These
    quantities have distinct denominators. lincoln_pasture_gas denotes ENVIRONMENTAL_PARAMETER
    (current STATE). lincoln_pasture_nitrate denotes ENVIRONMENTAL_PARAMETER (current
    STATE).
- assessment_id: A4
  area: representation
  topic: North Slope tundra bulk soil
  outcome: concern
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  evidence_ids:
  - E1
  - E9
  - E10
  summary: Phillips observed heterotrophic CO₂ production in root-free organic and
    mineral soils amended with different types of litter. The graph labels refer to
    respiration by the assemblage. Its rate was estimated from changes in chamber
    CO₂. toolik_litter_organic denotes COMMUNITY_PROCESS (current STATE). toolik_litter_mineral
    denotes COMMUNITY_PROCESS (current STATE).
- assessment_id: A5
  area: representation
  topic: Kuorevesi boreal forest furrow
  outcome: concern
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E11
  - E12
  summary: The upper 3 cm and underlying portion of the K2 furrow B1 are sampled soil
    strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations
    in centrifuged water. kuorevesi_furrow_b1_strata denotes HABITAT (current ENVIRONMENTAL_FACTOR).
- assessment_id: A6
  area: representation
  topic: Ansai physical soil crust
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e7812ea290
  evidence_ids:
  - E1
  - E13
  - E14
  summary: The existing types fit the rainfall treatment and the measured plot responses.
    Infiltration was calculated from rainfall less runoff, and erosion rate from the
    mass of sediment collected per area and time. The treatment, habitat and measured
    soil outcome already carry the corresponding native types.
- assessment_id: A7
  area: representation
  topic: Ecuadorian forest O horizon
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1683146938
  evidence_ids:
  - E1
  - E15
  - E16
  - E17
  summary: The combined nutrient treatment and the areal P stock of the complete Oi,
    Oe and Oa horizon already have appropriate node types. Table S2 reports untransformed
    stocks and ranges for April 2009. The treatment, habitat and measured soil outcome
    already carry the corresponding native types.
- assessment_id: A8
  area: representation
  topic: Fairbanks soil microcosms
  outcome: concern
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  evidence_ids:
  - E1
  - E18
  - E19
  summary: At day 180 the authors compared extractable PCB congeners against untreated
    live soil. They detected greater disappearance of several congeners with willow
    roots and no statistically detectable excess loss with spruce. Both outcomes are
    measured soil chemical contrasts. fairbanks_pcb_willow denotes ENVIRONMENTAL_PARAMETER
    (current STATE). fairbanks_pcb_spruce denotes ENVIRONMENTAL_PARAMETER (current
    STATE).
findings:
- finding_id: F1
  issue_key: 0bf8cdd127-chesapeake-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Chesapeake Bay marsh–forest transition graph misclassifies study nodes
  description: Soil profiles were sampled in five vegetation zones at four coastal
    sites. Whole-profile and depth-stratified organic carbon stocks are areal soil
    measurements. The transects compare positions in space. chesapeake_profiles denotes
    HABITAT (current STATE). chesapeake_total denotes ENVIRONMENTAL_PARAMETER (current
    STATE). chesapeake_depth denotes ENVIRONMENTAL_PARAMETER (current STATE).
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
- finding_id: F2
  issue_key: aa6bf27e0e-agali-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Agali riparian alder stand graph misclassifies study nodes
  description: The field experiment measured water content and net methane emission
    from the flooded soil. Relative sequence abundance describes the composition of
    its sampled surface-soil community. Both studies observed the same flooding experiment.
    agali_wet denotes ENVIRONMENTAL_PARAMETER (current STATE). agali_methane denotes
    ENVIRONMENTAL_PARAMETER (current STATE). agali_composition denotes COMMUNITY (current
    STATE). The new label for agali_composition is “Surface-soil bacterial community
    with higher read shares of Geomonas and Pelotalea during flooding”.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.nodes.label
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
- finding_id: F3
  issue_key: b43776b642-lincoln-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Lincoln pasture soil graph misclassifies study nodes
  description: The trial measured cumulative nitrous oxide nitrogen emission per unit
    surface area and nitrate nitrogen concentration in the upper 7.5 cm of soil. These
    quantities have distinct denominators. lincoln_pasture_gas denotes ENVIRONMENTAL_PARAMETER
    (current STATE). lincoln_pasture_nitrate denotes ENVIRONMENTAL_PARAMETER (current
    STATE).
  target_ids:
  - habitatmech:GOLD.b43776b642
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E7
  - E8
- finding_id: F4
  issue_key: 660a97fe3c-north-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: North Slope tundra bulk soil graph misclassifies study nodes
  description: Phillips observed heterotrophic CO₂ production in root-free organic
    and mineral soils amended with different types of litter. The graph labels refer
    to respiration by the assemblage. Its rate was estimated from changes in chamber
    CO₂. toolik_litter_organic denotes COMMUNITY_PROCESS (current STATE). toolik_litter_mineral
    denotes COMMUNITY_PROCESS (current STATE).
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E9
  - E10
- finding_id: F5
  issue_key: fd21f91e1f-kuorevesi-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Kuorevesi boreal forest furrow graph misclassifies the sampled B1 strata
  description: The upper 3 cm and underlying portion of the K2 furrow B1 are sampled
    soil strata. Table 5 gives distinct solid-soil organic carbon and phosphorus concentrations
    in centrifuged water. kuorevesi_furrow_b1_strata denotes HABITAT (current ENVIRONMENTAL_FACTOR).
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E11
  - E12
- finding_id: F6
  issue_key: 853ee40b1d-fairbanks-soil-study-node-types
  category: representation
  severity: minor
  certainty: confirmed
  status: open
  title: Fairbanks soil microcosms graph misclassifies study nodes
  description: At day 180 the authors compared extractable PCB congeners against untreated
    live soil. They detected greater disappearance of several congeners with willow
    roots and no statistically detectable excess loss with spruce. Both outcomes are
    measured soil chemical contrasts. fairbanks_pcb_willow denotes ENVIRONMENTAL_PARAMETER
    (current STATE). fairbanks_pcb_spruce denotes ENVIRONMENTAL_PARAMETER (current
    STATE).
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  field_paths:
  - causal_graphs.nodes.node_type
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E18
  - E19
actions:
- action_id: ACT1
  description: Apply the specified Chesapeake Bay marsh–forest transition node types.
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  finding_ids:
  - F1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
- action_id: ACT2
  description: Apply the specified Agali riparian alder stand node types. Update the
    assemblage label to preserve the relative read-share comparison.
  target_ids:
  - habitatmech:GOLD.aa6bf27e0e
  finding_ids:
  - F2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/trees_stand.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
- action_id: ACT3
  description: Apply the specified Lincoln pasture soil node types.
  target_ids:
  - habitatmech:GOLD.b43776b642
  finding_ids:
  - F3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
- action_id: ACT4
  description: Apply the specified North Slope tundra bulk soil node types.
  target_ids:
  - habitatmech:GOLD.660a97fe3c
  finding_ids:
  - F4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__9c49c281.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
- action_id: ACT5
  description: Apply the specified Kuorevesi boreal forest furrow node types.
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  finding_ids:
  - F5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
- action_id: ACT6
  description: Apply the specified Fairbanks soil microcosms node types.
  target_ids:
  - habitatmech:GOLD.853ee40b1d
  finding_ids:
  - F6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_microcosm.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Check each stable node identifier and new type against the review.
  - Confirm identical evidence, edges and older graphs, append one revision event,
    force the record canary and validate the overlay, record and session history.
checks:
- check_id: C1
  name: Reviewed and placed study inputs
  command: python .temp/soiltypes/base8.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
  summary: All eight record, overlay and prior review digests, owner-specific source
    rows and complete schema, inventory and path map agreed with the placed tree.
- check_id: C2
  name: Frozen soil focus inventory
  command: python .temp/soiltypes/census.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
  summary: All 236 source-pinned records were inspected for STATE. Twelve nodes occurred
    across five owners.
- check_id: C3
  name: Finding lineage
  command: python .temp/soiltypes/heads.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
  summary: Read canonical finding histories from 2807 reviewed source bundles and
    3327 placed bundles. Each new finding has a distinct family. No earlier disposition
    is proposed.
- check_id: C4
  name: Native projection
  command: python .temp/soiltypes/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
  summary: Six of 3,218 concepts have proposed node changes. Every path, older history
    entry, edge, predicate and evidence item is preserved.
- check_id: C5
  name: Strict projected records and native overlays
  command: just validate-strict on the eight projected records, and just validate-causal-all
    on the proposed overlays
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.aa6bf27e0e
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.660a97fe3c
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.e7812ea290
  - habitatmech:GOLD.1683146938
  - habitatmech:GOLD.853ee40b1d
  summary: The eight projected records passed closed validation. All six affected
    overlays passed the native overlay and target checks.
limitations:
- The whole-focus scan addressed only the uses of STATE. The substantive node review
  covered the eight selected studies.
- The original scientific studies, sampling designs, statistical results and existing
  evidence limitations are retained. The six findings concern graph representation.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T051524Z-chesapeake-marsh-forest-soil
  relationship: Original scientific review of the Chesapeake Bay marsh–forest transition
    study and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050353Z-agali-riparian-forest-flood
  relationship: Original scientific review of the Agali riparian alder stand study
    and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050005Z-lincoln-pasture-irrigation
  relationship: Original scientific review of the Lincoln pasture soil study and its
    evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T051118Z-brooks-range-tundra-bulk-soil
  relationship: Original scientific review of the North Slope tundra bulk soil study
    and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050536Z-kuorevesi-boreal-b-horizon
  relationship: Original scientific review of the Kuorevesi boreal forest furrow study
    and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050457Z-ansai-physical-soil-crust-rainfall
  relationship: Original scientific review of the Ansai physical soil crust study
    and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T050457Z-andean-organic-horizon-phosphorus
  relationship: Original scientific review of the Ecuadorian forest O horizon study
    and its evidence.
- repository: CultureBotAI/HabitatMech
  review_id: 20261216T035301Z-fairbanks-soil-microcosm-willow
  relationship: Original scientific review of the Fairbanks soil microcosms study
    and its evidence.
```
