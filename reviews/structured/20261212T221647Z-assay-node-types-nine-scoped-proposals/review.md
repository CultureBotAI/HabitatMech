# Assay node types: nine scoped corrections and remaining cohesion gap

- Review: 20261212T221647Z-assay-node-types-nine-scoped-proposals
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T21:16:48.407626Z
- Finished UTC: 2026-12-12T22:16:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Ten current nodes exceed the native STATE/QUALITY meanings. Nine source-specific corrections are prepared privately: the alpine DNA pool, cryoconite granule formation, dissolved-silicon release, two representations of one bulk-soil nitrogen-loss experiment, boreal carbon mineralization with its fitted Q10 response, a paramo litterbag assay with its fitted annual decay response, a salt-mine-isolate optical assay and a tropical-soil isotope-partitioning assay. The last two preserve maximum OD600 and calculated day-170 net carbon balance explicitly. The generic biofilm cohesion representation remains unselected. Both grouped findings remain open; no maintained graph or coverage changes.

## Scope And Provenance

The ten remaining selected STATE/QUALITY nodes, after separately prepared chemical-pool corrections and the separate unresolved mycelial-mass finding.

Selection: Explicit remaining cases from the bounded current overlay diagnostic; exact owner identifiers, not filename similarity, select records.
Coverage: partial; 10 reviewed / 10 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |
| ENVO:00002034 | data/habitats/aquatic/biofilm__cc6fe05a.yaml | generated | biofilm |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |
| habitatmech:GOLD.a964ef903a | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml | generated | boreal forest bulk soil |
| ENVO:03000038 | data/habitats/terrestrial/cryoconite_deposit.yaml | generated | cryoconite deposit |
| habitatmech:GOLD.cf61f100c6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml | generated | boreal forest mineral soil |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Exact owner capture and record/overlay agreement | passed | True | ENVO:00005741, ENVO:00002034, ENVO:00005802, habitatmech:GOLD.a964ef903a, ENVO:03000038, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, habitatmech:GOLD.1d9982b7bf, ENVO:00005778 | Actual terminal zero, all ten graph-equality assertions and source-input capture completed at clean dc13; receipt .temp/soil-causal-20261210/remaining-node-type-capture.json SHA256 7ab66e657b2541d124c39419d9f61cb56de730877d9d21d976b5c91aa4922d4a |
| Faithful replacement and maintained acceptance | skipped | True | ENVO:00005741, ENVO:00002034, ENVO:00005802, habitatmech:GOLD.a964ef903a, ENVO:03000038, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, habitatmech:GOLD.1d9982b7bf, ENVO:00005778 | Nine node representations are selected privately but unapplied. Generic biofilm cohesion, all actual events/history, generation and acceptance remain pending. Running baseline QC is not acceptance for these candidates. |
| Independent alpine projection | passed | True | ENVO:00005741 | Actual terminal zero. One node_type value changes; all other target fields and 3217 other complete concepts are equal. Proof .temp/soil-causal-20261210/alpine-marker-type-projection-proof.json SHA256 6a58f23007d9ead21b825daea4a44e840b2bc60087826bc904e42db047cc37dc |
| Private alpine overlay validation | passed | True | ENVO:00005741 | Actual zero exit; log .temp/soil-causal-20261210/alpine-marker-type-candidate-validation.log SHA256 8b40ec5f49f33630f429ecbc82fae302d07cc9cb9f628fc41499656cd6506063 |
| Independent cryoconite-probability projection | passed | True | ENVO:03000038 | Actual terminal zero; proof .temp/soil-causal-20261210/cryoconite-probability-projection-proof.json SHA256 4fecf24efa680e7376e4a7065f2ca94ac2338ff8dd6fe949d62692b024f35fe1 |
| Private cryoconite-probability overlay validation | passed | True | ENVO:03000038 | Actual zero exit; log .temp/soil-causal-20261210/cryoconite-probability-candidate-validation.log SHA256 05ce6704fec0b54d319ce39133088c98e1fd73f190c4fccbebc5f1cbff8f35d0 |
| Independent soilbedrock-release projection | passed | True | habitatmech:GOLD.1d9982b7bf | Actual terminal zero; proof .temp/soil-causal-20261210/soilbedrock-release-projection-proof.json SHA256 30f2d46b1c47ddb01ad42077194d742932f5c708d2ecc669fe324e04c52edb82 |
| Private soilbedrock-release overlay validation | passed | True | habitatmech:GOLD.1d9982b7bf | Actual zero exit; log .temp/soil-causal-20261210/soilbedrock-release-candidate-validation.log SHA256 a1e34144cda781887c6ed86d2bcb0780f05a6d2168433947f8eb47e7c9eb4b1c |
| Independent bulk-nitrogen-loss projection | passed | True | ENVO:00005802, habitatmech:GOLD.a964ef903a | Actual terminal zero; proof .temp/soil-causal-20261210/bulk-nitrogen-loss-projection-proof.json SHA256 363eef4de457fed0f891fec8be1f29202350546a927030c9d815ea484d55cda1 |
| Private bulk-nitrogen-loss overlay validation | passed | True | ENVO:00005802 | Actual zero exit; log .temp/soil-causal-20261210/bulk_soil-nitrogen-loss-candidate-validation.log SHA256 a79a633199896fdb2257ac0c171328535526d2acd3feaea4cd33a85fe864b887 |
| Private bulk-nitrogen-loss overlay validation | passed | True | habitatmech:GOLD.a964ef903a | Actual zero exit; log .temp/soil-causal-20261210/bulk_soil__6e19ccdc-nitrogen-loss-candidate-validation.log SHA256 17dd4d746a6edff0140a417224837c108998e667c7490782e636da535b83b100 |
| Independent boreal-q10 projection | passed | True | habitatmech:GOLD.cf61f100c6 | Actual terminal zero; proof .temp/soil-causal-20261210/boreal-q10-projection-proof.json SHA256 3aea67fc1be8150803ea8185235dcdcf2236ec291b9003c3a82ee3012c72e838 |
| Private boreal-q10 overlay validation | passed | True | habitatmech:GOLD.cf61f100c6 | Actual zero exit; log .temp/soil-causal-20261210/boreal-q10-candidate-validation.log SHA256 1aa6d78d1e0f439957475edfac9afa568ee9f12205e7ad4a9d396fd541edc68b |
| Independent paramo-decay projection | passed | True | habitatmech:GOLD.f792fe3780 | Actual terminal zero; proof .temp/soil-causal-20261210/paramo-decay-projection-proof.json SHA256 128e4316a3aa428f5ccecaeb0fe0cf529c24ed7aad32592812ec695d1eecf962 |
| Private paramo-decay overlay validation | passed | True | habitatmech:GOLD.f792fe3780 | Actual zero exit; log .temp/soil-causal-20261210/paramo-decay-candidate-validation.log SHA256 3c63d07259043c1d89d4feb22686a0b708aeef5e551131678b910c0819d34600 |
| Independent saltmine-od projection | passed | True | habitatmech:GOLD.a73e965336 | Actual terminal zero; proof .temp/soil-causal-20261210/saltmine-od-projection-proof.json SHA256 855d649a7e0f752b479d8350c41caf243c296a71458984f2dca724a7a7d48e18 |
| Private saltmine-od overlay validation | passed | True | habitatmech:GOLD.a73e965336 | Actual zero exit; log .temp/soil-causal-20261210/saltmine-od-candidate-validation.log SHA256 83bfa9330560d335922da5d8328148d2c3a48f27ae21ed190264c542457496d0 |
| Independent tropical-balance projection | passed | True | ENVO:00005778 | Actual terminal zero; proof .temp/soil-causal-20261210/tropical-balance-projection-proof.json SHA256 1dfa8a6d8b70b2a85a3bb7c7f4ba97090a8c82979b131e0dfe9ba99f98c7fc42 |
| Private tropical-balance overlay validation | passed | True | ENVO:00005778 | Actual zero exit; log .temp/soil-causal-20261210/tropical-balance-candidate-validation.log SHA256 9261d4f4664d5a6119c04184e90fd3bbdae559e59d9dac77e2cc5e60e97b6e2b |

## Scientific And Domain Assessments

### Bacterial 16S ribosomal-gene copy abundance

graph: concern. Targets: ENVO:00005741.

The current QUALITY assignment remains a concern. Reread primary Methods support CHEMICAL for this measured ribosomal-DNA pool. Only the type changes; gene-copy abundance, dry-soil denominator, marker scope and exclusions of expression, viable-cell counts and functional-protein claims are preserved. This is a source-specific proposal, not a rule for rates, fitted parameters or other assay outputs.

### cell-cell cohesion

graph: concern. Targets: ENVO:00002034.

Cell-cell cohesion denotes an intercellular aggregate property in the graph. The current node supplies no cellular bioenergetic or molecular steady-state description. A faithful alternative needs source-specific interpretation and must preserve the separate unresolved attachment and stress-selection scope findings.

### Third-harvest total nitrogen loss from soil bags

graph: concern. Targets: ENVO:00005802.

The current type remains a concern. A private source-specific proposal is now validated: Elemental CN analysis measures total soil-bag nitrogen. The node names this chemical pool, and the edge explicitly increases its third-harvest percentage loss. Initial-N denominator, September2015 endpoint and complete mesh treatment are retained. The two owners use one experiment; no nitrogen export pathway is isolated. It remains unapplied, and this is not full scientific acceptance of the owner.

### Third-harvest total nitrogen loss from soil bags

graph: concern. Targets: habitatmech:GOLD.a964ef903a.

The current type remains a concern. A private source-specific proposal is now validated: Elemental CN analysis measures total soil-bag nitrogen. The node names this chemical pool, and the edge explicitly increases its third-harvest percentage loss. Initial-N denominator, September2015 endpoint and complete mesh treatment are retained. The two owners use one experiment; no nitrogen export pathway is isolated. It remains unapplied, and this is not full scientific acceptance of the owner.

### Probability of morphologically scored granule formation

graph: concern. Targets: ENVO:03000038.

The current type remains a concern. A private source-specific proposal is now validated: Morphologically observed granule formation is the process. The treatment edge explicitly increases its probability; probability is not typed as a biological process. Water-only comparison, weekly scoring, strain random intercept and absence of an EPS intervention remain explicit. It remains unapplied, and this is not full scientific acceptance of the owner.

### Fitted laboratory temperature sensitivity of carbon mineralization

graph: concern. Targets: habitatmech:GOLD.cf61f100c6.

The current type remains a concern. A private source-specific proposal is validated: The node names laboratory carbon mineralization as a biological process. The edge explicitly increases_fitted_q10_of that process; the parameter is not typed as a process. The expanded description preserves the soil-carbon denominator, ten-day rate fitting and four-temperature range. Complete nutrient legacy, nested field replicates and exclusion of field-flux or nitrogen-only inference remain intact. It remains unapplied and does not establish complete owner acceptance.

### Bagged bay-leaf litter decay rate at Sumapaz

graph: concern. Targets: habitatmech:GOLD.f792fe3780.

The current type remains a concern. A private source-specific proposal is validated: The node names the actual bay-leaf surface-litterbag assay, fitting the native EXPERIMENTAL_FACTOR definition that includes an assay. Its edge explicitly decreases_fitted_annual_decay_constant_measured_by the assay. The description retains the fitted positive slope magnitude, initial-mass constraint and six collection times. Integrated mass loss is not recast as a specifically biological process; chamber effects remain distinct from an isolated temperature dose. It remains unapplied and does not establish complete owner acceptance.

### Maximum measured optical density of DSM 26770 cultures

graph: concern. Targets: habitatmech:GOLD.a73e965336.

The current type remains a concern. A private source-specific proposal is validated: The node names the plate-reader OD600 assay, within the native EXPERIMENTAL_FACTOR meaning. decreases_maximum_od600_measured_by retains the optical endpoint. Medium-specific blanks, initial normalization, uncorrected high readings, uncertain independent preculture replication and lack of orthogonal viability or biomass measures remain explicit. The complete medium/preculture comparison does not establish a single-ingredient, growth-rate or viability response. It remains unapplied and does not establish complete owner acceptance.

### Initial linear rate of dissolved silicon release from basalt

graph: concern. Targets: habitatmech:GOLD.1d9982b7bf.

The current type remains a concern. A private source-specific proposal is now validated: ICP-MS measures dissolved elemental silicon. The node names that chemical pool while the edge increases its initial release rate; the area/time-normalized values and uncertainty limits remain in the unchanged description. No species-level silicon chemistry or molecular mediator is inferred. It remains unapplied, and this is not full scientific acceptance of the owner.

### Calculated net laboratory carbon balance at day 170

graph: concern. Targets: ENVO:00005778.

The current type remains a concern. A private source-specific proposal is validated: The node names the stated 170-day incubation and isotope-partitioning assay, within the native EXPERIMENTAL_FACTOR meaning. increases_calculated_day_170_net_carbon_balance_in retains the accounting response: unrespired glucose-C minus primed native C, per initial SOC. This does not assert a directly measured stable pool, field stock or cellular state. Weekly and single additions differ in dose timing and per-pulse amount; independent field replication is not established. It remains unapplied and does not establish complete owner acceptance.

## Findings

### F1: Nine assay endpoints exceed the cellular STATE or QUALITY meanings

minor / open / confirmed; issue key: nine-soil-assay-endpoints-outside-cellular-state-quality.

The selected DNA-abundance, nitrogen-loss, granulation-probability, fitted-temperature-sensitivity, fitted-decay, optical-density, mineral-release-rate and net-carbon-balance nodes describe assay or derived quantities. Their present STATE/QUALITY assignments exceed the native cellular meanings. All nine now have validated private proposals: a DNA-pool type correction; granule formation with a probability predicate; dissolved silicon with an initial-release-rate predicate; two total-nitrogen pools with third-harvest percentage-loss predicates; carbon mineralization with a fitted-Q10 predicate; and three explicitly named assays with fitted annual-decay, maximum-OD600 and calculated net-carbon-balance predicates. Each preserves the measured quantity and limitations through a source-specific representation. None is applied, so the grouped finding remains open.

### F2: Intercellular cohesion is typed as a cellular molecular state

minor / open / confirmed; issue key: envo-00002034-intercellular-cohesion-state-type.

The cell_cell_cohesion node is an aggregate-level mechanical relationship, with no cellular steady-state scope established by its label or incident edge. Resolve its representation separately from the existing broad biofilm causal-scope finding; no new source support or replacement type is asserted here.

## Recommended Actions And Acceptance Checks

### R1

Apply the nine source-specific representations only after composition, native history, generation and required checks.

- Retain every stable graph/node/edge identifier and exact measured quantity, denominator, treatment and source limitation.
- For each proposed native type, demonstrate that the node denotes its named entity, process or assay without silently replacing a rate, ratio, probability or fitted parameter; preserve that quantity explicitly in the response predicate and description. Where this cannot be established, retain an explicit unresolved representation gap.
- Do not broaden STATE/QUALITY, introduce an indiscriminate fallback type, or force all measurements into CHEMICAL. Apply any justified correction through maintained overlays, actual history, canaries and required gates.

### R2

Resolve the generic biofilm cohesion node with a precise source-supported scope.

- Keep the ENVO biofilm owner distinct from BTO:0002690 and the soil-biofilm owner.
- Assess cohesion as an intercellular property against the existing native types without assuming it is a cellular steady state.
- Preserve the separate unresolved causal-scope finding and do not claim a one-field type repair establishes full biofilm-mechanism support.

### R3

Apply the reviewed alpine DNA-pool type correction through its maintained overlay.

- Recheck candidate/source hashes and compose against the eventual execution base; this candidate is outside the twenty-four-owner batch.
- Change only the selected node type, preserve stable IDs and all scientific text, and append an actual UPDATE_CAUSAL_GRAPH event and native session history.
- Force and inspect the complete canary, regenerate and render through native commands, and pass required checks before recording applied disposition.
- The grouped nine-node finding must remain open for uncorrected members; do not mark it resolved based on this one owner.

### R4

Apply the reviewed cryoconite-probability representation through the maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base. These proposals are outside the twenty-four-owner application plan.
- Change only each selected node label/type and response predicate. Retain stable IDs, all descriptions/evidence and the exact measured quantity; append actual UPDATE_CAUSAL_GRAPH events and native session history.
- Force and read complete canaries; regenerate and render through native commands and pass required gates before applied disposition.
- Keep the grouped finding open for uncorrected members; no structural pass or single corrected owner resolves the remaining cases.

### R5

Apply the reviewed soilbedrock-release representation through the maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base. These proposals are outside the twenty-four-owner application plan.
- Change only each selected node label/type and response predicate. Retain stable IDs, all descriptions/evidence and the exact measured quantity; append actual UPDATE_CAUSAL_GRAPH events and native session history.
- Force and read complete canaries; regenerate and render through native commands and pass required gates before applied disposition.
- Keep the grouped finding open for uncorrected members; no structural pass or single corrected owner resolves the remaining cases.

### R6

Apply the reviewed bulk-nitrogen-loss representation through the maintained overlays.

- Recheck source/candidate hashes and compose against the eventual execution base. These proposals are outside the twenty-four-owner application plan.
- Change only each selected node label/type and response predicate. Retain stable IDs, all descriptions/evidence and the exact measured quantity; append actual UPDATE_CAUSAL_GRAPH events and native session history.
- Force and read complete canaries; regenerate and render through native commands and pass required gates before applied disposition.
- Keep the grouped finding open for uncorrected members; no structural pass or single corrected owner resolves the remaining cases.

### R7

Apply the reviewed boreal-q10 representation through its maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base; this proposal is outside the twenty-four-owner application plan.
- Change only the reviewed node label/type/description and response predicate; preserve stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native session history.
- Preserve the exact fitted quantity and its experimental scope in the predicate/description. Do not infer a new molecular or microbial mediator.
- Force and read complete canaries, regenerate and render through native commands, and pass required gates before an applied disposition. The grouped finding remains open for uncorrected members.

### R8

Apply the reviewed paramo-decay representation through its maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base; this proposal is outside the twenty-four-owner application plan.
- Change only the reviewed node label/type/description and response predicate; preserve stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native session history.
- Preserve the exact fitted quantity and its experimental scope in the predicate/description. Do not infer a new molecular or microbial mediator.
- Force and read complete canaries, regenerate and render through native commands, and pass required gates before an applied disposition. The grouped finding remains open for uncorrected members.

### R9

Apply the reviewed saltmine-od representation through its maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base; this proposal is outside the twenty-four-owner application plan.
- Change only the reviewed node label/type/description and response predicate; preserve stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native session history.
- Preserve the exact optical or calculated endpoint and experimental scope. Do not infer a new biomass, viability, persistent-carbon, molecular or microbial mediator claim.
- Force and read complete canaries, regenerate and render through native commands, and pass required gates before an applied disposition. The grouped finding remains open until every selected member is corrected.

### R10

Apply the reviewed tropical-balance representation through its maintained overlay.

- Recheck source/candidate hashes and compose against the eventual execution base; this proposal is outside the twenty-four-owner application plan.
- Change only the reviewed node label/type/description and response predicate; preserve stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native session history.
- Preserve the exact optical or calculated endpoint and experimental scope. Do not infer a new biomass, viability, persistent-carbon, molecular or microbial mediator claim.
- Force and read complete canaries, regenerate and render through native commands, and pass required gates before an applied disposition. The grouped finding remains open until every selected member is corrected.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alpine_soil.yaml; Complete current components and equal maintained overlay; alpine_soil_zhong2018_warming_assays/alpine_soil_zhong2018_bacterial_marker | supports | The soil-normalized 16S DNA copy abundance is an assay quantity. It is not established as a measurable cellular-component attribute that modulates the mechanism. Any gene-entity representation must retain its broad marker identity and distinguish abundance from expression, viable cells and nitrogen-cycle function. |
| E2 | data/habitats/aquatic/biofilm__cc6fe05a.yaml; Complete current components and equal maintained overlay; biofilm_eps_gradient_structuring/cell_cell_cohesion | supports | Cell-cell cohesion denotes an intercellular aggregate property in the graph. The current node supplies no cellular bioenergetic or molecular steady-state description. A faithful alternative needs source-specific interpretation and must preserve the separate unresolved attachment and stress-selection scope findings. |
| E3 | data/habitats/terrestrial/bulk_soil.yaml; Complete current components and equal maintained overlay; bulk_soil_boreal_mesh_access_nitrogen_loss/bulk_soil_boreal_third_harvest_nitrogen_loss | supports | The percentage net nitrogen loss from bags is a change relative to the initial bag total. It is neither a cellular molecular steady state nor an identified nitrogen-export or mineralization pathway. |
| E4 | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml; Complete current components and equal maintained overlay; boreal_bulk_mesh_access_nitrogen_loss/boreal_bulk_third_harvest_nitrogen_loss | supports | The same mesh-access experiment supplies the percentage net nitrogen-loss endpoint. The boreal and generic bulk-soil graphs are two applications of one experiment, not independent replication. STATE does not denote this bag-level calculated loss. |
| E5 | data/habitats/terrestrial/cryoconite_deposit.yaml; Complete current components and equal maintained overlay; cryoconite_wejnerowski2023_mineral_granulation_assay/cryoconite_wejnerowski2023_granule_probability | supports | The modeled probability of morphologically scored granule formation is not an attribute of a cellular component. A representation of granule formation itself would need to retain the probability endpoint and avoid implying EPS mediation or a field process. |
| E6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml; Complete current components and equal maintained overlay; boreal_mineral_fertigation_respiration/boreal_mineral_fitted_q10 | supports | The fitted Q10 summarizes carbon-normalized laboratory CO2 measurements across temperatures. It is a fitted response parameter, not a bioenergetic or molecular state of a cell, a direct field flux, or a chemical species. |
| E7 | data/habitats/terrestrial/paramo_soil.yaml; Complete current components and equal maintained overlay; paramo_soil_lasso2021_sumapaz_otc/paramo_soil_lasso2021_bay_decay | supports | The fitted annual bagged-litter decay constant is an integrated field mass-loss parameter, not a measurable cellular-component attribute. It does not isolate a microbial process from physical or photochemical loss. |
| E8 | data/habitats/terrestrial/soil__1b8be4ed.yaml; Complete current components and equal maintained overlay; saltmine_thanakarn2026_isolate_medium_response/saltmine_thanakarn2026_maximum_od | supports | Maximum broth OD600 is an optical measurement on a culture. Its high-range nonlinearity and absence of cell-count or viability measurements remain explicit; it is not a cellular-component quality, a viable-cell count or an identified metabolic process. |
| E9 | data/habitats/terrestrial/soil_bedrock_interface.yaml; Complete current components and equal maintained overlay; soilbedrock_olsson2015_isolate_basalt_assay/soilbedrock_olsson2015_initial_si_release | supports | The initial linear dissolved-silicon release rate is a mineral-assay response normalized by area and time. It is not a cellular-component attribute. Retyping it as the chemical silicon would conflate a rate with material unless its precise measured meaning is separately preserved. |
| E10 | data/habitats/terrestrial/tropical_soil.yaml; Complete current components and equal maintained overlay; tropical_soil_glucose_input_timing/tropical_calculated_net_carbon_balance | supports | The difference between unrespired added glucose-C and primed native C is a calculated incubation balance. It is not a cellular molecular steady state, a measured stable chemical pool or long-term field sequestration. |
| E11 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum STATE and QUALITY and available entity/process categories | supports | STATE is specifically a bioenergetic or molecular state of the cell; QUALITY is a measurable cellular-component attribute that modulates a mechanism. Neither is a generic bucket for any observed or modeled outcome. No enum change or automatic entity/process reassignment is made. |
| E12 | .temp/soil-causal-20261210/remaining-node-type-prior-index.json; All selected target findings in seventeen exact-current-target bundles; not complete prior review prose | supports | The ignored-inclusive canonical index and selected findings were read. Earlier findings concern identity, hierarchy, citation, graph addition, assemblage types and general biofilm causal scope. They do not specifically describe these ten selected STATE/QUALITY mismatches. This is a bounded current-target index, not an exhaustive source-lineage search. Prior dispositions are unchanged. |
| E13 | reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml; Targets, three findings and limitations only | supports | The predecessor targets the retired GOLD.69fe6ee47b identity. Its selected findings concern citation, habitat identity and graph addition, not the probability-node type. The later eighteen-owner review records their scoped resolution for ENVO:03000038. No primary-source reread or broad reassessment is claimed. |
| E14 | .temp/soil-causal-20261210/remaining-node-type-capture.json; Actual source capture and record/overlay graph equality assertions | supports | The capture completed with exit zero at clean dc13. All ten exact current identifiers were resolved and each complete generated graph equals its maintained overlay. This preservation check does not establish scientific acceptance or validate a replacement representation. |
| E15 | .temp/soil-causal-20261210/alpine-zhong2018-original.pdf; Original PDF pp4449-4450, Methods2.2-2.4; DOI10.5194/bg-15-4447-2018 | supports | Extracted soil DNA is the qPCR template. The retained marker denotes a DNA pool quantified per dry-soil mass; it is not a cellular-component attribute mediating the warming response. |
| E16 | .temp/soil-causal-20261210/alpine-marker-type-projection-proof.json; Whole target and complete-corpus native comparison | supports | The only semantic difference is QUALITY to CHEMICAL on the existing alpine ribosomal-DNA node. Existing labels, descriptions, edges, evidence and history remain equal. |
| E17 | .temp/soil-causal-20261210/alpine-marker-type-source-reading.json; Selected primary reading, exact cached object and prior finding lineage | supports | The original and registered local object match the recorded hash. Historical ingestion was exit2 with Drive pending; no refreshed sharing claim. The earlier alpine/paramo graph-addition finding remains resolved. |
| E18 | .temp/soil-causal-20261210/cryoconite-wejnerowski2023-accepted-original.pdf; Accepted manuscript Methods138-215, Results254-273, Discussion274-329 and Figure3 PDFpage30; DOI:10.1111/jpy.13372 | supports | Morphologically observed granule formation is the process. The treatment edge explicitly increases its probability; probability is not typed as a biological process. Water-only comparison, weekly scoring, strain random intercept and absence of an EPS intervention remain explicit. |
| E19 | .temp/soil-causal-20261210/cryoconite-probability-projection-proof.json; Whole target and complete-corpus native comparison | supports | Only node label, node type and incident response predicate change for 1 owner(s). All descriptions, evidence, stable IDs and history remain equal; 3217 other complete concepts are identical. |
| E20 | .temp/soil-causal-20261210/cryoconite-probability-source-reading.json; Exact source/image hashes, read scope and acquisition status | supports | Source-specific bounded reading with retained experimental limits. Existing originals are reused without upload or acquisition retries. The cryoconite original remains user-selected local only; the other two local imports have no refreshed sharing claim. |
| E21 | .temp/soil-causal-20261210/soilbedrock-olsson2015-repository-original.pdf; Original Methods2.5-2.8, Results3.5 and visually inspected Table3, PDFpage11; DOI:10.4236/aim.2015.513089 | supports | ICP-MS measures dissolved elemental silicon. The node names that chemical pool while the edge increases its initial release rate; the area/time-normalized values and uncertainty limits remain in the unchanged description. No species-level silicon chemistry or molecular mediator is inferred. |
| E22 | .temp/soil-causal-20261210/soilbedrock-release-projection-proof.json; Whole target and complete-corpus native comparison | supports | Only node label, node type and incident response predicate change for 1 owner(s). All descriptions, evidence, stable IDs and history remain equal; 3217 other complete concepts are identical. |
| E23 | .temp/soil-causal-20261210/soilbedrock-release-source-reading.json; Exact source/image hashes, read scope and acquisition status | supports | Source-specific bounded reading with retained experimental limits. Existing originals are reused without upload or acquisition retries. The cryoconite original remains user-selected local only; the other two local imports have no refreshed sharing claim. |
| E24 | .temp/soil-causal-20261210/boreal-bulk-roots-2019-original.xml; Original JATS Experimental design, Total C,N,SOM and pH, statistical Methods, Decomposition and microbial decomposers, and Figure2b; DOI:10.1038/s41467-019-11993-1 | supports | Elemental CN analysis measures total soil-bag nitrogen. The node names this chemical pool, and the edge explicitly increases its third-harvest percentage loss. Initial-N denominator, September2015 endpoint and complete mesh treatment are retained. The two owners use one experiment; no nitrogen export pathway is isolated. |
| E25 | .temp/soil-causal-20261210/bulk-nitrogen-loss-projection-proof.json; Whole target and complete-corpus native comparison | supports | Only node label, node type and incident response predicate change for 2 owner(s). All descriptions, evidence, stable IDs and history remain equal; 3216 other complete concepts are identical. |
| E26 | .temp/soil-causal-20261210/bulk-nitrogen-loss-source-reading.json; Exact source/image hashes, read scope and acquisition status | supports | Source-specific bounded reading with retained experimental limits. Existing originals are reused without upload or acquisition retries. The cryoconite original remains user-selected local only; the other two local imports have no refreshed sharing claim. |
| E27 | .temp/soil-causal-20261210/boreal-mineral-coucheney-original.xml; Original JATS site, soil sampling, incubation, statistical and field-flux Methods prose; temperature-sensitivity Results, Table2 and Figure2 image; DOI:10.1002/ece3.895 | supports | The node names laboratory carbon mineralization as a biological process. The edge explicitly increases_fitted_q10_of that process; the parameter is not typed as a process. The expanded description preserves the soil-carbon denominator, ten-day rate fitting and four-temperature range. Complete nutrient legacy, nested field replicates and exclusion of field-flux or nitrogen-only inference remain intact. |
| E28 | .temp/soil-causal-20261210/boreal-q10-projection-proof.json; Whole target and complete-corpus native comparison | supports | Exactly the selected node label/type/description and incident response predicate change. Stable IDs, evidence, remaining descriptions and history stay equal; 3217 other complete concepts are identical. |
| E29 | .temp/soil-causal-20261210/boreal-q10-source-reading.json; Exact source/image hashes, read scope and existing acquisition status | supports | Source-specific reading of an existing registered original; no new acquisition or upload. Source limitations, uninspected materials and the precise measured response remain explicit. |
| E30 | .temp/soil-causal-20261210/paramo-lasso2021-original.pdf; Original PDF Study Site, Experimental Warming, Environmental Monitoring, Decomposition Rate and Statistical Methods; decomposition Results; Table1 and Figures3D/8B on pages9,10,16; DOI:10.3389/fevo.2021.615006 | supports | The node names the actual bay-leaf surface-litterbag assay, fitting the native EXPERIMENTAL_FACTOR definition that includes an assay. Its edge explicitly decreases_fitted_annual_decay_constant_measured_by the assay. The description retains the fitted positive slope magnitude, initial-mass constraint and six collection times. Integrated mass loss is not recast as a specifically biological process; chamber effects remain distinct from an isolated temperature dose. |
| E31 | .temp/soil-causal-20261210/paramo-decay-projection-proof.json; Whole target and complete-corpus native comparison | supports | Exactly the selected node label/type/description and incident response predicate change. Stable IDs, evidence, remaining descriptions and history stay equal; 3217 other complete concepts are identical. |
| E32 | .temp/soil-causal-20261210/paramo-decay-source-reading.json; Exact source/image hashes, read scope and existing acquisition status | supports | Source-specific reading of an existing registered original; no new acquisition or upload. Source limitations, uninspected materials and the precise measured response remain explicit. |
| E33 | .temp/soil-causal-20261210/saltmine-thanakarn2026-epmc.xml; Original JATS Methods2.1,2.2,2.3,2.6; original DOCX S1,S5,S7 headers, exact DSM26770 rows and S7 footnote; DOI:10.3389/fbioe.2026.1923905 | supports | The node names the plate-reader OD600 assay, within the native EXPERIMENTAL_FACTOR meaning. decreases_maximum_od600_measured_by retains the optical endpoint. Medium-specific blanks, initial normalization, uncorrected high readings, uncertain independent preculture replication and lack of orthogonal viability or biomass measures remain explicit. The complete medium/preculture comparison does not establish a single-ingredient, growth-rate or viability response. |
| E34 | .temp/soil-causal-20261210/saltmine-od-projection-proof.json; Whole target and complete-corpus native comparison | supports | Exactly the selected node label/type/description and incident response predicate change. Stable IDs, evidence, remaining descriptions and history stay equal; 3217 other complete concepts are identical. |
| E35 | .temp/soil-causal-20261210/saltmine-od-source-reading.json; Exact source hashes, bounded read scope and existing acquisition status | supports | Existing original evidence reused without acquisition or publication retry. No refreshed sharing claim, supplement rendering, raw-data audit or full owner acceptance. |
| E36 | .temp/soil-causal-20261210/saltmine-thanakarn2026-supplement-epmc.docx; Original DOCX XML TableS1,S5,S7 complete headers, DSM26770 rows and S7 footnote | supports | At28C recommended medium514 gives maximumOD3.394(SD0.624) and LB20 gives1.862(SD0.180), n6. S7 labels the maximum Decrease at itsP&lt;0.01 threshold and specific growth rate Similar. No rendered-DOCX or exact strain-specific adjustedP claim. |
| E37 | .temp/soil-causal-20261210/forest-bulk-qiao-2014-original.pdf; Original PDF Soils, Experimental design, CO2 analysis, Calculations, Statistics, selected Results including Net C balance; Figure1g page6 and full caption page7; DOI:10.1111/gcb.12458 | supports | The node names the stated 170-day incubation and isotope-partitioning assay, within the native EXPERIMENTAL_FACTOR meaning. increases_calculated_day_170_net_carbon_balance_in retains the accounting response: unrespired glucose-C minus primed native C, per initial SOC. This does not assert a directly measured stable pool, field stock or cellular state. Weekly and single additions differ in dose timing and per-pulse amount; independent field replication is not established. |
| E38 | .temp/soil-causal-20261210/tropical-balance-projection-proof.json; Whole target and complete-corpus native comparison | supports | Exactly the selected node label/type/description and incident response predicate change. Stable IDs, evidence, remaining descriptions and history stay equal; 3217 other complete concepts are identical. |
| E39 | .temp/soil-causal-20261210/tropical-balance-source-reading.json; Exact source hashes, bounded read scope and existing acquisition status | supports | Existing original evidence reused without acquisition or publication retry. No refreshed sharing claim, supplement rendering, raw-data audit or full owner acceptance. |

## Limits And Additional Notes

- The ten complete current records were read by their non-graph components plus matching complete maintained graphs. That preservation reading is not a fresh whole-record scientific audit.
- Bounded Zhong, Wejnerowski, Olsson-Francis, Adamczyk, Coucheney and Lasso readings are preserved. This revision adds original Thanakarn Methods and selected supplementary rows, plus Qiao Methods/results and Figure1. Exact scopes are recorded; no new whole-paper, raw-data or complete supplement audit is claimed.
- The exact-current-target archive index includes hidden and ignored files. Only selected findings were read from those seventeen bundles, plus selected fields of the retired-owner cryoconite proposal; no exhaustive historical lineage or external issue search is claimed.
- The generic biofilm record is ENVO:00002034 at aquatic/biofilm__cc6fe05a.yaml. A preliminary basename lookup read the separate BTO owner and was rejected by graph comparison before this capture; BTO is outside this review.
- Separate measured-pool proposals and the unresolved boreal mycelial-mass finding remain separate. These nine corrections and this review are outside the twenty-four-owner application plan.
- The tropical cumulative-priming and glucose-to-CO2-fraction nodes remain COMMUNITY_PROCESS and need a separate source-specific representation assessment. Their labels denote operational quantities; they are outside this selected STATE/QUALITY correction. No whole-graph or whole-corpus semantic acceptance is claimed.
- No maintained file, curation event, session history, external issue or graph coverage changed. Both new findings remain open.
- This private v6 supersedes the unsaved v5 draft only. No version is yet an immutable canonical bundle; no published review is edited and prior saved finding dispositions remain unchanged.
- The source-specific restructuring does not create a catch-all type or a blanket CHEMICAL/process/assay rule. Generic biofilm cohesion remains unselected, and the separate broad biofilm causal-scope finding stays unresolved.
- An initial cryoconite basename read inspected the separate GOLD.2e404ba6a0 overlay. Exact identifier lookup selected ENVO:03000038 at cryoconite_deposit.yaml before candidate preparation; no change to the neighboring owner is proposed.
- Coucheney original Methods prose defines Q10 and the incubation Methods refer to its fitting. The XML stores the two displayed equations as images; those formula pixels were not read or newly acquired. No re-fitting or new algebraic claim is made.
- Salt-mine source provenance is preserved without a new BacDive audit. Tropical PREGO missing labels and biological roles were not resolved. These selected endpoint corrections do not supply complete scientific acceptance of either owner.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T221647Z-assay-node-types-nine-scoped-proposals
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Assay node types: nine scoped corrections and remaining cohesion gap'
started_at: '2026-12-12T21:16:48.407626Z'
finished_at: '2026-12-12T22:16:47Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent semantic assessment of complete current record components,
    native type definitions and selected primary-source methods/results/images. This
    is not an independent review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: 'Ten current nodes exceed the native STATE/QUALITY meanings. Nine source-specific
  corrections are prepared privately: the alpine DNA pool, cryoconite granule formation,
  dissolved-silicon release, two representations of one bulk-soil nitrogen-loss experiment,
  boreal carbon mineralization with its fitted Q10 response, a paramo litterbag assay
  with its fitted annual decay response, a salt-mine-isolate optical assay and a tropical-soil
  isotope-partitioning assay. The last two preserve maximum OD600 and calculated day-170
  net carbon balance explicitly. The generic biofilm cohesion representation remains
  unselected. Both grouped findings remain open; no maintained graph or coverage changes.'
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/alpine_soil.yaml
    sha256: 62c31c2d3ea461d434ffc6c9be8e10d90d292c019f6520b132de7870036d9fc0
    role: context
  - path: curation/causal_graphs/biofilm.yaml
    sha256: 392ccc17713582c983fb8ad744a752cfa4fce7a21ba40a5671b553589c744f91
    role: context
  - path: curation/causal_graphs/bulk_soil.yaml
    sha256: b5a6972ab11bfe76246151177466dfd9f6c08ea12b0d77c6ad642111b259b9ef
    role: context
  - path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    sha256: 2eec55c674aa9dc2a86420b02d9f860cb0e9f03bd84fb289e592b686a317c958
    role: context
  - path: curation/causal_graphs/cryoconite_deposit.yaml
    sha256: ad874e0e35fa674c888b9a176ea95ef290cabf5b4cc008d019ec804383c39180
    role: context
  - path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    sha256: e099eda149322062e3ce7694d9b300c64c6152796a4f4856f7f46e0f35b5e3ba
    role: context
  - path: curation/causal_graphs/paramo_soil.yaml
    sha256: 46ea786aa88919c2205e3e359f46e1dcf424d52b019adb806b30a511ac6c6c70
    role: context
  - path: curation/causal_graphs/soil__1b8be4ed.yaml
    sha256: 9a062aa69b8c26189a7a489927ea6e36203bf14377fb7abc206c310f6fce717d
    role: context
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: 724384c92b137fd93ddf182b69bfc488c28649ddad7c5d057337a19fe7f81700
    role: context
  - path: curation/causal_graphs/tropical_soil.yaml
    sha256: a5bd81902bc785c2a8c560a1ed9514e86623daaaece0fe82a1e7e2105c19896a
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/biofilm__cc6fe05a.yaml
    sha256: 79267bbdfe7511475a0bc65a4293e15ba10019c24cf637ff267041a7d4640ff2
    role: target
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 0d88a940ec213f2833c9d8b7030710acdd2214484199a3ae59b6af11d4aae975
    role: target
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: 86fe7b9d94a0a7cb9ce0afa089f4842997955e52c499977b006f8219839e77e9
    role: target
  - path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
    sha256: 006b23dbaef7dd9faf63e4ced37024dfdbbba487f433c7bac5c6100b8e0ffd49
    role: target
  - path: data/habitats/terrestrial/cryoconite_deposit.yaml
    sha256: c29cf810d59190aacf13843db9bbc4df06d7a6efcc9ef0d8fdddffd9fc99452f
    role: target
  - path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    sha256: 90294ca59046f1e66dfe7ff15f6044ad53d5ac8bbd078924fe8ee16fc2ba0abd
    role: target
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: eff592037bd13b0f37b0ebaefccffa72fdda881376c6e9e9948f8318d1231111
    role: target
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: 5963eef393a15f8cc5b4ddbcf6b16c87b74b5db0f834e4ef16c74f4db1b6f65e
    role: target
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: fd0b4d891dbeabd25b4d42ee1fc7800407808a6e142f3c0416a19a328271d256
    role: target
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: 060bd6c9113e7e43f6282ebbb1c398651736c735a672cb263fd8678debca3ebf
    role: target
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261011T225542Z-biofilm__cc6fe05a/review.yaml
    sha256: 5ef298834f4417e7b9ee5d3997156f7d0419ad6ffdbf4649564539f7febb31cc
    role: context
  - path: reviews/structured/20261011T233033Z-biofilm__cc6fe05a-followup/review.yaml
    sha256: 90c507faa5e8ce69e111ddde395842e8d98a0b0d9e44976f83e82084ba2e3d0d
    role: context
  - path: reviews/structured/20261210T152529Z-forest-subsoil-parent-citation-and-definition-audit/review.yaml
    sha256: 44aceba1d06baee98d2f0c51bf8ff015930ed471ba2efcb4b4ef967cb742404b
    role: context
  - path: reviews/structured/20261210T164003Z-forest-bulk-context-parent-audit/review.yaml
    sha256: 1a1095da27597ecd31c95a8150d67d5c15de045c0a90abfe9f7358509045f3ee
    role: context
  - path: reviews/structured/20261210T165157Z-tropical-soil-causal-enrichment-assessment/review.yaml
    sha256: 8996cb098b0dbb2790f7ce3945a2423e86fd8bdff4ab2b45a4dec131aec88af4
    role: context
  - path: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
    sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
    role: context
  - path: reviews/structured/20261210T172409Z-boreal-tropical-bulk-applied-graphs/review.yaml
    sha256: 8a447fe50219c36720b0457584e2f98257726aa7e17b24c79a61e74356b4d6b4
    role: context
  - path: reviews/structured/20261210T172922Z-bulk-and-plantation-soil-causal-audit/review.yaml
    sha256: 2cc1b1b9ecff230504c8cb9758ffb37289cc78caf3f1a1fe6d061d371fce0a38
    role: context
  - path: reviews/structured/20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment/review.yaml
    sha256: ac81cbc8de1b52597a914fd2cdcaf1aa522c0cca591aeabb4ffead62ad008285
    role: context
  - path: reviews/structured/20261210T223210Z-soil-bedrock-interface-evidence-audit/review.yaml
    sha256: c9ceb383b91f005e4ad8ce44b18d4338e72f405457dc64d80edc8a70ae24ff59
    role: context
  - path: reviews/structured/20261210T224723Z-soil-bedrock-interface-applied-citations/review.yaml
    sha256: 96d4706d351922993e2d111ec4c89dbfeffccdbce964c3e9b7fdec39dd97c1df
    role: context
  - path: reviews/structured/20261211T123648Z-alpine-paramo-graphs-rebased/review.yaml
    sha256: fe040bd14fdf12bcf8be917f96215fdba01d147bdc190d4814016eda4cb9725c
    role: context
  - path: reviews/structured/20261211T125641Z-saltmine-soil-evidence-rebased/review.yaml
    sha256: f738ef88724886648c2d7823630048aef30ccde2c7b6c09308e995a526963e8c
    role: context
  - path: reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml
    sha256: 1dca58e7b30648397b7e94e34d95391ae29f67445e929a435123c74145a41f23
    role: context
  - path: reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
    sha256: fa00e94589523ac0cf971545545c6a26983f7a961ee049a7ff433c451a77a99b
    role: context
  - path: reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
    sha256: b8ea050004c8bc3ea3b175c9338b042280a039888ac86f1dfd98784c7603c6d3
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00005741
  path: data/habitats/terrestrial/alpine_soil.yaml
  label: alpine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00002034
  path: data/habitats/aquatic/biofilm__cc6fe05a.yaml
  label: biofilm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00005802
  path: data/habitats/terrestrial/bulk_soil.yaml
  label: bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.a964ef903a
  path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  label: boreal forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:03000038
  path: data/habitats/terrestrial/cryoconite_deposit.yaml
  label: cryoconite deposit
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.cf61f100c6
  path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  label: boreal forest mineral soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.f792fe3780
  path: data/habitats/terrestrial/paramo_soil.yaml
  label: paramo soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.a73e965336
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  label: salt mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.1d9982b7bf
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  label: soil-bedrock interface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00005778
  path: data/habitats/terrestrial/tropical_soil.yaml
  label: tropical soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type definitions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: The ten remaining selected STATE/QUALITY nodes, after separately prepared
    chemical-pool corrections and the separate unresolved mycelial-mass finding.
  selection: Explicit remaining cases from the bounded current overlay diagnostic;
    exact owner identifiers, not filename similarity, select records.
  coverage: partial
  population_size: 10
  reviewed_target_ids:
  - ENVO:00005741
  - ENVO:00002034
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - ENVO:03000038
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005778
  exclusions:
  - target: Complete scientific acceptance of graphs, source observations, protein
      examples and every other native node type
    reason: This assessment concerns selected node meanings. Primary passages were
      reread for nine scoped proposals; other experiments, taxonomy, source membership
      and graph assignments are not fully re-audited.
checks:
- check_id: C1
  name: Exact owner capture and record/overlay agreement
  command: uv run python .temp/soil-causal-20261210/capture_remaining_node_type_cases.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:00002034
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - ENVO:03000038
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005778
  summary: Actual terminal zero, all ten graph-equality assertions and source-input
    capture completed at clean dc13; receipt .temp/soil-causal-20261210/remaining-node-type-capture.json
    SHA256 7ab66e657b2541d124c39419d9f61cb56de730877d9d21d976b5c91aa4922d4a
- check_id: C2
  name: Faithful replacement and maintained acceptance
  status: skipped
  required: true
  target_ids:
  - ENVO:00005741
  - ENVO:00002034
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - ENVO:03000038
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005778
  summary: Nine node representations are selected privately but unapplied. Generic
    biofilm cohesion, all actual events/history, generation and acceptance remain
    pending. Running baseline QC is not acceptance for these candidates.
- check_id: C3
  name: Independent alpine projection
  command: uv run python .temp/soil-causal-20261210/project_alpine_marker_type.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: Actual terminal zero. One node_type value changes; all other target fields
    and 3217 other complete concepts are equal. Proof .temp/soil-causal-20261210/alpine-marker-type-projection-proof.json
    SHA256 6a58f23007d9ead21b825daea4a44e840b2bc60087826bc904e42db047cc37dc
- check_id: C4
  name: Private alpine overlay validation
  command: just validate-causal .temp/soil-causal-20261210/alpine-marker-type-candidate/alpine_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  summary: Actual zero exit; log .temp/soil-causal-20261210/alpine-marker-type-candidate-validation.log
    SHA256 8b40ec5f49f33630f429ecbc82fae302d07cc9cb9f628fc41499656cd6506063
- name: Independent cryoconite-probability projection
  command: uv run python .temp/soil-causal-20261210/project_cryoconite_probability_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/cryoconite-probability-projection-proof.json
    SHA256 4fecf24efa680e7376e4a7065f2ca94ac2338ff8dd6fe949d62692b024f35fe1
  check_id: C5
- name: Private cryoconite-probability overlay validation
  command: just validate-causal .temp/soil-causal-20261210/cryoconite-probability-candidate/cryoconite_deposit.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:03000038
  summary: Actual zero exit; log .temp/soil-causal-20261210/cryoconite-probability-candidate-validation.log
    SHA256 05ce6704fec0b54d319ce39133088c98e1fd73f190c4fccbebc5f1cbff8f35d0
  check_id: C6
- name: Independent soilbedrock-release projection
  command: uv run python .temp/soil-causal-20261210/project_soilbedrock_release_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/soilbedrock-release-projection-proof.json
    SHA256 30f2d46b1c47ddb01ad42077194d742932f5c708d2ecc669fe324e04c52edb82
  check_id: C7
- name: Private soilbedrock-release overlay validation
  command: just validate-causal .temp/soil-causal-20261210/soilbedrock-release-candidate/soil_bedrock_interface.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  summary: Actual zero exit; log .temp/soil-causal-20261210/soilbedrock-release-candidate-validation.log
    SHA256 a1e34144cda781887c6ed86d2bcb0780f05a6d2168433947f8eb47e7c9eb4b1c
  check_id: C8
- name: Independent bulk-nitrogen-loss projection
  command: uv run python .temp/soil-causal-20261210/project_bulk_nitrogen_loss_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/bulk-nitrogen-loss-projection-proof.json
    SHA256 363eef4de457fed0f891fec8be1f29202350546a927030c9d815ea484d55cda1
  check_id: C9
- name: Private bulk-nitrogen-loss overlay validation
  command: just validate-causal .temp/soil-causal-20261210/bulk-nitrogen-loss-candidate/bulk_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005802
  summary: Actual zero exit; log .temp/soil-causal-20261210/bulk_soil-nitrogen-loss-candidate-validation.log
    SHA256 a79a633199896fdb2257ac0c171328535526d2acd3feaea4cd33a85fe864b887
  check_id: C10
- name: Private bulk-nitrogen-loss overlay validation
  command: just validate-causal .temp/soil-causal-20261210/bulk-nitrogen-loss-candidate/bulk_soil__6e19ccdc.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a964ef903a
  summary: Actual zero exit; log .temp/soil-causal-20261210/bulk_soil__6e19ccdc-nitrogen-loss-candidate-validation.log
    SHA256 17dd4d746a6edff0140a417224837c108998e667c7490782e636da535b83b100
  check_id: C11
- check_id: C12
  name: Independent boreal-q10 projection
  command: uv run python .temp/soil-causal-20261210/project_boreal_q10_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/boreal-q10-projection-proof.json
    SHA256 3aea67fc1be8150803ea8185235dcdcf2236ec291b9003c3a82ee3012c72e838
- check_id: C13
  name: Private boreal-q10 overlay validation
  command: just validate-causal .temp/soil-causal-20261210/boreal-q10-candidate/mineral_soil__7f2d2064.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  summary: Actual zero exit; log .temp/soil-causal-20261210/boreal-q10-candidate-validation.log
    SHA256 1aa6d78d1e0f439957475edfac9afa568ee9f12205e7ad4a9d396fd541edc68b
- check_id: C14
  name: Independent paramo-decay projection
  command: uv run python .temp/soil-causal-20261210/project_paramo_decay_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/paramo-decay-projection-proof.json
    SHA256 128e4316a3aa428f5ccecaeb0fe0cf529c24ed7aad32592812ec695d1eecf962
- check_id: C15
  name: Private paramo-decay overlay validation
  command: just validate-causal .temp/soil-causal-20261210/paramo-decay-candidate/paramo_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.f792fe3780
  summary: Actual zero exit; log .temp/soil-causal-20261210/paramo-decay-candidate-validation.log
    SHA256 3c63d07259043c1d89d4feb22686a0b708aeef5e551131678b910c0819d34600
- check_id: C16
  name: Independent saltmine-od projection
  command: uv run python .temp/soil-causal-20261210/project_saltmine_od_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/saltmine-od-projection-proof.json
    SHA256 855d649a7e0f752b479d8350c41caf243c296a71458984f2dca724a7a7d48e18
- check_id: C17
  name: Private saltmine-od overlay validation
  command: just validate-causal .temp/soil-causal-20261210/saltmine-od-candidate/soil__1b8be4ed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a73e965336
  summary: Actual zero exit; log .temp/soil-causal-20261210/saltmine-od-candidate-validation.log
    SHA256 83bfa9330560d335922da5d8328148d2c3a48f27ae21ed190264c542457496d0
- check_id: C18
  name: Independent tropical-balance projection
  command: uv run python .temp/soil-causal-20261210/project_tropical_balance_representation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: Actual terminal zero; proof .temp/soil-causal-20261210/tropical-balance-projection-proof.json
    SHA256 1dfa8a6d8b70b2a85a3bb7c7f4ba97090a8c82979b131e0dfe9ba99f98c7fc42
- check_id: C19
  name: Private tropical-balance overlay validation
  command: just validate-causal .temp/soil-causal-20261210/tropical-balance-candidate/tropical_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005778
  summary: Actual zero exit; log .temp/soil-causal-20261210/tropical-balance-candidate-validation.log
    SHA256 9261d4f4664d5a6119c04184e90fd3bbdae559e59d9dac77e2cc5e60e97b6e2b
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alpine_soil.yaml
  locator: Complete current components and equal maintained overlay; alpine_soil_zhong2018_warming_assays/alpine_soil_zhong2018_bacterial_marker
  summary: The soil-normalized 16S DNA copy abundance is an assay quantity. It is
    not established as a measurable cellular-component attribute that modulates the
    mechanism. Any gene-entity representation must retain its broad marker identity
    and distinguish abundance from expression, viable cells and nitrogen-cycle function.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 0d88a940ec213f2833c9d8b7030710acdd2214484199a3ae59b6af11d4aae975
- evidence_id: E2
  kind: record_content
  reference: data/habitats/aquatic/biofilm__cc6fe05a.yaml
  locator: Complete current components and equal maintained overlay; biofilm_eps_gradient_structuring/cell_cell_cohesion
  summary: Cell-cell cohesion denotes an intercellular aggregate property in the graph.
    The current node supplies no cellular bioenergetic or molecular steady-state description.
    A faithful alternative needs source-specific interpretation and must preserve
    the separate unresolved attachment and stress-selection scope findings.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 79267bbdfe7511475a0bc65a4293e15ba10019c24cf637ff267041a7d4640ff2
- evidence_id: E3
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil.yaml
  locator: Complete current components and equal maintained overlay; bulk_soil_boreal_mesh_access_nitrogen_loss/bulk_soil_boreal_third_harvest_nitrogen_loss
  summary: The percentage net nitrogen loss from bags is a change relative to the
    initial bag total. It is neither a cellular molecular steady state nor an identified
    nitrogen-export or mineralization pathway.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 86fe7b9d94a0a7cb9ce0afa089f4842997955e52c499977b006f8219839e77e9
- evidence_id: E4
  kind: record_content
  reference: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
  locator: Complete current components and equal maintained overlay; boreal_bulk_mesh_access_nitrogen_loss/boreal_bulk_third_harvest_nitrogen_loss
  summary: The same mesh-access experiment supplies the percentage net nitrogen-loss
    endpoint. The boreal and generic bulk-soil graphs are two applications of one
    experiment, not independent replication. STATE does not denote this bag-level
    calculated loss.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 006b23dbaef7dd9faf63e4ced37024dfdbbba487f433c7bac5c6100b8e0ffd49
- evidence_id: E5
  kind: record_content
  reference: data/habitats/terrestrial/cryoconite_deposit.yaml
  locator: Complete current components and equal maintained overlay; cryoconite_wejnerowski2023_mineral_granulation_assay/cryoconite_wejnerowski2023_granule_probability
  summary: The modeled probability of morphologically scored granule formation is
    not an attribute of a cellular component. A representation of granule formation
    itself would need to retain the probability endpoint and avoid implying EPS mediation
    or a field process.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: c29cf810d59190aacf13843db9bbc4df06d7a6efcc9ef0d8fdddffd9fc99452f
- evidence_id: E6
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
  locator: Complete current components and equal maintained overlay; boreal_mineral_fertigation_respiration/boreal_mineral_fitted_q10
  summary: The fitted Q10 summarizes carbon-normalized laboratory CO2 measurements
    across temperatures. It is a fitted response parameter, not a bioenergetic or
    molecular state of a cell, a direct field flux, or a chemical species.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 90294ca59046f1e66dfe7ff15f6044ad53d5ac8bbd078924fe8ee16fc2ba0abd
- evidence_id: E7
  kind: record_content
  reference: data/habitats/terrestrial/paramo_soil.yaml
  locator: Complete current components and equal maintained overlay; paramo_soil_lasso2021_sumapaz_otc/paramo_soil_lasso2021_bay_decay
  summary: The fitted annual bagged-litter decay constant is an integrated field mass-loss
    parameter, not a measurable cellular-component attribute. It does not isolate
    a microbial process from physical or photochemical loss.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: eff592037bd13b0f37b0ebaefccffa72fdda881376c6e9e9948f8318d1231111
- evidence_id: E8
  kind: record_content
  reference: data/habitats/terrestrial/soil__1b8be4ed.yaml
  locator: Complete current components and equal maintained overlay; saltmine_thanakarn2026_isolate_medium_response/saltmine_thanakarn2026_maximum_od
  summary: Maximum broth OD600 is an optical measurement on a culture. Its high-range
    nonlinearity and absence of cell-count or viability measurements remain explicit;
    it is not a cellular-component quality, a viable-cell count or an identified metabolic
    process.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 5963eef393a15f8cc5b4ddbcf6b16c87b74b5db0f834e4ef16c74f4db1b6f65e
- evidence_id: E9
  kind: record_content
  reference: data/habitats/terrestrial/soil_bedrock_interface.yaml
  locator: Complete current components and equal maintained overlay; soilbedrock_olsson2015_isolate_basalt_assay/soilbedrock_olsson2015_initial_si_release
  summary: The initial linear dissolved-silicon release rate is a mineral-assay response
    normalized by area and time. It is not a cellular-component attribute. Retyping
    it as the chemical silicon would conflate a rate with material unless its precise
    measured meaning is separately preserved.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: fd0b4d891dbeabd25b4d42ee1fc7800407808a6e142f3c0416a19a328271d256
- evidence_id: E10
  kind: record_content
  reference: data/habitats/terrestrial/tropical_soil.yaml
  locator: Complete current components and equal maintained overlay; tropical_soil_glucose_input_timing/tropical_calculated_net_carbon_balance
  summary: The difference between unrespired added glucose-C and primed native C is
    a calculated incubation balance. It is not a cellular molecular steady state,
    a measured stable chemical pool or long-term field sequestration.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 060bd6c9113e7e43f6282ebbb1c398651736c735a672cb263fd8678debca3ebf
- evidence_id: E11
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: CausalNodeTypeEnum STATE and QUALITY and available entity/process categories
  summary: STATE is specifically a bioenergetic or molecular state of the cell; QUALITY
    is a measurable cellular-component attribute that modulates a mechanism. Neither
    is a generic bucket for any observed or modeled outcome. No enum change or automatic
    entity/process reassignment is made.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
- evidence_id: E12
  kind: record_content
  reference: .temp/soil-causal-20261210/remaining-node-type-prior-index.json
  locator: All selected target findings in seventeen exact-current-target bundles;
    not complete prior review prose
  summary: The ignored-inclusive canonical index and selected findings were read.
    Earlier findings concern identity, hierarchy, citation, graph addition, assemblage
    types and general biofilm causal scope. They do not specifically describe these
    ten selected STATE/QUALITY mismatches. This is a bounded current-target index,
    not an exhaustive source-lineage search. Prior dispositions are unchanged.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 7cdc675324c42e6320fc0a2aac33d3ff791d08ce621a175077e4f137efc34c03
- evidence_id: E13
  kind: prior_review
  reference: reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
  locator: Targets, three findings and limitations only
  summary: The predecessor targets the retired GOLD.69fe6ee47b identity. Its selected
    findings concern citation, habitat identity and graph addition, not the probability-node
    type. The later eighteen-owner review records their scoped resolution for ENVO:03000038.
    No primary-source reread or broad reassessment is claimed.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: b8ea050004c8bc3ea3b175c9338b042280a039888ac86f1dfd98784c7603c6d3
- evidence_id: E14
  kind: validation
  reference: .temp/soil-causal-20261210/remaining-node-type-capture.json
  locator: Actual source capture and record/overlay graph equality assertions
  summary: The capture completed with exit zero at clean dc13. All ten exact current
    identifiers were resolved and each complete generated graph equals its maintained
    overlay. This preservation check does not establish scientific acceptance or validate
    a replacement representation.
  accessed_at: '2026-12-12T21:18:07Z'
  support: supports
  snapshot_sha256: 7ab66e657b2541d124c39419d9f61cb56de730877d9d21d976b5c91aa4922d4a
- evidence_id: E15
  kind: primary_source
  reference: .temp/soil-causal-20261210/alpine-zhong2018-original.pdf
  locator: Original PDF pp4449-4450, Methods2.2-2.4; DOI10.5194/bg-15-4447-2018
  summary: Extracted soil DNA is the qPCR template. The retained marker denotes a
    DNA pool quantified per dry-soil mass; it is not a cellular-component attribute
    mediating the warming response.
  accessed_at: '2026-12-12T21:40:59Z'
  support: supports
  snapshot_sha256: f724b3e299824a228ef13ce2be5f2b6abb12cc5942bd3f74bde15f15585b07a7
- evidence_id: E16
  kind: validation
  reference: .temp/soil-causal-20261210/alpine-marker-type-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: The only semantic difference is QUALITY to CHEMICAL on the existing alpine
    ribosomal-DNA node. Existing labels, descriptions, edges, evidence and history
    remain equal.
  accessed_at: '2026-12-12T21:40:59Z'
  support: supports
  snapshot_sha256: 6a58f23007d9ead21b825daea4a44e840b2bc60087826bc904e42db047cc37dc
- evidence_id: E17
  kind: record_content
  reference: .temp/soil-causal-20261210/alpine-marker-type-source-reading.json
  locator: Selected primary reading, exact cached object and prior finding lineage
  summary: The original and registered local object match the recorded hash. Historical
    ingestion was exit2 with Drive pending; no refreshed sharing claim. The earlier
    alpine/paramo graph-addition finding remains resolved.
  accessed_at: '2026-12-12T21:40:59Z'
  support: supports
  snapshot_sha256: 1a1c2e186c999905ad8438b85b122e52ee21ea42acafbf30d413b1304601b82a
- evidence_id: E18
  kind: primary_source
  reference: .temp/soil-causal-20261210/cryoconite-wejnerowski2023-accepted-original.pdf
  locator: Accepted manuscript Methods138-215, Results254-273, Discussion274-329 and
    Figure3 PDFpage30; DOI:10.1111/jpy.13372
  summary: Morphologically observed granule formation is the process. The treatment
    edge explicitly increases its probability; probability is not typed as a biological
    process. Water-only comparison, weekly scoring, strain random intercept and absence
    of an EPS intervention remain explicit.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 4359b28612f61da292e02943fe3424943805fbe6884a0a85b47c42aea53851aa
- evidence_id: E19
  kind: validation
  reference: .temp/soil-causal-20261210/cryoconite-probability-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Only node label, node type and incident response predicate change for 1
    owner(s). All descriptions, evidence, stable IDs and history remain equal; 3217
    other complete concepts are identical.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 4fecf24efa680e7376e4a7065f2ca94ac2338ff8dd6fe949d62692b024f35fe1
- evidence_id: E20
  kind: record_content
  reference: .temp/soil-causal-20261210/cryoconite-probability-source-reading.json
  locator: Exact source/image hashes, read scope and acquisition status
  summary: Source-specific bounded reading with retained experimental limits. Existing
    originals are reused without upload or acquisition retries. The cryoconite original
    remains user-selected local only; the other two local imports have no refreshed
    sharing claim.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: f93148ecb15535d2fa2d36d5c47fc405493342450155532d03fafa084c059edd
- evidence_id: E21
  kind: primary_source
  reference: .temp/soil-causal-20261210/soilbedrock-olsson2015-repository-original.pdf
  locator: Original Methods2.5-2.8, Results3.5 and visually inspected Table3, PDFpage11;
    DOI:10.4236/aim.2015.513089
  summary: ICP-MS measures dissolved elemental silicon. The node names that chemical
    pool while the edge increases its initial release rate; the area/time-normalized
    values and uncertainty limits remain in the unchanged description. No species-level
    silicon chemistry or molecular mediator is inferred.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: bbf79872dac3d9559a0a5eb2c74e715860a55689980e867059454ec3be6705b1
- evidence_id: E22
  kind: validation
  reference: .temp/soil-causal-20261210/soilbedrock-release-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Only node label, node type and incident response predicate change for 1
    owner(s). All descriptions, evidence, stable IDs and history remain equal; 3217
    other complete concepts are identical.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 30f2d46b1c47ddb01ad42077194d742932f5c708d2ecc669fe324e04c52edb82
- evidence_id: E23
  kind: record_content
  reference: .temp/soil-causal-20261210/soilbedrock-release-source-reading.json
  locator: Exact source/image hashes, read scope and acquisition status
  summary: Source-specific bounded reading with retained experimental limits. Existing
    originals are reused without upload or acquisition retries. The cryoconite original
    remains user-selected local only; the other two local imports have no refreshed
    sharing claim.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 8aa1148a78a46cb86ba35c678ebd0af59109729d70edd7d0902f0ddec8ebf1af
- evidence_id: E24
  kind: primary_source
  reference: .temp/soil-causal-20261210/boreal-bulk-roots-2019-original.xml
  locator: Original JATS Experimental design, Total C,N,SOM and pH, statistical Methods,
    Decomposition and microbial decomposers, and Figure2b; DOI:10.1038/s41467-019-11993-1
  summary: Elemental CN analysis measures total soil-bag nitrogen. The node names
    this chemical pool, and the edge explicitly increases its third-harvest percentage
    loss. Initial-N denominator, September2015 endpoint and complete mesh treatment
    are retained. The two owners use one experiment; no nitrogen export pathway is
    isolated.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 1806f6c72d9e7a13f5e9a818b8ce6de1c4146ea5d2831d8166720d8fe3a2f954
- evidence_id: E25
  kind: validation
  reference: .temp/soil-causal-20261210/bulk-nitrogen-loss-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Only node label, node type and incident response predicate change for 2
    owner(s). All descriptions, evidence, stable IDs and history remain equal; 3216
    other complete concepts are identical.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 363eef4de457fed0f891fec8be1f29202350546a927030c9d815ea484d55cda1
- evidence_id: E26
  kind: record_content
  reference: .temp/soil-causal-20261210/bulk-nitrogen-loss-source-reading.json
  locator: Exact source/image hashes, read scope and acquisition status
  summary: Source-specific bounded reading with retained experimental limits. Existing
    originals are reused without upload or acquisition retries. The cryoconite original
    remains user-selected local only; the other two local imports have no refreshed
    sharing claim.
  accessed_at: '2026-12-12T21:51:22Z'
  support: supports
  snapshot_sha256: 7efcd1fe2dea8aa4abf10f87f9141edc815caa4ea6b50bbc5aba6e36b403fa00
- evidence_id: E27
  kind: primary_source
  reference: .temp/soil-causal-20261210/boreal-mineral-coucheney-original.xml
  locator: Original JATS site, soil sampling, incubation, statistical and field-flux
    Methods prose; temperature-sensitivity Results, Table2 and Figure2 image; DOI:10.1002/ece3.895
  summary: The node names laboratory carbon mineralization as a biological process.
    The edge explicitly increases_fitted_q10_of that process; the parameter is not
    typed as a process. The expanded description preserves the soil-carbon denominator,
    ten-day rate fitting and four-temperature range. Complete nutrient legacy, nested
    field replicates and exclusion of field-flux or nitrogen-only inference remain
    intact.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: cf69c881aa4f5d07c08fdb9b9a24904ba262b524d26a49e05e8a158a820e7864
- evidence_id: E28
  kind: validation
  reference: .temp/soil-causal-20261210/boreal-q10-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Exactly the selected node label/type/description and incident response
    predicate change. Stable IDs, evidence, remaining descriptions and history stay
    equal; 3217 other complete concepts are identical.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: 3aea67fc1be8150803ea8185235dcdcf2236ec291b9003c3a82ee3012c72e838
- evidence_id: E29
  kind: record_content
  reference: .temp/soil-causal-20261210/boreal-q10-source-reading.json
  locator: Exact source/image hashes, read scope and existing acquisition status
  summary: Source-specific reading of an existing registered original; no new acquisition
    or upload. Source limitations, uninspected materials and the precise measured
    response remain explicit.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: 59b083df6eac19a6611617d2a6a85307e38ee1626fa3e6fd5577b1523923e9b8
- evidence_id: E30
  kind: primary_source
  reference: .temp/soil-causal-20261210/paramo-lasso2021-original.pdf
  locator: Original PDF Study Site, Experimental Warming, Environmental Monitoring,
    Decomposition Rate and Statistical Methods; decomposition Results; Table1 and
    Figures3D/8B on pages9,10,16; DOI:10.3389/fevo.2021.615006
  summary: The node names the actual bay-leaf surface-litterbag assay, fitting the
    native EXPERIMENTAL_FACTOR definition that includes an assay. Its edge explicitly
    decreases_fitted_annual_decay_constant_measured_by the assay. The description
    retains the fitted positive slope magnitude, initial-mass constraint and six collection
    times. Integrated mass loss is not recast as a specifically biological process;
    chamber effects remain distinct from an isolated temperature dose.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: 139c0f3d11f43edc2749a191f7f8fcd567569e0ead859cef7eb47d18b6f4871e
- evidence_id: E31
  kind: validation
  reference: .temp/soil-causal-20261210/paramo-decay-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Exactly the selected node label/type/description and incident response
    predicate change. Stable IDs, evidence, remaining descriptions and history stay
    equal; 3217 other complete concepts are identical.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: 128e4316a3aa428f5ccecaeb0fe0cf529c24ed7aad32592812ec695d1eecf962
- evidence_id: E32
  kind: record_content
  reference: .temp/soil-causal-20261210/paramo-decay-source-reading.json
  locator: Exact source/image hashes, read scope and existing acquisition status
  summary: Source-specific reading of an existing registered original; no new acquisition
    or upload. Source limitations, uninspected materials and the precise measured
    response remain explicit.
  accessed_at: '2026-12-12T22:11:24Z'
  support: supports
  snapshot_sha256: 50a292ef2f62bcf63ecbf21b361f709f3ea3a50189f022d150db801053fdd37a
- evidence_id: E33
  kind: primary_source
  reference: .temp/soil-causal-20261210/saltmine-thanakarn2026-epmc.xml
  locator: Original JATS Methods2.1,2.2,2.3,2.6; original DOCX S1,S5,S7 headers, exact
    DSM26770 rows and S7 footnote; DOI:10.3389/fbioe.2026.1923905
  summary: The node names the plate-reader OD600 assay, within the native EXPERIMENTAL_FACTOR
    meaning. decreases_maximum_od600_measured_by retains the optical endpoint. Medium-specific
    blanks, initial normalization, uncorrected high readings, uncertain independent
    preculture replication and lack of orthogonal viability or biomass measures remain
    explicit. The complete medium/preculture comparison does not establish a single-ingredient,
    growth-rate or viability response.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 592d99670f11005be196633a2ab4be4f6e1b5e90574da717e90ae139c5c3f18a
- evidence_id: E34
  kind: validation
  reference: .temp/soil-causal-20261210/saltmine-od-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Exactly the selected node label/type/description and incident response
    predicate change. Stable IDs, evidence, remaining descriptions and history stay
    equal; 3217 other complete concepts are identical.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 855d649a7e0f752b479d8350c41caf243c296a71458984f2dca724a7a7d48e18
- evidence_id: E35
  kind: record_content
  reference: .temp/soil-causal-20261210/saltmine-od-source-reading.json
  locator: Exact source hashes, bounded read scope and existing acquisition status
  summary: Existing original evidence reused without acquisition or publication retry.
    No refreshed sharing claim, supplement rendering, raw-data audit or full owner
    acceptance.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 651c0595d3c982ccddca91f63740af6c7596782d846537b8670a9c6fd8886175
- evidence_id: E36
  kind: primary_source
  reference: .temp/soil-causal-20261210/saltmine-thanakarn2026-supplement-epmc.docx
  locator: Original DOCX XML TableS1,S5,S7 complete headers, DSM26770 rows and S7
    footnote
  summary: At28C recommended medium514 gives maximumOD3.394(SD0.624) and LB20 gives1.862(SD0.180),
    n6. S7 labels the maximum Decrease at itsP<0.01 threshold and specific growth
    rate Similar. No rendered-DOCX or exact strain-specific adjustedP claim.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 5bb72cfc5f0ec36f8406163470b1d5d7f8a189fd4c32c21f4d74f10ace115639
- evidence_id: E37
  kind: primary_source
  reference: .temp/soil-causal-20261210/forest-bulk-qiao-2014-original.pdf
  locator: Original PDF Soils, Experimental design, CO2 analysis, Calculations, Statistics,
    selected Results including Net C balance; Figure1g page6 and full caption page7;
    DOI:10.1111/gcb.12458
  summary: 'The node names the stated 170-day incubation and isotope-partitioning
    assay, within the native EXPERIMENTAL_FACTOR meaning. increases_calculated_day_170_net_carbon_balance_in
    retains the accounting response: unrespired glucose-C minus primed native C, per
    initial SOC. This does not assert a directly measured stable pool, field stock
    or cellular state. Weekly and single additions differ in dose timing and per-pulse
    amount; independent field replication is not established.'
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
- evidence_id: E38
  kind: validation
  reference: .temp/soil-causal-20261210/tropical-balance-projection-proof.json
  locator: Whole target and complete-corpus native comparison
  summary: Exactly the selected node label/type/description and incident response
    predicate change. Stable IDs, evidence, remaining descriptions and history stay
    equal; 3217 other complete concepts are identical.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 1dfa8a6d8b70b2a85a3bb7c7f4ba97090a8c82979b131e0dfe9ba99f98c7fc42
- evidence_id: E39
  kind: record_content
  reference: .temp/soil-causal-20261210/tropical-balance-source-reading.json
  locator: Exact source hashes, bounded read scope and existing acquisition status
  summary: Existing original evidence reused without acquisition or publication retry.
    No refreshed sharing claim, supplement rendering, raw-data audit or full owner
    acceptance.
  accessed_at: '2026-12-12T22:16:47Z'
  support: supports
  snapshot_sha256: 062989c9a881d380f2b16caae1ed6b11d0056132fba6076b060558b05b270c4a
assessments:
- assessment_id: A1
  area: graph
  topic: Bacterial 16S ribosomal-gene copy abundance
  outcome: concern
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E11
  - E15
  - E16
  - E17
  summary: The current QUALITY assignment remains a concern. Reread primary Methods
    support CHEMICAL for this measured ribosomal-DNA pool. Only the type changes;
    gene-copy abundance, dry-soil denominator, marker scope and exclusions of expression,
    viable-cell counts and functional-protein claims are preserved. This is a source-specific
    proposal, not a rule for rates, fitted parameters or other assay outputs.
- assessment_id: A2
  area: graph
  topic: cell-cell cohesion
  outcome: concern
  target_ids:
  - ENVO:00002034
  evidence_ids:
  - E2
  - E11
  summary: Cell-cell cohesion denotes an intercellular aggregate property in the graph.
    The current node supplies no cellular bioenergetic or molecular steady-state description.
    A faithful alternative needs source-specific interpretation and must preserve
    the separate unresolved attachment and stress-selection scope findings.
- assessment_id: A3
  area: graph
  topic: Third-harvest total nitrogen loss from soil bags
  outcome: concern
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E3
  - E11
  - E24
  - E25
  - E26
  summary: 'The current type remains a concern. A private source-specific proposal
    is now validated: Elemental CN analysis measures total soil-bag nitrogen. The
    node names this chemical pool, and the edge explicitly increases its third-harvest
    percentage loss. Initial-N denominator, September2015 endpoint and complete mesh
    treatment are retained. The two owners use one experiment; no nitrogen export
    pathway is isolated. It remains unapplied, and this is not full scientific acceptance
    of the owner.'
- assessment_id: A4
  area: graph
  topic: Third-harvest total nitrogen loss from soil bags
  outcome: concern
  target_ids:
  - habitatmech:GOLD.a964ef903a
  evidence_ids:
  - E4
  - E11
  - E24
  - E25
  - E26
  summary: 'The current type remains a concern. A private source-specific proposal
    is now validated: Elemental CN analysis measures total soil-bag nitrogen. The
    node names this chemical pool, and the edge explicitly increases its third-harvest
    percentage loss. Initial-N denominator, September2015 endpoint and complete mesh
    treatment are retained. The two owners use one experiment; no nitrogen export
    pathway is isolated. It remains unapplied, and this is not full scientific acceptance
    of the owner.'
- assessment_id: A5
  area: graph
  topic: Probability of morphologically scored granule formation
  outcome: concern
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E5
  - E11
  - E18
  - E19
  - E20
  summary: 'The current type remains a concern. A private source-specific proposal
    is now validated: Morphologically observed granule formation is the process. The
    treatment edge explicitly increases its probability; probability is not typed
    as a biological process. Water-only comparison, weekly scoring, strain random
    intercept and absence of an EPS intervention remain explicit. It remains unapplied,
    and this is not full scientific acceptance of the owner.'
- assessment_id: A6
  area: graph
  topic: Fitted laboratory temperature sensitivity of carbon mineralization
  outcome: concern
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  evidence_ids:
  - E6
  - E11
  - E27
  - E28
  - E29
  summary: 'The current type remains a concern. A private source-specific proposal
    is validated: The node names laboratory carbon mineralization as a biological
    process. The edge explicitly increases_fitted_q10_of that process; the parameter
    is not typed as a process. The expanded description preserves the soil-carbon
    denominator, ten-day rate fitting and four-temperature range. Complete nutrient
    legacy, nested field replicates and exclusion of field-flux or nitrogen-only inference
    remain intact. It remains unapplied and does not establish complete owner acceptance.'
- assessment_id: A7
  area: graph
  topic: Bagged bay-leaf litter decay rate at Sumapaz
  outcome: concern
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E7
  - E11
  - E30
  - E31
  - E32
  summary: 'The current type remains a concern. A private source-specific proposal
    is validated: The node names the actual bay-leaf surface-litterbag assay, fitting
    the native EXPERIMENTAL_FACTOR definition that includes an assay. Its edge explicitly
    decreases_fitted_annual_decay_constant_measured_by the assay. The description
    retains the fitted positive slope magnitude, initial-mass constraint and six collection
    times. Integrated mass loss is not recast as a specifically biological process;
    chamber effects remain distinct from an isolated temperature dose. It remains
    unapplied and does not establish complete owner acceptance.'
- assessment_id: A8
  area: graph
  topic: Maximum measured optical density of DSM 26770 cultures
  outcome: concern
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E8
  - E11
  - E33
  - E34
  - E35
  - E36
  summary: 'The current type remains a concern. A private source-specific proposal
    is validated: The node names the plate-reader OD600 assay, within the native EXPERIMENTAL_FACTOR
    meaning. decreases_maximum_od600_measured_by retains the optical endpoint. Medium-specific
    blanks, initial normalization, uncorrected high readings, uncertain independent
    preculture replication and lack of orthogonal viability or biomass measures remain
    explicit. The complete medium/preculture comparison does not establish a single-ingredient,
    growth-rate or viability response. It remains unapplied and does not establish
    complete owner acceptance.'
- assessment_id: A9
  area: graph
  topic: Initial linear rate of dissolved silicon release from basalt
  outcome: concern
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E9
  - E11
  - E21
  - E22
  - E23
  summary: 'The current type remains a concern. A private source-specific proposal
    is now validated: ICP-MS measures dissolved elemental silicon. The node names
    that chemical pool while the edge increases its initial release rate; the area/time-normalized
    values and uncertainty limits remain in the unchanged description. No species-level
    silicon chemistry or molecular mediator is inferred. It remains unapplied, and
    this is not full scientific acceptance of the owner.'
- assessment_id: A10
  area: graph
  topic: Calculated net laboratory carbon balance at day 170
  outcome: concern
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E10
  - E11
  - E37
  - E38
  - E39
  summary: 'The current type remains a concern. A private source-specific proposal
    is validated: The node names the stated 170-day incubation and isotope-partitioning
    assay, within the native EXPERIMENTAL_FACTOR meaning. increases_calculated_day_170_net_carbon_balance_in
    retains the accounting response: unrespired glucose-C minus primed native C, per
    initial SOC. This does not assert a directly measured stable pool, field stock
    or cellular state. Weekly and single additions differ in dose timing and per-pulse
    amount; independent field replication is not established. It remains unapplied
    and does not establish complete owner acceptance.'
findings:
- finding_id: F1
  issue_key: nine-soil-assay-endpoints-outside-cellular-state-quality
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Nine assay endpoints exceed the cellular STATE or QUALITY meanings
  description: 'The selected DNA-abundance, nitrogen-loss, granulation-probability,
    fitted-temperature-sensitivity, fitted-decay, optical-density, mineral-release-rate
    and net-carbon-balance nodes describe assay or derived quantities. Their present
    STATE/QUALITY assignments exceed the native cellular meanings. All nine now have
    validated private proposals: a DNA-pool type correction; granule formation with
    a probability predicate; dissolved silicon with an initial-release-rate predicate;
    two total-nitrogen pools with third-harvest percentage-loss predicates; carbon
    mineralization with a fitted-Q10 predicate; and three explicitly named assays
    with fitted annual-decay, maximum-OD600 and calculated net-carbon-balance predicates.
    Each preserves the measured quantity and limitations through a source-specific
    representation. None is applied, so the grouped finding remains open.'
  target_ids:
  - ENVO:00005741
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - ENVO:03000038
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005778
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  - E9
  - E10
  - E11
  - E12
  - E14
  - E15
  - E16
  - E17
  - E18
  - E19
  - E20
  - E21
  - E22
  - E23
  - E24
  - E25
  - E26
  - E27
  - E28
  - E29
  - E30
  - E31
  - E32
  - E33
  - E34
  - E35
  - E36
  - E37
  - E38
  - E39
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Maintained graph node semantics
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: A bounded mismatch between explicitly described endpoint semantics
    and existing node-type definitions. Experimental directions and previous finding
    dispositions are not rejected or broadly re-adjudicated.
- finding_id: F2
  issue_key: envo-00002034-intercellular-cohesion-state-type
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Intercellular cohesion is typed as a cellular molecular state
  description: The cell_cell_cohesion node is an aggregate-level mechanical relationship,
    with no cellular steady-state scope established by its label or incident edge.
    Resolve its representation separately from the existing broad biofilm causal-scope
    finding; no new source support or replacement type is asserted here.
  target_ids:
  - ENVO:00002034
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E2
  - E11
  - E12
  - E14
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm.yaml
    role: Maintained graph node semantics
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: A bounded mismatch between explicitly described endpoint semantics
    and existing node-type definitions. Experimental directions and previous finding
    dispositions are not rejected or broadly re-adjudicated.
actions:
- action_id: R1
  description: Apply the nine source-specific representations only after composition,
    native history, generation and required checks.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005741
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - ENVO:03000038
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Retain every stable graph/node/edge identifier and exact measured quantity, denominator,
    treatment and source limitation.
  - For each proposed native type, demonstrate that the node denotes its named entity,
    process or assay without silently replacing a rate, ratio, probability or fitted
    parameter; preserve that quantity explicitly in the response predicate and description.
    Where this cannot be established, retain an explicit unresolved representation
    gap.
  - Do not broaden STATE/QUALITY, introduce an indiscriminate fallback type, or force
    all measurements into CHEMICAL. Apply any justified correction through maintained
    overlays, actual history, canaries and required gates.
- action_id: R2
  description: Resolve the generic biofilm cohesion node with a precise source-supported
    scope.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00002034
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Keep the ENVO biofilm owner distinct from BTO:0002690 and the soil-biofilm owner.
  - Assess cohesion as an intercellular property against the existing native types
    without assuming it is a cellular steady state.
  - Preserve the separate unresolved causal-scope finding and do not claim a one-field
    type repair establishes full biofilm-mechanism support.
- action_id: R3
  description: Apply the reviewed alpine DNA-pool type correction through its maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005741
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck candidate/source hashes and compose against the eventual execution base;
    this candidate is outside the twenty-four-owner batch.
  - Change only the selected node type, preserve stable IDs and all scientific text,
    and append an actual UPDATE_CAUSAL_GRAPH event and native session history.
  - Force and inspect the complete canary, regenerate and render through native commands,
    and pass required checks before recording applied disposition.
  - The grouped nine-node finding must remain open for uncorrected members; do not
    mark it resolved based on this one owner.
- action_id: R4
  description: Apply the reviewed cryoconite-probability representation through the
    maintained overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03000038
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base.
    These proposals are outside the twenty-four-owner application plan.
  - Change only each selected node label/type and response predicate. Retain stable
    IDs, all descriptions/evidence and the exact measured quantity; append actual
    UPDATE_CAUSAL_GRAPH events and native session history.
  - Force and read complete canaries; regenerate and render through native commands
    and pass required gates before applied disposition.
  - Keep the grouped finding open for uncorrected members; no structural pass or single
    corrected owner resolves the remaining cases.
- action_id: R5
  description: Apply the reviewed soilbedrock-release representation through the maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base.
    These proposals are outside the twenty-four-owner application plan.
  - Change only each selected node label/type and response predicate. Retain stable
    IDs, all descriptions/evidence and the exact measured quantity; append actual
    UPDATE_CAUSAL_GRAPH events and native session history.
  - Force and read complete canaries; regenerate and render through native commands
    and pass required gates before applied disposition.
  - Keep the grouped finding open for uncorrected members; no structural pass or single
    corrected owner resolves the remaining cases.
- action_id: R6
  description: Apply the reviewed bulk-nitrogen-loss representation through the maintained
    overlays.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil.yaml
    role: Maintained graph node semantics
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base.
    These proposals are outside the twenty-four-owner application plan.
  - Change only each selected node label/type and response predicate. Retain stable
    IDs, all descriptions/evidence and the exact measured quantity; append actual
    UPDATE_CAUSAL_GRAPH events and native session history.
  - Force and read complete canaries; regenerate and render through native commands
    and pass required gates before applied disposition.
  - Keep the grouped finding open for uncorrected members; no structural pass or single
    corrected owner resolves the remaining cases.
- action_id: R7
  description: Apply the reviewed boreal-q10 representation through its maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base;
    this proposal is outside the twenty-four-owner application plan.
  - Change only the reviewed node label/type/description and response predicate; preserve
    stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native
    session history.
  - Preserve the exact fitted quantity and its experimental scope in the predicate/description.
    Do not infer a new molecular or microbial mediator.
  - Force and read complete canaries, regenerate and render through native commands,
    and pass required gates before an applied disposition. The grouped finding remains
    open for uncorrected members.
- action_id: R8
  description: Apply the reviewed paramo-decay representation through its maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base;
    this proposal is outside the twenty-four-owner application plan.
  - Change only the reviewed node label/type/description and response predicate; preserve
    stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native
    session history.
  - Preserve the exact fitted quantity and its experimental scope in the predicate/description.
    Do not infer a new molecular or microbial mediator.
  - Force and read complete canaries, regenerate and render through native commands,
    and pass required gates before an applied disposition. The grouped finding remains
    open for uncorrected members.
- action_id: R9
  description: Apply the reviewed saltmine-od representation through its maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a73e965336
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base;
    this proposal is outside the twenty-four-owner application plan.
  - Change only the reviewed node label/type/description and response predicate; preserve
    stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native
    session history.
  - Preserve the exact optical or calculated endpoint and experimental scope. Do not
    infer a new biomass, viability, persistent-carbon, molecular or microbial mediator
    claim.
  - Force and read complete canaries, regenerate and render through native commands,
    and pass required gates before an applied disposition. The grouped finding remains
    open until every selected member is corrected.
- action_id: R10
  description: Apply the reviewed tropical-balance representation through its maintained
    overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005778
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_soil.yaml
    role: Maintained graph node semantics
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck source/candidate hashes and compose against the eventual execution base;
    this proposal is outside the twenty-four-owner application plan.
  - Change only the reviewed node label/type/description and response predicate; preserve
    stable IDs and all cited evidence. Append actual UPDATE_CAUSAL_GRAPH and native
    session history.
  - Preserve the exact optical or calculated endpoint and experimental scope. Do not
    infer a new biomass, viability, persistent-carbon, molecular or microbial mediator
    claim.
  - Force and read complete canaries, regenerate and render through native commands,
    and pass required gates before an applied disposition. The grouped finding remains
    open until every selected member is corrected.
limitations:
- The ten complete current records were read by their non-graph components plus matching
  complete maintained graphs. That preservation reading is not a fresh whole-record
  scientific audit.
- Bounded Zhong, Wejnerowski, Olsson-Francis, Adamczyk, Coucheney and Lasso readings
  are preserved. This revision adds original Thanakarn Methods and selected supplementary
  rows, plus Qiao Methods/results and Figure1. Exact scopes are recorded; no new whole-paper,
  raw-data or complete supplement audit is claimed.
- The exact-current-target archive index includes hidden and ignored files. Only selected
  findings were read from those seventeen bundles, plus selected fields of the retired-owner
  cryoconite proposal; no exhaustive historical lineage or external issue search is
  claimed.
- The generic biofilm record is ENVO:00002034 at aquatic/biofilm__cc6fe05a.yaml. A
  preliminary basename lookup read the separate BTO owner and was rejected by graph
  comparison before this capture; BTO is outside this review.
- Separate measured-pool proposals and the unresolved boreal mycelial-mass finding
  remain separate. These nine corrections and this review are outside the twenty-four-owner
  application plan.
- The tropical cumulative-priming and glucose-to-CO2-fraction nodes remain COMMUNITY_PROCESS
  and need a separate source-specific representation assessment. Their labels denote
  operational quantities; they are outside this selected STATE/QUALITY correction.
  No whole-graph or whole-corpus semantic acceptance is claimed.
- No maintained file, curation event, session history, external issue or graph coverage
  changed. Both new findings remain open.
- This private v6 supersedes the unsaved v5 draft only. No version is yet an immutable
  canonical bundle; no published review is edited and prior saved finding dispositions
  remain unchanged.
- The source-specific restructuring does not create a catch-all type or a blanket
  CHEMICAL/process/assay rule. Generic biofilm cohesion remains unselected, and the
  separate broad biofilm causal-scope finding stays unresolved.
- An initial cryoconite basename read inspected the separate GOLD.2e404ba6a0 overlay.
  Exact identifier lookup selected ENVO:03000038 at cryoconite_deposit.yaml before
  candidate preparation; no change to the neighboring owner is proposed.
- Coucheney original Methods prose defines Q10 and the incubation Methods refer to
  its fitting. The XML stores the two displayed equations as images; those formula
  pixels were not read or newly acquired. No re-fitting or new algebraic claim is
  made.
- Salt-mine source provenance is preserved without a new BacDive audit. Tropical PREGO
  missing labels and biological roles were not resolved. These selected endpoint corrections
  do not supply complete scientific acceptance of either owner.
links:
- .temp/soil-causal-20261210/remaining-node-type-capture.json
- .temp/soil-causal-20261210/remaining-node-type-prior-index.json
- .temp/soil-causal-20261210/alpine-marker-type-projection-proof.json
- .temp/soil-causal-20261210/alpine-marker-type-candidate-preparation.json
- .temp/soil-causal-20261210/alpine-marker-type-source-reading.json
- .temp/soil-causal-20261210/cryoconite-probability-projection-proof.json
- .temp/soil-causal-20261210/cryoconite-probability-candidate-preparation.json
- .temp/soil-causal-20261210/cryoconite-probability-source-reading.json
- .temp/soil-causal-20261210/soilbedrock-release-projection-proof.json
- .temp/soil-causal-20261210/soilbedrock-release-candidate-preparation.json
- .temp/soil-causal-20261210/soilbedrock-release-source-reading.json
- .temp/soil-causal-20261210/bulk-nitrogen-loss-projection-proof.json
- .temp/soil-causal-20261210/bulk-nitrogen-loss-candidate-preparation.json
- .temp/soil-causal-20261210/bulk-nitrogen-loss-source-reading.json
- .temp/soil-causal-20261210/boreal-q10-projection-proof.json
- .temp/soil-causal-20261210/boreal-q10-candidate-preparation.json
- .temp/soil-causal-20261210/boreal-q10-source-reading.json
- .temp/soil-causal-20261210/paramo-decay-projection-proof.json
- .temp/soil-causal-20261210/paramo-decay-candidate-preparation.json
- .temp/soil-causal-20261210/paramo-decay-source-reading.json
- .temp/soil-causal-20261210/saltmine-od-projection-proof.json
- .temp/soil-causal-20261210/saltmine-od-candidate-preparation.json
- .temp/soil-causal-20261210/saltmine-od-source-reading.json
- .temp/soil-causal-20261210/tropical-balance-projection-proof.json
- .temp/soil-causal-20261210/tropical-balance-candidate-preparation.json
- .temp/soil-causal-20261210/tropical-balance-source-reading.json
```
