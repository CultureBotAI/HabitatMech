# Twenty-four habitat owners: applied graphs, endpoints and bounded identity repairs

- Review: 20261213T121918Z-twenty-four-owners-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T07:16:36Z
- Finished UTC: 2026-12-13T12:19:18Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Thirteen new graphs and ten graph improvements are applied across twenty-three owners; a twenty-fourth owner receives citation-note cleanup. Eight proposal findings are resolved locally and twelve remain open. All 3194 other records remain byte-identical. This bounded application does not complete the wider corpus goal.

## Scope And Provenance

Application fidelity and scientific scope of the exact twenty-four-owner committed batch.

Selection: The twenty-four records in the reviewed application plan, with all eighteen predecessor proposals and twenty selected finding heads.
Coverage: partial; 24 reviewed / 24 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002138 | data/habitats/other/beach_sand.yaml | generated | beach sand |
| habitatmech:GOLD.04d1069c2d | data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml | generated | wetland-upland transition freshwater marsh soil |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |
| habitatmech:GOLD.398aeb6c37 | data/habitats/engineered/dust.yaml | generated | indoor dust |
| habitatmech:GOLD.0fd615b360 | data/habitats/engineered/human_waste.yaml | generated | human solid excreta waste |
| ENVO:00000114 | data/habitats/terrestrial/agricultural_field.yaml | generated | agricultural field |
| ENVO:01001206 | data/habitats/other/grassland_ecosystem.yaml | generated | grassland ecosystem |
| ENVO:00000109 | data/habitats/terrestrial/woodland_area.yaml | generated | woodland area |
| ENVO:00000261 | data/habitats/terrestrial/savanna.yaml | generated | savanna |
| ENVO:00000097 | data/habitats/terrestrial/desert_area.yaml | generated | desert area |
| ENVO:00000255 | data/habitats/terrestrial/flood_plain.yaml | generated | flood plain |
| ENVO:00002191 | data/habitats/other/animal_litter.yaml | generated | animal litter |
| ENVO:00003860 | data/habitats/other/pig_manure.yaml | generated | pig manure |
| ENVO:00003031 | data/habitats/other/animal_manure.yaml | generated | animal manure |
| ENVO:01001357 | data/habitats/terrestrial/desert.yaml | generated | desert |
| ENVO:00005800 | data/habitats/terrestrial/desert_sand.yaml | generated | desert sand |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |
| ENVO:00005749 | data/habitats/terrestrial/farm_soil.yaml | generated | farm soil |
| habitatmech:GOLD.452b64e218 | data/habitats/terrestrial/bulk_soil__0af1a50e.yaml | generated | temperate forest bulk soil |
| habitatmech:GOLD.bcf29a5536 | data/habitats/terrestrial/bulk_soil__865abf7b.yaml | generated | forest bulk soil |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |
| habitatmech:GOLD.ef5c9d42f2 | data/habitats/terrestrial/tree_plantation.yaml | generated | tree plantation soil |
| habitatmech:GOLD.fd21f91e1f | data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml | generated | boreal forest soil B horizon |
| habitatmech:GOLD.331b32cbb4 | data/habitats/terrestrial/biofilm__b8c0edc9.yaml | generated | soil biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete committed quality gate | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual complete gate at 5536409ae824f2227103baaea1b50b56f1b974e0; terminal result and log hash verified. |
| records: strict | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 e105d4a2af99a8db28a68b8fc17a07325d34cc9d9c4d8d82434dd551d58b58e6. This technical result is not a scientific coverage assertion. |
| records: reproduction | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae. This technical result is not a scientific coverage assertion. |
| records: floor | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. This technical result is not a scientific coverage assertion. |
| evidence: evidence | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 7bb3e3155106a5f1c0d8e0ca1802ca74bc0a7cefc7cb8ddf65aacbec67a3fe82. This technical result is not a scientific coverage assertion. |
| ontology: ontology | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 9404bb801d8ac8117a4d9a002e3e204436baea7f0e5d9d1aa62ac6f8e31ac5f6. This technical result is not a scientific coverage assertion. |
| products: stats | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c. This technical result is not a scientific coverage assertion. |
| products: terms | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0. This technical result is not a scientific coverage assertion. |
| products: map-inputs | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 066e6a752729428526bf96285da3d101250f1d293ae8993b8c1d4434a46f64b3. This technical result is not a scientific coverage assertion. |
| products: map-inspect | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 3e74f43053b28f398403f02f1e58230fe545bd931cd52da0d323009df8ac11a8. This technical result is not a scientific coverage assertion. |
| products: map-embed | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 c653010f30027bcbcb36f8e6b785079226a0223fe40125e5059bc74644f84c81. This technical result is not a scientific coverage assertion. |
| products: map-project | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 66d88df4b98e50ce22bdfaaca791cd88e114920f77e78a8951c0ebce0b03adbe. This technical result is not a scientific coverage assertion. |
| products: map-check | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 708fe7d32e833691a4a04937e18da88e03664e4f63926dc7f688e58a5e157fe5. This technical result is not a scientific coverage assertion. |
| products: redirects | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab. This technical result is not a scientific coverage assertion. |
| products: render | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5. This technical result is not a scientific coverage assertion. |
| products: redirect-check | passed | True | ENVO:00002138, habitatmech:GOLD.04d1069c2d, habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.398aeb6c37, habitatmech:GOLD.0fd615b360, ENVO:00000114, ENVO:01001206, ENVO:00000109, ENVO:00000261, ENVO:00000097, ENVO:00000255, ENVO:00002191, ENVO:00003860, ENVO:00003031, ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930, ENVO:00005749, habitatmech:GOLD.452b64e218, habitatmech:GOLD.bcf29a5536, habitatmech:GOLD.fa541933af, habitatmech:GOLD.ef5c9d42f2, habitatmech:GOLD.fd21f91e1f, habitatmech:GOLD.331b32cbb4 | Actual applied check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb. This technical result is not a scientific coverage assertion. |
| regression: dust-tests | passed | True | habitatmech:GOLD.398aeb6c37 | Actual applied check; log SHA-256 015c4ab8e885720977091dd2f6a92fa28d092bad58bfa9f339d422941625a563. This technical result is not a scientific coverage assertion. |
| regression: dust-lint | passed | True | habitatmech:GOLD.398aeb6c37 | Actual applied check; log SHA-256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. This technical result is not a scientific coverage assertion. |

## Scientific And Domain Assessments

### beach sand: applied evidence scope

graph: supported. Targets: ENVO:00002138.

Unseeded Lovers Point sand columns at 20 C in darkness; the selected response concerns days 10–21 after the first wetting sequence. Complete seawater treatment does not isolate moisture from nutrient effects.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1128/AEM.02278-08. Shared study placements are not independent replication, and no universal habitat response is inferred.

### wetland-upland transition freshwater marsh soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.04d1069c2d.

Old Woman Creek freshwater wetland-upland edge soil from one homogenized pit, sampled at approximately 30 cm depth. Triplicate slurries were incubated for 21 days in darkness at 19–21 C. Replication was within this collected soil, not across field sites.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1371/journal.pone.0316341. Shared study placements are not independent replication, and no universal habitat response is inferred.

### unclassified riparian soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.0a25c948fa.

A bounded example of the nominal riparian-soil material: constructed streamside floodplain soil at Shatto Ditch, Indiana. This is not an experiment on the GOLD specimens and does not characterize pond microbial mats assigned to the same source node in a later snapshot. The same Roley experiment is represented for other applicable habitat records, not independent replication.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1029/2012JG001950. Shared study placements are not independent replication, and no universal habitat response is inferred.

### indoor dust: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.398aeb6c37.

A laboratory example using indoor dust from an International Space Station housekeeping vacuum bag after return to Earth. It does not characterize every GOLD assignment, establish the identity of those specimens, or measure growth aboard the spacecraft.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1186/s40168-024-01864-3. Shared study placements are not independent replication, and no universal habitat response is inferred.

### human solid excreta waste: applied evidence scope

evidence: supported. Targets: habitatmech:GOLD.0fd615b360.

Both maintained human-waste rows withdraw unrelated citation support. No graph or replacement source-wide definition claim is introduced.

The fecal-only interpretation and night-soil equivalence remain provisional and are assessed as unresolved below.

### agricultural field: applied evidence scope

graph: supported. Targets: ENVO:00000114.

A randomized field experiment at Gatton, Queensland, during September 2013 to September 2014, on a black Vertisol. Green beans, a sorghum catch crop, broccoli and lettuce were grown in succession. These responses describe this field and management regimen; annual N2O emissions did not differ significantly between treatments.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1038/srep43677. Shared study placements are not independent replication, and no universal habitat response is inferred.

### grassland ecosystem: applied evidence scope

graph: supported. Targets: ENVO:01001206.

A field example from a fenced, unmanaged grassland on the Chinese Loess Plateau after revegetation and secondary succession. Five exposed and five control plots were studied during 2015-2017. The protocol changes the microclimate together; it does not isolate temperature from drying or other chamber effects, establish a climax biome, or identify the original BacDive specimens.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1002/ece3.6862. Shared study placements are not independent replication, and no universal habitat response is inferred.

### woodland area: applied evidence scope

graph: supported. Targets: ENVO:00000109.

A bounded laboratory example using organic-horizon material from a Picea abies forest in the Bohemian Forest. This tree-covered field source falls within the broader woodland-area owner. Four nearby field sites were pooled before the incubation; three laboratory replicates per harvest do not constitute four independent field treatments. The graph describes isotope fate in the prepared soil material, not the original PREGO specimens or a rate for every woodland.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1111/j.1574-6941.2012.01343.x. Shared study placements are not independent replication, and no universal habitat response is inferred.

### savanna: applied evidence scope

graph: supported. Targets: ENVO:00000261.

A bounded laboratory example using three contrasting soils from tropical savanna ecosystems in Queensland, Australia. The experiment compares juvenile-rat burial with soil disturbed to simulate burial. It does not assign savanna vegetation, identify the original PREGO specimen, or separate soil-borne from cadaver-borne microbial contributions. The source's extracted primary text was inspected; original figure images were unavailable.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1016/j.apsoil.2008.03.010. Shared study placements are not independent replication, and no universal habitat response is inferred.

### desert area: applied evidence scope

graph: supported. Targets: ENVO:00000097.

A laboratory example from the 0-10 cm soil compartment beneath creosote shrubs at Pinto Basin, site D in southern California. The source describes desert soils at an arid site with mean annual precipitation of 101 mm; Supplementary Table S1 identifies gravelly sand, Thermic Typic Haplargids, Cajon-Friedliver Complex. This supports an example within a desert area, without equating the area with its landform or sampled material. The same experiment also appears under separate desert, desert-sand and desert-soil owners; these views are not independent studies or replications. The graph does not assert that all desert areas have the measured response.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:38055826. Shared study placements are not independent replication, and no universal habitat response is inferred.

### flood plain: applied evidence scope

graph: supported. Targets: ENVO:00000255.

Soil from constructed lateral floodplains at Shatto Ditch, Indiana, supplies an experimental example within an area subject to periodic flooding. The flood-plain region retains its identity; the experiment tests its sampled soil component. Experiment 2 compares added unfiltered stream water with no surface-water addition at base flow. Its response is the operational acetylene-block denitrification assay. Water addition changes moisture, nutrient supply and potentially introduced organisms together, so the graph does not isolate a mediator. The observed flood sequence is separate from this laboratory comparison. The experiment is also represented under floodplain-soil, riverside, riparian and catchment-soil owners; these graph placements are shared evidence rather than independent replication.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1029/2012JG001950. Shared study placements are not independent replication, and no universal habitat response is inferred.

### animal litter: applied evidence scope

graph: supported. Targets: ENVO:00002191.

A bounded animal-litter example using mixed, de-caked sawdust bedding from one Kentucky broiler house before its fifth flock. Triplicate containers per treatment were incubated at 25 C. Reuse of the poultry-litter experiment is not independent replication or evidence for every animal-bedding material.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.2134/jeq2008.0024. Shared study placements are not independent replication, and no universal habitat response is inferred.

### pig manure: applied evidence scope

graph: supported. Targets: ENVO:00003860.

A bounded example of pig manure. Residual slurry was scraped from a finishing-pig facility in Foulum, Denmark, held at 5 C, then homogenized. Experiment B used 500 g per one-litre flask and triplicate flasks per treatment, with wet air supplied to the headspaces at 1.3 L/min for two weeks. Initial acidification was to pH 5.5; pH subsequently rose to about 5.75. No daily slurry additions or weekly removal occurred in this experiment. Reuse of this study across habitat owners is not independent replication or evidence for every manure material.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1371/journal.pone.0267693. Shared study placements are not independent replication, and no universal habitat response is inferred.

### animal manure: applied evidence scope

graph: supported. Targets: ENVO:00003031.

A bounded example of animal manure. Residual slurry was scraped from a finishing-pig facility in Foulum, Denmark, held at 5 C, then homogenized. Experiment B used 500 g per one-litre flask and triplicate flasks per treatment, with wet air supplied to the headspaces at 1.3 L/min for two weeks. Initial acidification was to pH 5.5; pH subsequently rose to about 5.75. No daily slurry additions or weekly removal occurred in this experiment. Reuse of this study across habitat owners is not independent replication or evidence for every manure material.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.1371/journal.pone.0267693. Shared study placements are not independent replication, and no universal habitat response is inferred.

### desert: applied evidence scope

graph: supported. Targets: ENVO:01001357.

Krichels et al. tested gravelly sand collected beneath creosote shrubs at the Pinto Basin desert site in southern California. Eight soil samples were each split into control and chloroform-treated microcosms before wetting with labeled nitrate. The graph records treatment effects and tracer conversion in this soil compartment, not a universal property of every desert or sand habitat. The same experiment is contextualized under the separate desert-landform and desert-sand records; these are not independent studies or replications.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:38055826. Shared study placements are not independent replication, and no universal habitat response is inferred.

### desert sand: applied evidence scope

graph: supported. Targets: ENVO:00005800.

Krichels et al. tested gravelly sand collected beneath creosote shrubs at the Pinto Basin desert site in southern California. Eight soil samples were each split into control and chloroform-treated microcosms before wetting with labeled nitrate. The graph records treatment effects and tracer conversion in this soil compartment, not a universal property of every desert or sand habitat. The same experiment is contextualized under the separate desert-landform and desert-sand records; these are not independent studies or replications.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:38055826. Shared study placements are not independent replication, and no universal habitat response is inferred.

### desert soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.e2cd238930.

Krichels et al. tested gravelly sand collected beneath creosote shrubs at the Pinto Basin desert site in southern California. Eight soil samples were each split into control and chloroform-treated microcosms before wetting with labeled nitrate. The graph records treatment effects and tracer conversion in this soil compartment, not a universal property of every desert or sand habitat. The same experiment is contextualized under the separate desert-landform, desert-sand and desert-soil records; these are not independent studies or replications. This owner denotes soil material in a desert environment. The selected gravelly-sand soil is an example within that scope; the material record is not equated with the desert landform.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:38055826. Shared study placements are not independent replication, and no universal habitat response is inferred.

### farm soil: applied evidence scope

graph: supported. Targets: ENVO:00005749.

Jia and Conrad 2009 collected soil from maize plots near Giessen, Germany, where maize, wheat and barley were rotated annually. This graph selects the 40-50 cm soil layer and 28-day NH4HCO3-fed incubation, not the separate surface-soil stable-isotope-probing experiment. Soil was homogenized and sieved at 1 mm. Five grams dry-weight equivalent were incubated in 60 ml serum bottles at 25 degrees C in darkness and 60% maximum water-holding capacity. Following one day of preincubation at approximately 48% water-holding capacity with or without 100 Pa acetylene, NH4HCO3 solution supplied a nominal 100 micrograms ammonium-N per gram dry soil. Headspaces were flushed weekly with synthetic air, water loss was replaced and stated treatments were renewed. The selected contrast is acetylene present versus absent under the same ammonium-fed conditions. Three incubation replicates supplied each chemical assay; molecular samples were pooled across replicates and their qPCR repeats are not independent biological replication. At day 28, acetylene-treated samples had less KCl-extractable nitrate-N and more extractable ammonium-N than untreated controls. These are soil nitrogen pools, not gross nitrification rates, nitrogen leaching or gas fluxes. The graph does not infer the contribution of a particular taxon, amoA copy number or an isolated enzyme-inhibition mechanism from this contrast. This cropped-soil case meets the broad farm-soil class; representation of the same paper in agricultural soil does not constitute independent replication.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:19236445. Shared study placements are not independent replication, and no universal habitat response is inferred.

### temperate forest bulk soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.452b64e218.

Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation in the warm-temperate Xuzhou region of China. Forest gaps were established in May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or 12 m) and three closed-canopy control plots separated by at least 100 m. Felling was accompanied by removal of plant debris around the gaps. This graph retains the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre, at the boundary and beyond the opening; they were not three positions inside the gap. Five cores were composited at each station. Soil material from 0-20 cm was sampled after undecomposed litter removal; fine roots and soil within 2 mm of roots were separated from the remaining bulk soil, which was then sieved at 2 mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction, using a carbon conversion factor of 0.45. The same study is represented for the generic and temperate source-qualified forest bulk-soil records; those graph applications are not independent experimental replication. This scoped experimental response does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism, taxon-specific mortality, or a response shared by every forest, gap size, season or location.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not independent replication, and no universal habitat response is inferred.

### forest bulk soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.bcf29a5536.

Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation in the warm-temperate Xuzhou region of China. Forest gaps were established in May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or 12 m) and three closed-canopy control plots separated by at least 100 m. Felling was accompanied by removal of plant debris around the gaps. This graph retains the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre, at the boundary and beyond the opening; they were not three positions inside the gap. Five cores were composited at each station. Soil material from 0-20 cm was sampled after undecomposed litter removal; fine roots and soil within 2 mm of roots were separated from the remaining bulk soil, which was then sieved at 2 mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction, using a carbon conversion factor of 0.45. The same study is represented for the generic and temperate source-qualified forest bulk-soil records; those graph applications are not independent experimental replication. This scoped experimental response does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism, taxon-specific mortality, or a response shared by every forest, gap size, season or location.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not independent replication, and no universal habitat response is inferred.

### temperate forest soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.fa541933af.

Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation in the warm-temperate Xuzhou region of China. Forest gaps were established in May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or 12 m) and three closed-canopy control plots separated by at least 100 m. Felling was accompanied by removal of plant debris around the gaps. This graph retains the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre, at the boundary and beyond the opening; they were not three positions inside the gap. Five cores were composited at each station. Soil material from 0-20 cm was sampled after undecomposed litter removal; fine roots and soil within 2 mm of roots were separated from the remaining bulk soil, which was then sieved at 2 mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction, using a carbon conversion factor of 0.45. The same study is represented for the generic and temperate source-qualified forest bulk-soil records; those graph applications are not independent experimental replication. This scoped experimental response does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism, taxon-specific mortality, or a response shared by every forest, gap size, season or location. This broader temperate forest-soil application retains the bulk fraction as an assay qualifier. It reuses the same Fei and Guan experiment as the existing generic and temperate bulk-soil graphs, not an additional independent study.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not independent replication, and no universal habitat response is inferred.

### tree plantation soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.ef5c9d42f2.

Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation in the warm-temperate Xuzhou region of China. Forest gaps were established in May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or 12 m) and three closed-canopy control plots separated by at least 100 m. Felling was accompanied by removal of plant debris around the gaps. This graph retains the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre, at the boundary and beyond the opening; they were not three positions inside the gap. Five cores were composited at each station. Soil material from 0-20 cm was sampled after undecomposed litter removal; fine roots and soil within 2 mm of roots were separated from the remaining bulk soil, which was then sieved at 2 mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction, using a carbon conversion factor of 0.45. The same study is also represented in generic and temperate forest bulk-soil records; those applications are not independent experimental replication. Here the endpoint remains the plantation soil bulk fraction, not the combined bulk and rhizosphere pool. This scoped experimental response does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism, taxon-specific mortality, or a response shared by every forest, gap size, season or location.

Applied content preserves the reviewed experimental and measurement scope. Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not independent replication, and no universal habitat response is inferred.

### boreal forest soil B horizon: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.fd21f91e1f.

Mahmood et al. 2024 reconstructed podzol profiles using O-, E- and illuvial B-horizon soils from an old Scots pine forest at Jadraas, central Sweden, at the boreal to boreonemoral boundary. Sieved native soils were arranged in 2.1-L containers planted with six pine seedlings and grown for fourteen months in a phytotron. The high-organic-layer treatment contained 600 g O soil, 800 g E soil and 250 g B soil; the medium treatment contained 400 g O soil, 800 g E soil and 650 g B soil. The low and no-organic-layer treatments also changed both O and B quantities while maintaining overall profile volume. In the final month, three microcosms per treatment were selected for 13CO2 labelling in eight-hour episodes on three days, followed by a one-week chase. Mycelium was sampled using two-compartment 50-micrometre mesh bags with inner horizon soil and outer glass beads. Soil solutions at final harvest were obtained by centrifugation and filtered at 0.45 micrometres. The causal exposure is the complete reconstructed-profile treatment, which changes both O and B soil amounts and nutrient inventories. It does not isolate nitrogen availability, organic matter chemistry or field soil depth. The reported mycelial-biomass endpoint is based on the study sampling system; it is not a census of all fungal biomass in intact forest subsoil. Detailed supplemental harvest Methods S1 could not be retrieved from the inspected public routes; no unverified conversion from mesh-bag mass to whole-layer mass is supplied. 13C in bulk soil and soil solution is retained as a separate tracer endpoint from clean mycelial mass. No causal edge is inferred from regressions among these responses. Natural magnesium and nitrogen isotope patterns and fungal amplicon associations do not by themselves identify a mineral-weathering enzyme or isolate a fungal species as the cause. Long-term carbon storage was not measured.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:37697631. Shared study placements are not independent replication, and no universal habitat response is inferred.

### soil biofilm: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.331b32cbb4.

A laboratory example of biofilms on soil particles from Hu et al. (2026). This graph is restricted to the reported wild-type Bacillus subtilis inoculation in Soil 1, a loamy sand, versus water-only controls after sterilization, incubation and drying. The two response edges are parallel treatment contrasts. They do not establish that extracted EPS alone mediates the water-sorption response, a specific gene is necessary, or every natural soil biofilm behaves similarly. Exact strain identifiers and mutant construction are unresolved; no gene or protein instance is assigned.

Applied content preserves the reviewed experimental and measurement scope. Active references: PMID:41942443. Shared study placements are not independent replication, and no universal habitat response is inferred.

### Riparian source-wide material scope remains unresolved

scope: concern. Targets: habitatmech:GOLD.0a25c948fa.

The unsupported absence-of-classification restriction is removed from both maintained rows and the generated definition. The five later pond-mat witnesses and source-wide material extension remain unresolved; the Roley soil assay does not characterize them.

### Indoor-dust source-wide material identity remains unresolved

scope: concern. Targets: habitatmech:GOLD.398aeb6c37.

The settling/composition restrictions and exact residential house-dust alias are removed. The nominal indoor-dust identity remains provisional because heterogeneous GOLD assignments and historical membership have not been reconciled.

### The source-level basis for fecal-only scope remains unestablished

identity: concern. Targets: habitatmech:GOLD.0fd615b360.

Citation withdrawal supplies no missing source crosswalk. The human-excreta definition and exact night-soil synonym remain provisional; no graph is added to this owner.

### Capitalized Grassland retains a synonym-source collision

scope: concern. Targets: ENVO:01001206.

Six singleton-source related synonyms are corrected. Capitalized Grassland still collides with a BacDive related annotation; a source-preserving native representation is required for the remaining ENVO scope.

### Twenty-three ENVO synonyms still need source-preserving corrections

scope: concern. Targets: ENVO:00000109.

Eight singleton-source synonyms are corrected. Twenty-three ENVO aliases that also carry PREGO annotations remain unresolved; twenty-one have occupied related keys and brigalow/pine grove require narrow scope.

### Savannah retains a synonym-source collision

scope: concern. Targets: ENVO:00000261.

The grassland alias is corrected to related. The savannah ENVO/PREGO collision remains unresolved and neither source attribution may be discarded.

### Related arid-region synonym is represented as exact

grounding: concern. Targets: ENVO:00000097.

The arid region ENVO/PREGO collision is unchanged. A new graph does not validate the inflated exact equivalence or authorize dropping a source.

### Related bottomland synonym is emitted as exact

grounding: concern. Targets: ENVO:00000255.

The bottomland ENVO/PREGO collision is unchanged. The scoped floodplain-soil assay does not repair the synonym representation.

### Unlabeled termite association lacks inspected sample-level role evidence

provenance: concern. Targets: ENVO:00002191.

The unlabeled rank-18 taxid 36987 association and original sample role remain unresolved. The poultry-bedding experiment neither uses it as a mediator nor establishes characteristic microbial residence.

### Ranked associations retain missing scientific labels

provenance: concern. Targets: ENVO:00003860.

The rank-25 taxid 36987 associations remain unlabeled and their sample roles unverified. The residual-slurry experiment supplies no taxonomic provenance repair.

### Ranked associations retain missing scientific labels

provenance: concern. Targets: ENVO:00003031.

The rank-1/2 taxids 100671 and 10090 retain missing scientific labels and unverified original sample roles. The new acidification graph makes no microbial or host-status claim about them.

### Reported mycelial biomass does not denote a cellular steady state

graph: concern. Targets: habitatmech:GOLD.fd21f91e1f.

The mycelial-biomass endpoint still uses STATE. Supplemental scaling and a faithful native replacement remain unverified; the separate tracer-pool changes do not resolve this finding.

## Findings

### F1: Freshwater-transition oxygen-treatment graph is applied

minor / resolved / confirmed; issue key: gold-04d1069c2d-bounded-microbial-causal-evidence-gap.

Historical proposal finding: The maintained owner still has no graph. Ward et al. now supplies matching boundary-soil oxygen treatments and replicated gas endpoints; the private two-edge proposal is supported in that laboratory scope. The earlier Patel assay limitations are not repaired by this different study. Application, actual history and acceptance gates remain outstanding. Current applied assessment: The Ward oxygen-protocol graph is applied with two measured gas-accumulation responses. Its single collected soil and laboratory replication limits remain explicit; the older Patel limitations are not repaired or reused as causal support.

Disposition: The Ward oxygen-protocol graph is applied with two measured gas-accumulation responses. Its single collected soil and laboratory replication limits remain explicit; the older Patel limitations are not repaired or reused as causal support. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F2: Riparian source-wide material scope remains unresolved

major / open / confirmed; issue key: habitatmech-gold.0a25c948fa-unclassified-material-scope.

Historical proposal finding: The current definition still infers absence of pedological or vegetation classification from an upstream Unclassified value. A private two-row correction removes that restriction and stops asserting ecological distinctness of source branches. The five later pond-mat witnesses remain unresolved. They are not counted in this frozen record, and the scoped Roley soil experiment does not characterize those specimens. The correction and graph are not yet applied; the prior major finding remains open. Current applied assessment: The unsupported absence-of-classification restriction is removed from both maintained rows and the generated definition. The five later pond-mat witnesses and source-wide material extension remain unresolved; the Roley soil assay does not characterize them.

### F3: Indoor-dust source-wide material identity remains unresolved

major / open / confirmed; issue key: habitatmech-gold.398aeb6c37-definition-sampling-composition.

Historical proposal finding: The current record still requires settled interior-surface material with a conjunction of particle origins and equates house dust with indoor dust. Two private row changes remove those restrictions and the exact residential alias. They retain the provisional nominal indoor-dust identity, without certifying heterogeneous GOLD assignments. A separate laboratory vacuum-dust example is supported for that nominal material. The proposed changes remain unapplied and do not resolve historical membership or source-wide material equivalence. Current applied assessment: The settling/composition restrictions and exact residential house-dust alias are removed. The nominal indoor-dust identity remains provisional because heterogeneous GOLD assignments and historical membership have not been reconciled.

### F4: Active definition evidence cites two unrelated publications

major / resolved / confirmed; issue key: gold-0fd615b360-unrelated-definition-citations.

Historical proposal finding: Both maintained rows still contain the two unrelated citations. The proposed exact-row correction withdraws them and explicitly retains the unresolved habitat interpretation. The correction is not applied, so the finding remains open. Current applied assessment: Both maintained rows explicitly withdraw the two unrelated publication identifiers. Their historical identities and the unresolved human-excreta interpretation remain recorded; no replacement graph or source-wide definition support is inferred.

Disposition: Both maintained rows explicitly withdraw the two unrelated publication identifiers. Their historical identities and the unresolved human-excreta interpretation remain recorded; no replacement graph or source-wide definition support is inferred. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F5: The source-level basis for fecal-only scope remains unestablished

major / open / confirmed; issue key: gold-0fd615b360-fecal-only-definition-scope.

Historical proposal finding: The later definition and exact night-soil synonym narrow a source whose prior review left its extension unresolved. Current source rows and the two unrelated citations do not supply the missing crosswalk. This finding concerns insufficient support, not proof that the fecal interpretation is false. Current applied assessment: Citation withdrawal supplies no missing source crosswalk. The human-excreta definition and exact night-soil synonym remain provisional; no graph is added to this owner.

### F6: GOLD location context becomes a broader-habitat assertion

major / resolved / confirmed; issue key: envo-00000114-gold-terrestrial-biome-parent.

Historical proposal finding: The current agricultural field has terrestrial biome as a parent even though the GOLD immediate parent supplies environmental context. A guarded exclusion removes only GOLD.ad99a95e91 at the exact source path and preserves the independent field genus. The correction is prepared but unapplied. Current applied assessment: The exact GOLD source-path exclusion removes the terrestrial-biome location contribution while retaining the independent field superclass and both source attestations.

Disposition: The exact GOLD source-path exclusion removes the terrestrial-biome location contribution while retaining the independent field superclass and both source attestations. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F7: Three imported ontology synonym scopes are incorrectly exact

major / resolved / confirmed; issue key: envo-00000114-flattened-ontology-synonym-scopes.

Historical proposal finding: The current OLS response explicitly types cropland and grassland as related synonyms and agricultural site as broad. The maintained record instead lists all three as exact. Three guarded private corrections restore the source scopes and preserve both direct agricultural-field source mappings. The original source inventories and global lexical extraction are unchanged. Current applied assessment: All three record-scoped corrections restore the inspected ENVO scopes: agricultural site broad, cropland and grassland related. Neither direct agricultural-field source mapping nor the global lexical index is changed.

Disposition: All three record-scoped corrections restore the inspected ENVO scopes: agricultural site broad, cropland and grassland related. Neither direct agricultural-field source mapping nor the global lexical index is changed. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F8: Capitalized Grassland retains a synonym-source collision

major / open / confirmed; issue key: envo-01001206-flattened-ontology-synonym-scopes.

Historical proposal finding: Current OLS typed annotations contradict seven exact-synonym scopes in the maintained record. Six can be corrected with guarded rows. Capitalized Grassland additionally has a BacDive related annotation; the native correction helper rejects this collision and the text/scope dictionary cannot preserve both sources by a simple overwrite. The six prepared changes are unapplied and the seventh needs a source-preserving representation. Current applied assessment: Six singleton-source related synonyms are corrected. Capitalized Grassland still collides with a BacDive related annotation; a source-preserving native representation is required for the remaining ENVO scope.

### F9: Twenty-three ENVO synonyms still need source-preserving corrections

major / open / confirmed; issue key: envo-00000109-flattened-ontology-synonym-scopes.

Historical proposal finding: The original ENVO stanza contradicts all thirty-one current ENVO exact annotations. Eight singleton-source corrections are prepared. Twenty-three additional names also have PREGO related annotations, so the native helper rejects their correction. Twenty-one requested related keys are already occupied; brigalow and pine grove need narrow scope and encounter the text-level guard without an occupied destination. A source-preserving change is required before restoring the remaining scopes. Current applied assessment: Eight singleton-source synonyms are corrected. Twenty-three ENVO aliases that also carry PREGO annotations remain unresolved; twenty-one have occupied related keys and brigalow/pine grove require narrow scope.

### F10: Savannah retains a synonym-source collision

major / open / confirmed; issue key: envo-00000261-flattened-ontology-synonym-scopes.

Historical proposal finding: The original ENVO source types grassland and savannah as related. One exact guarded grassland correction is prepared. Savannah also has a PREGO related entry, so the helper rejects replacement; bypassing it would overwrite source attribution. Both current annotations remain wrong until application, and savannah needs a source-preserving implementation. Current applied assessment: The grassland alias is corrected to related. The savannah ENVO/PREGO collision remains unresolved and neither source attribution may be discarded.

### F11: Related arid-region synonym is represented as exact

major / open / confirmed; issue key: envo-00000097-flattened-ontology-synonym-scope.

Historical proposal finding: The ENVO entry for arid region is exact in the generated record, whereas the inspected original ontology gives related scope. An independent PREGO related entry already occupies that text/scope key. The native accumulator stores one source per key and the correction guard rejects this case before mutation. This is a materially inflated equivalence claim with a source-preservation requirement, not permission to drop either source or weaken the guard. Current applied assessment: The arid region ENVO/PREGO collision is unchanged. A new graph does not validate the inflated exact equivalence or authorize dropping a source.

### F12: Related bottomland synonym is emitted as exact

major / open / confirmed; issue key: envo-00000255-bottomland-synonym-scope.

Historical proposal finding: The ENVO bottomland alias is emitted as EXACT_SYNONYM, but the inspected original ontology declares RELATED scope. An independent PREGO related entry already occupies that text/scope key. The native guard rejects the correction atomically; dropping either source would lose provenance. The graph leaves this defect open. Current applied assessment: The bottomland ENVO/PREGO collision is unchanged. The scoped floodplain-soil assay does not repair the synonym representation.

### F13: Unlabeled termite association lacks inspected sample-level role evidence

minor / open / provisional; issue key: envo-00002191-prego-36987-association-provenance.

Historical proposal finding: The rank-18 PREGO association omits its known scientific name. NCBI confirms that taxid 36987 is a termite, but the original association samples have not been inspected. Preserve source attribution and tied score without asserting microbial, characteristic or host status. Current annotation guards cannot fill an absent label; no unsupported sentinel or generated-record patch is proposed. Current applied assessment: The unlabeled rank-18 taxid 36987 association and original sample role remain unresolved. The poultry-bedding experiment neither uses it as a mediator nor establishes characteristic microbial residence.

### F14: Ranked associations retain missing scientific labels

minor / open / confirmed; issue key: envo-00003860-prego-unlabeled-association-provenance.

Historical proposal finding: The rank 25 taxid 36987 entries lack scientific labels in the maintained record and selected source rows. No original sample role has been established. Retain attributed associations without assigning a microbial, characteristic or host role; resolve names only against verified authority and through a supported native input. Current applied assessment: The rank-25 taxid 36987 associations remain unlabeled and their sample roles unverified. The residual-slurry experiment supplies no taxonomic provenance repair.

### F15: Ranked associations retain missing scientific labels

minor / open / confirmed; issue key: envo-00003031-prego-unlabeled-association-provenance.

Historical proposal finding: The ranks 1 and 2 taxids 100671 and 10090 entries lack scientific labels in the maintained record and selected source rows. No original sample role has been established. Retain attributed associations without assigning a microbial, characteristic or host role; resolve names only against verified authority and through a supported native input. Current applied assessment: The rank-1/2 taxids 100671 and 10090 retain missing scientific labels and unverified original sample roles. The new acidification graph makes no microbial or host-status claim about them.

### F16: Emitted nitrous oxide is typed as a cellular state

minor / resolved / confirmed; issue key: desert-krichels2023-emitted-n2o-node-type.

Historical proposal finding: Each of three Krichels-2023 graph placements uses STATE for a cumulative emitted-gas endpoint, although that native enum denotes a cellular bioenergetic or molecular state. Represent the emitted N2O as CHEMICAL and preserve the measured cumulative amount in its description. The experimental direction and evidence are unchanged. Current applied assessment: All three emitted-N2O endpoints are CHEMICAL with wording that identifies emitted material. The paired pretreatment comparison, nitrate-tracer conversion, stable identities and measured cumulative-amount qualifiers remain unchanged.

Disposition: All three emitted-N2O endpoints are CHEMICAL with wording that identifies emitted material. The paired pretreatment comparison, nitrate-tracer conversion, stable identities and measured cumulative-amount qualifiers remain unchanged. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F17: Extractable nitrogen pools are typed as cellular states

minor / resolved / confirmed; issue key: envo-00005749-extractable-nitrogen-pool-node-types.

Historical proposal finding: farm_nitrate_pool and farm_ammonium_pool denote measured chemical species/pools, yet use the native cellular STATE type. Change both to CHEMICAL while preserving their exact labels, endpoint descriptions, references and treatment directions. Current applied assessment: Both day-28 KCl-extractable nitrogen-pool nodes are CHEMICAL. Their labels, extraction scope, treatment directions, evidence and stable identities are preserved.

Disposition: Both day-28 KCl-extractable nitrogen-pool nodes are CHEMICAL. Their labels, extraction scope, treatment directions, evidence and stable identities are preserved. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F18: Operational biomass-carbon pools are typed as cellular states

minor / resolved / confirmed; issue key: fei2025-four-soil-owners-biomass-carbon-node-type.

Historical proposal finding: All four selected August biomass-carbon nodes use STATE despite explicitly describing fumigation-extraction carbon material pools. Change only those four node_type values to CHEMICAL. Keep their measurement descriptions and all identities, labels, edges, evidence and source scope. Current applied assessment: The four August microbial-biomass-carbon endpoints are CHEMICAL. Their operational fumigation-extraction descriptions and shared single-experiment scope remain unchanged.

Disposition: The four August microbial-biomass-carbon endpoints are CHEMICAL. Their operational fumigation-extraction descriptions and shared single-experiment scope remain unchanged. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F19: Three chemical material pools use cellular STATE

minor / resolved / confirmed; issue key: boreal-biofilm-three-chemical-pool-node-types.

Historical proposal finding: Retype boreal_b_soil_tracer, boreal_b_solution_tracer and soil_biofilm_hu2026_eps as CHEMICAL, retaining their exact labels, operational measurement descriptions, stable identities, edges and evidence. Current applied assessment: Both B-horizon tracer-carbon pools and the soil-biofilm extracted polysaccharide/protein material are CHEMICAL. This correction does not resolve the separate mycelial-biomass type or establish EPS mediation.

Disposition: Both B-horizon tracer-carbon pools and the soil-biofilm extracted polysaccharide/protein material are CHEMICAL. This correction does not resolve the separate mycelial-biomass type or establish EPS mediation. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC. This local disposition does not close any external issue.

### F20: Reported mycelial biomass does not denote a cellular steady state

minor / open / confirmed; issue key: boreal-b-horizon-mycelial-mass-state-type.

Historical proposal finding: boreal_b_reported_mycelium describes mg per soil layer from a sampling system, with supplemental scaling details unverified. STATE is not the stated quantity. A faithful replacement within existing native types is not established by this review; do not silently classify mixed mycelial mass as a chemical species, a taxon count or a metabolic rate. Current applied assessment: The mycelial-biomass endpoint still uses STATE. Supplemental scaling and a faithful native replacement remain unverified; the separate tracer-pool changes do not resolve this finding.

## Recommended Actions And Acceptance Checks

### ACT1

Resolve the remaining scoped finding: The unsupported absence-of-classification restriction is removed from both maintained rows and the generated definition. The five later pond-mat witnesses and source-wide material extension remain unresolved; the Roley soil assay does not characterize them.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT2

Resolve the remaining scoped finding: The settling/composition restrictions and exact residential house-dust alias are removed. The nominal indoor-dust identity remains provisional because heterogeneous GOLD assignments and historical membership have not been reconciled.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT3

Resolve the remaining scoped finding: Citation withdrawal supplies no missing source crosswalk. The human-excreta definition and exact night-soil synonym remain provisional; no graph is added to this owner.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT4

Resolve the remaining scoped finding: Six singleton-source related synonyms are corrected. Capitalized Grassland still collides with a BacDive related annotation; a source-preserving native representation is required for the remaining ENVO scope.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT5

Resolve the remaining scoped finding: Eight singleton-source synonyms are corrected. Twenty-three ENVO aliases that also carry PREGO annotations remain unresolved; twenty-one have occupied related keys and brigalow/pine grove require narrow scope.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT6

Resolve the remaining scoped finding: The grassland alias is corrected to related. The savannah ENVO/PREGO collision remains unresolved and neither source attribution may be discarded.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT7

Resolve the remaining scoped finding: The arid region ENVO/PREGO collision is unchanged. A new graph does not validate the inflated exact equivalence or authorize dropping a source.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT8

Resolve the remaining scoped finding: The bottomland ENVO/PREGO collision is unchanged. The scoped floodplain-soil assay does not repair the synonym representation.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT9

Resolve the remaining scoped finding: The unlabeled rank-18 taxid 36987 association and original sample role remain unresolved. The poultry-bedding experiment neither uses it as a mediator nor establishes characteristic microbial residence.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT10

Resolve the remaining scoped finding: The rank-25 taxid 36987 associations remain unlabeled and their sample roles unverified. The residual-slurry experiment supplies no taxonomic provenance repair.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT11

Resolve the remaining scoped finding: The rank-1/2 taxids 100671 and 10090 retain missing scientific labels and unverified original sample roles. The new acidification graph makes no microbial or host-status claim about them.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

### ACT12

Resolve the remaining scoped finding: The mycelial-biomass endpoint still uses STATE. Supplemental scaling and a faithful native replacement remain unverified; the separate tracer-pool changes do not resolve this finding.

- Inspect exact source/authority or experimental evidence for the remaining claim.
- Preserve original source attribution, assertion units, stable identities and predecessor finding continuity.
- Apply any justified repair through maintained inputs, regenerate and inspect the complete affected records, and run the applicable native gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/; Twenty-four complete applied records and generated diff | supports | All twenty-four records and the full generated delta were read. Twenty-three graphs contain eighty-three nodes and fifty-nine edges; thirteen graphs are new and ten existing graphs have twelve measured endpoints corrected. The human-waste owner receives citation-note repairs only. The other 3194 records remain byte-identical. |
| E2 | scripts/run_qc.py; Actual complete committed gate at 5536409ae824f2227103baaea1b50b56f1b974e0 | supports | The full quality gate exited zero at the same clean starting and ending commit. This verifies the recorded implementation gates, not scientific completeness of all habitat mechanisms. |
| E3 | curation/; Four authoritative tables and twenty-three applied overlays | supports | The reviewed 27 authoritative paths were applied and regenerated through the native workflow. Eighteen synonym corrections, the agricultural-field parent exclusion, two bounded definition repairs and human-waste citation withdrawal preserve stated remaining identity and source-provenance gaps. |
| E4 | scripts/run_shared_evidence_validator.py; Applied strict evidence check | supports | The strict evidence check passes with its unchanged pre-existing exception ledger. Its summary reports 899 validated quotations, 902 unquoted items, 28 known missing-cache findings, one known unsupported-reference finding and 157 known snippet findings. No new exception is introduced; notes remain subject to scientific review. |
| E5 | conf/id_label_targets.yaml; Applied ontology-label correspondence | supports | The configured ontology-label gate passed. Identifier-to-label agreement does not independently establish habitat equivalence or source membership. |
| E6 | pages/; Rendered scientific prose and generated products | supports | All 1207 lines of changed habitat-page visible prose and 17 changed term-request lines were read. Graph descriptions, nodes, edges and evidence notes propagate to twenty-four unchanged URLs. All 3218 map identifiers and metadata are preserved except three expected input text hashes; regenerated coordinates were machine-checked. Embedded map points equal the external file and the remaining map HTML is unchanged. No independent visual layout review is asserted. |
| E7 | history/; Thirty-four actual append-only curation-history records | supports | All thirty-four native histories were read. Twenty-three graph events and eleven table-change histories record actual curation; this scientific follow-up creates no additional curation event or native status promotion. |
| E8 | tests/test_doormat_dust_curation.py; Applied regression repair | supports | The old exact house-dust requirement was replaced by assertions that the removed aliases remain absent. Existing dust identity, count and parent checks and the separate scrubber-biofilm exact-alias assertion are retained. Focused tests and lint passed before the complete gate. |
| E9 | reviews/structured/; All canonical finding heads for the twenty selected issue keys | supports | An ignored-file-independent traversal of all 2659 canonical review bundles found twenty current heads for the twenty selected issue keys. Each is the corresponding saved proposal finding. All predecessor targets and exact identities are retained in this follow-up. Of 97 distinct predecessor inputs, the 38 changed paths belong to the reviewed application; this is a scoped content reassessment, not replacement of old review hashes. |
| P1 | reviews/structured/20261212T194040Z-beach-sand-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | A two-node, one-edge culture-assay proposal remains supported in its bounded beach-sand experiment. The corrected figure remains uninspected. The current combined five-owner projection preserves all 3213 other complete concepts; application and acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P2 | reviews/structured/20261212T194040Z-freshwater-transition-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The selected freshwater-edge soil has a three-node, two-edge proposal for oxygen-protocol effects on net gas accumulation. Original methods and complete Figures 7-8 were reread. Incubation triplicates do not establish field replication. The current composition is compatible; the gap finding remains open pending application. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P3 | reviews/structured/20261212T194040Z-riparian-current-precision-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The two-row definition correction and one-edge assay proposal remain bounded to nominal riparian soil. The candidate now retains five site composites without assigning fifteen cores per site. The current composition preserves prior corrections; the major source-material finding remains open. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P4 | reviews/structured/20261212T194040Z-indoor-dust-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The two-row definition/alias correction and one-edge laboratory humidity example remain supported in their stated scope. Original selected XML and PDF pages 5-6 were reread. Heterogeneous GOLD source membership remains unresolved; the current composition does not establish source-wide mechanism coverage. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P5 | reviews/structured/20261212T194040Z-human-waste-current-citation-proposal/review.yaml; Immutable source assessment and experimental scope | supports | Two guarded row changes withdraw unrelated citations without replacing the unresolved habitat definition or adding a graph. The current composition preserves all other owner fields. Both findings remain open before application; source scope will remain unresolved after citation withdrawal. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P6 | reviews/structured/20261212T195003Z-agricultural-field-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The four-node, three-edge field-regimen proposal preserves opposite phase-specific N2O responses and the null annual comparison. One GOLD context-parent exclusion and three typed-synonym corrections remain unapplied; both findings remain open. Current ten-owner composition preserves all 3208 other complete concepts. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P7 | reviews/structured/20261212T195003Z-grassland-ecosystem-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | Four chamber-protocol response edges and six guarded related-synonym corrections remain supported in their stated scope. The capitalized Grassland source collision remains unresolved. The renewed current composition preserves the first five material proposals; application and acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P8 | reviews/structured/20261212T204508Z-woodland-area-chemical-endpoints-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The private graph now represents 3 measured chemical pools as CHEMICAL nodes. All edge IDs, source interpretations and non-graph projected components are preserved. Fourteen-owner composition leaves 3204 other complete concepts unchanged. The existing synonym finding remains open; application and final acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P9 | reviews/structured/20261212T204508Z-savanna-chemical-endpoints-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The private graph now represents one measured chemical pool as a CHEMICAL node. All edge IDs, source interpretations and non-graph projected components are preserved. Fourteen-owner composition leaves 3204 other complete concepts unchanged. The existing synonym finding remains open; application and final acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P10 | reviews/structured/20261212T204508Z-desert-area-chemical-endpoints-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The private graph now represents one measured chemical pool as a CHEMICAL node. All edge IDs, source interpretations and non-graph projected components are preserved. Fourteen-owner composition leaves 3204 other complete concepts unchanged. The existing synonym finding remains open; application and final acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P11 | reviews/structured/20261212T195446Z-flood-plain-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | The corrected two-edge soil-assay example composes with the ten queued material/area owners while preserving all 3207 other complete concepts. Original selected Methods, Results and Figure 4 were reread. The bottomland synonym collision remains open; the proposal remains unapplied and receives no completed-coverage credit. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P12 | reviews/structured/20261212T201350Z-animal-litter-current-proposal/review.yaml; Immutable source assessment and experimental scope | supports | A private three-node, two-edge example fits the animal-litter class and composes with eleven queued owners. All 3206 other complete concepts remain unchanged. One bounded PREGO provenance finding remains open. Maintained application and applied acceptance remain pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P13 | reviews/structured/20261212T204311Z-pig-manure-acidification-proposal/review.yaml; Immutable source assessment and experimental scope | supports | A private four-node, three-edge example is supported by the selected two-week acidification experiment. Its whole projection composes with thirteen queued owners. One minor missing-label provenance finding remains open; application and final acceptance are pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P14 | reviews/structured/20261212T204311Z-animal-manure-acidification-proposal/review.yaml; Immutable source assessment and experimental scope | supports | A private four-node, three-edge example is supported by the selected two-week acidification experiment. Its whole projection composes with thirteen queued owners. One minor missing-label provenance finding remains open; application and final acceptance are pending. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P15 | reviews/structured/20261212T205219Z-desert-emitted-n2o-node-type-proposal/review.yaml; Immutable source assessment and experimental scope | supports | Three existing graphs contain one confirmed emitted-N2O node-type mismatch each. Private corrections preserve every edge and all unrelated record content. One shared minor finding remains open pending maintained application and acceptance; no new graph coverage is claimed. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P16 | reviews/structured/20261212T205626Z-farm-soil-nitrogen-pool-node-types/review.yaml; Immutable source assessment and experimental scope | supports | A private correction changes only two farm-soil nitrogen-pool node types. Full native projection preserves all other target content and 3217 unrelated complete concepts. One minor finding remains open pending maintained application and acceptance. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P17 | reviews/structured/20261212T210239Z-forest-biomass-carbon-node-types/review.yaml; Immutable source assessment and experimental scope | supports | Four private one-field corrections represent operational biomass-carbon pools as CHEMICAL. Full native projection preserves every other target component and 3214 unrelated complete concepts. One minor shared finding remains open pending maintained application and acceptance. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |
| P18 | reviews/structured/20261212T210504Z-boreal-biofilm-measured-pool-types/review.yaml; Immutable source assessment and experimental scope | supports | Three explicit material-pool nodes have validated private CHEMICAL corrections. A separate mycelial-biomass STATE mismatch remains unresolved. Two minor findings remain open; no maintained application or new coverage is claimed. Original acquisition, figure-access, assay, replication and taxonomy limitations remain attributed to that historical assessment. |

## Limits And Additional Notes

- Same-agent partial follow-up, not independent peer review or exhaustive mechanism coverage.
- All predecessor source-access, original-figure, replication, measurement and taxonomy limits remain in force. Their application-pending statements are historical; this review establishes only this committed application.
- Roley, Krichels, Dalby and other reused experiments remain shared evidence across habitat placements. Area, landform, horizon and sampled material identities are not equated.
- Carter source support remains inspected extracted primary text without original figure images. No figure-derived magnitude or universal timepoint significance is asserted.
- Dust and riparian source membership, human-waste definition scope, remaining synonym-source collisions, unlabeled associations and the boreal mycelial-biomass type remain unresolved.
- The evidence validator retains declared pre-existing exceptions. Passing technical checks do not independently validate these exceptions, unquoted notes or taxon-occurrence provenance.
- No source file is uploaded by this follow-up. Explicitly local-only publications remain local and prior pending registrations are not relabeled as shared.
- Three modified decision TSV rows contain valid empty final columns. A bounded checker verifies the exact three line/identifier/column cases and all other raw diff-check output; no repository whitespace policy was changed.
- No external issue was freshly adjudicated or closed. No merge, branch publication, independent visual-layout review or wider goal completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T121918Z-twenty-four-owners-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Twenty-four habitat owners: applied graphs, endpoints and bounded identity
  repairs'
started_at: '2026-12-13T07:16:36Z'
finished_at: '2026-12-13T12:19:18Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent applied follow-up using eighteen immutable source
    assessments, complete generated-record and changed-product reading, exact predecessor
    continuity and actual committed gates. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Thirteen new graphs and ten graph improvements are applied across twenty-three
  owners; a twenty-fourth owner receives citation-note cleanup. Eight proposal findings
  are resolved locally and twelve remain open. All 3194 other records remain byte-identical.
  This bounded application does not complete the wider corpus goal.
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/agricultural_field.yaml
    sha256: 29010365109c5efae10f443fbf746a53664c9c0c851ddc03e42219e079c04a9e
    role: context
  - path: curation/causal_graphs/animal_litter.yaml
    sha256: 1fffb949e8c0621a6cbe51b5913a46dee439a78146ef766502a1bd1fe868dbb6
    role: context
  - path: curation/causal_graphs/animal_manure.yaml
    sha256: 2b05770a09d35dd14ac20a451ac62282ec44896f02b82aacd5d97e2ac66a0557
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    sha256: 90826a27d6ccd07eaa63515b4c2bb238ace23a2d584c5b2032b62b1f2f2af782
    role: Maintained tracer-pool and mycelial-biomass endpoints with actual curation
      event
  - path: curation/causal_graphs/beach_sand.yaml
    sha256: e2f989cc7ef65a6106475c421a279284678bd54a2d6cd606e8913f1f5be63e26
    role: context
  - path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    sha256: 9b7b2af422d6baf23d7e6fc1bfca96cc93eaf46920c453a806dee0ab7ef9777a
    role: Maintained soil-biofilm treatment and material endpoints with actual curation
      event
  - path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    sha256: 596470d58cb9e6529bf1211d81a63ef3c0e30a31bc5a15e7efd2e7837930b830
    role: context
  - path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    sha256: 3c1dd934f9a6bcca912c6135b26d94fb0bd6b2cdbe37fc650b5789b4058efe0a
    role: context
  - path: curation/causal_graphs/desert.yaml
    sha256: 43f92bf23341cabf69f351b02dcfcd1d9cf280df5af73495f5b4deb86f05985f
    role: context
  - path: curation/causal_graphs/desert__f8795d72.yaml
    sha256: ce885c4d3926254e48421c886ca8ec698f03787546ecee10231f8c44261f9cd0
    role: context
  - path: curation/causal_graphs/desert_area.yaml
    sha256: c4d287642e08a323dd3d4c07ac979454a3918a72f9a8e8686a0732bc0afe5c4c
    role: context
  - path: curation/causal_graphs/desert_sand.yaml
    sha256: 5c53fe453daad34c0732fb546d615e0fe3370aed23020e2bcc628e246b5779cf
    role: context
  - path: curation/causal_graphs/dust.yaml
    sha256: a96d9ce17bbc79c27d5e2becdfe893c50f076ab35d9596f1b17f1595cbed6143
    role: context
  - path: curation/causal_graphs/farm_soil.yaml
    sha256: a25edb0894dffe1b4716493fd1e29a441ddb6113194143887322357e7a3ef229
    role: context
  - path: curation/causal_graphs/flood_plain.yaml
    sha256: ac90534b622ebf96a8c19fbde6ee2f64990ca9cde178f6bc61ed701936038901
    role: context
  - path: curation/causal_graphs/forested_area.yaml
    sha256: d75fa524c5828e23787cf0ad4c2bbaf577383350beec268264377aef1579d575
    role: context
  - path: curation/causal_graphs/grassland_area.yaml
    sha256: fd685a5562fbca70e51435448b9d092f398b0f21bcad35f7a3f19c19024182e5
    role: context
  - path: curation/causal_graphs/grassland_ecosystem.yaml
    sha256: 00e6be7012111420eaaede276fc3c29d5d3acc55834404a1823ea3906a8100c1
    role: context
  - path: curation/causal_graphs/grassland_soil.yaml
    sha256: 6436b982c6dd32930117c5f6412a367be429c87f33f9217e8826c1d260dc3304
    role: context
  - path: curation/causal_graphs/gravesite.yaml
    sha256: 1dbcbcbf6e0d84027ba593a872f7270190a315d43eff5559b4b6179d90d432a6
    role: context
  - path: curation/causal_graphs/oak_savanna.yaml
    sha256: 75299a07f67dea6bf2fbe27fa1bb61486b61d9d875a32b22cdc3d9e655019d16
    role: context
  - path: curation/causal_graphs/organic_horizon.yaml
    sha256: 6c3eccdeb1fd802604e486e359d48989bc0a8d1a08c80c9786fffb23e3839e31
    role: context
  - path: curation/causal_graphs/pig_manure.yaml
    sha256: e1ce80f93da97a729ce59750c8d172a4bdf536754400d788db28a0b770f5061d
    role: context
  - path: curation/causal_graphs/poultry_litter.yaml
    sha256: e3c9b82f929864254c2b3f7b10b2a702c6cff87827d9a1452b4f1961c9bb1b49
    role: context
  - path: curation/causal_graphs/riparian_soil.yaml
    sha256: b9fe74e9cd7b47f0e745139d2b143d6a953ce6a2dbc2a69816448f59a0f07994
    role: context
  - path: curation/causal_graphs/riparian_zone.yaml
    sha256: 4d5eb3cdcfd5c90f413a003e8b77c86e976460dc40ebdcae6d8805c03bcfd750
    role: context
  - path: curation/causal_graphs/savanna.yaml
    sha256: 96c59c6a30a8b9699545ced76d8949c976cd73738bda33cdb6c38fe342f33c2a
    role: context
  - path: curation/causal_graphs/temperate_forest_soil.yaml
    sha256: bedef2bbcf27d8b4570e3cc497e13abd4a633c30108fff079abf766598ac5bad
    role: context
  - path: curation/causal_graphs/tree_plantation.yaml
    sha256: b06015dd23c13325d7b44f8da21e7ab4c0844c03dc1b7b7b748efa74c7005c43
    role: context
  - path: curation/causal_graphs/watershed_soil.yaml
    sha256: 7b8595d4410f6786bf6774cd50988fba3d9ac7977ac894f6c02a75c54686b5af
    role: context
  - path: curation/causal_graphs/wetland_upland_transition.yaml
    sha256: d6a844bd97505933a86164286cd84ef0e18f40a7e006e9db56c36ff35e038bf0
    role: context
  - path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 9371e0794b6c1c6165c83882027d6e6fa8f4e2963b4e511bd753c4f85246296e
    role: context
  - path: curation/causal_graphs/woodland_area.yaml
    sha256: f6d62784a511b94cbd853948f4183a8b3d4ce00bbf5611040f2e208df2284d8a
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: curation/term_requests/envo_robot_template.tsv
    sha256: 078746d1183db9f203ae243fe939ec6f4a9696686f487e43db0231ac02773a9f
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/engineered/dust.yaml
    sha256: cc977792f74cf42964d245b58ce79623d67e605d16bc79660dfcd680a14c28f5
    role: target
  - path: data/habitats/engineered/human_waste.yaml
    sha256: c02a3d151bd8af13033f698c7d259c1561d77990f41cabd4a73ba79b5d7ed448
    role: target
  - path: data/habitats/other/animal_litter.yaml
    sha256: 2ec0acb5995fb885292ebd0476e5925db79cdf02f94b4c65895a84d5f1826c8b
    role: target
  - path: data/habitats/other/animal_manure.yaml
    sha256: fbdc5db3146c2972e087a9c233d5cfa02650b3e089bcea47169c497cedf740bb
    role: target
  - path: data/habitats/other/beach_sand.yaml
    sha256: 7bc03d6742273e15a17018ef8652398389b145862ca655bf4fc3b832b6d6608c
    role: target
  - path: data/habitats/other/grassland_ecosystem.yaml
    sha256: acc38efcca64ddbd93add2c98383d8d9485875169b37a05333d0b984f7d95687
    role: target
  - path: data/habitats/other/pig_manure.yaml
    sha256: 8a17f0eb11ba9ee548d75ac6ccb96c40248eae7d9032a169355a1654b04cf320
    role: target
  - path: data/habitats/terrestrial/agricultural_field.yaml
    sha256: 73faf28e336f60a615ce6cbb0c68be5397b46680442ceabad5e482904a72e8a3
    role: target
  - path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    sha256: adbec1e592584b381d24b45a50b18eb8077be1cd911fc625ce4819a1d8d9de59
    role: target
  - path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
    sha256: 76c4697a44b3d8b808d53616c83a924dbfd58e35bb61a62aaf65030df19b1540
    role: target
  - path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    sha256: 8ca98214963c33188eb24c2107cf803e609af4bdcd463dc8f6ad6ca2be4ac903
    role: target
  - path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
    sha256: d9759afe814b26c163abb6c91fab42b0ca0abe0e53d1784c52900efb399cd3a4
    role: target
  - path: data/habitats/terrestrial/desert.yaml
    sha256: 705e6094dce62d9d71fa7e627cbd6850e56f07164cb4f936f20390bc04f80ad9
    role: target
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: da072e5bf6afd486449af1ee3a0fa2a443dd27b3b85cc569aac1a50ea0676b8d
    role: target
  - path: data/habitats/terrestrial/desert_area.yaml
    sha256: f0f87f4da97ea02c9c776bbf9594b39214b2c5da4b63e9aeee143e2dd0bda1a0
    role: target
  - path: data/habitats/terrestrial/desert_sand.yaml
    sha256: ce0ad0e97a1c82ee6ccde59b90317985277f19dcb544edb9782c83588e990f94
    role: target
  - path: data/habitats/terrestrial/farm_soil.yaml
    sha256: e2c863c5bff8fc44453d2999057ccb49a5cb641f424ee6cf7ae9cfd0056b4fbb
    role: target
  - path: data/habitats/terrestrial/flood_plain.yaml
    sha256: d72a5286d6033f54bf3901e46fc572e44f799d05efe9d50150c15eefff98f48e
    role: target
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: 7f580fa8688ebaa1609359a909708586ba0512110da707bfbc8487640b59bd0a
    role: target
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 8326c72963f1d731cfb6db3e77ef693a760859c4e2300f8d094d8a44c64a3178
    role: context
  - path: data/habitats/terrestrial/savanna.yaml
    sha256: 0ff9662aea1b7f3e808622c770cd6f4a3f5fed05c798e2056be5e963d18d90e4
    role: target
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: b838a1d8e3d92fe848fbff4125f3b36d3526f2c2efe16eb6b15a44af30e63867
    role: target
  - path: data/habitats/terrestrial/tree_plantation.yaml
    sha256: 2a8bf3aa426d791bda7311d4f2d4cb9808d665fd88518a7d0bc3eeda888230b4
    role: target
  - path: data/habitats/terrestrial/wetland_upland_transition.yaml
    sha256: 69ef184919554d5583c2891040fea114bcf2caa1f02bfffaeb0798424d9dcbab
    role: context
  - path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    sha256: 4650c71e4cc7311d7d17700c5ff781d0f682044f3ce6b0edfcacdbe3640c1935
    role: target
  - path: data/habitats/terrestrial/woodland_area.yaml
    sha256: ce33ad135c6d79e5e994e9627bc4eb8e1ed2260cc91dc7264bb8400dd4d81cfd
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
  - path: data/text_map/61342d1763a72bb4470e91c051a7d28328c2537698aa17fcd98e17aff41fc249/index.html
    sha256: 3f47b3037b5641db5df231935de393c69cf93d75010ef6200a18618319e6d235
    role: context
  - path: data/text_map/61342d1763a72bb4470e91c051a7d28328c2537698aa17fcd98e17aff41fc249/manifest.json
    sha256: 002fa314a3f96c3ae857947fbb51dc03c0c438c5abbef855e5b7c3cd7e039f97
    role: context
  - path: data/text_map/61342d1763a72bb4470e91c051a7d28328c2537698aa17fcd98e17aff41fc249/points.json
    sha256: 21810f02132e90994a296e9f9e7cc96252ee0e6e6c21375d033632f01671af46
    role: context
  - path: data/text_map/current.json
    sha256: ae49849bef7eda0e06ff1f053837c55c57baf6313e1eb762f51638182d2d151f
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
  - path: history/mappings/agricultural_field/2026-12-13T065817Z-codex-gpt-6-b72377.yaml
    sha256: 4dceebade3b22750fee3d54d299d21966a4ce90673aa6d8bc597463f528b8b40
    role: context
  - path: history/mappings/agricultural_field/2026-12-13T065820Z-codex-gpt-6-28ca98.yaml
    sha256: bdb85c61ef99b602d43ae335d3c654bed8b0f0daa6d8a86a811a8538e0978b33
    role: context
  - path: history/mappings/dust/2026-12-13T065810Z-codex-gpt-6-7745e3.yaml
    sha256: ece46575897e8d3143959bd0ba186730f5989c478e36e001aef51d6eac8d5074
    role: context
  - path: history/mappings/dust/2026-12-13T065812Z-codex-gpt-6-571764.yaml
    sha256: 9d90e92d2df22103840df8487f1652e9140b8f182ad1c22d5622dcffd087269b
    role: context
  - path: history/mappings/grassland_ecosystem/2026-12-13T065822Z-codex-gpt-6-bb1eeb.yaml
    sha256: 4d8b203010d4932433adbf5d4b011d8265fefd4fe234a33890ad8cb2e27615de
    role: context
  - path: history/mappings/human_waste/2026-12-13T065808Z-codex-gpt-6-819423.yaml
    sha256: fb3ec2f947fd002e55e00ba0f086db851bf4db7153182a4dcff86bed4302505e
    role: context
  - path: history/mappings/human_waste/2026-12-13T065815Z-codex-gpt-6-486060.yaml
    sha256: 38e0286215428413cc0ed0a5663efba3e53a281dde70f678e41487d2c5288215
    role: context
  - path: history/mappings/riparian_soil/2026-12-13T065806Z-codex-gpt-6-de7b0f.yaml
    sha256: ff68ba1f0c33c0c490414aaf17cf9e97145288e0b30410263fc62880789fe3f2
    role: context
  - path: history/mappings/riparian_soil/2026-12-13T065814Z-codex-gpt-6-ba06b5.yaml
    sha256: 7536afeb82049677225965695b292dcd3fb27ce1e691d525f6873af31c6c9b84
    role: context
  - path: history/mappings/savanna/2026-12-13T065825Z-codex-gpt-6-6763a4.yaml
    sha256: 91e1b28551962767a91c5335d675e92732752ca39b14bd70b8f6e9cfc29a634d
    role: context
  - path: history/mappings/woodland_area/2026-12-13T065824Z-codex-gpt-6-405e24.yaml
    sha256: 4b0f1ae9b8b42a7ad99a6568832d831f1540dcfce029dbc724c3e938fc42aed2
    role: context
  - path: history/other/agricultural_field/2026-12-13T065730Z-codex-gpt-6-fcea6f.yaml
    sha256: 4eb65f63ba4d395d5d6cf8be198c55ae01dfb6a8b67fcb17092bb992431b7a62
    role: context
  - path: history/other/animal_litter/2026-12-13T065741Z-codex-gpt-6-edd5b1.yaml
    sha256: 13f5bb42ee917c67b24a69e2bbef96840e15de961b2c634126101c9f36122fab
    role: context
  - path: history/other/animal_manure/2026-12-13T065744Z-codex-gpt-6-1509df.yaml
    sha256: 3e2db7ea7e617ea157e7ec25bcc896d3ec991fa8f14bb62f7a4f838732db8c33
    role: context
  - path: history/other/b_horizon_subsoil__651ed64d/2026-12-13T065802Z-codex-gpt-6-20dcf9.yaml
    sha256: daff7fb8936aac447472ab4e65330b4dd1fff540dd74db4aec6ea13160eef1b2
    role: context
  - path: history/other/beach_sand/2026-12-13T065723Z-codex-gpt-6-275870.yaml
    sha256: 99283413eaa59e76ec25920b6c1cbf2bd73dd189bf15f36cd31f527dd5842dad
    role: context
  - path: history/other/biofilm__b8c0edc9/2026-12-13T065804Z-codex-gpt-6-109fa6.yaml
    sha256: 61099f9489cc1a24ae9a623242241b4201c43987b99215d1e8192ada0312c30c
    role: context
  - path: history/other/bulk_soil__0af1a50e/2026-12-13T065754Z-codex-gpt-6-e20d14.yaml
    sha256: 029d9be59c73830a90ddeb8a60f4ae47933b52180dbf6151437e7f9b1fa0debb
    role: context
  - path: history/other/bulk_soil__865abf7b/2026-12-13T065756Z-codex-gpt-6-c740e0.yaml
    sha256: 8c5d63732ea91e8f498027fc76d55856b3cef44787bd8a3a8b9f0743473a60a0
    role: context
  - path: history/other/desert/2026-12-13T065747Z-codex-gpt-6-ddb09b.yaml
    sha256: 3939c0bbd640254bbc4f8beec4e468ca1da545a239e9231df00bcda561611e79
    role: context
  - path: history/other/desert__f8795d72/2026-12-13T065751Z-codex-gpt-6-3ba57c.yaml
    sha256: c5869abc06b85709e1f5e952e3f14b4106533efe2351de4b34ab861e9986d970
    role: context
  - path: history/other/desert_area/2026-12-13T065738Z-codex-gpt-6-8cce3f.yaml
    sha256: 7526f7496174b15e6c945e414c0abca956d3154eeed9225e144d8c57069ccfc8
    role: context
  - path: history/other/desert_sand/2026-12-13T065749Z-codex-gpt-6-257ad2.yaml
    sha256: d17e74dd4d7e436cf42c6c0bc43e2193b5b7d7d0eae312c8366d1868d4fcd6eb
    role: context
  - path: history/other/dust/2026-12-13T065728Z-codex-gpt-6-70af0c.yaml
    sha256: 212af8d745a344fe7c9a3f7678b34ad5e9aec16f7bce80b689e8bbe0776df8e4
    role: context
  - path: history/other/farm_soil/2026-12-13T065753Z-codex-gpt-6-a88d04.yaml
    sha256: 4b556e5cb638840573154ee3104a574dc2baa6f69d14452f72fece653db9c1c8
    role: context
  - path: history/other/flood_plain/2026-12-13T065739Z-codex-gpt-6-005695.yaml
    sha256: ffc967f7c9bfa5ff62131a1e23599099b63598c29f068800ce8a532623b3d944
    role: context
  - path: history/other/grassland_ecosystem/2026-12-13T065732Z-codex-gpt-6-cf96f4.yaml
    sha256: 9ab1b1ad4187482b3d31c9a6e0343111d20cb4701e407e039dda120344ef9a57
    role: context
  - path: history/other/pig_manure/2026-12-13T065743Z-codex-gpt-6-0857d0.yaml
    sha256: 8ef27bc868fdbd85e7fbd0ee0c3f2c424f8f5a76c24f8338dfee6cd2acc9a5bd
    role: context
  - path: history/other/riparian_soil/2026-12-13T065727Z-codex-gpt-6-a0b5f0.yaml
    sha256: 59a384ada3c75d5a2604cb6380821dc09f15ca9f8d9310badba10553e2575da8
    role: context
  - path: history/other/savanna/2026-12-13T065736Z-codex-gpt-6-0f9346.yaml
    sha256: 62c75fe792d69cf46d4d6b40d49c51a640c35522d0bbaea647cd851a8609b669
    role: context
  - path: history/other/temperate_forest_soil/2026-12-13T065758Z-codex-gpt-6-2d630a.yaml
    sha256: b33e428f4adf080a9b1b7654d3fb2d68824b13d7c0055f3e2eafe29ee8001c04
    role: context
  - path: history/other/tree_plantation/2026-12-13T065800Z-codex-gpt-6-1f4804.yaml
    sha256: 5e54020f295cfda3ccd21049a5654f2cc4771d5a516ee77687d0bf8b1dd23c87
    role: context
  - path: history/other/wetland_upland_transition_freshwater_marsh_soil/2026-12-13T065725Z-codex-gpt-6-28b723.yaml
    sha256: e7a467182397ef60a5b12be98988dc4b49592c3566410a13ce49756f4dddfe8f
    role: context
  - path: history/other/woodland_area/2026-12-13T065734Z-codex-gpt-6-1fbcd5.yaml
    sha256: 5c043d8e387f65dcfe3159b71b0dc08111ce21b2da53a72d3aec3afd32fdb292
    role: context
  - path: pages/habitats/agricultural-field-envo-00000114.html
    sha256: 03dde3e7d541fc70a7b32a1e98ffa103dd6651aea2387181798c0e3d39a7e0dc
    role: context
  - path: pages/habitats/animal-litter-envo-00002191.html
    sha256: 6c20530442a7da8fe1fb653ee8cf48f3e47110844e848a8fdf00d00f3713ef84
    role: context
  - path: pages/habitats/animal-manure-envo-00003031.html
    sha256: 209cb6190cc76e41e21043c60ea8a09e6c3604e1f051abd3bc5b9c8eaf34e608
    role: context
  - path: pages/habitats/beach-sand-envo-00002138.html
    sha256: 0e9367e12f116eccb14ac48a033995cd097ec7d555b897517d63091769ab730a
    role: context
  - path: pages/habitats/boreal-forest-soil-b-horizon-habitatmech-gold-fd21f91e1f.html
    sha256: 7823b08e692b38b77acfab8e67b96a9bfdf374e299d75856e83bfe9d54ff6403
    role: context
  - path: pages/habitats/desert-area-envo-00000097.html
    sha256: 3ceadd9f15297deacc7f4695eb16fa407e4ea9bdcd292f6843375629fdeb1b3c
    role: context
  - path: pages/habitats/desert-envo-01001357.html
    sha256: f2c40176b28c4196d74562c54578fd5f350e06b0d549cf86fad6be20f4405611
    role: context
  - path: pages/habitats/desert-sand-envo-00005800.html
    sha256: add16c3a88d187547bd00cd6bae63fb3e096b9f3042362eb46a3c8739f9267cb
    role: context
  - path: pages/habitats/desert-soil-habitatmech-gold-e2cd238930.html
    sha256: 5b9c87943e9920eca22ec7317314371ae3415ffc6efd58142641f089aa236c09
    role: context
  - path: pages/habitats/farm-soil-envo-00005749.html
    sha256: f4d7a4e3f9bc9f0dd2335ab752502c547e8c25f6279096d1d41ceae3cbf66cea
    role: context
  - path: pages/habitats/flood-plain-envo-00000255.html
    sha256: 01715136be61ead97adb4eedd89b6f5d8d24bf53aef172927c8f310b74418420
    role: context
  - path: pages/habitats/forest-bulk-soil-habitatmech-gold-bcf29a5536.html
    sha256: 1da4a25b708bc3df1cb1a5342fe21cbfcb36731cc3d0a14284ecf3e813e14fed
    role: context
  - path: pages/habitats/grassland-ecosystem-envo-01001206.html
    sha256: eb1069e405882265a50d5fa10aa2ce8a926eabb72a0925e95963f2f4be06d059
    role: context
  - path: pages/habitats/human-solid-excreta-waste-habitatmech-gold-0fd615b360.html
    sha256: 7326d3f9cf848f74f3dfc38f6c01cb1bd49f4a5b0cb10e8ad24fd7aea7c71830
    role: context
  - path: pages/habitats/indoor-dust-habitatmech-gold-398aeb6c37.html
    sha256: 704b245d366dc41a80ef8b656809258fa83bfeed3d072503b13e832c3db66d6d
    role: context
  - path: pages/habitats/pig-manure-envo-00003860.html
    sha256: d5b79ed5bacf8b43d4f3a4bdda4c10c85dc32b745a239ae168e0eb56d1956f56
    role: context
  - path: pages/habitats/savanna-envo-00000261.html
    sha256: 8aa860a96c9d5f9863f73dbea4b0b16d341dcafc4f4569ed724a2eefb657e3c1
    role: context
  - path: pages/habitats/soil-biofilm-habitatmech-gold-331b32cbb4.html
    sha256: b35d7b0dfb1b42f9e615bc8a7d1f425d50065079f3fd79ea4994f0439ced8235
    role: context
  - path: pages/habitats/temperate-forest-bulk-soil-habitatmech-gold-452b64e218.html
    sha256: 837fcd97ff5b7277c52660fdaae00ff753d2d7b3a9e0632a0207904ac96f1fa6
    role: context
  - path: pages/habitats/temperate-forest-soil-habitatmech-gold-fa541933af.html
    sha256: 40eb79a54ac560722421e73ea77adc0ed5fd76277cf685eea5d09e72aaa3298f
    role: context
  - path: pages/habitats/tree-plantation-soil-habitatmech-gold-ef5c9d42f2.html
    sha256: ffbedbbd0d21bb1e9faf9d102fa7b1260b7255f63f98db1f6ca287035af65549
    role: context
  - path: pages/habitats/unclassified-riparian-soil-habitatmech-gold-0a25c948fa.html
    sha256: d892478ffede412ab9931c1387e85835a8f8d38f0d0607a9a3ba9f3b23f41bbc
    role: context
  - path: pages/habitats/wetland-upland-transition-freshwater-marsh-soil-habitatmech-gold-04d1069c2d.html
    sha256: 1144e13245e3be08a58ec3013d6fe78c8258a7af59db50e9577a07ca86094c1c
    role: context
  - path: pages/habitats/woodland-area-envo-00000109.html
    sha256: b6d13ffe30ab770a499e584cf619db829cdc97ff0d16123ffdaedbac3cad9ba5
    role: context
  - path: pages/term-requests.html
    sha256: 540745c42f6be93622b371c04cce81d21887b85f9c17352d37a664a86a3ca41d
    role: context
  - path: pages/text-map-source/index.html
    sha256: 3f47b3037b5641db5df231935de393c69cf93d75010ef6200a18618319e6d235
    role: context
  - path: pages/text-map-source/manifest.json
    sha256: 002fa314a3f96c3ae857947fbb51dc03c0c438c5abbef855e5b7c3cd7e039f97
    role: context
  - path: pages/text-map-source/points.json
    sha256: 21810f02132e90994a296e9f9e7cc96252ee0e6e6c21375d033632f01671af46
    role: context
  - path: reviews/structured/20261011T092240Z-dust/review.yaml
    sha256: bcf8b6c63692c942779e1fe26983e45b921d778a9fa54ec2697fa81f1c317ba3
    role: context
  - path: reviews/structured/20261011T120208Z-human_waste/review.yaml
    sha256: f00f956a1b6dde7a8b1bbe1fbc1615359fe13f82515e68d5f734077790385968
    role: context
  - path: reviews/structured/20261210T152529Z-forest-subsoil-parent-citation-and-definition-audit/review.yaml
    sha256: 44aceba1d06baee98d2f0c51bf8ff015930ed471ba2efcb4b4ef967cb742404b
    role: context
  - path: reviews/structured/20261210T164003Z-forest-bulk-context-parent-audit/review.yaml
    sha256: 1a1095da27597ecd31c95a8150d67d5c15de045c0a90abfe9f7358509045f3ee
    role: context
  - path: reviews/structured/20261210T171334Z-forest-bulk-corrections-and-graph-followup/review.yaml
    sha256: aaba6271862a5d66fb593b04db78539b4ecde3e61636a8949ad166a7bbbc1d9d
    role: context
  - path: reviews/structured/20261210T172922Z-bulk-and-plantation-soil-causal-audit/review.yaml
    sha256: 2cc1b1b9ecff230504c8cb9758ffb37289cc78caf3f1a1fe6d061d371fce0a38
    role: context
  - path: reviews/structured/20261210T174023Z-bulk-plantation-applied-graph-and-citation-assessment/review.yaml
    sha256: ac81cbc8de1b52597a914fd2cdcaf1aa522c0cca591aeabb4ffead62ad008285
    role: context
  - path: reviews/structured/20261210T175129Z-farm-meadow-applied-graph-assessment/review.yaml
    sha256: 7347a619f3c4ac6e3bebef995a1997de86decc4ed82fecb9a6ea8ea3b85d3197
    role: context
  - path: reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
    sha256: 27d4d12bab602be8c6b8951d3f53529f9e68c59ee129407b5e0ae4465330be5f
    role: context
  - path: reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
    sha256: c19c1678d9788e8e1405835c38a6e84b2d03724e05f7d45333590a265017f56e
    role: context
  - path: reviews/structured/20261210T214318Z-desert-applied-graphs-identity-and-retirement/review.yaml
    sha256: 9fffc045bb0e3380560a06d21734b394b482ae41b39dd8bb2114482750611980
    role: context
  - path: reviews/structured/20261211T134244Z-soil-biofilm-inoculation-responses/review.yaml
    sha256: 41868393915d377ac370a807db45f15867047f8e62fa5e36c2267be2d7dd2f18
    role: context
  - path: reviews/structured/20261211T145825Z-climate-qualified-forest-soil-experiments/review.yaml
    sha256: 75f623e173593dbbb30b178071e01fd7fd5568c1855dfb88660d4beb8c53a388
    role: context
  - path: reviews/structured/20261212T025840Z-human-waste-citation-and-scope-gap/review.yaml
    sha256: 35b7c91adb3e7659e9b439d0cef4bab8f4c5d3bec57788ebf8c7eacf6cb72d48
    role: context
  - path: reviews/structured/20261212T063211Z-dust-public-source-identity-gap/review.yaml
    sha256: d1073b1c79b39de14b0a3ec28351ddb3bac48e93f147f4c3664080aaad00fcc2
    role: context
  - path: reviews/structured/20261212T064504Z-riparian-public-source-identity-gap/review.yaml
    sha256: 26a789ab3155f0756ca4a7d80cc8f7f5653bedfdddc9912807d8e9d3ee5eaa94
    role: context
  - path: reviews/structured/20261212T071938Z-freshwater-transition-assay-evidence-gap/review.yaml
    sha256: a23e4156b8bd1c1a44d5ef2cbac0cc64b4d1ad900ec10644b73ac2431b97dc7b
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml
    sha256: 056a79d77a66968e0214e9d4bdc5d120cb54052d35e4381ce2ad2ad7de67da23
    role: context
  - path: reviews/structured/20261212T194040Z-beach-sand-current-proposal/review.yaml
    sha256: b5ae619e9f905861104631b152fb67f7e1e6eab592c9aa83f699d987fb1b64b3
    role: context
  - path: reviews/structured/20261212T194040Z-freshwater-transition-current-proposal/review.yaml
    sha256: cdd9f9a88c91c05612d290fbeb2245703a94ead5f4b3a970ab7586aa068d9965
    role: context
  - path: reviews/structured/20261212T194040Z-human-waste-current-citation-proposal/review.yaml
    sha256: 91b2afd873fcc9b2136323915a54427ba9a51ed9febb95d649a5bad6ed73bea2
    role: context
  - path: reviews/structured/20261212T194040Z-indoor-dust-current-proposal/review.yaml
    sha256: 8e93f8ce9451e18045ab708e3fc29b31dbf1e5dd8e67f0119423f2d31e6ae469
    role: context
  - path: reviews/structured/20261212T194040Z-riparian-current-precision-proposal/review.yaml
    sha256: dda566911f128e0134fb941b1336769a2f5667cd5e217f538b9b036aa50e71de
    role: context
  - path: reviews/structured/20261212T195003Z-agricultural-field-current-proposal/review.yaml
    sha256: 4bc323ba57212dd9344727c40070dcf3839c2d8b40ec03bf3e75a074732cd4ad
    role: context
  - path: reviews/structured/20261212T195003Z-grassland-ecosystem-current-proposal/review.yaml
    sha256: dd5078edd4568e214c899c2d6e4fa7db06433c31cb34d3e2f2594615bdb7f957
    role: context
  - path: reviews/structured/20261212T195446Z-flood-plain-current-proposal/review.yaml
    sha256: bc71927d5c69bf3b9c68371f93abd0ef29fdf8ef9a41c920b66e6a11ac62b991
    role: context
  - path: reviews/structured/20261212T201350Z-animal-litter-current-proposal/review.yaml
    sha256: 7bd87d888dd35ed05f6f9c88606d1f112803731d5a318f2cde4c293cc144f82a
    role: context
  - path: reviews/structured/20261212T204311Z-animal-manure-acidification-proposal/review.yaml
    sha256: cf224d76ef374fdea287a48f1735868b6591bfc208a95b8bcfc36298aea1ecde
    role: context
  - path: reviews/structured/20261212T204311Z-pig-manure-acidification-proposal/review.yaml
    sha256: 333a76c9b83ddc5698a1e3db66d0f001a35acc57fec1763babdd2418fda2582f
    role: context
  - path: reviews/structured/20261212T204508Z-desert-area-chemical-endpoints-proposal/review.yaml
    sha256: 62598fca1e36e5aefbb7f45910623cec9ff41b50d7787892e002863aea0ce0c3
    role: context
  - path: reviews/structured/20261212T204508Z-savanna-chemical-endpoints-proposal/review.yaml
    sha256: 606b5f801276c42df5497968cdac68726177e2483fe75965b3ec26dcbca13304
    role: context
  - path: reviews/structured/20261212T204508Z-woodland-area-chemical-endpoints-proposal/review.yaml
    sha256: 9c214200e420349e0de9f254a82103bcca5d7e1075133a7692cfcc75996c5587
    role: context
  - path: reviews/structured/20261212T205219Z-desert-emitted-n2o-node-type-proposal/review.yaml
    sha256: 005d00d3933401bb4a79aef58a9857aedbaba12fa397d61429162956cfa09ef9
    role: context
  - path: reviews/structured/20261212T205626Z-farm-soil-nitrogen-pool-node-types/review.yaml
    sha256: 6a84d0ffb1c4a92c261092c6190352872ff922d494303f46736096402b6128c9
    role: context
  - path: reviews/structured/20261212T210239Z-forest-biomass-carbon-node-types/review.yaml
    sha256: 4e45f4046ce8e9f27bfd5cd21ebdf686b0ba7f4e655f2f87d07200b015aa40db
    role: context
  - path: reviews/structured/20261212T210504Z-boreal-biofilm-measured-pool-types/review.yaml
    sha256: d942186a8dc580cff98f257ee3266b97945ed716f0c9675ed393d3bfc6a87f9e
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_doormat_dust_curation.py
    sha256: 8b42f097eff0f40090c2a18c07eff091eec2718239fab6b1f25c6a8403cb9579
    role: context
targets:
- target_id: ENVO:00002138
  path: data/habitats/other/beach_sand.yaml
  label: beach sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/beach_sand.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact PREGO source decision, if present
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definitions, if present
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO associations
- target_id: habitatmech:GOLD.04d1069c2d
  path: data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
  label: wetland-upland transition freshwater marsh soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Native identity, hierarchy or source context
- target_id: habitatmech:GOLD.0a25c948fa
  path: data/habitats/terrestrial/riparian_soil.yaml
  label: unclassified riparian soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Displaced source-label treatment
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source path and node identity
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_soil.yaml
    role: Maintained applied causal graph and actual curation event
- target_id: habitatmech:GOLD.398aeb6c37
  path: data/habitats/engineered/dust.yaml
  label: indoor dust
  kind: generated
  record_class: HabitatRecord
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept grounding and identity decisions
  - repository: culturebotai/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Guarded GOLD context-parent contributions
  - repository: culturebotai/HabitatMech
    path: curation/term_requests.tsv
    role: Authored habitat definition and genus
  - repository: culturebotai/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Pinned ontology identities, labels, definitions and parent axioms
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained harmonization and deterministic generation
  - repository: culturebotai/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen GOLD paths, node IDs and ORGANISM counts
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dust.yaml
    role: Maintained applied causal graph and actual curation event
- target_id: habitatmech:GOLD.0fd615b360
  path: data/habitats/engineered/human_waste.yaml
  label: human solid excreta waste
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: docs/CURATION.md
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: docs/record-review-profile.md
    role: Native curation, source context or historical observation
  - repository: CultureBotAI/HabitatMech
    path: reviews/structured/20261011T120208Z-human_waste/review.yaml
    role: Native curation, source context or historical observation
- target_id: ENVO:00000114
  path: data/habitats/terrestrial/agricultural_field.yaml
  label: agricultural field
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: GOLD.ad99a95e91 and PREGO.4f711a5815 ITEM review rows
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Applied exact GOLD path parent-contribution exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_field.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Canonical definition, labels and source synonyms
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Independent field genus
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen GOLD path and organism counts
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO taxon aggregation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Ranked PREGO associations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record owner
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Applied record-scoped restoration of three ENVO synonym scopes
- target_id: ENVO:01001206
  path: data/habitats/other/grassland_ecosystem.yaml
  label: grassland ecosystem
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: BacDive.30a8423501 ITEM review
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Preserved upstream CLOSE mapping
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_isolation_sources.tsv
    role: Frozen strain count
  - repository: CultureBotAI/HabitatMech
    path: data/raw/bacdive_source_taxa.tsv
    role: Ranked strain associations
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported annotation scope, if needed
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_ecosystem.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated owner
- target_id: ENVO:00000109
  path: data/habitats/terrestrial/woodland_area.yaml
  label: woodland area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: PREGO item decisions, if reviewed
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/woodland_area.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope where supported
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native definition and ontology source labels
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source association and synonym inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Ranked source associations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
- target_id: ENVO:00000261
  path: data/habitats/terrestrial/savanna.yaml
  label: savanna
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: PREGO item decisions, if reviewed
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/savanna.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope where supported
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native definition and ontology source labels
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source association and synonym inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Ranked source associations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
- target_id: ENVO:00000097
  path: data/habitats/terrestrial/desert_area.yaml
  label: desert area
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: PREGO item decisions, if reviewed
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_area.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope where supported
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native definition and ontology source labels
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source association and synonym inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Ranked source associations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
- target_id: ENVO:00000255
  path: data/habitats/terrestrial/flood_plain.yaml
  label: flood plain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: PREGO item decisions, if reviewed
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/flood_plain.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Record-specific annotation scope where supported
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native definition and ontology source labels
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source association and synonym inventory
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Ranked source associations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation
- target_id: ENVO:00002191
  path: data/habitats/other/animal_litter.yaml
  label: animal litter
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_litter.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level curation decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: source-qualified annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: ontology label, definition and parent identity inputs
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: source habitat association summary
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association rows
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: native record generation
- target_id: ENVO:00003860
  path: data/habitats/other/pig_manure.yaml
  label: pig manure
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pig_manure.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level curation decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: source-qualified annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: ontology label, definition and parent identity inputs
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: source habitat association summary
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association rows
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: native record generation
- target_id: ENVO:00003031
  path: data/habitats/other/animal_manure.yaml
  label: animal manure
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_manure.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: item-level curation decisions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: source-qualified annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: ontology label, definition and parent identity inputs
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: source habitat association summary
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association rows
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: native record generation
- target_id: ENVO:01001357
  path: data/habitats/terrestrial/desert.yaml
  label: desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00005800
  path: data/habitats/terrestrial/desert_sand.yaml
  label: desert sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.e2cd238930
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  label: desert soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00005749
  path: data/habitats/terrestrial/farm_soil.yaml
  label: farm soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.452b64e218
  path: data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
  label: temperate forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.bcf29a5536
  path: data/habitats/terrestrial/bulk_soil__865abf7b.yaml
  label: forest bulk soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.fa541933af
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  label: temperate forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.ef5c9d42f2
  path: data/habitats/terrestrial/tree_plantation.yaml
  label: tree plantation soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Maintained applied causal graph and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.fd21f91e1f
  path: data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
  label: boreal forest soil B horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained tracer-pool and mycelial-biomass endpoints with actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.331b32cbb4
  path: data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  label: soil biofilm
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Maintained soil-biofilm treatment and material endpoints with actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: Application fidelity and scientific scope of the exact twenty-four-owner
    committed batch.
  selection: The twenty-four records in the reviewed application plan, with all eighteen
    predecessor proposals and twenty selected finding heads.
  coverage: partial
  population_size: 24
  reviewed_target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  exclusions:
  - target: Fresh exhaustive primary-source, taxon and entire-corpus reanalysis
    reason: Reuse the linked source assessments and stated limitations; this follow-up
      reassesses the applied content and technical acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/
  locator: Twenty-four complete applied records and generated diff
  summary: All twenty-four records and the full generated delta were read. Twenty-three
    graphs contain eighty-three nodes and fifty-nine edges; thirteen graphs are new
    and ten existing graphs have twelve measured endpoints corrected. The human-waste
    owner receives citation-note repairs only. The other 3194 records remain byte-identical.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: edd20972cbb0f146d1df69537243de03c8087d31f62b007cabdb46cdee87b5bc
- evidence_id: E2
  kind: validation
  reference: scripts/run_qc.py
  locator: Actual complete committed gate at 5536409ae824f2227103baaea1b50b56f1b974e0
  summary: The full quality gate exited zero at the same clean starting and ending
    commit. This verifies the recorded implementation gates, not scientific completeness
    of all habitat mechanisms.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: da025758791d17b70e98bd9a6415f60bfab938afe52388e68fc086a15c89be13
- evidence_id: E3
  kind: record_content
  reference: curation/
  locator: Four authoritative tables and twenty-three applied overlays
  summary: The reviewed 27 authoritative paths were applied and regenerated through
    the native workflow. Eighteen synonym corrections, the agricultural-field parent
    exclusion, two bounded definition repairs and human-waste citation withdrawal
    preserve stated remaining identity and source-provenance gaps.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 2b30f39390a57ad865372b499492b78235bba7c5ef5bde97dcb81cba17db89bb
- evidence_id: E4
  kind: validation
  reference: scripts/run_shared_evidence_validator.py
  locator: Applied strict evidence check
  summary: The strict evidence check passes with its unchanged pre-existing exception
    ledger. Its summary reports 899 validated quotations, 902 unquoted items, 28 known
    missing-cache findings, one known unsupported-reference finding and 157 known
    snippet findings. No new exception is introduced; notes remain subject to scientific
    review.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 823bcad2e3b3bfa21e8711a577f26bd42acfb0f98f3acb64ebf218f8b5439507
- evidence_id: E5
  kind: validation
  reference: conf/id_label_targets.yaml
  locator: Applied ontology-label correspondence
  summary: The configured ontology-label gate passed. Identifier-to-label agreement
    does not independently establish habitat equivalence or source membership.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 7b33e38ebeb23fbcbdaf51e78492f797195aa39dc3597f5b702a8b827b877dfe
- evidence_id: E6
  kind: record_content
  reference: pages/
  locator: Rendered scientific prose and generated products
  summary: All 1207 lines of changed habitat-page visible prose and 17 changed term-request
    lines were read. Graph descriptions, nodes, edges and evidence notes propagate
    to twenty-four unchanged URLs. All 3218 map identifiers and metadata are preserved
    except three expected input text hashes; regenerated coordinates were machine-checked.
    Embedded map points equal the external file and the remaining map HTML is unchanged.
    No independent visual layout review is asserted.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 082e58b697fe74417cbf527d8cec15fef469508cf41de112edd6fdb62cadd1e1
- evidence_id: E7
  kind: record_content
  reference: history/
  locator: Thirty-four actual append-only curation-history records
  summary: All thirty-four native histories were read. Twenty-three graph events and
    eleven table-change histories record actual curation; this scientific follow-up
    creates no additional curation event or native status promotion.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: bf613e5122acfe74de4da9c747af04dedbd718ebe6cfd6d5772a8e5496dc8dee
- evidence_id: E8
  kind: validation
  reference: tests/test_doormat_dust_curation.py
  locator: Applied regression repair
  summary: The old exact house-dust requirement was replaced by assertions that the
    removed aliases remain absent. Existing dust identity, count and parent checks
    and the separate scrubber-biofilm exact-alias assertion are retained. Focused
    tests and lint passed before the complete gate.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 5e005dc86f460405c652be1c45c1747c465388f6f21924a125cce7338608c2bf
- evidence_id: E9
  kind: record_content
  reference: reviews/structured/
  locator: All canonical finding heads for the twenty selected issue keys
  summary: An ignored-file-independent traversal of all 2659 canonical review bundles
    found twenty current heads for the twenty selected issue keys. Each is the corresponding
    saved proposal finding. All predecessor targets and exact identities are retained
    in this follow-up. Of 97 distinct predecessor inputs, the 38 changed paths belong
    to the reviewed application; this is a scoped content reassessment, not replacement
    of old review hashes.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 4989a4a3876c8a670c2235160542689a62541bd3252b6914b06122e120bfdb7a
- evidence_id: P1
  kind: prior_review
  reference: reviews/structured/20261212T194040Z-beach-sand-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: A two-node, one-edge culture-assay proposal remains supported in its bounded
    beach-sand experiment. The corrected figure remains uninspected. The current combined
    five-owner projection preserves all 3213 other complete concepts; application
    and acceptance remain pending. Original acquisition, figure-access, assay, replication
    and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: b5ae619e9f905861104631b152fb67f7e1e6eab592c9aa83f699d987fb1b64b3
- evidence_id: P2
  kind: prior_review
  reference: reviews/structured/20261212T194040Z-freshwater-transition-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The selected freshwater-edge soil has a three-node, two-edge proposal for
    oxygen-protocol effects on net gas accumulation. Original methods and complete
    Figures 7-8 were reread. Incubation triplicates do not establish field replication.
    The current composition is compatible; the gap finding remains open pending application.
    Original acquisition, figure-access, assay, replication and taxonomy limitations
    remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: cdd9f9a88c91c05612d290fbeb2245703a94ead5f4b3a970ab7586aa068d9965
- evidence_id: P3
  kind: prior_review
  reference: reviews/structured/20261212T194040Z-riparian-current-precision-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The two-row definition correction and one-edge assay proposal remain bounded
    to nominal riparian soil. The candidate now retains five site composites without
    assigning fifteen cores per site. The current composition preserves prior corrections;
    the major source-material finding remains open. Original acquisition, figure-access,
    assay, replication and taxonomy limitations remain attributed to that historical
    assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: dda566911f128e0134fb941b1336769a2f5667cd5e217f538b9b036aa50e71de
- evidence_id: P4
  kind: prior_review
  reference: reviews/structured/20261212T194040Z-indoor-dust-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The two-row definition/alias correction and one-edge laboratory humidity
    example remain supported in their stated scope. Original selected XML and PDF
    pages 5-6 were reread. Heterogeneous GOLD source membership remains unresolved;
    the current composition does not establish source-wide mechanism coverage. Original
    acquisition, figure-access, assay, replication and taxonomy limitations remain
    attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 8e93f8ce9451e18045ab708e3fc29b31dbf1e5dd8e67f0119423f2d31e6ae469
- evidence_id: P5
  kind: prior_review
  reference: reviews/structured/20261212T194040Z-human-waste-current-citation-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: Two guarded row changes withdraw unrelated citations without replacing
    the unresolved habitat definition or adding a graph. The current composition preserves
    all other owner fields. Both findings remain open before application; source scope
    will remain unresolved after citation withdrawal. Original acquisition, figure-access,
    assay, replication and taxonomy limitations remain attributed to that historical
    assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 91b2afd873fcc9b2136323915a54427ba9a51ed9febb95d649a5bad6ed73bea2
- evidence_id: P6
  kind: prior_review
  reference: reviews/structured/20261212T195003Z-agricultural-field-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The four-node, three-edge field-regimen proposal preserves opposite phase-specific
    N2O responses and the null annual comparison. One GOLD context-parent exclusion
    and three typed-synonym corrections remain unapplied; both findings remain open.
    Current ten-owner composition preserves all 3208 other complete concepts. Original
    acquisition, figure-access, assay, replication and taxonomy limitations remain
    attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 4bc323ba57212dd9344727c40070dcf3839c2d8b40ec03bf3e75a074732cd4ad
- evidence_id: P7
  kind: prior_review
  reference: reviews/structured/20261212T195003Z-grassland-ecosystem-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: Four chamber-protocol response edges and six guarded related-synonym corrections
    remain supported in their stated scope. The capitalized Grassland source collision
    remains unresolved. The renewed current composition preserves the first five material
    proposals; application and acceptance remain pending. Original acquisition, figure-access,
    assay, replication and taxonomy limitations remain attributed to that historical
    assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: dd5078edd4568e214c899c2d6e4fa7db06433c31cb34d3e2f2594615bdb7f957
- evidence_id: P8
  kind: prior_review
  reference: reviews/structured/20261212T204508Z-woodland-area-chemical-endpoints-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The private graph now represents 3 measured chemical pools as CHEMICAL
    nodes. All edge IDs, source interpretations and non-graph projected components
    are preserved. Fourteen-owner composition leaves 3204 other complete concepts
    unchanged. The existing synonym finding remains open; application and final acceptance
    remain pending. Original acquisition, figure-access, assay, replication and taxonomy
    limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 9c214200e420349e0de9f254a82103bcca5d7e1075133a7692cfcc75996c5587
- evidence_id: P9
  kind: prior_review
  reference: reviews/structured/20261212T204508Z-savanna-chemical-endpoints-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The private graph now represents one measured chemical pool as a CHEMICAL
    node. All edge IDs, source interpretations and non-graph projected components
    are preserved. Fourteen-owner composition leaves 3204 other complete concepts
    unchanged. The existing synonym finding remains open; application and final acceptance
    remain pending. Original acquisition, figure-access, assay, replication and taxonomy
    limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 606b5f801276c42df5497968cdac68726177e2483fe75965b3ec26dcbca13304
- evidence_id: P10
  kind: prior_review
  reference: reviews/structured/20261212T204508Z-desert-area-chemical-endpoints-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The private graph now represents one measured chemical pool as a CHEMICAL
    node. All edge IDs, source interpretations and non-graph projected components
    are preserved. Fourteen-owner composition leaves 3204 other complete concepts
    unchanged. The existing synonym finding remains open; application and final acceptance
    remain pending. Original acquisition, figure-access, assay, replication and taxonomy
    limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 62598fca1e36e5aefbb7f45910623cec9ff41b50d7787892e002863aea0ce0c3
- evidence_id: P11
  kind: prior_review
  reference: reviews/structured/20261212T195446Z-flood-plain-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: The corrected two-edge soil-assay example composes with the ten queued
    material/area owners while preserving all 3207 other complete concepts. Original
    selected Methods, Results and Figure 4 were reread. The bottomland synonym collision
    remains open; the proposal remains unapplied and receives no completed-coverage
    credit. Original acquisition, figure-access, assay, replication and taxonomy limitations
    remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: bc71927d5c69bf3b9c68371f93abd0ef29fdf8ef9a41c920b66e6a11ac62b991
- evidence_id: P12
  kind: prior_review
  reference: reviews/structured/20261212T201350Z-animal-litter-current-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: A private three-node, two-edge example fits the animal-litter class and
    composes with eleven queued owners. All 3206 other complete concepts remain unchanged.
    One bounded PREGO provenance finding remains open. Maintained application and
    applied acceptance remain pending. Original acquisition, figure-access, assay,
    replication and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 7bd87d888dd35ed05f6f9c88606d1f112803731d5a318f2cde4c293cc144f82a
- evidence_id: P13
  kind: prior_review
  reference: reviews/structured/20261212T204311Z-pig-manure-acidification-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: A private four-node, three-edge example is supported by the selected two-week
    acidification experiment. Its whole projection composes with thirteen queued owners.
    One minor missing-label provenance finding remains open; application and final
    acceptance are pending. Original acquisition, figure-access, assay, replication
    and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 333a76c9b83ddc5698a1e3db66d0f001a35acc57fec1763babdd2418fda2582f
- evidence_id: P14
  kind: prior_review
  reference: reviews/structured/20261212T204311Z-animal-manure-acidification-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: A private four-node, three-edge example is supported by the selected two-week
    acidification experiment. Its whole projection composes with thirteen queued owners.
    One minor missing-label provenance finding remains open; application and final
    acceptance are pending. Original acquisition, figure-access, assay, replication
    and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: cf224d76ef374fdea287a48f1735868b6591bfc208a95b8bcfc36298aea1ecde
- evidence_id: P15
  kind: prior_review
  reference: reviews/structured/20261212T205219Z-desert-emitted-n2o-node-type-proposal/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: Three existing graphs contain one confirmed emitted-N2O node-type mismatch
    each. Private corrections preserve every edge and all unrelated record content.
    One shared minor finding remains open pending maintained application and acceptance;
    no new graph coverage is claimed. Original acquisition, figure-access, assay,
    replication and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 005d00d3933401bb4a79aef58a9857aedbaba12fa397d61429162956cfa09ef9
- evidence_id: P16
  kind: prior_review
  reference: reviews/structured/20261212T205626Z-farm-soil-nitrogen-pool-node-types/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: A private correction changes only two farm-soil nitrogen-pool node types.
    Full native projection preserves all other target content and 3217 unrelated complete
    concepts. One minor finding remains open pending maintained application and acceptance.
    Original acquisition, figure-access, assay, replication and taxonomy limitations
    remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 6a84d0ffb1c4a92c261092c6190352872ff922d494303f46736096402b6128c9
- evidence_id: P17
  kind: prior_review
  reference: reviews/structured/20261212T210239Z-forest-biomass-carbon-node-types/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: Four private one-field corrections represent operational biomass-carbon
    pools as CHEMICAL. Full native projection preserves every other target component
    and 3214 unrelated complete concepts. One minor shared finding remains open pending
    maintained application and acceptance. Original acquisition, figure-access, assay,
    replication and taxonomy limitations remain attributed to that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: 4e45f4046ce8e9f27bfd5cd21ebdf686b0ba7f4e655f2f87d07200b015aa40db
- evidence_id: P18
  kind: prior_review
  reference: reviews/structured/20261212T210504Z-boreal-biofilm-measured-pool-types/review.yaml
  locator: Immutable source assessment and experimental scope
  summary: Three explicit material-pool nodes have validated private CHEMICAL corrections.
    A separate mycelial-biomass STATE mismatch remains unresolved. Two minor findings
    remain open; no maintained application or new coverage is claimed. Original acquisition,
    figure-access, assay, replication and taxonomy limitations remain attributed to
    that historical assessment.
  accessed_at: '2026-12-13T12:12:43Z'
  support: supports
  snapshot_sha256: d942186a8dc580cff98f257ee3266b97945ed716f0c9675ed393d3bfc6a87f9e
checks:
- check_id: C1
  name: Complete committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual complete gate at 5536409ae824f2227103baaea1b50b56f1b974e0; terminal
    result and log hash verified.
- check_id: C2
  name: 'records: strict'
  command: just validate-strict data/habitats/other/beach_sand.yaml data/habitats/terrestrial/wetland_upland_transition_freshwater_marsh_soil.yaml
    data/habitats/terrestrial/riparian_soil.yaml data/habitats/engineered/dust.yaml
    data/habitats/engineered/human_waste.yaml data/habitats/terrestrial/agricultural_field.yaml
    data/habitats/other/grassland_ecosystem.yaml data/habitats/terrestrial/woodland_area.yaml
    data/habitats/terrestrial/savanna.yaml data/habitats/terrestrial/desert_area.yaml
    data/habitats/terrestrial/flood_plain.yaml data/habitats/other/animal_litter.yaml
    data/habitats/other/pig_manure.yaml data/habitats/other/animal_manure.yaml data/habitats/terrestrial/desert.yaml
    data/habitats/terrestrial/desert_sand.yaml data/habitats/terrestrial/desert__f8795d72.yaml
    data/habitats/terrestrial/farm_soil.yaml data/habitats/terrestrial/bulk_soil__0af1a50e.yaml
    data/habitats/terrestrial/bulk_soil__865abf7b.yaml data/habitats/terrestrial/temperate_forest_soil.yaml
    data/habitats/terrestrial/tree_plantation.yaml data/habitats/terrestrial/b_horizon_subsoil__651ed64d.yaml
    data/habitats/terrestrial/biofilm__b8c0edc9.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 e105d4a2af99a8db28a68b8fc17a07325d34cc9d9c4d8d82434dd551d58b58e6.
    This technical result is not a scientific coverage assertion.
- check_id: C3
  name: 'records: reproduction'
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae.
    This technical result is not a scientific coverage assertion.
- check_id: C4
  name: 'records: floor'
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
    This technical result is not a scientific coverage assertion.
- check_id: C5
  name: 'evidence: evidence'
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/twenty-four-evidence-applied
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 7bb3e3155106a5f1c0d8e0ca1802ca74bc0a7cefc7cb8ddf65aacbec67a3fe82.
    This technical result is not a scientific coverage assertion.
- check_id: C6
  name: 'ontology: ontology'
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 9404bb801d8ac8117a4d9a002e3e204436baea7f0e5d9d1aa62ac6f8e31ac5f6.
    This technical result is not a scientific coverage assertion.
- check_id: C7
  name: 'products: stats'
  command: just docs-stats
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c.
    This technical result is not a scientific coverage assertion.
- check_id: C8
  name: 'products: terms'
  command: just term-requests
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0.
    This technical result is not a scientific coverage assertion.
- check_id: C9
  name: 'products: map-inputs'
  command: just text-map-inputs --output .temp/soil-causal-20261210/twenty-four-text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 066e6a752729428526bf96285da3d101250f1d293ae8993b8c1d4434a46f64b3.
    This technical result is not a scientific coverage assertion.
- check_id: C10
  name: 'products: map-inspect'
  command: uv run python scripts/embedding_pipeline.py inspect --input .temp/soil-causal-20261210/twenty-four-text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 3e74f43053b28f398403f02f1e58230fe545bd931cd52da0d323009df8ac11a8.
    This technical result is not a scientific coverage assertion.
- check_id: C11
  name: 'products: map-embed'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py embed --input .temp/soil-causal-20261210/twenty-four-text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile-output .temp/soil-causal-20261210/twenty-four-text-map-profile.json
    --device cpu
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 c653010f30027bcbcb36f8e6b785079226a0223fe40125e5059bc74644f84c81.
    This technical result is not a scientific coverage assertion.
- check_id: C12
  name: 'products: map-project'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py project --input .temp/soil-causal-20261210/twenty-four-text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile .temp/soil-causal-20261210/twenty-four-text-map-profile.json
    --output data/text_map
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 66d88df4b98e50ce22bdfaaca791cd88e114920f77e78a8951c0ebce0b03adbe.
    This technical result is not a scientific coverage assertion.
- check_id: C13
  name: 'products: map-check'
  command: uv run python scripts/embedding_pipeline.py check --output data/text_map
    --input .temp/soil-causal-20261210/twenty-four-text-map-inputs.jsonl --cache .temp/soil-causal-20261210/text-map-vectors.sqlite
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 708fe7d32e833691a4a04937e18da88e03664e4f63926dc7f688e58a5e157fe5.
    This technical result is not a scientific coverage assertion.
- check_id: C14
  name: 'products: redirects'
  command: just redirects
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab.
    This technical result is not a scientific coverage assertion.
- check_id: C15
  name: 'products: render'
  command: just render
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5.
    This technical result is not a scientific coverage assertion.
- check_id: C16
  name: 'products: redirect-check'
  command: just redirects-check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002138
  - habitatmech:GOLD.04d1069c2d
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.398aeb6c37
  - habitatmech:GOLD.0fd615b360
  - ENVO:00000114
  - ENVO:01001206
  - ENVO:00000109
  - ENVO:00000261
  - ENVO:00000097
  - ENVO:00000255
  - ENVO:00002191
  - ENVO:00003860
  - ENVO:00003031
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  - ENVO:00005749
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  summary: Actual applied check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb.
    This technical result is not a scientific coverage assertion.
- check_id: C17
  name: 'regression: dust-tests'
  command: uv run pytest -q tests/test_doormat_dust_curation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  summary: Actual applied check; log SHA-256 015c4ab8e885720977091dd2f6a92fa28d092bad58bfa9f339d422941625a563.
    This technical result is not a scientific coverage assertion.
- check_id: C18
  name: 'regression: dust-lint'
  command: uv run ruff check tests/test_doormat_dust_curation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  summary: Actual applied check; log SHA-256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
    This technical result is not a scientific coverage assertion.
assessments:
- assessment_id: A1
  area: graph
  topic: 'beach sand: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002138
  evidence_ids:
  - E1
  - E2
  - E6
  - P1
  summary: Unseeded Lovers Point sand columns at 20 C in darkness; the selected response
    concerns days 10–21 after the first wetting sequence. Complete seawater treatment
    does not isolate moisture from nutrient effects.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1128/AEM.02278-08. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A2
  area: graph
  topic: 'wetland-upland transition freshwater marsh soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  evidence_ids:
  - E1
  - E2
  - E6
  - P2
  summary: Old Woman Creek freshwater wetland-upland edge soil from one homogenized
    pit, sampled at approximately 30 cm depth. Triplicate slurries were incubated
    for 21 days in darkness at 19–21 C. Replication was within this collected soil,
    not across field sites.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1371/journal.pone.0316341. Shared study placements are
    not independent replication, and no universal habitat response is inferred.'
- assessment_id: A3
  area: graph
  topic: 'unclassified riparian soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E6
  - P3
  summary: 'A bounded example of the nominal riparian-soil material: constructed streamside
    floodplain soil at Shatto Ditch, Indiana. This is not an experiment on the GOLD
    specimens and does not characterize pond microbial mats assigned to the same source
    node in a later snapshot. The same Roley experiment is represented for other applicable
    habitat records, not independent replication.'
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1029/2012JG001950. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A4
  area: graph
  topic: 'indoor dust: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  evidence_ids:
  - E1
  - E2
  - E6
  - P4
  summary: A laboratory example using indoor dust from an International Space Station
    housekeeping vacuum bag after return to Earth. It does not characterize every
    GOLD assignment, establish the identity of those specimens, or measure growth
    aboard the spacecraft.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1186/s40168-024-01864-3. Shared study placements are
    not independent replication, and no universal habitat response is inferred.'
- assessment_id: A5
  area: evidence
  topic: 'human solid excreta waste: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E2
  - E6
  - P5
  summary: Both maintained human-waste rows withdraw unrelated citation support. No
    graph or replacement source-wide definition claim is introduced.
  details: The fecal-only interpretation and night-soil equivalence remain provisional
    and are assessed as unresolved below.
- assessment_id: A6
  area: graph
  topic: 'agricultural field: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000114
  evidence_ids:
  - E1
  - E2
  - E6
  - P6
  summary: A randomized field experiment at Gatton, Queensland, during September 2013
    to September 2014, on a black Vertisol. Green beans, a sorghum catch crop, broccoli
    and lettuce were grown in succession. These responses describe this field and
    management regimen; annual N2O emissions did not differ significantly between
    treatments.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1038/srep43677. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A7
  area: graph
  topic: 'grassland ecosystem: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01001206
  evidence_ids:
  - E1
  - E2
  - E6
  - P7
  summary: A field example from a fenced, unmanaged grassland on the Chinese Loess
    Plateau after revegetation and secondary succession. Five exposed and five control
    plots were studied during 2015-2017. The protocol changes the microclimate together;
    it does not isolate temperature from drying or other chamber effects, establish
    a climax biome, or identify the original BacDive specimens.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1002/ece3.6862. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A8
  area: graph
  topic: 'woodland area: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000109
  evidence_ids:
  - E1
  - E2
  - E6
  - P8
  summary: A bounded laboratory example using organic-horizon material from a Picea
    abies forest in the Bohemian Forest. This tree-covered field source falls within
    the broader woodland-area owner. Four nearby field sites were pooled before the
    incubation; three laboratory replicates per harvest do not constitute four independent
    field treatments. The graph describes isotope fate in the prepared soil material,
    not the original PREGO specimens or a rate for every woodland.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1111/j.1574-6941.2012.01343.x. Shared study placements
    are not independent replication, and no universal habitat response is inferred.'
- assessment_id: A9
  area: graph
  topic: 'savanna: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000261
  evidence_ids:
  - E1
  - E2
  - E6
  - P9
  summary: A bounded laboratory example using three contrasting soils from tropical
    savanna ecosystems in Queensland, Australia. The experiment compares juvenile-rat
    burial with soil disturbed to simulate burial. It does not assign savanna vegetation,
    identify the original PREGO specimen, or separate soil-borne from cadaver-borne
    microbial contributions. The source's extracted primary text was inspected; original
    figure images were unavailable.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1016/j.apsoil.2008.03.010. Shared study placements are
    not independent replication, and no universal habitat response is inferred.'
- assessment_id: A10
  area: graph
  topic: 'desert area: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000097
  evidence_ids:
  - E1
  - E2
  - E6
  - P10
  summary: A laboratory example from the 0-10 cm soil compartment beneath creosote
    shrubs at Pinto Basin, site D in southern California. The source describes desert
    soils at an arid site with mean annual precipitation of 101 mm; Supplementary
    Table S1 identifies gravelly sand, Thermic Typic Haplargids, Cajon-Friedliver
    Complex. This supports an example within a desert area, without equating the area
    with its landform or sampled material. The same experiment also appears under
    separate desert, desert-sand and desert-soil owners; these views are not independent
    studies or replications. The graph does not assert that all desert areas have
    the measured response.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:38055826. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A11
  area: graph
  topic: 'flood plain: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000255
  evidence_ids:
  - E1
  - E2
  - E6
  - P11
  summary: Soil from constructed lateral floodplains at Shatto Ditch, Indiana, supplies
    an experimental example within an area subject to periodic flooding. The flood-plain
    region retains its identity; the experiment tests its sampled soil component.
    Experiment 2 compares added unfiltered stream water with no surface-water addition
    at base flow. Its response is the operational acetylene-block denitrification
    assay. Water addition changes moisture, nutrient supply and potentially introduced
    organisms together, so the graph does not isolate a mediator. The observed flood
    sequence is separate from this laboratory comparison. The experiment is also represented
    under floodplain-soil, riverside, riparian and catchment-soil owners; these graph
    placements are shared evidence rather than independent replication.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1029/2012JG001950. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A12
  area: graph
  topic: 'animal litter: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002191
  evidence_ids:
  - E1
  - E2
  - E6
  - P12
  summary: A bounded animal-litter example using mixed, de-caked sawdust bedding from
    one Kentucky broiler house before its fifth flock. Triplicate containers per treatment
    were incubated at 25 C. Reuse of the poultry-litter experiment is not independent
    replication or evidence for every animal-bedding material.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.2134/jeq2008.0024. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A13
  area: graph
  topic: 'pig manure: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00003860
  evidence_ids:
  - E1
  - E2
  - E6
  - P13
  summary: A bounded example of pig manure. Residual slurry was scraped from a finishing-pig
    facility in Foulum, Denmark, held at 5 C, then homogenized. Experiment B used
    500 g per one-litre flask and triplicate flasks per treatment, with wet air supplied
    to the headspaces at 1.3 L/min for two weeks. Initial acidification was to pH
    5.5; pH subsequently rose to about 5.75. No daily slurry additions or weekly removal
    occurred in this experiment. Reuse of this study across habitat owners is not
    independent replication or evidence for every manure material.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1371/journal.pone.0267693. Shared study placements are
    not independent replication, and no universal habitat response is inferred.'
- assessment_id: A14
  area: graph
  topic: 'animal manure: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E1
  - E2
  - E6
  - P14
  summary: A bounded example of animal manure. Residual slurry was scraped from a
    finishing-pig facility in Foulum, Denmark, held at 5 C, then homogenized. Experiment
    B used 500 g per one-litre flask and triplicate flasks per treatment, with wet
    air supplied to the headspaces at 1.3 L/min for two weeks. Initial acidification
    was to pH 5.5; pH subsequently rose to about 5.75. No daily slurry additions or
    weekly removal occurred in this experiment. Reuse of this study across habitat
    owners is not independent replication or evidence for every manure material.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.1371/journal.pone.0267693. Shared study placements are
    not independent replication, and no universal habitat response is inferred.'
- assessment_id: A15
  area: graph
  topic: 'desert: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01001357
  evidence_ids:
  - E1
  - E2
  - E6
  - P15
  summary: Krichels et al. tested gravelly sand collected beneath creosote shrubs
    at the Pinto Basin desert site in southern California. Eight soil samples were
    each split into control and chloroform-treated microcosms before wetting with
    labeled nitrate. The graph records treatment effects and tracer conversion in
    this soil compartment, not a universal property of every desert or sand habitat.
    The same experiment is contextualized under the separate desert-landform and desert-sand
    records; these are not independent studies or replications.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:38055826. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A16
  area: graph
  topic: 'desert sand: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00005800
  evidence_ids:
  - E1
  - E2
  - E6
  - P15
  summary: Krichels et al. tested gravelly sand collected beneath creosote shrubs
    at the Pinto Basin desert site in southern California. Eight soil samples were
    each split into control and chloroform-treated microcosms before wetting with
    labeled nitrate. The graph records treatment effects and tracer conversion in
    this soil compartment, not a universal property of every desert or sand habitat.
    The same experiment is contextualized under the separate desert-landform and desert-sand
    records; these are not independent studies or replications.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:38055826. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A17
  area: graph
  topic: 'desert soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E6
  - P15
  summary: Krichels et al. tested gravelly sand collected beneath creosote shrubs
    at the Pinto Basin desert site in southern California. Eight soil samples were
    each split into control and chloroform-treated microcosms before wetting with
    labeled nitrate. The graph records treatment effects and tracer conversion in
    this soil compartment, not a universal property of every desert or sand habitat.
    The same experiment is contextualized under the separate desert-landform, desert-sand
    and desert-soil records; these are not independent studies or replications. This
    owner denotes soil material in a desert environment. The selected gravelly-sand
    soil is an example within that scope; the material record is not equated with
    the desert landform.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:38055826. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A18
  area: graph
  topic: 'farm soil: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00005749
  evidence_ids:
  - E1
  - E2
  - E6
  - P16
  summary: Jia and Conrad 2009 collected soil from maize plots near Giessen, Germany,
    where maize, wheat and barley were rotated annually. This graph selects the 40-50
    cm soil layer and 28-day NH4HCO3-fed incubation, not the separate surface-soil
    stable-isotope-probing experiment. Soil was homogenized and sieved at 1 mm. Five
    grams dry-weight equivalent were incubated in 60 ml serum bottles at 25 degrees
    C in darkness and 60% maximum water-holding capacity. Following one day of preincubation
    at approximately 48% water-holding capacity with or without 100 Pa acetylene,
    NH4HCO3 solution supplied a nominal 100 micrograms ammonium-N per gram dry soil.
    Headspaces were flushed weekly with synthetic air, water loss was replaced and
    stated treatments were renewed. The selected contrast is acetylene present versus
    absent under the same ammonium-fed conditions. Three incubation replicates supplied
    each chemical assay; molecular samples were pooled across replicates and their
    qPCR repeats are not independent biological replication. At day 28, acetylene-treated
    samples had less KCl-extractable nitrate-N and more extractable ammonium-N than
    untreated controls. These are soil nitrogen pools, not gross nitrification rates,
    nitrogen leaching or gas fluxes. The graph does not infer the contribution of
    a particular taxon, amoA copy number or an isolated enzyme-inhibition mechanism
    from this contrast. This cropped-soil case meets the broad farm-soil class; representation
    of the same paper in agricultural soil does not constitute independent replication.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:19236445. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A19
  area: graph
  topic: 'temperate forest bulk soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.452b64e218
  evidence_ids:
  - E1
  - E2
  - E6
  - P17
  summary: Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation
    in the warm-temperate Xuzhou region of China. Forest gaps were established in
    May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or
    12 m) and three closed-canopy control plots separated by at least 100 m. Felling
    was accompanied by removal of plant debris around the gaps. This graph retains
    the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C
    endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre,
    at the boundary and beyond the opening; they were not three positions inside the
    gap. Five cores were composited at each station. Soil material from 0-20 cm was
    sampled after undecomposed litter removal; fine roots and soil within 2 mm of
    roots were separated from the remaining bulk soil, which was then sieved at 2
    mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction,
    using a carbon conversion factor of 0.45. The same study is represented for the
    generic and temperate source-qualified forest bulk-soil records; those graph applications
    are not independent experimental replication. This scoped experimental response
    does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism,
    taxon-specific mortality, or a response shared by every forest, gap size, season
    or location.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not
    independent replication, and no universal habitat response is inferred.'
- assessment_id: A20
  area: graph
  topic: 'forest bulk soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcf29a5536
  evidence_ids:
  - E1
  - E2
  - E6
  - P17
  summary: Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation
    in the warm-temperate Xuzhou region of China. Forest gaps were established in
    May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or
    12 m) and three closed-canopy control plots separated by at least 100 m. Felling
    was accompanied by removal of plant debris around the gaps. This graph retains
    the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C
    endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre,
    at the boundary and beyond the opening; they were not three positions inside the
    gap. Five cores were composited at each station. Soil material from 0-20 cm was
    sampled after undecomposed litter removal; fine roots and soil within 2 mm of
    roots were separated from the remaining bulk soil, which was then sieved at 2
    mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction,
    using a carbon conversion factor of 0.45. The same study is represented for the
    generic and temperate source-qualified forest bulk-soil records; those graph applications
    are not independent experimental replication. This scoped experimental response
    does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism,
    taxon-specific mortality, or a response shared by every forest, gap size, season
    or location.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not
    independent replication, and no universal habitat response is inferred.'
- assessment_id: A21
  area: graph
  topic: 'temperate forest soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E1
  - E2
  - E6
  - P17
  summary: Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation
    in the warm-temperate Xuzhou region of China. Forest gaps were established in
    May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or
    12 m) and three closed-canopy control plots separated by at least 100 m. Felling
    was accompanied by removal of plant debris around the gaps. This graph retains
    the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C
    endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre,
    at the boundary and beyond the opening; they were not three positions inside the
    gap. Five cores were composited at each station. Soil material from 0-20 cm was
    sampled after undecomposed litter removal; fine roots and soil within 2 mm of
    roots were separated from the remaining bulk soil, which was then sieved at 2
    mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction,
    using a carbon conversion factor of 0.45. The same study is represented for the
    generic and temperate source-qualified forest bulk-soil records; those graph applications
    are not independent experimental replication. This scoped experimental response
    does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism,
    taxon-specific mortality, or a response shared by every forest, gap size, season
    or location. This broader temperate forest-soil application retains the bulk fraction
    as an assay qualifier. It reuses the same Fei and Guan experiment as the existing
    generic and temperate bulk-soil graphs, not an additional independent study.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not
    independent replication, and no universal habitat response is inferred.'
- assessment_id: A22
  area: graph
  topic: 'tree plantation soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ef5c9d42f2
  evidence_ids:
  - E1
  - E2
  - E6
  - P17
  summary: Fei and Guan 2025 studied a 46-year-old Platycladus orientalis plantation
    in the warm-temperate Xuzhou region of China. Forest gaps were established in
    May 2016 in a randomized manner, with three replicate gaps per radius (4, 8 or
    12 m) and three closed-canopy control plots separated by at least 100 m. Felling
    was accompanied by removal of plant debris around the gaps. This graph retains
    the combined large-gap treatment (12 m radius) and the August 2017 bulk-soil microbial-biomass-C
    endpoint. Sampling stations were 12, 24 and 36 m due north of each gap centre,
    at the boundary and beyond the opening; they were not three positions inside the
    gap. Five cores were composited at each station. Soil material from 0-20 cm was
    sampled after undecomposed litter removal; fine roots and soil within 2 mm of
    roots were separated from the remaining bulk soil, which was then sieved at 2
    mm. Microbial biomass C was estimated by chloroform fumigation and K2SO4 extraction,
    using a carbon conversion factor of 0.45. The same study is also represented in
    generic and temperate forest bulk-soil records; those applications are not independent
    experimental replication. Here the endpoint remains the plantation soil bulk fraction,
    not the combined bulk and rhizosphere pool. This scoped experimental response
    does not establish an isolated light, warming, moisture, nutrient or enzyme mechanism,
    taxon-specific mortality, or a response shared by every forest, gap size, season
    or location.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: DOI:10.5424/fs/2025341-20913. Shared study placements are not
    independent replication, and no universal habitat response is inferred.'
- assessment_id: A23
  area: graph
  topic: 'boreal forest soil B horizon: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E2
  - E6
  - P18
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
    availability, organic matter chemistry or field soil depth. The reported mycelial-biomass
    endpoint is based on the study sampling system; it is not a census of all fungal
    biomass in intact forest subsoil. Detailed supplemental harvest Methods S1 could
    not be retrieved from the inspected public routes; no unverified conversion from
    mesh-bag mass to whole-layer mass is supplied. 13C in bulk soil and soil solution
    is retained as a separate tracer endpoint from clean mycelial mass. No causal
    edge is inferred from regressions among these responses. Natural magnesium and
    nitrogen isotope patterns and fungal amplicon associations do not by themselves
    identify a mineral-weathering enzyme or isolate a fungal species as the cause.
    Long-term carbon storage was not measured.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:37697631. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A24
  area: graph
  topic: 'soil biofilm: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.331b32cbb4
  evidence_ids:
  - E1
  - E2
  - E6
  - P18
  summary: A laboratory example of biofilms on soil particles from Hu et al. (2026).
    This graph is restricted to the reported wild-type Bacillus subtilis inoculation
    in Soil 1, a loamy sand, versus water-only controls after sterilization, incubation
    and drying. The two response edges are parallel treatment contrasts. They do not
    establish that extracted EPS alone mediates the water-sorption response, a specific
    gene is necessary, or every natural soil biofilm behaves similarly. Exact strain
    identifiers and mutant construction are unresolved; no gene or protein instance
    is assigned.
  details: 'Applied content preserves the reviewed experimental and measurement scope.
    Active references: PMID:41942443. Shared study placements are not independent
    replication, and no universal habitat response is inferred.'
- assessment_id: A25
  area: scope
  topic: Riparian source-wide material scope remains unresolved
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P3
  summary: The unsupported absence-of-classification restriction is removed from both
    maintained rows and the generated definition. The five later pond-mat witnesses
    and source-wide material extension remain unresolved; the Roley soil assay does
    not characterize them.
- assessment_id: A26
  area: scope
  topic: Indoor-dust source-wide material identity remains unresolved
  outcome: concern
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P4
  summary: The settling/composition restrictions and exact residential house-dust
    alias are removed. The nominal indoor-dust identity remains provisional because
    heterogeneous GOLD assignments and historical membership have not been reconciled.
- assessment_id: A27
  area: identity
  topic: The source-level basis for fecal-only scope remains unestablished
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0fd615b360
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P5
  summary: Citation withdrawal supplies no missing source crosswalk. The human-excreta
    definition and exact night-soil synonym remain provisional; no graph is added
    to this owner.
- assessment_id: A28
  area: scope
  topic: Capitalized Grassland retains a synonym-source collision
  outcome: concern
  target_ids:
  - ENVO:01001206
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P7
  summary: Six singleton-source related synonyms are corrected. Capitalized Grassland
    still collides with a BacDive related annotation; a source-preserving native representation
    is required for the remaining ENVO scope.
- assessment_id: A29
  area: scope
  topic: Twenty-three ENVO synonyms still need source-preserving corrections
  outcome: concern
  target_ids:
  - ENVO:00000109
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P8
  summary: Eight singleton-source synonyms are corrected. Twenty-three ENVO aliases
    that also carry PREGO annotations remain unresolved; twenty-one have occupied
    related keys and brigalow/pine grove require narrow scope.
- assessment_id: A30
  area: scope
  topic: Savannah retains a synonym-source collision
  outcome: concern
  target_ids:
  - ENVO:00000261
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P9
  summary: The grassland alias is corrected to related. The savannah ENVO/PREGO collision
    remains unresolved and neither source attribution may be discarded.
- assessment_id: A31
  area: grounding
  topic: Related arid-region synonym is represented as exact
  outcome: concern
  target_ids:
  - ENVO:00000097
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P10
  summary: The arid region ENVO/PREGO collision is unchanged. A new graph does not
    validate the inflated exact equivalence or authorize dropping a source.
- assessment_id: A32
  area: grounding
  topic: Related bottomland synonym is emitted as exact
  outcome: concern
  target_ids:
  - ENVO:00000255
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P11
  summary: The bottomland ENVO/PREGO collision is unchanged. The scoped floodplain-soil
    assay does not repair the synonym representation.
- assessment_id: A33
  area: provenance
  topic: Unlabeled termite association lacks inspected sample-level role evidence
  outcome: concern
  target_ids:
  - ENVO:00002191
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P12
  summary: The unlabeled rank-18 taxid 36987 association and original sample role
    remain unresolved. The poultry-bedding experiment neither uses it as a mediator
    nor establishes characteristic microbial residence.
- assessment_id: A34
  area: provenance
  topic: Ranked associations retain missing scientific labels
  outcome: concern
  target_ids:
  - ENVO:00003860
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P13
  summary: The rank-25 taxid 36987 associations remain unlabeled and their sample
    roles unverified. The residual-slurry experiment supplies no taxonomic provenance
    repair.
- assessment_id: A35
  area: provenance
  topic: Ranked associations retain missing scientific labels
  outcome: concern
  target_ids:
  - ENVO:00003031
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P14
  summary: The rank-1/2 taxids 100671 and 10090 retain missing scientific labels and
    unverified original sample roles. The new acidification graph makes no microbial
    or host-status claim about them.
- assessment_id: A36
  area: graph
  topic: Reported mycelial biomass does not denote a cellular steady state
  outcome: concern
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P18
  summary: The mycelial-biomass endpoint still uses STATE. Supplemental scaling and
    a faithful native replacement remain unverified; the separate tracer-pool changes
    do not resolve this finding.
findings:
- finding_id: F1
  issue_key: gold-04d1069c2d-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Freshwater-transition oxygen-treatment graph is applied
  description: 'Historical proposal finding: The maintained owner still has no graph.
    Ward et al. now supplies matching boundary-soil oxygen treatments and replicated
    gas endpoints; the private two-edge proposal is supported in that laboratory scope.
    The earlier Patel assay limitations are not repaired by this different study.
    Application, actual history and acceptance gates remain outstanding. Current applied
    assessment: The Ward oxygen-protocol graph is applied with two measured gas-accumulation
    responses. Its single collected soil and laboratory replication limits remain
    explicit; the older Patel limitations are not repaired or reused as causal support.'
  target_ids:
  - habitatmech:GOLD.04d1069c2d
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wetland_upland_transition_freshwater_marsh_soil.yaml
    role: Maintained applied oxygen-protocol graph and actual curation event
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap, not an invalid identity or schema
    violation.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T194040Z-freshwater-transition-current-proposal
    finding_id: F1
  disposition_reason: The Ward oxygen-protocol graph is applied with two measured
    gas-accumulation responses. Its single collected soil and laboratory replication
    limits remain explicit; the older Patel limitations are not repaired or reused
    as causal support. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F2
  issue_key: habitatmech-gold.0a25c948fa-unclassified-material-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Riparian source-wide material scope remains unresolved
  description: 'Historical proposal finding: The current definition still infers absence
    of pedological or vegetation classification from an upstream Unclassified value.
    A private two-row correction removes that restriction and stops asserting ecological
    distinctness of source branches. The five later pond-mat witnesses remain unresolved.
    They are not counted in this frozen record, and the scoped Roley soil experiment
    does not characterize those specimens. The correction and graph are not yet applied;
    the prior major finding remains open. Current applied assessment: The unsupported
    absence-of-classification restriction is removed from both maintained rows and
    the generated definition. The five later pond-mat witnesses and source-wide material
    extension remain unresolved; the Roley soil assay does not characterize them.'
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  field_paths:
  - definition
  - source_attestations
  - curation_history.changes
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept interpretation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-label treatment
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/SKILL.md
  native_severity: major
  normalization_reason: Unsupported identity restrictions and heterogeneous source
    material affect the applicability of a habitat-wide mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T194040Z-riparian-current-precision-proposal
    finding_id: F1
- finding_id: F3
  issue_key: habitatmech-gold.398aeb6c37-definition-sampling-composition
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Indoor-dust source-wide material identity remains unresolved
  description: 'Historical proposal finding: The current record still requires settled
    interior-surface material with a conjunction of particle origins and equates house
    dust with indoor dust. Two private row changes remove those restrictions and the
    exact residential alias. They retain the provisional nominal indoor-dust identity,
    without certifying heterogeneous GOLD assignments. A separate laboratory vacuum-dust
    example is supported for that nominal material. The proposed changes remain unapplied
    and do not resolve historical membership or source-wide material equivalence.
    Current applied assessment: The settling/composition restrictions and exact residential
    house-dust alias are removed. The nominal indoor-dust identity remains provisional
    because heterogeneous GOLD assignments and historical membership have not been
    reconciled.'
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  field_paths:
  - definition
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P4
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material identity, hierarchy or synonym scope needs supported
    maintained-input curation.
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: curation/decisions.tsv
    role: Original material and collection scope
  - repository: culturebotai/HabitatMech
    path: curation/term_requests.tsv
    role: Authored provisional indoor-dust definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1718
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T194040Z-indoor-dust-current-proposal
    finding_id: F1
- finding_id: F4
  issue_key: gold-0fd615b360-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Active definition evidence cites two unrelated publications
  description: 'Historical proposal finding: Both maintained rows still contain the
    two unrelated citations. The proposed exact-row correction withdraws them and
    explicitly retains the unresolved habitat interpretation. The correction is not
    applied, so the finding remains open. Current applied assessment: Both maintained
    rows explicitly withdraw the two unrelated publication identifiers. Their historical
    identities and the unresolved human-excreta interpretation remain recorded; no
    replacement graph or source-wide definition support is inferred.'
  target_ids:
  - habitatmech:GOLD.0fd615b360
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2478
  rule_id: 'docs/CURATION.md: evidence must support the curated source interpretation'
  normalization_reason: Materially unrelated active evidence is a major curation defect;
    historical event text must remain immutable.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T194040Z-human-waste-current-citation-proposal
    finding_id: F1
  disposition_reason: Both maintained rows explicitly withdraw the two unrelated publication
    identifiers. Their historical identities and the unresolved human-excreta interpretation
    remain recorded; no replacement graph or source-wide definition support is inferred.
    The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F5
  issue_key: gold-0fd615b360-fecal-only-definition-scope
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: The source-level basis for fecal-only scope remains unestablished
  description: 'Historical proposal finding: The later definition and exact night-soil
    synonym narrow a source whose prior review left its extension unresolved. Current
    source rows and the two unrelated citations do not supply the missing crosswalk.
    This finding concerns insufficient support, not proof that the fecal interpretation
    is false. Current applied assessment: Citation withdrawal supplies no missing
    source crosswalk. The human-excreta definition and exact night-soil synonym remain
    provisional; no graph is added to this owner.'
  target_ids:
  - habitatmech:GOLD.0fd615b360
  field_paths:
  - definition
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2478
  rule_id: 'docs/CURATION.md: identity must follow exact source scope'
  normalization_reason: A source-extension gap affects which experiments can be attached.
    Do not infer a replacement scope from a similar material label.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T194040Z-human-waste-current-citation-proposal
    finding_id: F2
- finding_id: F6
  issue_key: envo-00000114-gold-terrestrial-biome-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: GOLD location context becomes a broader-habitat assertion
  description: 'Historical proposal finding: The current agricultural field has terrestrial
    biome as a parent even though the GOLD immediate parent supplies environmental
    context. A guarded exclusion removes only GOLD.ad99a95e91 at the exact source
    path and preserves the independent field genus. The correction is prepared but
    unapplied. Current applied assessment: The exact GOLD source-path exclusion removes
    the terrestrial-biome location contribution while retaining the independent field
    superclass and both source attestations.'
  target_ids:
  - ENVO:00000114
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD.ad99a95e91 parent-contribution guard
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T195003Z-agricultural-field-current-proposal
    finding_id: F1
  disposition_reason: The exact GOLD source-path exclusion removes the terrestrial-biome
    location contribution while retaining the independent field superclass and both
    source attestations. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F7
  issue_key: envo-00000114-flattened-ontology-synonym-scopes
  category: scope
  severity: major
  status: resolved
  certainty: confirmed
  title: Three imported ontology synonym scopes are incorrectly exact
  description: 'Historical proposal finding: The current OLS response explicitly types
    cropland and grassland as related synonyms and agricultural site as broad. The
    maintained record instead lists all three as exact. Three guarded private corrections
    restore the source scopes and preserve both direct agricultural-field source mappings.
    The original source inventories and global lexical extraction are unchanged. Current
    applied assessment: All three record-scoped corrections restore the inspected
    ENVO scopes: agricultural site broad, cropland and grassland related. Neither
    direct agricultural-field source mapping nor the global lexical index is changed.'
  target_ids:
  - ENVO:00000114
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Three exact ENVO:00000114 synonym text/source/old-scope tuples
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T195003Z-agricultural-field-current-proposal
    finding_id: F2
  disposition_reason: 'All three record-scoped corrections restore the inspected ENVO
    scopes: agricultural site broad, cropland and grassland related. Neither direct
    agricultural-field source mapping nor the global lexical index is changed. The
    exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and
    has passed full QC. This local disposition does not close any external issue.'
- finding_id: F8
  issue_key: envo-01001206-flattened-ontology-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Capitalized Grassland retains a synonym-source collision
  description: 'Historical proposal finding: Current OLS typed annotations contradict
    seven exact-synonym scopes in the maintained record. Six can be corrected with
    guarded rows. Capitalized Grassland additionally has a BacDive related annotation;
    the native correction helper rejects this collision and the text/scope dictionary
    cannot preserve both sources by a simple overwrite. The six prepared changes are
    unapplied and the seventh needs a source-preserving representation. Current applied
    assessment: Six singleton-source related synonyms are corrected. Capitalized Grassland
    still collides with a BacDive related annotation; a source-preserving native representation
    is required for the remaining ENVO scope.'
  target_ids:
  - ENVO:01001206
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Six guarded source/text/old-scope corrections; seventh requires source-preserving
      representation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict correction preconditions prevent overwriting a distinct source annotation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Current synonym dictionary keyed by text and scope, with a single source
      value
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T195003Z-grassland-ecosystem-current-proposal
    finding_id: F1
- finding_id: F9
  issue_key: envo-00000109-flattened-ontology-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Twenty-three ENVO synonyms still need source-preserving corrections
  description: 'Historical proposal finding: The original ENVO stanza contradicts
    all thirty-one current ENVO exact annotations. Eight singleton-source corrections
    are prepared. Twenty-three additional names also have PREGO related annotations,
    so the native helper rejects their correction. Twenty-one requested related keys
    are already occupied; brigalow and pine grove need narrow scope and encounter
    the text-level guard without an occupied destination. A source-preserving change
    is required before restoring the remaining scopes. Current applied assessment:
    Eight singleton-source synonyms are corrected. Twenty-three ENVO aliases that
    also carry PREGO annotations remain unresolved; twenty-one have occupied related
    keys and brigalow/pine grove require narrow scope.'
  target_ids:
  - ENVO:00000109
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Eight applied exact guarded rows; twenty-three additional ENVO scopes remain
      unresolved
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict text-level precondition rejects the twenty-three existing multiple-source
      annotations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym dictionary keyed by text and scope, with a single source value
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T204508Z-woodland-area-chemical-endpoints-proposal
    finding_id: F1
- finding_id: F10
  issue_key: envo-00000261-flattened-ontology-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Savannah retains a synonym-source collision
  description: 'Historical proposal finding: The original ENVO source types grassland
    and savannah as related. One exact guarded grassland correction is prepared. Savannah
    also has a PREGO related entry, so the helper rejects replacement; bypassing it
    would overwrite source attribution. Both current annotations remain wrong until
    application, and savannah needs a source-preserving implementation. Current applied
    assessment: The grassland alias is corrected to related. The savannah ENVO/PREGO
    collision remains unresolved and neither source attribution may be discarded.'
  target_ids:
  - ENVO:00000261
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: One exact guarded row; remaining savannah correction requires preserving
      two sources
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict correction guard rejects the shared savannah spelling
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source-collapsing synonym dictionary and native generation
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T204508Z-savanna-chemical-endpoints-proposal
    finding_id: F1
- finding_id: F11
  issue_key: envo-00000097-flattened-ontology-synonym-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Related arid-region synonym is represented as exact
  description: 'Historical proposal finding: The ENVO entry for arid region is exact
    in the generated record, whereas the inspected original ontology gives related
    scope. An independent PREGO related entry already occupies that text/scope key.
    The native accumulator stores one source per key and the correction guard rejects
    this case before mutation. This is a materially inflated equivalence claim with
    a source-preservation requirement, not permission to drop either source or weaken
    the guard. Current applied assessment: The arid region ENVO/PREGO collision is
    unchanged. A new graph does not validate the inflated exact equivalence or authorize
    dropping a source.'
  target_ids:
  - ENVO:00000097
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded annotation correction only when both source entries are preserved
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Atomic expected-value and source checks
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source-collapsing synonym dictionary and native generation
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T204508Z-desert-area-chemical-endpoints-proposal
    finding_id: F1
- finding_id: F12
  issue_key: envo-00000255-bottomland-synonym-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Related bottomland synonym is emitted as exact
  description: 'Historical proposal finding: The ENVO bottomland alias is emitted
    as EXACT_SYNONYM, but the inspected original ontology declares RELATED scope.
    An independent PREGO related entry already occupies that text/scope key. The native
    guard rejects the correction atomically; dropping either source would lose provenance.
    The graph leaves this defect open. Current applied assessment: The bottomland
    ENVO/PREGO collision is unchanged. The scoped floodplain-soil assay does not repair
    the synonym representation.'
  target_ids:
  - ENVO:00000255
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded annotation correction that preserves both source entries
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Atomic expected-value and source checks
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation and synonym source preservation
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T195446Z-flood-plain-current-proposal
    finding_id: F1
- finding_id: F13
  issue_key: envo-00002191-prego-36987-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: provisional
  title: Unlabeled termite association lacks inspected sample-level role evidence
  description: 'Historical proposal finding: The rank-18 PREGO association omits its
    known scientific name. NCBI confirms that taxid 36987 is a termite, but the original
    association samples have not been inspected. Preserve source attribution and tied
    score without asserting microbial, characteristic or host status. Current annotation
    guards cannot fill an absent label; no unsupported sentinel or generated-record
    patch is proposed. Current applied assessment: The unlabeled rank-18 taxid 36987
    association and original sample role remain unresolved. The poultry-bedding experiment
    neither uses it as a mediator nor establishes characteristic microbial residence.'
  target_ids:
  - ENVO:00002191
  field_paths:
  - characteristic_taxa[17].taxon_label
  - characteristic_taxa[17]
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P12
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association and missing label
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: existing record-scoped correction guard
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: reviewed annotation correction inputs, where supported
  rule_id: 'Native checklist: source association scope and evidence strength; docs/CURATION.md'
  native_severity: minor
  normalization_reason: The missing label is confirmed; interpretation of the observational
    association is provisional. Metazoan identity alone does not prove the association
    false, and the graph does not rely on it.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T201350Z-animal-litter-current-proposal
    finding_id: F1
- finding_id: F14
  issue_key: envo-00003860-prego-unlabeled-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Ranked associations retain missing scientific labels
  description: 'Historical proposal finding: The rank 25 taxid 36987 entries lack
    scientific labels in the maintained record and selected source rows. No original
    sample role has been established. Retain attributed associations without assigning
    a microbial, characteristic or host role; resolve names only against verified
    authority and through a supported native input. Current applied assessment: The
    rank-25 taxid 36987 associations remain unlabeled and their sample roles unverified.
    The residual-slurry experiment supplies no taxonomic provenance repair.'
  target_ids:
  - ENVO:00003860
  field_paths:
  - characteristic_taxa[24].taxon_label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P13
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  rule_id: 'Native checklist: source association scope and provenance; docs/CURATION.md'
  native_severity: minor
  normalization_reason: Missing labels are directly observed. Their ecological roles
    are unassessed, not judged false. The bounded graph uses neither these associations
    nor inferred taxonomy.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T204311Z-pig-manure-acidification-proposal
    finding_id: F1
- finding_id: F15
  issue_key: envo-00003031-prego-unlabeled-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Ranked associations retain missing scientific labels
  description: 'Historical proposal finding: The ranks 1 and 2 taxids 100671 and 10090
    entries lack scientific labels in the maintained record and selected source rows.
    No original sample role has been established. Retain attributed associations without
    assigning a microbial, characteristic or host role; resolve names only against
    verified authority and through a supported native input. Current applied assessment:
    The rank-1/2 taxids 100671 and 10090 retain missing scientific labels and unverified
    original sample roles. The new acidification graph makes no microbial or host-status
    claim about them.'
  target_ids:
  - ENVO:00003031
  field_paths:
  - characteristic_taxa[0].taxon_label
  - characteristic_taxa[1].taxon_label
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P14
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  rule_id: 'Native checklist: source association scope and provenance; docs/CURATION.md'
  native_severity: minor
  normalization_reason: Missing labels are directly observed. Their ecological roles
    are unassessed, not judged false. The bounded graph uses neither these associations
    nor inferred taxonomy.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T204311Z-animal-manure-acidification-proposal
    finding_id: F1
- finding_id: F16
  issue_key: desert-krichels2023-emitted-n2o-node-type
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Emitted nitrous oxide is typed as a cellular state
  description: 'Historical proposal finding: Each of three Krichels-2023 graph placements
    uses STATE for a cumulative emitted-gas endpoint, although that native enum denotes
    a cellular bioenergetic or molecular state. Represent the emitted N2O as CHEMICAL
    and preserve the measured cumulative amount in its description. The experimental
    direction and evidence are unchanged. Current applied assessment: All three emitted-N2O
    endpoints are CHEMICAL with wording that identifies emitted material. The paired
    pretreatment comparison, nitrate-tracer conversion, stable identities and measured
    cumulative-amount qualifiers remain unchanged.'
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.nodes.label
  - causal_graphs.nodes.description
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P15
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  rule_id: CausalNodeTypeEnum meanings; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: A bounded representation defect in one endpoint per graph.
    The habitat identities, treatment contrasts, directions and source evidence remain
    intact; no whole-graph rejection or new causal mechanism is inferred.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T205219Z-desert-emitted-n2o-node-type-proposal
    finding_id: F1
  disposition_reason: All three emitted-N2O endpoints are CHEMICAL with wording that
    identifies emitted material. The paired pretreatment comparison, nitrate-tracer
    conversion, stable identities and measured cumulative-amount qualifiers remain
    unchanged. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F17
  issue_key: envo-00005749-extractable-nitrogen-pool-node-types
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Extractable nitrogen pools are typed as cellular states
  description: 'Historical proposal finding: farm_nitrate_pool and farm_ammonium_pool
    denote measured chemical species/pools, yet use the native cellular STATE type.
    Change both to CHEMICAL while preserving their exact labels, endpoint descriptions,
    references and treatment directions. Current applied assessment: Both day-28 KCl-extractable
    nitrogen-pool nodes are CHEMICAL. Their labels, extraction scope, treatment directions,
    evidence and stable identities are preserved.'
  target_ids:
  - ENVO:00005749
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/farm_soil.yaml
    role: Maintained nitrogen-pool nodes and actual curation event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation error in two nodes; no habitat identity,
    treatment contrast or source evidence is rejected.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T205626Z-farm-soil-nitrogen-pool-node-types
    finding_id: F1
  disposition_reason: Both day-28 KCl-extractable nitrogen-pool nodes are CHEMICAL.
    Their labels, extraction scope, treatment directions, evidence and stable identities
    are preserved. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F18
  issue_key: fei2025-four-soil-owners-biomass-carbon-node-type
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Operational biomass-carbon pools are typed as cellular states
  description: 'Historical proposal finding: All four selected August biomass-carbon
    nodes use STATE despite explicitly describing fumigation-extraction carbon material
    pools. Change only those four node_type values to CHEMICAL. Keep their measurement
    descriptions and all identities, labels, edges, evidence and source scope. Current
    applied assessment: The four August microbial-biomass-carbon endpoints are CHEMICAL.
    Their operational fumigation-extraction descriptions and shared single-experiment
    scope remain unchanged.'
  target_ids:
  - habitatmech:GOLD.452b64e218
  - habitatmech:GOLD.bcf29a5536
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.ef5c9d42f2
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P17
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__0af1a50e.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Maintained biomass-carbon node and actual curation event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tree_plantation.yaml
    role: Maintained biomass-carbon node and actual curation event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded type mismatch in shared measured endpoints; no habitat
    identity or experimental contrast is rejected.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T210239Z-forest-biomass-carbon-node-types
    finding_id: F1
  disposition_reason: The four August microbial-biomass-carbon endpoints are CHEMICAL.
    Their operational fumigation-extraction descriptions and shared single-experiment
    scope remain unchanged. The exact application is committed at 5536409ae824f2227103baaea1b50b56f1b974e0
    and has passed full QC. This local disposition does not close any external issue.
- finding_id: F19
  issue_key: boreal-biofilm-three-chemical-pool-node-types
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Three chemical material pools use cellular STATE
  description: 'Historical proposal finding: Retype boreal_b_soil_tracer, boreal_b_solution_tracer
    and soil_biofilm_hu2026_eps as CHEMICAL, retaining their exact labels, operational
    measurement descriptions, stable identities, edges and evidence. Current applied
    assessment: Both B-horizon tracer-carbon pools and the soil-biofilm extracted
    polysaccharide/protein material are CHEMICAL. This correction does not resolve
    the separate mycelial-biomass type or establish EPS mediation.'
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  - habitatmech:GOLD.331b32cbb4
  field_paths:
  - causal_graphs.nodes.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained tracer-pool and mycelial-biomass endpoints with actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__b8c0edc9.yaml
    role: Maintained soil-biofilm treatment and material endpoints with actual curation
      event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T210504Z-boreal-biofilm-measured-pool-types
    finding_id: F1
  disposition_reason: Both B-horizon tracer-carbon pools and the soil-biofilm extracted
    polysaccharide/protein material are CHEMICAL. This correction does not resolve
    the separate mycelial-biomass type or establish EPS mediation. The exact application
    is committed at 5536409ae824f2227103baaea1b50b56f1b974e0 and has passed full QC.
    This local disposition does not close any external issue.
- finding_id: F20
  issue_key: boreal-b-horizon-mycelial-mass-state-type
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Reported mycelial biomass does not denote a cellular steady state
  description: 'Historical proposal finding: boreal_b_reported_mycelium describes
    mg per soil layer from a sampling system, with supplemental scaling details unverified.
    STATE is not the stated quantity. A faithful replacement within existing native
    types is not established by this review; do not silently classify mixed mycelial
    mass as a chemical species, a taxon count or a metabolic rate. Current applied
    assessment: The mycelial-biomass endpoint still uses STATE. Supplemental scaling
    and a faithful native replacement remain unverified; the separate tracer-pool
    changes do not resolve this finding.'
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  field_paths:
  - causal_graphs.nodes.boreal_b_reported_mycelium.node_type
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - P18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained tracer-pool and mycelial-biomass endpoints with actual curation
      event
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Bounded representation mismatch; the existing experimental
    direction is not rejected and no unsupported replacement endpoint is introduced.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T210504Z-boreal-biofilm-measured-pool-types
    finding_id: F2
actions:
- action_id: ACT1
  description: 'Resolve the remaining scoped finding: The unsupported absence-of-classification
    restriction is removed from both maintained rows and the generated definition.
    The five later pond-mat witnesses and source-wide material extension remain unresolved;
    the Roley soil assay does not characterize them.'
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-concept interpretation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-label treatment
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT2
  description: 'Resolve the remaining scoped finding: The settling/composition restrictions
    and exact residential house-dust alias are removed. The nominal indoor-dust identity
    remains provisional because heterogeneous GOLD assignments and historical membership
    have not been reconciled.'
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.398aeb6c37
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: curation/decisions.tsv
    role: Original material and collection scope
  - repository: culturebotai/HabitatMech
    path: curation/term_requests.tsv
    role: Authored provisional indoor-dust definition
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT3
  description: 'Resolve the remaining scoped finding: Citation withdrawal supplies
    no missing source crosswalk. The human-excreta definition and exact night-soil
    synonym remain provisional; no graph is added to this owner.'
  finding_ids:
  - F5
  target_ids:
  - habitatmech:GOLD.0fd615b360
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision and native definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source decision and native definition
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT4
  description: 'Resolve the remaining scoped finding: Six singleton-source related
    synonyms are corrected. Capitalized Grassland still collides with a BacDive related
    annotation; a source-preserving native representation is required for the remaining
    ENVO scope.'
  finding_ids:
  - F8
  target_ids:
  - ENVO:01001206
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Six guarded source/text/old-scope corrections; seventh requires source-preserving
      representation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict correction preconditions prevent overwriting a distinct source annotation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Current synonym dictionary keyed by text and scope, with a single source
      value
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT5
  description: 'Resolve the remaining scoped finding: Eight singleton-source synonyms
    are corrected. Twenty-three ENVO aliases that also carry PREGO annotations remain
    unresolved; twenty-one have occupied related keys and brigalow/pine grove require
    narrow scope.'
  finding_ids:
  - F9
  target_ids:
  - ENVO:00000109
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Eight applied exact guarded rows; twenty-three additional ENVO scopes remain
      unresolved
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict text-level precondition rejects the twenty-three existing multiple-source
      annotations
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym dictionary keyed by text and scope, with a single source value
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT6
  description: 'Resolve the remaining scoped finding: The grassland alias is corrected
    to related. The savannah ENVO/PREGO collision remains unresolved and neither source
    attribution may be discarded.'
  finding_ids:
  - F10
  target_ids:
  - ENVO:00000261
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: One exact guarded row; remaining savannah correction requires preserving
      two sources
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Strict correction guard rejects the shared savannah spelling
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source-collapsing synonym dictionary and native generation
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT7
  description: 'Resolve the remaining scoped finding: The arid region ENVO/PREGO collision
    is unchanged. A new graph does not validate the inflated exact equivalence or
    authorize dropping a source.'
  finding_ids:
  - F11
  target_ids:
  - ENVO:00000097
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded annotation correction only when both source entries are preserved
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Atomic expected-value and source checks
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Source-collapsing synonym dictionary and native generation
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT8
  description: 'Resolve the remaining scoped finding: The bottomland ENVO/PREGO collision
    is unchanged. The scoped floodplain-soil assay does not repair the synonym representation.'
  finding_ids:
  - F12
  target_ids:
  - ENVO:00000255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded annotation correction that preserves both source entries
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Atomic expected-value and source checks
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generation and synonym source preservation
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT9
  description: 'Resolve the remaining scoped finding: The unlabeled rank-18 taxid
    36987 association and original sample role remain unresolved. The poultry-bedding
    experiment neither uses it as a mediator nor establishes characteristic microbial
    residence.'
  finding_ids:
  - F13
  target_ids:
  - ENVO:00002191
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: source taxon association and missing label
  - repository: culturebotai/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: existing record-scoped correction guard
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: reviewed annotation correction inputs, where supported
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT10
  description: 'Resolve the remaining scoped finding: The rank-25 taxid 36987 associations
    remain unlabeled and their sample roles unverified. The residual-slurry experiment
    supplies no taxonomic provenance repair.'
  finding_ids:
  - F14
  target_ids:
  - ENVO:00003860
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT11
  description: 'Resolve the remaining scoped finding: The rank-1/2 taxids 100671 and
    10090 retain missing scientific labels and unverified original sample roles. The
    new acidification graph makes no microbial or host-status claim about them.'
  finding_ids:
  - F15
  target_ids:
  - ENVO:00003031
  owner_paths:
  - repository: culturebotai/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association identity, label and provenance
  - repository: culturebotai/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Reviewed source-qualified correction input where natively supported
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
- action_id: ACT12
  description: 'Resolve the remaining scoped finding: The mycelial-biomass endpoint
    still uses STATE. Supplemental scaling and a faithful native replacement remain
    unverified; the separate tracer-pool changes do not resolve this finding.'
  finding_ids:
  - F20
  target_ids:
  - habitatmech:GOLD.fd21f91e1f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__651ed64d.yaml
    role: Maintained tracer-pool and mycelial-biomass endpoints with actual curation
      event
  acceptance_checks:
  - Inspect exact source/authority or experimental evidence for the remaining claim.
  - Preserve original source attribution, assertion units, stable identities and predecessor
    finding continuity.
  - Apply any justified repair through maintained inputs, regenerate and inspect the
    complete affected records, and run the applicable native gates.
limitations:
- Same-agent partial follow-up, not independent peer review or exhaustive mechanism
  coverage.
- All predecessor source-access, original-figure, replication, measurement and taxonomy
  limits remain in force. Their application-pending statements are historical; this
  review establishes only this committed application.
- Roley, Krichels, Dalby and other reused experiments remain shared evidence across
  habitat placements. Area, landform, horizon and sampled material identities are
  not equated.
- Carter source support remains inspected extracted primary text without original
  figure images. No figure-derived magnitude or universal timepoint significance is
  asserted.
- Dust and riparian source membership, human-waste definition scope, remaining synonym-source
  collisions, unlabeled associations and the boreal mycelial-biomass type remain unresolved.
- The evidence validator retains declared pre-existing exceptions. Passing technical
  checks do not independently validate these exceptions, unquoted notes or taxon-occurrence
  provenance.
- No source file is uploaded by this follow-up. Explicitly local-only publications
  remain local and prior pending registrations are not relabeled as shared.
- Three modified decision TSV rows contain valid empty final columns. A bounded checker
  verifies the exact three line/identifier/column cases and all other raw diff-check
  output; no repository whitespace policy was changed.
- No external issue was freshly adjudicated or closed. No merge, branch publication,
  independent visual-layout review or wider goal completion is asserted.
links:
- reviews/structured/20261212T194040Z-beach-sand-current-proposal/review.yaml
- reviews/structured/20261212T194040Z-freshwater-transition-current-proposal/review.yaml
- reviews/structured/20261212T194040Z-riparian-current-precision-proposal/review.yaml
- reviews/structured/20261212T194040Z-indoor-dust-current-proposal/review.yaml
- reviews/structured/20261212T194040Z-human-waste-current-citation-proposal/review.yaml
- reviews/structured/20261212T195003Z-agricultural-field-current-proposal/review.yaml
- reviews/structured/20261212T195003Z-grassland-ecosystem-current-proposal/review.yaml
- reviews/structured/20261212T204508Z-woodland-area-chemical-endpoints-proposal/review.yaml
- reviews/structured/20261212T204508Z-savanna-chemical-endpoints-proposal/review.yaml
- reviews/structured/20261212T204508Z-desert-area-chemical-endpoints-proposal/review.yaml
- reviews/structured/20261212T195446Z-flood-plain-current-proposal/review.yaml
- reviews/structured/20261212T201350Z-animal-litter-current-proposal/review.yaml
- reviews/structured/20261212T204311Z-pig-manure-acidification-proposal/review.yaml
- reviews/structured/20261212T204311Z-animal-manure-acidification-proposal/review.yaml
- reviews/structured/20261212T205219Z-desert-emitted-n2o-node-type-proposal/review.yaml
- reviews/structured/20261212T205626Z-farm-soil-nitrogen-pool-node-types/review.yaml
- reviews/structured/20261212T210239Z-forest-biomass-carbon-node-types/review.yaml
- reviews/structured/20261212T210504Z-boreal-biofilm-measured-pool-types/review.yaml
```
