# Eighteen soil-route owners: applied graphs and metadata repairs

- Review: 20261212T183231Z-eighteen-owners-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T13:42:15Z
- Finished UTC: 2026-12-12T18:32:31Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Sixteen bounded graphs and related identity, parent and citation repairs are applied across eighteen owners. Twenty-two proposal findings are now locally resolved, two agricultural-waste resolutions remain supported, and six findings remain open. Avian remains and lakeshore upland soil still lack selected causal experiments. This does not complete the wider goal.

## Scope And Provenance

Applied continuity of eighteen saved scientific proposal assessments and their maintained outputs.

Selection: Frozen eighteen-owner committed batch plus the exact cryoconite source row retained for predecessor-target continuity; nineteen review targets represent eighteen current generated owners.
Coverage: partial; 19 reviewed / 19 in the declared population.
Source: git_commit at Git base 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000167 | data/habitats/aquatic/bar.yaml | generated | bar |
| ENVO:00000195 | data/habitats/aquatic/sinkhole.yaml | generated | sinkhole |
| ENVO:00000303 | data/habitats/terrestrial/sea_coast.yaml | generated | sea coast |
| ENVO:00000328 | data/habitats/terrestrial/vadose_zone.yaml | generated | vadose zone |
| ENVO:01000001 | data/habitats/other/mud.yaml | generated | mud |
| ENVO:01000016 | data/habitats/terrestrial/silt.yaml | generated | silt |
| ENVO:01000371 | data/habitats/engineered/agricultural_waste_material.yaml | generated | agricultural waste material |
| ENVO:01001529 | data/habitats/terrestrial/glacier_snout.yaml | generated | glacier snout |
| ENVO:03000038 | data/habitats/terrestrial/cryoconite_deposit.yaml | generated | cryoconite deposit |
| ENVO:03600041 | data/habitats/aquatic/marine_lake.yaml | generated | marine lake |
| habitatmech:GOLD.0bf8cdd127 | data/habitats/terrestrial/salt_marsh.yaml | generated | wetland-upland transition salt marsh soil |
| habitatmech:GOLD.151ba43519 | data/habitats/terrestrial/deep_subsurface.yaml | generated | deep terrestrial subsurface environment |
| habitatmech:GOLD.16ef0500e1 | data/habitats/terrestrial/upland_zone.yaml | generated | lakeshore upland zone soil |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |
| habitatmech:GOLD.2b005cd432 | data/habitats/terrestrial/watershed_soil.yaml | generated | watershed soil |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |
| habitatmech:GOLD.ab6354f42c | data/habitats/host_associated/skeletonized_remains__25008b61.yaml | generated | skeletonized avian remains |
| habitatmech:GOLD.acc3f2cd61 | data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml | generated | mine drainage-associated environmental material |
| habitatmech:GOLD.69fe6ee47b | curation/decisions.tsv # identifier=habitatmech:GOLD.69fe6ee47b | snapshot_row | GOLD Soil &gt; Glacier &gt; Cryoconite source concept, now grounded to cryoconite deposit |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full committed quality gate | passed | True | ENVO:00000167, ENVO:00000195, ENVO:00000303, ENVO:00000328, ENVO:01000001, ENVO:01000016, ENVO:01000371, ENVO:01001529, ENVO:03000038, ENVO:03600041, habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.151ba43519, habitatmech:GOLD.16ef0500e1, habitatmech:GOLD.1d9982b7bf, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.a73e965336, habitatmech:GOLD.ab6354f42c, habitatmech:GOLD.acc3f2cd61, habitatmech:GOLD.69fe6ee47b | Actual terminal result and log hash verified at the unchanged clean commit 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7. |
| Applied records and full reproduction | passed | True | ENVO:00000167, ENVO:00000195, ENVO:00000303, ENVO:00000328, ENVO:01000001, ENVO:01000016, ENVO:01000371, ENVO:01001529, ENVO:03000038, ENVO:03600041, habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.151ba43519, habitatmech:GOLD.16ef0500e1, habitatmech:GOLD.1d9982b7bf, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.a73e965336, habitatmech:GOLD.ab6354f42c, habitatmech:GOLD.acc3f2cd61, habitatmech:GOLD.69fe6ee47b | Applied records lane passed history, strict validation, reproduction and curation-floor checks. |
| Strict evidence validation | passed | True | ENVO:00000167, ENVO:00000195, ENVO:00000303, ENVO:00000328, ENVO:01000001, ENVO:01000016, ENVO:01000371, ENVO:01001529, ENVO:03000038, ENVO:03600041, habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.151ba43519, habitatmech:GOLD.16ef0500e1, habitatmech:GOLD.1d9982b7bf, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.a73e965336, habitatmech:GOLD.ab6354f42c, habitatmech:GOLD.acc3f2cd61, habitatmech:GOLD.69fe6ee47b | Actual applied lane passed with the unchanged declared exceptions. |
| Ontology-label correspondence | passed | True | ENVO:00000167, ENVO:00000195, ENVO:00000303, ENVO:00000328, ENVO:01000001, ENVO:01000016, ENVO:01000371, ENVO:01001529, ENVO:03000038, ENVO:03600041, habitatmech:GOLD.0bf8cdd127, habitatmech:GOLD.151ba43519, habitatmech:GOLD.16ef0500e1, habitatmech:GOLD.1d9982b7bf, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.a73e965336, habitatmech:GOLD.ab6354f42c, habitatmech:GOLD.acc3f2cd61, habitatmech:GOLD.69fe6ee47b | Actual configured ontology gate passed; uncaptured adapters and declared exceptions remain explicit. |

## Scientific And Domain Assessments

### bar: applied scope

graph: supported. Targets: ENVO:00000167.

A field injection in a lateral gravel bar in Drift Creek, Oregon, increases the nitrogen-15 enrichment of dissolved nitrogen gas in connected hyporheic wells. The response is measured during a sodium-acetate and bromide co-injection while labelled nitrate tracing continues. It supports enhanced nitrate-derived nitrogen-gas production in this experiment without assigning an independent effect to each treatment component or a universal bar process.

### sinkhole: applied scope

graph: supported. Targets: ENVO:00000195.

A three-hour light-versus-dark tracer experiment on red pinnacle mat samples from Little Salt Spring, Florida, provides a biological example within a submerged sinkhole. The response concerns the sampled mat assemblage, not all sinkholes, a specific microbial taxon, or ancient atmospheric oxygenation. Triplicate incubations do not establish replication across independent sinkholes.

### sea coast: applied scope

graph: supported. Targets: ENVO:00000303.

A laboratory experiment with sandy beach seepage-face sediment from Sanggou Bay, China, measures increased dissolved oxygen consumption after glucose addition under oxygen-saturated inflow conditions. The sampled sediment provides an example within a sea coast. The result is a measured reactor response, without assigning a unique microbial pathway or extrapolating the response to every coastal habitat.

### vadose zone: applied scope

graph: supported. Targets: ENVO:00000328.

A Hanford sediment experiment compares methanol addition with no added substrate. The selected response is qualitative dye reduction in duplicate tubes at 4 percent volumetric water content after 19 days. It does not establish a contaminant-removal rate or an exclusively biological mechanism.

### mud: applied scope

graph: supported. Targets: ENVO:01000001.

A laboratory example using fluid mud from the Aiqigou (AQG) and Dushanzi (DSZ) mud volcanoes in the Junggar Basin. The selected contrast is sodium sulfate addition versus no added electron acceptor after anoxic preincubation. The measured response is carbon-13-labelled carbon dioxide accumulation with labelled methane supplied. Mud material retains its identity; the mud-volcano landform is the collection setting. The graph does not establish a particular microbial partner, enzyme or gene as the mediator, or a universal response across mud habitats.

### silt: applied scope

graph: supported. Targets: ENVO:01000016.

A laboratory experiment with silt collected from a foundation pit in Bozhou, China, compares a bacterial culture preparation with blank medium during cementation treatment. At the selected 0.1 percent lead loading, treated specimens have greater reported unconfined compressive strength. This is a bounded whole-preparation comparison with incomplete replication reporting, not a resolved biochemical pathway or a universal silt response.

### agricultural waste material: applied scope

graph: supported. Targets: ENVO:01000371.

A laboratory example using pooled fresh dairy-cattle feces as an agricultural waste material. Commercial quebracho condensed-tannin extract was added at the reported 4% volume/volume dose and compared with no added tannin during a 14-day incubation at 39 degrees Celsius. The response is cumulative methane emission from the manure chambers. Three chambers per treatment represent replication within one pooled manure batch, not independent cattle or farms. The experiment does not identify a purified tannin molecule, microbial taxon or protein as the mediator, or establish a response for all agricultural wastes.

### glacier snout: applied scope

graph: supported. Targets: ENVO:01001529.

Glacier ice collected at the terminus of John Evans Glacier in May 1997 was stored frozen and used in the 1998-1999 laboratory experiments. Replacing part of its meltwater with dilute R2A medium increased the fraction of added acetate radiolabel recovered as carbon dioxide after a shared freezing and thawing incubation. This example concerns the prepared ice-derived sample, with no claim of field respiration rates or a response shared by all glacier snouts.

### cryoconite deposit: applied scope

graph: supported. Targets: ENVO:03000038.

A six-month laboratory experiment with four Arctic cryoconite-derived cyanobacterial isolates. The treatment response concerns granule formation in cultures supplied with fine mineral particles compared with water-only cultures. It does not measure glacier melting, nitrogen transformations, or the separate causal contribution of EPS or any particular gene.

### marine lake: applied scope

graph: supported. Targets: ENVO:03600041.

A surface-water bottle experiment in Ongeim'l Tketau, Palau, measures the response to a combined nutrient amendment. Oxygen consumption increases in dark bottles, while net oxygen production decreases in light bottles. These are separate measured community endpoints. The result does not identify a microbial mediator or describe every marine lake.

### wetland-upland transition salt marsh soil: applied scope

graph: supported. Targets: habitatmech:GOLD.0bf8cdd127.

Wilson and Megonigal measured nitrogen-15 nitrate conversion in anaerobic soil incubations. This graph selects September 2022 Goodwin Islands transition-zone cores between maritime upland forest and a saline tidal marsh. The original site description and the reserve authority support this salt-marsh/upland boundary example. The same three cores are represented in the broader wetland-upland transition-soil graph; these are not independent evidence or additional replicates. Duplicate analytical subsamples per core are not six habitat replicates. Product labeling supports nitrogen transfer under the assay conditions; observational differences among zones do not isolate salinity, flooding, sulfide or organic-matter effects.

### deep terrestrial subsurface environment: applied scope

graph: supported. Targets: habitatmech:GOLD.151ba43519.

A laboratory comparison uses fracture fluid sampled at 967 m depth in the Outokumpu continental crystalline bedrock. The day-68 endpoint is measured 16S rRNA gene-copy concentration, not live-cell abundance, gene expression or a sulfate-reduction rate. The complete salt amendment is compared under a shared hydrogen/carbon-dioxide headspace. The sampled fluid is a component of the deep terrestrial subsurface environmental system; the experiment does not characterize every deep aquifer or reproduce native pressure and substrate conditions.

### lakeshore upland zone soil: applied scope

graph: unknown. Targets: habitatmech:GOLD.16ef0500e1.

The citation or definition repair is applied, but no selected causal experiment supports a graph for this owner. Its causal-evidence finding remains open.

### soil-bedrock interface: applied scope

graph: supported. Targets: habitatmech:GOLD.1d9982b7bf.

An experiment with an isolate from soil contacting basaltic bedrock. The reported inoculated preparation increases initial dissolved-silicon release relative to the abiotic preparation. This is a laboratory assay, not an in situ interface-weathering rate or a community-wide response.

### watershed soil: applied scope

graph: supported. Targets: habitatmech:GOLD.2b005cd432.

This graph uses the corrected catchment-soil meaning of the GOLD Watershed source concept. The identity evidence is the East River study Gs0149986, but the experimental example is a different catchment, Shatto Ditch in Indiana; no experiment on the GOLD study samples is claimed. The retained Watershed and Drainage basin source identifiers have overlapping habitat meanings pending native equivalence reconciliation. The studied source is constructed floodplain soil within the Shatto Ditch catchment, a specific example of the broader watershed soil material. Original Methods describe an agriculturally influenced drainage stream with more than 80% of its catchment in tile-drained row crops. This graph does not measure catchment-wide nitrogen removal or treat the whole drainage-basin landform as soil. Roley et al. tested surface soil from constructed lateral floodplains along Shatto Ditch, an agricultural headwater stream in Indiana. This graph selects the laboratory Dry versus stream-water addition comparison at base flow in Experiment 2. It does not represent the observational before/during/after flood sequence as a randomized field intervention. Added unfiltered stream water changes several factors together, including moisture and nutrient supply; neither nitrate nor anoxia is isolated as the causal mediator. The endpoint is acetylene-block denitrification under the reported redox-optimized assay, not a directly measured field nitrogen-removal flux or natural nitrous-oxide emission. This is the same experiment represented in the existing drainage-basin-soil, riverside, riparian-zone and floodplain-soil graphs, not independent experimental replication.

### salt mine soil: applied scope

graph: supported. Targets: habitatmech:GOLD.a73e965336.

A culture-collection isolate originally obtained from salt-mine tunnel-wall soil is compared under two laboratory cultivation regimes. For DSM 26770, replacing the recommended marine-broth regime with LB containing 2 percent NaCl lowers the reported maximum optical density. This graph concerns a soil-derived isolate in broth, not an experiment on intact salt-mine soil or a response shared by its microbial community.

### skeletonized avian remains: applied scope

graph: unknown. Targets: habitatmech:GOLD.ab6354f42c.

The citation or definition repair is applied, but no selected causal experiment supports a graph for this owner. Its causal-evidence finding remains open.

### mine drainage-associated environmental material: applied scope

graph: supported. Targets: habitatmech:GOLD.acc3f2cd61.

Sediment and water from Filon Centro and Guadiana pit lakes provide a laboratory example of mine drainage-associated material. Comparisons use the FC18, FC0 and GU0 samples, each with one amended and one unamended column. The two Filon Centro samples are depths of the same lake. The observed response has no within-source treatment replication and does not establish a universal remediation effect or a specific microbial mediator.

### Cryoconite source-concept continuity across generated-owner migration

provenance: supported. Targets: habitatmech:GOLD.69fe6ee47b.

The exact GOLD source row and retained retirement evidence establish continuity to the current ENVO material. Definition-reference, habitat-scope and experimental-graph findings are assessed for the original source identity as well as the generated owner. No deleted file is claimed current and no additional habitat or source count is created.

### Avian remains: applied citation repair

evidence: supported. Targets: habitatmech:GOLD.ab6354f42c.

Both active notes now explicitly reject the unrelated neurodevelopment PMID as support and preserve the inspected avian-bone contextual sources with their observational limits. The citation repair is supported; the separate microbial causal-evidence gap remains open and its graph assessment remains unknown.

### Lakeshore upland soil: applied citation and definition repair

scope: supported. Targets: habitatmech:GOLD.16ef0500e1.

Both active notes withdraw the unrelated publications, and the current definition retains lakeshore-upland soil without an unsupported drainage class or immediate-waterline restriction. The inspected context is not assigned to the original GOLD specimens. These metadata repairs are supported; the separate owner-specific causal-evidence gap remains open.

## Findings

### F1: Solid waste is not broader than the entire merged ENVO class

major / resolved / confirmed; issue key: envo-01000371-solid-waste-parent.

Historical proposal finding: The prior unsupported solid-waste contribution is absent. The exact source-path guard is present and the generated record retains only the independent waste-material genus.

Disposition: Confirm the previously resolved exact GOLD parent exclusion remains effective; the current owner retains its independent waste-material genus. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F2: PREGO replacement mapping is omitted from the attestation

major / resolved / confirmed; issue key: prego-ae82b5486e-lost-mapping-predicate.

Historical proposal finding: The current PREGO attestation retains obsolete source ENVO:00002265 and explicitly carries skos:broadMatch to the generated replacement owner.

Disposition: Confirm the previously resolved PREGO skos:broadMatch attestation remains intact with the new graph. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F3: Broad ontology synonyms are promoted to exact equivalence

major / open / confirmed; issue key: envo-01000371-ontology-synonym-scope.

Historical proposal finding: The generated ENVO alias agricultural waste still has EXACT_SYNONYM scope, and its vendored source remains untyped. The prior official-ENVO inspection records BROAD scope. That finding is not resolved by this graph proposal. Current remaining work: Typed ontology-synonym extraction and the exact shared finding remain unrepaired; a graph does not change alias scope.

### F4: GOLD context does not justify a strict habitat superclass

major / resolved / confirmed; issue key: envo-00000195-gold-context-parent.

Historical proposal finding: The maintained sinkhole still inherits ENVO:00002011 fresh water from its exact GOLD source path. A private guarded exclusion removes only that material context and preserves the independent depressed-landform and surface-landform genera. No maintained repair or resolved disposition is claimed.

Disposition: The reviewed exact GOLD path exclusion removes fresh water as a strict superclass while preserving depressed-landform and surface-landform parents. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F5: Typed non-exact ENVO synonyms are promoted to exact identity

major / open / confirmed; issue key: envo-00000195-synonym-scope.

Historical proposal finding: The maintained record still emits basin, cenote and sink as exact aliases from an untyped ontology synonym field. The predecessor’s official observation gives broader or related scope. The proposed graph/parent changes preserve this unresolved shared extraction issue; no new live synonym-scope verification or repair is claimed. Current remaining work: The parent correction does not repair the retained basin, cenote and sink exact aliases; preserve the earlier typed-scope finding.

### F6: A bounded mat tracer experiment is not represented

minor / resolved / confirmed; issue key: sinkhole-light-tracer-graph-gap.

Historical proposal finding: Under the active causal-curation goal, represent the selected light-versus-dark incorporation response as an experiment within a submerged sinkhole. Keep numerical inconsistency, triplicate-assay scope and unresolved taxon/mediator identity explicit. The maintained owner has no causal graph.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A three-hour light-versus-dark tracer experiment on red pinnacle mat samples from Little Salt Spring, Florida, provides a biological example within a submerged sinkhole. The response concerns the sampled mat assemblage, not all sinkholes, a specific microbial taxon, or ancient atmospheric oxygenation. Triplicate incubations do not establish replication across independent sinkholes. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F7: Three active definition citations identify unrelated papers

major / resolved / confirmed; issue key: gold-151ba43519-unrelated-definition-citations.

Historical proposal finding: The decision and definition notes cite PMID 30250253, PMID 26860613 and DOI 10.1038/nmicrobiol.2015.2 as support for the deep continental habitat. Exact bibliographic checks identify periosteal stem cells, bioreactor foam fractionation and a Clostridium toxin structure. Correct those active evidence claims while preserving identity and immutable historical observations. A private correction is demonstrated but unapplied.

Disposition: The active decision and definition notes now use inspected continental-subsurface context and withdraw the three unrelated publications; native identity and frozen source units remain intact. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F8: A supported bounded fracture-fluid experiment is unrepresented

minor / resolved / confirmed; issue key: gold-151ba43519-fracture-fluid-marker-graph-gap.

Historical proposal finding: The maintained owner has no causal graph. The selected controlled microcosm comparison supports an experimental context edge and a qualitative DNA-marker response, with explicit limits on numerical consistency, replication, viability and mediation.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A laboratory comparison uses fracture fluid sampled at 967 m depth in the Outokumpu continental crystalline bedrock. The day-68 endpoint is measured 16S rRNA gene-copy concentration, not live-cell abundance, gene expression or a sulfate-reduction rate. The complete salt amendment is compared under a shared hydrogen/carbon-dioxide headspace. The sampled fluid is a component of the deep terrestrial subsurface environmental system; the experiment does not characterize every deep aquifer or reproduce native pressure and substrate conditions. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F9: A supported marine-lake bottle experiment is unrepresented

minor / resolved / confirmed; issue key: envo-03600041-nutrient-oxygen-graph-gap.

Historical proposal finding: The current owner has no causal graph. A bounded nutrient-addition comparison supports context and two oxygen-response edges without changing habitat identity or inferring microbial mediation.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A surface-water bottle experiment in Ongeim'l Tketau, Palau, measures the response to a combined nutrient amendment. Oxygen consumption increases in dark bottles, while net oxygen production decreases in light bottles. These are separate measured community endpoints. The result does not identify a microbial mediator or describe every marine lake. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F10: Related or broader/narrower ontology names are promoted to exact

major / open / confirmed; issue key: envo-00000167-ontology-synonym-scope.

Historical proposal finding: The earlier review established that related and broader ontology names were flattened to exact synonyms. The same current strings remain, including bank, barrier island and seafloor feature. This proposal leaves the finding open and does not repeat the earlier external ontology audit or resolve issue1249. Current remaining work: The bar graph leaves its related/broader ontology aliases unchanged; shared extraction repair remains required.

### F11: A bounded gravel-bar field tracer response is unrepresented

minor / resolved / confirmed; issue key: envo-00000167-field-tracer-graph-gap.

Historical proposal finding: The inspected intervention supports a narrowly scoped tracer-response graph, with explicit limits on treatment isolation and replication.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A field injection in a lateral gravel bar in Drift Creek, Oregon, increases the nitrogen-15 enrichment of dissolved nitrogen gas in connected hyporheic wells. The response is measured during a sodium-acetate and bromide co-injection while labelled nitrate tracing continues. It supports enhanced nitrate-derived nitrogen-gas production in this experiment without assigning an independent effect to each treatment component or a universal bar process. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F12: A measured coastal sediment treatment response is unrepresented

minor / resolved / confirmed; issue key: envo-00000303-coastal-sediment-graph-gap.

Historical proposal finding: The inspected experiment supports a bounded qualitative oxygen-consumption response, currently absent from this owner.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A laboratory experiment with sandy beach seepage-face sediment from Sanggou Bay, China, measures increased dissolved oxygen consumption after glucose addition under oxygen-saturated inflow conditions. The sampled sediment provides an example within a sea coast. The result is a measured reactor response, without assigning a unique microbial pathway or extrapolating the response to every coastal habitat. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F13: A bounded silt treatment response is unrepresented

minor / resolved / confirmed; issue key: envo-01000016-silt-treatment-graph-gap.

Historical proposal finding: The inspected controlled preparation comparison supplies a qualitative strength response, currently absent from this owner. Its reporting limits must remain attached to the proposed graph.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A laboratory experiment with silt collected from a foundation pit in Bozhou, China, compares a bacterial culture preparation with blank medium during cementation treatment. At the selected 0.1 percent lead loading, treated specimens have greater reported unconfined compressive strength. This is a bounded whole-preparation comparison with incomplete replication reporting, not a resolved biochemical pathway or a universal silt response. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F14: A bounded sediment-incubation response is unrepresented

minor / resolved / confirmed; issue key: envo-00000328-vadose-sediment-indicator-graph-gap.

Historical proposal finding: The inspected original experiment supports a qualitative treatment response currently absent from this owner. The proposed graph must retain the measured indicator endpoint and its experimental scope.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A Hanford sediment experiment compares methanol addition with no added substrate. The selected response is qualitative dye reduction in duplicate tubes at 4 percent volumetric water content after 19 days. It does not establish a contaminant-removal rate or an exclusively biological mechanism. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F15: Glacier ice incorrectly inherits a soil-material parent

major / resolved / confirmed; issue key: envo-01001529-glacial-soil-context-parent.

Historical proposal finding: The canonical glacier-snout ice mass is not a subtype of the native glacial-soil concept. Exclude only the GOLD terminus-path contribution and retain the independent land-ice parent.

Disposition: The exact GOLD terminus-path exclusion removes glacial soil from the ice-mass owner and retains its independent land-ice parent. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F16: A scoped terminus-ice treatment response is unrepresented

minor / resolved / confirmed; issue key: envo-01001529-ice-incubation-graph-gap.

Historical proposal finding: The inspected experiment supports a laboratory treatment-response graph for the sampled ice. Preserve the complete intervention, radiolabel endpoint and limits; application is pending.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. Glacier ice collected at the terminus of John Evans Glacier in May 1997 was stored frozen and used in the 1998-1999 laboratory experiments. Replacing part of its meltwater with dilute R2A medium increased the fraction of added acetate radiolabel recovered as carbon dioxide after a shared freezing and thawing incubation. This example concerns the prepared ice-derived sample, with no claim of field respiration rates or a response shared by all glacier snouts. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F17: A supported salt-marsh/upland tracer experiment is unrepresented

minor / resolved / confirmed; issue key: gold-0bf8cdd127-transition-soil-tracer-graph-gap.

Historical proposal finding: The exact Goodwin Islands transition-zone soil supports the bounded graph. This private proposal is not yet maintained or credited as completed curation.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. Wilson and Megonigal measured nitrogen-15 nitrate conversion in anaerobic soil incubations. This graph selects September 2022 Goodwin Islands transition-zone cores between maritime upland forest and a saline tidal marsh. The original site description and the reserve authority support this salt-marsh/upland boundary example. The same three cores are represented in the broader wetland-upland transition-soil graph; these are not independent evidence or additional replicates. Duplicate analytical subsamples per core are not six habitat replicates. Product labeling supports nitrogen transfer under the assay conditions; observational differences among zones do not isolate salinity, flooding, sulfide or organic-matter effects. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F18: A supported soil-derived-isolate experiment remains unrepresented

minor / resolved / confirmed; issue key: salt-mine-soil-causal-evidence-unresolved.

Historical proposal finding: The 2026 study and exact collection provenance now support a bounded laboratory medium-response graph. Native application remains pending, so the predecessor enrichment finding remains open. This does not resolve the absence of a demonstrated whole-soil mechanism.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A culture-collection isolate originally obtained from salt-mine tunnel-wall soil is compared under two laboratory cultivation regimes. For DSM 26770, replacing the recommended marine-broth regime with LB containing 2 percent NaCl lowers the reported maximum optical density. This graph concerns a soil-derived isolate in broth, not an experiment on intact salt-mine soil or a response shared by its microbial community. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F19: Both active evidence notes cite an unrelated mouse neurodevelopment study

major / resolved / confirmed; issue key: gold-ab6354f42c-unrelated-definition-pmid.

Historical proposal finding: PMID 26659141 resolves to a draxin study, not vertebrate bone-necrobiome evidence. The active decision and definition notes therefore provide materially incorrect publication support for the curated habitat interpretation.

Disposition: Both active citation notes replace the unrelated neurodevelopment PMID with bounded avian-bone context and explicitly preserve the causal-evidence gap. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F20: The inspected avian-bone evidence does not support a selected microbial causal edge

minor / open / confirmed; issue key: gold-ab6354f42c-bounded-microbial-causal-evidence-gap.

Historical proposal finding: The thesis provides environmental exposure and histomorphological observations interpreted as microbial bioerosion, but its selected specimens and mixed exposures do not establish an isolated microbial treatment-response contrast. The Davis paper was inspected only at abstract level. No graph is selected from this bounded evidence set. Current remaining work: Avian contextual references repair citation provenance, but no selected microbial intervention supports a graph.

### F21: The exact study does not support the drainage-divide restriction

major / resolved / confirmed; issue key: gold-2b005cd432-unsupported-divide-restriction.

Historical proposal finding: The retained definition and notes promote the older local ENVO annotation into a divide-only habitat identity. The inspected exact study describes a catchment-scale survey, and the current sample metadata do not identify a divide sampling position. This confirms an evidentiary overreach; it does not establish that every individual sample is off a divide. The reviewed private proposal replaces that restriction with a catchment-soil definition, but the finding remains open until the correction is applied and checked.

Disposition: Three authoritative rows restore catchment-soil scope using the exact East River study context, without replacing frozen observations or treating MIxS local context as identity. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F22: Causal graph selection awaits supported owner scope

minor / resolved / confirmed; issue key: gold-2b005cd432-owner-scope-and-causal-evidence-gap.

Historical proposal finding: The current owner still lacks a graph. The private proposal now supplies a bounded experimental graph after correcting the habitat scope; application, actual history and complete applied gates remain pending.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. This graph uses the corrected catchment-soil meaning of the GOLD Watershed source concept. The identity evidence is the East River study Gs0149986, but the experimental example is a different catchment, Shatto Ditch in Indiana; no experiment on the GOLD study samples is claimed. The retained Watershed and Drainage basin source identifiers have overlapping habitat meanings pending native equivalence reconciliation. The studied source is constructed floodplain soil within the Shatto Ditch catchment, a specific example of the broader watershed soil material. Original Methods describe an agriculturally influenced drainage stream with more than 80% of its catchment in tile-drained row crops. This graph does not measure catchment-wide nitrogen removal or treat the whole drainage-basin landform as soil. Roley et al. tested surface soil from constructed lateral floodplains along Shatto Ditch, an agricultural headwater stream in Indiana. This graph selects the laboratory Dry versus stream-water addition comparison at base flow in Experiment 2. It does not represent the observational before/during/after flood sequence as a randomized field intervention. Added unfiltered stream water changes several factors together, including moisture and nutrient supply; neither nitrate nor anoxia is isolated as the causal mediator. The endpoint is acetylene-block denitrification under the reported redox-optimized assay, not a directly measured field nitrogen-removal flux or natural nitrous-oxide emission. This is the same experiment represented in the existing drainage-basin-soil, riverside, riparian-zone and floodplain-soil graphs, not independent experimental replication. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F23: The supported catchment meaning overlaps another retained source owner

minor / open / confirmed; issue key: gold-2b005cd432-catchment-soil-native-equivalence-gap.

Historical proposal finding: The supported watershed-soil meaning overlaps habitatmech:GOLD.f3498a50c0 drainage-basin soil. The proposal explicitly preserves both source identifiers for provenance and does not claim they denote distinct habitat types. Native equivalence reconciliation remains unresolved; no fabricated narrower definition or unreviewed merge is used. Current remaining work: The catchment-soil meaning still overlaps drainage-basin soil. Preserve both source identifiers until an evidence-backed native equivalence decision is reviewed.

### F24: Supported interface-derived isolate assay remains unrepresented

minor / resolved / confirmed; issue key: gold-1d9982b7bf-isolate-assay-unrepresented.

Historical proposal finding: The inspected original supports a bounded B_32 inoculum-preparation response, but the current owner has no maintained causal graph. The private proposal is not completion of the curation action.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. An experiment with an isolate from soil contacting basaltic bedrock. The reported inoculated preparation increases initial dissolved-silicon release relative to the abiotic preparation. This is a laboratory assay, not an in situ interface-weathering rate or a community-wide response. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F25: Cryoconite-soil definition notes carry a medical PMID and mismatched methods DOI

major / resolved / confirmed; issue key: cryoconite-soil-definition-reference-mismatch.

Historical proposal finding: The active citation notes pair an unrelated pregnancy insulin trial with a different phylogenetic-methods article. The private proposal withdraws this support while preserving the original definition row under a native retirement. This correction remains unapplied. The historical GOLD.69fe6ee47b source concept now resolves to the current ENVO:03000038 material owner; the previous generated record is retired.

Disposition: The exact mapping retires the unsupported native definition and source-label exclusion through input_retirements; the former mismatched references remain historical provenance rather than active support. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F26: The maintained forefield-soil narrowing conflicts with positive source-material metadata

major / resolved / confirmed; issue key: cryoconite-soil-transition-zone-scope-gap.

Historical proposal finding: Current exact-path GOLD samples identify cryoconite-hole sediment and supraglacial material, rather than requiring forefield transfer into nascent soils. Ground this source concept to ENVO:03000038 through the reviewed native lifecycle, retaining frozen counts and provenance. The private proposal leaves neighboring source concepts separate. The historical GOLD.69fe6ee47b source concept now resolves to the current ENVO:03000038 material owner; the previous generated record is retired.

Disposition: Positive source-material metadata supports exact ENVO:03000038 grounding. The unsupported forefield-soil restriction and GOLD soil parent are removed; the source attestation is retained and neighboring owners remain separate. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F27: A supported mineral-addition assay remains unrepresented

minor / resolved / confirmed; issue key: cryoconite-deposit-mineral-assay-unrepresented.

Historical proposal finding: The corrected material owner can carry the inspected cryoconite-derived incubation response. The private candidate is not a maintained graph or completion credit. The historical GOLD.69fe6ee47b source concept now resolves to the current ENVO:03000038 material owner; the previous generated record is retired.

Disposition: The selected graph is now maintained with its original experimental and endpoint limits. A six-month laboratory experiment with four Arctic cryoconite-derived cyanobacterial isolates. The treatment response concerns granule formation in cultures supplied with fine mineral particles compared with water-only cultures. It does not measure glacier melting, nitrogen transformations, or the separate causal contribution of EPS or any particular gene. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F28: Both active definition notes cite unrelated publications

major / resolved / confirmed; issue key: gold-16ef0500e1-unrelated-definition-citations.

Historical proposal finding: The maintained notes cite a surgical case report and a clinical fungal-resistance study as support for lakeshore upland soil. Neither publication supplies that evidence, and the PMID and DOI do not form a matched citation.

Disposition: Both active notes withdraw the unrelated surgical and fungal-resistance citations and use the inspected lakeshore-upland context with explicit source-membership limits. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

### F29: A source-matched experimental graph remains unsupported by the inspected evidence

minor / open / confirmed; issue key: gold-16ef0500e1-bounded-causal-evidence-gap.

Historical proposal finding: No graph is selected from the inspected leads because full experimental methods, exact habitat match or a controlled treatment contrast remain unestablished. This concerns the present evidence set, not absence of all suitable studies. Current remaining work: The narrowed definition removes unsupported restrictions; inspected context evidence does not establish a selected causal experiment.

### F30: The definition adds unestablished drainage and immediate-waterline restrictions

major / resolved / confirmed; issue key: gold-16ef0500e1-unestablished-drainage-waterline-definition.

Historical proposal finding: The exact GOLD path supplies lakeshore upland soil but no drainage class or fixed proximity to the waterline. The unrelated active references cannot support the extra requirements. The inspected contextual study does not establish those restrictions for the source-wide owner. This finding concerns unsupported universality, not proof that all relevant soils are poorly drained or distant from water.

Disposition: The maintained definition now states lakeshore upland soil without asserting a universal drainage class or immediate waterline proximity. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application. No external issue closure or exhaustive mechanism coverage is claimed.

## Recommended Actions And Acceptance Checks

### A1

Typed ontology-synonym extraction and the exact shared finding remain unrepaired; a graph does not change alias scope.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

### A2

The parent correction does not repair the retained basin, cenote and sink exact aliases; preserve the earlier typed-scope finding.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

### A3

The bar graph leaves its related/broader ontology aliases unchanged; shared extraction repair remains required.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

### A4

Avian contextual references repair citation provenance, but no selected microbial intervention supports a graph.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

### A5

The catchment-soil meaning still overlaps drainage-basin soil. Preserve both source identifiers until an evidence-backed native equivalence decision is reviewed.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

### A6

The narrowed definition removes unsupported restrictions; inspected context evidence does not establish a selected causal experiment.

- Resolve the exact remaining finding using authoritative inputs and source-matched evidence.
- Preserve source units, generated-file boundaries and review lineage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | src/habitatmech/seed.py; Native full-corpus generation | supports | Eighteen affected owners and 3200 byte-identical unrelated records form the 3218-record corpus. Cryoconite material now resolves to ENVO:03000038; its former generated GOLD record is retired, while the source concept is retained. |
| E2 | data/habitats/; Complete applied records and semantic changes | supports | All eighteen complete records and the entire semantic delta were read. Sixteen graphs contain fifty nodes and thirty-four edges. Assay endpoints, contextual edges, preparation effects, replication limits and source inconsistencies remain explicit. Citation, definition and parent corrections preserve frozen observations and units. |
| E3 | curation/causal_graphs/; Renewed current graph and edge-evidence reading | supports | Read every current graph title, description, labelled directed edge and full edge-evidence note after commit. Context predicates remain contextual; assay endpoints, whole preparations, co-interventions, biological/technical replication and field-transfer limits are explicit. Source inconsistencies remain disclosed; no invented mediator, gene/protein identity, or whole-habitat universal effect is introduced. Earlier complete records and original-source inspections are reused with their exact provenance, not represented as new independent experiments. |
| E4 | scripts/run_qc.py; Actual complete committed QC at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7 | supports | The authoritative command exited zero at the same starting and ending commit with a clean tree. This supports generation and contract fidelity, not independent scientific validation. |
| E5 | scripts/run_shared_evidence_validator.py; Strict evidence validation | supports | The applied check passed with 1945 items, 911 validated quotations and 844 unquoted items; the 28 missing-cache, one unsupported-source and 161 snippet exceptions are unchanged. Unquoted evidence still requires scientific assessment. |
| E6 | conf/id_label_targets.yaml; Configured ontology-label correspondence | supports | The applied check passed with 1277 canonical pairs, one accepted synonym, five exceptions and 2265 identifiers without configured adapters. Labels passing does not establish habitat equivalence. |
| E7 | pages/; Post-corpus-commit rendered site and redirect reading | supports | All eighteen pages retain their reviewed definitions and selected curator events. Graph and evidence propagation was checked. All 852 redirects resolve to current live labels; the retired cryoconite and watershed URLs preserve continuity. Map copies match the inspected bundle. |
| E8 | curation/decisions.tsv; Final input formatting and append-only history | supports | The final TSV normalization quotes two empty cells on four already reviewed decision rows without changing parsed values or any generated record bytes. Its append-only history and the original curation histories were read. |
| E_source_continuity | curation/decisions.tsv; Exact identifier=habitatmech:GOLD.69fe6ee47b row; input_retirements.tsv:22-23; RETIRED.tsv:179,358 | supports | The source concept retains its identifier and now grounds exactly to ENVO:03000038. Its former generated path is retired, not represented as a current file. All three successor findings retain both the previous source target and the current material target. The review therefore has eighteen generated owners plus one source-row continuity target. |
| E_metadata_repairs | curation/decisions.tsv; curation/term_requests.tsv; Decision rows 242 and 993; definition rows 391 and 612; complete avian and lakeshore-upland generated records | supports | Renewed reading confirms that the avian notes explicitly withdraw PMID 26659141 as support and retain bounded Gardner thesis and Davis abstract context. The lakeshore-upland notes withdraw PMID 29599963 and DOI:10.3389/fmicb.2018.00516, cite the inspected Patel site context, and the maintained definition no longer requires a drainage class or immediate waterline proximity. Neither record gains a causal graph from those metadata repairs. |
| E9 | reviews/structured/20261212T004852Z-agricultural-waste-manure-extract-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private two-edge graph represents the observed methane-emission decrease after commercial quebracho-extract addition to pooled dairy manure. The complete material identity and source metadata remain unchanged. Two earlier target findings are resolved in current output, while the shared ontology synonym-scope finding remains open. Graph application is pending. |
| E10 | reviews/structured/20261212T010311Z-mine-drainage-material-glycerol-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private two-edge graph preserves the limited sediment-pH response to glycerol addition in acidic mine-water columns. The broad material identity and all source metadata remain unchanged. The source lacks within-sample treatment replication and does not establish a unique microbial mediator. Application and its repository gates remain pending. |
| E11 | reviews/structured/20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private two-edge graph captures a qualitative light response of labeled-carbon incorporation in a sinkhole mat assay. A separately justified guarded exclusion removes the false fresh-water superclass in the same private projection. The original exact-synonym inflation remains unresolved. Nothing is applied or counted as completed enrichment. |
| E12 | reviews/structured/20261212T014454Z-deep-subsurface-citations-and-marker-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | Three active definition citations are unrelated to the deep continental habitat. A private two-row correction retains identity and source units; a two-edge graph represents only the measured day-68 DNA-marker response to combined acetate/sulfate amendment in deep fracture-fluid microcosms. Maintained application, actual history and its repository gates remain pending. |
| E13 | reviews/structured/20261212T015153Z-marine-lake-nutrient-oxygen-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private three-edge graph captures a selected combined nutrient-addition experiment and two oxygen endpoints in OTM surface-water bottles. It preserves the marine-lake identity, earlier parent correction, omitted source counts and native SEEDED status. No taxon-specific or universal lake mechanism is inferred. Application and its repository gates remain pending. |
| E14 | reviews/structured/20261212T021311Z-bar-hyporheic-tracer-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private two-edge graph captures an observed response to a field co-injection in one gravel bar. It preserves the landform identity and independent PREGO associations, and limits the endpoint to nitrogen-gas isotope enrichment. The earlier synonym finding remains open. Application and repository-wide gates remain pending. |
| E15 | reviews/structured/20261212T022453Z-sea-coast-sediment-oxygen-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private two-edge graph captures the glucose-associated increase in oxygen consumption in coastal sediment reactors. The coastal-region identity, source metadata and prior native status remain unchanged. The graph preserves experimental limits and avoids assigning a unique denitrification or taxon-mediated pathway. Application is pending. |
| E16 | reviews/structured/20261212T023504Z-silt-culture-preparation-strength-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private graph captures the reported qualitative strength response to a whole bacterial culture preparation versus blank medium in treated silt. Experimental reporting limits remain explicit. The graph does not isolate living-cell action, carbonate mediation or a protein pathway. Native identity and source counts remain unchanged; application is pending. |
| E17 | reviews/structured/20261212T025635Z-vadose-zone-methanol-indicator-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private graph captures the qualitative resazurin-indicator response to methanol addition in a defined Hanford vadose-sediment experiment. The comparison preserves its duplicate-tube, moisture and time scope. It does not assert measured contaminant removal, field efficacy or an exclusively microbial mechanism. Native identity and provenance remain unchanged; application is pending. |
| E18 | reviews/structured/20261212T032852Z-glacier-snout-ice-tracer-and-parent/review.yaml; Immutable scientific proposal assessment and source limits | supports | A false glacial-soil parent is confirmed for this canonical ice-mass owner. A private guarded exclusion preserves its land-ice parent and existing source mapping. A separate three-node, two-edge graph records higher acetate-label recovery after a defined medium-replacement treatment of terminus-derived ice. All 3,217 other complete concepts are unchanged in the private projection; maintained application remains pending. |
| E19 | reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml; Immutable scientific proposal assessment and source limits | supports | The existing soil identity, parents and scoped citation are supported. A private four-node, three-edge proposal records nitrate-tracer transfer into dinitrogen and ammonium in three Goodwin Islands boundary-soil cores. The same experiment in the broader parent is not independent replication. Application and repository gates remain pending. |
| E20 | reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | Retain the current salt-mine-soil identity. A private three-node, two-edge proposal links a source-confirmed soil isolate to a medium-regime experiment and lower maximum optical density in LB20 versus recommended marine broth. This is an isolate culture response with explicit assay limits, not whole-soil ecology. Application and repository gates remain pending. |
| E21 | reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml; Immutable scientific proposal assessment and source limits | supports | Retain the qualified avian skeletal-remains owner and its source provenance. Both active notes cite unrelated neurodevelopment research. The inspected thesis provides contextual bone-alteration evidence but does not establish a microbial causal edge; the citation repair and enrichment gap remain open. |
| E22 | reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml; Immutable scientific proposal assessment and source limits | supports | Propose correcting three authoritative rows to restore the source-supported catchment-soil meaning and adding one bounded Roley experiment graph. Complete native projection comparison preserves all 3,217 other concepts. The change is unapplied, and overlap with the separate drainage-basin soil owner remains unresolved. |
| E23 | reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml; Immutable scientific proposal assessment and source limits | supports | A private graph links an interface-derived isolate to the reported inoculum preparation and increased initial silicon release in a basalt batch assay. It preserves the paper-specific B_32 label and preparation-level scope. Maintained application and repository verification remain pending. |
| E24 | reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml; Immutable scientific proposal assessment and source limits | supports | Positive public GOLD sample metadata supports cryoconite deposit rather than the maintained forefield-soil interpretation. A private native projection grounds the exact source to ENVO:03000038, retires two superseded inputs, excludes the soil parent and adds one bounded mineral-addition response graph. Nothing is applied yet. |
| E25 | reviews/structured/20261212T073858Z-lakeshore-upland-context-repair-proposal/review.yaml; Immutable scientific proposal assessment and source limits | supports | The source-qualified lakeshore upland soil owner is retained. A private two-row proposal replaces the unrelated evidence claims and removes unestablished drainage and immediate-waterline restrictions. Native projection changes only this owner. No causal graph is selected, and the maintained defects and enrichment gap remain open until application. |
| E26 | reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml; Immutable scientific proposal assessment and source limits | supports | The historical mud material identity and PREGO source handling are retained. A private graph represents the measured tracer carbon dioxide response to sodium-sulfate addition in AQG/DSZ mud-fluid microcosms. Every non-graph target field remains unchanged; application is pending. |

## Limits And Additional Notes

- Same-agent bounded follow-up; no independent peer review or exhaustive mechanism coverage.
- Original source reading and registration status belong to the linked predecessor reviews. No new acquisition or upload occurred.
- Contextual habitat-to-experiment edges do not establish causality. Preparation-level responses do not isolate molecular mediators.
- Repeated placement of one experiment is shared evidence, not independent replication; assay endpoints are not universal field rates.
- Three synonym-scope findings, two causal-evidence gaps and the watershed native-equivalence issue remain open.
- The historical cryoconite source is a separate exact-row review target alongside the current ENVO material owner. Nineteen review targets represent eighteen generated habitats; no extinct generated file is treated as current.
- Roley 2012, PNNL-28055 and Wejnerowski 2023 remain local under existing source restrictions.
- No external issue state is freshly checked or closed; no branch or pull request is merged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T183231Z-eighteen-owners-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Eighteen soil-route owners: applied graphs and metadata repairs'
started_at: '2026-12-12T13:42:15Z'
finished_at: '2026-12-12T18:32:31Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent applied assessment reusing the eighteen immutable
    source reviews, complete generated-record and delta reading, renewed graph/edge
    reading and actual gates. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Sixteen bounded graphs and related identity, parent and citation repairs
  are applied across eighteen owners. Twenty-two proposal findings are now locally
  resolved, two agricultural-waste resolutions remain supported, and six findings
  remain open. Avian remains and lakeshore upland soil still lack selected causal
  experiments. This does not complete the wider goal.
source:
  git_revision: 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  state: git_commit
  inputs:
  - path: curation/causal_graphs/agricultural_waste_material.yaml
    sha256: df046af9b3f8916debf3101d31353a910dc0996b93c7ad8373f7a181857197f2
    role: context
  - path: curation/causal_graphs/bar.yaml
    sha256: f71bace5e47bb8e94219e50bbcc45eb794216a2672d3671ce199100603d77a07
    role: context
  - path: curation/causal_graphs/cryoconite_deposit.yaml
    sha256: ad874e0e35fa674c888b9a176ea95ef290cabf5b4cc008d019ec804383c39180
    role: context
  - path: curation/causal_graphs/deep_subsurface.yaml
    sha256: f86801819cf9c78addfb5295c2b857eb026bfc38d16ae9ed0082d9a9209acea9
    role: context
  - path: curation/causal_graphs/glacier_snout.yaml
    sha256: b47acd4ea5e4a577d2179c07a71eeaf178d49377cccb4550259556ef87871a67
    role: context
  - path: curation/causal_graphs/marine_lake.yaml
    sha256: 1524d71fb984b2a4125c19fdcca4aa773fac5cbaac5489f2da7e7a36a0f29354
    role: context
  - path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    sha256: c744957a4edd5e93b824e18456175c4e2a299db89928661688b048c1abda1ae5
    role: context
  - path: curation/causal_graphs/mud.yaml
    sha256: afdf5d6106c370dd7577526b525b262643d962700ddd7a8f92c891c0a9dc9f3b
    role: context
  - path: curation/causal_graphs/salt_marsh.yaml
    sha256: 2ff785fd1152b7116f99c6de6ff6d8c736b649d97e74b34c5e3dfb40cc194289
    role: context
  - path: curation/causal_graphs/sea_coast.yaml
    sha256: c8358d7319b3dee4272cbd37ea4752fce3f743201fbebf17c23e4da4a150d38d
    role: context
  - path: curation/causal_graphs/silt.yaml
    sha256: e24e6027cbcf7a1dd932d6ed82ba2fbff8ed75e4f3f4445bf710f3833c01b3bd
    role: context
  - path: curation/causal_graphs/sinkhole.yaml
    sha256: 08d2b48e51dcf47ae0a7f4298340281c0effe9b1115b29f2a198588e526e03e6
    role: context
  - path: curation/causal_graphs/soil__1b8be4ed.yaml
    sha256: 9a062aa69b8c26189a7a489927ea6e36203bf14377fb7abc206c310f6fce717d
    role: context
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: 724384c92b137fd93ddf182b69bfc488c28649ddad7c5d057337a19fe7f81700
    role: context
  - path: curation/causal_graphs/vadose_zone.yaml
    sha256: aa86484e3675511c55de94ad7ea542c2db082b65a55a90abda7bd5841d14d22f
    role: context
  - path: curation/causal_graphs/watershed_soil.yaml
    sha256: 8189ac12e74f2b7818ce28af86c30b07d519a2762cee32ad7c7be318563b3158
    role: context
  - path: curation/decisions.tsv
    sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
    role: target
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1234e5d330315081e7e5c6c3bad2971292b7aff64666fe432103086bdb4809a1
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: f8e6e7df372b6b91873f3ab5b56f9237a30f330bac4572384b7eeb1a6c25d08b
    role: context
  - path: data/habitats/aquatic/bar.yaml
    sha256: f34967ba84caa9f6739531f9e76ed8f50d385060e9d87de1c916eb594717f908
    role: target
  - path: data/habitats/aquatic/marine_lake.yaml
    sha256: b4758b598bd855c8060ff2dc917758b1334ccc73b3521fe1b9ad7d2c88c796ef
    role: target
  - path: data/habitats/aquatic/sinkhole.yaml
    sha256: 8e8aa4c7be4628a074fd72dd15ab306b523f70c8457fc761fb96272abae978be
    role: target
  - path: data/habitats/engineered/agricultural_waste_material.yaml
    sha256: ab70c9e88eeeff125ee8c9cc380afec7a7de52516e3c70a96c90d88aed60b62e
    role: target
  - path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
    sha256: 1dd4f042c04092a471986da9e803f0cec02bc09fd08c1f7d4a0b99a3eb0d9f8e
    role: target
  - path: data/habitats/other/mud.yaml
    sha256: 89589bcd4b9c927de85b02209a5c234b717a4ccb8812e07fae200158a3f273d6
    role: target
  - path: data/habitats/terrestrial/cryoconite_deposit.yaml
    sha256: c29cf810d59190aacf13843db9bbc4df06d7a6efcc9ef0d8fdddffd9fc99452f
    role: target
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: target
  - path: data/habitats/terrestrial/glacier_snout.yaml
    sha256: be4ee588c7fd4b71a9caec7497d271861832aa60f17ba12f2ff8bcb8fa889eaf
    role: target
  - path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
    sha256: 357ebec47f6fd56e12995e70ca8cf787d5fddeaf642dd03ff191a6f2d711f33d
    role: target
  - path: data/habitats/terrestrial/salt_marsh.yaml
    sha256: a20f42336bad5c380867e2aa78e359eb081b9bf3dd5297f8f39adf233c24237d
    role: target
  - path: data/habitats/terrestrial/sea_coast.yaml
    sha256: 816787b1fa14cf8d323a3a88b2419e44bba51425d56f77202da9ff8b92cfe8a8
    role: target
  - path: data/habitats/terrestrial/silt.yaml
    sha256: 2393c71e3056f6eb614714aa9c6635c3bfb5468ca27cc4d4420808c19a6975bf
    role: target
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: 5963eef393a15f8cc5b4ddbcf6b16c87b74b5db0f834e4ef16c74f4db1b6f65e
    role: target
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: fd0b4d891dbeabd25b4d42ee1fc7800407808a6e142f3c0416a19a328271d256
    role: target
  - path: data/habitats/terrestrial/upland_zone.yaml
    sha256: 667ad1194bb0deb41e4e869c068a6b6725627cfb0bc04876521eda9f3ae683b7
    role: target
  - path: data/habitats/terrestrial/vadose_zone.yaml
    sha256: 87e833ace95086fe031b55f860c5ea522610b86f79c5f33eb2b7279e67fa2211
    role: target
  - path: data/habitats/terrestrial/watershed_soil.yaml
    sha256: ca8b67b4e50902ba86a89c393f1a4bf2ce988cd098576b5dcd89706c41791799
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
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
  - path: reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml
    sha256: 25491318728c9bc8c318e034c2728c9fc7bc940f15b17ef1c357f516171cc9b2
    role: context
  - path: reviews/structured/20261212T004852Z-agricultural-waste-manure-extract-response/review.yaml
    sha256: bb6f7862cbc14628d508b9f0221eed06b5049ae224e2d3b7e23b33e9b6e70c0a
    role: context
  - path: reviews/structured/20261212T010311Z-mine-drainage-material-glycerol-response/review.yaml
    sha256: c02a293439009c43d6cbd8ffecebbd2145635a99a6da6afcb3991e16c844f233
    role: context
  - path: reviews/structured/20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal/review.yaml
    sha256: 88d352d200ff5ae07b21cc0d026596ceec29d1f77c1b285cbf46053ea710e2b6
    role: context
  - path: reviews/structured/20261212T014454Z-deep-subsurface-citations-and-marker-response/review.yaml
    sha256: d49a350cd42a5cc492d61add73603655eeca65d157727b43a14a4b603af5ab74
    role: context
  - path: reviews/structured/20261212T015153Z-marine-lake-nutrient-oxygen-response/review.yaml
    sha256: 24a9f4ab1fab0ad3199d85e07aaebe618abdfe779a67ef01a4e3634479d4cf2a
    role: context
  - path: reviews/structured/20261212T021311Z-bar-hyporheic-tracer-response/review.yaml
    sha256: 5ef5579e62bbb68a288d83ab6b9fc397e73fa64c4ca752b06b1ad97d45b61d5d
    role: context
  - path: reviews/structured/20261212T022453Z-sea-coast-sediment-oxygen-response/review.yaml
    sha256: 4a2524da1c148fb57e8999e3b247333943cd56e2b0cce3aedd9c89c96ac439de
    role: context
  - path: reviews/structured/20261212T023504Z-silt-culture-preparation-strength-response/review.yaml
    sha256: 7021512c923e31662fabd51c40f59036cc12dbb9e38242edd3474b18ceaafe69
    role: context
  - path: reviews/structured/20261212T025635Z-vadose-zone-methanol-indicator-response/review.yaml
    sha256: 573c92bd83c080041158ef7df7f65d9adcc70c4b3829a242699bad34e3fa116a
    role: context
  - path: reviews/structured/20261212T032852Z-glacier-snout-ice-tracer-and-parent/review.yaml
    sha256: 706a528b3067e85ca0b5f192152ffda47d1329401fdf2c2a11905655d706d202
    role: context
  - path: reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
    sha256: fb744e89ee5970132926543fc4857ee4b6b4620bb427a1f26d9d233984033a3d
    role: context
  - path: reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml
    sha256: 1dca58e7b30648397b7e94e34d95391ae29f67445e929a435123c74145a41f23
    role: context
  - path: reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml
    sha256: 02bf2a3952c359e7a87e4c82b23da81542a536ff62d835eed492258c7988aeae
    role: context
  - path: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
    sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
    role: context
  - path: reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
    sha256: fa00e94589523ac0cf971545545c6a26983f7a961ee049a7ff433c451a77a99b
    role: context
  - path: reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
    sha256: b8ea050004c8bc3ea3b175c9338b042280a039888ac86f1dfd98784c7603c6d3
    role: context
  - path: reviews/structured/20261212T073858Z-lakeshore-upland-context-repair-proposal/review.yaml
    sha256: fbcc1e883f5f097f8d3ebc6202c21ef5920870bd43de77d0f33a4a505a84bd25
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_gold_parent_exclusions.py
    sha256: 87fbd491cee9ae6156c9eca10406d349ee929c4f1164456b1f10d2cd2f546f71
    role: context
targets:
- target_id: ENVO:00000167
  path: data/habitats/aquatic/bar.yaml
  label: bar
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000195
  path: data/habitats/aquatic/sinkhole.yaml
  label: sinkhole
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sinkhole.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000303
  path: data/habitats/terrestrial/sea_coast.yaml
  label: sea coast
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Maintained causal overlay
- target_id: ENVO:00000328
  path: data/habitats/terrestrial/vadose_zone.yaml
  label: vadose zone
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Maintained causal overlay
- target_id: ENVO:01000001
  path: data/habitats/other/mud.yaml
  label: mud
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Maintained causal overlay
- target_id: ENVO:01000016
  path: data/habitats/terrestrial/silt.yaml
  label: silt
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Maintained causal overlay
- target_id: ENVO:01000371
  path: data/habitats/engineered/agricultural_waste_material.yaml
  label: agricultural waste material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_waste_material.yaml
    role: Maintained causal overlay
- target_id: ENVO:01001529
  path: data/habitats/terrestrial/glacier_snout.yaml
  label: glacier snout
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Maintained causal overlay
- target_id: ENVO:03000038
  path: data/habitats/terrestrial/cryoconite_deposit.yaml
  label: cryoconite deposit
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Maintained causal overlay
- target_id: ENVO:03600041
  path: data/habitats/aquatic/marine_lake.yaml
  label: marine lake
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.0bf8cdd127
  path: data/habitats/terrestrial/salt_marsh.yaml
  label: wetland-upland transition salt marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.151ba43519
  path: data/habitats/terrestrial/deep_subsurface.yaml
  label: deep terrestrial subsurface environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.16ef0500e1
  path: data/habitats/terrestrial/upland_zone.yaml
  label: lakeshore upland zone soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
- target_id: habitatmech:GOLD.1d9982b7bf
  path: data/habitats/terrestrial/soil_bedrock_interface.yaml
  label: soil-bedrock interface
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.2b005cd432
  path: data/habitats/terrestrial/watershed_soil.yaml
  label: watershed soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.a73e965336
  path: data/habitats/terrestrial/soil__1b8be4ed.yaml
  label: salt mine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.ab6354f42c
  path: data/habitats/host_associated/skeletonized_remains__25008b61.yaml
  label: skeletonized avian remains
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
- target_id: habitatmech:GOLD.acc3f2cd61
  path: data/habitats/terrestrial/mine_drainage__bd3e47d7.yaml
  label: mine drainage-associated environmental material
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-specific decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded contextual parents
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mine_drainage__bd3e47d7.yaml
    role: Maintained causal overlay
- target_id: habitatmech:GOLD.69fe6ee47b
  path: curation/decisions.tsv
  selector: identifier=habitatmech:GOLD.69fe6ee47b
  kind: snapshot_row
  label: GOLD Soil > Glacier > Cryoconite source concept, now grounded to cryoconite
    deposit
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact current source-concept mapping row
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Hash-pinned retired native inputs
scope:
  description: Applied continuity of eighteen saved scientific proposal assessments
    and their maintained outputs.
  selection: Frozen eighteen-owner committed batch plus the exact cryoconite source
    row retained for predecessor-target continuity; nineteen review targets represent
    eighteen current generated owners.
  coverage: partial
  population_size: 19
  reviewed_target_ids:
  - ENVO:00000167
  - ENVO:00000195
  - ENVO:00000303
  - ENVO:00000328
  - ENVO:01000001
  - ENVO:01000016
  - ENVO:01000371
  - ENVO:01001529
  - ENVO:03000038
  - ENVO:03600041
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.151ba43519
  - habitatmech:GOLD.16ef0500e1
  - habitatmech:GOLD.1d9982b7bf
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.ab6354f42c
  - habitatmech:GOLD.acc3f2cd61
  - habitatmech:GOLD.69fe6ee47b
  exclusions:
  - target: Fresh exhaustive primary-source, taxon and raw-data review
    reason: Earlier detailed source assessments are reused with their explicit limitations;
      application fidelity is reviewed here.
evidence:
- evidence_id: E1
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Native full-corpus generation
  summary: Eighteen affected owners and 3200 byte-identical unrelated records form
    the 3218-record corpus. Cryoconite material now resolves to ENVO:03000038; its
    former generated GOLD record is retired, while the source concept is retained.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 05b06549f491d33d9779442c3ef2b7a7291382160538874592db70d712cd29b5
- evidence_id: E2
  kind: record_content
  reference: data/habitats/
  locator: Complete applied records and semantic changes
  summary: All eighteen complete records and the entire semantic delta were read.
    Sixteen graphs contain fifty nodes and thirty-four edges. Assay endpoints, contextual
    edges, preparation effects, replication limits and source inconsistencies remain
    explicit. Citation, definition and parent corrections preserve frozen observations
    and units.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 8d42a7e99dc2c63c4925900ca8b0a6146bf04c9576b10cc59c88d8ffe8f86685
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/
  locator: Renewed current graph and edge-evidence reading
  summary: Read every current graph title, description, labelled directed edge and
    full edge-evidence note after commit. Context predicates remain contextual; assay
    endpoints, whole preparations, co-interventions, biological/technical replication
    and field-transfer limits are explicit. Source inconsistencies remain disclosed;
    no invented mediator, gene/protein identity, or whole-habitat universal effect
    is introduced. Earlier complete records and original-source inspections are reused
    with their exact provenance, not represented as new independent experiments.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 551dab152df8c220054b00f1cf9f1828d21c00b9343751d54e84b9e4385ed013
- evidence_id: E4
  kind: validation
  reference: scripts/run_qc.py
  locator: Actual complete committed QC at 3c42fa4d803e23c76d1406c7b91846b5a8b53cc7
  summary: The authoritative command exited zero at the same starting and ending commit
    with a clean tree. This supports generation and contract fidelity, not independent
    scientific validation.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 48893bc418c9f427cca0d5455ba0c434fe8698abebc2b1866c897d85a306192e
- evidence_id: E5
  kind: validation
  reference: scripts/run_shared_evidence_validator.py
  locator: Strict evidence validation
  summary: The applied check passed with 1945 items, 911 validated quotations and
    844 unquoted items; the 28 missing-cache, one unsupported-source and 161 snippet
    exceptions are unchanged. Unquoted evidence still requires scientific assessment.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: a174d607b2a12fa4aa0d1287f76dd84f95e71057650da7162b527876a39ee4b4
- evidence_id: E6
  kind: validation
  reference: conf/id_label_targets.yaml
  locator: Configured ontology-label correspondence
  summary: The applied check passed with 1277 canonical pairs, one accepted synonym,
    five exceptions and 2265 identifiers without configured adapters. Labels passing
    does not establish habitat equivalence.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 867be5d66f30683aafe6e3b11277933b1e2cae2768b1ef2f4b067a1e1e1b5849
- evidence_id: E7
  kind: validation
  reference: pages/
  locator: Post-corpus-commit rendered site and redirect reading
  summary: All eighteen pages retain their reviewed definitions and selected curator
    events. Graph and evidence propagation was checked. All 852 redirects resolve
    to current live labels; the retired cryoconite and watershed URLs preserve continuity.
    Map copies match the inspected bundle.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 1bd7e0365d9a89e0340697202e7b020e4dd2f5cc98c383fbbc9ce3816110e71e
- evidence_id: E8
  kind: validation
  reference: curation/decisions.tsv
  locator: Final input formatting and append-only history
  summary: The final TSV normalization quotes two empty cells on four already reviewed
    decision rows without changing parsed values or any generated record bytes. Its
    append-only history and the original curation histories were read.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 51a93c6b69b6b4b53a3cdff423aaca8c0986eb65f793e51fffbe140c29fe8bf6
- evidence_id: E_source_continuity
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact identifier=habitatmech:GOLD.69fe6ee47b row; input_retirements.tsv:22-23;
    RETIRED.tsv:179,358
  summary: The source concept retains its identifier and now grounds exactly to ENVO:03000038.
    Its former generated path is retired, not represented as a current file. All three
    successor findings retain both the previous source target and the current material
    target. The review therefore has eighteen generated owners plus one source-row
    continuity target.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 0a28d5c40231d6ca5372bf8ccbbf22721a1a034700d75095e07bb16a5d9acda2
- evidence_id: E_metadata_repairs
  kind: record_content
  reference: curation/decisions.tsv; curation/term_requests.tsv
  locator: Decision rows 242 and 993; definition rows 391 and 612; complete avian
    and lakeshore-upland generated records
  summary: Renewed reading confirms that the avian notes explicitly withdraw PMID
    26659141 as support and retain bounded Gardner thesis and Davis abstract context.
    The lakeshore-upland notes withdraw PMID 29599963 and DOI:10.3389/fmicb.2018.00516,
    cite the inspected Patel site context, and the maintained definition no longer
    requires a drainage class or immediate waterline proximity. Neither record gains
    a causal graph from those metadata repairs.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 4b2fbda22fbc87eb65d051cf2b928f18e7d03685a34a2e9a47ad9d63e16dd917
- evidence_id: E9
  kind: record_content
  reference: reviews/structured/20261212T004852Z-agricultural-waste-manure-extract-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private two-edge graph represents the observed methane-emission decrease
    after commercial quebracho-extract addition to pooled dairy manure. The complete
    material identity and source metadata remain unchanged. Two earlier target findings
    are resolved in current output, while the shared ontology synonym-scope finding
    remains open. Graph application is pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: bb6f7862cbc14628d508b9f0221eed06b5049ae224e2d3b7e23b33e9b6e70c0a
- evidence_id: E10
  kind: record_content
  reference: reviews/structured/20261212T010311Z-mine-drainage-material-glycerol-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private two-edge graph preserves the limited sediment-pH response to
    glycerol addition in acidic mine-water columns. The broad material identity and
    all source metadata remain unchanged. The source lacks within-sample treatment
    replication and does not establish a unique microbial mediator. Application and
    its repository gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: c02a293439009c43d6cbd8ffecebbd2145635a99a6da6afcb3991e16c844f233
- evidence_id: E11
  kind: record_content
  reference: reviews/structured/20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private two-edge graph captures a qualitative light response of labeled-carbon
    incorporation in a sinkhole mat assay. A separately justified guarded exclusion
    removes the false fresh-water superclass in the same private projection. The original
    exact-synonym inflation remains unresolved. Nothing is applied or counted as completed
    enrichment.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 88d352d200ff5ae07b21cc0d026596ceec29d1f77c1b285cbf46053ea710e2b6
- evidence_id: E12
  kind: record_content
  reference: reviews/structured/20261212T014454Z-deep-subsurface-citations-and-marker-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: Three active definition citations are unrelated to the deep continental
    habitat. A private two-row correction retains identity and source units; a two-edge
    graph represents only the measured day-68 DNA-marker response to combined acetate/sulfate
    amendment in deep fracture-fluid microcosms. Maintained application, actual history
    and its repository gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: d49a350cd42a5cc492d61add73603655eeca65d157727b43a14a4b603af5ab74
- evidence_id: E13
  kind: record_content
  reference: reviews/structured/20261212T015153Z-marine-lake-nutrient-oxygen-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private three-edge graph captures a selected combined nutrient-addition
    experiment and two oxygen endpoints in OTM surface-water bottles. It preserves
    the marine-lake identity, earlier parent correction, omitted source counts and
    native SEEDED status. No taxon-specific or universal lake mechanism is inferred.
    Application and its repository gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 24a9f4ab1fab0ad3199d85e07aaebe618abdfe779a67ef01a4e3634479d4cf2a
- evidence_id: E14
  kind: record_content
  reference: reviews/structured/20261212T021311Z-bar-hyporheic-tracer-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private two-edge graph captures an observed response to a field co-injection
    in one gravel bar. It preserves the landform identity and independent PREGO associations,
    and limits the endpoint to nitrogen-gas isotope enrichment. The earlier synonym
    finding remains open. Application and repository-wide gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 5ef5579e62bbb68a288d83ab6b9fc397e73fa64c4ca752b06b1ad97d45b61d5d
- evidence_id: E15
  kind: record_content
  reference: reviews/structured/20261212T022453Z-sea-coast-sediment-oxygen-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private two-edge graph captures the glucose-associated increase in oxygen
    consumption in coastal sediment reactors. The coastal-region identity, source
    metadata and prior native status remain unchanged. The graph preserves experimental
    limits and avoids assigning a unique denitrification or taxon-mediated pathway.
    Application is pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 4a2524da1c148fb57e8999e3b247333943cd56e2b0cce3aedd9c89c96ac439de
- evidence_id: E16
  kind: record_content
  reference: reviews/structured/20261212T023504Z-silt-culture-preparation-strength-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private graph captures the reported qualitative strength response to
    a whole bacterial culture preparation versus blank medium in treated silt. Experimental
    reporting limits remain explicit. The graph does not isolate living-cell action,
    carbonate mediation or a protein pathway. Native identity and source counts remain
    unchanged; application is pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 7021512c923e31662fabd51c40f59036cc12dbb9e38242edd3474b18ceaafe69
- evidence_id: E17
  kind: record_content
  reference: reviews/structured/20261212T025635Z-vadose-zone-methanol-indicator-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private graph captures the qualitative resazurin-indicator response to
    methanol addition in a defined Hanford vadose-sediment experiment. The comparison
    preserves its duplicate-tube, moisture and time scope. It does not assert measured
    contaminant removal, field efficacy or an exclusively microbial mechanism. Native
    identity and provenance remain unchanged; application is pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 573c92bd83c080041158ef7df7f65d9adcc70c4b3829a242699bad34e3fa116a
- evidence_id: E18
  kind: record_content
  reference: reviews/structured/20261212T032852Z-glacier-snout-ice-tracer-and-parent/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A false glacial-soil parent is confirmed for this canonical ice-mass owner.
    A private guarded exclusion preserves its land-ice parent and existing source
    mapping. A separate three-node, two-edge graph records higher acetate-label recovery
    after a defined medium-replacement treatment of terminus-derived ice. All 3,217
    other complete concepts are unchanged in the private projection; maintained application
    remains pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 706a528b3067e85ca0b5f192152ffda47d1329401fdf2c2a11905655d706d202
- evidence_id: E19
  kind: record_content
  reference: reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: The existing soil identity, parents and scoped citation are supported.
    A private four-node, three-edge proposal records nitrate-tracer transfer into
    dinitrogen and ammonium in three Goodwin Islands boundary-soil cores. The same
    experiment in the broader parent is not independent replication. Application and
    repository gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: fb744e89ee5970132926543fc4857ee4b6b4620bb427a1f26d9d233984033a3d
- evidence_id: E20
  kind: record_content
  reference: reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: Retain the current salt-mine-soil identity. A private three-node, two-edge
    proposal links a source-confirmed soil isolate to a medium-regime experiment and
    lower maximum optical density in LB20 versus recommended marine broth. This is
    an isolate culture response with explicit assay limits, not whole-soil ecology.
    Application and repository gates remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 1dca58e7b30648397b7e94e34d95391ae29f67445e929a435123c74145a41f23
- evidence_id: E21
  kind: record_content
  reference: reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: Retain the qualified avian skeletal-remains owner and its source provenance.
    Both active notes cite unrelated neurodevelopment research. The inspected thesis
    provides contextual bone-alteration evidence but does not establish a microbial
    causal edge; the citation repair and enrichment gap remain open.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 02bf2a3952c359e7a87e4c82b23da81542a536ff62d835eed492258c7988aeae
- evidence_id: E22
  kind: record_content
  reference: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: Propose correcting three authoritative rows to restore the source-supported
    catchment-soil meaning and adding one bounded Roley experiment graph. Complete
    native projection comparison preserves all 3,217 other concepts. The change is
    unapplied, and overlap with the separate drainage-basin soil owner remains unresolved.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
- evidence_id: E23
  kind: record_content
  reference: reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: A private graph links an interface-derived isolate to the reported inoculum
    preparation and increased initial silicon release in a basalt batch assay. It
    preserves the paper-specific B_32 label and preparation-level scope. Maintained
    application and repository verification remain pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: fa00e94589523ac0cf971545545c6a26983f7a961ee049a7ff433c451a77a99b
- evidence_id: E24
  kind: record_content
  reference: reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: Positive public GOLD sample metadata supports cryoconite deposit rather
    than the maintained forefield-soil interpretation. A private native projection
    grounds the exact source to ENVO:03000038, retires two superseded inputs, excludes
    the soil parent and adds one bounded mineral-addition response graph. Nothing
    is applied yet.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: b8ea050004c8bc3ea3b175c9338b042280a039888ac86f1dfd98784c7603c6d3
- evidence_id: E25
  kind: record_content
  reference: reviews/structured/20261212T073858Z-lakeshore-upland-context-repair-proposal/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: The source-qualified lakeshore upland soil owner is retained. A private
    two-row proposal replaces the unrelated evidence claims and removes unestablished
    drainage and immediate-waterline restrictions. Native projection changes only
    this owner. No causal graph is selected, and the maintained defects and enrichment
    gap remain open until application.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: fbcc1e883f5f097f8d3ebc6202c21ef5920870bd43de77d0f33a4a505a84bd25
- evidence_id: E26
  kind: record_content
  reference: reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml
  locator: Immutable scientific proposal assessment and source limits
  summary: The historical mud material identity and PREGO source handling are retained.
    A private graph represents the measured tracer carbon dioxide response to sodium-sulfate
    addition in AQG/DSZ mud-fluid microcosms. Every non-graph target field remains
    unchanged; application is pending.
  accessed_at: '2026-12-12T18:32:31Z'
  support: supports
  snapshot_sha256: 25491318728c9bc8c318e034c2728c9fc7bc940f15b17ef1c357f516171cc9b2
checks:
- check_id: C1
  name: Full committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  - ENVO:00000195
  - ENVO:00000303
  - ENVO:00000328
  - ENVO:01000001
  - ENVO:01000016
  - ENVO:01000371
  - ENVO:01001529
  - ENVO:03000038
  - ENVO:03600041
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.151ba43519
  - habitatmech:GOLD.16ef0500e1
  - habitatmech:GOLD.1d9982b7bf
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.ab6354f42c
  - habitatmech:GOLD.acc3f2cd61
  - habitatmech:GOLD.69fe6ee47b
  summary: Actual terminal result and log hash verified at the unchanged clean commit
    3c42fa4d803e23c76d1406c7b91846b5a8b53cc7.
- check_id: C2
  name: Applied records and full reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  - ENVO:00000195
  - ENVO:00000303
  - ENVO:00000328
  - ENVO:01000001
  - ENVO:01000016
  - ENVO:01000371
  - ENVO:01001529
  - ENVO:03000038
  - ENVO:03600041
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.151ba43519
  - habitatmech:GOLD.16ef0500e1
  - habitatmech:GOLD.1d9982b7bf
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.ab6354f42c
  - habitatmech:GOLD.acc3f2cd61
  - habitatmech:GOLD.69fe6ee47b
  summary: Applied records lane passed history, strict validation, reproduction and
    curation-floor checks.
- check_id: C3
  name: Strict evidence validation
  command: python -I scripts/run_shared_evidence_validator.py --strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  - ENVO:00000195
  - ENVO:00000303
  - ENVO:00000328
  - ENVO:01000001
  - ENVO:01000016
  - ENVO:01000371
  - ENVO:01001529
  - ENVO:03000038
  - ENVO:03600041
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.151ba43519
  - habitatmech:GOLD.16ef0500e1
  - habitatmech:GOLD.1d9982b7bf
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.ab6354f42c
  - habitatmech:GOLD.acc3f2cd61
  - habitatmech:GOLD.69fe6ee47b
  summary: Actual applied lane passed with the unchanged declared exceptions.
- check_id: C4
  name: Ontology-label correspondence
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000167
  - ENVO:00000195
  - ENVO:00000303
  - ENVO:00000328
  - ENVO:01000001
  - ENVO:01000016
  - ENVO:01000371
  - ENVO:01001529
  - ENVO:03000038
  - ENVO:03600041
  - habitatmech:GOLD.0bf8cdd127
  - habitatmech:GOLD.151ba43519
  - habitatmech:GOLD.16ef0500e1
  - habitatmech:GOLD.1d9982b7bf
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.a73e965336
  - habitatmech:GOLD.ab6354f42c
  - habitatmech:GOLD.acc3f2cd61
  - habitatmech:GOLD.69fe6ee47b
  summary: Actual configured ontology gate passed; uncaptured adapters and declared
    exceptions remain explicit.
findings:
- finding_id: F1
  issue_key: envo-01000371-solid-waste-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Solid waste is not broader than the entire merged ENVO class
  description: 'Historical proposal finding: The prior unsupported solid-waste contribution
    is absent. The exact source-path guard is present and the generated record retains
    only the independent waste-material genus.'
  target_ids:
  - ENVO:01000371
  field_paths:
  - parent_habitats
  evidence_ids:
  - E9
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:grounding
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T004852Z-agricultural-waste-manure-extract-response
    finding_id: F1
  disposition_reason: Confirm the previously resolved exact GOLD parent exclusion
    remains effective; the current owner retains its independent waste-material genus.
    Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate
    confirms the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F2
  issue_key: prego-ae82b5486e-lost-mapping-predicate
  category: representation
  severity: major
  status: resolved
  certainty: confirmed
  title: PREGO replacement mapping is omitted from the attestation
  description: 'Historical proposal finding: The current PREGO attestation retains
    obsolete source ENVO:00002265 and explicitly carries skos:broadMatch to the generated
    replacement owner.'
  target_ids:
  - ENVO:01000371
  field_paths:
  - source_attestations[1].mapping_predicate
  evidence_ids:
  - E9
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:representation
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T004852Z-agricultural-waste-manure-extract-response
    finding_id: F2
  disposition_reason: Confirm the previously resolved PREGO skos:broadMatch attestation
    remains intact with the new graph. Applied corpus and site commits are 610f8c8
    and 3c42fa4. The actual complete gate confirms the maintained application. No
    external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F3
  issue_key: envo-01000371-ontology-synonym-scope
  category: nomenclature
  severity: major
  status: open
  certainty: confirmed
  title: Broad ontology synonyms are promoted to exact equivalence
  description: 'Historical proposal finding: The generated ENVO alias agricultural
    waste still has EXACT_SYNONYM scope, and its vendored source remains untyped.
    The prior official-ENVO inspection records BROAD scope. That finding is not resolved
    by this graph proposal. Current remaining work: Typed ontology-synonym extraction
    and the exact shared finding remain unrepaired; a graph does not change alias
    scope.'
  target_ids:
  - ENVO:01000371
  field_paths:
  - synonyms
  evidence_ids:
  - E9
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  rule_id: HabitatMech:nomenclature
  native_severity: major
  normalization_reason: A substantive scope, grounding or emitted-contract mismatch.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T004852Z-agricultural-waste-manure-extract-response
    finding_id: F3
- finding_id: F4
  issue_key: envo-00000195-gold-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: GOLD context does not justify a strict habitat superclass
  description: 'Historical proposal finding: The maintained sinkhole still inherits
    ENVO:00002011 fresh water from its exact GOLD source path. A private guarded exclusion
    removes only that material context and preserves the independent depressed-landform
    and surface-landform genera. No maintained repair or resolved disposition is claimed.'
  target_ids:
  - ENVO:00000195
  field_paths:
  - parent_habitats
  evidence_ids:
  - E11
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained owner of the exact finding; never patch generated YAML
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Material claim or representation mismatch.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1538
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal
    finding_id: F1
  disposition_reason: The reviewed exact GOLD path exclusion removes fresh water as
    a strict superclass while preserving depressed-landform and surface-landform parents.
    Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate
    confirms the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F5
  issue_key: envo-00000195-synonym-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Typed non-exact ENVO synonyms are promoted to exact identity
  description: 'Historical proposal finding: The maintained record still emits basin,
    cenote and sink as exact aliases from an untyped ontology synonym field. The predecessor’s
    official observation gives broader or related scope. The proposed graph/parent
    changes preserve this unresolved shared extraction issue; no new live synonym-scope
    verification or repair is claimed. Current remaining work: The parent correction
    does not repair the retained basin, cenote and sink exact aliases; preserve the
    earlier typed-scope finding.'
  target_ids:
  - ENVO:00000195
  field_paths:
  - synonyms
  evidence_ids:
  - E11
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of the exact finding; never patch generated YAML
  rule_id: docs/CURATION.md; docs/record-review-profile.md
  native_severity: major
  normalization_reason: Material claim or representation mismatch.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal
    finding_id: F2
- finding_id: F6
  issue_key: sinkhole-light-tracer-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A bounded mat tracer experiment is not represented
  description: 'Historical proposal finding: Under the active causal-curation goal,
    represent the selected light-versus-dark incorporation response as an experiment
    within a submerged sinkhole. Keep numerical inconsistency, triplicate-assay scope
    and unresolved taxon/mediator identity explicit. The maintained owner has no causal
    graph.'
  target_ids:
  - ENVO:00000195
  field_paths:
  - causal_graphs
  evidence_ids:
  - E11
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sinkhole.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A scoped enrichment gap for a selected supported experiment,
    not a requirement that every habitat have an invented mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal
    finding_id: F3
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A three-hour light-versus-dark tracer experiment on red pinnacle
    mat samples from Little Salt Spring, Florida, provides a biological example within
    a submerged sinkhole. The response concerns the sampled mat assemblage, not all
    sinkholes, a specific microbial taxon, or ancient atmospheric oxygenation. Triplicate
    incubations do not establish replication across independent sinkholes. Applied
    corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms
    the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F7
  issue_key: gold-151ba43519-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Three active definition citations identify unrelated papers
  description: 'Historical proposal finding: The decision and definition notes cite
    PMID 30250253, PMID 26860613 and DOI 10.1038/nmicrobiol.2015.2 as support for
    the deep continental habitat. Exact bibliographic checks identify periosteal stem
    cells, bioreactor foam fractionation and a Clostridium toxin structure. Correct
    those active evidence claims while preserving identity and immutable historical
    observations. A private correction is demonstrated but unapplied.'
  target_ids:
  - habitatmech:GOLD.151ba43519
  field_paths:
  - curation_history
  evidence_ids:
  - E12
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source row for habitatmech:GOLD.151ba43519
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source row for habitatmech:GOLD.151ba43519
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: major
  normalization_reason: Multiple wrong source identifiers materially undermine the
    active evidence provenance, without proving a wrong habitat identity.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2477
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T014454Z-deep-subsurface-citations-and-marker-response
    finding_id: F1
  disposition_reason: The active decision and definition notes now use inspected continental-subsurface
    context and withdraw the three unrelated publications; native identity and frozen
    source units remain intact. Applied corpus and site commits are 610f8c8 and 3c42fa4.
    The actual complete gate confirms the maintained application. No external issue
    closure or exhaustive mechanism coverage is claimed.
- finding_id: F8
  issue_key: gold-151ba43519-fracture-fluid-marker-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported bounded fracture-fluid experiment is unrepresented
  description: 'Historical proposal finding: The maintained owner has no causal graph.
    The selected controlled microcosm comparison supports an experimental context
    edge and a qualitative DNA-marker response, with explicit limits on numerical
    consistency, replication, viability and mediation.'
  target_ids:
  - habitatmech:GOLD.151ba43519
  field_paths:
  - causal_graphs
  evidence_ids:
  - E12
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deep_subsurface.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A scoped enrichment opportunity under the active goal, not
    permission to invent a universal mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T014454Z-deep-subsurface-citations-and-marker-response
    finding_id: F2
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A laboratory comparison uses fracture fluid sampled at 967
    m depth in the Outokumpu continental crystalline bedrock. The day-68 endpoint
    is measured 16S rRNA gene-copy concentration, not live-cell abundance, gene expression
    or a sulfate-reduction rate. The complete salt amendment is compared under a shared
    hydrogen/carbon-dioxide headspace. The sampled fluid is a component of the deep
    terrestrial subsurface environmental system; the experiment does not characterize
    every deep aquifer or reproduce native pressure and substrate conditions. Applied
    corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms
    the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F9
  issue_key: envo-03600041-nutrient-oxygen-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported marine-lake bottle experiment is unrepresented
  description: 'Historical proposal finding: The current owner has no causal graph.
    A bounded nutrient-addition comparison supports context and two oxygen-response
    edges without changing habitat identity or inferring microbial mediation.'
  target_ids:
  - ENVO:03600041
  field_paths:
  - causal_graphs
  evidence_ids:
  - E13
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_lake.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A scoped enrichment gap under the active curation goal, not
    a requirement to invent a universal mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T015153Z-marine-lake-nutrient-oxygen-response
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A surface-water bottle experiment in Ongeim'l Tketau, Palau,
    measures the response to a combined nutrient amendment. Oxygen consumption increases
    in dark bottles, while net oxygen production decreases in light bottles. These
    are separate measured community endpoints. The result does not identify a microbial
    mediator or describe every marine lake. Applied corpus and site commits are 610f8c8
    and 3c42fa4. The actual complete gate confirms the maintained application. No
    external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F10
  issue_key: envo-00000167-ontology-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Related or broader/narrower ontology names are promoted to exact
  description: 'Historical proposal finding: The earlier review established that related
    and broader ontology names were flattened to exact synonyms. The same current
    strings remain, including bank, barrier island and seafloor feature. This proposal
    leaves the finding open and does not repeat the earlier external ontology audit
    or resolve issue1249. Current remaining work: The bar graph leaves its related/broader
    ontology aliases unchanged; shared extraction repair remains required.'
  target_ids:
  - ENVO:00000167
  field_paths:
  - synonyms
  evidence_ids:
  - E14
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, scope, entity typing or comparison-contract
    defect.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T021311Z-bar-hyporheic-tracer-response
    finding_id: F1
- finding_id: F11
  issue_key: envo-00000167-field-tracer-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A bounded gravel-bar field tracer response is unrepresented
  description: 'Historical proposal finding: The inspected intervention supports a
    narrowly scoped tracer-response graph, with explicit limits on treatment isolation
    and replication.'
  target_ids:
  - ENVO:00000167
  field_paths:
  - causal_graphs
  evidence_ids:
  - E14
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bar.yaml
    role: Proposed maintained graph overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; no universal process or taxa-mediated
    pathway is required.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T021311Z-bar-hyporheic-tracer-response
    finding_id: F2
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A field injection in a lateral gravel bar in Drift Creek,
    Oregon, increases the nitrogen-15 enrichment of dissolved nitrogen gas in connected
    hyporheic wells. The response is measured during a sodium-acetate and bromide
    co-injection while labelled nitrate tracing continues. It supports enhanced nitrate-derived
    nitrogen-gas production in this experiment without assigning an independent effect
    to each treatment component or a universal bar process. Applied corpus and site
    commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained
    application. No external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F12
  issue_key: envo-00000303-coastal-sediment-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A measured coastal sediment treatment response is unrepresented
  description: 'Historical proposal finding: The inspected experiment supports a bounded
    qualitative oxygen-consumption response, currently absent from this owner.'
  target_ids:
  - ENVO:00000303
  field_paths:
  - causal_graphs
  evidence_ids:
  - E15
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sea_coast.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; absence of a comprehensive universal
    pathway is not a schema defect.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T022453Z-sea-coast-sediment-oxygen-response
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A laboratory experiment with sandy beach seepage-face sediment
    from Sanggou Bay, China, measures increased dissolved oxygen consumption after
    glucose addition under oxygen-saturated inflow conditions. The sampled sediment
    provides an example within a sea coast. The result is a measured reactor response,
    without assigning a unique microbial pathway or extrapolating the response to
    every coastal habitat. Applied corpus and site commits are 610f8c8 and 3c42fa4.
    The actual complete gate confirms the maintained application. No external issue
    closure or exhaustive mechanism coverage is claimed.
- finding_id: F13
  issue_key: envo-01000016-silt-treatment-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A bounded silt treatment response is unrepresented
  description: 'Historical proposal finding: The inspected controlled preparation
    comparison supplies a qualitative strength response, currently absent from this
    owner. Its reporting limits must remain attached to the proposed graph.'
  target_ids:
  - ENVO:01000016
  field_paths:
  - causal_graphs
  evidence_ids:
  - E16
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silt.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; this is not a claim that a universal
    silt pathway is required by the schema.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T023504Z-silt-culture-preparation-strength-response
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A laboratory experiment with silt collected from a foundation
    pit in Bozhou, China, compares a bacterial culture preparation with blank medium
    during cementation treatment. At the selected 0.1 percent lead loading, treated
    specimens have greater reported unconfined compressive strength. This is a bounded
    whole-preparation comparison with incomplete replication reporting, not a resolved
    biochemical pathway or a universal silt response. Applied corpus and site commits
    are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application.
    No external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F14
  issue_key: envo-00000328-vadose-sediment-indicator-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A bounded sediment-incubation response is unrepresented
  description: 'Historical proposal finding: The inspected original experiment supports
    a qualitative treatment response currently absent from this owner. The proposed
    graph must retain the measured indicator endpoint and its experimental scope.'
  target_ids:
  - ENVO:00000328
  field_paths:
  - causal_graphs
  evidence_ids:
  - E17
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/vadose_zone.yaml
    role: Proposed maintained causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not a claim that every vadose-zone
    mechanism is known or required by the schema.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T025635Z-vadose-zone-methanol-indicator-response
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A Hanford sediment experiment compares methanol addition
    with no added substrate. The selected response is qualitative dye reduction in
    duplicate tubes at 4 percent volumetric water content after 19 days. It does not
    establish a contaminant-removal rate or an exclusively biological mechanism. Applied
    corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms
    the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F15
  issue_key: envo-01001529-glacial-soil-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Glacier ice incorrectly inherits a soil-material parent
  description: 'Historical proposal finding: The canonical glacier-snout ice mass
    is not a subtype of the native glacial-soil concept. Exclude only the GOLD terminus-path
    contribution and retain the independent land-ice parent.'
  target_ids:
  - ENVO:01001529
  field_paths:
  - parent_habitats
  evidence_ids:
  - E18
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-concept and expected-parent guard
  rule_id: docs/CURATION.md
  normalization_reason: Materially incorrect superclass; existing canonical owner
    identity and source mapping are not replaced by this correction.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T032852Z-glacier-snout-ice-tracer-and-parent
    finding_id: F1
  disposition_reason: The exact GOLD terminus-path exclusion removes glacial soil
    from the ice-mass owner and retains its independent land-ice parent. Applied corpus
    and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the
    maintained application. No external issue closure or exhaustive mechanism coverage
    is claimed.
- finding_id: F16
  issue_key: envo-01001529-ice-incubation-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A scoped terminus-ice treatment response is unrepresented
  description: 'Historical proposal finding: The inspected experiment supports a laboratory
    treatment-response graph for the sampled ice. Preserve the complete intervention,
    radiolabel endpoint and limits; application is pending.'
  target_ids:
  - ENVO:01001529
  field_paths:
  - causal_graphs
  evidence_ids:
  - E18
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/glacier_snout.yaml
    role: Proposed causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment opportunity, not a claim that a generic
    graph is required by the schema.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T032852Z-glacier-snout-ice-tracer-and-parent
    finding_id: F2
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. Glacier ice collected at the terminus of John Evans Glacier
    in May 1997 was stored frozen and used in the 1998-1999 laboratory experiments.
    Replacing part of its meltwater with dilute R2A medium increased the fraction
    of added acetate radiolabel recovered as carbon dioxide after a shared freezing
    and thawing incubation. This example concerns the prepared ice-derived sample,
    with no claim of field respiration rates or a response shared by all glacier snouts.
    Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate
    confirms the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F17
  issue_key: gold-0bf8cdd127-transition-soil-tracer-graph-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported salt-marsh/upland tracer experiment is unrepresented
  description: 'Historical proposal finding: The exact Goodwin Islands transition-zone
    soil supports the bounded graph. This private proposal is not yet maintained or
    credited as completed curation.'
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  field_paths:
  - causal_graphs
  evidence_ids:
  - E19
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/salt_marsh.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment opportunity, not a schema requirement
    that every soil carry a generic mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. Wilson and Megonigal measured nitrogen-15 nitrate conversion
    in anaerobic soil incubations. This graph selects September 2022 Goodwin Islands
    transition-zone cores between maritime upland forest and a saline tidal marsh.
    The original site description and the reserve authority support this salt-marsh/upland
    boundary example. The same three cores are represented in the broader wetland-upland
    transition-soil graph; these are not independent evidence or additional replicates.
    Duplicate analytical subsamples per core are not six habitat replicates. Product
    labeling supports nitrogen transfer under the assay conditions; observational
    differences among zones do not isolate salinity, flooding, sulfide or organic-matter
    effects. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete
    gate confirms the maintained application. No external issue closure or exhaustive
    mechanism coverage is claimed.
- finding_id: F18
  issue_key: salt-mine-soil-causal-evidence-unresolved
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: A supported soil-derived-isolate experiment remains unrepresented
  description: 'Historical proposal finding: The 2026 study and exact collection provenance
    now support a bounded laboratory medium-response graph. Native application remains
    pending, so the predecessor enrichment finding remains open. This does not resolve
    the absence of a demonstrated whole-soil mechanism.'
  target_ids:
  - habitatmech:GOLD.a73e965336
  field_paths:
  - causal_graphs
  evidence_ids:
  - E20
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1b8be4ed.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not a universal schema requirement.
    A soil-derived isolate assay is an explicit alternative in the predecessor action.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T040249Z-saltmine-soil-isolate-medium-response
    finding_id: F3
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A culture-collection isolate originally obtained from salt-mine
    tunnel-wall soil is compared under two laboratory cultivation regimes. For DSM
    26770, replacing the recommended marine-broth regime with LB containing 2 percent
    NaCl lowers the reported maximum optical density. This graph concerns a soil-derived
    isolate in broth, not an experiment on intact salt-mine soil or a response shared
    by its microbial community. Applied corpus and site commits are 610f8c8 and 3c42fa4.
    The actual complete gate confirms the maintained application. No external issue
    closure or exhaustive mechanism coverage is claimed.
- finding_id: F19
  issue_key: gold-ab6354f42c-unrelated-definition-pmid
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Both active evidence notes cite an unrelated mouse neurodevelopment study
  description: 'Historical proposal finding: PMID 26659141 resolves to a draxin study,
    not vertebrate bone-necrobiome evidence. The active decision and definition notes
    therefore provide materially incorrect publication support for the curated habitat
    interpretation.'
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E21
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native decision or definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native decision or definition row
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2486
  rule_id: 'docs/CURATION.md: inspected evidence must support the curated source interpretation'
  normalization_reason: An unrelated active scientific citation is a major support
    defect. Historical append-only events remain immutable.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T042055Z-avian-skeleton-citation-and-evidence-gap
    finding_id: F1
  disposition_reason: Both active citation notes replace the unrelated neurodevelopment
    PMID with bounded avian-bone context and explicitly preserve the causal-evidence
    gap. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete
    gate confirms the maintained application. No external issue closure or exhaustive
    mechanism coverage is claimed.
- finding_id: F20
  issue_key: gold-ab6354f42c-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The inspected avian-bone evidence does not support a selected microbial causal
    edge
  description: 'Historical proposal finding: The thesis provides environmental exposure
    and histomorphological observations interpreted as microbial bioerosion, but its
    selected specimens and mixed exposures do not establish an isolated microbial
    treatment-response contrast. The Davis paper was inspected only at abstract level.
    No graph is selected from this bounded evidence set. Current remaining work: Avian
    contextual references repair citation provenance, but no selected microbial intervention
    supports a graph.'
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  field_paths:
  - causal_graphs
  evidence_ids:
  - E21
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native decision or definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native decision or definition row
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A goal-specific evidence gap is a minor enrichment limitation,
    not a schema violation or proof that no suitable studies exist.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T042055Z-avian-skeleton-citation-and-evidence-gap
    finding_id: F2
- finding_id: F21
  issue_key: gold-2b005cd432-unsupported-divide-restriction
  category: identity
  severity: major
  status: resolved
  certainty: confirmed
  title: The exact study does not support the drainage-divide restriction
  description: 'Historical proposal finding: The retained definition and notes promote
    the older local ENVO annotation into a divide-only habitat identity. The inspected
    exact study describes a catchment-scale survey, and the current sample metadata
    do not identify a divide sampling position. This confirms an evidentiary overreach;
    it does not establish that every individual sample is off a divide. The reviewed
    private proposal replaces that restriction with a catchment-soil definition, but
    the finding remains open until the correction is applied and checked.'
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - label
  - definition
  - curation_history
  evidence_ids:
  - E22
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  rule_id: AGENTS.md#Semantic invariants
  normalization_reason: Materially unsupported identity restriction; major rather
    than a proven wholesale wrong-sample assignment.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
    finding_id: F1
  disposition_reason: Three authoritative rows restore catchment-soil scope using
    the exact East River study context, without replacing frozen observations or treating
    MIxS local context as identity. Applied corpus and site commits are 610f8c8 and
    3c42fa4. The actual complete gate confirms the maintained application. No external
    issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F22
  issue_key: gold-2b005cd432-owner-scope-and-causal-evidence-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Causal graph selection awaits supported owner scope
  description: 'Historical proposal finding: The current owner still lacks a graph.
    The private proposal now supplies a bounded experimental graph after correcting
    the habitat scope; application, actual history and complete applied gates remain
    pending.'
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - causal_graphs
  evidence_ids:
  - E22
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Future causal overlay after owner scope is resolved
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap with a prerequisite identity
    correction.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
    finding_id: F2
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. This graph uses the corrected catchment-soil meaning of the
    GOLD Watershed source concept. The identity evidence is the East River study Gs0149986,
    but the experimental example is a different catchment, Shatto Ditch in Indiana;
    no experiment on the GOLD study samples is claimed. The retained Watershed and
    Drainage basin source identifiers have overlapping habitat meanings pending native
    equivalence reconciliation. The studied source is constructed floodplain soil
    within the Shatto Ditch catchment, a specific example of the broader watershed
    soil material. Original Methods describe an agriculturally influenced drainage
    stream with more than 80% of its catchment in tile-drained row crops. This graph
    does not measure catchment-wide nitrogen removal or treat the whole drainage-basin
    landform as soil. Roley et al. tested surface soil from constructed lateral floodplains
    along Shatto Ditch, an agricultural headwater stream in Indiana. This graph selects
    the laboratory Dry versus stream-water addition comparison at base flow in Experiment
    2. It does not represent the observational before/during/after flood sequence
    as a randomized field intervention. Added unfiltered stream water changes several
    factors together, including moisture and nutrient supply; neither nitrate nor
    anoxia is isolated as the causal mediator. The endpoint is acetylene-block denitrification
    under the reported redox-optimized assay, not a directly measured field nitrogen-removal
    flux or natural nitrous-oxide emission. This is the same experiment represented
    in the existing drainage-basin-soil, riverside, riparian-zone and floodplain-soil
    graphs, not independent experimental replication. Applied corpus and site commits
    are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application.
    No external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F23
  issue_key: gold-2b005cd432-catchment-soil-native-equivalence-gap
  category: consistency
  severity: minor
  status: open
  certainty: confirmed
  title: The supported catchment meaning overlaps another retained source owner
  description: 'Historical proposal finding: The supported watershed-soil meaning
    overlaps habitatmech:GOLD.f3498a50c0 drainage-basin soil. The proposal explicitly
    preserves both source identifiers for provenance and does not claim they denote
    distinct habitat types. Native equivalence reconciliation remains unresolved;
    no fabricated narrower definition or unreviewed merge is used. Current remaining
    work: The catchment-soil meaning still overlaps drainage-basin soil. Preserve
    both source identifiers until an evidence-backed native equivalence decision is
    reviewed.'
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - identifier
  - definition
  evidence_ids:
  - E22
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  rule_id: docs/HARMONIZATION.md#Identity and merging
  normalization_reason: Explicit semantic duplication remaining after the bounded
    correction; no incorrect taxonomic or landform grounding is introduced.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
    finding_id: F3
- finding_id: F24
  issue_key: gold-1d9982b7bf-isolate-assay-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported interface-derived isolate assay remains unrepresented
  description: 'Historical proposal finding: The inspected original supports a bounded
    B_32 inoculum-preparation response, but the current owner has no maintained causal
    graph. The private proposal is not completion of the curation action.'
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  field_paths:
  - causal_graphs
  evidence_ids:
  - E23
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil_bedrock_interface.yaml
    role: Proposed owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not an invalid habitat identity
    or schema violation.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T053417Z-soilbedrock-isolate-silicon-release
    finding_id: F1
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. An experiment with an isolate from soil contacting basaltic
    bedrock. The reported inoculated preparation increases initial dissolved-silicon
    release relative to the abiotic preparation. This is a laboratory assay, not an
    in situ interface-weathering rate or a community-wide response. Applied corpus
    and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the
    maintained application. No external issue closure or exhaustive mechanism coverage
    is claimed.
- finding_id: F25
  issue_key: cryoconite-soil-definition-reference-mismatch
  category: provenance
  severity: major
  native_severity: major
  status: resolved
  certainty: confirmed
  title: Cryoconite-soil definition notes carry a medical PMID and mismatched methods
    DOI
  description: 'Historical proposal finding: The active citation notes pair an unrelated
    pregnancy insulin trial with a different phylogenetic-methods article. The private
    proposal withdraws this support while preserving the original definition row under
    a native retirement. This correction remains unapplied. The historical GOLD.69fe6ee47b
    source concept now resolves to the current ENVO:03000038 material owner; the previous
    generated record is retired.'
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.69fe6ee47b
  field_paths:
  - definition
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept citation and identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition and citation
  evidence_ids:
  - E24
  - E1
  - E2
  - E3
  - E4
  - E_source_continuity
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A confirmed bibliographic provenance defect, independent of
    the unresolved finer habitat interpretation.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2462
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T061743Z-cryoconite-material-identity-and-granulation
    finding_id: F1
  disposition_reason: The exact mapping retires the unsupported native definition
    and source-label exclusion through input_retirements; the former mismatched references
    remain historical provenance rather than active support. Applied corpus and site
    commits are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained
    application. No external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F26
  issue_key: cryoconite-soil-transition-zone-scope-gap
  category: identity
  severity: major
  native_severity: major
  status: resolved
  certainty: confirmed
  title: The maintained forefield-soil narrowing conflicts with positive source-material
    metadata
  description: 'Historical proposal finding: Current exact-path GOLD samples identify
    cryoconite-hole sediment and supraglacial material, rather than requiring forefield
    transfer into nascent soils. Ground this source concept to ENVO:03000038 through
    the reviewed native lifecycle, retaining frozen counts and provenance. The private
    proposal leaves neighboring source concepts separate. The historical GOLD.69fe6ee47b
    source concept now resolves to the current ENVO:03000038 material owner; the previous
    generated record is retired.'
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.69fe6ee47b
  field_paths:
  - label
  - definition
  - parent_habitats
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept citation and identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept definition and citation
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Definition-dependent source-label scope
  evidence_ids:
  - E24
  - E1
  - E2
  - E3
  - E4
  - E_source_continuity
  rule_id: docs/CURATION.md; docs/HARMONIZATION.md
  normalization_reason: Positive source metadata now supports a material-identity
    correction. This does not imply that all cryoconite deposits are exhaustively
    sampled or that forefield habitats cannot exist.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2462
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T061743Z-cryoconite-material-identity-and-granulation
    finding_id: F2
  disposition_reason: Positive source-material metadata supports exact ENVO:03000038
    grounding. The unsupported forefield-soil restriction and GOLD soil parent are
    removed; the source attestation is retained and neighboring owners remain separate.
    Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate
    confirms the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
- finding_id: F27
  issue_key: cryoconite-deposit-mineral-assay-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported mineral-addition assay remains unrepresented
  description: 'Historical proposal finding: The corrected material owner can carry
    the inspected cryoconite-derived incubation response. The private candidate is
    not a maintained graph or completion credit. The historical GOLD.69fe6ee47b source
    concept now resolves to the current ENVO:03000038 material owner; the previous
    generated record is retired.'
  target_ids:
  - ENVO:03000038
  - habitatmech:GOLD.69fe6ee47b
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite_deposit.yaml
    role: Proposed canonical-owner experimental graph
  evidence_ids:
  - E24
  - E1
  - E2
  - E3
  - E4
  - E_source_continuity
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment after the identity correction, with
    no inference of a molecular mediator.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T061743Z-cryoconite-material-identity-and-granulation
    finding_id: F3
  disposition_reason: The selected graph is now maintained with its original experimental
    and endpoint limits. A six-month laboratory experiment with four Arctic cryoconite-derived
    cyanobacterial isolates. The treatment response concerns granule formation in
    cultures supplied with fine mineral particles compared with water-only cultures.
    It does not measure glacier melting, nitrogen transformations, or the separate
    causal contribution of EPS or any particular gene. Applied corpus and site commits
    are 610f8c8 and 3c42fa4. The actual complete gate confirms the maintained application.
    No external issue closure or exhaustive mechanism coverage is claimed.
- finding_id: F28
  issue_key: gold-16ef0500e1-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Both active definition notes cite unrelated publications
  description: 'Historical proposal finding: The maintained notes cite a surgical
    case report and a clinical fungal-resistance study as support for lakeshore upland
    soil. Neither publication supplies that evidence, and the PMID and DOI do not
    form a matched citation.'
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E25
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2420
  rule_id: 'docs/CURATION.md: evidence must support the curated source interpretation'
  normalization_reason: Materially unrelated active evidence is a major defect. Existing
    append-only historical events must remain immutable.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T073858Z-lakeshore-upland-context-repair-proposal
    finding_id: F1
  disposition_reason: Both active notes withdraw the unrelated surgical and fungal-resistance
    citations and use the inspected lakeshore-upland context with explicit source-membership
    limits. Applied corpus and site commits are 610f8c8 and 3c42fa4. The actual complete
    gate confirms the maintained application. No external issue closure or exhaustive
    mechanism coverage is claimed.
- finding_id: F29
  issue_key: gold-16ef0500e1-bounded-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A source-matched experimental graph remains unsupported by the inspected
    evidence
  description: 'Historical proposal finding: No graph is selected from the inspected
    leads because full experimental methods, exact habitat match or a controlled treatment
    contrast remain unestablished. This concerns the present evidence set, not absence
    of all suitable studies. Current remaining work: The narrowed definition removes
    unsupported restrictions; inspected context evidence does not establish a selected
    causal experiment.'
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  field_paths:
  - causal_graphs
  evidence_ids:
  - E25
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2420
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; an empty graph is not itself
    a schema defect.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T073858Z-lakeshore-upland-context-repair-proposal
    finding_id: F2
- finding_id: F30
  issue_key: gold-16ef0500e1-unestablished-drainage-waterline-definition
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: The definition adds unestablished drainage and immediate-waterline restrictions
  description: 'Historical proposal finding: The exact GOLD path supplies lakeshore
    upland soil but no drainage class or fixed proximity to the waterline. The unrelated
    active references cannot support the extra requirements. The inspected contextual
    study does not establish those restrictions for the source-wide owner. This finding
    concerns unsupported universality, not proof that all relevant soils are poorly
    drained or distant from water.'
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  field_paths:
  - definition
  evidence_ids:
  - E25
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  rule_id: 'docs/CURATION.md: native definitions preserve source extension and inspected
    evidence'
  normalization_reason: Defining restrictions change the owner extension; their correction
    requires maintained-input curation, not a mechanistic inference.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T073858Z-lakeshore-upland-context-repair-proposal
    finding_id: F3
  disposition_reason: The maintained definition now states lakeshore upland soil without
    asserting a universal drainage class or immediate waterline proximity. Applied
    corpus and site commits are 610f8c8 and 3c42fa4. The actual complete gate confirms
    the maintained application. No external issue closure or exhaustive mechanism
    coverage is claimed.
assessments:
- assessment_id: A1
  area: graph
  topic: 'bar: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000167
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E14
  summary: A field injection in a lateral gravel bar in Drift Creek, Oregon, increases
    the nitrogen-15 enrichment of dissolved nitrogen gas in connected hyporheic wells.
    The response is measured during a sodium-acetate and bromide co-injection while
    labelled nitrate tracing continues. It supports enhanced nitrate-derived nitrogen-gas
    production in this experiment without assigning an independent effect to each
    treatment component or a universal bar process.
- assessment_id: A2
  area: graph
  topic: 'sinkhole: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000195
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E11
  summary: A three-hour light-versus-dark tracer experiment on red pinnacle mat samples
    from Little Salt Spring, Florida, provides a biological example within a submerged
    sinkhole. The response concerns the sampled mat assemblage, not all sinkholes,
    a specific microbial taxon, or ancient atmospheric oxygenation. Triplicate incubations
    do not establish replication across independent sinkholes.
- assessment_id: A3
  area: graph
  topic: 'sea coast: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000303
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E15
  summary: A laboratory experiment with sandy beach seepage-face sediment from Sanggou
    Bay, China, measures increased dissolved oxygen consumption after glucose addition
    under oxygen-saturated inflow conditions. The sampled sediment provides an example
    within a sea coast. The result is a measured reactor response, without assigning
    a unique microbial pathway or extrapolating the response to every coastal habitat.
- assessment_id: A4
  area: graph
  topic: 'vadose zone: applied scope'
  outcome: supported
  target_ids:
  - ENVO:00000328
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E17
  summary: A Hanford sediment experiment compares methanol addition with no added
    substrate. The selected response is qualitative dye reduction in duplicate tubes
    at 4 percent volumetric water content after 19 days. It does not establish a contaminant-removal
    rate or an exclusively biological mechanism.
- assessment_id: A5
  area: graph
  topic: 'mud: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000001
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E26
  summary: A laboratory example using fluid mud from the Aiqigou (AQG) and Dushanzi
    (DSZ) mud volcanoes in the Junggar Basin. The selected contrast is sodium sulfate
    addition versus no added electron acceptor after anoxic preincubation. The measured
    response is carbon-13-labelled carbon dioxide accumulation with labelled methane
    supplied. Mud material retains its identity; the mud-volcano landform is the collection
    setting. The graph does not establish a particular microbial partner, enzyme or
    gene as the mediator, or a universal response across mud habitats.
- assessment_id: A6
  area: graph
  topic: 'silt: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000016
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E16
  summary: A laboratory experiment with silt collected from a foundation pit in Bozhou,
    China, compares a bacterial culture preparation with blank medium during cementation
    treatment. At the selected 0.1 percent lead loading, treated specimens have greater
    reported unconfined compressive strength. This is a bounded whole-preparation
    comparison with incomplete replication reporting, not a resolved biochemical pathway
    or a universal silt response.
- assessment_id: A7
  area: graph
  topic: 'agricultural waste material: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01000371
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E9
  summary: A laboratory example using pooled fresh dairy-cattle feces as an agricultural
    waste material. Commercial quebracho condensed-tannin extract was added at the
    reported 4% volume/volume dose and compared with no added tannin during a 14-day
    incubation at 39 degrees Celsius. The response is cumulative methane emission
    from the manure chambers. Three chambers per treatment represent replication within
    one pooled manure batch, not independent cattle or farms. The experiment does
    not identify a purified tannin molecule, microbial taxon or protein as the mediator,
    or establish a response for all agricultural wastes.
- assessment_id: A8
  area: graph
  topic: 'glacier snout: applied scope'
  outcome: supported
  target_ids:
  - ENVO:01001529
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E18
  summary: Glacier ice collected at the terminus of John Evans Glacier in May 1997
    was stored frozen and used in the 1998-1999 laboratory experiments. Replacing
    part of its meltwater with dilute R2A medium increased the fraction of added acetate
    radiolabel recovered as carbon dioxide after a shared freezing and thawing incubation.
    This example concerns the prepared ice-derived sample, with no claim of field
    respiration rates or a response shared by all glacier snouts.
- assessment_id: A9
  area: graph
  topic: 'cryoconite deposit: applied scope'
  outcome: supported
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E24
  summary: A six-month laboratory experiment with four Arctic cryoconite-derived cyanobacterial
    isolates. The treatment response concerns granule formation in cultures supplied
    with fine mineral particles compared with water-only cultures. It does not measure
    glacier melting, nitrogen transformations, or the separate causal contribution
    of EPS or any particular gene.
- assessment_id: A10
  area: graph
  topic: 'marine lake: applied scope'
  outcome: supported
  target_ids:
  - ENVO:03600041
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E13
  summary: A surface-water bottle experiment in Ongeim'l Tketau, Palau, measures the
    response to a combined nutrient amendment. Oxygen consumption increases in dark
    bottles, while net oxygen production decreases in light bottles. These are separate
    measured community endpoints. The result does not identify a microbial mediator
    or describe every marine lake.
- assessment_id: A11
  area: graph
  topic: 'wetland-upland transition salt marsh soil: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0bf8cdd127
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E19
  summary: Wilson and Megonigal measured nitrogen-15 nitrate conversion in anaerobic
    soil incubations. This graph selects September 2022 Goodwin Islands transition-zone
    cores between maritime upland forest and a saline tidal marsh. The original site
    description and the reserve authority support this salt-marsh/upland boundary
    example. The same three cores are represented in the broader wetland-upland transition-soil
    graph; these are not independent evidence or additional replicates. Duplicate
    analytical subsamples per core are not six habitat replicates. Product labeling
    supports nitrogen transfer under the assay conditions; observational differences
    among zones do not isolate salinity, flooding, sulfide or organic-matter effects.
- assessment_id: A12
  area: graph
  topic: 'deep terrestrial subsurface environment: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.151ba43519
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E12
  summary: A laboratory comparison uses fracture fluid sampled at 967 m depth in the
    Outokumpu continental crystalline bedrock. The day-68 endpoint is measured 16S
    rRNA gene-copy concentration, not live-cell abundance, gene expression or a sulfate-reduction
    rate. The complete salt amendment is compared under a shared hydrogen/carbon-dioxide
    headspace. The sampled fluid is a component of the deep terrestrial subsurface
    environmental system; the experiment does not characterize every deep aquifer
    or reproduce native pressure and substrate conditions.
- assessment_id: A13
  area: graph
  topic: 'lakeshore upland zone soil: applied scope'
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E25
  summary: The citation or definition repair is applied, but no selected causal experiment
    supports a graph for this owner. Its causal-evidence finding remains open.
- assessment_id: A14
  area: graph
  topic: 'soil-bedrock interface: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E23
  summary: An experiment with an isolate from soil contacting basaltic bedrock. The
    reported inoculated preparation increases initial dissolved-silicon release relative
    to the abiotic preparation. This is a laboratory assay, not an in situ interface-weathering
    rate or a community-wide response.
- assessment_id: A15
  area: graph
  topic: 'watershed soil: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E22
  summary: This graph uses the corrected catchment-soil meaning of the GOLD Watershed
    source concept. The identity evidence is the East River study Gs0149986, but the
    experimental example is a different catchment, Shatto Ditch in Indiana; no experiment
    on the GOLD study samples is claimed. The retained Watershed and Drainage basin
    source identifiers have overlapping habitat meanings pending native equivalence
    reconciliation. The studied source is constructed floodplain soil within the Shatto
    Ditch catchment, a specific example of the broader watershed soil material. Original
    Methods describe an agriculturally influenced drainage stream with more than 80%
    of its catchment in tile-drained row crops. This graph does not measure catchment-wide
    nitrogen removal or treat the whole drainage-basin landform as soil. Roley et
    al. tested surface soil from constructed lateral floodplains along Shatto Ditch,
    an agricultural headwater stream in Indiana. This graph selects the laboratory
    Dry versus stream-water addition comparison at base flow in Experiment 2. It does
    not represent the observational before/during/after flood sequence as a randomized
    field intervention. Added unfiltered stream water changes several factors together,
    including moisture and nutrient supply; neither nitrate nor anoxia is isolated
    as the causal mediator. The endpoint is acetylene-block denitrification under
    the reported redox-optimized assay, not a directly measured field nitrogen-removal
    flux or natural nitrous-oxide emission. This is the same experiment represented
    in the existing drainage-basin-soil, riverside, riparian-zone and floodplain-soil
    graphs, not independent experimental replication.
- assessment_id: A16
  area: graph
  topic: 'salt mine soil: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E20
  summary: A culture-collection isolate originally obtained from salt-mine tunnel-wall
    soil is compared under two laboratory cultivation regimes. For DSM 26770, replacing
    the recommended marine-broth regime with LB containing 2 percent NaCl lowers the
    reported maximum optical density. This graph concerns a soil-derived isolate in
    broth, not an experiment on intact salt-mine soil or a response shared by its
    microbial community.
- assessment_id: A17
  area: graph
  topic: 'skeletonized avian remains: applied scope'
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E21
  summary: The citation or definition repair is applied, but no selected causal experiment
    supports a graph for this owner. Its causal-evidence finding remains open.
- assessment_id: A18
  area: graph
  topic: 'mine drainage-associated environmental material: applied scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.acc3f2cd61
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E10
  summary: Sediment and water from Filon Centro and Guadiana pit lakes provide a laboratory
    example of mine drainage-associated material. Comparisons use the FC18, FC0 and
    GU0 samples, each with one amended and one unamended column. The two Filon Centro
    samples are depths of the same lake. The observed response has no within-source
    treatment replication and does not establish a universal remediation effect or
    a specific microbial mediator.
- assessment_id: A19
  area: provenance
  topic: Cryoconite source-concept continuity across generated-owner migration
  outcome: supported
  target_ids:
  - habitatmech:GOLD.69fe6ee47b
  evidence_ids:
  - E_source_continuity
  - E1
  - E2
  - E3
  - E4
  - E24
  summary: The exact GOLD source row and retained retirement evidence establish continuity
    to the current ENVO material. Definition-reference, habitat-scope and experimental-graph
    findings are assessed for the original source identity as well as the generated
    owner. No deleted file is claimed current and no additional habitat or source
    count is created.
- assessment_id: A20
  area: evidence
  topic: 'Avian remains: applied citation repair'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  evidence_ids:
  - E_metadata_repairs
  - E1
  - E2
  - E4
  - E21
  summary: Both active notes now explicitly reject the unrelated neurodevelopment
    PMID as support and preserve the inspected avian-bone contextual sources with
    their observational limits. The citation repair is supported; the separate microbial
    causal-evidence gap remains open and its graph assessment remains unknown.
- assessment_id: A21
  area: scope
  topic: 'Lakeshore upland soil: applied citation and definition repair'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  evidence_ids:
  - E_metadata_repairs
  - E1
  - E2
  - E4
  - E25
  summary: Both active notes withdraw the unrelated publications, and the current
    definition retains lakeshore-upland soil without an unsupported drainage class
    or immediate-waterline restriction. The inspected context is not assigned to the
    original GOLD specimens. These metadata repairs are supported; the separate owner-specific
    causal-evidence gap remains open.
actions:
- action_id: A1
  description: Typed ontology-synonym extraction and the exact shared finding remain
    unrepaired; a graph does not change alias scope.
  finding_ids:
  - F3
  target_ids:
  - ENVO:01000371
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained owner of a proposed evidence-backed correction
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained owner of a proposed evidence-backed correction
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
- action_id: A2
  description: The parent correction does not repair the retained basin, cenote and
    sink exact aliases; preserve the earlier typed-scope finding.
  finding_ids:
  - F5
  target_ids:
  - ENVO:00000195
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Maintained owner of the exact finding; never patch generated YAML
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
- action_id: A3
  description: The bar graph leaves its related/broader ontology aliases unchanged;
    shared extraction repair remains required.
  finding_ids:
  - F10
  target_ids:
  - ENVO:00000167
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
- action_id: A4
  description: Avian contextual references repair citation provenance, but no selected
    microbial intervention supports a graph.
  finding_ids:
  - F20
  target_ids:
  - habitatmech:GOLD.ab6354f42c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native decision or definition row
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native decision or definition row
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
- action_id: A5
  description: The catchment-soil meaning still overlaps drainage-basin soil. Preserve
    both source identifiers until an evidence-backed native equivalence decision is
    reviewed.
  finding_ids:
  - F23
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
- action_id: A6
  description: The narrowed definition removes unsupported restrictions; inspected
    context evidence does not establish a selected causal experiment.
  finding_ids:
  - F29
  target_ids:
  - habitatmech:GOLD.16ef0500e1
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  acceptance_checks:
  - Resolve the exact remaining finding using authoritative inputs and source-matched
    evidence.
  - Preserve source units, generated-file boundaries and review lineage.
limitations:
- Same-agent bounded follow-up; no independent peer review or exhaustive mechanism
  coverage.
- Original source reading and registration status belong to the linked predecessor
  reviews. No new acquisition or upload occurred.
- Contextual habitat-to-experiment edges do not establish causality. Preparation-level
  responses do not isolate molecular mediators.
- Repeated placement of one experiment is shared evidence, not independent replication;
  assay endpoints are not universal field rates.
- Three synonym-scope findings, two causal-evidence gaps and the watershed native-equivalence
  issue remain open.
- The historical cryoconite source is a separate exact-row review target alongside
  the current ENVO material owner. Nineteen review targets represent eighteen generated
  habitats; no extinct generated file is treated as current.
- Roley 2012, PNNL-28055 and Wejnerowski 2023 remain local under existing source restrictions.
- No external issue state is freshly checked or closed; no branch or pull request
  is merged.
links:
- reviews/structured/20261212T004852Z-agricultural-waste-manure-extract-response/review.yaml
- reviews/structured/20261212T010311Z-mine-drainage-material-glycerol-response/review.yaml
- reviews/structured/20261212T012417Z-sinkhole-mat-tracer-and-parent-proposal/review.yaml
- reviews/structured/20261212T014454Z-deep-subsurface-citations-and-marker-response/review.yaml
- reviews/structured/20261212T015153Z-marine-lake-nutrient-oxygen-response/review.yaml
- reviews/structured/20261212T021311Z-bar-hyporheic-tracer-response/review.yaml
- reviews/structured/20261212T022453Z-sea-coast-sediment-oxygen-response/review.yaml
- reviews/structured/20261212T023504Z-silt-culture-preparation-strength-response/review.yaml
- reviews/structured/20261212T025635Z-vadose-zone-methanol-indicator-response/review.yaml
- reviews/structured/20261212T032852Z-glacier-snout-ice-tracer-and-parent/review.yaml
- reviews/structured/20261212T034420Z-saltmarsh-transition-soil-nitrate-tracers/review.yaml
- reviews/structured/20261212T040249Z-saltmine-soil-isolate-medium-response/review.yaml
- reviews/structured/20261212T042055Z-avian-skeleton-citation-and-evidence-gap/review.yaml
- reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
- reviews/structured/20261212T053417Z-soilbedrock-isolate-silicon-release/review.yaml
- reviews/structured/20261212T061743Z-cryoconite-material-identity-and-granulation/review.yaml
- reviews/structured/20261212T073858Z-lakeshore-upland-context-repair-proposal/review.yaml
- reviews/structured/20261212T000511Z-mud-material-sulfate-tracer-response/review.yaml
```
