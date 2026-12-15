# Seventeen habitat owners: applied causal graphs and provenance corrections

- Review: 20261215T003933Z-seventeen-habitats-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T13:50:30Z
- Finished UTC: 2026-12-15T00:39:33Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Eight new and nine revised graphs are applied across 17 habitat owners. Twenty-three finding families are resolved and three remain open. This scoped follow-up does not complete the wider habitat goal.

## Scope And Provenance

Scientific application fidelity and accepted technical scope of the exact 17-owner batch.

Selection: All 17 application owners and all 26 selected open finding families with every active predecessor.
Coverage: partial; 17 reviewed / 17 in the declared population.
Source: git_commit at Git base c7b8acbd1c338f5733c0cacd8623af065018be46.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000485 | data/habitats/terrestrial/sea_shore.yaml | generated | sea shore |
| ENVO:00000327 | data/habitats/terrestrial/speleothem.yaml | generated | speleothem |
| ENVO:00000402 | data/habitats/terrestrial/mud_volcano.yaml | generated | mud volcano |
| ENVO:00000302 | data/habitats/terrestrial/rift_valley.yaml | generated | rift valley |
| ENVO:01000262 | data/habitats/terrestrial/seep.yaml | generated | seep |
| ENVO:01000255 | data/habitats/terrestrial/mineral_deposit.yaml | generated | mineral deposit |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |
| habitatmech:GOLD.d722422e31 | data/habitats/terrestrial/uranium_contaminated.yaml | generated | uranium-contaminated soil |
| ENVO:01000129 | data/habitats/aquatic/marine_hydrothermal_vent_chimney.yaml | generated | marine hydrothermal vent chimney |
| ENVO:00000083 | data/habitats/terrestrial/hill.yaml | generated | hill |
| ENVO:00000166 | data/habitats/terrestrial/atoll.yaml | generated | atoll |
| ENVO:00000141 | data/habitats/terrestrial/bank.yaml | generated | bank |
| ENVO:00002144 | data/habitats/terrestrial/cave_wall.yaml | generated | cave wall |
| ENVO:00000050 | data/habitats/terrestrial/geyser.yaml | generated | geyser |
| habitatmech:GOLD.1b9242774a | data/habitats/terrestrial/sediment__64de18a4.yaml | generated | Sediment |
| habitatmech:GOLD.04bff31353 | data/habitats/terrestrial/sediment_core.yaml | generated | terrestrial geologic sediment core |
| ENVO:00000096 | data/habitats/terrestrial/caldera.yaml | generated | caldera |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete committed quality gate | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual completed gate at c7b8acbd1c338f5733c0cacd8623af065018be46; terminal and complete log hashes verified. |
| full | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 2e67c9feec12d52914981a6b8dc9d04082b690e36af3038e327df67c0acf11b0. Later committed QC covers the accepted snapshot. |
| strict | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 4357beb824086500446e82a69eb3e5c67618f6b4eda0fb9f2f01e08b85c93ecf. Later committed QC covers the accepted snapshot. |
| reproduction | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae. Later committed QC covers the accepted snapshot. |
| floor | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. Later committed QC covers the accepted snapshot. |
| evidence | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 5166477c80abfdb43f7c4a812d04d24a94b4ed292a9719039d2c50e6dce839a2. Later committed QC covers the accepted snapshot. |
| map-inputs | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 adb46718982de2eed3dc2747b5647465f6fffcb83bd93e24054f321187df52bc. Later committed QC covers the accepted snapshot. |
| ontology | passed | True | ENVO:00000485, ENVO:00000327, ENVO:00000402, ENVO:00000302, ENVO:01000262, ENVO:01000255, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.d722422e31, ENVO:01000129, ENVO:00000083, ENVO:00000166, ENVO:00000141, ENVO:00002144, ENVO:00000050, habitatmech:GOLD.1b9242774a, habitatmech:GOLD.04bff31353, ENVO:00000096 | Actual precommit check; log SHA256 89a7a5679a3f70f0b53c9b15e68246d4da854920eba47245c78b3f2a124caf5f. Later committed QC covers the accepted snapshot. |

## Scientific And Domain Assessments

### sea shore: applied scope

graph: supported. Targets: ENVO:00000485.

A Helgoland sandy-beach example from van Erk et al. 2020. Four incubation replicates per treatment used mixed surface sediment, not independently replicated beaches. The graph describes the complete kelp-addition treatment and measured process; it does not identify a taxon-specific mediator or establish a general field rate.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### speleothem: applied scope

graph: supported. Targets: ENVO:00000327.

Live flowstone isolates produced carbonate crystals in laboratory cultures; uninoculated and autoclaved-cell controls lacked detectable precipitation. This comparison does not establish natural speleothem formation rates.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### mud volcano: applied scope

graph: supported. Targets: ENVO:00000402.

Sample C14 from a terrestrial mud volcano had lower assayed methane oxidation with an air headspace than without air. This is a laboratory sample comparison, not a universal oxygen effect or a field emission rate.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### rift valley: applied scope

graph: supported. Targets: ENVO:00000302.

Soil sampled at Bilate Zuria in the Ethiopian Rift Valley supplied a diluted pot experiment. After cultivation, the Stylosanthes treatment had higher assayed respiration than the Megathyrsus treatment. This comparison does not establish a field response or an effect relative to unplanted soil.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### seep: applied scope

graph: supported. Targets: ENVO:01000262.

Material from the Lakeside Drive freshwater iron seep supplied mixed-culture enrichments. Azide addition reduced their assayed Fe(III) accumulation. This is a laboratory treatment response, not a field flux estimate.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### mineral deposit: applied scope

graph: supported. Targets: ENVO:01000255.

Live isolates from Stiffe's Cave flowstone produced carbonate crystals in laboratory culture, unlike uninoculated and autoclaved-cell controls. This example concerns a carbonate-deposit subtype and does not establish field deposition rates or a mechanism shared by all mineral deposits.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### boreal forest soil B horizon: applied scope

graph: supported. Targets: habitatmech:GOLD.fd21f91e1f.

Mahmood et al. 2024 reconstructed podzol profiles using O-, E- and illuvial B-horizon soils from an old Scots pine forest at Jadraas, central Sweden, at the boreal to boreonemoral boundary. Sieved native soils were arranged in 2.1-L containers planted with six pine seedlings and grown for fourteen months in a phytotron. The high-organic-layer treatment contained 600 g O soil, 800 g E soil and 250 g B soil; the medium treatment contained 400 g O soil, 800 g E soil and 650 g B soil. The low and no-organic-layer treatments also changed both O and B quantities while maintaining overall profile volume. In the final month, three microcosms per treatment were selected for 13CO2 labelling in eight-hour episodes on three days, followed by a one-week chase. Mycelium was sampled using two-compartment 50-micrometre mesh bags with inner horizon soil and outer glass beads. Soil solutions at final harvest were obtained by centrifugation and filtered at 0.45 micrometres. The causal exposure is the complete reconstructed-profile treatment, which changes both O and B soil amounts and nutrient inventories. It does not isolate nitrogen availability, organic matter chemistry or field soil depth. The graph retains 13C measured in bulk soil and filtered soil solution as distinct tracer pools. These measurements do not separate fungal and root-derived contributions or quantify a fungal growth rate. No causal edge is inferred from regressions among these responses. Natural magnesium and nitrogen isotope patterns and fungal amplicon associations do not by themselves identify a mineral-weathering enzyme or isolate a fungal species as the cause. Long-term carbon storage was not measured.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### uranium-contaminated soil: applied scope

graph: supported. Targets: habitatmech:GOLD.d722422e31.

Zhong et al. (2021) isolated ZJ-3 from surface soil in a uranium-tailings repository and compared inoculated cultures with uninoculated medium. The culture treatment increased removal of soluble uranium under the reported conditions. This is an in vitro example from this habitat class, not an in-soil remediation experiment. The contrast does not isolate a specific enzyme or gene, establish uranium oxidation-state conversion, or demonstrate a habitat-wide community response.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### marine hydrothermal vent chimney: applied scope

graph: supported. Targets: ENVO:01000129.

A laboratory enrichment from one Capelinhos active black-smoker chimney sample provides a bounded example for the marine chimney habitat. In polarized microbial electrochemical systems, inoculated cultures showed greater current consumption than uninoculated controls; current declined after autoclaving. This comparison does not establish natural vent electrical flux, a particular electron-uptake mechanism, carbon transfer between named organisms or gene mediation.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### hill: applied scope

graph: supported. Targets: ENVO:00000083.

A semi-arid grassland hilltop example from Qiu et al. (2023). The exposure is the complete five-year open-top-chamber treatment, followed by a common-condition soil incubation. It does not isolate temperature from other chamber effects, establish a fungal mediator, or measure field CO2 flux in the sampling year.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### atoll: applied scope

graph: supported. Targets: ENVO:00000166.

Whitton et al. compared laboratory light and dark incubations of dried colonies from Aldabra Atoll. This example uses only the Aldabra Nostoc commune material in the first panel of Figure 4.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### bank: applied scope

graph: supported. Targets: ENVO:00000141.

Uchida et al. tested Shibetsu riverbank soils in acetylene-blocked microcosms. This example is restricted to topsoil from site A.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### cave wall: applied scope

graph: supported. Targets: ENVO:00002144.

Lange-Enyedi et al. varied magnesium sulfate supplementation of solid media inoculated with strain OAR-202, isolated from an aragonite-coated cave wall. Carbonates recovered from the highest supplemented medium had higher measured magnesium content than those from the medium with no added magnesium sulfate. This is a bounded culture comparison, not a field mineralization rate or a monotonic dose-response claim.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### geyser: applied scope

graph: supported. Targets: ENVO:00000050.

Keller et al. incubated erupted Old Faithful water in the dark at 90 or 70 degrees C. Cell-attributable radiolabel incorporation was detectable at an earlier sampled time at 90 degrees C. This graph concerns an ex situ temperature comparison and the timing of a measured endpoint, not greater cumulative fixation, an in situ rate or a proven taxon-specific pathway.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### Sediment: applied scope

graph: supported. Targets: habitatmech:GOLD.1b9242774a.

Wang et al. tested the salt requirement of Fodinibius salinus YIM D17, also deposited as DSM 21935. At 37 C, the reported 10 percent NaCl nutrient-agar condition supports growth whereas the reported salt-free condition lies outside both published growth ranges. This is a qualitative culture response of one sediment-derived isolate. It does not establish a sediment-community response, growth rate, viability loss or molecular osmoadaptation pathway.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### terrestrial geologic sediment core: applied scope

graph: supported. Targets: habitatmech:GOLD.04bff31353.

Ray et al. tested Pelosinus strain UFO1, isolated from a terrestrial subsurface sediment core at Oak Ridge. In anoxic freshwater medium containing Fe(III)-NTA, the lactate-amended cell cultures accumulated measured Fe(II), whereas the reported cultures without lactate did not. This is a purified-isolate assay; it does not establish a response of intact cores, the native community or every GOLD source member.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### caldera: applied scope

graph: supported. Targets: ENVO:00000096.

Mohammadi et al. varied oxygen in whole-cell respiration assays of strain 4AC from Solfatara soil within the Campi Flegrei caldera. This example uses methane-grown continuous-culture cells without prior aeration, corresponding to Table 1 footnote g.

The assessment concerns the exact applied content and its inspected original evidence. Shared studies across habitat placements are not independent experiments. Original assay and inference limits remain in the predecessor assessments.

### The inherited unlabeled termite association lacks verified chimney context

provenance: concern. Targets: ENVO:01000129.

The PREGO taxon association remains ecologically discordant and lacks recovered item-level source provenance. The marine category decision and controlled-current graph do not establish the taxon as a characteristic chimney inhabitant or a causal participant.

### A third synonym correction collides with another source annotation

provenance: concern. Targets: ENVO:00000166.

The source-specific REEF, ISLAND exact synonym still collides with an independently imported PREGO related synonym. The endpoint-type correction does not establish a safe provenance-specific synonym edit. Keep this finding open.

### The taxon association conflicts with reported seawater isolation

provenance: concern. Targets: ENVO:00000141.

The current documented PREGO genomic-environments API for NCBITaxon:1121479 explicitly attributes the score-3 Bank association to JGI IMG isolate record 2524023213. This improves the source route beyond the earlier method-based possibilities. The linked IMG page returned HTTP403, so its original isolation context and equivalence to the historical frozen PREGO release remain unverified. The known seawater isolation context remains discordant with the bank habitat. The denitrification graph is an independent soil-culture example; this provenance finding remains open.

## Findings

### F1: The inspected hilltop treatment response has no maintained graph

major / resolved / confirmed; issue key: envo-00000083-hill-chamber-response-graph-gap.

Historical finding: The current record has no causal graph. The inspected primary study supports a bounded chamber-treatment to incubation-response example, and the private native candidate validates. The gap remains open until actual curation and acceptance; it is not a claim that all hill mechanisms have been surveyed or that field CO2 efflux was measured. Applied assessment: The reviewed graph hill_qiu2023_chamber_treatment_incubation_respiration is present in the authoritative overlay and regenerated record. A semi-arid grassland hilltop example from Qiu et al. (2023). The exposure is the complete five-year open-top-chamber treatment, followed by a common-condition soil incubation. It does not isolate temperature from other chamber effects, establish a fungal mediator, or measure field CO2 flux in the sampling year. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph hill_qiu2023_chamber_treatment_incubation_respiration is present in the authoritative overlay and regenerated record. A semi-arid grassland hilltop example from Qiu et al. (2023). The exposure is the complete five-year open-top-chamber treatment, followed by a common-condition soil incubation. It does not isolate temperature from other chamber effects, establish a fungal mediator, or measure field CO2 flux in the sampling year. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F2: The inspected chimney culture contrast has no maintained graph

major / resolved / confirmed; issue key: envo-01000129-controlled-current-graph-gap.

Historical finding: The complete current record and hidden/ignored-inclusive maintained-input inspection show no graph for this owner. The Pillot culture example has a reviewed three-node, two-edge private candidate, with explicit replication and inference limits. A graph gap remains until native application and acceptance; it is not a claim that all chimney mechanisms are missing from the literature. Applied assessment: The reviewed graph marine_chimney_pillot2021_current_consumption is present in the authoritative overlay and regenerated record. A laboratory enrichment from one Capelinhos active black-smoker chimney sample provides a bounded example for the marine chimney habitat. In polarized microbial electrochemical systems, inoculated cultures showed greater current consumption than uninoculated controls; current declined after autoclaving. This comparison does not establish natural vent electrical flux, a particular electron-uptake mechanism, carbon transfer between named organisms or gene mediation. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph marine_chimney_pillot2021_current_consumption is present in the authoritative overlay and regenerated record. A laboratory enrichment from one Capelinhos active black-smoker chimney sample provides a bounded example for the marine chimney habitat. In polarized microbial electrochemical systems, inoculated cultures showed greater current consumption than uninoculated controls; current declined after autoclaving. This comparison does not establish natural vent electrical flux, a particular electron-uptake mechanism, carbon transfer between named organisms or gene mediation. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F3: The marine chimney is assigned to the terrestrial category

major / resolved / confirmed; issue key: envo-01000129-marine-chimney-category.

Historical finding: The maintained TERRESTRIAL category conflicts with the exact marine identity. The proposed PREGO item decision corrects category while preserving exact grounding, parent and independent source provenance; it has not been applied. Applied assessment: The authoritative PREGO item decision assigns AQUATIC to the explicitly marine hydrothermal vent chimney. The regenerated category path changes accordingly; canonical identity, superclass, source counts and the separately unresolved PREGO taxon association are preserved.

Disposition: The authoritative PREGO item decision assigns AQUATIC to the explicitly marine hydrothermal vent chimney. The regenerated category path changes accordingly; canonical identity, superclass, source counts and the separately unresolved PREGO taxon association are preserved. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F4: The inherited unlabeled termite association lacks verified chimney context

major / open / confirmed; issue key: envo-01000129-prego-taxon-source-context.

Historical finding: The raw PREGO habitat-taxon row assigns NCBITaxon:36987 without a label. Inspected NCBI evidence identifies that taxon as Coptotermes formosanus. Its exact ecological or textual source context remains unresolved; no inspected source establishes that it is a characteristic chimney organism. Preserve the raw association pending provenance review instead of treating it as a mechanistic participant or silently substituting a microbial taxon. Applied assessment: The PREGO taxon association remains ecologically discordant and lacks recovered item-level source provenance. The marine category decision and controlled-current graph do not establish the taxon as a characteristic chimney inhabitant or a causal participant.

### F5: Four causal edges combine incompatible experimental scopes

major / resolved / confirmed; issue key: gold-d722422e31-mixed-system-causal-chain.

Historical finding: The graph treats aquifer-sediment culture responses, recombinant protein characterization, a groundwater review and consortium inoculation as one soil-wide selection, expression and catalytic-reduction chain. Those measured systems and contrasts cannot be concatenated without direct evidence for the intervening claims. Applied assessment: Replaced the composite uranium pathway with the independently supported ZJ3 isolate culture contrast from uranium-tailings surface soil. The endpoint is removal of soluble uranium relative to an uninoculated control; reduction, a particular removal mechanism and field remediation are not inferred.

Disposition: Replaced the composite uranium pathway with the independently supported ZJ3 isolate culture contrast from uranium-tailings surface soil. The endpoint is removal of soluble uranium relative to an uninoculated control; reduction, a particular removal mechanism and field remediation are not inferred. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F6: Protein examples do not establish the asserted soil enzyme system

major / resolved / confirmed; issue key: gold-d722422e31-protein-example-causal-attribution.

Historical finding: The group combines characterized RF4 proteins, G. sulfurreducens homologs and a B. subtilis 168 UreC exemplar with aggregate consortium activities. In particular, an organism name and bulk urease response do not identify the responsible strain 168 protein. Preserve characterized-protein scope if retained, and withdraw unsupported attribution to soil uranium catalysis. Applied assessment: Retired A5G8Z6, G5EBD6, Q74G83 and P77837 from the unsupported uranium causal chain. The ZJ3 culture-response graph does not claim protein mediation or substitute an unverified protein example.

Disposition: Retired A5G8Z6, G5EBD6, Q74G83 and P77837 from the unsupported uranium causal chain. The ZJ3 culture-response graph does not claim protein mediation or substitute an unverified protein example. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F7: The definition adds unsupported origin and chemical-form requirements

major / resolved / confirmed; issue key: gold-d722422e31-unestablished-definition-restrictions.

Historical finding: The core source denotes uranium-contaminated soil but does not require both uranyl ions and the enumerated industrial origins. The unrelated active citations do not establish those universal defining restrictions. The finding concerns unsupported scope, not a denial that uranium contamination can arise from mining or contain uranyl. Applied assessment: The authoritative definition now requires elevated uranium concentration without imposing one industrial source, radionuclide composition or oxidation state. The minted habitat identity and contaminated-soil parent remain.

Disposition: The authoritative definition now requires elevated uranium concentration without imposing one industrial source, radionuclide composition or oxidation state. The minted habitat identity and contaminated-soil parent remain. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F8: Both active definition notes cite unrelated publications

major / resolved / confirmed; issue key: gold-d722422e31-unrelated-definition-citations.

Historical finding: The maintained decision and definition rows pair PMID 25852656 with DOI 10.3389/fmicb.2015.00258 as uranium-soil evidence. They resolve to two unrelated papers. Replace the active notes with inspected support while preserving committed historical events. Applied assessment: Withdrawn active habitat support from PMID:25852656 and DOI:10.3389/fmicb.2015.00258, which identify unrelated publications. Wu et al. (2025), PMID:39857289, supports the qualified soil context only; ZJ3 culture evidence is evaluated separately.

Disposition: Withdrawn active habitat support from PMID:25852656 and DOI:10.3389/fmicb.2015.00258, which identify unrelated publications. Wu et al. (2025), PMID:39857289, supports the qualified soil context only; ZJ3 culture evidence is evaluated separately. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F9: Terrestrial-biome setting is represented as a mud-volcano superclass

major / resolved / confirmed; issue key: mud-volcano-terrestrial-biome-context-parent.

Historical finding: The exact GOLD.fef26d8345 source path supplies ENVO:00000446 as a parent. That node describes environmental setting, not a broader type of geological feature. The guarded private exclusion remains unapplied. Applied assessment: The exact GOLD terrestrial-biome context contribution is excluded while the independent volcano superclass and original source path remain. A geological feature is not thereby typed as its surrounding biome.

Disposition: The exact GOLD terrestrial-biome context contribution is excluded while the independent volcano superclass and original source path remain. A geological feature is not thereby typed as its surrounding biome. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F10: Cave location is represented as a speleothem superclass

major / resolved / confirmed; issue key: speleothem-cave-context-parent.

Historical finding: The generated record inherits habitatmech:GOLD.46abb9a153 from the exact GOLD Speleothems path. That cave is the location where the secondary mineral deposit forms. It is not a strictly broader kind of speleothem. The private exclusion has not been applied. Applied assessment: The exact GOLD cave-context parent contribution is excluded while the mineral-deposit superclass and original source path remain. The material deposit is not typed as a cave environment.

Disposition: The exact GOLD cave-context parent contribution is excluded while the mineral-deposit superclass and original source path remain. The material deposit is not typed as a cave environment. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F11: A third synonym correction collides with another source annotation

minor / open / confirmed; issue key: atoll-reef-island-synonym-provenance-collision.

Historical finding: Historical finding: The ENVO REEF, ISLAND entry should be RELATED, but PREGO already has that text/type. The existing correction guard and one-source map cannot preserve both with a simple row. Retain both annotations until a supported provenance-preserving correction is available. Applied assessment: This batch does not resolve this finding. The exact prior target and source/identity or evidence-access limits remain applicable: The ENVO REEF, ISLAND entry should be RELATED, but PREGO already has that text/type. The existing correction guard and one-source map cannot preserve both with a simple row. Retain both annotations until a supported provenance-preserving correction is available. Applied assessment: The source-specific REEF, ISLAND exact synonym still collides with an independently imported PREGO related synonym. The endpoint-type correction does not establish a safe provenance-specific synonym edit. Keep this finding open.

### F12: The taxon association conflicts with reported seawater isolation

minor / open / confirmed; issue key: bank-prego-seawater-association.

Historical finding: Historical finding: Trace the exact PREGO source edge and underlying isolation record, then design a provenance-preserving correction if warranted. The geographic-wording explanation is an inference, not a verified extraction trace. Applied assessment: This batch does not resolve this finding. The exact prior target and source/identity or evidence-access limits remain applicable: Trace the exact PREGO source edge and underlying isolation record, then design a provenance-preserving correction if warranted. The geographic-wording explanation is an inference, not a verified extraction trace. Applied assessment: The current documented PREGO genomic-environments API for NCBITaxon:1121479 explicitly attributes the score-3 Bank association to JGI IMG isolate record 2524023213. This improves the source route beyond the earlier method-based possibilities. The linked IMG page returned HTTP403, so its original isolation context and equivalence to the historical frozen PREGO release remain unverified. The known seawater isolation context remains discordant with the bank habitat. The denitrification graph is an independent soil-culture example; this provenance finding remains open.

### F13: Reported mycelial biomass does not denote a cellular steady state

minor / resolved / confirmed; issue key: boreal-b-horizon-mycelial-mass-state-type.

Historical finding: The maintained mycelial-mass endpoint remains typed as cellular STATE. Renewed supplement access did not establish a faithful replacement quantity. A narrower, privately validated candidate retires boreal_b_reported_mycelium and boreal_b_profile_increases_reported_mycelium while preserving the independently supported soil and solution carbon-13 treatment responses. The original reported biomass contrast is not rejected; it is omitted from this native graph because its representation remains unresolved. Application and acceptance have not occurred. Applied assessment: Retired the unsupported mycelial-mass STATE representation and its response edge, while retaining the two bounded bulk-soil and filtered-solution 13C tracer responses. This does not deny the study's reported biomass contrast or assign a root/fungal mediator or long-term carbon-storage effect.

Disposition: Retired the unsupported mycelial-mass STATE representation and its response edge, while retaining the two bounded bulk-soil and filtered-solution 13C tracer responses. This does not deny the study's reported biomass contrast or assign a root/fungal mediator or long-term carbon-storage effect. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F14: geyser: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: envo-00000050-quality-endpoint-representation.

Historical finding: The response edge denotes earlier sampled detection of the incorporation process. Preserve timing, filtering, abiotic correction and the explicit absence of a calibrated mass fixation rate. Proposed replacement: BIOLOGICAL_PROCESS with label 'Cell-attributable incorporation of bicarbonate-derived radiolabel'. No maintained correction has been applied. Applied assessment: The native endpoint geyser_keller2023_endpoint is now typed BIOLOGICAL_PROCESS and labeled Cell-attributable incorporation of bicarbonate-derived radiolabel. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint geyser_keller2023_endpoint is now typed BIOLOGICAL_PROCESS and labeled Cell-attributable incorporation of bicarbonate-derived radiolabel. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F15: Whole-cell respiration endpoint is typed as a cellular-component quality

minor / resolved / confirmed; issue key: envo-00000096-whole-cell-respiration-endpoint-type.

Historical finding: The endpoint describes dry-mass-normalized whole-cell hydrogen-supported oxygen consumption. The local QUALITY definition denotes a measurable attribute of a cellular component, while BIOLOGICAL_PROCESS represents the assayed respiration process. A process label and process type would retain direction and assay notes without representing a measured rate as a molecular/cellular steady property. This finding does not reject the original contrast or infer an enzyme mediator. The correction is proposed only; no maintained input changed during the committed quality run. Applied assessment: The native endpoint caldera_mohammadi2019_endpoint is now typed BIOLOGICAL_PROCESS and labeled Hydrogen-supported respiration of cultured whole cells. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint caldera_mohammadi2019_endpoint is now typed BIOLOGICAL_PROCESS and labeled Hydrogen-supported respiration of cultured whole cells. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F16: bank: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: envo-00000141-quality-endpoint-representation.

Historical finding: The endpoint measures a soil-process potential using N2O accumulation; it is not a cellular-component attribute. Preserve the acetylene-blocked assay, site A and the measured response direction. Proposed replacement: BIOLOGICAL_PROCESS with label 'Denitrification in acetylene-blocked soil microcosms'. No maintained correction has been applied. Applied assessment: The native endpoint bank_uchida2018_endpoint is now typed BIOLOGICAL_PROCESS and labeled Denitrification in acetylene-blocked soil microcosms. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint bank_uchida2018_endpoint is now typed BIOLOGICAL_PROCESS and labeled Denitrification in acetylene-blocked soil microcosms. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F17: atoll: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: envo-00000166-quality-endpoint-representation.

Historical finding: The endpoint is an assayed conversion of acetylene to ethylene. Retain the chlorophyll-normalized cumulative readout and avoid replacing it with nitrogen fixation. Proposed replacement: BIOLOGICAL_PROCESS with label 'Acetylene reduction by rehydrated colonies'. No maintained correction has been applied. Applied assessment: The native endpoint atoll_whitton1979_endpoint is now typed BIOLOGICAL_PROCESS and labeled Acetylene reduction by rehydrated colonies. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint atoll_whitton1979_endpoint is now typed BIOLOGICAL_PROCESS and labeled Acetylene reduction by rehydrated colonies. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F18: cave wall: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: envo-00002144-quality-endpoint-representation.

Historical finding: The response edge already says increased magnesium content of its object. Represent the carbonate product as the chemical material; retain measured composition and replication limits in the description. This does not identify a pure carbonate phase or claim a precipitation-rate response. Proposed replacement: CHEMICAL with label 'Recovered culture carbonates'. No maintained correction has been applied. Applied assessment: The native endpoint cave_wall_lange2024_endpoint is now typed CHEMICAL and labeled Recovered culture carbonates. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint cave_wall_lange2024_endpoint is now typed CHEMICAL and labeled Recovered culture carbonates. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F19: terrestrial geologic sediment core: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: habitatmech-gold-04bff31353-quality-endpoint-representation.

Historical finding: The response edge already denotes increased measured accumulation of its object. Represent the measured Fe(II) pool as a chemical entity, preserving the ferrozine assay and avoiding a new complex-specific grounding. Proposed replacement: CHEMICAL with label 'Measured aqueous Fe(II) in the isolate culture'. No maintained correction has been applied. Applied assessment: The native endpoint geologic_sediment_core_ray2018_feii is now typed CHEMICAL and labeled Measured aqueous Fe(II) in the isolate culture. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint geologic_sediment_core_ray2018_feii is now typed CHEMICAL and labeled Measured aqueous Fe(II) in the isolate culture. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F20: Sediment: assay endpoint does not fit cellular-component QUALITY

minor / resolved / confirmed; issue key: habitatmech-gold-1b9242774a-quality-endpoint-representation.

Historical finding: The current label already names qualitative growth, a biological process. Change only the type; retain medium dependence and unresolved growth-range boundaries. Proposed replacement: BIOLOGICAL_PROCESS with label 'Reported growth of Fodinibius salinus YIM D17 on nutrient agar'. No maintained correction has been applied. Applied assessment: The native endpoint salt_mine_sediment_wang2012_growth is now typed BIOLOGICAL_PROCESS and labeled Reported growth of Fodinibius salinus YIM D17 on nutrient agar. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim.

Disposition: The native endpoint salt_mine_sediment_wang2012_growth is now typed BIOLOGICAL_PROCESS and labeled Reported growth of Fodinibius salinus YIM D17 on nutrient agar. Its description preserves the measured assay quantity and limits. Stable node and edge identifiers and the original experimental comparison remain; this correction does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F21: Supported flowstone-culture graph remains unapplied

minor / resolved / confirmed; issue key: mineral-deposit-supported-flowstone-culture-graph-not-applied.

Historical finding: The maintained record lacks the bounded graph represented by the inspected private candidate. Actual graph event, session history, forced canary, regeneration and applied acceptance remain outstanding. Applied assessment: The reviewed graph mineral_deposit_ercole2001_flowstone_isolate_precipitation is present in the authoritative overlay and regenerated record. Live isolates from Stiffe's Cave flowstone produced carbonate crystals in laboratory culture, unlike uninoculated and autoclaved-cell controls. This example concerns a carbonate-deposit subtype and does not establish field deposition rates or a mechanism shared by all mineral deposits. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph mineral_deposit_ercole2001_flowstone_isolate_precipitation is present in the authoritative overlay and regenerated record. Live isolates from Stiffe's Cave flowstone produced carbonate crystals in laboratory culture, unlike uninoculated and autoclaved-cell controls. This example concerns a carbonate-deposit subtype and does not establish field deposition rates or a mechanism shared by all mineral deposits. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F22: Supported C14 assay graph remains unapplied

minor / resolved / confirmed; issue key: mud-volcano-supported-c14-graph-not-applied.

Historical finding: The maintained record lacks the scoped experimental graph represented by the private candidate. Actual event/history, canary, regeneration and applied acceptance remain pending. No general natural mechanism is claimed. Applied assessment: The reviewed graph mud_volcano_slobodkin2024_c14_air_headspace is present in the authoritative overlay and regenerated record. Sample C14 from a terrestrial mud volcano had lower assayed methane oxidation with an air headspace than without air. This is a laboratory sample comparison, not a universal oxygen effect or a field emission rate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph mud_volcano_slobodkin2024_c14_air_headspace is present in the authoritative overlay and regenerated record. Sample C14 from a terrestrial mud volcano had lower assayed methane oxidation with an air headspace than without air. This is a laboratory sample comparison, not a universal oxygen effect or a field emission rate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F23: Supported Bilate-soil graph remains unapplied

minor / resolved / confirmed; issue key: rift-valley-supported-bilate-respiration-graph-not-applied.

Historical finding: The maintained record lacks the scoped graph represented by the validated private candidate. Actual event/history, canary, generation and applied acceptance remain outstanding. Applied assessment: The reviewed graph rift_valley_wickander2026_bilate_forage_respiration is present in the authoritative overlay and regenerated record. Soil sampled at Bilate Zuria in the Ethiopian Rift Valley supplied a diluted pot experiment. After cultivation, the Stylosanthes treatment had higher assayed respiration than the Megathyrsus treatment. This comparison does not establish a field response or an effect relative to unplanted soil. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph rift_valley_wickander2026_bilate_forage_respiration is present in the authoritative overlay and regenerated record. Soil sampled at Bilate Zuria in the Ethiopian Rift Valley supplied a diluted pot experiment. After cultivation, the Stylosanthes treatment had higher assayed respiration than the Megathyrsus treatment. This comparison does not establish a field response or an effect relative to unplanted soil. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F24: Supported sea-shore graph remains unapplied

minor / resolved / confirmed; issue key: sea-shore-supported-kelp-graph-not-applied.

Historical finding: The maintained sea-shore record lacks the experimentally supported graph represented by the exact private candidate. The proposal has not undergone actual event/history, canary, generation or applied acceptance. No current scientific gap is declared resolved. Applied assessment: The reviewed graph sea_shore_kelp_amendment_sulfate_reduction is present in the authoritative overlay and regenerated record. A Helgoland sandy-beach example from van Erk et al. 2020. Four incubation replicates per treatment used mixed surface sediment, not independently replicated beaches. The graph describes the complete kelp-addition treatment and measured process; it does not identify a taxon-specific mediator or establish a general field rate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph sea_shore_kelp_amendment_sulfate_reduction is present in the authoritative overlay and regenerated record. A Helgoland sandy-beach example from van Erk et al. 2020. Four incubation replicates per treatment used mixed surface sediment, not independently replicated beaches. The graph describes the complete kelp-addition treatment and measured process; it does not identify a taxon-specific mediator or establish a general field rate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F25: Supported enrichment-response graph remains unapplied

minor / resolved / confirmed; issue key: seep-supported-azide-iron-response-graph-not-applied.

Historical finding: The maintained record lacks the scoped graph represented by the private proposal. Actual event/history, forced canary, generation and applied acceptance remain outstanding. Applied assessment: The reviewed graph seep_fleming2018_azide_iron_accumulation is present in the authoritative overlay and regenerated record. Material from the Lakeside Drive freshwater iron seep supplied mixed-culture enrichments. Azide addition reduced their assayed Fe(III) accumulation. This is a laboratory treatment response, not a field flux estimate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes.

Disposition: The reviewed graph seep_fleming2018_azide_iron_accumulation is present in the authoritative overlay and regenerated record. Material from the Lakeside Drive freshwater iron seep supplied mixed-culture enrichments. Azide addition reduced their assayed Fe(III) accumulation. This is a laboratory treatment response, not a field flux estimate. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

### F26: Supported culture-precipitation graph remains unapplied

minor / resolved / confirmed; issue key: speleothem-supported-culture-graph-not-applied.

Historical finding: The maintained record lacks the bounded culture graph represented by the inspected private candidate. Actual event/history, canary, regeneration and applied acceptance are pending. This proposal does not establish a general natural speleothem mechanism. Applied assessment: The reviewed graph speleothem_ercole2001_live_isolate_precipitation is present in the authoritative overlay and regenerated record. Live flowstone isolates produced carbonate crystals in laboratory cultures; uninoculated and autoclaved-cell controls lacked detectable precipitation. This comparison does not establish natural speleothem formation rates. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. The response quotation was separately improved to the verified publisher abstract wording; the original Results quotation was verified, and no abstract-cache exception was added.

Disposition: The reviewed graph speleothem_ercole2001_live_isolate_precipitation is present in the authoritative overlay and regenerated record. Live flowstone isolates produced carbonate crystals in laboratory cultures; uninoculated and autoclaved-cell controls lacked detectable precipitation. This comparison does not establish natural speleothem formation rates. Source-derived assay conditions and inference limits remain in the native nodes and evidence notes. The response quotation was separately improved to the verified publisher abstract wording; the original Results quotation was verified, and no abstract-cache exception was added. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close an external issue.

## Recommended Actions And Acceptance Checks

### ACT1

Address the retained finding: The inherited unlabeled termite association lacks verified chimney context

- Inspect primary evidence for the unresolved identity or source-context claim, preserving its exact predecessor targets.
- Use maintained native input paths and preserve independent source counts and provenance.
- Regenerate, inspect and validate any separately justified correction.

### ACT2

Address the retained finding: A third synonym correction collides with another source annotation

- Inspect primary evidence for the unresolved identity or source-context claim, preserving its exact predecessor targets.
- Use maintained native input paths and preserve independent source counts and provenance.
- Regenerate, inspect and validate any separately justified correction.

### ACT3

Address the retained finding: The taxon association conflicts with reported seawater isolation

- Inspect primary evidence for the unresolved identity or source-context claim, preserving its exact predecessor targets.
- Use maintained native input paths and preserve independent source counts and provenance.
- Regenerate, inspect and validate any separately justified correction.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/; All 17 complete projections and inspected components | supports | Eight new and nine revised graphs contain 52 nodes and 35 edges. Complete prior scientific projections, fresh semantic changes, native events and the corrected speleothem canary were inspected. All source attestations remain unchanged. |
| E2 | curation/; Committed native inputs | supports | The authoritative changes are committed in 90f209309272bfbdeaabab522f71ad447798bacc. The marine hydrothermal vent chimney moves to AQUATIC with its published URL retained. The boreal B-horizon graph retains measured tracer outcomes; the uranium graph uses the scoped ZJ3 assay and removes unsupported protein instances. |
| E3 | scripts/run_qc.py; Complete QC at c7b8acbd1c338f5733c0cacd8623af065018be46 | supports | The full authoritative gate exited zero on the same clean starting and ending commit. Technical acceptance does not establish whole-corpus scientific completeness. |
| E4 | scripts/run_shared_evidence_validator.py; Successful evidence gate after quotation repair | supports | The gate passes with 2256 evidence items, 1047 quote-bearing items, 861 validated quotations and 1209 unquoted items. The existing 28 missing-cache, 1 unsupported-reference and 157 snippet findings remain within the unchanged exception ledger. |
| E5 | conf/id_label_targets.yaml; Ontology label correspondence | supports | The gate passes with 1350 canonical labels, 1 synonym, 5 declared exceptions and 2301 items skipped for lack of an adapter. |
| E6 | pages/; Complete visible product changes and propagation | supports | All 17 owner pages propagate 17 graphs, 52 nodes, 35 edges and 36 evidence notes. All 20 non-owner visible deltas were read. Category entries and all three source-map artifacts were verified. The existing renderer omits 49 full node descriptions and one speleothem quotation, which remain in native YAML. No independent visual-layout review is asserted. |
| E7 | reviews/structured/; All active predecessors of 26 finding families | supports | The 2786-bundle canonical inventory remains byte-identical. Thirty active predecessor occurrences are retained for 26 open families. Twenty already resolved historical groups are left unchanged, preserving their original cross-target scope. |
| E8 | history/; Append-only histories and actual graph events | supports | The original application contains 23 native histories and 18 actual graph events: eight additions, nine original revisions and one quotation correction. Two generated decision/definition events are rederived for uranium soil. The separate citation-registry repair adds one native history, bringing the accepted total to 24; it adds no graph event. No committed history record was edited. This follow-up adds no curation event or record-status promotion. |
| E9 | references_cache/DOI_10.5038%2F1827-806x.30.1.6.md; Ercole 2001 publisher abstract and corrected quotation | supports | The original failed gate is retained. The speleothem quotation now uses the publisher abstract statement about uninoculated and autoclaved-cell controls, which the validator can test against a truthful abstract cache. Stable graph identifiers, assay scope and claim remain unchanged; no exception was added. |
| E10 | https://prego.hcmr.gr/api/json/organism/environments/genomic/1121479; Current bank association and linked IMG taxon 2524023213 | supports | The complete current response identifies the bank association as JGI IMG, Isolates, score 3. This identifies a present route, but does not reconstruct the frozen release or establish bank habitat context. Direct access to the linked IMG page returned HTTP 403; the historical attribution finding remains open. |
| E11 | curation/external_xrefs.tsv; Verified taxon citation registry repair and append-only history | supports | The original full-QC run reported an unresolved decision-note citation to NCBITaxon:36987. The inspected OLS identity was registered as Coptotermes formosanus without adding a record xref, hierarchy claim or endorsement of the PREGO association. All 3218 generated record hashes were unchanged by this repair. Its actual history and the original failed QC remain preserved; the subsequent clean-commit full QC supplies acceptance. |
| E12 | scripts/run_qc.py; Original failed QC retained | supports | The complete original QC diagnostics were read. Its citation-registry failure motivated the separate repair. This failed run is not represented as passed or substituted for the later successful run. |
| E13 | https://doi.org/10.5038/1827-806X.30.1.6; Publisher abstract cache; exact committed bytes separately verified at references_cache/DOI_10.5038%2F1827-806x.30.1.6.md | supports | The native source-input path guard rejects the literal percent-encoded cache filename. Its SHA256 is retained here and its bytes were checked against the accepted commit without changing the native guard or maintained cache. |
| P1 | reviews/structured/20261214T053307Z-hill-chamber-incubation-response-proposal/review.yaml; Immutable source assessment and scientific limits | supports | A three-node, two-edge private graph represents a controlled hilltop chamber-treatment response measured by subsequent soil incubation. One major graph-gap finding remains open. Inherited association provenance, uninspected figure pixels and supplementary data, actual curation and acceptance remain explicit limits. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P2 | reviews/structured/20261214T051436Z-marine-chimney-current-response-proposal/review.yaml; Immutable source assessment and scientific limits | supports | The marine chimney has a reviewed laboratory current-response candidate and an exact AQUATIC category correction. Both remain private proposals. Three major findings stay open: category, absent maintained graph and unresolved PREGO taxon context. No field mechanism, taxon-mediated pathway or scientific completion is inferred. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P3 | reviews/structured/20261212T083438Z-uranium-soil-repair-and-limited-candidate/review.yaml; Immutable source assessment and scientific limits | supports | The current owner has four open major findings concerning wrong definition citations, unsupported defining restrictions, a mixed-system causal chain and protein attribution. A private two-row definition repair and a three-node, two-edge soil-pot candidate project cleanly through the native corpus builder, changing only this owner. The candidate records complete-treatment responses with PARTIAL support because independent analytical replication and sterile-carrier controls are unclear. It is evidence-limited and earns no completed-enrichment credit; no maintained repair has been applied. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P4 | reviews/structured/20261214T051206Z-uranium-soil-zj3-repair-proposal/review.yaml; Immutable source assessment and scientific limits | supports | Four major findings remain open in the maintained uranium-soil record: unrelated definition citations, unsupported defining restrictions, a mixed-system causal chain and protein attribution. The reviewed replacement combines a two-row context repair with a three-node, two-edge graph of the soil-derived ZJ-3 culture experiment. Native private generation changes only this owner and preserves the other 3,217 complete concepts. No maintained repair or final acceptance is claimed. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P5 | reviews/structured/20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal/review.yaml; Immutable source assessment and scientific limits | supports | The current terrestrial-biome parent confuses setting with superclass. The private correction and a bounded C14 assay graph passed projection checks. Both findings remain open; the inherited taxon association and upstream volcano-definition scope remain unverified. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P6 | reviews/structured/20261214T025846Z-speleothem-culture-graph-and-parent-proposal/review.yaml; Immutable source assessment and scientific limits | supports | The current cave parent misstates a location as a superclass. A private correction and a bounded culture-precipitation graph passed native projection checks. Both findings remain open until actual curation and acceptance. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P7 | reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml; Immutable source assessment and scientific limits | supports | Fifty-nine new graphs and one narrowed cryoconite graph are applied across a 68-owner curation batch. 128 findings are newly resolved, 1 prior resolution is retained and 42 findings remain open, including nine newly observed endpoint-type mismatches. This scoped follow-up does not complete the wider habitat goal. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P8 | reviews/structured/20261214T014830Z-boreal-b-tracer-only-repair-proposal/review.yaml; Immutable source assessment and scientific limits | supports | A narrower four-node, three-edge candidate retains the two observed carbon-13 pool treatment responses and removes the mis-typed mycelial-mass endpoint. One minor finding stays open pending native application and acceptance. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P9 | reviews/structured/20261214T040420Z-mineral-deposit-flowstone-culture-proposal/review.yaml; Immutable source assessment and scientific limits | supports | A restricted flowstone-isolate precipitation example is supported under the broader mineral-deposit owner. The validated private graph remains unapplied. Separate collection evidence supports the inherited strain occurrence without assigning it a graph role. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P10 | reviews/structured/20261214T033036Z-rift-valley-bilate-respiration-proposal/review.yaml; Immutable source assessment and scientific limits | supports | A bounded laboratory respiration graph is supported and privately validated. It remains unapplied; inherited taxon and synonym scope are not endorsed. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P11 | reviews/structured/20261214T022523Z-sea-shore-kelp-sulfate-reduction-proposal/review.yaml; Immutable source assessment and scientific limits | supports | The three-node proposal has inspected source support and passed private validation. One minor finding stays open until actual curation and acceptance; the review does not endorse inherited taxon assertions. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |
| P12 | reviews/structured/20261214T035355Z-seep-azide-iron-response-proposal/review.yaml; Immutable source assessment and scientific limits | supports | The primary text supports a bounded enrichment treatment-response graph. The validated private proposal remains unapplied; inherited taxon residency is not newly endorsed. Its source-access, context, measurement, replication and inference limits remain attributed to that observation. |

## Limits And Additional Notes

- Same-agent partial follow-up; no independent peer review or exhaustive mechanism coverage.
- Original full-text, figure, replication, habitat identity and assay restrictions remain in immutable predecessor assessments.
- Component and isolate experiments do not establish universal habitat behavior, field rates or unmeasured molecular mediation.
- Atoll synonym provenance, bank source context and the chimney PREGO taxon association remain unresolved. A graph gap does not prove literature absence.
- The strict evidence gate retains its existing exceptions and does not validate every unquoted interpretation.
- No source upload occurs in this follow-up. Local-only choices remain in force and pending registrations are not reported shared.
- The unchanged renderer omits 49 full node descriptions and one quotation; these remain in native YAML. No independent visual-layout inspection is asserted.
- Two decision-table lines have required final empty TSV fields; field values have no trailing whitespace.
- No external issue closure, branch push, merge or wider-goal completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T003933Z-seventeen-habitats-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Seventeen habitat owners: applied causal graphs and provenance corrections'
started_at: '2026-12-14T13:50:30Z'
finished_at: '2026-12-15T00:39:33Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up of immutable source assessments, complete
    record and product changes, and actual committed validation; not independent peer
    review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Eight new and nine revised graphs are applied across 17 habitat owners. Twenty-three
  finding families are resolved and three remain open. This scoped follow-up does
  not complete the wider habitat goal.
source:
  git_revision: c7b8acbd1c338f5733c0cacd8623af065018be46
  state: git_commit
  inputs:
  - path: curation/causal_graphs/atoll.yaml
    sha256: d887837c476e4b9ebfd99f77b0931f5eba8550a1cc29cc3ec3cb517bd662ae82
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    sha256: 69b98fa15bbdb7266165590c97eb411b5eb2781335a8c055f9973c13e874692d
    role: context
  - path: curation/causal_graphs/bank.yaml
    sha256: f1bce78bf074f377f0a9ed49dd633d9b4ac442290db15c82949880f27af7076f
    role: context
  - path: curation/causal_graphs/caldera.yaml
    sha256: 1484c49ba5ad6dcd3e13454c3c6dae8fff0fb6ec298b137d0ba574965c25e73d
    role: context
  - path: curation/causal_graphs/cave_wall.yaml
    sha256: 2216f805fe7bc71d15b315a4bd9f65dbb369143280ff1b3922d38ee1de521f8c
    role: context
  - path: curation/causal_graphs/geyser.yaml
    sha256: c4f1beac1af1aa562cbb21acdca74b9bc1373614a917bc14ca5c71ea761f5b82
    role: context
  - path: curation/causal_graphs/hill.yaml
    sha256: d75efbb68398fd7d5992c9c9491d09f07541e07760baf28f53ae394539963ba4
    role: context
  - path: curation/causal_graphs/marine_hydrothermal_vent_chimney.yaml
    sha256: 6e9dac978782205898b2f1632ba556750ebb23e32f80cfdde1af9c21c1f8223f
    role: context
  - path: curation/causal_graphs/mineral_deposit.yaml
    sha256: 830643e91bbc0efa0c61549c036e093ffe2e92ba1d4f80b0de6f83f304d388fd
    role: context
  - path: curation/causal_graphs/mud_volcano.yaml
    sha256: e72708c199dfe1de248e45483b456fa35b6b9624801427828b9d6243d59a8a48
    role: context
  - path: curation/causal_graphs/rift_valley.yaml
    sha256: edfc82d32102024d732c940fedf93f8b2385d9964de4bd709f431fc4b0cb3789
    role: context
  - path: curation/causal_graphs/sea_shore.yaml
    sha256: 18912b8544831a59c7cd392ccaeee10e9825add8d5107c8895b1bb38d7b9476d
    role: context
  - path: curation/causal_graphs/sediment__64de18a4.yaml
    sha256: b410ce25cc63279c4dbc8bdc925f60e019b52821ba26c86f9ac84f2bdf6d5f43
    role: context
  - path: curation/causal_graphs/sediment_core.yaml
    sha256: 380a0f25af9e5a60a669b7d3d809aabd559911c3c8e91f80e527486c8cf04842
    role: context
  - path: curation/causal_graphs/seep.yaml
    sha256: e869cce7224b0ba2657104f7c5027da043bea5f9be68915dbc241714b39f282e
    role: context
  - path: curation/causal_graphs/speleothem.yaml
    sha256: 519844477802a41a2933cc8d73f7dc4920c4ec5327a0ca789fa96a845e2b440c
    role: context
  - path: curation/causal_graphs/uranium_contaminated.yaml
    sha256: d3a05e1e3602480862c3dddcff666c732a26911dc28c0e20cbdd6e5d1ad33d9a
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: curation/external_xrefs.tsv
    sha256: 5a0e48386630bd521f5bbf2a8c59a3ef9e8f93097b63c445f74f3410c5c74b36
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 652e005a2d81498cb6e6336e2c1b03a02b39612a85ed59953ac77c074175714d
    role: context
  - path: curation/term_requests.tsv
    sha256: d398473e677796dfce8e3f5cd1aa286ee87da1390dd85e32accaeac39b440aec
    role: context
  - path: data/habitats/aquatic/marine_hydrothermal_vent_chimney.yaml
    sha256: a930eb7f268422fb9ccfee5c57fc23a4085daacdf18a06e393756f7aa4d27cdf
    role: target
  - path: data/habitats/terrestrial/atoll.yaml
    sha256: 4a9fc51a7c6b0da24045ac03d834e99d66257cbce4f4eb791ab337a07a10a0e4
    role: target
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: 1beced3d490a680312782a50bc20fa0e5493d4d66dbad9983f8f613e0d7a38f6
    role: target
  - path: data/habitats/terrestrial/bank.yaml
    sha256: e8459efd93ba1bdad60b8a5b90413e7b7b89107ca0dd1be32aa694f61587cf82
    role: target
  - path: data/habitats/terrestrial/caldera.yaml
    sha256: 22bb3c787a90ec5514d2cbd1a46802978e838618dbcb574196891f583e862316
    role: target
  - path: data/habitats/terrestrial/cave_wall.yaml
    sha256: 38f02a5ef2821bbb17a333229a375b0d2da658693c0365dd4af79eb58444ea6b
    role: target
  - path: data/habitats/terrestrial/geyser.yaml
    sha256: 0d81b18e68b4926c4c114f95c8c5bddafbc1d4ac2c7fd17cc5b154c0b8501496
    role: target
  - path: data/habitats/terrestrial/hill.yaml
    sha256: c2c0a401ea51af960b15f409a4abf4e666b644c37c01db8010b0c087d1699e47
    role: target
  - path: data/habitats/terrestrial/mineral_deposit.yaml
    sha256: 198b9660bd860fad65a51116712a3ac829369e048c5025a1099ab0c043e34893
    role: target
  - path: data/habitats/terrestrial/mud_volcano.yaml
    sha256: d564f878e38c5b4600fb45221f5a227b8f0f639ae25bb40b491785f00e953b43
    role: target
  - path: data/habitats/terrestrial/rift_valley.yaml
    sha256: b49b0a434f8a017ac90ddc47a7d2bdacfc6aa27c736eb56071378d672c7de4df
    role: target
  - path: data/habitats/terrestrial/sea_shore.yaml
    sha256: 993679f50c93d24a39d198d6d66aa6e0089663f60d8fc6ad210a4d2d47773b04
    role: target
  - path: data/habitats/terrestrial/sediment__64de18a4.yaml
    sha256: a07d0f67b2773caaf3cdf598713090ded4882a8fe0c3d7aa1c5f4e931ecce528
    role: target
  - path: data/habitats/terrestrial/sediment_core.yaml
    sha256: 6058186282eeac1fdb65fc8eccdd1e43b4c6a8e2a56ca5794cf3146087219d5a
    role: target
  - path: data/habitats/terrestrial/seep.yaml
    sha256: d88939996005046a1b1a1e388f555ee48e4d321e32063b27654f579eaa4d9133
    role: target
  - path: data/habitats/terrestrial/speleothem.yaml
    sha256: dae173590373934c0c2c96a298bd2eccb7945a305f9c2c6d394d6ef582450c06
    role: target
  - path: data/habitats/terrestrial/uranium_contaminated.yaml
    sha256: 772c3501b2586cddd73d0a6d5a05a0ea3b0e75ec468f9aed085b9d3ed0e99400
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
    role: context
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/mappings/marine_hydrothermal_vent_chimney/2026-12-14T132515Z-codex-gpt-6-570b06.yaml
    sha256: 8310d51e00658ba396fc26e3027fb8b6ea5aca5a63b34ebe2305cdf75c52f331
    role: context
  - path: history/mappings/uranium_contaminated/2026-12-14T132514Z-codex-gpt-6-1d5582.yaml
    sha256: 981be7921444e1c29e8f3087d9eb7b9b420d24415e3aa6e68b8464a5ad30fc23
    role: context
  - path: history/other/atoll/2026-12-14T132521Z-codex-gpt-6-d2d9e6.yaml
    sha256: 2476ec6237a97a86511607992bda5dc7c6cad411d9e01b18c9e161c2ac535080
    role: context
  - path: history/other/b_horizon_subsoil__651ed64d/2026-12-14T132511Z-codex-gpt-6-a07a00.yaml
    sha256: 2f67dc6e53a625de48baf0664f6fec679cdb70575959ff4dcd820e47a6529a86
    role: context
  - path: history/other/bank/2026-12-14T132522Z-codex-gpt-6-027800.yaml
    sha256: 7d6e7a9c21cf1acb314ccaebb9d1ae3d91a16431cc9f974e7b67232e6842e1d9
    role: context
  - path: history/other/caldera/2026-12-14T132527Z-codex-gpt-6-037c2d.yaml
    sha256: 7f9f897c1cb3e3908c325e8103e3b3c49f6dbb6c070a0e9c2730279fd243902e
    role: context
  - path: history/other/cave_wall/2026-12-14T132523Z-codex-gpt-6-dac140.yaml
    sha256: 4cc41b600b28648eea9749f9940850e6cdf8d589ac2e0f5d5c79286ee862681d
    role: context
  - path: history/other/geyser/2026-12-14T132524Z-codex-gpt-6-4a3c60.yaml
    sha256: 117790898c32db8d9b56beb140a86b403039458e379d87024cfb4da9a4203629
    role: context
  - path: history/other/hill/2026-12-14T132520Z-codex-gpt-6-6f2dcb.yaml
    sha256: fb6f9efbc2ab0632765ec86e33dd49643e937e0378f0f24d7c18bf0f0eed5b6d
    role: context
  - path: history/other/marine_hydrothermal_vent_chimney/2026-12-14T132513Z-codex-gpt-6-1a1dc9.yaml
    sha256: 9fac831872df60275b01dff387c03876711fe0ce895a56c7ca27d7d00671bdbe
    role: context
  - path: history/other/marine_hydrothermal_vent_chimney/2026-12-14T194432Z-codex-gpt-6-2898ef.yaml
    sha256: 346bad83188a66d90754142533892b9efca82fa8767854550fa4d54dd5f1c712
    role: context
  - path: history/other/mineral_deposit/2026-12-14T132510Z-codex-gpt-6-9f1503.yaml
    sha256: 3ab99240a1cc4153d603c8827fc3e7c38a464f3857e4cae8fbd0dd0be56d50d4
    role: context
  - path: history/other/mud_volcano/2026-12-14T132507Z-codex-gpt-6-e6c14f.yaml
    sha256: efb49c265501f0ae112bd2cae75d83f80da0104e406b0c0dd6938713b93c16b1
    role: context
  - path: history/other/mud_volcano/2026-12-14T132519Z-codex-gpt-6-59d7a8.yaml
    sha256: 312163ee62dac642ec70e76e8160f21bcf4cdb0411a91a81d81c2c68895983a4
    role: context
  - path: history/other/rift_valley/2026-12-14T132508Z-codex-gpt-6-63bcf4.yaml
    sha256: f3315d7475473fed9440f9a3e6d64211768124809a5b4583ac1d072ef43fc34b
    role: context
  - path: history/other/sea_shore/2026-12-14T132504Z-codex-gpt-6-676491.yaml
    sha256: fc062042536c4f75eaf36659ef6ad7b3b029cbeed635e91ea7c034671b7e933d
    role: context
  - path: history/other/sediment__64de18a4/2026-12-14T132525Z-codex-gpt-6-605cd2.yaml
    sha256: 26e07a40825dc50f178b359a112db33ac04b133d1812a2fff43c41dc606a6c8b
    role: context
  - path: history/other/sediment_core/2026-12-14T132526Z-codex-gpt-6-26221c.yaml
    sha256: 2f9d832b5b7bad6d6931e6e4e1dd051e3532facd0122c3c41d5005191c50f5d1
    role: context
  - path: history/other/seep/2026-12-14T132509Z-codex-gpt-6-c4d7e7.yaml
    sha256: e0bbbfec8bda1d6570fc31bcf0b372245f4b410d9fe63585b53cd49accc50643
    role: context
  - path: history/other/speleothem/2026-12-14T132506Z-codex-gpt-6-58698f.yaml
    sha256: cb3705ff9d052fe32782a02fa3243b8ff0f12a98ad0b65205465276f0e5900ed
    role: context
  - path: history/other/speleothem/2026-12-14T132518Z-codex-gpt-6-584f37.yaml
    sha256: 7354ac78d0b078ed89bb75fbd84476a544c5e0857461848263df011b9b0c4eb7
    role: context
  - path: history/other/uranium_contaminated/2026-12-14T132512Z-codex-gpt-6-100be9.yaml
    sha256: 215eb878e9361bafd46e972885c7f982bb04672886e25a38c1b720a31c659a15
    role: context
  - path: history/other/uranium_contaminated/2026-12-14T132516Z-codex-gpt-6-47d752.yaml
    sha256: 27f5267d6c73f4c7785000acbcba1d0c77610cbde4c06bb4f7b1016a1b27b07d
    role: context
  - path: reviews/structured/20261212T083438Z-uranium-soil-repair-and-limited-candidate/review.yaml
    sha256: 220866e201154149037c11e5e937f999b2c1408b1f49d113b2aec80e503a8232
    role: context
  - path: reviews/structured/20261214T014830Z-boreal-b-tracer-only-repair-proposal/review.yaml
    sha256: 8d25e813117296081bdd6e5f356b5865e2af3d8d082780afaa8dead2c46300d9
    role: context
  - path: reviews/structured/20261214T022523Z-sea-shore-kelp-sulfate-reduction-proposal/review.yaml
    sha256: de92dc55520d918f75c0b12fe4e7d4ea6cf1eb03fa5408df4f9dd158d2889b83
    role: context
  - path: reviews/structured/20261214T025846Z-speleothem-culture-graph-and-parent-proposal/review.yaml
    sha256: a5b6dd01e2164dea6c1ef7e52e50e36e1d7364bbd46b607d57c3e2783afc8a47
    role: context
  - path: reviews/structured/20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal/review.yaml
    sha256: 2b5f17532b0d51007959d6bfc327c96f44b96b8df423f6ef0a6fbde5fa7ca9be
    role: context
  - path: reviews/structured/20261214T033036Z-rift-valley-bilate-respiration-proposal/review.yaml
    sha256: 5411195c26934866686041127606847175c9173bc26aa7a89969cc63a751c38e
    role: context
  - path: reviews/structured/20261214T035355Z-seep-azide-iron-response-proposal/review.yaml
    sha256: c112d52fca99fb79bf56aa599ef5a035971771733aeb7823d432199503e10093
    role: context
  - path: reviews/structured/20261214T040420Z-mineral-deposit-flowstone-culture-proposal/review.yaml
    sha256: df12890aaac3e8e3c3b971ed955c90c22661bb9f61bdbb96c235d46e7362fdd7
    role: context
  - path: reviews/structured/20261214T051206Z-uranium-soil-zj3-repair-proposal/review.yaml
    sha256: 9bca01b3491aa465b0b6513d783c3e6eb2543283f02c8b6b151d130e4a843769
    role: context
  - path: reviews/structured/20261214T051436Z-marine-chimney-current-response-proposal/review.yaml
    sha256: 2f33ee22d6d7a1b0db4db41139c04258c61ef1dd0d263e2546cfb045bfa45a9e
    role: context
  - path: reviews/structured/20261214T053307Z-hill-chamber-incubation-response-proposal/review.yaml
    sha256: f1377d8ed2828b1f1280c7ef3314ec154080660987f53d6a38b2d158acb4c358
    role: context
  - path: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
    sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
    role: context
  - path: scripts/mechanism_graph.py
    sha256: 20684d7982b8e44ca2a64c8c697fde3cac192325b235a4109f60632314846592
    role: context
  - path: scripts/render_pages.py
    sha256: 7295256294763784f861546d937e19ebaa2d2eccf89d01f6f2ebf5365030c509
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/templates/habitat.html
    sha256: f9a7a1e6a98502a52f5b1cc1148ce01561d3d1730899aa4d321438a5c1672824
    role: context
targets:
- target_id: ENVO:00000485
  path: data/habitats/terrestrial/sea_shore.yaml
  label: sea shore
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_shore.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000327
  path: data/habitats/terrestrial/speleothem.yaml
  label: speleothem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/speleothem.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000402
  path: data/habitats/terrestrial/mud_volcano.yaml
  label: mud volcano
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.fef26d8345 terrestrial-biome context contribution
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud_volcano.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000302
  path: data/habitats/terrestrial/rift_valley.yaml
  label: rift valley
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rift_valley.yaml
    role: Maintained causal overlay
- target_id: ENVO:01000262
  path: data/habitats/terrestrial/seep.yaml
  label: seep
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/seep.yaml
    role: Maintained causal overlay
- target_id: ENVO:01000255
  path: data/habitats/terrestrial/mineral_deposit.yaml
  label: mineral deposit
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_deposit.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.fd21f91e1f
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  label: boreal forest soil B horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative graph overlay
- target_id: habitatmech:GOLD.d722422e31
  path: data/habitats/terrestrial/uranium_contaminated.yaml
  label: uranium-contaminated soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained graph or exact identity, hierarchy and provenance input
- target_id: ENVO:01000129
  path: data/habitats/aquatic/marine_hydrothermal_vent_chimney.yaml
  label: marine hydrothermal vent chimney
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_hydrothermal_vent_chimney.yaml
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: curation/external_xrefs.tsv
    role: Verified taxon citation registry entry; not a new habitat association
- target_id: ENVO:00000083
  path: data/habitats/terrestrial/hill.yaml
  label: hill
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/hill.yaml
    role: Maintained causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen habitat attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Ontology identity and synonyms
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item-level mapping decisions
- target_id: ENVO:00000166
  path: data/habitats/terrestrial/atoll.yaml
  label: atoll
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll.yaml
    role: Maintained target input
- target_id: ENVO:00000141
  path: data/habitats/terrestrial/bank.yaml
  label: bank
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
- target_id: ENVO:00002144
  path: data/habitats/terrestrial/cave_wall.yaml
  label: cave wall
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_wall.yaml
    role: Maintained target input
- target_id: ENVO:00000050
  path: data/habitats/terrestrial/geyser.yaml
  label: geyser
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geyser.yaml
    role: Maintained target input
- target_id: habitatmech:GOLD.1b9242774a
  path: data/habitats/terrestrial/sediment__64de18a4.yaml
  label: Sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__64de18a4.yaml
    role: Maintained target input
- target_id: habitatmech:GOLD.04bff31353
  path: data/habitats/terrestrial/sediment_core.yaml
  label: terrestrial geologic sediment core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment_core.yaml
    role: Maintained target input
- target_id: ENVO:00000096
  path: data/habitats/terrestrial/caldera.yaml
  label: caldera
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/caldera.yaml
    role: Maintained target input
scope:
  description: Scientific application fidelity and accepted technical scope of the
    exact 17-owner batch.
  selection: All 17 application owners and all 26 selected open finding families with
    every active predecessor.
  coverage: partial
  population_size: 17
  reviewed_target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  exclusions:
  - target: Fresh exhaustive whole-corpus scientific review
    reason: This follow-up preserves predecessor source limits and addresses the applied
      batch only.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/
  locator: All 17 complete projections and inspected components
  summary: Eight new and nine revised graphs contain 52 nodes and 35 edges. Complete
    prior scientific projections, fresh semantic changes, native events and the corrected
    speleothem canary were inspected. All source attestations remain unchanged.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: fb1a6a702717295841d0abf084a74ba77fab0d1b83d25ba982301bf58cc9870d
- evidence_id: E2
  kind: record_content
  reference: curation/
  locator: Committed native inputs
  summary: The authoritative changes are committed in 90f209309272bfbdeaabab522f71ad447798bacc.
    The marine hydrothermal vent chimney moves to AQUATIC with its published URL retained.
    The boreal B-horizon graph retains measured tracer outcomes; the uranium graph
    uses the scoped ZJ3 assay and removes unsupported protein instances.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 5b6e1133bc083ec96c1a0cbd34023e7dcbf94aef8a5436fe5490df608e3eec87
- evidence_id: E3
  kind: validation
  reference: scripts/run_qc.py
  locator: Complete QC at c7b8acbd1c338f5733c0cacd8623af065018be46
  summary: The full authoritative gate exited zero on the same clean starting and
    ending commit. Technical acceptance does not establish whole-corpus scientific
    completeness.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: d555e601f570f1a680ac50c06b6e6b85244b1c689b64a42e394bd117b8ba591f
- evidence_id: E4
  kind: validation
  reference: scripts/run_shared_evidence_validator.py
  locator: Successful evidence gate after quotation repair
  summary: The gate passes with 2256 evidence items, 1047 quote-bearing items, 861
    validated quotations and 1209 unquoted items. The existing 28 missing-cache, 1
    unsupported-reference and 157 snippet findings remain within the unchanged exception
    ledger.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 136f4281ad80e23f58754a5ca90a6be035a56e079d13ebeebe47bb75623028ba
- evidence_id: E5
  kind: validation
  reference: conf/id_label_targets.yaml
  locator: Ontology label correspondence
  summary: The gate passes with 1350 canonical labels, 1 synonym, 5 declared exceptions
    and 2301 items skipped for lack of an adapter.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 6b93dde0fc5c38fdaa13bf1d690aa6f0e865b052671cc37d4893eb85180f90ee
- evidence_id: E6
  kind: record_content
  reference: pages/
  locator: Complete visible product changes and propagation
  summary: All 17 owner pages propagate 17 graphs, 52 nodes, 35 edges and 36 evidence
    notes. All 20 non-owner visible deltas were read. Category entries and all three
    source-map artifacts were verified. The existing renderer omits 49 full node descriptions
    and one speleothem quotation, which remain in native YAML. No independent visual-layout
    review is asserted.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 40cd8d28437bd8583ce33e9998ad54b846e32e909a0c4282d072d4c9b19ba654
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/
  locator: All active predecessors of 26 finding families
  summary: The 2786-bundle canonical inventory remains byte-identical. Thirty active
    predecessor occurrences are retained for 26 open families. Twenty already resolved
    historical groups are left unchanged, preserving their original cross-target scope.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 4bcf655e3f6a3ac0f3047dc9a001b550bde44d63a1e68b3d006d25ca3e19cdb4
- evidence_id: E8
  kind: record_content
  reference: history/
  locator: Append-only histories and actual graph events
  summary: 'The original application contains 23 native histories and 18 actual graph
    events: eight additions, nine original revisions and one quotation correction.
    Two generated decision/definition events are rederived for uranium soil. The separate
    citation-registry repair adds one native history, bringing the accepted total
    to 24; it adds no graph event. No committed history record was edited. This follow-up
    adds no curation event or record-status promotion.'
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: fb1a6a702717295841d0abf084a74ba77fab0d1b83d25ba982301bf58cc9870d
- evidence_id: E9
  kind: record_content
  reference: references_cache/DOI_10.5038%2F1827-806x.30.1.6.md
  locator: Ercole 2001 publisher abstract and corrected quotation
  summary: The original failed gate is retained. The speleothem quotation now uses
    the publisher abstract statement about uninoculated and autoclaved-cell controls,
    which the validator can test against a truthful abstract cache. Stable graph identifiers,
    assay scope and claim remain unchanged; no exception was added.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: d29ff0a7111341dca24377b7e3f459705d84d8322250ad33969818e3426911ba
- evidence_id: E10
  kind: database
  reference: https://prego.hcmr.gr/api/json/organism/environments/genomic/1121479
  locator: Current bank association and linked IMG taxon 2524023213
  summary: The complete current response identifies the bank association as JGI IMG,
    Isolates, score 3. This identifies a present route, but does not reconstruct the
    frozen release or establish bank habitat context. Direct access to the linked
    IMG page returned HTTP 403; the historical attribution finding remains open.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: f680a5a6286f0d32c4de9c85a51b8bcb713e87e5847cfb52e533f9bb079f3b16
- evidence_id: E11
  kind: record_content
  reference: curation/external_xrefs.tsv
  locator: Verified taxon citation registry repair and append-only history
  summary: The original full-QC run reported an unresolved decision-note citation
    to NCBITaxon:36987. The inspected OLS identity was registered as Coptotermes formosanus
    without adding a record xref, hierarchy claim or endorsement of the PREGO association.
    All 3218 generated record hashes were unchanged by this repair. Its actual history
    and the original failed QC remain preserved; the subsequent clean-commit full
    QC supplies acceptance.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 37acf0e80e7b7d03f910cb15cd71fd720b5ad2fc74b607a78fdc4713dfd1fea3
- evidence_id: E12
  kind: validation
  reference: scripts/run_qc.py
  locator: Original failed QC retained
  summary: The complete original QC diagnostics were read. Its citation-registry failure
    motivated the separate repair. This failed run is not represented as passed or
    substituted for the later successful run.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: ad94b310f713d23427ed8fc3e69f0db0c7c870119364ade00c0363c465f53510
- evidence_id: E13
  kind: primary_source
  reference: https://doi.org/10.5038/1827-806X.30.1.6
  locator: Publisher abstract cache; exact committed bytes separately verified at
    references_cache/DOI_10.5038%2F1827-806x.30.1.6.md
  summary: The native source-input path guard rejects the literal percent-encoded
    cache filename. Its SHA256 is retained here and its bytes were checked against
    the accepted commit without changing the native guard or maintained cache.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 2b0d23f54431c67cbf60d690450575ff3dab2332d7bc0962cb056327b13b1f2f
- evidence_id: P1
  kind: prior_review
  reference: reviews/structured/20261214T053307Z-hill-chamber-incubation-response-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: A three-node, two-edge private graph represents a controlled hilltop chamber-treatment
    response measured by subsequent soil incubation. One major graph-gap finding remains
    open. Inherited association provenance, uninspected figure pixels and supplementary
    data, actual curation and acceptance remain explicit limits. Its source-access,
    context, measurement, replication and inference limits remain attributed to that
    observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: f1377d8ed2828b1f1280c7ef3314ec154080660987f53d6a38b2d158acb4c358
- evidence_id: P2
  kind: prior_review
  reference: reviews/structured/20261214T051436Z-marine-chimney-current-response-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: 'The marine chimney has a reviewed laboratory current-response candidate
    and an exact AQUATIC category correction. Both remain private proposals. Three
    major findings stay open: category, absent maintained graph and unresolved PREGO
    taxon context. No field mechanism, taxon-mediated pathway or scientific completion
    is inferred. Its source-access, context, measurement, replication and inference
    limits remain attributed to that observation.'
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 2f33ee22d6d7a1b0db4db41139c04258c61ef1dd0d263e2546cfb045bfa45a9e
- evidence_id: P3
  kind: prior_review
  reference: reviews/structured/20261212T083438Z-uranium-soil-repair-and-limited-candidate/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: The current owner has four open major findings concerning wrong definition
    citations, unsupported defining restrictions, a mixed-system causal chain and
    protein attribution. A private two-row definition repair and a three-node, two-edge
    soil-pot candidate project cleanly through the native corpus builder, changing
    only this owner. The candidate records complete-treatment responses with PARTIAL
    support because independent analytical replication and sterile-carrier controls
    are unclear. It is evidence-limited and earns no completed-enrichment credit;
    no maintained repair has been applied. Its source-access, context, measurement,
    replication and inference limits remain attributed to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 220866e201154149037c11e5e937f999b2c1408b1f49d113b2aec80e503a8232
- evidence_id: P4
  kind: prior_review
  reference: reviews/structured/20261214T051206Z-uranium-soil-zj3-repair-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: 'Four major findings remain open in the maintained uranium-soil record:
    unrelated definition citations, unsupported defining restrictions, a mixed-system
    causal chain and protein attribution. The reviewed replacement combines a two-row
    context repair with a three-node, two-edge graph of the soil-derived ZJ-3 culture
    experiment. Native private generation changes only this owner and preserves the
    other 3,217 complete concepts. No maintained repair or final acceptance is claimed.
    Its source-access, context, measurement, replication and inference limits remain
    attributed to that observation.'
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 9bca01b3491aa465b0b6513d783c3e6eb2543283f02c8b6b151d130e4a843769
- evidence_id: P5
  kind: prior_review
  reference: reviews/structured/20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: The current terrestrial-biome parent confuses setting with superclass.
    The private correction and a bounded C14 assay graph passed projection checks.
    Both findings remain open; the inherited taxon association and upstream volcano-definition
    scope remain unverified. Its source-access, context, measurement, replication
    and inference limits remain attributed to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 2b5f17532b0d51007959d6bfc327c96f44b96b8df423f6ef0a6fbde5fa7ca9be
- evidence_id: P6
  kind: prior_review
  reference: reviews/structured/20261214T025846Z-speleothem-culture-graph-and-parent-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: The current cave parent misstates a location as a superclass. A private
    correction and a bounded culture-precipitation graph passed native projection
    checks. Both findings remain open until actual curation and acceptance. Its source-access,
    context, measurement, replication and inference limits remain attributed to that
    observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: a5b6dd01e2164dea6c1ef7e52e50e36e1d7364bbd46b607d57c3e2783afc8a47
- evidence_id: P7
  kind: prior_review
  reference: reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: Fifty-nine new graphs and one narrowed cryoconite graph are applied across
    a 68-owner curation batch. 128 findings are newly resolved, 1 prior resolution
    is retained and 42 findings remain open, including nine newly observed endpoint-type
    mismatches. This scoped follow-up does not complete the wider habitat goal. Its
    source-access, context, measurement, replication and inference limits remain attributed
    to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 0fe2762db44b2455d69ec7bd158b46b8b86b7e3889c39fe4692d36da3fd6d2c2
- evidence_id: P8
  kind: prior_review
  reference: reviews/structured/20261214T014830Z-boreal-b-tracer-only-repair-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: A narrower four-node, three-edge candidate retains the two observed carbon-13
    pool treatment responses and removes the mis-typed mycelial-mass endpoint. One
    minor finding stays open pending native application and acceptance. Its source-access,
    context, measurement, replication and inference limits remain attributed to that
    observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 8d25e813117296081bdd6e5f356b5865e2af3d8d082780afaa8dead2c46300d9
- evidence_id: P9
  kind: prior_review
  reference: reviews/structured/20261214T040420Z-mineral-deposit-flowstone-culture-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: A restricted flowstone-isolate precipitation example is supported under
    the broader mineral-deposit owner. The validated private graph remains unapplied.
    Separate collection evidence supports the inherited strain occurrence without
    assigning it a graph role. Its source-access, context, measurement, replication
    and inference limits remain attributed to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: df12890aaac3e8e3c3b971ed955c90c22661bb9f61bdbb96c235d46e7362fdd7
- evidence_id: P10
  kind: prior_review
  reference: reviews/structured/20261214T033036Z-rift-valley-bilate-respiration-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: A bounded laboratory respiration graph is supported and privately validated.
    It remains unapplied; inherited taxon and synonym scope are not endorsed. Its
    source-access, context, measurement, replication and inference limits remain attributed
    to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: 5411195c26934866686041127606847175c9173bc26aa7a89969cc63a751c38e
- evidence_id: P11
  kind: prior_review
  reference: reviews/structured/20261214T022523Z-sea-shore-kelp-sulfate-reduction-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: The three-node proposal has inspected source support and passed private
    validation. One minor finding stays open until actual curation and acceptance;
    the review does not endorse inherited taxon assertions. Its source-access, context,
    measurement, replication and inference limits remain attributed to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: de92dc55520d918f75c0b12fe4e7d4ea6cf1eb03fa5408df4f9dd158d2889b83
- evidence_id: P12
  kind: prior_review
  reference: reviews/structured/20261214T035355Z-seep-azide-iron-response-proposal/review.yaml
  locator: Immutable source assessment and scientific limits
  summary: The primary text supports a bounded enrichment treatment-response graph.
    The validated private proposal remains unapplied; inherited taxon residency is
    not newly endorsed. Its source-access, context, measurement, replication and inference
    limits remain attributed to that observation.
  accessed_at: '2026-12-15T00:39:33Z'
  support: supports
  snapshot_sha256: c112d52fca99fb79bf56aa599ef5a035971771733aeb7823d432199503e10093
checks:
- check_id: C1
  name: Complete committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual completed gate at c7b8acbd1c338f5733c0cacd8623af065018be46; terminal
    and complete log hashes verified.
- check_id: C2
  name: full
  command: just seed-apply --force
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 2e67c9feec12d52914981a6b8dc9d04082b690e36af3038e327df67c0acf11b0.
    Later committed QC covers the accepted snapshot.
- check_id: C3
  name: strict
  command: just validate-strict data/habitats/terrestrial/sea_shore.yaml data/habitats/terrestrial/speleothem.yaml
    data/habitats/terrestrial/mud_volcano.yaml data/habitats/terrestrial/rift_valley.yaml
    data/habitats/terrestrial/seep.yaml data/habitats/terrestrial/mineral_deposit.yaml
    data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml data/habitats/terrestrial/uranium_contaminated.yaml
    data/habitats/aquatic/marine_hydrothermal_vent_chimney.yaml data/habitats/terrestrial/hill.yaml
    data/habitats/terrestrial/atoll.yaml data/habitats/terrestrial/bank.yaml data/habitats/terrestrial/cave_wall.yaml
    data/habitats/terrestrial/geyser.yaml data/habitats/terrestrial/sediment__64de18a4.yaml
    data/habitats/terrestrial/sediment_core.yaml data/habitats/terrestrial/caldera.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 4357beb824086500446e82a69eb3e5c67618f6b4eda0fb9f2f01e08b85c93ecf.
    Later committed QC covers the accepted snapshot.
- check_id: C4
  name: reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae.
    Later committed QC covers the accepted snapshot.
- check_id: C5
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
    Later committed QC covers the accepted snapshot.
- check_id: C6
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/ercole2001-abstract-followup/evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 5166477c80abfdb43f7c4a812d04d24a94b4ed292a9719039d2c50e6dce839a2.
    Later committed QC covers the accepted snapshot.
- check_id: C7
  name: map-inputs
  command: just text-map-inputs --output .temp/soil-causal-20261210/ercole2001-abstract-followup/text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 adb46718982de2eed3dc2747b5647465f6fffcb83bd93e24054f321187df52bc.
    Later committed QC covers the accepted snapshot.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000485
  - ENVO:00000327
  - ENVO:00000402
  - ENVO:00000302
  - ENVO:01000262
  - ENVO:01000255
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.d722422e31
  - ENVO:01000129
  - ENVO:00000083
  - ENVO:00000166
  - ENVO:00000141
  - ENVO:00002144
  - ENVO:00000050
  - habitatmech:GOLD.1b9242774a
  - habitatmech:GOLD.04bff31353
  - ENVO:00000096
  summary: Actual precommit check; log SHA256 89a7a5679a3f70f0b53c9b15e68246d4da854920eba47245c78b3f2a124caf5f.
    Later committed QC covers the accepted snapshot.
assessments:
- assessment_id: A1
  area: graph
  topic: 'sea shore: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000485
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: A Helgoland sandy-beach example from van Erk et al. 2020. Four incubation
    replicates per treatment used mixed surface sediment, not independently replicated
    beaches. The graph describes the complete kelp-addition treatment and measured
    process; it does not identify a taxon-specific mediator or establish a general
    field rate.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A2
  area: graph
  topic: 'speleothem: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000327
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Live flowstone isolates produced carbonate crystals in laboratory cultures;
    uninoculated and autoclaved-cell controls lacked detectable precipitation. This
    comparison does not establish natural speleothem formation rates.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A3
  area: graph
  topic: 'mud volcano: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000402
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Sample C14 from a terrestrial mud volcano had lower assayed methane oxidation
    with an air headspace than without air. This is a laboratory sample comparison,
    not a universal oxygen effect or a field emission rate.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A4
  area: graph
  topic: 'rift valley: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000302
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Soil sampled at Bilate Zuria in the Ethiopian Rift Valley supplied a diluted
    pot experiment. After cultivation, the Stylosanthes treatment had higher assayed
    respiration than the Megathyrsus treatment. This comparison does not establish
    a field response or an effect relative to unplanted soil.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A5
  area: graph
  topic: 'seep: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000262
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Material from the Lakeside Drive freshwater iron seep supplied mixed-culture
    enrichments. Azide addition reduced their assayed Fe(III) accumulation. This is
    a laboratory treatment response, not a field flux estimate.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A6
  area: graph
  topic: 'mineral deposit: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Live isolates from Stiffe's Cave flowstone produced carbonate crystals
    in laboratory culture, unlike uninoculated and autoclaved-cell controls. This
    example concerns a carbonate-deposit subtype and does not establish field deposition
    rates or a mechanism shared by all mineral deposits.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A7
  area: graph
  topic: 'boreal forest soil B horizon: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Mahmood et al. 2024 reconstructed podzol profiles using O-, E- and illuvial
    B-horizon soils from an old Scots pine forest at Jadraas, central Sweden, at the
    boreal to boreonemoral boundary. Sieved native soils were arranged in 2.1-L containers
    planted with six pine seedlings and grown for fourteen months in a phytotron.
    The high-organic-layer treatment contained 600 g O soil, 800 g E soil and 250
    g B soil; the medium treatment contained 400 g O soil, 800 g E soil and 650 g
    B soil. The low and no-organic-layer treatments also changed both O and B quantities
    while maintaining overall profile volume. In the final month, three microcosms
    per treatment were selected for 13CO2 labelling in eight-hour episodes on three
    days, followed by a one-week chase. Mycelium was sampled using two-compartment
    50-micrometre mesh bags with inner horizon soil and outer glass beads. Soil solutions
    at final harvest were obtained by centrifugation and filtered at 0.45 micrometres.
    The causal exposure is the complete reconstructed-profile treatment, which changes
    both O and B soil amounts and nutrient inventories. It does not isolate nitrogen
    availability, organic matter chemistry or field soil depth. The graph retains
    13C measured in bulk soil and filtered soil solution as distinct tracer pools.
    These measurements do not separate fungal and root-derived contributions or quantify
    a fungal growth rate. No causal edge is inferred from regressions among these
    responses. Natural magnesium and nitrogen isotope patterns and fungal amplicon
    associations do not by themselves identify a mineral-weathering enzyme or isolate
    a fungal species as the cause. Long-term carbon storage was not measured.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A8
  area: graph
  topic: 'uranium-contaminated soil: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d722422e31
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Zhong et al. (2021) isolated ZJ-3 from surface soil in a uranium-tailings
    repository and compared inoculated cultures with uninoculated medium. The culture
    treatment increased removal of soluble uranium under the reported conditions.
    This is an in vitro example from this habitat class, not an in-soil remediation
    experiment. The contrast does not isolate a specific enzyme or gene, establish
    uranium oxidation-state conversion, or demonstrate a habitat-wide community response.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A9
  area: graph
  topic: 'marine hydrothermal vent chimney: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000129
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: A laboratory enrichment from one Capelinhos active black-smoker chimney
    sample provides a bounded example for the marine chimney habitat. In polarized
    microbial electrochemical systems, inoculated cultures showed greater current
    consumption than uninoculated controls; current declined after autoclaving. This
    comparison does not establish natural vent electrical flux, a particular electron-uptake
    mechanism, carbon transfer between named organisms or gene mediation.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A10
  area: graph
  topic: 'hill: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000083
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: A semi-arid grassland hilltop example from Qiu et al. (2023). The exposure
    is the complete five-year open-top-chamber treatment, followed by a common-condition
    soil incubation. It does not isolate temperature from other chamber effects, establish
    a fungal mediator, or measure field CO2 flux in the sampling year.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A11
  area: graph
  topic: 'atoll: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Whitton et al. compared laboratory light and dark incubations of dried
    colonies from Aldabra Atoll. This example uses only the Aldabra Nostoc commune
    material in the first panel of Figure 4.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A12
  area: graph
  topic: 'bank: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Uchida et al. tested Shibetsu riverbank soils in acetylene-blocked microcosms.
    This example is restricted to topsoil from site A.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A13
  area: graph
  topic: 'cave wall: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00002144
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Lange-Enyedi et al. varied magnesium sulfate supplementation of solid media
    inoculated with strain OAR-202, isolated from an aragonite-coated cave wall. Carbonates
    recovered from the highest supplemented medium had higher measured magnesium content
    than those from the medium with no added magnesium sulfate. This is a bounded
    culture comparison, not a field mineralization rate or a monotonic dose-response
    claim.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A14
  area: graph
  topic: 'geyser: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000050
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Keller et al. incubated erupted Old Faithful water in the dark at 90 or
    70 degrees C. Cell-attributable radiolabel incorporation was detectable at an
    earlier sampled time at 90 degrees C. This graph concerns an ex situ temperature
    comparison and the timing of a measured endpoint, not greater cumulative fixation,
    an in situ rate or a proven taxon-specific pathway.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A15
  area: graph
  topic: 'Sediment: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1b9242774a
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Wang et al. tested the salt requirement of Fodinibius salinus YIM D17,
    also deposited as DSM 21935. At 37 C, the reported 10 percent NaCl nutrient-agar
    condition supports growth whereas the reported salt-free condition lies outside
    both published growth ranges. This is a qualitative culture response of one sediment-derived
    isolate. It does not establish a sediment-community response, growth rate, viability
    loss or molecular osmoadaptation pathway.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A16
  area: graph
  topic: 'terrestrial geologic sediment core: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04bff31353
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Ray et al. tested Pelosinus strain UFO1, isolated from a terrestrial subsurface
    sediment core at Oak Ridge. In anoxic freshwater medium containing Fe(III)-NTA,
    the lactate-amended cell cultures accumulated measured Fe(II), whereas the reported
    cultures without lactate did not. This is a purified-isolate assay; it does not
    establish a response of intact cores, the native community or every GOLD source
    member.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A17
  area: graph
  topic: 'caldera: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000096
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Mohammadi et al. varied oxygen in whole-cell respiration assays of strain
    4AC from Solfatara soil within the Campi Flegrei caldera. This example uses methane-grown
    continuous-culture cells without prior aeration, corresponding to Table 1 footnote
    g.
  details: The assessment concerns the exact applied content and its inspected original
    evidence. Shared studies across habitat placements are not independent experiments.
    Original assay and inference limits remain in the predecessor assessments.
- assessment_id: A18
  area: provenance
  topic: The inherited unlabeled termite association lacks verified chimney context
  outcome: concern
  target_ids:
  - ENVO:01000129
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P2
  - E11
  - E12
  summary: The PREGO taxon association remains ecologically discordant and lacks recovered
    item-level source provenance. The marine category decision and controlled-current
    graph do not establish the taxon as a characteristic chimney inhabitant or a causal
    participant.
- assessment_id: A19
  area: provenance
  topic: A third synonym correction collides with another source annotation
  outcome: concern
  target_ids:
  - ENVO:00000166
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  summary: The source-specific REEF, ISLAND exact synonym still collides with an independently
    imported PREGO related synonym. The endpoint-type correction does not establish
    a safe provenance-specific synonym edit. Keep this finding open.
- assessment_id: A20
  area: provenance
  topic: The taxon association conflicts with reported seawater isolation
  outcome: concern
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  - E10
  summary: The current documented PREGO genomic-environments API for NCBITaxon:1121479
    explicitly attributes the score-3 Bank association to JGI IMG isolate record 2524023213.
    This improves the source route beyond the earlier method-based possibilities.
    The linked IMG page returned HTTP403, so its original isolation context and equivalence
    to the historical frozen PREGO release remain unverified. The known seawater isolation
    context remains discordant with the bank habitat. The denitrification graph is
    an independent soil-culture example; this provenance finding remains open.
findings:
- finding_id: F1
  issue_key: envo-00000083-hill-chamber-response-graph-gap
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The inspected hilltop treatment response has no maintained graph
  description: 'Historical finding: The current record has no causal graph. The inspected
    primary study supports a bounded chamber-treatment to incubation-response example,
    and the private native candidate validates. The gap remains open until actual
    curation and acceptance; it is not a claim that all hill mechanisms have been
    surveyed or that field CO2 efflux was measured. Applied assessment: The reviewed
    graph hill_qiu2023_chamber_treatment_incubation_respiration is present in the
    authoritative overlay and regenerated record. A semi-arid grassland hilltop example
    from Qiu et al. (2023). The exposure is the complete five-year open-top-chamber
    treatment, followed by a common-condition soil incubation. It does not isolate
    temperature from other chamber effects, establish a fungal mediator, or measure
    field CO2 flux in the sampling year. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes.'
  target_ids:
  - ENVO:00000083
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/hill.yaml
    role: Maintained causal overlay
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T053307Z-hill-chamber-incubation-response-proposal
    finding_id: F1
  disposition_reason: 'The reviewed graph hill_qiu2023_chamber_treatment_incubation_respiration
    is present in the authoritative overlay and regenerated record. A semi-arid grassland
    hilltop example from Qiu et al. (2023). The exposure is the complete five-year
    open-top-chamber treatment, followed by a common-condition soil incubation. It
    does not isolate temperature from other chamber effects, establish a fungal mediator,
    or measure field CO2 flux in the sampling year. Source-derived assay conditions
    and inference limits remain in the native nodes and evidence notes. Exact accepted
    commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does
    not close an external issue.'
- finding_id: F2
  issue_key: envo-01000129-controlled-current-graph-gap
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The inspected chimney culture contrast has no maintained graph
  description: 'Historical finding: The complete current record and hidden/ignored-inclusive
    maintained-input inspection show no graph for this owner. The Pillot culture example
    has a reviewed three-node, two-edge private candidate, with explicit replication
    and inference limits. A graph gap remains until native application and acceptance;
    it is not a claim that all chimney mechanisms are missing from the literature.
    Applied assessment: The reviewed graph marine_chimney_pillot2021_current_consumption
    is present in the authoritative overlay and regenerated record. A laboratory enrichment
    from one Capelinhos active black-smoker chimney sample provides a bounded example
    for the marine chimney habitat. In polarized microbial electrochemical systems,
    inoculated cultures showed greater current consumption than uninoculated controls;
    current declined after autoclaving. This comparison does not establish natural
    vent electrical flux, a particular electron-uptake mechanism, carbon transfer
    between named organisms or gene mediation. Source-derived assay conditions and
    inference limits remain in the native nodes and evidence notes.'
  target_ids:
  - ENVO:01000129
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_hydrothermal_vent_chimney.yaml
    role: Maintained graph or source-context input
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051436Z-marine-chimney-current-response-proposal
    finding_id: F2
  disposition_reason: 'The reviewed graph marine_chimney_pillot2021_current_consumption
    is present in the authoritative overlay and regenerated record. A laboratory enrichment
    from one Capelinhos active black-smoker chimney sample provides a bounded example
    for the marine chimney habitat. In polarized microbial electrochemical systems,
    inoculated cultures showed greater current consumption than uninoculated controls;
    current declined after autoclaving. This comparison does not establish natural
    vent electrical flux, a particular electron-uptake mechanism, carbon transfer
    between named organisms or gene mediation. Source-derived assay conditions and
    inference limits remain in the native nodes and evidence notes. Exact accepted
    commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does
    not close an external issue.'
- finding_id: F3
  issue_key: envo-01000129-marine-chimney-category
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: The marine chimney is assigned to the terrestrial category
  description: 'Historical finding: The maintained TERRESTRIAL category conflicts
    with the exact marine identity. The proposed PREGO item decision corrects category
    while preserving exact grounding, parent and independent source provenance; it
    has not been applied. Applied assessment: The authoritative PREGO item decision
    assigns AQUATIC to the explicitly marine hydrothermal vent chimney. The regenerated
    category path changes accordingly; canonical identity, superclass, source counts
    and the separately unresolved PREGO taxon association are preserved.'
  target_ids:
  - ENVO:01000129
  field_paths:
  - habitat_category
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained graph or source-context input
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051436Z-marine-chimney-current-response-proposal
    finding_id: F1
  disposition_reason: 'The authoritative PREGO item decision assigns AQUATIC to the
    explicitly marine hydrothermal vent chimney. The regenerated category path changes
    accordingly; canonical identity, superclass, source counts and the separately
    unresolved PREGO taxon association are preserved. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F4
  issue_key: envo-01000129-prego-taxon-source-context
  category: provenance
  severity: major
  status: open
  certainty: confirmed
  title: The inherited unlabeled termite association lacks verified chimney context
  description: 'Historical finding: The raw PREGO habitat-taxon row assigns NCBITaxon:36987
    without a label. Inspected NCBI evidence identifies that taxon as Coptotermes
    formosanus. Its exact ecological or textual source context remains unresolved;
    no inspected source establishes that it is a characteristic chimney organism.
    Preserve the raw association pending provenance review instead of treating it
    as a mechanistic participant or silently substituting a microbial taxon. Applied
    assessment: The PREGO taxon association remains ecologically discordant and lacks
    recovered item-level source provenance. The marine category decision and controlled-current
    graph do not establish the taxon as a characteristic chimney inhabitant or a causal
    participant.'
  target_ids:
  - ENVO:01000129
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P2
  - E11
  - E12
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained graph or source-context input
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051436Z-marine-chimney-current-response-proposal
    finding_id: F3
- finding_id: F5
  issue_key: gold-d722422e31-mixed-system-causal-chain
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Four causal edges combine incompatible experimental scopes
  description: 'Historical finding: The graph treats aquifer-sediment culture responses,
    recombinant protein characterization, a groundwater review and consortium inoculation
    as one soil-wide selection, expression and catalytic-reduction chain. Those measured
    systems and contrasts cannot be concatenated without direct evidence for the intervening
    claims. Applied assessment: Replaced the composite uranium pathway with the independently
    supported ZJ3 isolate culture contrast from uranium-tailings surface soil. The
    endpoint is removal of soluble uranium relative to an uninoculated control; reduction,
    a particular removal mechanism and field remediation are not inferred.'
  target_ids:
  - habitatmech:GOLD.d722422e31
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P3
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Causal mechanism and protein-example owner
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md and docs/CURATION.md
  normalization_reason: Materially unsupported scope or evidence requires maintained-input
    curation; structural validity cannot establish the claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T083438Z-uranium-soil-repair-and-limited-candidate
    finding_id: F3
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051206Z-uranium-soil-zj3-repair-proposal
    finding_id: F3
  disposition_reason: 'Replaced the composite uranium pathway with the independently
    supported ZJ3 isolate culture contrast from uranium-tailings surface soil. The
    endpoint is removal of soluble uranium relative to an uninoculated control; reduction,
    a particular removal mechanism and field remediation are not inferred. Exact accepted
    commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does
    not close an external issue.'
- finding_id: F6
  issue_key: gold-d722422e31-protein-example-causal-attribution
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Protein examples do not establish the asserted soil enzyme system
  description: 'Historical finding: The group combines characterized RF4 proteins,
    G. sulfurreducens homologs and a B. subtilis 168 UreC exemplar with aggregate
    consortium activities. In particular, an organism name and bulk urease response
    do not identify the responsible strain 168 protein. Preserve characterized-protein
    scope if retained, and withdraw unsupported attribution to soil uranium catalysis.
    Applied assessment: Retired A5G8Z6, G5EBD6, Q74G83 and P77837 from the unsupported
    uranium causal chain. The ZJ3 culture-response graph does not claim protein mediation
    or substitute an unverified protein example.'
  target_ids:
  - habitatmech:GOLD.d722422e31
  field_paths:
  - causal_graphs.nodes.protein_examples
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P3
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/uranium_contaminated.yaml
    role: Causal mechanism and protein-example owner
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md and docs/CURATION.md
  normalization_reason: Materially unsupported scope or evidence requires maintained-input
    curation; structural validity cannot establish the claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T083438Z-uranium-soil-repair-and-limited-candidate
    finding_id: F4
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051206Z-uranium-soil-zj3-repair-proposal
    finding_id: F4
  disposition_reason: 'Retired A5G8Z6, G5EBD6, Q74G83 and P77837 from the unsupported
    uranium causal chain. The ZJ3 culture-response graph does not claim protein mediation
    or substitute an unverified protein example. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F7
  issue_key: gold-d722422e31-unestablished-definition-restrictions
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: The definition adds unsupported origin and chemical-form requirements
  description: 'Historical finding: The core source denotes uranium-contaminated soil
    but does not require both uranyl ions and the enumerated industrial origins. The
    unrelated active citations do not establish those universal defining restrictions.
    The finding concerns unsupported scope, not a denial that uranium contamination
    can arise from mining or contain uranyl. Applied assessment: The authoritative
    definition now requires elevated uranium concentration without imposing one industrial
    source, radionuclide composition or oxidation state. The minted habitat identity
    and contaminated-soil parent remain.'
  target_ids:
  - habitatmech:GOLD.d722422e31
  field_paths:
  - definition
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P3
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact uranium-soil decision or definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact uranium-soil decision or definition row
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md and docs/CURATION.md
  normalization_reason: Materially unsupported scope or evidence requires maintained-input
    curation; structural validity cannot establish the claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T083438Z-uranium-soil-repair-and-limited-candidate
    finding_id: F2
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051206Z-uranium-soil-zj3-repair-proposal
    finding_id: F2
  disposition_reason: 'The authoritative definition now requires elevated uranium
    concentration without imposing one industrial source, radionuclide composition
    or oxidation state. The minted habitat identity and contaminated-soil parent remain.
    Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition
    does not close an external issue.'
- finding_id: F8
  issue_key: gold-d722422e31-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Both active definition notes cite unrelated publications
  description: 'Historical finding: The maintained decision and definition rows pair
    PMID 25852656 with DOI 10.3389/fmicb.2015.00258 as uranium-soil evidence. They
    resolve to two unrelated papers. Replace the active notes with inspected support
    while preserving committed historical events. Applied assessment: Withdrawn active
    habitat support from PMID:25852656 and DOI:10.3389/fmicb.2015.00258, which identify
    unrelated publications. Wu et al. (2025), PMID:39857289, supports the qualified
    soil context only; ZJ3 culture evidence is evaluated separately.'
  target_ids:
  - habitatmech:GOLD.d722422e31
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P3
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact uranium-soil decision or definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact uranium-soil decision or definition row
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md and docs/CURATION.md
  normalization_reason: Materially unsupported scope or evidence requires maintained-input
    curation; structural validity cannot establish the claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T083438Z-uranium-soil-repair-and-limited-candidate
    finding_id: F1
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T051206Z-uranium-soil-zj3-repair-proposal
    finding_id: F1
  disposition_reason: 'Withdrawn active habitat support from PMID:25852656 and DOI:10.3389/fmicb.2015.00258,
    which identify unrelated publications. Wu et al. (2025), PMID:39857289, supports
    the qualified soil context only; ZJ3 culture evidence is evaluated separately.
    Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition
    does not close an external issue.'
- finding_id: F9
  issue_key: mud-volcano-terrestrial-biome-context-parent
  category: grounding
  title: Terrestrial-biome setting is represented as a mud-volcano superclass
  severity: major
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000402
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.fef26d8345 terrestrial-biome context contribution
  description: 'Historical finding: The exact GOLD.fef26d8345 source path supplies
    ENVO:00000446 as a parent. That node describes environmental setting, not a broader
    type of geological feature. The guarded private exclusion remains unapplied. Applied
    assessment: The exact GOLD terrestrial-biome context contribution is excluded
    while the independent volcano superclass and original source path remain. A geological
    feature is not thereby typed as its surrounding biome.'
  normalization_reason: A confirmed hierarchy error with an isolated source-contribution
    correction; the independent ontology parent is preserved.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal
    finding_id: F1
  disposition_reason: 'The exact GOLD terrestrial-biome context contribution is excluded
    while the independent volcano superclass and original source path remain. A geological
    feature is not thereby typed as its surrounding biome. Exact accepted commit:
    c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close
    an external issue.'
- finding_id: F10
  issue_key: speleothem-cave-context-parent
  category: grounding
  title: Cave location is represented as a speleothem superclass
  severity: major
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000327
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent contribution
  description: 'Historical finding: The generated record inherits habitatmech:GOLD.46abb9a153
    from the exact GOLD Speleothems path. That cave is the location where the secondary
    mineral deposit forms. It is not a strictly broader kind of speleothem. The private
    exclusion has not been applied. Applied assessment: The exact GOLD cave-context
    parent contribution is excluded while the mineral-deposit superclass and original
    source path remain. The material deposit is not typed as a cave environment.'
  normalization_reason: A confirmed hierarchy error affecting the meaning of the parent
    relation; the exact correction is isolated and preserves the independent ontology
    superclass.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T025846Z-speleothem-culture-graph-and-parent-proposal
    finding_id: F1
  disposition_reason: 'The exact GOLD cave-context parent contribution is excluded
    while the mineral-deposit superclass and original source path remain. The material
    deposit is not typed as a cave environment. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F11
  issue_key: atoll-reef-island-synonym-provenance-collision
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: A third synonym correction collides with another source annotation
  description: 'Historical finding: Historical finding: The ENVO REEF, ISLAND entry
    should be RELATED, but PREGO already has that text/type. The existing correction
    guard and one-source map cannot preserve both with a simple row. Retain both annotations
    until a supported provenance-preserving correction is available. Applied assessment:
    This batch does not resolve this finding. The exact prior target and source/identity
    or evidence-access limits remain applicable: The ENVO REEF, ISLAND entry should
    be RELATED, but PREGO already has that text/type. The existing correction guard
    and one-source map cannot preserve both with a simple row. Retain both annotations
    until a supported provenance-preserving correction is available. Applied assessment:
    The source-specific REEF, ISLAND exact synonym still collides with an independently
    imported PREGO related synonym. The endpoint-type correction does not establish
    a safe provenance-specific synonym edit. Keep this finding open.'
  target_ids:
  - ENVO:00000166
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional graph concerns preserve
    canonical identity. F3 remains open; do not bypass the source-provenance guard
    or silently discard either source.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F79
- finding_id: F12
  issue_key: bank-prego-seawater-association
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: The taxon association conflicts with reported seawater isolation
  description: 'Historical finding: Historical finding: Trace the exact PREGO source
    edge and underlying isolation record, then design a provenance-preserving correction
    if warranted. The geographic-wording explanation is an inference, not a verified
    extraction trace. Applied assessment: This batch does not resolve this finding.
    The exact prior target and source/identity or evidence-access limits remain applicable:
    Trace the exact PREGO source edge and underlying isolation record, then design
    a provenance-preserving correction if warranted. The geographic-wording explanation
    is an inference, not a verified extraction trace. Applied assessment: The current
    documented PREGO genomic-environments API for NCBITaxon:1121479 explicitly attributes
    the score-3 Bank association to JGI IMG isolate record 2524023213. This improves
    the source route beyond the earlier method-based possibilities. The linked IMG
    page returned HTTP403, so its original isolation context and equivalence to the
    historical frozen PREGO release remain unverified. The known seawater isolation
    context remains discordant with the bank habitat. The denitrification graph is
    an independent soil-culture example; this provenance finding remains open.'
  target_ids:
  - ENVO:00000141
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation, optional graph and source-association
    concerns do not change canonical identity. The graph does not assign the disputed
    taxon as a mediator. F3 remains open after the proposed application.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F82
- finding_id: F13
  issue_key: boreal-b-horizon-mycelial-mass-state-type
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Reported mycelial biomass does not denote a cellular steady state
  description: 'Historical finding: The maintained mycelial-mass endpoint remains
    typed as cellular STATE. Renewed supplement access did not establish a faithful
    replacement quantity. A narrower, privately validated candidate retires boreal_b_reported_mycelium
    and boreal_b_profile_increases_reported_mycelium while preserving the independently
    supported soil and solution carbon-13 treatment responses. The original reported
    biomass contrast is not rejected; it is omitted from this native graph because
    its representation remains unresolved. Application and acceptance have not occurred.
    Applied assessment: Retired the unsupported mycelial-mass STATE representation
    and its response edge, while retaining the two bounded bulk-soil and filtered-solution
    13C tracer responses. This does not deny the study''s reported biomass contrast
    or assign a root/fungal mediator or long-term carbon-storage effect.'
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  field_paths:
  - causal_graphs.nodes.boreal_b_reported_mycelium.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Authoritative graph overlay
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T014830Z-boreal-b-tracer-only-repair-proposal
    finding_id: F1
  disposition_reason: 'Retired the unsupported mycelial-mass STATE representation
    and its response edge, while retaining the two bounded bulk-soil and filtered-solution
    13C tracer responses. This does not deny the study''s reported biomass contrast
    or assign a root/fungal mediator or long-term carbon-storage effect. Exact accepted
    commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does
    not close an external issue.'
- finding_id: F14
  issue_key: envo-00000050-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'geyser: assay endpoint does not fit cellular-component QUALITY'
  description: 'Historical finding: The response edge denotes earlier sampled detection
    of the incorporation process. Preserve timing, filtering, abiotic correction and
    the explicit absence of a calibrated mass fixation rate. Proposed replacement:
    BIOLOGICAL_PROCESS with label ''Cell-attributable incorporation of bicarbonate-derived
    radiolabel''. No maintained correction has been applied. Applied assessment: The
    native endpoint geyser_keller2023_endpoint is now typed BIOLOGICAL_PROCESS and
    labeled Cell-attributable incorporation of bicarbonate-derived radiolabel. Its
    description preserves the measured assay quantity and limits. Stable node and
    edge identifiers and the original experimental comparison remain; this correction
    does not expand the underlying causal claim.'
  target_ids:
  - ENVO:00000050
  field_paths:
  - causal_graphs.nodes.geyser_keller2023_endpoint.node_type
  - causal_graphs.nodes.geyser_keller2023_endpoint.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/geyser.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F168
  disposition_reason: 'The native endpoint geyser_keller2023_endpoint is now typed
    BIOLOGICAL_PROCESS and labeled Cell-attributable incorporation of bicarbonate-derived
    radiolabel. Its description preserves the measured assay quantity and limits.
    Stable node and edge identifiers and the original experimental comparison remain;
    this correction does not expand the underlying causal claim. Exact accepted commit:
    c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close
    an external issue.'
- finding_id: F15
  issue_key: envo-00000096-whole-cell-respiration-endpoint-type
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Whole-cell respiration endpoint is typed as a cellular-component quality
  description: 'Historical finding: The endpoint describes dry-mass-normalized whole-cell
    hydrogen-supported oxygen consumption. The local QUALITY definition denotes a
    measurable attribute of a cellular component, while BIOLOGICAL_PROCESS represents
    the assayed respiration process. A process label and process type would retain
    direction and assay notes without representing a measured rate as a molecular/cellular
    steady property. This finding does not reject the original contrast or infer an
    enzyme mediator. The correction is proposed only; no maintained input changed
    during the committed quality run. Applied assessment: The native endpoint caldera_mohammadi2019_endpoint
    is now typed BIOLOGICAL_PROCESS and labeled Hydrogen-supported respiration of
    cultured whole cells. Its description preserves the measured assay quantity and
    limits. Stable node and edge identifiers and the original experimental comparison
    remain; this correction does not expand the underlying causal claim.'
  target_ids:
  - ENVO:00000096
  field_paths:
  - causal_graphs.nodes.caldera_mohammadi2019_endpoint.node_type
  - causal_graphs.nodes.caldera_mohammadi2019_endpoint.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/caldera.yaml
    role: Maintained whole-cell respiration graph
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: A bounded representation mismatch. The measured direction,
    culture conditions and cited contrast remain supported.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F163
  disposition_reason: 'The native endpoint caldera_mohammadi2019_endpoint is now typed
    BIOLOGICAL_PROCESS and labeled Hydrogen-supported respiration of cultured whole
    cells. Its description preserves the measured assay quantity and limits. Stable
    node and edge identifiers and the original experimental comparison remain; this
    correction does not expand the underlying causal claim. Exact accepted commit:
    c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does not close
    an external issue.'
- finding_id: F16
  issue_key: envo-00000141-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'bank: assay endpoint does not fit cellular-component QUALITY'
  description: 'Historical finding: The endpoint measures a soil-process potential
    using N2O accumulation; it is not a cellular-component attribute. Preserve the
    acetylene-blocked assay, site A and the measured response direction. Proposed
    replacement: BIOLOGICAL_PROCESS with label ''Denitrification in acetylene-blocked
    soil microcosms''. No maintained correction has been applied. Applied assessment:
    The native endpoint bank_uchida2018_endpoint is now typed BIOLOGICAL_PROCESS and
    labeled Denitrification in acetylene-blocked soil microcosms. Its description
    preserves the measured assay quantity and limits. Stable node and edge identifiers
    and the original experimental comparison remain; this correction does not expand
    the underlying causal claim.'
  target_ids:
  - ENVO:00000141
  field_paths:
  - causal_graphs.nodes.bank_uchida2018_endpoint.node_type
  - causal_graphs.nodes.bank_uchida2018_endpoint.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F165
  disposition_reason: 'The native endpoint bank_uchida2018_endpoint is now typed BIOLOGICAL_PROCESS
    and labeled Denitrification in acetylene-blocked soil microcosms. Its description
    preserves the measured assay quantity and limits. Stable node and edge identifiers
    and the original experimental comparison remain; this correction does not expand
    the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F17
  issue_key: envo-00000166-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'atoll: assay endpoint does not fit cellular-component QUALITY'
  description: 'Historical finding: The endpoint is an assayed conversion of acetylene
    to ethylene. Retain the chlorophyll-normalized cumulative readout and avoid replacing
    it with nitrogen fixation. Proposed replacement: BIOLOGICAL_PROCESS with label
    ''Acetylene reduction by rehydrated colonies''. No maintained correction has been
    applied. Applied assessment: The native endpoint atoll_whitton1979_endpoint is
    now typed BIOLOGICAL_PROCESS and labeled Acetylene reduction by rehydrated colonies.
    Its description preserves the measured assay quantity and limits. Stable node
    and edge identifiers and the original experimental comparison remain; this correction
    does not expand the underlying causal claim.'
  target_ids:
  - ENVO:00000166
  field_paths:
  - causal_graphs.nodes.atoll_whitton1979_endpoint.node_type
  - causal_graphs.nodes.atoll_whitton1979_endpoint.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/atoll.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F164
  disposition_reason: 'The native endpoint atoll_whitton1979_endpoint is now typed
    BIOLOGICAL_PROCESS and labeled Acetylene reduction by rehydrated colonies. Its
    description preserves the measured assay quantity and limits. Stable node and
    edge identifiers and the original experimental comparison remain; this correction
    does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F18
  issue_key: envo-00002144-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'cave wall: assay endpoint does not fit cellular-component QUALITY'
  description: 'Historical finding: The response edge already says increased magnesium
    content of its object. Represent the carbonate product as the chemical material;
    retain measured composition and replication limits in the description. This does
    not identify a pure carbonate phase or claim a precipitation-rate response. Proposed
    replacement: CHEMICAL with label ''Recovered culture carbonates''. No maintained
    correction has been applied. Applied assessment: The native endpoint cave_wall_lange2024_endpoint
    is now typed CHEMICAL and labeled Recovered culture carbonates. Its description
    preserves the measured assay quantity and limits. Stable node and edge identifiers
    and the original experimental comparison remain; this correction does not expand
    the underlying causal claim.'
  target_ids:
  - ENVO:00002144
  field_paths:
  - causal_graphs.nodes.cave_wall_lange2024_endpoint.node_type
  - causal_graphs.nodes.cave_wall_lange2024_endpoint.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cave_wall.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F167
  disposition_reason: 'The native endpoint cave_wall_lange2024_endpoint is now typed
    CHEMICAL and labeled Recovered culture carbonates. Its description preserves the
    measured assay quantity and limits. Stable node and edge identifiers and the original
    experimental comparison remain; this correction does not expand the underlying
    causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F19
  issue_key: habitatmech-gold-04bff31353-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'terrestrial geologic sediment core: assay endpoint does not fit cellular-component
    QUALITY'
  description: 'Historical finding: The response edge already denotes increased measured
    accumulation of its object. Represent the measured Fe(II) pool as a chemical entity,
    preserving the ferrozine assay and avoiding a new complex-specific grounding.
    Proposed replacement: CHEMICAL with label ''Measured aqueous Fe(II) in the isolate
    culture''. No maintained correction has been applied. Applied assessment: The
    native endpoint geologic_sediment_core_ray2018_feii is now typed CHEMICAL and
    labeled Measured aqueous Fe(II) in the isolate culture. Its description preserves
    the measured assay quantity and limits. Stable node and edge identifiers and the
    original experimental comparison remain; this correction does not expand the underlying
    causal claim.'
  target_ids:
  - habitatmech:GOLD.04bff31353
  field_paths:
  - causal_graphs.nodes.geologic_sediment_core_ray2018_feii.node_type
  - causal_graphs.nodes.geologic_sediment_core_ray2018_feii.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment_core.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F170
  disposition_reason: 'The native endpoint geologic_sediment_core_ray2018_feii is
    now typed CHEMICAL and labeled Measured aqueous Fe(II) in the isolate culture.
    Its description preserves the measured assay quantity and limits. Stable node
    and edge identifiers and the original experimental comparison remain; this correction
    does not expand the underlying causal claim. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F20
  issue_key: habitatmech-gold-1b9242774a-quality-endpoint-representation
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: 'Sediment: assay endpoint does not fit cellular-component QUALITY'
  description: 'Historical finding: The current label already names qualitative growth,
    a biological process. Change only the type; retain medium dependence and unresolved
    growth-range boundaries. Proposed replacement: BIOLOGICAL_PROCESS with label ''Reported
    growth of Fodinibius salinus YIM D17 on nutrient agar''. No maintained correction
    has been applied. Applied assessment: The native endpoint salt_mine_sediment_wang2012_growth
    is now typed BIOLOGICAL_PROCESS and labeled Reported growth of Fodinibius salinus
    YIM D17 on nutrient agar. Its description preserves the measured assay quantity
    and limits. Stable node and edge identifiers and the original experimental comparison
    remain; this correction does not expand the underlying causal claim.'
  target_ids:
  - habitatmech:GOLD.1b9242774a
  field_paths:
  - causal_graphs.nodes.salt_mine_sediment_wang2012_growth.node_type
  - causal_graphs.nodes.salt_mine_sediment_wang2012_growth.label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sediment__64de18a4.yaml
    role: Maintained assay graph overlay
  rule_id: CausalNodeTypeEnum
  native_severity: minor
  normalization_reason: Bounded representation mismatch; this finding does not reject
    the measured assay contrast or infer a new causal mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T102127Z-sixty-eight-habitats-applied-followup
    finding_id: F169
  disposition_reason: 'The native endpoint salt_mine_sediment_wang2012_growth is now
    typed BIOLOGICAL_PROCESS and labeled Reported growth of Fodinibius salinus YIM
    D17 on nutrient agar. Its description preserves the measured assay quantity and
    limits. Stable node and edge identifiers and the original experimental comparison
    remain; this correction does not expand the underlying causal claim. Exact accepted
    commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition does
    not close an external issue.'
- finding_id: F21
  issue_key: mineral-deposit-supported-flowstone-culture-graph-not-applied
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported flowstone-culture graph remains unapplied
  target_ids:
  - ENVO:01000255
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_deposit.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained record lacks the bounded graph
    represented by the inspected private candidate. Actual graph event, session history,
    forced canary, regeneration and applied acceptance remain outstanding. Applied
    assessment: The reviewed graph mineral_deposit_ercole2001_flowstone_isolate_precipitation
    is present in the authoritative overlay and regenerated record. Live isolates
    from Stiffe''s Cave flowstone produced carbonate crystals in laboratory culture,
    unlike uninoculated and autoclaved-cell controls. This example concerns a carbonate-deposit
    subtype and does not establish field deposition rates or a mechanism shared by
    all mineral deposits. Source-derived assay conditions and inference limits remain
    in the native nodes and evidence notes.'
  normalization_reason: Supported optional experimental enrichment within the requested
    goal; graph absence does not invalidate the habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T040420Z-mineral-deposit-flowstone-culture-proposal
    finding_id: F1
  disposition_reason: 'The reviewed graph mineral_deposit_ercole2001_flowstone_isolate_precipitation
    is present in the authoritative overlay and regenerated record. Live isolates
    from Stiffe''s Cave flowstone produced carbonate crystals in laboratory culture,
    unlike uninoculated and autoclaved-cell controls. This example concerns a carbonate-deposit
    subtype and does not establish field deposition rates or a mechanism shared by
    all mineral deposits. Source-derived assay conditions and inference limits remain
    in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F22
  issue_key: mud-volcano-supported-c14-graph-not-applied
  category: completeness
  title: Supported C14 assay graph remains unapplied
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000402
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud_volcano.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained record lacks the scoped experimental
    graph represented by the private candidate. Actual event/history, canary, regeneration
    and applied acceptance remain pending. No general natural mechanism is claimed.
    Applied assessment: The reviewed graph mud_volcano_slobodkin2024_c14_air_headspace
    is present in the authoritative overlay and regenerated record. Sample C14 from
    a terrestrial mud volcano had lower assayed methane oxidation with an air headspace
    than without air. This is a laboratory sample comparison, not a universal oxygen
    effect or a field emission rate. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes.'
  normalization_reason: A supported enrichment within the graph goal; the missing
    optional example does not invalidate habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal
    finding_id: F2
  disposition_reason: 'The reviewed graph mud_volcano_slobodkin2024_c14_air_headspace
    is present in the authoritative overlay and regenerated record. Sample C14 from
    a terrestrial mud volcano had lower assayed methane oxidation with an air headspace
    than without air. This is a laboratory sample comparison, not a universal oxygen
    effect or a field emission rate. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F23
  issue_key: rift-valley-supported-bilate-respiration-graph-not-applied
  category: completeness
  title: Supported Bilate-soil graph remains unapplied
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000302
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rift_valley.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained record lacks the scoped graph represented
    by the validated private candidate. Actual event/history, canary, generation and
    applied acceptance remain outstanding. Applied assessment: The reviewed graph
    rift_valley_wickander2026_bilate_forage_respiration is present in the authoritative
    overlay and regenerated record. Soil sampled at Bilate Zuria in the Ethiopian
    Rift Valley supplied a diluted pot experiment. After cultivation, the Stylosanthes
    treatment had higher assayed respiration than the Megathyrsus treatment. This
    comparison does not establish a field response or an effect relative to unplanted
    soil. Source-derived assay conditions and inference limits remain in the native
    nodes and evidence notes.'
  normalization_reason: A supported optional enrichment within the requested goal;
    the gap does not invalidate habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T033036Z-rift-valley-bilate-respiration-proposal
    finding_id: F1
  disposition_reason: 'The reviewed graph rift_valley_wickander2026_bilate_forage_respiration
    is present in the authoritative overlay and regenerated record. Soil sampled at
    Bilate Zuria in the Ethiopian Rift Valley supplied a diluted pot experiment. After
    cultivation, the Stylosanthes treatment had higher assayed respiration than the
    Megathyrsus treatment. This comparison does not establish a field response or
    an effect relative to unplanted soil. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F24
  issue_key: sea-shore-supported-kelp-graph-not-applied
  category: completeness
  title: Supported sea-shore graph remains unapplied
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000485
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_shore.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained sea-shore record lacks the experimentally
    supported graph represented by the exact private candidate. The proposal has not
    undergone actual event/history, canary, generation or applied acceptance. No current
    scientific gap is declared resolved. Applied assessment: The reviewed graph sea_shore_kelp_amendment_sulfate_reduction
    is present in the authoritative overlay and regenerated record. A Helgoland sandy-beach
    example from van Erk et al. 2020. Four incubation replicates per treatment used
    mixed surface sediment, not independently replicated beaches. The graph describes
    the complete kelp-addition treatment and measured process; it does not identify
    a taxon-specific mediator or establish a general field rate. Source-derived assay
    conditions and inference limits remain in the native nodes and evidence notes.'
  normalization_reason: A bounded enrichment within the requested graph goal; the
    missing optional graph does not invalidate habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T022523Z-sea-shore-kelp-sulfate-reduction-proposal
    finding_id: F1
  disposition_reason: 'The reviewed graph sea_shore_kelp_amendment_sulfate_reduction
    is present in the authoritative overlay and regenerated record. A Helgoland sandy-beach
    example from van Erk et al. 2020. Four incubation replicates per treatment used
    mixed surface sediment, not independently replicated beaches. The graph describes
    the complete kelp-addition treatment and measured process; it does not identify
    a taxon-specific mediator or establish a general field rate. Source-derived assay
    conditions and inference limits remain in the native nodes and evidence notes.
    Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local disposition
    does not close an external issue.'
- finding_id: F25
  issue_key: seep-supported-azide-iron-response-graph-not-applied
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported enrichment-response graph remains unapplied
  target_ids:
  - ENVO:01000262
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P12
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/seep.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained record lacks the scoped graph represented
    by the private proposal. Actual event/history, forced canary, generation and applied
    acceptance remain outstanding. Applied assessment: The reviewed graph seep_fleming2018_azide_iron_accumulation
    is present in the authoritative overlay and regenerated record. Material from
    the Lakeside Drive freshwater iron seep supplied mixed-culture enrichments. Azide
    addition reduced their assayed Fe(III) accumulation. This is a laboratory treatment
    response, not a field flux estimate. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes.'
  normalization_reason: A supported optional enrichment within the requested goal;
    the absence does not invalidate habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T035355Z-seep-azide-iron-response-proposal
    finding_id: F1
  disposition_reason: 'The reviewed graph seep_fleming2018_azide_iron_accumulation
    is present in the authoritative overlay and regenerated record. Material from
    the Lakeside Drive freshwater iron seep supplied mixed-culture enrichments. Azide
    addition reduced their assayed Fe(III) accumulation. This is a laboratory treatment
    response, not a field flux estimate. Source-derived assay conditions and inference
    limits remain in the native nodes and evidence notes. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46.
    This local disposition does not close an external issue.'
- finding_id: F26
  issue_key: speleothem-supported-culture-graph-not-applied
  category: completeness
  title: Supported culture-precipitation graph remains unapplied
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00000327
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E7
  - P6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/speleothem.yaml
    role: Maintained causal overlay
  description: 'Historical finding: The maintained record lacks the bounded culture
    graph represented by the inspected private candidate. Actual event/history, canary,
    regeneration and applied acceptance are pending. This proposal does not establish
    a general natural speleothem mechanism. Applied assessment: The reviewed graph
    speleothem_ercole2001_live_isolate_precipitation is present in the authoritative
    overlay and regenerated record. Live flowstone isolates produced carbonate crystals
    in laboratory cultures; uninoculated and autoclaved-cell controls lacked detectable
    precipitation. This comparison does not establish natural speleothem formation
    rates. Source-derived assay conditions and inference limits remain in the native
    nodes and evidence notes. The response quotation was separately improved to the
    verified publisher abstract wording; the original Results quotation was verified,
    and no abstract-cache exception was added.'
  normalization_reason: A supported enrichment within the graph goal; absence of this
    optional experimental example does not invalidate habitat identity.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261214T025846Z-speleothem-culture-graph-and-parent-proposal
    finding_id: F2
  disposition_reason: 'The reviewed graph speleothem_ercole2001_live_isolate_precipitation
    is present in the authoritative overlay and regenerated record. Live flowstone
    isolates produced carbonate crystals in laboratory cultures; uninoculated and
    autoclaved-cell controls lacked detectable precipitation. This comparison does
    not establish natural speleothem formation rates. Source-derived assay conditions
    and inference limits remain in the native nodes and evidence notes. The response
    quotation was separately improved to the verified publisher abstract wording;
    the original Results quotation was verified, and no abstract-cache exception was
    added. Exact accepted commit: c7b8acbd1c338f5733c0cacd8623af065018be46. This local
    disposition does not close an external issue.'
actions:
- action_id: ACT1
  description: 'Address the retained finding: The inherited unlabeled termite association
    lacks verified chimney context'
  finding_ids:
  - F4
  target_ids:
  - ENVO:01000129
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained graph or source-context input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained graph or source-context input
  acceptance_checks:
  - Inspect primary evidence for the unresolved identity or source-context claim,
    preserving its exact predecessor targets.
  - Use maintained native input paths and preserve independent source counts and provenance.
  - Regenerate, inspect and validate any separately justified correction.
- action_id: ACT2
  description: 'Address the retained finding: A third synonym correction collides
    with another source annotation'
  finding_ids:
  - F11
  target_ids:
  - ENVO:00000166
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  acceptance_checks:
  - Inspect primary evidence for the unresolved identity or source-context claim,
    preserving its exact predecessor targets.
  - Use maintained native input paths and preserve independent source counts and provenance.
  - Regenerate, inspect and validate any separately justified correction.
- action_id: ACT3
  description: 'Address the retained finding: The taxon association conflicts with
    reported seawater isolation'
  finding_ids:
  - F12
  target_ids:
  - ENVO:00000141
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
  acceptance_checks:
  - Inspect primary evidence for the unresolved identity or source-context claim,
    preserving its exact predecessor targets.
  - Use maintained native input paths and preserve independent source counts and provenance.
  - Regenerate, inspect and validate any separately justified correction.
limitations:
- Same-agent partial follow-up; no independent peer review or exhaustive mechanism
  coverage.
- Original full-text, figure, replication, habitat identity and assay restrictions
  remain in immutable predecessor assessments.
- Component and isolate experiments do not establish universal habitat behavior, field
  rates or unmeasured molecular mediation.
- Atoll synonym provenance, bank source context and the chimney PREGO taxon association
  remain unresolved. A graph gap does not prove literature absence.
- The strict evidence gate retains its existing exceptions and does not validate every
  unquoted interpretation.
- No source upload occurs in this follow-up. Local-only choices remain in force and
  pending registrations are not reported shared.
- The unchanged renderer omits 49 full node descriptions and one quotation; these
  remain in native YAML. No independent visual-layout inspection is asserted.
- Two decision-table lines have required final empty TSV fields; field values have
  no trailing whitespace.
- No external issue closure, branch push, merge or wider-goal completion is asserted.
links:
- reviews/structured/20261214T053307Z-hill-chamber-incubation-response-proposal/review.yaml
- reviews/structured/20261214T051436Z-marine-chimney-current-response-proposal/review.yaml
- reviews/structured/20261212T083438Z-uranium-soil-repair-and-limited-candidate/review.yaml
- reviews/structured/20261214T051206Z-uranium-soil-zj3-repair-proposal/review.yaml
- reviews/structured/20261214T031521Z-mud-volcano-c14-graph-and-parent-proposal/review.yaml
- reviews/structured/20261214T025846Z-speleothem-culture-graph-and-parent-proposal/review.yaml
- reviews/structured/20261214T102127Z-sixty-eight-habitats-applied-followup/review.yaml
- reviews/structured/20261214T014830Z-boreal-b-tracer-only-repair-proposal/review.yaml
- reviews/structured/20261214T040420Z-mineral-deposit-flowstone-culture-proposal/review.yaml
- reviews/structured/20261214T033036Z-rift-valley-bilate-respiration-proposal/review.yaml
- reviews/structured/20261214T022523Z-sea-shore-kelp-sulfate-reduction-proposal/review.yaml
- reviews/structured/20261214T035355Z-seep-azide-iron-response-proposal/review.yaml
```
