# Fifty-three habitat owners: applied experimental graphs and bounded curation repairs

- Review: 20261214T011145Z-fifty-three-owners-corrected-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T14:43:05Z
- Finished UTC: 2026-12-14T01:11:45Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Forty-five new causal graphs and twelve graph revisions are applied in a 53-owner batch. Sixty-one selected findings are resolved locally and ten remain open. All 3165 other records remain byte-identical. This scoped application does not complete the wider habitat goal.

## Scope And Provenance

Application fidelity and scientific scope of the exact committed 53-owner batch.

Selection: All 53 application-plan owners, 42 scientific proposals, the later groundwater finding head and 71 in-scope selected findings.
Coverage: partial; 53 reviewed / 53 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |
| ENVO:03000038 | data/habitats/terrestrial/cryoconite_deposit.yaml | generated | cryoconite deposit |
| habitatmech:GOLD.1d9982b7bf | data/habitats/terrestrial/soil_bedrock_interface.yaml | generated | soil-bedrock interface |
| ENVO:00005802 | data/habitats/terrestrial/bulk_soil.yaml | generated | bulk soil |
| habitatmech:GOLD.a964ef903a | data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml | generated | boreal forest bulk soil |
| habitatmech:GOLD.cf61f100c6 | data/habitats/terrestrial/mineral_soil__7f2d2064.yaml | generated | boreal forest mineral soil |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |
| habitatmech:GOLD.a73e965336 | data/habitats/terrestrial/soil__1b8be4ed.yaml | generated | salt mine soil |
| ENVO:00005778 | data/habitats/terrestrial/tropical_soil.yaml | generated | tropical soil |
| ENVO:00002045 | data/habitats/terrestrial/anaerobic_sediment.yaml | generated | anaerobic sediment |
| ENVO:01000747 | data/habitats/terrestrial/regolith.yaml | generated | regolith |
| habitatmech:GOLD.2e404ba6a0 | data/habitats/terrestrial/cryoconite.yaml | generated | glacier cryoconite environment |
| ENVO:00000044 | data/habitats/terrestrial/peatland.yaml | generated | peatland |
| ENVO:00000546 | data/habitats/terrestrial/lake_sediment.yaml | generated | lake sediment |
| habitatmech:GOLD.cd2c75c5f4 | data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml | generated | tropical forest soil E horizon |
| ENVO:01000118 | data/habitats/terrestrial/sandy_sediment.yaml | generated | sandy sediment |
| ENVO:00002127 | data/habitats/terrestrial/stream_sediment.yaml | generated | stream sediment |
| ENVO:01001004 | data/habitats/aquatic/groundwater__585f08d9.yaml | generated | groundwater |
| habitatmech:GOLD.b220a9866e | data/habitats/terrestrial/o_horizen_organic_layer.yaml | generated | pasture soil O horizon |
| ENVO:01000119 | data/habitats/terrestrial/silty_sediment.yaml | generated | silty sediment |
| ENVO:00002179 | data/habitats/terrestrial/intertidal_sediment.yaml | generated | intertidal sediment |
| ENVO:03600066 | data/habitats/terrestrial/halite.yaml | generated | halite |
| habitatmech:GOLD.bef31e166b | data/habitats/terrestrial/evaporite.yaml | generated | endolithic evaporite rock environment |
| habitatmech:GOLD.9de4a94da3 | data/habitats/terrestrial/rock_dwelling_endoliths.yaml | generated | endolithic rock environment |
| habitatmech:GOLD.01c8f74327 | data/habitats/terrestrial/pyrite_containing.yaml | generated | pyrite-bearing terrestrial sediment |
| ENVO:00002182 | data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml | generated | nitrobenzene enriched sediment |
| ENVO:00000217 | data/habitats/terrestrial/solfatara.yaml | generated | solfatara |
| habitatmech:GOLD.e3e32db016 | data/habitats/terrestrial/coal_core.yaml | generated | subsurface coal core |
| habitatmech:GOLD.42259a4d7e | data/habitats/terrestrial/coalbed_methane_well.yaml | generated | coalbed methane well |
| ENVO:00000128 | data/habitats/terrestrial/dry_valley.yaml | generated | dry valley |
| ENVO:00000262 | data/habitats/terrestrial/steppe.yaml | generated | steppe |
| ENVO:01000193 | data/habitats/terrestrial/temperate_grassland_biome.yaml | generated | temperate grassland biome |
| ENVO:01000177 | data/habitats/terrestrial/grassland_biome.yaml | generated | grassland biome |
| ENVO:01000202 | data/habitats/terrestrial/temperate_broadleaf_forest_biome.yaml | generated | temperate broadleaf forest biome |
| ENVO:01000174 | data/habitats/terrestrial/forest_biome.yaml | generated | forest biome |
| ENVO:01000196 | data/habitats/terrestrial/coniferous_forest_biome.yaml | generated | coniferous forest biome |
| ENVO:01000200 | data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml | generated | tropical broadleaf forest biome |
| ENVO:01000228 | data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml | generated | tropical moist broadleaf forest biome |
| ENVO:01000199 | data/habitats/terrestrial/mediterranean_forest_biome.yaml | generated | mediterranean forest biome |
| ENVO:01000211 | data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml | generated | temperate coniferous forest biome |
| ENVO:01000198 | data/habitats/terrestrial/mixed_forest_biome.yaml | generated | mixed forest biome |
| ENVO:01000212 | data/habitats/terrestrial/temperate_mixed_forest_biome.yaml | generated | temperate mixed forest biome |
| ENVO:01000245 | data/habitats/terrestrial/cropland_biome.yaml | generated | cropland biome |
| ENVO:01000181 | data/habitats/terrestrial/mangrove_biome.yaml | generated | mangrove biome |
| ENVO:01000192 | data/habitats/terrestrial/tropical_grassland_biome.yaml | generated | tropical grassland biome |
| ENVO:00000384 | data/habitats/terrestrial/river_bed.yaml | generated | river bed |
| ENVO:00000383 | data/habitats/terrestrial/stream_bed.yaml | generated | stream bed |
| habitatmech:GOLD.5e356e8cab | data/habitats/terrestrial/floor_sediment.yaml | generated | cave floor sediment |
| ENVO:00000196 | data/habitats/terrestrial/alkaline_flat.yaml | generated | alkaline flat |
| ENVO:00000183 | data/habitats/terrestrial/stony_desert.yaml | generated | stony desert |
| habitatmech:GOLD.08b797ed27 | data/habitats/host_associated/nest_dump.yaml | generated | insect nest refuse dump |
| ENVO:00000173 | data/habitats/terrestrial/rocky_desert.yaml | generated | rocky desert |
| ENVO:00000086 | data/habitats/terrestrial/plain.yaml | generated | plain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete committed quality gate | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual complete gate at 4d595cc345b60c83bbb6362ab221bf91c5264a14; log and terminal hashes verified. |
| records: strict | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 c114e39aa4e92a91c6f4d5e9b2c511959721ae9d540c64c44169bb7b8c508ad8. Original failed ontology/regression receipts remain retained. |
| records: reproduction | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae. Original failed ontology/regression receipts remain retained. |
| records: floor | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. Original failed ontology/regression receipts remain retained. |
| evidence: evidence | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 e1147c44f33bf83aa25a8be5d353422a82f1ac219e8adf75ffe3e4d84d1bdea1. Original failed ontology/regression receipts remain retained. |
| ontology: ontology | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 cea96e3e72b93b2864ac3b4a2ceb26c9d44db9fe92e926a288a26676f02625d9. Original failed ontology/regression receipts remain retained. |
| products: stats | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c. Original failed ontology/regression receipts remain retained. |
| products: terms | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0. Original failed ontology/regression receipts remain retained. |
| products: map-inputs | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 49f72e51caa0dd600ef19296629c593abce2b0369186d04ec440bcc4b0d48548. Original failed ontology/regression receipts remain retained. |
| products: map-inspect | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 755270855c03e3e7d1ae7d31d01bfc0257f4be88d0b0671356f0c7d29ae08521. Original failed ontology/regression receipts remain retained. |
| products: map-embed | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 7100271adea4d34c0e6f2d7085e4323bca76d1385ef1fa93c8bb5c6a1bcf127e. Original failed ontology/regression receipts remain retained. |
| products: map-project | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 ab89a0c78dcf7f8bd16da10a1c7e17c6482fa091df8bffd85ed17ae28f1bdcc2. Original failed ontology/regression receipts remain retained. |
| products: map-check | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 7029dd1fe75904ee793c2c48366a126a1b8dddd00077ccf6363a35b47788456b. Original failed ontology/regression receipts remain retained. |
| products: redirects | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab. Original failed ontology/regression receipts remain retained. |
| products: render | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5. Original failed ontology/regression receipts remain retained. |
| products: redirect-check | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb. Original failed ontology/regression receipts remain retained. |
| regression: groundwater-tests | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 706868ca4923dc1588eb4def4ceb2a6a5a9d99699b4698dc2112119a3611bfa5. Original failed ontology/regression receipts remain retained. |
| regression: groundwater-lint | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Historical pre-category-correction check; log SHA-256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. Original failed ontology/regression receipts remain retained. |
| Category/locator correction: full-generation | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 6276fdd76d5ebf9b606f864c9aed396a99a8b38ea3b19d97097fbbfbc0fc35e2. The new complete committed QC is recorded separately. |
| Category/locator correction: host-parent-regression | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 d45654ec960100a68fe6ce93370f46a97bfc1e60abcad3ac970f8cb4b54c8100. The new complete committed QC is recorded separately. |
| Category/locator correction: overlay-all | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 fdcac0c3772f0731582811a5d179cf7ab3bc9c3ba67f8574720163de872299a1. The new complete committed QC is recorded separately. |
| Category/locator correction: history-all | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 48f3c601d47788f043fca841afa640817296a008b1395826cc1cbcfa9f54ab59. The new complete committed QC is recorded separately. |
| Category/locator correction: reproduction | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae. The new complete committed QC is recorded separately. |
| Category/locator correction: ontology-products | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 cea96e3e72b93b2864ac3b4a2ceb26c9d44db9fe92e926a288a26676f02625d9. The new complete committed QC is recorded separately. |
| Category/locator correction: stats | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c. The new complete committed QC is recorded separately. |
| Category/locator correction: terms | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0. The new complete committed QC is recorded separately. |
| Category/locator correction: map-inputs | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 d53791c5196f2d32ba92fe7da4541972bc559b9b86ac38ca6854843104c4f760. The new complete committed QC is recorded separately. |
| Category/locator correction: map-inspect | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 306e315b81d200f52f7b9f62070cd36836dac9c564e096e9901ae5a3db6046ad. The new complete committed QC is recorded separately. |
| Category/locator correction: map-embed | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 bb7d36fcbd112090b0e7377f9255d7366a31e0c22c849e1ac14f963ad510a16d. The new complete committed QC is recorded separately. |
| Category/locator correction: map-project | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 b19347c57fec8f2c29606ea162aafe10cc4b70dc4c597bf5bbb946fb0d95ddb3. The new complete committed QC is recorded separately. |
| Category/locator correction: map-check | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 a4b885167cedd69aa4ff849fecda44a81c6f3b9b2c92cefc6ba92778e8009404. The new complete committed QC is recorded separately. |
| Category/locator correction: redirects | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab. The new complete committed QC is recorded separately. |
| Category/locator correction: render | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5. The new complete committed QC is recorded separately. |
| Category/locator correction: redirect-check | passed | True | ENVO:00005741, ENVO:03000038, habitatmech:GOLD.1d9982b7bf, ENVO:00005802, habitatmech:GOLD.a964ef903a, habitatmech:GOLD.cf61f100c6, habitatmech:GOLD.f792fe3780, habitatmech:GOLD.a73e965336, ENVO:00005778, ENVO:00002045, ENVO:01000747, habitatmech:GOLD.2e404ba6a0, ENVO:00000044, ENVO:00000546, habitatmech:GOLD.cd2c75c5f4, ENVO:01000118, ENVO:00002127, ENVO:01001004, habitatmech:GOLD.b220a9866e, ENVO:01000119, ENVO:00002179, ENVO:03600066, habitatmech:GOLD.bef31e166b, habitatmech:GOLD.9de4a94da3, habitatmech:GOLD.01c8f74327, ENVO:00002182, ENVO:00000217, habitatmech:GOLD.e3e32db016, habitatmech:GOLD.42259a4d7e, ENVO:00000128, ENVO:00000262, ENVO:01000193, ENVO:01000177, ENVO:01000202, ENVO:01000174, ENVO:01000196, ENVO:01000200, ENVO:01000228, ENVO:01000199, ENVO:01000211, ENVO:01000198, ENVO:01000212, ENVO:01000245, ENVO:01000181, ENVO:01000192, ENVO:00000384, ENVO:00000383, habitatmech:GOLD.5e356e8cab, ENVO:00000196, ENVO:00000183, habitatmech:GOLD.08b797ed27, ENVO:00000173, ENVO:00000086 | Actual corrective-stage check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb. The new complete committed QC is recorded separately. |

## Scientific And Domain Assessments

### alpine soil: applied evidence scope

graph: supported. Targets: ENVO:00005741.

A randomized field-warming experiment provides a bounded alpine-soil example. Soil moisture, bacterial ribosomal-gene abundance and a later inhibitor-sensitive N2O assay are separate measured responses; the graph does not turn their correlation into a causal sequence. Preserve management history, plot replication, assay conditions and the source text/figure inconsistencies.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.5194/bg-15-4447-2018. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### cryoconite deposit: applied evidence scope

graph: supported. Targets: ENVO:03000038.

A six-month laboratory experiment with four Arctic cryoconite-derived cyanobacterial isolates. The treatment response concerns granule formation in cultures supplied with fine mineral particles compared with water-only cultures. It does not measure glacier melting, nitrogen transformations, or the separate causal contribution of EPS or any particular gene.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/jpy.13372. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### soil-bedrock interface: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.1d9982b7bf.

An experiment with an isolate from soil contacting basaltic bedrock. The reported inoculated preparation increases initial dissolved-silicon release relative to the abiotic preparation. This is a laboratory assay, not an in situ interface-weathering rate or a community-wide response.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.4236/aim.2015.513089. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### bulk soil: applied evidence scope

graph: supported. Targets: ENVO:00005802.

Adamczyk et al. 2019 placed prepared organic-horizon soil from a Scots-pine-dominated Podzol at Hyytiälä, Finland, in field mesh bags. Visible roots were removed, soil was homogenized and sieved at 4 mm, and each bag contained the equivalent of 14.2 g dry soil. Bags were installed within the organic layer above the mineral horizon in May 2013 and harvested in September 2013, 2014 and 2015. This graph compares the 50 micrometre mesh, which excludes roots but permits fungal hyphae, with the 1 micrometre mesh, which excludes both. Both treatments therefore maintain experimentally root-excluded soil; no undisturbed naturally root-free patch is implied. The complete mesh/access treatment is retained, because mesh effects do not isolate fungal nutrient transfer from other physical effects. The source reports 24 replicate bags per treatment and figure means, but does not unambiguously explain the per-harvest allocation; this is one site, not independent forest replication. The reporting summary states random laboratory processing, without establishing randomized field placement. The endpoint is third-harvest total nitrogen loss relative to initial bag nitrogen. It does not identify nitrogen mineralization, a leaching or fungal-export route, a particular fungus, carbon sequestration, or a significant organic-matter mass-loss contrast between these two treatments. This is a site-specific experimentally root-excluded example for the broad bulk-soil class. Its parallel representation in the boreal forest bulk-soil record uses the same experiment and is not independent replication or evidence that every bulk soil responds identically.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:31484931. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### boreal forest bulk soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.a964ef903a.

Adamczyk et al. 2019 placed prepared organic-horizon soil from a Scots-pine-dominated Podzol at Hyytiälä, Finland, in field mesh bags. Visible roots were removed, soil was homogenized and sieved at 4 mm, and each bag contained the equivalent of 14.2 g dry soil. Bags were installed within the organic layer above the mineral horizon in May 2013 and harvested in September 2013, 2014 and 2015. This graph compares the 50 micrometre mesh, which excludes roots but permits fungal hyphae, with the 1 micrometre mesh, which excludes both. Both treatments therefore maintain experimentally root-excluded soil; no undisturbed naturally root-free patch is implied. The complete mesh/access treatment is retained, because mesh effects do not isolate fungal nutrient transfer from other physical effects. The source reports 24 replicate bags per treatment and figure means, but does not unambiguously explain the per-harvest allocation; this is one site, not independent forest replication. The reporting summary states random laboratory processing, without establishing randomized field placement. The endpoint is third-harvest total nitrogen loss relative to initial bag nitrogen. It does not identify nitrogen mineralization, a leaching or fungal-export route, a particular fungus, carbon sequestration, or a significant organic-matter mass-loss contrast between these two treatments.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:31484931. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### boreal forest mineral soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.cf61f100c6.

Coucheney et al. 2013 sampled the upper 10 cm of the mineral eluvial E horizon in the Flakaliden Norway spruce forest in northern Sweden in September 2009. The complete nutrient-fertigation treatment began in 1987, supplying NH4NO3 and other macro- and micronutrients; an irrigation-only treatment controls the water addition. The selected comparison uses the field-unwarmed plots. Two field replicates each supplied three soil cores, rather than six independently treated plots. Samples were sieved at 4 mm, retaining finer roots, stored frozen, thawed for five hours at 4 C, adjusted to 60% water-holding capacity and preincubated for three weeks at 15 C. Forty-gram mineral-soil subsamples were then incubated for ten days at 2, 5, 10 or 15 C. CO2 was trapped in NaOH and measured by titration, with soil-free jars as blanks. The reported mineralization response is normalized per gram of soil carbon. The experiment supports a legacy effect of complete field nutrient fertilization on subsequent laboratory CO2 production and fitted temperature sensitivity. It does not isolate nitrogen from the other supplied nutrients, assign a particular microbial taxon or enzyme, or establish a causal mediator from the correlated soil or PLFA measurements. The E-horizon example is not a B-horizon experiment. Field respiration, laboratory mineralization per gram of soil carbon, and mineralization per gram of soil are distinct endpoints; they are not pooled.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:24455147. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### paramo soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.f792fe3780.

A randomized field experiment provides a bounded example from Colombian paramo soil. Open-top chambers altered the field environment; their effects are not attributed exclusively to temperature or to a particular microbial pathway. Bagged surface-litter decay and total soil carbon and nitrogen concentrations are separate measured endpoints. The experiment did not establish enhanced soil respiration, nitrogen mineralization or soil organic-carbon storage.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fevo.2021.615006. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### salt mine soil: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.a73e965336.

A culture-collection isolate originally obtained from salt-mine tunnel-wall soil is compared under two laboratory cultivation regimes. For DSM 26770, replacing the recommended marine-broth regime with LB containing 2 percent NaCl lowers the reported maximum optical density. This graph concerns a soil-derived isolate in broth, not an experiment on intact salt-mine soil or a response shared by its microbial community.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fbioe.2026.1923905, https://bacdive.dsmz.de/strain/130352. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### tropical soil: applied evidence scope

graph: supported. Targets: ENVO:00005778.

Qiao et al. 2014 sampled the top 10 cm of mineral soil after litter removal in the Xishuangbanna tropical forest, Yunnan, in July 2009. This graph retains only that tropical arm, separate from the Ailaoshan subtropical comparison. Thirty grams of air-dried, 2-mm-sieved, root-picked soil were incubated in 250 ml bottles at 20 C. Seven days of preincubation at 60% water-holding capacity preceded 170 days at 70%. Total glucose-C equaled 2% of starting soil organic C, supplied once, in six monthly portions, or 24 weekly portions; water-only controls and four laboratory replicates per treatment were used. Independent field replication is not established. Weekly pulses are not a continuous infusion. Weekly NaOH CO2 trapping, titration and isotope-ratio measurements, followed by an end-member mixing model, distinguish added-glucose from native-soil C. The graph retains three specified endpoint contrasts and the complete input regimes, which change both per-pulse amount and timing. It does not isolate frequency from pulse dose or infer climate-zone causality, direct root exudation, a taxon or enzyme mechanism, stable mineral-associated C formation, or a long-term field carbon response. Root removal during preparation does not establish a root-free compartment at collection. Original PDF Methods, selected Results and Figure 1 were inspected; supplementary tables were unavailable to this assessment.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:24293210. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### anaerobic sediment: applied evidence scope

graph: supported. Targets: ENVO:00002045.

A laboratory example using homogenized Potomac tidal-river sediment preincubated anaerobically for at least one month. Table 3 supplies two parallel product responses; no organism, molecular mediator, toxicity conclusion or field flux is assigned.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1128/aem.51.4.683-689.1986. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### regolith: applied evidence scope

graph: supported. Targets: ENVO:01000747.

Curator-scoped component example, not a response of an intact regolith layer. Geological profile usage includes saprolite (DOI:10.1002/2016JF003914, section3); the experiment used sieved material from an exposed Tontouta mine saprolite. This is the same experiment cited for the separate saprolite owner, not independent replication. An inoculum-source example from the rindlet-saprolite transition within the sampled Guaba Ridge regolith profile. The laboratory substrate was fresh ground quartz diorite, not the intact regolith layer. Near-neutral incubation and the later nitric-acid extraction are separate assays. This same experiment is also represented under the rock and saprolite-bedrock-interface owners; repeated placement is not independent evidence.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1073/pnas.1909970117, DOI:10.1139/w03-039. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### glacier cryoconite environment: applied evidence scope

evidence: supported. Targets: habitatmech:GOLD.2e404ba6a0.

The maintained GOLD cryoconite definition/decision notes withdraw the unsupported unrelated citation. Its existing graph is unchanged in this batch.

This positive assessment applies only to the citation cleanup. The graph mechanism overreach remains an open finding; no fresh support is asserted for its genomic EPS or nitrogen-fixation interpretation.

### peatland: applied evidence scope

graph: supported. Targets: ENVO:00000044.

The graph identifier is retained for continuity, while the earlier unsupported ecological chain is retired. Genome annotations from Brauer et al. 2015 (Microbiology) remain distinct from experimentally measured culture responses in Brauer et al. 2011. No transporter expression, proton-pumping mechanism, field selection or methanogen-to-methanotroph mediation is inferred. Chen et al. 2008, Methods, Table 1 and Figure 2: one 30 cm peat core was taken under Sphagnum cover at the Moor House blanket peatland on 1 September 2005. The 10-15 cm depth with maximum measured methane-oxidation potential was selected. Three laboratory subsamples from that one core, each equivalent to 3 g dry soil, were incubated in crucibles in an 18 L gas chamber with 0.8% v/v methane enriched to 99 atom% 13C, for seven days at 15 C. NaOH removed 13CO2 from the supplied gas and from the chamber. The original PDF Figure 2 was visually inspected. These three subsamples are not independent field cores. The endpoint is carbon transfer into phospholipid fatty acids. Marker specificity and possible cross-feeding prevent an exclusive species or protein attribution. Other vegetation-cover samples in the paper are observational comparisons, not experimental vegetation manipulation.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:18093158, PMID:20154331, PMID:25998264, UniProtKB:A7I5F0, UniProtKB:A7I5T0, UniProtKB:A7I822, UniProtKB:A7IAU8. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### lake sediment: applied evidence scope

graph: supported. Targets: ENVO:00000546.

Laboratory response of mixed surface sediment from oligotrophic Lawrence Lake, Michigan. This example does not establish a field flux, universal lake response, or involvement of the record-associated taxon.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1128/aem.45.1.187-192.1983. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### tropical forest soil E horizon: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.cd2c75c5f4.

A bounded physicochemical column experiment on calcined material from a tropical forest E horizon. The selected contrast concerns the relative pyrolysis profile of peat-water DOM in leachates. It does not demonstrate microbial activity, an intact-horizon response, absolute carbon retention, molecular-size distribution in untreated water, or a field carbon flux.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1016/j.scitotenv.2022.154144. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### sandy sediment: applied evidence scope

graph: supported. Targets: ENVO:01000118.

A laboratory flow intervention using homogenized subtidal North Sea sandy sediment. Randomly ordered flow settings increased measured bulk oxygen consumption in the retained reactor measurements. The graph preserves material provenance and the measured response without assigning the response to a taxon, gene, isolated biological process, specific limiting solute or universal field flux.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1038/s41598-020-60557-7. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### stream sediment: applied evidence scope

graph: supported. Targets: ENVO:00002127.

Two experiments using Juday Creek sediment distinguish a nitrapyrin-based nitrification estimate from oxygen consumption. The graph retains separate assay contexts and does not establish competition for ammonium, a responsible organism, or a field flux.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.4319/lo.2000.45.8.1854. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### groundwater: applied evidence scope

graph: supported. Targets: ENVO:01001004.

One uranium-contaminated alluvial aquifer field experiment: acetate injection with a bromide tracer, 15 downgradient monitoring wells and three upgradient controls. Early dissolved-uranium and DNA-composition responses are separate endpoints; later uranium rebound and community succession limit duration. Wells share one treatment zone. Specific microbial mediation and absolute population growth were not isolated.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: PMID:14532040. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### pasture soil O horizon: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.b220a9866e.

A seven-year randomized field experiment at Hol, Norway supports two measured responses in pasture O-horizon soil. Grazing is the combined intervention; neither a microbial taxon nor a specific mediator is isolated. The laboratory endpoint retains the proportional change tested by the published log-scale model.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1657/1938-4246-44.1.67. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### silty sediment: applied evidence scope

graph: supported. Targets: ENVO:01000119.

One laboratory experiment in prepared Westerschelde sediment. Copepod addition increased final overlying-water ammonium concentration; combined copepod and diatom addition lowered the fitted initial N2O production rate in a subsequent acetylene-inhibition denitrification-potential assay. The two endpoints use different treatments and protocols. Proposed microbial mediators are not established by these comparisons.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1371/journal.pone.0111001. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### intertidal sediment: applied evidence scope

graph: supported. Targets: ENVO:00002179.

One laboratory experiment in prepared Westerschelde sediment. Copepod addition increased final overlying-water ammonium concentration; combined copepod and diatom addition lowered the fitted initial N2O production rate in a subsequent acetylene-inhibition denitrification-potential assay. The two endpoints use different treatments and protocols. Proposed microbial mediators are not established by these comparisons.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1371/journal.pone.0111001. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### halite: applied evidence scope

graph: supported. Targets: ENVO:03600066.

Figure 3A and Results Carbon Fixation: illuminated suspensions retained more radiocarbon than dark suspensions. Counts per minute quantify the assay response; unmeasured dissolved inorganic carbon prevents conversion to an absolute carbon-fixation rate. Methods describe time-zero controls, while the figure calls them nonviable controls; no killing protocol is inferred. Ammonium-stimulated incorporation and oxygen results are excluded from this graph: ammonia oxidation was not isolated, and oxygen sampling times conflict between Methods and Figure 3C. Section 3.1 and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio after 48 h with UV-A, approximately 1.7-fold relative to controls, with the reported Tukey comparison at P=0.05. The endpoint is a pigment ratio, not a separately established absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate irradiations; Figure 2 says triplicate. Replicate independence is unresolved. No scyB causal mediator is asserted: Table 1's time-zero mean Ct values subtract to -3.01, whereas its printed delta Ct is -2.51. The reported transcription fold change is not independently reproduced.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fmicb.2015.01035, DOI:10.3390/microorganisms8111690. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### endolithic evaporite rock environment: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.bef31e166b.

Figure 3A and Results Carbon Fixation: illuminated suspensions retained more radiocarbon than dark suspensions. Counts per minute quantify the assay response; unmeasured dissolved inorganic carbon prevents conversion to an absolute carbon-fixation rate. Methods describe time-zero controls, while the figure calls them nonviable controls; no killing protocol is inferred. Ammonium-stimulated incorporation and oxygen results are excluded from this graph: ammonia oxidation was not isolated, and oxygen sampling times conflict between Methods and Figure 3C. Section 3.1 and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio after 48 h with UV-A, approximately 1.7-fold relative to controls, with the reported Tukey comparison at P=0.05. The endpoint is a pigment ratio, not a separately established absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate irradiations; Figure 2 says triplicate. Replicate independence is unresolved. No scyB causal mediator is asserted: Table 1's time-zero mean Ct values subtract to -3.01, whereas its printed delta Ct is -2.51. The reported transcription fold change is not independently reproduced.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fmicb.2015.01035, DOI:10.3390/microorganisms8111690. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### endolithic rock environment: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.9de4a94da3.

Results 3.2 and Figure 3: extracted pigments from far-red-grown cultures contained an HPLC chlorophyll-f peak that was absent from visible-light-grown cultures. Spectra average three measurements, not three established independent cultures. This supports a culture-regime response, not a wavelength-only effect, gene knockout mechanism, in-situ flux or universal genus trait. qRT-PCR is not a graph endpoint: Methods print identical primer sequences for chlF and rpoC2. Reference-proteome proteins are not substituted for the experimental culture. Section 3.1 and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio after 48 h with UV-A, approximately 1.7-fold relative to controls, with the reported Tukey comparison at P=0.05. The endpoint is a pigment ratio, not a separately established absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate irradiations; Figure 2 says triplicate. Replicate independence is unresolved. No scyB causal mediator is asserted: Table 1's time-zero mean Ct values subtract to -3.01, whereas its printed delta Ct is -2.51. The reported transcription fold change is not independently reproduced. Results and Figures 2-3 report a far-red fluorescence feature around 715-725 nm in far-red-grown CCMEE 010, absent from white-light-grown CCMEE 010. The nine other tested strains lacked that response. Figure 2 visibly includes the positive CCMEE 010 panel despite its caption referring collectively to negative strains. The graph records a strain-specific spectral response, not a genus-wide phenotype or a measured oxygen-evolution rate. Genome annotation and apcE2 PCR do not by themselves prove expression or causal activity of each FaRLiP gene. No numerical fluorescence effect is digitized.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fmicb.2022.933404, DOI:10.3390/microorganisms10061198, DOI:10.3390/microorganisms8111690. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### pyrite-bearing terrestrial sediment: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.01c8f74327.

Two laboratory experiments use natural riverbed sediment from the near-surface volcanic sulfide deposit at Goshogake, Japan. The graph preserves separate sulfate and nitrate endpoints. It does not assign exclusive electron-donor chemistry, a responsible organism or a field flux.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1002/jgrg.20060. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### nitrobenzene enriched sediment: applied evidence scope

graph: supported. Targets: ENVO:00002182.

Laboratory-amended pond sediment provides an example of nitrobenzene-enriched sediment. The graph encodes measured aqueous responses; direct microbial reduction and microbially mediated chemical reduction are not distinguished.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1016/S0169-7722(98)00139-9. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### solfatara: applied evidence scope

graph: supported. Targets: ENVO:00000217.

A natural fumarole-soil assay represents one sampled compartment of a solfatara. It does not equate the soil with the whole vent or establish a habitat-wide physiological threshold.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1099/00221287-79-2-219. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### subsurface coal core: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.e3e32db016.

A subsurface drill core supplies coal that was broken into pieces before incubation. These measured responses do not establish intact-core flow behavior or field methane production.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1128/AEM.00728-10. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### coalbed methane well: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.42259a4d7e.

One amended well and one unamended well at Lithgow State Coal Mine were monitored for 25 months. Measured cell-count and methane responses support this bounded intervention example. There are no independent replicate wells, and coal-to-methane conversion was not demonstrated.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/1751-7915.12853. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### dry valley: applied evidence scope

graph: supported. Targets: ENVO:00000128.

Parallel +5 C and -5 C incubations of University Valley IT-5 cm core material from 50-55 cm depth show a sample-specific laboratory response. This is not a field warming experiment or a universal dry-valley response.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1038/ismej.2015.239. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### steppe: applied evidence scope

graph: supported. Targets: ENVO:00000262.

A randomized field rainfall experiment in Duolun County supplies topsoil for a 2012 laboratory respiration assay. The selected -60% and +40% treatments are each compared with ambient rainfall; the response is not assumed to increase monotonically across all rainfall levels.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1038/srep24317. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### temperate grassland biome: applied evidence scope

graph: supported. Targets: ENVO:01000193.

A field open-top-chamber experiment at the Central Plains Experimental Range (CPER), Colorado, supplies a site-specific soil response within the temperate grassland biome setting. The endpoint is the 1999 isotope-partitioned respiratory loss of older soil organic carbon, with three chambers per carbon-dioxide level.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1029/2001GB001821, DOI:10.1371/journal.pone.0228899. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### grassland biome: applied evidence scope

graph: supported. Targets: ENVO:01000177.

A field open-top-chamber experiment at the Central Plains Experimental Range (CPER), Colorado, supplies a site-specific soil response within the grassland biome setting. The endpoint is the 1999 isotope-partitioned respiratory loss of older soil organic carbon, with three chambers per carbon-dioxide level.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1029/2001GB001821, DOI:10.1371/journal.pone.0228899. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### temperate broadleaf forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000202.

The July 2016 Ah-horizon compartment assay at the Steigerwald temperate beech-dominated forest supplies a local soil example within the temperate broadleaf forest biome. The measured response is loss of added headspace chloromethane under laboratory incubation, with and without the complete KCN amendment.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1038/s41396-018-0228-4. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000174.

The July 2016 Ah-horizon compartment assay at the Steigerwald temperate beech-dominated forest supplies a local soil example within the forest biome. The measured response is loss of added headspace chloromethane under laboratory incubation, with and without the complete KCN amendment.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1038/s41396-018-0228-4. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### coniferous forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000196.

A two-day field comparison of ammonium sulfate against potassium sulfate in boreal Scots-pine humus near Jadraas, Sweden, supplies a local soil example within coniferous forest biome. Water-extractable ammonium and potential manganese-peroxidase activity are separate measured responses to the complete salt comparison.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/nph.12791. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### tropical broadleaf forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000200.

A 170-day incubation of mineral soil from the Xishuangbanna tropical rainforest compares a single initial glucose pulse with monthly or weekly delivery of the same total glucose carbon. The outcome is isotope-partitioned cumulative native-soil-carbon respiration above the water control.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/gcb.12458, DOI:10.3390/f10030242. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### tropical moist broadleaf forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000228.

A field comparison in primary rainforest on the Osa Peninsula, Costa Rica, contrasts doubled leaf-litter inputs with monthly litter removal. It records two separate measurements: surface-soil carbon concentration and cumulative soil-surface CO2 release over the experimental period.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/j.1365-2486.2012.02749.x. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### mediterranean forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000199.

A local field comparison in the Prades holm-oak forest contrasts below-strip soil in rainfall/runoff exclusion plots with control soil. The selected response is the potential beta-glucosidase activity of upper soil sampled in May 2003 and measured under laboratory assay conditions.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1016/j.soilbio.2004.08.004. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### temperate coniferous forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000211.

The Blodgett field experiment compares warmed and control plots in a conifer-dominated forest. Three separate lipid measurements respond after 4.5 years: subsoil PLFA concentration, deeper core-lipid brGDGT concentration and the profile-level anteiso/iso PLFA ratio. Their depth ranges and proxy limitations remain distinct.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.5194/soil-7-477-2021. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### mixed forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000198.

The Changbai mixed Korean pine forest experiment compares nitrogen addition with a water-matched control under ambient throughfall. A lower potential beta-glucosidase/acid-phosphatase activity ratio is reported separately in each of three sampled soil layers. The ratio does not itself establish phosphorus limitation or enzyme expression.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3390/f16010004. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### temperate mixed forest biome: applied evidence scope

graph: supported. Targets: ENVO:01000212.

The Changbai mixed Korean pine forest experiment compares nitrogen addition with a water-matched control under ambient throughfall. A lower potential beta-glucosidase/acid-phosphatase activity ratio is reported separately in each of three sampled soil layers. The ratio does not itself establish phosphorus limitation or enzyme expression.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3390/f16010004. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### cropland biome: applied evidence scope

graph: supported. Targets: ENVO:01000245.

A field-management comparison in a barley, pea and wheat rotation at Boigneville, France. The selected NT-versus-NN contrast concerns a laboratory potential assay in the upper 5 cm of soil. It does not establish in-situ nitrogen flux, a whole-profile response or microbial mediation.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/j.1462-2920.2009.02070.x. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### mangrove biome: applied evidence scope

graph: supported. Targets: ENVO:01000181.

A Rhizophora mangle planting experiment at Little Mud Creek, Florida, supports a local treatment response among eight single-maternal-cohort plantings. Cohort assignment includes genetic and other maternal effects; no isolated genotype, named bacterial taxon or microbial process mechanism is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1002/ece3.6989. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### tropical grassland biome: applied evidence scope

graph: supported. Targets: ENVO:01000192.

A local laboratory response; field fire effects, organism-specific mediation and universal warming responses are not established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.5194/bg-7-3459-2010. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### river bed: applied evidence scope

graph: supported. Targets: ENVO:00000384.

A local laboratory comparison on sampled riverbed sediment; no general rewetting response or specific microbial mediator is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fmicb.2018.02794. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### stream bed: applied evidence scope

graph: supported. Targets: ENVO:00000383.

A local laboratory comparison on sampled riverbed sediment; no general rewetting response or specific microbial mediator is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3389/fmicb.2018.02794. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### cave floor sediment: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.5e356e8cab.

A controlled enrichment-culture example; no field response or specific microbial mediator is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.4311/2011MB0227. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### alkaline flat: applied evidence scope

graph: supported. Targets: ENVO:00000196.

A local laboratory response in soil from the drained Texcoco lakebed. Carbon sources and microbial mediators are not resolved.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.3390/microorganisms9061297. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### stony desert: applied evidence scope

graph: supported. Targets: ENVO:00000183.

A local laboratory hydration response. The sampled soil is distinguished from its stony-desert setting; no specific taxon, hydrogenase or carbon-fixation pathway is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1128/mSystems.01131-20. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### insect nest refuse dump: applied evidence scope

graph: supported. Targets: habitatmech:GOLD.08b797ed27.

A laboratory response of stored refuse from Acromyrmex lobicornis colonies in north-western Patagonia. The local sampled substrate and water treatment are distinguished from the broader insect nest refuse-dump habitat.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/aec.12059. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### rocky desert: applied evidence scope

graph: supported. Targets: ENVO:00000173.

A local field substrate comparison at the inland Namib array. Marble and opaque travertine differ in several properties; the graph records the composite treatment and does not isolate light or rainfall as its mechanism.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1111/1758-2229.13290. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### plain: applied evidence scope

graph: supported. Targets: ENVO:00000086.

A local laboratory hydration response in soil from one Namib gravel plain. The same Namib assay is proposed for the separate stony-desert owner and is not independent replication. The sampled soil remains distinct from its plain setting; no specific taxon, hydrogenase or carbon-fixation pathway is established.

Applied content retains the reviewed sample, treatment and measured-endpoint limits. References: DOI:10.1128/mSystems.01131-20. Shared studies are not independent replication; graph placement does not establish a universal habitat response.

### One retained taxon lacks a label and association roles remain unresolved

provenance: concern. Targets: ENVO:00002045.

No taxon-label or original association-role correction is in this application.

### The combined causal chain exceeds the cited studies

evidence: concern. Targets: habitatmech:GOLD.2e404ba6a0.

This owner receives two citation-note repairs only; its unsupported combined mechanism remains unchanged.

### Five related or broad synonyms are emitted as exact

consistency: concern. Targets: ENVO:00000044.

Bog and wetland are corrected, but three overlapping ENVO/PREGO contributions remain unresolved.

### The curated rock environment overlaps an existing ENVO identity

identity: concern. Targets: habitatmech:GOLD.9de4a94da3.

Graph and contextual-parent repairs do not settle equivalence with ENVO:01000303.

### Dry-stream-bed synonym remains incorrectly exact

consistency: concern. Targets: ENVO:00000383.

The dry-bed source collision is outside the single stream-channel annotation correction.

### Submerged-parent applicability to dry beds needs adjudication

grounding: concern. Targets: ENVO:00000383.

No ontology-parent temporal adjudication or replacement is proposed.

### Three ENVO synonym scopes remain incorrect

consistency: concern. Targets: ENVO:00000196.

Only chott is corrected; kavir, playa and salina source collisions remain.

### Imported taxon habitat provenance remains unverified

evidence: concern. Targets: ENVO:00000173.

The graph and desert synonym correction do not verify original PREGO occurrence.

### Three related ENVO synonyms are represented as exact

consistency: concern. Targets: ENVO:00000086.

Only interfluve is corrected; llanos and outwash plain source collisions remain.

### Two ranked associations retain missing scientific labels

provenance: concern. Targets: ENVO:00000086.

No new labels or original sample-role evidence is supplied for the two associations.

## Findings

### F1: Nine assay endpoints exceed the cellular STATE or QUALITY meanings

minor / resolved / confirmed; issue key: nine-soil-assay-endpoints-outside-cellular-state-quality.

Historical finding: The selected DNA-abundance, nitrogen-loss, granulation-probability, fitted-temperature-sensitivity, fitted-decay, optical-density, mineral-release-rate and net-carbon-balance nodes describe assay or derived quantities. Their present STATE/QUALITY assignments exceed the native cellular meanings. All nine now have validated private proposals: a DNA-pool type correction; granule formation with a probability predicate; dissolved silicon with an initial-release-rate predicate; two total-nitrogen pools with third-harvest percentage-loss predicates; carbon mineralization with a fitted-Q10 predicate; and three explicitly named assays with fitted annual-decay, maximum-OD600 and calculated net-carbon-balance predicates. Each preserves the measured quantity and limitations through a source-specific representation. None is applied, so the grouped finding remains open. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F2: The bounded sediment experiment is not represented

minor / resolved / confirmed; issue key: envo-00002045-bounded-iron-assay-unrepresented.

Historical finding: The private three-node, two-edge proposal has not been added to the maintained owner. Its application must preserve the experimentally anaerobic material scope and two separate product responses. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F3: One retained taxon lacks a label and association roles remain unresolved

minor / open / confirmed; issue key: envo-00002045-prego-36987-association-provenance.

Historical finding: NCBITaxon:36987 is unlabeled in the frozen rank24 source row and current record. The ranked list remains source-attributed association evidence; membership alone must not become characteristic presence or mechanistic participation. No label or source role is invented in this proposal. Applied assessment: No taxon-label or original association-role correction is in this application.

### F4: The bounded component experiment is not represented

minor / resolved / confirmed; issue key: envo-01000747-saprolitic-component-assay-unrepresented.

Historical finding: The first three-node, two-edge component graph remains unapplied within the two-experiment proposal. Its geological relevance is a curator inference combining regolith-profile usage with the Tontouta sampled-saprolite provenance. It must remain a component-level laboratory example. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F5: The regolith-inoculum experiment is not represented

minor / resolved / confirmed; issue key: envo-01000747-interface-inoculum-assay-unrepresented.

Historical finding: The second six-node, five-edge private graph is supported as an inoculum-source example. Its habitat edge records sampling provenance; the experimental culture used fresh ground rock and a separate later acid assay. It remains unapplied and does not establish whole-layer weathering. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F6: Active habitat notes cite unrelated publications

major / resolved / confirmed; issue key: gold-2e404ba6a0-definition-reference-mismatch.

Historical finding: The exact decision and definition rows cite a medical PMID and an unrelated methods DOI as support for the glacier-cryoconite scope distinction. Neither provides that support. The invalid support can be withdrawn without asserting a replacement identity or merging owners. A validated private proposal now performs this withdrawal in the two exact rows, but it is unapplied and the finding remains open. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F7: The combined causal chain exceeds the cited studies

major / open / confirmed; issue key: gold-2e404ba6a0-genomic-eps-nitrogen-causal-overreach.

Historical finding: The maintained graph converts putative gene content and separate granulation or nitrogen observations into a common selective, expression and catalytic chain. In particular, genomic EPS annotations do not establish their expression; EPS staining does not isolate EPS mediation; and no inspected evidence connects these EPS genes to the asserted nitrogen-cycling effect. This finding does not reject the individual observed phenomena. Applied assessment: This owner receives two citation-note repairs only; its unsupported combined mechanism remains unchanged.

### F8: Five related or broad synonyms are emitted as exact

major / open / confirmed; issue key: peatland-ontology-synonym-scope-inflation.

Historical finding: Current ENVO types bog, morass, muskeg and peat bog as related and wetland as broad. The record emits all five as exact. Two guarded corrections pass native projection; the other three overlap PREGO related entries and need a non-lossy representation. Do not weaken guards or overwrite PREGO provenance to force the full correction. Applied assessment: Bog and wetland are corrected, but three overlapping ENVO/PREGO contributions remain unresolved.

### F9: Two evidence notes cite nonexistent Figure 2 panels

minor / resolved / confirmed; issue key: peatland-salt-response-figure-panel-locators.

Historical finding: Brauer 2011 Figure 2 is a single dual-axis plot. Two salt-response notes call it Figure 2A and Figure 2B. Replace those locators with Figure 2 and the corresponding axis without changing the supported response claims. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F10: The bounded lake-sediment experiment is not represented

minor / resolved / confirmed; issue key: envo-00000546-bounded-molybdate-assay-unrepresented.

Historical finding: The reviewed two-node, one-edge candidate remains private. Integration must retain the exact sediment preparation, intervention range and methane-production rate; adding it would not establish all mechanisms of the habitat. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F11: The selected derived-material response is not represented

minor / resolved / confirmed; issue key: tropical-e-kaolinite-leachate-response-unrepresented.

Historical finding: The current owner has no overlay for the inspected Peat DOM kaolinite contrast. A private candidate preserves its calcined preparation and relative-assay endpoint. This is a bounded enrichment opportunity, not a schema defect or a finding that all E-horizon biology is understood. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F12: The supported reactor flow response is not represented

minor / resolved / confirmed; issue key: sandy-sediment-flow-oxygen-response-unrepresented.

Historical finding: The maintained record has no causal overlay for the inspected flow intervention. The private proposal preserves material provenance, the experimental unit and the measured oxygen endpoint. This is a bounded enrichment opportunity under the active goal, not a schema violation or evidence of complete sediment biology. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F13: Supported laboratory glucose responses are not represented

minor / resolved / confirmed; issue key: stream-sediment-glucose-assay-responses-unrepresented.

Historical finding: The current stream-sediment owner has no graph for the selected nitrification and oxygen-consumption experiments. The figure-checked private candidate supplies a bounded five-node, four-edge representation without adding an ammonium-competition mediator. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F14: Measured groundwater endpoints use exposure and community types

minor / resolved / confirmed; issue key: envo-01001004-groundwater-measured-endpoint-types.

Historical finding: The uranium-concentration node uses ENVIRONMENTAL_FACTOR and the Geobacteraceae clone-fraction node uses COMMUNITY. The validated private correction uses ENVIRONMENTAL_PARAMETER and an explicit EXPERIMENTAL_FACTOR assay with a clone-fraction predicate. Apply the matching existing-test change in the same later batch. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F15: Supported pasture O-horizon nitrogen responses remain unrepresented

minor / resolved / confirmed; issue key: gold-b220a9866e-bounded-microbial-causal-evidence-gap.

Historical finding: New primary evidence matches both pasture use and the O horizon and supports two measured treatment responses. The four-node, three-edge candidate is validated privately but has not been applied. The enrichment finding therefore remains open with a narrower remaining action. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F16: Supported prepared-sediment responses are unrepresented

minor / resolved / confirmed; issue key: silty-intertidal-sediment-stock-nitrogen-responses-unrepresented.

Historical finding: Neither maintained owner has a causal overlay. The inspected intervention supports two bounded endpoint contrasts in one source experiment, and the private proposals preserve those limits. This is a goal-specific enrichment opportunity, not a claim that either existing record violates the schema or that all relevant sediment biology is now known. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F17: The endolithic-rock graph overstates mixed evidence as one active mechanism

major / resolved / confirmed; issue key: endolithic-rock-bundled-potential-as-active-mechanism.

Historical finding: Four existing edges combine distinct natural systems and laboratory cultures. Genomic potential is presented as expression and metabolic activity; presence/abundance is presented as experimental selection. Seven candidate placements replace the bundle with measured contrasts, but they remain unapplied. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F18: Halite material has an environmental-system context parent

major / resolved / confirmed; issue key: halite-material-gold-context-parent-not-broader.

Historical finding: The source-derived parent is not a strictly broader material class. The native exclusion must use the minted GOLD source identifier and exact path, not the resolved ENVO child identifier. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F19: The two salt owners lack supported light-response examples

minor / resolved / confirmed; issue key: halite-evaporite-measured-light-responses-unrepresented.

Historical finding: The inspected halite preparations support radiocarbon-incorporation and pigment-ratio contrasts for two material/environment placements. These are bounded enrichment opportunities; neither placement proves a universal microbial mechanism or independent replication. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F20: The curated rock environment overlaps an existing ENVO identity

minor / open / confirmed; issue key: endolithic-rock-ontology-identity-overlap-unresolved.

Historical finding: The two native definitions, an exact synonym and the local-scale GOLD triad expose an unresolved correspondence with ENVO:01000303. This confirms a reconciliation task, not a demonstrated instruction to merge. Both identities and their distinct source annotations remain unchanged. Applied assessment: Graph and contextual-parent repairs do not settle equivalence with ENVO:01000303.

### F21: Pyrite definition relies on unrelated and unverified citations

major / resolved / confirmed; issue key: gold-01c8f74327-definition-source-support.

Historical finding: The maintained decision and definition cite an unrelated hemolysin PMID and an AEM DOI unresolved by the checked Crossref route. The definition also makes guild support constitutive without evidence for every instance. Two privately projected row replacements correct the source support and limit the definition to the material; maintained inputs are still unchanged. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later source-locator correction points to Results 3.2 paragraph 26 without changing the assay response or source scope.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later source-locator correction points to Results 3.2 paragraph 26 without changing the assay response or source scope. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F22: Two supported laboratory contrasts remain unrepresented

minor / resolved / confirmed; issue key: gold-01c8f74327-supported-assay-graph-missing.

Historical finding: The graphless owner has a source-matched nitrate-addition contrast and a separate sterilization contrast. A five-node, four-edge candidate is validated privately. This is a goal-specific enrichment opportunity, not a claim that an optional graph is schema-required or that all habitat mechanisms are known. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later source-locator correction points to Results 3.2 paragraph 26 without changing the assay response or source scope.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later source-locator correction points to Results 3.2 paragraph 26 without changing the assay response or source scope. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F23: Reported starch-treatment responses are not represented

minor / resolved / confirmed; issue key: envo-00002182-supported-starch-assay-graph-missing.

Historical finding: The record has no graph despite an inspected primary experiment supporting two qualitative aqueous endpoint contrasts. A four-node, three-edge native candidate is prepared, with the design and measurement limits retained. This is a goal-specific optional enrichment opportunity and remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F24: A supported fumarole-soil drying response is not represented

minor / resolved / confirmed; issue key: envo-00000217-supported-fumarole-drying-graph-missing.

Historical finding: The maintained record is graphless. A three-node, two-edge private overlay represents one experimentally supported soil response with explicit material and assay limits. This is a goal-specific enrichment opportunity and stays open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F25: Active evidence rationale contains unrelated or unestablished support

major / resolved / confirmed; issue key: coal-core-active-citation-repair.

Historical finding: The core decision and definition rationales cite unrelated PMID 20581832 and unverified definition support from the geochemistry-methods DOI. A directly inspected primary source supplies core collection context. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F26: The well context is emitted as a superclass of coal material

major / resolved / confirmed; issue key: coal-core-well-context-parent.

Historical finding: The exact GOLD source-path contribution creates a material-as-construction hierarchy error. Preserve the independently curated coal genus and exclude only the well context. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F27: Supported core-derived microcosm responses are absent

minor / resolved / confirmed; issue key: coal-core-supported-microcosm-graph-missing.

Historical finding: One four-node, four-edge private graph preserves the material preparation and reports the two measured contrasts. This goal-specific enrichment remains unapplied; it does not resolve intact-core or field-mechanism coverage. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F28: The active rationale lacks verified definition support

major / resolved / confirmed; issue key: coal-well-active-citation-repair.

Historical finding: Two owner rationale rows cite unrelated PMID 20581832 and unestablished support from a coal-geochemistry methods DOI. Replace them with inspected well-site evidence. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F29: The surrounding environment is emitted as a construction superclass

major / resolved / confirmed; issue key: coal-well-deep-subsurface-context-parent.

Historical finding: The GOLD path contributes the deep-subsurface environmental system as a parent of the constructed well. Preserve the human-construction genus and exclude this exact location context. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F30: A supported bounded field-intervention example is absent

minor / resolved / confirmed; issue key: coal-well-supported-field-graph-missing.

Historical finding: The private four-node, three-edge graph retains one well per arm and measured methane/cell-count endpoints. The enrichment is not yet applied and does not prove sustained coal conversion. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F31: A supported sampled-permafrost temperature response is not represented

minor / resolved / confirmed; issue key: envo-00000128-supported-permafrost-temperature-graph-missing.

Historical finding: The maintained record is graphless. A private three-node, two-edge overlay represents a controlled laboratory response for one sampled core depth. This goal-specific enrichment stays open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F32: Supported rainfall effects on sampled-soil respiration are not represented

minor / resolved / confirmed; issue key: envo-00000262-supported-rainfall-soil-respiration-graph-missing.

Historical finding: The maintained record is graphless. A four-node, four-edge private overlay captures two experimentally supported contrasts while retaining laboratory measurement and field-sampling limits. This goal-specific enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F33: A supported CPER soil-carbon response is absent from the biome graph

minor / resolved / confirmed; issue key: envo-01000193-supported-cper-soil-carbon-response-missing.

Historical finding: The maintained owner is graphless. The private three-node, two-edge proposal records the controlled CO2 contrast with its regional applicability and isotope-estimation limits. This goal-specific enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F34: A supported CPER soil-carbon response is absent from the grassland-biome graph

minor / resolved / confirmed; issue key: envo-01000177-supported-cper-soil-carbon-response-missing.

Historical finding: The maintained owner is graphless. The private three-node, two-edge proposal records the controlled CO2 contrast with its regional applicability and isotope-estimation limits. This goal-specific enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F35: A supported Ah-soil chloromethane response is absent from the broadleaf-biome graph

minor / resolved / confirmed; issue key: envo-01000202-supported-ah-chloromethane-response-missing.

Historical finding: The maintained owner is graphless. A private four-node, three-edge proposal records the local KCN contrast with its compartment and measurement limits. This enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F36: A supported Ah-soil chloromethane response is absent from the forest-biome graph

minor / resolved / confirmed; issue key: envo-01000174-supported-ah-chloromethane-response-missing.

Historical finding: The maintained owner is graphless. A private four-node, three-edge proposal records the local KCN contrast with its compartment and measurement limits. This enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F37: Supported pine-humus salt responses are absent from the coniferous-biome graph

minor / resolved / confirmed; issue key: envo-01000196-supported-pine-humus-salt-responses-missing.

Historical finding: The maintained owner is graphless. A private five-node, four-edge proposal preserves a controlled compound comparison and two separate measured outcomes. This enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F38: The supported glucose-regimen response is absent from the tropical broadleaf biome graph

minor / resolved / confirmed; issue key: envo-01000200-supported-glucose-regimen-response-missing.

Historical finding: The maintained owner is graphless. A four-node, three-edge private proposal preserves the controlled delivery comparison and its estimated respiratory outcome, with a separate soil compartment and explicit regional scope. The enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F39: Supported litter-contrast carbon responses are absent from the tropical moist forest graph

minor / resolved / confirmed; issue key: envo-01000228-supported-litter-contrast-carbon-responses-missing.

Historical finding: The maintained owner is graphless. A five-node, four-edge private proposal preserves the addition-versus-removal comparison and its two measured carbon outcomes, with a separate soil compartment and explicit regional scope. The enrichment remains open until maintained application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F40: Supported spring enzyme-assay response is absent from the Mediterranean forest graph

minor / resolved / confirmed; issue key: envo-01000199-supported-spring-glucosidase-response-missing.

Historical finding: The maintained owner is graphless. A private four-node, three-edge candidate preserves the complete field intervention and its measured spring upper-soil response. The enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F41: Supported warming-associated lipid responses are absent from the temperate coniferous graph

minor / resolved / confirmed; issue key: envo-01000211-supported-warming-lipid-responses-missing.

Historical finding: The maintained owner is graphless. A private six-node, five-edge candidate preserves the complete field treatment and three separately measured lipid endpoints. The enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F42: Supported nitrogen-associated enzyme-ratio response is absent from the mixed forest graph

minor / resolved / confirmed; issue key: envo-01000198-supported-nitrogen-enzyme-ratio-missing.

Historical finding: The maintained owner is graphless. A private four-node,three-edge candidate preserves the complete N50-versus-CK comparison and measured BG/ACP ratio at each sampled depth. The enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F43: Supported nitrogen-associated enzyme-ratio response is absent from the temperate mixed forest graph

minor / resolved / confirmed; issue key: envo-01000212-supported-nitrogen-enzyme-ratio-missing.

Historical finding: The maintained owner is graphless. A private four-node, three-edge candidate preserves the complete N50-versus-CK comparison and measured BG/ACP ratio at each sampled depth. The enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F44: Supported tillage response is absent from the cropland biome graph

minor / resolved / confirmed; issue key: envo-01000245-supported-tillage-potential-response-missing.

Historical finding: The maintained owner is graphless. A private four-node, three-edge candidate preserves the NT-versus-NN field comparison and surface-soil potential nitrite oxidation endpoint. Enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F45: Supported maternal-cohort response is absent from the mangrove biome graph

minor / resolved / confirmed; issue key: envo-01000181-supported-maternal-cohort-response-missing.

Historical finding: The native owner is graphless. A private four-node, three-edge candidate represents a randomized planting comparison and its bounded soil community fingerprint response. Enrichment remains open until native application and acceptance. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F46: Supported incubation-temperature response is missing from the tropical grassland graph

minor / resolved / confirmed; issue key: envo-01000192-supported-incubation-temperature-response-missing.

Historical finding: The graphless native owner lacks this evidence-backed local example. A private four-node, three-edge candidate is validated but unapplied. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F47: Supported rainfall-assay example is missing

minor / resolved / confirmed; issue key: envo-00000384-rainfall-assay-example-missing.

Historical finding: The validated private graph remains unapplied. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F48: Imported exact synonym overstates equivalence

major / resolved / confirmed; issue key: envo-00000384-watercourse-synonym-scope.

Historical finding: 'watercourse' has BROAD_SYNONYM in the inspected original ENVO release. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F49: Supported rainfall-assay example is missing

minor / resolved / confirmed; issue key: envo-00000383-rainfall-assay-example-missing.

Historical finding: The validated private graph remains unapplied. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F50: Imported exact synonym overstates equivalence

major / resolved / confirmed; issue key: envo-00000383-stream-channel-synonym-scope.

Historical finding: 'stream channel' has RELATED_SYNONYM in the inspected original ENVO release. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F51: Dry-stream-bed synonym remains incorrectly exact

major / open / confirmed; issue key: envo-00000383-dry-stream-bed-source-collision.

Historical finding: A native probe rejects the correction because multiple source annotations share the spelling; no guard was bypassed. Applied assessment: The dry-bed source collision is outside the single stream-channel annotation correction.

### F52: Submerged-parent applicability to dry beds needs adjudication

major / open / provisional; issue key: envo-00000383-submerged-parent-temporal-scope.

Historical finding: A strict broader-parent reading may conflict with the documented dry-bed subtype. No unsupported parent replacement is proposed. Applied assessment: No ontology-parent temporal adjudication or replacement is proposed.

### F53: Supported culture example is missing

minor / resolved / confirmed; issue key: habitatmech-gold.5e356e8cab-culture-ammonia-example-missing.

Historical finding: The source-backed graph is privately validated but absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F54: Definition bibliography identifies unrelated studies

major / resolved / confirmed; issue key: habitatmech-gold.5e356e8cab-unrelated-definition-citations.

Historical finding: Replace the mismatched references and unsupported origin enumeration through the decision and definition inputs. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F55: Cave location is incorrectly represented as a broader material

major / resolved / confirmed; issue key: habitatmech-gold.5e356e8cab-cave-context-parent.

Historical finding: The exact GOLD parent contribution is contextual; the independent sediment genus remains valid. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F56: Exact synonym omits the defining floor restriction

major / resolved / confirmed; issue key: habitatmech-gold.5e356e8cab-floor-unspecific-exact-synonym.

Historical finding: Remove the authored floor-unspecific exact alias without changing raw source labels. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F57: Supported local response graph is missing

minor / resolved / confirmed; issue key: envo-00000196-residue-co2-example-missing.

Historical finding: A scoped laboratory example is privately validated but absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F58: Chott is incorrectly typed as exact

major / resolved / confirmed; issue key: envo-00000196-chott-synonym-scope.

Historical finding: Apply the guarded RELATED correction with its native history. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F59: Three ENVO synonym scopes remain incorrect

major / open / confirmed; issue key: envo-00000196-overlapping-source-synonym-scopes.

Historical finding: Kavir, playa and salina require a source-preserving resolution. Current native guards reject their overlapping PREGO contributions; do not bypass the guard. Applied assessment: Only chott is corrected; kavir, playa and salina source collisions remain.

### F60: Supported hydration graph is missing

minor / resolved / confirmed; issue key: envo-00000183-namib-hydration-example-missing.

Historical finding: The source-backed graph is privately validated but absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F61: Generic desert synonym is incorrectly exact

major / resolved / confirmed; issue key: envo-00000183-desert-synonym-scope.

Historical finding: Restore the BROAD scope through the reviewed native annotation row. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F62: Supported water-addition example is missing

minor / resolved / confirmed; issue key: habitatmech-gold.08b797ed27-moisture-co2-example-missing.

Historical finding: The source-backed graph passes private focused validation but is absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F63: Definition bibliography identifies unrelated papers

major / resolved / confirmed; issue key: habitatmech-gold.08b797ed27-unrelated-definition-citations.

Historical finding: Replace the former PMID/DOI pair and simplify the unsupported required waste composition. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F64: Whole nest is incorrectly treated as a broader refuse habitat

major / resolved / confirmed; issue key: habitatmech-gold.08b797ed27-whole-nest-parent.

Historical finding: Repair the genus and exclude the exact GOLD whole-nest context contribution. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F65: Ant-only synonym is narrower than the owner

major / resolved / confirmed; issue key: habitatmech-gold.08b797ed27-ant-only-exact-synonym.

Historical finding: Remove the ant-only authored exact alias without altering the broad source concept. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph, material genus and provenance. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F66: Supported field-substrate example is missing

minor / resolved / confirmed; issue key: envo-00000173-field-substrate-example-missing.

Historical finding: The native private graph is validated but absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F67: Generic desert synonym is incorrectly exact

major / resolved / confirmed; issue key: envo-00000173-desert-synonym-scope.

Historical finding: Restore the original BROAD scope through the exact native correction row. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F68: Imported taxon habitat provenance remains unverified

minor / open / confirmed; issue key: envo-00000173-imported-taxon-provenance-unverified.

Historical finding: Inspect the original PREGO isolate/genome annotation supporting rock-pavement occurrence; the available type-strain abstract describes a hot spring in Black Rock Desert. The confirmed finding is the evidence gap, not proven invalid occurrence. Applied assessment: The graph and desert synonym correction do not verify original PREGO occurrence.

### F69: Supported hydration graph is missing

minor / resolved / confirmed; issue key: envo-00000086-namib-hydration-example-missing.

Historical finding: The source-backed graph is privately validated but absent from the maintained record. Applied assessment: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC.

Disposition: The inspected applied records and authoritative inputs now contain the exact reviewed correction or bounded graph example. Preserve the source-specific assay, compartment, replication and causal-inference limits; the rendered products have been inspected and the committed batch has passed full QC. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does not close an external issue.

### F70: Three related ENVO synonyms are represented as exact

major / open / confirmed; issue key: envo-00000086-flattened-ontology-synonym-scopes.

Historical finding: The inspected original types interfluve, llanos and outwash plain as RELATED. A guarded interfluve correction is ready but unapplied. The other two names also carry PREGO related annotations; their correction requires preserving both sources rather than overwriting one. This major finding remains open after the bounded singleton repair until all three scopes are resolved. Applied assessment: Only interfluve is corrected; llanos and outwash plain source collisions remain.

### F71: Two ranked associations retain missing scientific labels

minor / open / confirmed; issue key: envo-00000086-prego-unlabeled-association-provenance.

Historical finding: Ranks 8 and 17 retain taxids 104660 and 328552 without source labels. Original sample roles have not been inspected. Preserve the attributed observations without asserting characteristic presence, deleting them, or assigning them as the experimental hydrogen-uptake actors. Applied assessment: No new labels or original sample-role evidence is supplied for the two associations.

## Recommended Actions And Acceptance Checks

### ACT1

Address the remaining finding: No taxon-label or original association-role correction is in this application.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT2

Address the remaining finding: This owner receives two citation-note repairs only; its unsupported combined mechanism remains unchanged.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT3

Address the remaining finding: Bog and wetland are corrected, but three overlapping ENVO/PREGO contributions remain unresolved.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT4

Address the remaining finding: Graph and contextual-parent repairs do not settle equivalence with ENVO:01000303.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT5

Address the remaining finding: The dry-bed source collision is outside the single stream-channel annotation correction.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT6

Address the remaining finding: No ontology-parent temporal adjudication or replacement is proposed.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT7

Address the remaining finding: Only chott is corrected; kavir, playa and salina source collisions remain.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT8

Address the remaining finding: The graph and desert synonym correction do not verify original PREGO occurrence.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT9

Address the remaining finding: Only interfluve is corrected; llanos and outwash plain source collisions remain.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

### ACT10

Address the remaining finding: No new labels or original sample-role evidence is supplied for the two associations.

- Inspect exact source, authoritative identity or experimental evidence for the unresolved claim.
- Retain source attribution, assertion units, stable record identity and predecessor finding continuity.
- Apply justified edits through maintained inputs; regenerate and inspect complete affected records and pass the applicable native gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/; All 53 applied records and complete generated components | supports | All 53 complete record projections and the actual changed components were inspected. Exact equivalence checks reconcile the final generated records to those readings and native events, with the corrected nitrobenzene record read whole. The target records contain 59 graphs, 235 nodes and 178 edges; 45 graphs are new and 12 existing graphs are revised. The other 3165 records remain byte-identical. |
| E2 | scripts/run_qc.py; Actual complete committed gate at 4d595cc345b60c83bbb6362ab221bf91c5264a14 | supports | Full QC exited zero at the same clean starting and ending commit. This establishes implementation acceptance for this batch, not whole-corpus scientific completeness. |
| E3 | curation/; Applied overlays, authoritative tables and append-only histories | supports | The exact reviewed overlay, source-item decision, definition, parent-exclusion and annotation changes were applied through native writers and generation. The original 249 committed files are verified as historical Git blobs; 41 corrected corpus/product files are pinned at the current commit. The deleted terrestrial nest path is historical only. Remaining identity, provenance and mechanism limitations stay open. |
| E4 | scripts/run_shared_evidence_validator.py; Strict evidence gate with unchanged exception ledger | supports | The gate reports 2108 evidence items, 884 validated quotations and 1038 unquoted items; 28 known missing-cache, one known unsupported-reference and 157 known snippet findings remain. No input errors, unmeasured findings outside selectors or new exceptions were introduced. Technical acceptance does not certify unquoted interpretations. |
| E5 | conf/id_label_targets.yaml; Corrected ontology-label correspondence | supports | The configured gate passes with 1307 canonical labels, one synonym, five declared exceptions and 2276 items skipped for lack of an adapter. The single new mismatch was repaired to the canonical nitrobenzene-enriched sediment label while preserving the narrower experimental scope in descriptions. |
| E6 | pages/; Rendered products and factored visible-text review | supports | All 53 graph-bearing target pages preserve their URLs and propagate graph summaries, node labels/types/identifiers/groundings, edge descriptions/evidence and history. The unchanged renderer omits 194 full node descriptions in this target set, including 46 descriptions unchanged from the base; those remain available in inspected YAML records. Exact record-string equivalence factors repeated scientific text; all remaining changed visible prose, term-request rows, README and map metadata were read. All 3218 map identifiers, finite coordinates, source metadata and mirrored artifacts were checked. No independent visual layout review is asserted. |
| E7 | history/; 80 actual native session histories and 59 graph events | supports | All native history prose was read. The original 57 graph events and 76 session histories are supplemented by the canonical-label correction and the subsequent nest-category and pyrite-locator corrections, totaling 59 graph events and 80 session histories. This review itself creates no new curation event or native record-status promotion. |
| E8 | tests/test_stage2_causal_graph_curation.py; Scoped event-history regression repair | supports | Two assertions within the stage-3 test now require the prior REVISE_CAUSAL_GRAPH event to remain and every overlay event to propagate to its generated record. They no longer incorrectly require that revision to remain the last event after an appended UPDATE. All protein, sequence, taxon and source-scope checks remain; 13 focused tests and lint pass. |
| E9 | reviews/structured/; Canonical predecessor heads and frozen finding boundaries | supports | The ignored-file-independent traversal of 2669 canonical bundles was refreshed and every canonical hash remains identical to the finding-head discovery. It identified all selected finding heads. Groundwater continues from the later applied follow-up F14, with the original proposal retained as underlying evidence. All predecessor target sets and issue keys are preserved. One generic-biofilm finding lies outside this batch and is not superseded. |
| E10 | data/habitats/host_associated/nest_dump.yaml; curation/causal_graphs/pyrite_containing.yaml; Corrective commits 9355f884 and 4d595cc3; complete corrected records, histories and products | supports | The original full QC failed the host-parent/category invariant. The nest record now uses HOST_ASSOCIATED consistently with its retained animal-associated genus, while preserving identity, slug, URL and graph. Pyrite evidence now correctly locates Results 3.2 paragraph 26; its measured response and direction are unchanged. The focused host regression, overlay/history/reproduction/ontology gates and corrected products were inspected. The original failed receipt remains retained. |
| E11 | pages/; README.md; curation/term_requests/envo_robot_template.tsv; Final corrective product inspection at the current committed bytes | supports | All 33 corrective product files were inspected. Both record URLs and 852 redirects remain unchanged; the nest category move propagates to navigation, browse and map metadata. Complete graph descriptions remain in YAML because the existing renderer omits full node descriptions. No independent visual-layout inspection is claimed. |
| P1 | reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml; Immutable prior scientific assessment and source scope | supports | Ten current nodes exceed the native STATE/QUALITY meanings. Nine source-specific corrections are prepared privately: the alpine DNA pool, cryoconite granule formation, dissolved-silicon release, two representations of one bulk-soil nitrogen-loss experiment, boreal carbon mineralization with its fitted Q10 response, a paramo litterbag assay with its fitted annual decay response, a salt-mine-isolate optical assay and a tropical-soil isotope-partitioning assay. The last two preserve maximum OD600 and calculated day-170 net carbon balance explicitly. The generic biofilm cohesion representation remains unselected. Both grouped findings remain open; no maintained graph or coverage changes. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P2 | reviews/structured/20261212T213104Z-anaerobic-sediment-iron-assay-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A three-node, two-edge private candidate is supported as a bounded laboratory example. Current identity and metadata remain unchanged. The graph-addition and separate PREGO provenance findings stay open pending their respective acceptance work. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P3 | reviews/structured/20261212T223926Z-regolith-two-experimental-contexts-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Two private graphs (nine nodes, seven edges) preserve distinct experiments: organic amendment of sampled Tontouta saprolite and Guaba Ridge regolith-derived inoculation of fresh ground quartz diorite. The whole-layer identity and source lifecycle remain intact. Both addition findings stay open pending applied acceptance; current GOLD membership does not reconcile frozen counts or identify publication specimens. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P4 | reviews/structured/20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A private two-row correction withdraws the unrelated active citations while preserving the current identity, definition and graph. The complete projection changes only generated curation history and leaves 3217 other concepts identical. Both major findings remain open; the compound causal mechanism and protein instances still need source-specific review. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P5 | reviews/structured/20261212T230221Z-peatland-locators-and-synonym-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Two salt-response notes cite nonexistent Figure 2 panels, and five ontology synonyms have inflated exact scope. The current-base private proposal corrects both locators and the bog/wetland scopes while preserving all other records. Three overlapping-source synonyms remain unresolved. Nothing has been applied, and the ongoing corpus quality check has no terminal result. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P6 | reviews/structured/20261212T225221Z-lake-sediment-source-resolved-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A two-node, one-edge private candidate records one direct laboratory response. Identity and metadata remain unchanged. The enrichment finding stays open until actual integration and acceptance; original-file and visual-access limitations remain explicit. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P7 | reviews/structured/20261212T231314Z-tropical-e-kaolinite-leachate-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A narrowly scoped column experiment supports a descriptive change in the relative pyrolysis profile of peat-derived DOM after kaolinite addition to calcined E-horizon material. The private three-node, two-edge proposal passes native projection and narrow validation, but remains unapplied. It neither establishes microbial activity nor resolves the earlier joint C/E biological-response evidence gap. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P8 | reviews/structured/20261212T232922Z-sandy-sediment-flow-response-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A flow manipulation in reactors containing North Sea sandy sediment supports a bounded increase in bulk oxygen consumption. The private three-node, two-edge overlay passes native projection and focused validation. It remains unapplied, preserves the experimental unit and depleted-point exclusions, and does not identify the limiting solute or responsible organism. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P9 | reviews/structured/20261212T234606Z-stream-sediment-glucose-assays-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Juday Creek sediment experiments support reduced assay-estimated nitrification and increased oxygen consumption after glucose addition. The private five-node, four-edge graph keeps the two assay protocols and experimental units separate. Native projection changes only causal_graphs for the selected owner; the proposal remains unapplied. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P10 | reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Two existing groundwater endpoints exceed their native type meanings. The private correction represents dissolved uranium concentration as an environmental parameter and the Geobacteraceae clone fraction through an explicit clone-library assay. It preserves the initial field responses, source and limitations. One minor finding remains open until application and acceptance. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P11 | reviews/structured/20261213T002104Z-pasture-o-grazing-nitrogen-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Martinsen et al. 2012 explicitly sampled O horizons in a randomized domestic-sheep grazing experiment. This resolves material applicability for the selected experiment and supports a private four-node, three-edge graph. The existing enrichment finding remains open because no graph has been applied to the maintained record. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P12 | reviews/structured/20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | One experiment in defaunated intertidal silty sediment supports higher final overlying-water ammonium after copepod addition and a lower fitted initial N2O production rate in a post-incubation assay after combined copepod and diatom addition. Two private overlays preserve the experimental preparation and endpoint scope. They pass focused native checks but remain unapplied. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P13 | reviews/structured/20261213T005832Z-endolithic-three-light-responses-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The maintained endolithic-rock graph combines separate study systems and overstates genomic potential as expression and catalysis. Seven proposed graph placements separate four measured light-response experiments across three owners. A proposed GOLD exclusion removes a contextual parent from the halite material. The proposals remain unapplied, and overlap with the existing ENVO endolithic-environment identity remains unresolved. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P14 | reviews/structured/20261213T013529Z-pyrite-sediment-assay-and-citation-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The minted sediment identity and broader sediment parent are supported by the source context. The current definition overgeneralizes microbial guild support and cites an unrelated PMID plus an unresolved DOI. A fully read primary study supports a private five-node, four-edge graph covering two laboratory contrasts. Two exact-row repairs and the overlay are validated privately; neither finding is resolved in maintained inputs. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P15 | reviews/structured/20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The current ENVO identity, definition and broader parent reproduce their native inputs. A primary sediment experiment supports qualitative water-phase nitrobenzene and aniline responses to starch addition. The private four-node, three-edge overlay preserves the experimental scope and does not identify a microbial actor or establish whole-system remediation. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P16 | reviews/structured/20261213T015217Z-solfatara-fumarole-soil-drying-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The current solfatara identity and fumarole parent reproduce the committed ontology slice. Smith and Brock provide a drying intervention in soil sampled from an explicitly identified fumarole within their solfatara sites. The private three-node graph retains that material and assay scope. It preserves existing source and taxon metadata, without claiming sulfur metabolism, a modern algal strain or field carbon flux. Native persistence, maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P17 | reviews/structured/20261213T020251Z-coal-core-citations-parent-and-assay-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The core is a coal material, not a kind of the well from which it was collected. Its active rationale cites an unrelated PMID and unestablished support from a coal-geochemistry methods paper. Two exact-row repairs and one guarded GOLD-parent exclusion preserve the native identity, definition and status. Jones et al. support two measured responses in broken pieces derived from a drill core; the graph explicitly retains that preparation limit. All work remains private pending native persistence and maintained acceptance. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P18 | reviews/structured/20261213T021326Z-coal-well-citations-parent-and-field-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The constructed coal-seam well is distinct from its surrounding environmental system. Its active rationale cites an unrelated PMID and unestablished coal-geochemistry support. The private proposal repairs two rationale rows, excludes the exact context parent and adds one field-intervention graph. One amended well and one control provide only a bounded comparison; measured methane and stained-cell responses do not demonstrate sustainable methane production from coal. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P19 | reviews/structured/20261213T022921Z-dry-valley-permafrost-temperature-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The ENVO dry-valley identity and broader valley parent reproduce the committed ontology slice. Goordial et al. supply a controlled temperature contrast for one sampled depth of University Valley permafrost. The three-node proposal describes laboratory acetate mineralization, preserving the distinction between the valley, sampled material and measured endpoint. Existing source and taxon metadata remain unchanged. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P20 | reviews/structured/20261213T023746Z-steppe-rainfall-soil-respiration-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The steppe identity and broader grassland-area parent reproduce the committed ontology slice. Zhao et al. provide a randomized field rainfall experiment with a laboratory assay of sampled topsoil. The proposed four-node graph encodes two specific rainfall contrasts and preserves the distinction between field treatment and laboratory respiration. Existing ontology synonyms, source units, native status and taxon metadata remain unchanged. Maintained application and full acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P21 | reviews/structured/20261213T024929Z-temperate-grassland-cper-carbon-response-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native biome identity, hierarchy and PREGO metadata reproduce the committed inputs. A three-node proposal records one controlled CO2 treatment contrast and its isotope-estimated older-soil-carbon respiration endpoint. Primary evidence explicitly classifies other CPER soil samples in this biome; using that regional setting for the earlier experiment is a stated ecological inference. The proposal preserves this distinction and the measurement limitations. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P22 | reviews/structured/20261213T025518Z-grassland-biome-cper-carbon-response-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The grassland-biome definition, two broader parents and PREGO metadata reproduce the committed inputs. A separately owned three-node proposal reuses the inspected CPER experiment for one isotope-estimated older-soil-carbon respiration response. The regional setting follows a primary temperate-biome classification and the committed ontology subclass relation. This ecological and hierarchy inference does not equate samples, generalize across all grasslands or establish climax status for manipulated patches. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P23 | reviews/structured/20261213T030239Z-temperate-broadleaf-chloromethane-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native identity, definition, three broader parents and PREGO metadata reproduce the committed inputs. A four-node proposal places the studied Steigerwald Ah soil compartment within the temperate broadleaf forest setting. Nominal 20 mM KCN lowers measured headspace chloromethane loss in the July 2016 incubation. The result is a local controlled contrast with unresolved poison chemistry and replicate wording, not a biome-wide sink estimate or a taxon-specific pathway. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P24 | reviews/structured/20261213T030731Z-forest-biome-chloromethane-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native identity, definition, two broader parents and PREGO metadata reproduce the committed inputs. A four-node proposal places the studied Steigerwald Ah soil compartment within a local temperate beech-forest setting. Nominal 20 mM KCN lowers measured headspace chloromethane loss in the July 2016 incubation. The result is a local controlled contrast with unresolved poison chemistry and replicate wording, not a biome-wide sink estimate or a taxon-specific pathway. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P25 | reviews/structured/20261213T031151Z-coniferous-biome-pine-humus-salt-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native coniferous-biome identity, definition, two parents and PREGO metadata reproduce the committed inputs. A five-node proposal places sampled Oe/Oa humus within the studied boreal Scots-pine forest. Relative to potassium-sulfate controls, ammonium-sulfate treatment raises extractable ammonium and lowers potential manganese-peroxidase activity after two days. The complete salt contrast, separate measured endpoints and one-site applicability are preserved. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P26 | reviews/structured/20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native tropical broadleaf biome identity, climax definition, three parents and PREGO metadata reproduce the committed inputs. A four-node proposal places the studied Xishuangbanna mineral soil in a regional biome setting and records higher estimated cumulative priming under one initial glucose pulse than monthly or weekly delivery of the same total glucose carbon. The graph preserves the complete delivery regimen, isotope-model endpoint and regional applicability limits. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P27 | reviews/structured/20261213T033914Z-tropical-moist-litter-contrast-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native tropical moist forest identity, climax definition, two parents, synonyms and PREGO metadata reproduce the committed inputs. A five-node proposal records higher surface-soil carbon concentration and cumulative soil-surface CO2 release in litter-addition plots than litter-removal plots at an Osa Peninsula primary rainforest. The exact 2x-versus-0x comparison, measured endpoints and local scope are retained. Neither litter treatment differs significantly from ambient controls for cumulative CO2 release. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P28 | reviews/structured/20261213T034737Z-mediterranean-spring-glucosidase-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native Mediterranean forest biome identity, climax definition, three parents and PREGO metadata reproduce the committed inputs. A four-node proposal records lower potential beta-glucosidase activity in May2003 upper soil sampled below rainfall-exclusion strips than in controls at the Prades holm-oak site. The complete rain/runoff exclusion treatment, within-plot sampling positions and laboratory endpoint are retained. Conflicting duration and mass-unit wording is explicitly bounded. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P29 | reviews/structured/20261213T035700Z-temperate-coniferous-lipid-response-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native temperate coniferous forest identity, definition, three parents and PREGO metadata reproduce the committed inputs. A six-node proposal represents three separate lipid responses to the Blodgett whole-soil warming regimen: lower 30-90 cm PLFA concentration, lower 50-90 cm core-lipid brGDGT concentration and a lower profile-level anteiso/iso ratio. The full field contrast, depth-subset selection and proxy measurements remain explicit. Chloroform-fumigation biomass carbon showed no significant treatment effect. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P30 | reviews/structured/20261213T040546Z-mixed-forest-nitrogen-enzyme-ratio-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native mixed-forest identity, climax definition, two parents and PREGO metadata reproduce the committed inputs. A four-node proposal represents the Changbai N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase activity ratio in each of three sampled layers. Broadleaf and coniferous vegetation are explicitly reported. The assay ratio, three-block design, conflicting replication wording and incomplete assay protocol remain explicit. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P31 | reviews/structured/20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native temperate mixed-forest identity, climax definition, three parents and PREGO metadata reproduce the committed inputs. A four-node proposal represents the Changbai N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase activity ratio in each of three sampled layers. Broadleaf/coniferous vegetation and temperate continental monsoon climate are explicitly reported. The assay ratio, three-block design, conflicting replication wording and incomplete assay protocol remain explicit. Maintained application and acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P32 | reviews/structured/20261213T042149Z-cropland-tillage-potential-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native cropland identity, definition, two parents and PREGO metadata reproduce the committed inputs. A four-node proposal represents the Boigneville NT-versus-NN intervention and lower potential nitrite oxidation in 0-5 cm soil at four post-intervention dates. Agricultural land use is explicit; regional biome and succession conditions remain contextual. The laboratory assay, four-plot design and limits of the reported statistical methods remain explicit. Maintained application and acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P33 | reviews/structured/20261213T043521Z-mangrove-maternal-cohort-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native mangrove identity and source metadata reproduce the committed inputs. A four-node proposal represents assigned Rhizophora maternal cohorts and the sampled soil bacterial community fingerprint. The reported omnibus response remains bounded by cohort proxies, selective plot recovery and sequential post-treatment adjustment. Maintained application and acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P34 | reviews/structured/20261213T050935Z-tropical-grassland-temperature-co2-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | The native tropical grassland identity and source metadata reproduce the committed inputs. A four-node proposal represents a bounded laboratory temperature comparison and cumulative released CO2. Assay scope, source discrepancies and limits on field generalization are retained. Maintained application and acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P35 | reviews/structured/20261213T053258Z-river-bed-rainfall-assay-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A bounded experimental example and one source-backed synonym correction are privately projected. The complete native record and source associations are assessed separately from the assay claim. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P36 | reviews/structured/20261213T053311Z-stream-bed-rainfall-assay-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A bounded experimental example and one source-backed synonym correction are privately projected. The complete native record and source associations are assessed separately from the assay claim. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P37 | reviews/structured/20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | Two unrelated citations, a location-as-parent error and an overbroad exact synonym are confirmed. A minimal definition and bounded culture graph are privately projected through native inputs. The source-qualified owner and its one ORGANISM assertion are retained. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P38 | reviews/structured/20261213T060718Z-alkaline-flat-residue-co2-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A scoped soil-incubation graph and the chott synonym correction are privately projected. Three further ENVO scope corrections are confirmed but blocked by overlapping PREGO contributions in the native annotation guard. Maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P39 | reviews/structured/20261213T061453Z-stony-desert-namib-hydration-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A local Namib gravel-plain soil wetting experiment supports a scoped hydrogen-uptake graph. The original ontology also supports changing the imported desert synonym from exact to broad. Both are privately projected, with maintained application and full acceptance pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P40 | reviews/structured/20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A controlled water-addition response is privately projected for sampled ant refuse. Two unrelated references, whole-nest parent claims and an ant-only exact alias require native-input corrections. The minted insect-refuse owner and original source attestation remain intact. Maintained application and full acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P41 | reviews/structured/20261213T064952Z-rocky-desert-substrate-community-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A local installed marble-versus-travertine comparison supports a bounded graph of early adherent community development. The original ontology supports restoring desert to a broad synonym. Both changes are privately projected. The imported taxon association still requires primary habitat provenance, and maintained application and full acceptance remain pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P42 | reviews/structured/20261213T072603Z-plain-namib-hydration-proposal/review.yaml; Immutable prior scientific assessment and source scope | supports | A local Namib gravel-plain soil experiment supports a bounded hydrogen-uptake graph. The three imported ENVO synonyms have related scope in the inspected ontology. Only the singleton interfluve correction is privately projected; two source collisions and two unlabeled taxon associations remain unresolved. Maintained application and full acceptance are pending. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |
| P43 | reviews/structured/20261213T044056Z-thirteen-material-owners-applied-followup/review.yaml; Immutable prior scientific assessment and source scope | supports | Eleven new graphs and two replacements are applied across thirteen owners. Eleven prior proposal findings are newly resolved locally and the earlier vermicompost material-role resolution remains supported. Poultry-litter PREGO provenance and the separately reviewed groundwater endpoint representation remain open. This bounded application does not complete the wider corpus goal. Original source-access, measurement, taxonomic, replication and inference limits remain attributed to that assessment. |

## Limits And Additional Notes

- Same-agent partial follow-up; not independent review or exhaustive mechanism coverage.
- Predecessor source-access, figure, assay, replication and taxonomy limitations remain. Historical application-pending statements are superseded only for this exact committed batch.
- Shared studies across related habitat placements are not independent experiments. Biome, landform, horizon, material and sampled compartment identities remain distinct.
- Measured quantities and assay endpoints do not establish viable-cell abundance, in situ rates or an unmeasured causal mediator.
- Ten unresolved findings remain: anaerobic-sediment provenance, GOLD cryoconite mechanism overreach, peatland synonym collisions, endolithic identity overlap, two stream-bed boundary issues, alkaline-flat synonyms, rocky-desert occurrence provenance, and two plain synonym/association issues.
- The strict evidence gate retains its prior exceptions. No technical pass validates all unquoted notes or native occurrence provenance.
- No source upload occurs in this follow-up. Explicitly local-only sources remain local; failed or pending publication is not described as shared.
- Six changed decision TSV rows contain valid empty terminal columns, alongside three earlier branch cases. Exact row/column checks retain these bytes without weakening whitespace policy.
- The unchanged page renderer omits full node descriptions. Rendered graph summaries and edge evidence pass propagation checks, while complete node-specific context remains in YAML; no full-node-prose HTML propagation is claimed.
- The failed original full QC is retained and superseded for acceptance only by the new complete successful gate on the corrected clean commit. Prior checks remain attributed to their actual stage.
- No external issue closure, merge, branch push, independent visual-layout assessment or wider-goal completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T011145Z-fifty-three-owners-corrected-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Fifty-three habitat owners: applied experimental graphs and bounded curation
  repairs'
started_at: '2026-12-13T14:43:05Z'
finished_at: '2026-12-14T01:11:45Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent applied follow-up using 42 immutable proposals, the
    later groundwater finding head, complete record/component and product inspection,
    and actual committed gates. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Forty-five new causal graphs and twelve graph revisions are applied in a
  53-owner batch. Sixty-one selected findings are resolved locally and ten remain
  open. All 3165 other records remain byte-identical. This scoped application does
  not complete the wider habitat goal.
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: README.md
    sha256: a4b19b9cde29d378da6a1d2a5933af01f01a771e57f2c8a87b1d6e92867deb1a
    role: context
  - path: curation/causal_graphs/alkaline_flat.yaml
    sha256: da2c02d4062a0b7944b569f5e7b91a341e1a2efadba89f3cd90a9d800ba6301d
    role: context
  - path: curation/causal_graphs/alpine_soil.yaml
    sha256: c1df7ace12623410aeb1656d0638aa8c5d96199ed6e2496e59afc42a68e253ad
    role: context
  - path: curation/causal_graphs/anaerobic_sediment.yaml
    sha256: 5c26fda26a67f3ffcef7db227e9ec518807b4e2a24a01bfcf917ce21de182467
    role: context
  - path: curation/causal_graphs/basalt.yaml
    sha256: ed2de21736fad7ad26d2b4abeab11d02dd9a89dc3f0b731cbf95ce9c0c4c0773
    role: context
  - path: curation/causal_graphs/biofilm.yaml
    sha256: 392ccc17713582c983fb8ad744a752cfa4fce7a21ba40a5671b553589c744f91
    role: context
  - path: curation/causal_graphs/bto_root_nodule.yaml
    sha256: 4f7594a4daeff089f6ec0632875660c664ec6b4e99bf9e5d3079fb44c42e795f
    role: context
  - path: curation/causal_graphs/bulk_soil.yaml
    sha256: 222ec043263c13b0891050837b4978265e4a743f2e1661a22327ca0444adcae1
    role: context
  - path: curation/causal_graphs/bulk_soil__6e19ccdc.yaml
    sha256: 723fd600b376da261bed0deb57aa7ed85843a010ec064c69e0d9da89e33bfc3d
    role: context
  - path: curation/causal_graphs/clay.yaml
    sha256: 60eb2e5242fbd9d4d0348889aa916fc9d764dc89a0c74d5820eddda036c7dbaa
    role: context
  - path: curation/causal_graphs/clay__e2edbbfb.yaml
    sha256: c52c46d8e3ab3fbb1307ff17989a4731af48dc9a4a779262dab32c70b6b1c1a7
    role: context
  - path: curation/causal_graphs/coal_core.yaml
    sha256: fe14bb6456809bb2ac5da7e14e8258c8bc37d4c95858e4d7ad51cb81ae43c1e7
    role: context
  - path: curation/causal_graphs/coalbed_methane_well.yaml
    sha256: 1200a9d720f6d2822e03fa750f0c8c8e0cd14e948eaf45c16251f6f23c35a96c
    role: context
  - path: curation/causal_graphs/coniferous_forest_biome.yaml
    sha256: 574650e80e7f074ded69b4dd020ff278e834eaf70a622867e53dd9f998e909aa
    role: context
  - path: curation/causal_graphs/cropland_biome.yaml
    sha256: b9ad3056b1c56877d6a09dffc39c4e2462d05c947d6ce54acc3406ebbaee0b78
    role: context
  - path: curation/causal_graphs/cryoconite.yaml
    sha256: c69839867c709c412cea7bf2c7849d2dee954352ce0b0fc594df18139ac74090
    role: context
  - path: curation/causal_graphs/cryoconite_deposit.yaml
    sha256: 9d8aa2dc2be5acc3451de98b499fbc4003c570d68c4f263095d9b6fdd5da5878
    role: context
  - path: curation/causal_graphs/decayed_wood.yaml
    sha256: 53d47bc3dc18fd0e60d2fe2c76eeb393cd244b45285b3d63d00ea3ae508dd168
    role: context
  - path: curation/causal_graphs/dry_valley.yaml
    sha256: 52d436b2787aae81f98e4c6a90912fe9780dce348a71b6dd66957ddcd74cc15c
    role: context
  - path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    sha256: db113173afeaa1b1f91e682d059f774a2b482aa71ee68c7c06bfb4e1354b8764
    role: context
  - path: curation/causal_graphs/evaporite.yaml
    sha256: 6e0e83c5c75ac2784f4b68f3e1f6c08ccc9eaf3774864ccba9650964ac4ea074
    role: context
  - path: curation/causal_graphs/floor_sediment.yaml
    sha256: c88b8352eb548830e242c1f529372aa8348e6d12b205eba535c242bc01fd2e25
    role: context
  - path: curation/causal_graphs/forest_biome.yaml
    sha256: d5c679c6d66b142e648bd0e518603d84eb65bcd874024b17abd64f053a059bcb
    role: context
  - path: curation/causal_graphs/grassland_biome.yaml
    sha256: e1435ef0ef59e28b2c585e8599d0c6d4f00e42034588e8d0fdf7b24d1875dda4
    role: context
  - path: curation/causal_graphs/groundwater.yaml
    sha256: 0041159291439a80533c22b2916c65aa6bc9e2ab1a536e708435cd4af63cfde9
    role: context
  - path: curation/causal_graphs/halite.yaml
    sha256: 7148eef6c8fcc6c215e74a52550697b5261f49c7db801f09c3a6559842d927c1
    role: context
  - path: curation/causal_graphs/intertidal_sediment.yaml
    sha256: 006999ced0a72bfb9b0a45359738594f8750046efa229702e85cc3b100364f86
    role: context
  - path: curation/causal_graphs/lake_sediment.yaml
    sha256: c97934572f348d4570ea95138327c657bd444799dbd0dc96a5278dda8b4b53f9
    role: context
  - path: curation/causal_graphs/mangrove_biome.yaml
    sha256: 6db533a379b233260120a173f275d5369a6dd5a931bc8b9dd1ae590e738b5a3e
    role: context
  - path: curation/causal_graphs/mediterranean_forest_biome.yaml
    sha256: 70bf6d6eb0d266f6a3b29e99242bfae52e6a6af8206fd49d9b3139e0509914fc
    role: context
  - path: curation/causal_graphs/mine_tailing.yaml
    sha256: d2c848c3940c226b3b3eff3741e2b6e934d07ab2a427b2f14b06bb9ac1565520
    role: context
  - path: curation/causal_graphs/mineral_soil__7f2d2064.yaml
    sha256: 6e3207190d1fb709b3d15c489924b6ef8678b283fb06dbf94dbc09df9150b747
    role: context
  - path: curation/causal_graphs/mixed_forest_biome.yaml
    sha256: c86aab2d23e5a962ff9c3ea5674bacdfdce8269cfa72903c2024a0b92c079bc8
    role: context
  - path: curation/causal_graphs/nest_dump.yaml
    sha256: cc2360c32284b52056cf9ae5cef4e965bd1137fe29792448ccda00140153fa96
    role: context
  - path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    sha256: 9c7e6c3ac617e0ccc566345dc9e58355eac999f40cb2b93fbf1ad6505ed61e2d
    role: context
  - path: curation/causal_graphs/o_horizen_organic_layer.yaml
    sha256: 7bd6ec85bfb6475f59441c8c11ff269fa03337c8fe497688d14bb4c2ce1011f5
    role: context
  - path: curation/causal_graphs/paramo_soil.yaml
    sha256: fd5ab26a865d1da9db332fc337a0906ce5d9ff1141860a551bfbd6cb5140b86f
    role: context
  - path: curation/causal_graphs/peatland.yaml
    sha256: 6fe8af6b2b806875a1457013d7d37523c126c51d37e70be9823f01d22712e444
    role: context
  - path: curation/causal_graphs/plain.yaml
    sha256: 4c31a5235d5616b100d56a2d180a773596b5212dd596de0134fb6bad871874e3
    role: context
  - path: curation/causal_graphs/poultry_litter.yaml
    sha256: e3c9b82f929864254c2b3f7b10b2a702c6cff87827d9a1452b4f1961c9bb1b49
    role: context
  - path: curation/causal_graphs/pyrite_containing.yaml
    sha256: 81511423077c03f651a53a86c39073e94b29788e0731f98563e2b587cfb34f8d
    role: context
  - path: curation/causal_graphs/regolith.yaml
    sha256: 44ee9e8f1ccf473e786028a6576f4d9817c3b221fedaac2d1e228ab4bfe44850
    role: context
  - path: curation/causal_graphs/river_bed.yaml
    sha256: cb3cd3d5ca100b8d1b134ac2b68c1f42ea9ea3870cb4bbc41249fe81b4c859f9
    role: context
  - path: curation/causal_graphs/rock.yaml
    sha256: f09a85a8d12b65d6a8a248dcbebf586a05b482b3ec8f4611e42f987a6fd3f930
    role: context
  - path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    sha256: 097d78f7498521b5deb755872a14591eb296a5b3a8f9392fda901d7d7c8dd6b2
    role: context
  - path: curation/causal_graphs/rocky_desert.yaml
    sha256: 7d3640d02ad6481df3976123676a98eee7c1f59e74d6b46bc56eafcfbb24aa7e
    role: context
  - path: curation/causal_graphs/root_nodule.yaml
    sha256: a910b2e51fdec4f1d4b5db863be0a449d72df69663284f12c1389b778d73ef14
    role: context
  - path: curation/causal_graphs/sandy_sediment.yaml
    sha256: d8b070e1d1bdb734402b1ff5ee8c6b5adcfc16b857b4ae7f9b72247472dce1d9
    role: context
  - path: curation/causal_graphs/saprolite.yaml
    sha256: 05546c1f0ba029881c23f31ff078e8188aa5d6df2a9bae0f38371f302e9ec3dd
    role: context
  - path: curation/causal_graphs/saprolite_bedrock_interface.yaml
    sha256: 1e860c5a231f516fa0b5740119a579e56575886da1b1550c26567d16950e81e7
    role: context
  - path: curation/causal_graphs/silty_sediment.yaml
    sha256: ce39a57127fc1a54c6153817d068bdfaed4574487173cc18ecae6f4e05655398
    role: context
  - path: curation/causal_graphs/soil__1b8be4ed.yaml
    sha256: 16ba274fafcf3c63e60db9704643b17da1d2dca47f3532497a76055e328dabe5
    role: context
  - path: curation/causal_graphs/soil_bedrock_interface.yaml
    sha256: 0861263474d0ae4e70f487c6fcf557320ccfd502c3c6c497ac243ab8a8b22772
    role: context
  - path: curation/causal_graphs/solfatara.yaml
    sha256: 13d2b479124fae39e47118999c46855eba13aab7783ca70af81f7b8aa7d195c3
    role: context
  - path: curation/causal_graphs/steppe.yaml
    sha256: 82bbbc58a80779d24fc6f6909a1c3d39b2903ee09757088716f24a8355fb2ae6
    role: context
  - path: curation/causal_graphs/stony_desert.yaml
    sha256: 57d311846e585c37a5764ea43ff8e1730a275643eb878388d6578fd4a604d6a2
    role: context
  - path: curation/causal_graphs/stream_bed.yaml
    sha256: 1c25a2f0bcacfb80c35b7a8e4dd0d8efa005183379c6ce2d275d179380efa8b8
    role: context
  - path: curation/causal_graphs/stream_sediment.yaml
    sha256: f520996bb5e31418e25d7a49117ca42397ec033b3199681b8cf3bf0cff6be240
    role: context
  - path: curation/causal_graphs/surface_biofilm.yaml
    sha256: 98d535b0a23aa0a98881016d621ab95fd57fe2c90c67e3c05cd78f21962badeb
    role: context
  - path: curation/causal_graphs/temperate_broadleaf_forest_biome.yaml
    sha256: 31e8d35acfa619dd3ca3b6348303514427b0ddb59f4dc26bdb7dbae9f41c6bc7
    role: context
  - path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    sha256: 9e2b8e0a5ad222ee50c0eeb0e74632a7b07d5adbe0473bebb7f3083c159bcd77
    role: context
  - path: curation/causal_graphs/temperate_grassland_biome.yaml
    sha256: e2f83061a2ff8b05774e40285cd428ab139d07e5a211e4ccb9345d9c57c3df73
    role: context
  - path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    sha256: 84f3976b2c79fa52933ad9fd5d83823c2ec4f1d24fe20a6c68496e449f93e887
    role: context
  - path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    sha256: 554952cb9ac4d386dfc52615960855b2cd40c72df6623014f20c32bebc80bb5c
    role: context
  - path: curation/causal_graphs/tropical_grassland_biome.yaml
    sha256: 692cd835751088433f7b32999f5a5f8884c9cf7dfa6967940a115320d4551c5b
    role: context
  - path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    sha256: 2396b95c176c182675f510f17a901520c56cb57da52682551726e089ba3383f6
    role: context
  - path: curation/causal_graphs/tropical_soil.yaml
    sha256: d862e8f61f2ffa30a707f0ea3fccc23e661fc2dd29e73dd6a700004b2dafbc6d
    role: context
  - path: curation/causal_graphs/vermicompost.yaml
    sha256: 5e1bad29ad20334cdd9d7a9d16629d54ae0d9777842e73a0c6e5f68f94e85762
    role: context
  - path: curation/causal_graphs/volcanic_rock.yaml
    sha256: 42ad3ae93b6e9254fd72c14d3ad51c90326670c1fe55ada3ea41d595de5b5331
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: 70978e9655f69fcc95cf922d6ef5b86b8e7c27c0a0e9bd8e5ce8e27c2aaabbdb
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: curation/term_requests/envo_robot_template.tsv
    sha256: ebb5a7d5ad7bba62954b8c9ea6bb0f80d9037ea446294c9a5ee6e4f61bf9c74d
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
  - path: data/habitats/aquatic/biofilm__cc6fe05a.yaml
    sha256: 79267bbdfe7511475a0bc65a4293e15ba10019c24cf637ff267041a7d4640ff2
    role: context
  - path: data/habitats/aquatic/groundwater__585f08d9.yaml
    sha256: a635924e6bc6abf484cf00bcc3c030f267f142d3b4d269bacfdd4a610da5cbf7
    role: target
  - path: data/habitats/engineered/poultry_litter.yaml
    sha256: aa9001df74ef6c305a4d38559aecd3e2bd1b96fabe39a54d4f10d80064d8c2aa
    role: context
  - path: data/habitats/engineered/surface_biofilm.yaml
    sha256: fc90a6c7afcca9d6d220330ef564c6f07f9f6280b3e6019ce71c49f451a73eef
    role: context
  - path: data/habitats/engineered/vermicompost.yaml
    sha256: 5b31a0c7bb7fbae28dfe6fab9a1117af5c2dc46fa549d9698ba853d9eb73f30d
    role: context
  - path: data/habitats/host_associated/nest_dump.yaml
    sha256: ee24eb535a295d1d35515a4e4a10ec8ebeabcf15b120edb6b6d7829cb5d0b556
    role: target
  - path: data/habitats/host_associated/root_nodule.yaml
    sha256: 73732cd3e0effc8b4bbd7ecdddf2e85089ccfaa131b5081c4cf27d08ca5b5900
    role: context
  - path: data/habitats/other/clay.yaml
    sha256: 351b14a66ece8733a774574f973aa1a039e1401a5c73ee6909b79144d6465732
    role: context
  - path: data/habitats/other/endolithic_environment.yaml
    sha256: 88fda1fe7e548e30ce936e3c6bb750740bd6cda0b233c58dbadb248562c52f7a
    role: context
  - path: data/habitats/terrestrial/alkaline_flat.yaml
    sha256: 72d3fe72fe89ca28c031cc7be40e574efad6bb2eaf8b050059cf45a3205ce5f8
    role: target
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: facf951ba57b1f6c1fcff5e7529eabf7529ca40702c020196d94918dc2cdeaf2
    role: target
  - path: data/habitats/terrestrial/anaerobic_sediment.yaml
    sha256: b8257f5c197cd5fc4f2b1faced3f695fb650e51b153fb8da45f1cb9913901a39
    role: target
  - path: data/habitats/terrestrial/basalt.yaml
    sha256: af15af040aded03be0723b686cfd23e22e30bcf7e50538243d99562652c6022a
    role: context
  - path: data/habitats/terrestrial/bulk_soil.yaml
    sha256: f54cd1f402ffd56889cf06b2c5088ab6942818a39e54d711fa3b5d07090aae62
    role: target
  - path: data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml
    sha256: 457b1c74895ffad275e3baa07d4756328a3b211d16b79dbf139d586bcfe27e3b
    role: target
  - path: data/habitats/terrestrial/cave__4b02055a.yaml
    sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
    role: context
  - path: data/habitats/terrestrial/clay__e2edbbfb.yaml
    sha256: 9fc42697c97379d229db75e61f42337405dd6c4e9598592cfe5ba5cf5b11f26b
    role: context
  - path: data/habitats/terrestrial/coal_core.yaml
    sha256: 267b3e6d4c5217ea6fdac685d2fa13743ddca9c6d9895c51d54d87c381036f47
    role: target
  - path: data/habitats/terrestrial/coalbed_methane_well.yaml
    sha256: f06a18a53f643d71d579143a2a1923b1b70d809a388e97e2304909d65136ea28
    role: target
  - path: data/habitats/terrestrial/coniferous_forest_biome.yaml
    sha256: 9ab00acdfd296bba080a32dee2df7d0b93a2f7099159825699daf7cf6f8506e4
    role: target
  - path: data/habitats/terrestrial/cropland_biome.yaml
    sha256: 26204b4d05f5a448a40e50f87b39f58e88aea9851b15b1f68465ad938f16dc20
    role: target
  - path: data/habitats/terrestrial/cryoconite.yaml
    sha256: 716dc7eeb784e9242e21b1b84ada5e9b08bbc991ba62d81682b688a93080c57d
    role: target
  - path: data/habitats/terrestrial/cryoconite_deposit.yaml
    sha256: 584dac4419d5c67df5b023071b2ea06bba6d8fac215afe8a3888ce2263298621
    role: target
  - path: data/habitats/terrestrial/decayed_wood.yaml
    sha256: 42a6d767d3bc34b99fef200ef763d4d55af0b098381ad32767a6446e9a8c302a
    role: context
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: context
  - path: data/habitats/terrestrial/dry_valley.yaml
    sha256: 0596b00f150348ef3c8e1bc66afef5aaa98bf377089efc140c93a304595077c3
    role: target
  - path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
    sha256: a7897468a9c5ce1ba01100bb879be03a8b9363981f3115c747d181c9a169da94
    role: target
  - path: data/habitats/terrestrial/evaporite.yaml
    sha256: b6ebb776693a9cf0ff77b93b269384d8afeba88cd7fbb3580ebf566f393fa40a
    role: target
  - path: data/habitats/terrestrial/floor_sediment.yaml
    sha256: 4f3bbdfb58d90e1ed23232023597eb72f98d20de32ef9fc4cc5acf9d625d13c5
    role: target
  - path: data/habitats/terrestrial/forest_biome.yaml
    sha256: fd35933ba242f06612732c37ab4265ead2c9b3495da5420fe3b1041ef2957135
    role: target
  - path: data/habitats/terrestrial/grassland_biome.yaml
    sha256: fce8e573e71874d490fd620b18eacbdfdbf4161d1b89b2436b512d372312acf8
    role: target
  - path: data/habitats/terrestrial/halite.yaml
    sha256: 0ae6e89500e12a710806a0b865d060bffdf817dbfaee82fe543beb431cd4e217
    role: target
  - path: data/habitats/terrestrial/intertidal_sediment.yaml
    sha256: 6a20532b5b89a3b4d85ca3b2e819d0d0663d731bfe82316a7c1c17fbcf6fcd59
    role: target
  - path: data/habitats/terrestrial/lake_sediment.yaml
    sha256: 4bcb42a8668b0535fbb540be4882c210d0c8ae78820b6a570cb7f196f8b87b9d
    role: target
  - path: data/habitats/terrestrial/mangrove_biome.yaml
    sha256: d4a7f4b2e230be3f31794b835b24498f3696e7178cef89be600174f5d677b836
    role: target
  - path: data/habitats/terrestrial/mediterranean_forest_biome.yaml
    sha256: 3aebeabc8f1010493b9bf69c76a308e167e371ead6f3237cc14f90d68d0bbd37
    role: target
  - path: data/habitats/terrestrial/mine_tailing.yaml
    sha256: afd6ffa73888b5057f2f675e622f5c7d7ec25b8eaa15cde126751472703f7eef
    role: context
  - path: data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    sha256: 21a107e9ceacdd03355b37a09c94e9322bdeb0b05f9b51c570bfecdf0bef7cc0
    role: target
  - path: data/habitats/terrestrial/mixed_forest_biome.yaml
    sha256: b311d7f694aeaf0178b2eb4d680297d810886f110834c700e8535c05e7edbd32
    role: target
  - path: data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
    sha256: 4e5b26e142876a6578855e575d0d4274cb18f23cc781b71712066ba05962f14d
    role: target
  - path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
    sha256: 66ffa89e3ca22e536a140d9df2e9dfd8b56349103146899435baa18a50349096
    role: target
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: cdb8a3fdd2f80b13901e7b3ff74e122671e60a48dec0adf7d09377a3d75e239b
    role: target
  - path: data/habitats/terrestrial/peatland.yaml
    sha256: cfbd763d2dd378b42789e65d60f73df64b12a6886219a6788329f6b395d6b4b7
    role: target
  - path: data/habitats/terrestrial/plain.yaml
    sha256: cf1517b32de1764ea15640c95d86061418b5af7954b5cc2d45c725d655830554
    role: target
  - path: data/habitats/terrestrial/pyrite_containing.yaml
    sha256: 23e9ae57de22f3253790d2251f57b9c7cc5f2aec983fd23c24fa71d972ed5da3
    role: target
  - path: data/habitats/terrestrial/regolith.yaml
    sha256: f4c4e7588103900d9200ce348c94c1c869734db0f3d42cb5eea634fb394467e4
    role: target
  - path: data/habitats/terrestrial/river_bed.yaml
    sha256: e7f3a67c612874ec93021330ce13bd7f6651243dacbdd559297c307040d845ba
    role: target
  - path: data/habitats/terrestrial/rock.yaml
    sha256: a99da67010734ec9a925e980e811fb013803793eb60512081cc3dded4a03a24c
    role: context
  - path: data/habitats/terrestrial/rock_dwelling_endoliths.yaml
    sha256: 1de1463bc038374a4d9d68b819c373c1566377f9fbafa595292e3291b00e7dec
    role: target
  - path: data/habitats/terrestrial/rocky_desert.yaml
    sha256: 3dc7d44174b1c6e7155214e1a916e101a3bc10b8e723b9ad9e0be840fe2e6d10
    role: target
  - path: data/habitats/terrestrial/sandy_sediment.yaml
    sha256: 96d61c438c92c8c751e4a24005a82c012496efe1155b07a6174e7e683271e44e
    role: target
  - path: data/habitats/terrestrial/saprolite.yaml
    sha256: 876cf786778142ac6312a28877e6d2317c31493f3f6eefe9e4205531571273fb
    role: context
  - path: data/habitats/terrestrial/silty_sediment.yaml
    sha256: c3ad70e8c797656eb34de2203135c3896e8fc49b1c99beaab743a497317ef401
    role: target
  - path: data/habitats/terrestrial/soil__1b8be4ed.yaml
    sha256: e73285bba5ae7ea4d3f1f2aab7fcfc6a1385286a62e263b5c00d676fcbcef40c
    role: target
  - path: data/habitats/terrestrial/soil_bedrock_interface.yaml
    sha256: 1fa445f882061df806bff4ddf1f97c910f16fa7f17ecbf7e4bbe921dab181a67
    role: target
  - path: data/habitats/terrestrial/solfatara.yaml
    sha256: e602afdfbcd4a90db1da1546eb25268f733d95e3e99e13e2bf7f060c625e60f9
    role: target
  - path: data/habitats/terrestrial/steppe.yaml
    sha256: 4005ddea19a21889463b58010444a113956ed2d4bd0eb8be0937e344bba819eb
    role: target
  - path: data/habitats/terrestrial/stony_desert.yaml
    sha256: 1291cc64381d9e9f2ed60838ab38fb67aac11597edfdd8e48215502a602646c5
    role: target
  - path: data/habitats/terrestrial/stream_bed.yaml
    sha256: da29b6612df763713ad08646d140e28e5f1424bfc5e822014962f7d0ca2ec928
    role: target
  - path: data/habitats/terrestrial/stream_sediment.yaml
    sha256: fb8a6e78702b805653b7b1945d8096a7334f15012b61322b9e05c038e8fd095b
    role: target
  - path: data/habitats/terrestrial/submerged_bed.yaml
    sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
    role: context
  - path: data/habitats/terrestrial/temperate_broadleaf_forest_biome.yaml
    sha256: 9fa9465def062b9aed4e1036af3d6be45e47030f232ef90150957d90666a867b
    role: target
  - path: data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
    sha256: ff1dfd3f8e43e2d06fdfd8c01da4317e78bf02d2ad0bef7ad8683e7fa1e45fdd
    role: target
  - path: data/habitats/terrestrial/temperate_grassland_biome.yaml
    sha256: 5ba280cb01545f5b26b6541a04db804079c103921d59a4b67bbcc56124cc0288
    role: target
  - path: data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
    sha256: a6d17bc1acd396b532bbf21afced4493888e3f9c49dbc45fe3b5ed763606f64b
    role: target
  - path: data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
    sha256: 959b51cd015723681effb237cf97c9027d5154edb39a828faa44767c4b627f4f
    role: target
  - path: data/habitats/terrestrial/tropical_grassland_biome.yaml
    sha256: c69255961657634ac927cd3caaf47a34444562deb986e2c2855abdec6edbf788
    role: target
  - path: data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
    sha256: ba88aeb3f36671369f440f5fd1d164ed5cc1d63d704d664b80b4555714a58f98
    role: target
  - path: data/habitats/terrestrial/tropical_soil.yaml
    sha256: 5aaa962cee0fc0ced29e0310bed3fbfeb3aee7368e0caad75f4c73f9e9b5a917
    role: target
  - path: data/habitats/terrestrial/volcanic_rock.yaml
    sha256: 0a6d50f7ebb85c043398489e7381c0aa30b896069c017581c26b0592c89be774
    role: context
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/index.html
    sha256: a3e2ffbf4dd9272b8aeba0d6918c6228349a87c76ace409b0dc118ae3bea8174
    role: context
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/manifest.json
    sha256: 3411be9fb1db10bcf7a00eb078eeb6ddf27d5f4e9eab490a3d15ac441381bb98
    role: context
  - path: data/text_map/33bd4772f887fd02a88e06906b9b6f21d7bd5173c49a3f214578f81dffbe046b/points.json
    sha256: 122121265e798baa15f888e4a433f60f262d439781f8955d034ae89b6becb005
    role: context
  - path: data/text_map/61745592def1f8583a7013da9fb2a2517ac5924a86195c23eda1aab54e0f3c1a/index.html
    sha256: 4de5d31d6357bbbf52ed3fb7f4df70bde62273ebe05ec9bfc4292371d0ea3692
    role: context
  - path: data/text_map/61745592def1f8583a7013da9fb2a2517ac5924a86195c23eda1aab54e0f3c1a/manifest.json
    sha256: d8c4ebfd3787a182385f3f8d25dbb0d7f64187444c596a4df8b90b483c0c8064
    role: context
  - path: data/text_map/61745592def1f8583a7013da9fb2a2517ac5924a86195c23eda1aab54e0f3c1a/points.json
    sha256: e874b9379cbb6ad29dd50a819d67e938d418a107732f6e58452fd73c072cbfdc
    role: context
  - path: data/text_map/c8800376c0162e29dd2482697f80fa6653833d60c8a4e1699171ebf1d6b863d8/index.html
    sha256: a67cf7f83fceb95a9db1bc8e362d61b361247f922aef19a2731b99c29f8fdb45
    role: context
  - path: data/text_map/c8800376c0162e29dd2482697f80fa6653833d60c8a4e1699171ebf1d6b863d8/manifest.json
    sha256: c2d47f04d47138142a26e01db0aae2b48997bc34eb07367275a1c9cc5cdbeabf
    role: context
  - path: data/text_map/c8800376c0162e29dd2482697f80fa6653833d60c8a4e1699171ebf1d6b863d8/points.json
    sha256: 187ec6b50de383e0eb5510316190d4ddce764434f64b992d41402988ac0546ea
    role: context
  - path: data/text_map/current.json
    sha256: afe0dfc1ba487f90cea9550f6f33d1a89b7512da2169321bd9cc5a9753753d78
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
  - path: history/mappings/alkaline_flat/2026-12-13T142838Z-codex-gpt-6-ad090c.yaml
    sha256: 2792f014816eca585789b5c38692e9de84d4be72ba6f68bceebe1c43ab679eb4
    role: context
  - path: history/mappings/coal_core/2026-12-13T142803Z-codex-gpt-6-7462b1.yaml
    sha256: 7884172ecfc7aabede894d30c852d6d90cb861d3f5e1eca148ab050efe5ba57c
    role: context
  - path: history/mappings/coal_core/2026-12-13T142804Z-codex-gpt-6-305b68.yaml
    sha256: 0cabe02d40c6e2db08bdcadd74d7fb8625925d37ec9b883a03e358f8b7e8a080
    role: context
  - path: history/mappings/coal_core/2026-12-13T142805Z-codex-gpt-6-52f5e8.yaml
    sha256: d9096b932f81b3726f52e1f966555d5e5de79af8ca26084be93c983d9d20956f
    role: context
  - path: history/mappings/coalbed_methane_well/2026-12-13T142808Z-codex-gpt-6-fd91b0.yaml
    sha256: 48a5c470a0d6b2888355724a7e69d9e7d14f1bd0337c8d44a20ba6d4145a32a3
    role: context
  - path: history/mappings/coalbed_methane_well/2026-12-13T142809Z-codex-gpt-6-45de97.yaml
    sha256: 5a68bc55d861f3dd8ae1f7285730e8e781b6a55bdf720bc241b1a168bb199a75
    role: context
  - path: history/mappings/coalbed_methane_well/2026-12-13T142810Z-codex-gpt-6-08fccc.yaml
    sha256: a4d93d46b4f1c8caefc7d5facbaa895a4cb6fc9e9cc8395b2f39a83191eb5fc7
    role: context
  - path: history/mappings/cryoconite/2026-12-13T142558Z-codex-gpt-6-7ded16.yaml
    sha256: 859bc946daa99952a02d768d767a9ece38f717e6e6a95de9590d67ebe969fdc1
    role: context
  - path: history/mappings/cryoconite/2026-12-13T142559Z-codex-gpt-6-3925b0.yaml
    sha256: bc1f2f36e1e7bc101a5669ca7bff6754eefc71d9afd6f1dcfb00dd41d804fec0
    role: context
  - path: history/mappings/decayed_wood/2026-12-12T190057Z-codex-gpt-6-1ce914.yaml
    sha256: fd0f3a6da116dea981e44955c698f1892c0b6938731828f719e9037ea64acdd8
    role: context
  - path: history/mappings/decayed_wood/2026-12-12T190059Z-codex-gpt-6-e5d80c.yaml
    sha256: 0939d59b41c4ac59c81fc5da4e03835334a4c943609dfb73875c081783e585b5
    role: context
  - path: history/mappings/floor_sediment/2026-12-13T142834Z-codex-gpt-6-dc3602.yaml
    sha256: 34b99603fc679a32e3353c5b2f0b55bc83ef1812bd423b18fb27403a4c111ff5
    role: context
  - path: history/mappings/floor_sediment/2026-12-13T142835Z-codex-gpt-6-6908b4.yaml
    sha256: ce5a18beedeedb2071fe9afad88db386971cbf99763d6854c136b52e0a3a6cbd
    role: context
  - path: history/mappings/floor_sediment/2026-12-13T142836Z-codex-gpt-6-bd5c12.yaml
    sha256: e1416400fece642f5dfc5a6d39bf1ae0f239b8c17f64629e8662715d96981ecb
    role: context
  - path: history/mappings/mine_tailing/2026-12-12T190055Z-codex-gpt-6-32d558.yaml
    sha256: 04daad5e9ba82c8a9e390dbe91883dbff913ba15c397d76e81e30fc9d0ef642c
    role: context
  - path: history/mappings/nest_dump/2026-12-13T142842Z-codex-gpt-6-303d62.yaml
    sha256: 6fffba873c8073aa9a4944731342ebe41c5921592c7123e4dd60d0366e6a2d11
    role: context
  - path: history/mappings/nest_dump/2026-12-13T142843Z-codex-gpt-6-010420.yaml
    sha256: 18e352a4de1b9a9fb5b23c3757a4ffed49d00b049bcdf627253b26841d447670
    role: context
  - path: history/mappings/nest_dump/2026-12-13T142844Z-codex-gpt-6-822dba.yaml
    sha256: 3c2b0dbd65598d453dce824084692b1bba862387ce1754b17ae63bc0578e0339
    role: context
  - path: history/mappings/peatland/2026-12-13T142601Z-codex-gpt-6-8bdd96.yaml
    sha256: b1be2588832ba6d9fdd391c84589ceab74f7cdbbaf5e9a3dda3f7a34a77b9551
    role: context
  - path: history/mappings/plain/2026-12-13T142847Z-codex-gpt-6-14b0b7.yaml
    sha256: e5ccfc232e5704e0b1fb1c0ce58369c6758be6c345893c57a4f1b62359196e31
    role: context
  - path: history/mappings/pyrite_containing/2026-12-13T142757Z-codex-gpt-6-04eab3.yaml
    sha256: 141d5bc3c8875162713d1e8acf5b532241f5b18fad9b8d651dff817fb07f26d5
    role: context
  - path: history/mappings/pyrite_containing/2026-12-13T142758Z-codex-gpt-6-2c9119.yaml
    sha256: 5516a2200468fda92bf02f680f2c28cae123bc7003cc582842b7d4b0f2d64aae
    role: context
  - path: history/mappings/river_bed/2026-12-13T142830Z-codex-gpt-6-3132b4.yaml
    sha256: 29c0ef65234496247937f3f007ba2d44ac1ebdcd3b18283a285c0bcdab4972e2
    role: context
  - path: history/mappings/rock/2026-12-12T190054Z-codex-gpt-6-3ae33a.yaml
    sha256: 1aa588d43732f99ff4f6fa26aa10182d1f7d2db43fff6c1413065f0ec5f95a85
    role: context
  - path: history/mappings/rocky_desert/2026-12-13T142846Z-codex-gpt-6-b38ef2.yaml
    sha256: d2e7b942f977f7a0a6d1f2f447d78a12f48de8134e127a04b8757c1cc30068c0
    role: context
  - path: history/mappings/stony_desert/2026-12-13T142840Z-codex-gpt-6-6632b9.yaml
    sha256: 75e7fdddb64380aff51a70c22d80bd5772276065f26adcb710bb60e9d9c40832
    role: context
  - path: history/mappings/stream_bed/2026-12-13T142832Z-codex-gpt-6-a7b93c.yaml
    sha256: 4f1050c5579c41fc90cb42c5c59f34dcb666a33665a3862fb696f37586611dbb
    role: context
  - path: history/mappings/vermicompost/2026-12-12T190056Z-codex-gpt-6-984d17.yaml
    sha256: 39e1d72bdb4db5559f565ade269abab0601b1af0215097a72fb1cafa11a60295
    role: context
  - path: history/mappings/vermicompost/2026-12-12T190058Z-codex-gpt-6-0f2420.yaml
    sha256: eab284b1a153f9557f00e534c2fcdb2ec4330a95684a3390cff12d06dc274d99
    role: context
  - path: history/other/alkaline_flat/2026-12-13T142837Z-codex-gpt-6-f5526a.yaml
    sha256: fc5de68c1dd0efb8f381e60df5695d7e0a089bd0a49a1cb7f1b78a18f0d6b42d
    role: context
  - path: history/other/alpine_soil/2026-12-13T142547Z-codex-gpt-6-bf61a3.yaml
    sha256: cbeb6d152a22c0015cb8db51af3daa9c6b637446b5f4089d12a40ea00733ea94
    role: context
  - path: history/other/anaerobic_sediment/2026-12-13T142556Z-codex-gpt-6-ac22c3.yaml
    sha256: 52ecc582e799cb3aaed09cea64350bed59b590c960ab12ebf6545fda2deb9907
    role: context
  - path: history/other/basalt/2026-12-12T190041Z-codex-gpt-6-120a55.yaml
    sha256: cef3e11a4ed547fdaa8e750c4c84eac000f1241cf7432c6b35e46f4603828a59
    role: context
  - path: history/other/bulk_soil/2026-12-13T142550Z-codex-gpt-6-c08fac.yaml
    sha256: ae50d631d25e93debbf142ac07912718a1eb995bec19eada2a615bea4df3bfd6
    role: context
  - path: history/other/bulk_soil__6e19ccdc/2026-12-13T142551Z-codex-gpt-6-8b596e.yaml
    sha256: e1003d0347f24c3570873ce1245e5f11f9b17be750db98cebc331094392811d1
    role: context
  - path: history/other/clay/2026-12-12T190042Z-codex-gpt-6-5dce5f.yaml
    sha256: 52022ec9c6d1e6425ad3a0439d194b7789aba92266e5efe07e7bd495e3487d64
    role: context
  - path: history/other/clay__e2edbbfb/2026-12-12T190044Z-codex-gpt-6-959e16.yaml
    sha256: 6b1dd0a98ebb5bfdf6a93d090d51872a80dd3e2caf2fc4dd709f73332aa9824e
    role: context
  - path: history/other/coal_core/2026-12-13T142807Z-codex-gpt-6-193084.yaml
    sha256: 930bf79c4b6c6d6cb644810c7645e58781bcad3871031fb22cb274e74db01be2
    role: context
  - path: history/other/coalbed_methane_well/2026-12-13T142811Z-codex-gpt-6-4dad55.yaml
    sha256: 322ed62cd9859bdd7bdcce552f7c3307f8b00cb73a73ef39d6d64621eca7cda7
    role: context
  - path: history/other/coniferous_forest_biome/2026-12-13T142819Z-codex-gpt-6-9e1acd.yaml
    sha256: 5ff8e556cb0b5d56215fc58946f22ec5140a6bcf5ca372259d47e221f087a5df
    role: context
  - path: history/other/cropland_biome/2026-12-13T142826Z-codex-gpt-6-83346b.yaml
    sha256: 009f837220e4854dd0601404b476a5164ee94e6be2919c6a760b99f76c02246e
    role: context
  - path: history/other/cryoconite_deposit/2026-12-13T142548Z-codex-gpt-6-12648c.yaml
    sha256: aa7060e0a236a77c4a1fbe0c2355aaa7215f3ccd5933cf92a034a88144125f11
    role: context
  - path: history/other/decayed_wood/2026-12-12T190051Z-codex-gpt-6-d4c808.yaml
    sha256: e892a9aea02987178bd3fc53ac156827bc0bfbbed486f6191edebddcf97fc375
    role: context
  - path: history/other/dry_valley/2026-12-13T142812Z-codex-gpt-6-c16002.yaml
    sha256: b39d429c1f8209bb8eb329857d8e10ee66001fc923fe5db3c818f2bb629cd891
    role: context
  - path: history/other/e_horizon_subsurface__32c31b7b/2026-12-13T142603Z-codex-gpt-6-be1ac5.yaml
    sha256: 61e98aeaa1042abe8e976b8075426eb4fca04723bdf1fe62a03de13c9331da6e
    role: context
  - path: history/other/evaporite/2026-12-13T142612Z-codex-gpt-6-2633e2.yaml
    sha256: c75256843770795f679ee1f515ad233b47fa75fbf1b3d397240976194eb0d9e6
    role: context
  - path: history/other/floor_sediment/2026-12-13T142833Z-codex-gpt-6-33437f.yaml
    sha256: 7fc7b39b89c7bd48647830b328ac435496df392239fdb9c6e4a5af7e0a9d1e80
    role: context
  - path: history/other/forest_biome/2026-12-13T142818Z-codex-gpt-6-8aae10.yaml
    sha256: ff394e8ed64c1c734e110d04befa9c4d6712adb5ac851d9feaa758ae8b8a8774
    role: context
  - path: history/other/grassland_biome/2026-12-13T142816Z-codex-gpt-6-d5d8b1.yaml
    sha256: 44da61021083699e4cc542437bc252eb9dabe30dc0313f48031f8d4e12dd9b6e
    role: context
  - path: history/other/groundwater-evidence-ledger/2026-12-12T191022Z-codex-gpt-6-44f592.yaml
    sha256: 9bd1464f20747ca31a7babf5e389c44af70b81ebb3e26f00f94962b9ce9c5a16
    role: context
  - path: history/other/groundwater/2026-10-20T035000Z-antigravity-c9e457.yaml
    sha256: cd04b3628e5d46765da3d270fca1ae979aa7a8c920354f1ba380101ccd717ae4
    role: context
  - path: history/other/groundwater/2026-12-12T190047Z-codex-gpt-6-1ca3d2.yaml
    sha256: cf3a28514ab01016df569555a6e0eed488602e9e81d88699b2965fbccba58d2a
    role: context
  - path: history/other/groundwater/2026-12-13T142607Z-codex-gpt-6-4160f0.yaml
    sha256: c286c5e1beb0b9e4137722c2cc8cd2ea80e6712fab1eb859d32d7dffeb17d9e7
    role: context
  - path: history/other/halite/2026-12-13T142611Z-codex-gpt-6-3b906b.yaml
    sha256: c9ea1fdf5c266eddd3123dcfe877d73323358021ab3566b2426b420c92fa4b11
    role: context
  - path: history/other/halite/2026-12-13T142756Z-codex-gpt-6-ec22d6.yaml
    sha256: 7bf9b14217d00255ae576e0f73c26d78f9f47a78ac20cfa333dd03c1d0682ca6
    role: context
  - path: history/other/intertidal_sediment/2026-12-13T142610Z-codex-gpt-6-00136d.yaml
    sha256: 91e69e5db0491767d3db2241c3ca917d9a5a1644614e4eb63f33619bffd337dd
    role: context
  - path: history/other/lake_sediment/2026-12-13T142602Z-codex-gpt-6-aa286c.yaml
    sha256: 786e28020454867abaa6e37a370d34ada9b92b2b99adc20e4695e3f185cc723e
    role: context
  - path: history/other/mangrove_biome/2026-12-13T142827Z-codex-gpt-6-66628a.yaml
    sha256: a59ee39b86f8fe9a4aa584b4ac98a548e134b584836c1d890f2ab7ce2410db4b
    role: context
  - path: history/other/mediterranean_forest_biome/2026-12-13T142822Z-codex-gpt-6-53c920.yaml
    sha256: 49f7eed19065763411d443b251a43ef171f6aa3c4bfe860ddbe712fc5a2bb5df
    role: context
  - path: history/other/mine_tailing/2026-12-12T190046Z-codex-gpt-6-ca9581.yaml
    sha256: 40a43bdaf4cb56a1ca761496b6a7a1671fb8ecfcc681fe1b8cbb2d3d77d7f9f2
    role: context
  - path: history/other/mine_tailing/2026-12-12T191021Z-codex-gpt-6-d54533.yaml
    sha256: d123c7ddf3754e051a64d6a8babbd8be79269dbab906239dd25df74ab5a2b8f8
    role: context
  - path: history/other/mineral_soil__7f2d2064/2026-12-13T142552Z-codex-gpt-6-7051cc.yaml
    sha256: 4caa47df3483501071239aeb980e977a7c76f212264ce44fddbbd29ed5effb33
    role: context
  - path: history/other/mixed_forest_biome/2026-12-13T142824Z-codex-gpt-6-9f4ef9.yaml
    sha256: 3111c645690c49bfd0382d8f31bf447ee01ce19e5eebd5282e9c02e1d2c5db14
    role: context
  - path: history/other/nest_dump/2026-12-13T142841Z-codex-gpt-6-7d129f.yaml
    sha256: c2a9189ac78598d8b473b41d0d1f04317cd5854b548eb1948b9ce0c273fa7c79
    role: context
  - path: history/other/nest_dump/2026-12-13T193910Z-codex-gpt-6-ebfc36.yaml
    sha256: ebfb35b6e3c7cd61c148ebf5e57eecb0c8e938046bfdc5a72ee8acfd8ef2d866
    role: context
  - path: history/other/nest_dump/2026-12-13T193911Z-codex-gpt-6-4b293e.yaml
    sha256: d2636a26b1aeaf771ee407880886f15c6edc649a2f8a04f31ec20ea7338b7a70
    role: context
  - path: history/other/nitrobenzene_enriched_sediment/2026-12-13T142800Z-codex-gpt-6-ebf0c5.yaml
    sha256: 744ac47e44cb4ecf53e125edf3f5ea8c3363ad39b77b14cca1b34e2746a6de0b
    role: context
  - path: history/other/nitrobenzene_enriched_sediment/2026-12-13T143850Z-codex-gpt-6-bf8738.yaml
    sha256: ac7657ca57042c2959c95a1693c34cce5b22ef0f1fc8bebe9e70741d7a5b05d8
    role: context
  - path: history/other/o_horizen_organic_layer/2026-12-13T142608Z-codex-gpt-6-fccedd.yaml
    sha256: cd8c34dca1d93680000f277428349bea3bec9bffe81d38944e712828bb2df810
    role: context
  - path: history/other/paramo_soil/2026-12-13T142553Z-codex-gpt-6-2c386b.yaml
    sha256: 45c2b78807f46dbf93d117beeb38a2c5d0ba3316ef25caf27a3ff8d676f8b817
    role: context
  - path: history/other/peatland/2026-12-13T142600Z-codex-gpt-6-2e3c9f.yaml
    sha256: 05f934ef6a572ccb54637ea1f3a440aa2095760c51901a0cd5eea2e5bf9dfd77
    role: context
  - path: history/other/plain/2026-12-13T142847Z-codex-gpt-6-252537.yaml
    sha256: 107101bf0fbd64f34decb71f31a936cd11605d18f636fb790a8a0e38ca79190b
    role: context
  - path: history/other/poultry_litter/2026-12-12T190052Z-codex-gpt-6-417474.yaml
    sha256: c020f6238cf6e0c22c857797e4180df7e43bdba41d251b1b9d7a8c4d06f437f7
    role: context
  - path: history/other/pyrite_containing/2026-12-13T142759Z-codex-gpt-6-0f68a1.yaml
    sha256: 1df1fb20ab50f7d2ce5cc503451483518dd16bede39c53c82cb7746b39efbb53
    role: context
  - path: history/other/pyrite_containing/2026-12-13T194021Z-codex-gpt-6-1b1208.yaml
    sha256: b8bf58a6846dfbde6c5990c2a63629c74c9e488c51a90fb8544e10e0140d5c23
    role: context
  - path: history/other/regolith/2026-12-13T142557Z-codex-gpt-6-c4a384.yaml
    sha256: 23cf9ab46ea2931c8675ee729b70b117951ecbffb17db9d2791b778557d5eb27
    role: context
  - path: history/other/river_bed/2026-12-13T142829Z-codex-gpt-6-8946c2.yaml
    sha256: f74f2f3c8b3f4addc981cdbb1ff31f3e2d546a85d873637ffe42247f65a608fc
    role: context
  - path: history/other/rock/2026-12-12T190040Z-codex-gpt-6-067e23.yaml
    sha256: 6f5be33f86073426cf0ecc7eaf6714d86c36d3624dcecdfd935425014bed7969
    role: context
  - path: history/other/rock_dwelling_endoliths/2026-12-13T142755Z-codex-gpt-6-aba92c.yaml
    sha256: 4e40c1d5f27f306f091bccdc246851cae89adb2911762c7654d35a6270a1f0a8
    role: context
  - path: history/other/rocky_desert/2026-12-13T142845Z-codex-gpt-6-989bcc.yaml
    sha256: bf1357784f2fba5778153361188bf4904f8ae42bf02c0b936db25eff3ee270ef
    role: context
  - path: history/other/root_nodule/2026-12-12T190049Z-codex-gpt-6-77498b.yaml
    sha256: 5b2dd9868acd1bf647449754e1eb5a6cedbb779df16b82ad4c5e01b16802f155
    role: context
  - path: history/other/sandy_sediment/2026-12-13T142604Z-codex-gpt-6-8d281a.yaml
    sha256: 9aeab0957a3724c4c047a375f5512c97c3c9343b628745e796e4758e47a66764
    role: context
  - path: history/other/saprolite/2026-12-12T190039Z-codex-gpt-6-68a8ab.yaml
    sha256: 08fe07b7449ca0ee2473ae2b807e4cceeaf6a7fd7f130ff43a3bf0e3df1003e6
    role: context
  - path: history/other/silty_sediment/2026-12-13T142609Z-codex-gpt-6-bfc0b5.yaml
    sha256: 906d6a7475cd9d5c4885d7d4f5f340401ca2b86155727d459b76922688e4ca8c
    role: context
  - path: history/other/soil__1b8be4ed/2026-12-13T142554Z-codex-gpt-6-9c624c.yaml
    sha256: 9f7a7fe28c648da1a7e1f491a3cc31089c33da1d6c1846e63bd4fef1202c29e5
    role: context
  - path: history/other/soil_bedrock_interface/2026-12-13T142549Z-codex-gpt-6-02e58a.yaml
    sha256: 31f8487790de8fb76059280311036aec5a64a4e984d09adb027f4479d0e8f611
    role: context
  - path: history/other/solfatara/2026-12-13T142801Z-codex-gpt-6-b09f03.yaml
    sha256: e45b9d40194fc34c31a8a70bcdeab526002b08252941f5e0a98bba93cab8f3ff
    role: context
  - path: history/other/steppe/2026-12-13T142814Z-codex-gpt-6-d715a2.yaml
    sha256: 0f4681a19d06d3203b68682f48b9bb3e87fd254571b4cfa4252cab89769d7869
    role: context
  - path: history/other/stony_desert/2026-12-13T142839Z-codex-gpt-6-a4e01e.yaml
    sha256: 567f9acb52222f244ff392325a225b7e3e611c9b4d0c15b7c4f49689f361782e
    role: context
  - path: history/other/stream_bed/2026-12-13T142831Z-codex-gpt-6-ac8579.yaml
    sha256: 7d0cba3c5e3324ccefa1d301431c3e2be353bf2b0be48fefe2a1e67e817dc530
    role: context
  - path: history/other/stream_sediment/2026-12-13T142606Z-codex-gpt-6-29e5f0.yaml
    sha256: 7b930de1aa6d211ee9bc656feba85c34b3c13ae1b1a5eb42d401b9f0b64148ae
    role: context
  - path: history/other/surface_biofilm/2026-12-12T190048Z-codex-gpt-6-4511b0.yaml
    sha256: 618e8850e687b71b9efaaff1301da09dc5b8c83c626c5246220353d5d095c73d
    role: context
  - path: history/other/temperate_broadleaf_forest_biome/2026-12-13T142817Z-codex-gpt-6-8812d2.yaml
    sha256: cadfe36bedc2a7e0252ba673f06a058ded38bd31ee9c30010cad1c4f8551efbe
    role: context
  - path: history/other/temperate_coniferous_forest_biome/2026-12-13T142823Z-codex-gpt-6-4dbd31.yaml
    sha256: 8219c0b6da9474b6f4059dd49300a036cead025e7ff450ebde7c09fa3dc2d918
    role: context
  - path: history/other/temperate_grassland_biome/2026-12-13T142815Z-codex-gpt-6-5300d7.yaml
    sha256: 3dd1226767c0ecd246fca6d1fa903c88f190af0b7b5ab202200f05682cea5f0a
    role: context
  - path: history/other/temperate_mixed_forest_biome/2026-12-13T142825Z-codex-gpt-6-c27c61.yaml
    sha256: fb62605a3f44a13e5067b60f7456147c3a722d524b6d2a019802ffa44b5347d1
    role: context
  - path: history/other/tropical_broadleaf_forest_biome/2026-12-13T142820Z-codex-gpt-6-881cc1.yaml
    sha256: 75144cdbb11aaa4c484fc01dabc95c5a5c9ae62ac48df7023294b77fa6e779b4
    role: context
  - path: history/other/tropical_grassland_biome/2026-12-13T142828Z-codex-gpt-6-38adf6.yaml
    sha256: fef6af4f66c5e2fd2fd88499d77f33a320c9ae3433df6de0d26c4a94210706f4
    role: context
  - path: history/other/tropical_moist_broadleaf_forest_biome/2026-12-13T142821Z-codex-gpt-6-8c978f.yaml
    sha256: f1403ab22a1af916761e12e6f60220812769044a4527550a145953937a6b6a74
    role: context
  - path: history/other/tropical_soil/2026-12-13T142555Z-codex-gpt-6-0fbcfa.yaml
    sha256: 4fe7f6bc25e3234eca8ca7648a1bcc8797a59d8f2b775b90264ac1d641d059ba
    role: context
  - path: history/other/vermicompost/2026-12-12T190050Z-codex-gpt-6-d6e0ea.yaml
    sha256: c16b3b8235e3b3e0af7603299238593da1328574b89c5b77513f2f21b755d74e
    role: context
  - path: history/other/volcanic_rock/2026-12-12T190045Z-codex-gpt-6-51028d.yaml
    sha256: ab334fd12910717b7681e08f7f657408d9ff48d5563212b58fa1df9dfc7e26bc
    role: context
  - path: pages/browse.html
    sha256: ea79acae474bfcd920069c55e54ea47e87afd1d515fb920e151733eeba6de397
    role: context
  - path: pages/category/air.html
    sha256: 4b22343fa8d67d9945617e5c03845aa66951587cc18d7d205eaea37d3442d91d
    role: context
  - path: pages/category/aquatic-2.html
    sha256: 40784130e1d3b6f3ba036558da85f36056a17a4bae0972f864a327841f871d2d
    role: context
  - path: pages/category/aquatic.html
    sha256: 9a73d07e5697c08467eaba60d3e5b4d8405d5e84946a8450788507f455372411
    role: context
  - path: pages/category/clinical.html
    sha256: cc0c4a33613827634d45d9c06a4b2605c380c49b65032ead57159dec00bc2aa5
    role: context
  - path: pages/category/engineered-2.html
    sha256: f81184f252fc05f4d5721b9979b141d8ab78bfda1e7071a46e18e50b548f4e5e
    role: context
  - path: pages/category/engineered.html
    sha256: ee73f9142e8b2f35ee100a9377067c39d6b0f7fe201b05372d3679ec6826f520
    role: context
  - path: pages/category/food.html
    sha256: 7edb26abe2732e85adee58d89c445f179e57951fcf66c8677dd3b71dae6af641
    role: context
  - path: pages/category/host-associated-2.html
    sha256: 3b3641303c5dcb224f47c6b346d4cfe01f07b839823e939cab14fc8811af3397
    role: context
  - path: pages/category/host-associated-3.html
    sha256: ea1f0f43277bde013b2877dd84ab0b4fb22cbd11937077a6d00921f5bc2b8eeb
    role: context
  - path: pages/category/host-associated-4.html
    sha256: ed9b3094305ca3b648f42c36b643ebd023214df1d675d90791784e69efe3375c
    role: context
  - path: pages/category/host-associated-5.html
    sha256: 33d36a4c7c717e9e854398bea0d5518031ecc52b41860ef51aead029ab81ba5b
    role: context
  - path: pages/category/host-associated-6.html
    sha256: 5df2be6d085acf032864349dc9543e3879190d656375fd53560301edb6a3dfc9
    role: context
  - path: pages/category/host-associated.html
    sha256: cc730e823f6edae8af18ee8c608884b02cee7b61183d0db0d5912bb3ecfb3ec7
    role: context
  - path: pages/category/host-associated.json
    sha256: a3f48bde883a73614ef3534e5aea00597d99cb1225af7611d87d03128afdedfb
    role: context
  - path: pages/category/other.html
    sha256: d9751782bea4e1a8785c1fc4536a8d12da03a69e26e13d82becab5ae1749f8fb
    role: context
  - path: pages/category/terrestrial-2.html
    sha256: 568bdc4c95643dd826f1a95059ec9864f633c59b2ff78d0b0d21b5963ff3ba7b
    role: context
  - path: pages/category/terrestrial.html
    sha256: 4d21edca28e9f7259bc5cb6cf1d3bdd3d6e3e2f34113f173aad114ae9fc99bb3
    role: context
  - path: pages/category/terrestrial.json
    sha256: 73b36f2d80bef9e60ff22c29ff49544446c8269041a3d62d1e1957d41481bef8
    role: context
  - path: pages/habitats/alkaline-flat-envo-00000196.html
    sha256: 882def4547f94e422e56a87cc5e03920106b6497f5b9169040b0384b63402ba9
    role: context
  - path: pages/habitats/alpine-soil-envo-00005741.html
    sha256: 34199dc4a02e27942d6e20a232910378f4f67f117577206b49bf0d18fded7be7
    role: context
  - path: pages/habitats/anaerobic-sediment-envo-00002045.html
    sha256: de53f2f758e3c014238e2de987558f44ee20d9e577682505c626b20446ff4a64
    role: context
  - path: pages/habitats/basalt-envo-01000236.html
    sha256: d3961e331cba0f3879287c6ba5234a200bcde91c6c1a33f16c294e9ce6b91059
    role: context
  - path: pages/habitats/boreal-forest-bulk-soil-habitatmech-gold-a964ef903a.html
    sha256: a1d5758ff7cd1475eca7ebca5a13c65f95e85c57dcd8924f29fca1a83398b530
    role: context
  - path: pages/habitats/boreal-forest-mineral-soil-habitatmech-gold-cf61f100c6.html
    sha256: 20bc9dd8f54f837e621c82f848b5f870126e534ed6b94c5c7d48e2ea45e4a6b3
    role: context
  - path: pages/habitats/bulk-soil-envo-00005802.html
    sha256: 1123ce177f046c7109e25418e2a7645a72752ecf10db2a762573eaa7a795b590
    role: context
  - path: pages/habitats/cave-floor-sediment-habitatmech-gold-5e356e8cab.html
    sha256: e655bc9df933ccb16fc7f7256eb5e9c1d33f74bcfeb1f6bd6fe56d2ea80fe644
    role: context
  - path: pages/habitats/clay-envo-00002982.html
    sha256: cda61add4254a6f8c53f0438caaa015615ca6791e539475789fb713a760c1888
    role: context
  - path: pages/habitats/coalbed-methane-well-habitatmech-gold-42259a4d7e.html
    sha256: 886bded36fdf5500d8e6bd931e10b6bfbf44fd6b026e7af86b165edaa15ce3d8
    role: context
  - path: pages/habitats/coniferous-forest-biome-envo-01000196.html
    sha256: 316f5717051abf8bc321aadee64c8e70535472febbc24fd402896ee8a24ec9b1
    role: context
  - path: pages/habitats/cropland-biome-envo-01000245.html
    sha256: 7e15bb8195f2769a4e47045f5441b53a302132af6b0ab75bf4f7f2a0d5ad9e54
    role: context
  - path: pages/habitats/cryoconite-deposit-envo-03000038.html
    sha256: a15381b4d90baccd04c201e269c5389b7957181bb0bb65fa023a71caa3b5fb63
    role: context
  - path: pages/habitats/decayed-wood-litter-habitatmech-gold-2d60be6d95.html
    sha256: 4dd8cdc63e0815c99d9a79f8dfba9b06cb111700168871a50cd62b4cac881605
    role: context
  - path: pages/habitats/deep-subsurface-clay-rich-material-habitatmech-gold-74550d0576.html
    sha256: ec3b1bceb6d06dee132965974aa36fb08fbc93926b92a8d1825a7a62386b88bc
    role: context
  - path: pages/habitats/dry-valley-envo-00000128.html
    sha256: 68f08c78de25aef9f542f617e0107925c3ccd6f2cef3c8d7c0ed709d942ef4c4
    role: context
  - path: pages/habitats/endolithic-evaporite-rock-environment-habitatmech-gold-bef31e166b.html
    sha256: 3bf438e5e6560343f5d8b38bc0c87f08b6309f8ea26e9f7ab16d15942d81e631
    role: context
  - path: pages/habitats/endolithic-rock-environment-habitatmech-gold-9de4a94da3.html
    sha256: f65fe3870dcad94bfd1348f9dc64b67920a84bb02f874ef2a9ffd88cb9e740a6
    role: context
  - path: pages/habitats/forest-biome-envo-01000174.html
    sha256: 73bddce0c7fc86855e4b9d443d475a2e19f68d1f9eb38320b22c432236600ad1
    role: context
  - path: pages/habitats/glacier-cryoconite-environment-habitatmech-gold-2e404ba6a0.html
    sha256: a4a464a01c2751c85a5b1ae1d756e027e444049961068a697a98962e9428fa09
    role: context
  - path: pages/habitats/grassland-biome-envo-01000177.html
    sha256: 34c1bc1fb3d7e046255ac5fb6e9df545134d089050113318cb769ccc06d6448a
    role: context
  - path: pages/habitats/groundwater-envo-01001004.html
    sha256: bca73e6eaa69564f38edb27dd1db9907931a8956442531ee0ab9493bfc7951fc
    role: context
  - path: pages/habitats/halite-envo-03600066.html
    sha256: 271511fbb33680b3f0ecd539dfd359692d5ba4ef3593ddb5d546f43f7607d548
    role: context
  - path: pages/habitats/insect-nest-refuse-dump-habitatmech-gold-08b797ed27.html
    sha256: 12b94bc1b5e8e1e0202dd9c2bb62fbc33ac6f54482a922b007f760ee5b0380cd
    role: context
  - path: pages/habitats/intertidal-sediment-envo-00002179.html
    sha256: 4fd052477c96743327ad1641e3f8b70a74d492803ec3d4833effcafe01dfd536
    role: context
  - path: pages/habitats/lake-sediment-envo-00000546.html
    sha256: 6eb8db1e5e3e92455ab45cab2a822080187341640c166bb57058ad5f04b413b6
    role: context
  - path: pages/habitats/mangrove-biome-envo-01000181.html
    sha256: 58402fa3dd9a8682664ff8bf8c8bd07d86b074775bc6b1763a6c3f1f77d6b112
    role: context
  - path: pages/habitats/mediterranean-forest-biome-envo-01000199.html
    sha256: 0c77860130fc282c623192daf98b377516bf068e39dabb61e61837fb974ca1a9
    role: context
  - path: pages/habitats/mine-tailing-envo-00000003.html
    sha256: fc9a32cdb502128349132b0f79f03e9906f3a12eda400812d9fc8c2ab8345326
    role: context
  - path: pages/habitats/mixed-forest-biome-envo-01000198.html
    sha256: 5c2173aabe9a4b122f15ff8eaea09a3ea4aa2109e90c3373bbeda0df5530ba7f
    role: context
  - path: pages/habitats/nitrobenzene-enriched-sediment-envo-00002182.html
    sha256: 1a487fd062c0b96909c43045bd45a91d740165ef5c4c31feafcb1936564e8e67
    role: context
  - path: pages/habitats/paramo-soil-habitatmech-gold-f792fe3780.html
    sha256: 1af2970926e9b4fff57811f5ab4ac85f08d788051be232951cc9c7328ecdbc99
    role: context
  - path: pages/habitats/pasture-soil-o-horizon-habitatmech-gold-b220a9866e.html
    sha256: 76df22502a52f26c2194254280e090e2ff5183fed92b1a525c2b9350bfe89691
    role: context
  - path: pages/habitats/peatland-envo-00000044.html
    sha256: b4397d77df2cb6f795cdd46e069c04d7f90c709ce9609ad181e4b616d06f6778
    role: context
  - path: pages/habitats/plain-envo-00000086.html
    sha256: 443d5cdbf6299422eb58ef81791bbbe17a5ec542687990e2155bb83ee36beaf2
    role: context
  - path: pages/habitats/poultry-litter-envo-00002192.html
    sha256: 9f6456273355c4f87c30a803804ad41691c754b01fd805e8c4b6fdbcabda4fca
    role: context
  - path: pages/habitats/pyrite-bearing-terrestrial-sediment-habitatmech-gold-01c8f74327.html
    sha256: 5fe9c8ecb4eab85ce850520b0ac27a80cb5daa7bafeaeb680561e651272d050b
    role: context
  - path: pages/habitats/regolith-envo-01000747.html
    sha256: faf6c539f8f9f5f96f5eaae6ba6c0166113a07076934aae9320450138854ae11
    role: context
  - path: pages/habitats/river-bed-envo-00000384.html
    sha256: 63fd2a1055b6347950c843f862c1d79c06e912dab3b1f4b86ad7b37771679a53
    role: context
  - path: pages/habitats/rock-envo-00001995.html
    sha256: 28189eac00d665eebf8da5b44e8893ceb7588f974a2d1647b7c846694d8dc702
    role: context
  - path: pages/habitats/rocky-desert-envo-00000173.html
    sha256: 480d5e2bcd406f5f991ff82ffa61d4edb0655e369440eb70b6711ba8698cc28c
    role: context
  - path: pages/habitats/root-nodule-bto-0001190.html
    sha256: e63d15b74b79e3b03c5c525b243419141b2b54e1436e792833768f152fe03b83
    role: context
  - path: pages/habitats/salt-mine-soil-habitatmech-gold-a73e965336.html
    sha256: 4a3f2fbcd5e852eb9e59309969068c62f68dc3e6cacfc350f5063ddfc896b1bf
    role: context
  - path: pages/habitats/sandy-sediment-envo-01000118.html
    sha256: 64dfa3bc0ead060cbc14b7eb4a21cd4ed458c5c4753645d151c272c828e2ec01
    role: context
  - path: pages/habitats/saprolite-envo-03600016.html
    sha256: 9324853dd21216a797a129cc4ac8fe3dfd7bd3f4963db46b8866035ff04b1d8b
    role: context
  - path: pages/habitats/silty-sediment-envo-01000119.html
    sha256: 8d5b7bdba6a3925c418b00da4a9cf5a2d13bf8d665e9c35c13bcdc8fab37afda
    role: context
  - path: pages/habitats/soil-bedrock-interface-habitatmech-gold-1d9982b7bf.html
    sha256: ab348e28527b1243876bae59d9e4313a23d496339b2873e5d77f6c1a19d8d833
    role: context
  - path: pages/habitats/soil-microcosm-surface-biofilm-habitatmech-gold-ef9152b355.html
    sha256: 0d695da66f0caacb954f4ce9cab3c3666fcedeecca3daa4c6ee200686f49de6f
    role: context
  - path: pages/habitats/solfatara-envo-00000217.html
    sha256: f57fcc60a1d9f52e62394b6310679265c503c1cb21e5a2520f7d3d96606e8610
    role: context
  - path: pages/habitats/steppe-envo-00000262.html
    sha256: d1ce40d0b6e6d41ec428b409aa47b1dcda12344048c51c239e25c7449b0920ea
    role: context
  - path: pages/habitats/stony-desert-envo-00000183.html
    sha256: 6d36faff71a5cf9a3d7b426306df31776a55aa62f320e87a9d70928a79d740ec
    role: context
  - path: pages/habitats/stream-bed-envo-00000383.html
    sha256: f2cc3a1aee163b451f0136d0e38b17ff947c7f15dfd129bbacdf96e0391de6ad
    role: context
  - path: pages/habitats/stream-sediment-envo-00002127.html
    sha256: fb46088e2fe6e66cc9ec25de666fc0cb7418e2a0f14f42c8a38085f5f7ef9e7d
    role: context
  - path: pages/habitats/subsurface-coal-core-habitatmech-gold-e3e32db016.html
    sha256: 721205348d0f8d875e4f1587122a96ad2823e9dcfa023cebf84e9edd77b34047
    role: context
  - path: pages/habitats/temperate-broadleaf-forest-biome-envo-01000202.html
    sha256: b2802b73720ece04c4465b1b5ac8228c0ffcd473fdddf67a17f72ce657aba11e
    role: context
  - path: pages/habitats/temperate-coniferous-forest-biome-envo-01000211.html
    sha256: c516dd11a4127fd36fc3415606e2d09349f832783c2c7e0591542d18812c67f0
    role: context
  - path: pages/habitats/temperate-grassland-biome-envo-01000193.html
    sha256: fa4c1c7950bcd7c109228bf4a3a1c50e04c27925bde65c0f3989251fb8c98858
    role: context
  - path: pages/habitats/temperate-mixed-forest-biome-envo-01000212.html
    sha256: c2f33dd9158aaf86aa213e2a639ce6cfdc5819959cced428fb7ee4d9c452584b
    role: context
  - path: pages/habitats/tropical-broadleaf-forest-biome-envo-01000200.html
    sha256: a62de4d8e19451116c7a903d431d70bf9c56a21f5ad8d09d12f7dad5f4f42b05
    role: context
  - path: pages/habitats/tropical-forest-soil-e-horizon-habitatmech-gold-cd2c75c5f4.html
    sha256: 707c84f3b0143a07f4d75a7f3d6fb169ab4241d79b77215625fc5c91a2c7b5bf
    role: context
  - path: pages/habitats/tropical-grassland-biome-envo-01000192.html
    sha256: 6252f21325b63873c792c89600ab07be0520ef263d369bae7934ef9a3d283030
    role: context
  - path: pages/habitats/tropical-moist-broadleaf-forest-biome-envo-01000228.html
    sha256: f96e0b3ebf90af008051974de6cecb5bea2dc579ecc45a916a7caf5a2d45596d
    role: context
  - path: pages/habitats/tropical-soil-envo-00005778.html
    sha256: dffc96ef2cc762a103f269a8a554058b31a7c1b6fcc6cbe80de17fa31bf037fd
    role: context
  - path: pages/habitats/vermicompost-habitatmech-gold-36c18a2eff.html
    sha256: 0c7b94472dee89f2db62ad30f29fc82205e58421746be0e32d6a685639a60c0e
    role: context
  - path: pages/habitats/volcanic-rock-envo-00002015.html
    sha256: 80b6988a59e697c778d82e5a9fbb9e893e4d05b71575b44a206d9423ec6a68d5
    role: context
  - path: pages/index.html
    sha256: 23cec47bcb70664aacba2c420f7333fd7d479879bcfe9dd0a5d8e9daaa0d1d90
    role: context
  - path: pages/term-requests.html
    sha256: ddbbf1ff9a2ff24bd18b5cce0c2490073428788f878a79ed6e10c409793e0057
    role: context
  - path: pages/text-map-source/index.html
    sha256: a67cf7f83fceb95a9db1bc8e362d61b361247f922aef19a2731b99c29f8fdb45
    role: context
  - path: pages/text-map-source/manifest.json
    sha256: c2d47f04d47138142a26e01db0aae2b48997bc34eb07367275a1c9cc5cdbeabf
    role: context
  - path: pages/text-map-source/points.json
    sha256: 187ec6b50de383e0eb5510316190d4ddce764434f64b992d41402988ac0546ea
    role: context
  - path: pages/text-map/index.html
    sha256: 752e00ea18f2a79f47f5c8588e3b89ac07c710e8cd29577ee69ad38802532869
    role: context
  - path: reviews/structured/20261010T011542Z-poultry_litter/review.yaml
    sha256: 864ae6f157aea09e007a7f26a4d5430c6324925740c2839cb765317935e01262
    role: context
  - path: reviews/structured/20261011T183009Z-surface_biofilm/review.yaml
    sha256: 8ee3dd8a1937daae150cde2eeecb5d9b2ab67e2e8640d58fb7becd1b9c25a2c1
    role: context
  - path: reviews/structured/20261011T190037Z-surface_biofilm-followup/review.yaml
    sha256: 7bd78115c0ebfe4bac70a0bc6a1b5472f04e83717671f49d0c906f73ae36be61
    role: context
  - path: reviews/structured/20261011T195915Z-vermicompost/review.yaml
    sha256: bdc4e8e65ffe49988ba9658fcaad7068ff556757e1420f7d1f8d3a18b4f5b2a7
    role: context
  - path: reviews/structured/20261011T225542Z-biofilm__cc6fe05a/review.yaml
    sha256: 5ef298834f4417e7b9ee5d3997156f7d0419ad6ffdbf4649564539f7febb31cc
    role: context
  - path: reviews/structured/20261011T233033Z-biofilm__cc6fe05a-followup/review.yaml
    sha256: 90c507faa5e8ce69e111ddde395842e8d98a0b0d9e44976f83e82084ba2e3d0d
    role: context
  - path: reviews/structured/20261012T015251Z-groundwater__585f08d9/review.yaml
    sha256: 42cdd7e75a2c44d11f1d66cb8da3b1597049f0b2f9b1b670a2243877b4c7b391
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
  - path: reviews/structured/20261212T085036Z-mine-tailing-repair-and-mesocosm-candidate/review.yaml
    sha256: 845b675b8b3154134ca10168c5cf5d4055747e710b79fcce9dbeb64cca96b211
    role: context
  - path: reviews/structured/20261212T094502Z-groundwater-citation-and-field-response-review/review.yaml
    sha256: 407ef0d535e944064b022cac3a3942972715b5b030824072e99bd62baaf315a6
    role: context
  - path: reviews/structured/20261212T100934Z-saprolite-incubation-proposal-review/review.yaml
    sha256: 08bf136998ecb51356a6d7e234cbe56758686bf59e79480c6757b6429e10951a
    role: context
  - path: reviews/structured/20261212T102001Z-rock-weathering-proposal-review/review.yaml
    sha256: 46606917a91d3f7bb0136c3eb53da775434f22f07203d99d175338b891dbcb0d
    role: context
  - path: reviews/structured/20261212T103232Z-basalt-biorock-proposal-review/review.yaml
    sha256: 18008bccf641b21567f5b998cafebefd08c1c51275804dd231b3faded5b61964
    role: context
  - path: reviews/structured/20261212T104403Z-clay-smectite-respiration-proposal/review.yaml
    sha256: 09bdfe3c277f9a9e6c6b6283370e783dfd53e0194052afc5a6c6c2467d739f86
    role: context
  - path: reviews/structured/20261212T105328Z-deep-clay-slurry-sulfur-proposal/review.yaml
    sha256: ef1f5d6bffe8815006f8aab7263dd4719c79d2a13678f03a753a754d1b6dd753
    role: context
  - path: reviews/structured/20261212T130430Z-thirty-soil-owners-applied-scientific-followup/review.yaml
    sha256: b22de9ac2769e34aec46558ebe4539562a9f271a685e91e38d1b82993ebde28c
    role: context
  - path: reviews/structured/20261212T141845Z-volcanic-rock-biorock-example/review.yaml
    sha256: fe2df11b698d01e51f4f89a075222fdeea3efdd1758d06d0039d35129a3a3d9a
    role: context
  - path: reviews/structured/20261212T145649Z-surface-biofilm-n-retention-proposal/review.yaml
    sha256: 7f80eec0bb4d45964e6a86e4e62ee6f1c76361264a995b96d95b4aefe22dff1f
    role: context
  - path: reviews/structured/20261212T150650Z-bto-root-nodule-leghemoglobin-proposal/review.yaml
    sha256: 796155a625e750569d1d74b01709ec326d9cc94416d45db20b0d689f691a569f
    role: context
  - path: reviews/structured/20261212T152157Z-vermicompost-citations-and-activity-proposal/review.yaml
    sha256: 2b273b313e9fc644a34c1490db4a1990f5e70f8997be27bc05c0425c5b25a478
    role: context
  - path: reviews/structured/20261212T153338Z-decayed-wood-citations-synonym-and-assembly-proposal/review.yaml
    sha256: ba9b0d9a5b847824d5a0d436b13643fc1629d68713410657b4e020fe4248a6bc
    role: context
  - path: reviews/structured/20261212T154129Z-poultry-litter-alum-abundance-proposal/review.yaml
    sha256: 056a79d77a66968e0214e9d4bdc5d120cb54052d35e4381ce2ad2ad7de67da23
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: reviews/structured/20261212T213104Z-anaerobic-sediment-iron-assay-proposal/review.yaml
    sha256: 60a3552640e86f98a5d1429811306fe4ca46ca08e6cec0eaa551fd9320479a83
    role: context
  - path: reviews/structured/20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal/review.yaml
    sha256: 8ff1db87d38828202369b7aeaa2223285f5b093e876453196a0ee8260d550376
    role: context
  - path: reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
    sha256: 3aa3c5514474a46a6ca78329f8061007eb476d7c9f11b391f143abb74395ed65
    role: context
  - path: reviews/structured/20261212T223926Z-regolith-two-experimental-contexts-proposal/review.yaml
    sha256: 7d865c1cf449c0e22e4d566c495252ac1f7926f978f78ff0bc7200c04a812894
    role: context
  - path: reviews/structured/20261212T225221Z-lake-sediment-source-resolved-proposal/review.yaml
    sha256: 42d413619fc55b6a6cba43802ab472b14073816704f216c09371eb5e68b18aa3
    role: context
  - path: reviews/structured/20261212T230221Z-peatland-locators-and-synonym-proposal/review.yaml
    sha256: ed97f2993da293946bf66b3faf5f933b475f5d11f970d8b2c7854204bc8074b6
    role: context
  - path: reviews/structured/20261212T231314Z-tropical-e-kaolinite-leachate-proposal/review.yaml
    sha256: 7d2b0722048e71b5549ebea25d02d45896680c5a4db5feb337ecf6ddf2c10883
    role: context
  - path: reviews/structured/20261212T232922Z-sandy-sediment-flow-response-proposal/review.yaml
    sha256: 707fa8d4df3bb29aca56929b11b051777d92237b9d0607fab471277525fdcfba
    role: context
  - path: reviews/structured/20261212T234606Z-stream-sediment-glucose-assays-proposal/review.yaml
    sha256: 8cd30f9806018054de47847caa04eca5d0a35cc9d500075bcbae616ab3a2854a
    role: context
  - path: reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml
    sha256: d78fd4da58ae7aaa30b3249a7ffe8edc37d000f3e4fcbfe6e32514c7ba8ce14f
    role: context
  - path: reviews/structured/20261213T002104Z-pasture-o-grazing-nitrogen-proposal/review.yaml
    sha256: 0743a584fcc344647fe2f785091e3763b781acf99187db5e0a7cd728ed170cd8
    role: context
  - path: reviews/structured/20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal/review.yaml
    sha256: 917b9b732b77575b61c9643b36b4e667bb2b33af049cf1ded4e6e3c2950b4781
    role: context
  - path: reviews/structured/20261213T005832Z-endolithic-three-light-responses-proposal/review.yaml
    sha256: 9b26c8b71dccc06617cae46062a11a7e38028db0cab96e16ff3966547c23669c
    role: context
  - path: reviews/structured/20261213T013529Z-pyrite-sediment-assay-and-citation-proposal/review.yaml
    sha256: 3746c8410e228ccf7ee8d36ce9812380ed77ee30a7ce587663ed8bd0553e902e
    role: context
  - path: reviews/structured/20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal/review.yaml
    sha256: 72a128f7c20f569589517a6292fb07b267724093e42e0880813a1694c2407a6b
    role: context
  - path: reviews/structured/20261213T015217Z-solfatara-fumarole-soil-drying-proposal/review.yaml
    sha256: ce39657c975e051e1abcd42daf95fbe5b46472a2b77c30688f01cec9c71c6ced
    role: context
  - path: reviews/structured/20261213T020251Z-coal-core-citations-parent-and-assay-proposal/review.yaml
    sha256: 1d4ea2e80884e6b008b805843d4d0cfbb5f8f8e483778991e3a35099f502400a
    role: context
  - path: reviews/structured/20261213T021326Z-coal-well-citations-parent-and-field-proposal/review.yaml
    sha256: e42b64b21fbe39754f08dc65bf8b56d831d7e7617887df63537f4ae83692d227
    role: context
  - path: reviews/structured/20261213T022921Z-dry-valley-permafrost-temperature-proposal/review.yaml
    sha256: ddf84dc3d5c9756790cfd33bb5c0f925af9a30dac70c179f5aa2b02fe99bd997
    role: context
  - path: reviews/structured/20261213T023746Z-steppe-rainfall-soil-respiration-proposal/review.yaml
    sha256: 3a3187e7e02dca705a14c6f30b4533139b668f92c77f21e1ae150705b1618bea
    role: context
  - path: reviews/structured/20261213T024929Z-temperate-grassland-cper-carbon-response-proposal/review.yaml
    sha256: 61c4c9120d182b65ca3c9a0858d780011cae834369908429f98cd238c1c73289
    role: context
  - path: reviews/structured/20261213T025518Z-grassland-biome-cper-carbon-response-proposal/review.yaml
    sha256: 9c51073756d8c06416780ab3c0a76adc47346a57c3421127da5ddd4db686ae16
    role: context
  - path: reviews/structured/20261213T030239Z-temperate-broadleaf-chloromethane-proposal/review.yaml
    sha256: 7f1cdf9e17919baf61d043916ecdd9db40df8e9607c6f4a65a4928ec14e3fced
    role: context
  - path: reviews/structured/20261213T030731Z-forest-biome-chloromethane-proposal/review.yaml
    sha256: 5e8b7940457487f53ad1e18a3f01e1d400ff4ca44faeca8d556b6033aa766184
    role: context
  - path: reviews/structured/20261213T031151Z-coniferous-biome-pine-humus-salt-proposal/review.yaml
    sha256: cc9e86820d75de0812b84021a08295badef1ca548f5caa6aa49d63cde421f5c9
    role: context
  - path: reviews/structured/20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal/review.yaml
    sha256: c76d5b211ce55428b0f1401faf3bd3066a8c6d4c91ceb8fda88ec799ee1f9da9
    role: context
  - path: reviews/structured/20261213T033914Z-tropical-moist-litter-contrast-proposal/review.yaml
    sha256: 5531e3c0d3f45c941eb81ddf8511845c2d9ac4c245cbb4da080e988714bbdf7a
    role: context
  - path: reviews/structured/20261213T034737Z-mediterranean-spring-glucosidase-proposal/review.yaml
    sha256: ab6202cdb32d488ca2adeb5d8b1983575749ffef5bc482798e9a3790f4e306bb
    role: context
  - path: reviews/structured/20261213T035700Z-temperate-coniferous-lipid-response-proposal/review.yaml
    sha256: 9dd902378f014afa9679768702c6c0fc1dcce1d114cfac7b82f812c781ac495a
    role: context
  - path: reviews/structured/20261213T040546Z-mixed-forest-nitrogen-enzyme-ratio-proposal/review.yaml
    sha256: 112f100299cc97f4fdba8c6faf217c8558179b71d7a5146a9914a6b04d185d84
    role: context
  - path: reviews/structured/20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal/review.yaml
    sha256: 5473eb200ccb6d2ff725b89ba83b053004ece9e864022d9228019575dfc3d2aa
    role: context
  - path: reviews/structured/20261213T042149Z-cropland-tillage-potential-proposal/review.yaml
    sha256: e889c8fa3b6aa7e82bfd4be9ba7b41fabeafb1a2650f40e02b80767574cfaf0a
    role: context
  - path: reviews/structured/20261213T043521Z-mangrove-maternal-cohort-proposal/review.yaml
    sha256: 3c1f6b321bf96c31b885f24de5644476e49f5551f776f3216bc5463cd8eb4842
    role: context
  - path: reviews/structured/20261213T044056Z-thirteen-material-owners-applied-followup/review.yaml
    sha256: 52b976d70e9b8b5cc2657e8ae7f9c7d0349bc7dce0d417f615c7de0669ca9afa
    role: context
  - path: reviews/structured/20261213T050935Z-tropical-grassland-temperature-co2-proposal/review.yaml
    sha256: 995b7089f93ebc3177b71e44e4baf08b7ecd1d1cba3c65190d2c5caf15ab33e4
    role: context
  - path: reviews/structured/20261213T053258Z-river-bed-rainfall-assay-proposal/review.yaml
    sha256: 565370d34ce92c0fed2d47bed76a463aa55f76333adcdb657a784c0967b1bf5f
    role: context
  - path: reviews/structured/20261213T053311Z-stream-bed-rainfall-assay-proposal/review.yaml
    sha256: 2cbb7858ec719bd9933e83ef802b03dff64e6bbf1e99341c5294910973cd5b87
    role: context
  - path: reviews/structured/20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal/review.yaml
    sha256: 2d835b433e7459a3035b3fb77f6feb90e61f90cc37a6450c91e86dd532954a37
    role: context
  - path: reviews/structured/20261213T060718Z-alkaline-flat-residue-co2-proposal/review.yaml
    sha256: 264b3019c5013931bb806f82ccedb27a46eabaa5c378345554b3dd7aa16abb36
    role: context
  - path: reviews/structured/20261213T061453Z-stony-desert-namib-hydration-proposal/review.yaml
    sha256: 02f9a178555b39c90ca5a7f4e00bb208d342def6e71f6d02fd4e1b0df6be05c1
    role: context
  - path: reviews/structured/20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal/review.yaml
    sha256: c66ee128fefe37d7e5a831a42bb8869b8fa02d51cd04af6fa3a9c95f6cd7f935
    role: context
  - path: reviews/structured/20261213T064952Z-rocky-desert-substrate-community-proposal/review.yaml
    sha256: 627c582cf5a06d6460017d70696c7a342467369914fa60aa54f88ceb310c2f77
    role: context
  - path: reviews/structured/20261213T072603Z-plain-namib-hydration-proposal/review.yaml
    sha256: bc3d2654c4e8418d1cd268319194546903b7d6031fca9ebae46b0a85886f8708
    role: context
  - path: scripts/mechanism_graph.py
    sha256: 20684d7982b8e44ca2a64c8c697fde3cac192325b235a4109f60632314846592
    role: context
  - path: scripts/render_pages.py
    sha256: 7295256294763784f861546d937e19ebaa2d2eccf89d01f6f2ebf5365030c509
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
  - path: src/habitatmech/templates/habitat.html
    sha256: f9a7a1e6a98502a52f5b1cc1148ce01561d3d1730899aa4d321438a5c1672824
    role: context
  - path: tests/test_render_pages.py
    sha256: 5cfc335462fae0627de0e44542ee6cbc094aeb22c230bf78d3a0c4a844a6508e
    role: context
  - path: tests/test_stage2_causal_graph_curation.py
    sha256: 11dae47bdd83db4a077ad630a913ad6459c7701513007164ee09b5c50d46ab66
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
- target_id: ENVO:00002045
  path: data/habitats/terrestrial/anaerobic_sediment.yaml
  label: anaerobic sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anaerobic_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:01000747
  path: data/habitats/terrestrial/regolith.yaml
  label: regolith
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.2e404ba6a0
  path: data/habitats/terrestrial/cryoconite.yaml
  label: glacier cryoconite environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Authoritative graph overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00000044
  path: data/habitats/terrestrial/peatland.yaml
  label: peatland
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Two exact evidence locators
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded source-qualified synonym scopes
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record ownership
- target_id: ENVO:00000546
  path: data/habitats/terrestrial/lake_sediment.yaml
  label: lake sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lake_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.cd2c75c5f4
  path: data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml
  label: tropical forest soil E horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generation
- target_id: ENVO:01000118
  path: data/habitats/terrestrial/sandy_sediment.yaml
  label: sandy sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
- target_id: ENVO:00002127
  path: data/habitats/terrestrial/stream_sediment.yaml
  label: stream sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
- target_id: ENVO:01001004
  path: data/habitats/aquatic/groundwater__585f08d9.yaml
  label: groundwater
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative causal overlay and endpoint semantics
- target_id: habitatmech:GOLD.b220a9866e
  path: data/habitats/terrestrial/o_horizen_organic_layer.yaml
  label: pasture soil O horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: ENVO:01000119
  path: data/habitats/terrestrial/silty_sediment.yaml
  label: silty sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silty_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: ENVO:00002179
  path: data/habitats/terrestrial/intertidal_sediment.yaml
  label: intertidal sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: ENVO:03600066
  path: data/habitats/terrestrial/halite.yaml
  label: halite
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/halite.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: habitatmech:GOLD.bef31e166b
  path: data/habitats/terrestrial/evaporite.yaml
  label: endolithic evaporite rock environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/evaporite.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: habitatmech:GOLD.9de4a94da3
  path: data/habitats/terrestrial/rock_dwelling_endoliths.yaml
  label: endolithic rock environment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    role: Native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: habitatmech:GOLD.01c8f74327
  path: data/habitats/terrestrial/pyrite_containing.yaml
  label: pyrite-bearing terrestrial sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: ITEM decision and evidence rationale for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition, synonym and parent for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pyrite_containing.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:00002182
  path: data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
  label: nitrobenzene enriched sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen reported taxon association
- target_id: ENVO:00000217
  path: data/habitats/terrestrial/solfatara.yaml
  label: solfatara
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solfatara.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen reported taxon associations
- target_id: habitatmech:GOLD.e3e32db016
  path: data/habitats/terrestrial/coal_core.yaml
  label: subsurface coal core
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition, genus and supporting rationale
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path context-parent guard
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_core.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source-path attestation
- target_id: habitatmech:GOLD.42259a4d7e
  path: data/habitats/terrestrial/coalbed_methane_well.yaml
  label: coalbed methane well
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition, genus and supporting rationale
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path context-parent guard
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coalbed_methane_well.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source-path attestation
- target_id: ENVO:00000128
  path: data/habitats/terrestrial/dry_valley.yaml
  label: dry valley
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:00000262
  path: data/habitats/terrestrial/steppe.yaml
  label: steppe
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/steppe.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000193
  path: data/habitats/terrestrial/temperate_grassland_biome.yaml
  label: temperate grassland biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000177
  path: data/habitats/terrestrial/grassland_biome.yaml
  label: grassland biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000202
  path: data/habitats/terrestrial/temperate_broadleaf_forest_biome.yaml
  label: temperate broadleaf forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000174
  path: data/habitats/terrestrial/forest_biome.yaml
  label: forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000196
  path: data/habitats/terrestrial/coniferous_forest_biome.yaml
  label: coniferous forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coniferous_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000200
  path: data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml
  label: tropical broadleaf forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000228
  path: data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
  label: tropical moist broadleaf forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000199
  path: data/habitats/terrestrial/mediterranean_forest_biome.yaml
  label: mediterranean forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mediterranean_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000211
  path: data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
  label: temperate coniferous forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000198
  path: data/habitats/terrestrial/mixed_forest_biome.yaml
  label: mixed forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mixed_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000212
  path: data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
  label: temperate mixed forest biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000245
  path: data/habitats/terrestrial/cropland_biome.yaml
  label: cropland biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cropland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000181
  path: data/habitats/terrestrial/mangrove_biome.yaml
  label: mangrove biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:01000192
  path: data/habitats/terrestrial/tropical_grassland_biome.yaml
  label: tropical grassland biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and hierarchy
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
- target_id: ENVO:00000384
  path: data/habitats/terrestrial/river_bed.yaml
  label: river bed
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/river_bed.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
- target_id: ENVO:00000383
  path: data/habitats/terrestrial/stream_bed.yaml
  label: stream bed
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_bed.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
- target_id: habitatmech:GOLD.5e356e8cab
  path: data/habitats/terrestrial/floor_sediment.yaml
  label: cave floor sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floor_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
- target_id: ENVO:00000196
  path: data/habitats/terrestrial/alkaline_flat.yaml
  label: alkaline flat
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_flat.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
- target_id: ENVO:00000183
  path: data/habitats/terrestrial/stony_desert.yaml
  label: stony desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stony_desert.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
- target_id: habitatmech:GOLD.08b797ed27
  path: data/habitats/host_associated/nest_dump.yaml
  label: insect nest refuse dump
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nest_dump.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
- target_id: ENVO:00000173
  path: data/habitats/terrestrial/rocky_desert.yaml
  label: rocky desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rocky_desert.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
- target_id: ENVO:00000086
  path: data/habitats/terrestrial/plain.yaml
  label: plain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plain.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
scope:
  description: Application fidelity and scientific scope of the exact committed 53-owner
    batch.
  selection: All 53 application-plan owners, 42 scientific proposals, the later groundwater
    finding head and 71 in-scope selected findings.
  coverage: partial
  population_size: 53
  reviewed_target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  exclusions:
  - target: Generic biofilm cohesion-state finding ENVO:00002034
    reason: Outside this batch; its prior finding remains unchanged.
  - target: Fresh exhaustive source, taxon and entire-corpus reassessment
    reason: Linked source assessments retain their limits; this follow-up addresses
      applied content and acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/
  locator: All 53 applied records and complete generated components
  summary: All 53 complete record projections and the actual changed components were
    inspected. Exact equivalence checks reconcile the final generated records to those
    readings and native events, with the corrected nitrobenzene record read whole.
    The target records contain 59 graphs, 235 nodes and 178 edges; 45 graphs are new
    and 12 existing graphs are revised. The other 3165 records remain byte-identical.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: d1192a94d19372aacc6973467702254f7cd2256d9b8851732b46063695fa780a
- evidence_id: E2
  kind: validation
  reference: scripts/run_qc.py
  locator: Actual complete committed gate at 4d595cc345b60c83bbb6362ab221bf91c5264a14
  summary: Full QC exited zero at the same clean starting and ending commit. This
    establishes implementation acceptance for this batch, not whole-corpus scientific
    completeness.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 2dfc1435d232ddcbf38a9c8e504e707d13b5e28488c6496b4562132549c2f0ce
- evidence_id: E3
  kind: record_content
  reference: curation/
  locator: Applied overlays, authoritative tables and append-only histories
  summary: The exact reviewed overlay, source-item decision, definition, parent-exclusion
    and annotation changes were applied through native writers and generation. The
    original 249 committed files are verified as historical Git blobs; 41 corrected
    corpus/product files are pinned at the current commit. The deleted terrestrial
    nest path is historical only. Remaining identity, provenance and mechanism limitations
    stay open.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 424d4d3f524ef0384c9ebbe1040174ddcb8c31572fee7e5de6f90aaffa6464e8
- evidence_id: E4
  kind: validation
  reference: scripts/run_shared_evidence_validator.py
  locator: Strict evidence gate with unchanged exception ledger
  summary: The gate reports 2108 evidence items, 884 validated quotations and 1038
    unquoted items; 28 known missing-cache, one known unsupported-reference and 157
    known snippet findings remain. No input errors, unmeasured findings outside selectors
    or new exceptions were introduced. Technical acceptance does not certify unquoted
    interpretations.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 57373d3ee8f69555062bdfe80ace81892b4f337c221e190993e1848414f510c6
- evidence_id: E5
  kind: validation
  reference: conf/id_label_targets.yaml
  locator: Corrected ontology-label correspondence
  summary: The configured gate passes with 1307 canonical labels, one synonym, five
    declared exceptions and 2276 items skipped for lack of an adapter. The single
    new mismatch was repaired to the canonical nitrobenzene-enriched sediment label
    while preserving the narrower experimental scope in descriptions.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 177ea889b9bee99083337cf2286241886b974a7b4e0dcdbef98605a8e476fbef
- evidence_id: E6
  kind: record_content
  reference: pages/
  locator: Rendered products and factored visible-text review
  summary: All 53 graph-bearing target pages preserve their URLs and propagate graph
    summaries, node labels/types/identifiers/groundings, edge descriptions/evidence
    and history. The unchanged renderer omits 194 full node descriptions in this target
    set, including 46 descriptions unchanged from the base; those remain available
    in inspected YAML records. Exact record-string equivalence factors repeated scientific
    text; all remaining changed visible prose, term-request rows, README and map metadata
    were read. All 3218 map identifiers, finite coordinates, source metadata and mirrored
    artifacts were checked. No independent visual layout review is asserted.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 082799dafa6b4575d95ff9f40a96f4afa99f52368c782ee652411777f05ae1fa
- evidence_id: E7
  kind: record_content
  reference: history/
  locator: 80 actual native session histories and 59 graph events
  summary: All native history prose was read. The original 57 graph events and 76
    session histories are supplemented by the canonical-label correction and the subsequent
    nest-category and pyrite-locator corrections, totaling 59 graph events and 80
    session histories. This review itself creates no new curation event or native
    record-status promotion.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 5ac6475cc2e8d39ea2569923a7c2836c946529e5b0957940bb3b74cd6a4a5f1b
- evidence_id: E8
  kind: validation
  reference: tests/test_stage2_causal_graph_curation.py
  locator: Scoped event-history regression repair
  summary: Two assertions within the stage-3 test now require the prior REVISE_CAUSAL_GRAPH
    event to remain and every overlay event to propagate to its generated record.
    They no longer incorrectly require that revision to remain the last event after
    an appended UPDATE. All protein, sequence, taxon and source-scope checks remain;
    13 focused tests and lint pass.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 2a73ed2d200139108e5b3c4c9d0e137453961bbe8b841f43f75ac9a207b7c481
- evidence_id: E9
  kind: record_content
  reference: reviews/structured/
  locator: Canonical predecessor heads and frozen finding boundaries
  summary: The ignored-file-independent traversal of 2669 canonical bundles was refreshed
    and every canonical hash remains identical to the finding-head discovery. It identified
    all selected finding heads. Groundwater continues from the later applied follow-up
    F14, with the original proposal retained as underlying evidence. All predecessor
    target sets and issue keys are preserved. One generic-biofilm finding lies outside
    this batch and is not superseded.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 1a0f9731c961ca82be282b93e2ebaefdbb12e28a473bca45ee5915af8911d74e
- evidence_id: E10
  kind: record_content
  reference: data/habitats/host_associated/nest_dump.yaml; curation/causal_graphs/pyrite_containing.yaml
  locator: Corrective commits 9355f884 and 4d595cc3; complete corrected records, histories
    and products
  summary: The original full QC failed the host-parent/category invariant. The nest
    record now uses HOST_ASSOCIATED consistently with its retained animal-associated
    genus, while preserving identity, slug, URL and graph. Pyrite evidence now correctly
    locates Results 3.2 paragraph 26; its measured response and direction are unchanged.
    The focused host regression, overlay/history/reproduction/ontology gates and corrected
    products were inspected. The original failed receipt remains retained.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 5ac6475cc2e8d39ea2569923a7c2836c946529e5b0957940bb3b74cd6a4a5f1b
- evidence_id: E11
  kind: record_content
  reference: pages/; README.md; curation/term_requests/envo_robot_template.tsv
  locator: Final corrective product inspection at the current committed bytes
  summary: All 33 corrective product files were inspected. Both record URLs and 852
    redirects remain unchanged; the nest category move propagates to navigation, browse
    and map metadata. Complete graph descriptions remain in YAML because the existing
    renderer omits full node descriptions. No independent visual-layout inspection
    is claimed.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 1777640ac7f950dc2c82284c204ba6e16be684b70b589b44b5878ad26f7a6769
- evidence_id: P1
  kind: prior_review
  reference: reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: 'Ten current nodes exceed the native STATE/QUALITY meanings. Nine source-specific
    corrections are prepared privately: the alpine DNA pool, cryoconite granule formation,
    dissolved-silicon release, two representations of one bulk-soil nitrogen-loss
    experiment, boreal carbon mineralization with its fitted Q10 response, a paramo
    litterbag assay with its fitted annual decay response, a salt-mine-isolate optical
    assay and a tropical-soil isotope-partitioning assay. The last two preserve maximum
    OD600 and calculated day-170 net carbon balance explicitly. The generic biofilm
    cohesion representation remains unselected. Both grouped findings remain open;
    no maintained graph or coverage changes. Original source-access, measurement,
    taxonomic, replication and inference limits remain attributed to that assessment.'
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 3aa3c5514474a46a6ca78329f8061007eb476d7c9f11b391f143abb74395ed65
- evidence_id: P2
  kind: prior_review
  reference: reviews/structured/20261212T213104Z-anaerobic-sediment-iron-assay-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A three-node, two-edge private candidate is supported as a bounded laboratory
    example. Current identity and metadata remain unchanged. The graph-addition and
    separate PREGO provenance findings stay open pending their respective acceptance
    work. Original source-access, measurement, taxonomic, replication and inference
    limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 60a3552640e86f98a5d1429811306fe4ca46ca08e6cec0eaa551fd9320479a83
- evidence_id: P3
  kind: prior_review
  reference: reviews/structured/20261212T223926Z-regolith-two-experimental-contexts-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: 'Two private graphs (nine nodes, seven edges) preserve distinct experiments:
    organic amendment of sampled Tontouta saprolite and Guaba Ridge regolith-derived
    inoculation of fresh ground quartz diorite. The whole-layer identity and source
    lifecycle remain intact. Both addition findings stay open pending applied acceptance;
    current GOLD membership does not reconcile frozen counts or identify publication
    specimens. Original source-access, measurement, taxonomic, replication and inference
    limits remain attributed to that assessment.'
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 7d865c1cf449c0e22e4d566c495252ac1f7926f978f78ff0bc7200c04a812894
- evidence_id: P4
  kind: prior_review
  reference: reviews/structured/20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A private two-row correction withdraws the unrelated active citations while
    preserving the current identity, definition and graph. The complete projection
    changes only generated curation history and leaves 3217 other concepts identical.
    Both major findings remain open; the compound causal mechanism and protein instances
    still need source-specific review. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 8ff1db87d38828202369b7aeaa2223285f5b093e876453196a0ee8260d550376
- evidence_id: P5
  kind: prior_review
  reference: reviews/structured/20261212T230221Z-peatland-locators-and-synonym-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Two salt-response notes cite nonexistent Figure 2 panels, and five ontology
    synonyms have inflated exact scope. The current-base private proposal corrects
    both locators and the bog/wetland scopes while preserving all other records. Three
    overlapping-source synonyms remain unresolved. Nothing has been applied, and the
    ongoing corpus quality check has no terminal result. Original source-access, measurement,
    taxonomic, replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: ed97f2993da293946bf66b3faf5f933b475f5d11f970d8b2c7854204bc8074b6
- evidence_id: P6
  kind: prior_review
  reference: reviews/structured/20261212T225221Z-lake-sediment-source-resolved-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A two-node, one-edge private candidate records one direct laboratory response.
    Identity and metadata remain unchanged. The enrichment finding stays open until
    actual integration and acceptance; original-file and visual-access limitations
    remain explicit. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 42d413619fc55b6a6cba43802ab472b14073816704f216c09371eb5e68b18aa3
- evidence_id: P7
  kind: prior_review
  reference: reviews/structured/20261212T231314Z-tropical-e-kaolinite-leachate-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A narrowly scoped column experiment supports a descriptive change in the
    relative pyrolysis profile of peat-derived DOM after kaolinite addition to calcined
    E-horizon material. The private three-node, two-edge proposal passes native projection
    and narrow validation, but remains unapplied. It neither establishes microbial
    activity nor resolves the earlier joint C/E biological-response evidence gap.
    Original source-access, measurement, taxonomic, replication and inference limits
    remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 7d2b0722048e71b5549ebea25d02d45896680c5a4db5feb337ecf6ddf2c10883
- evidence_id: P8
  kind: prior_review
  reference: reviews/structured/20261212T232922Z-sandy-sediment-flow-response-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A flow manipulation in reactors containing North Sea sandy sediment supports
    a bounded increase in bulk oxygen consumption. The private three-node, two-edge
    overlay passes native projection and focused validation. It remains unapplied,
    preserves the experimental unit and depleted-point exclusions, and does not identify
    the limiting solute or responsible organism. Original source-access, measurement,
    taxonomic, replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 707fa8d4df3bb29aca56929b11b051777d92237b9d0607fab471277525fdcfba
- evidence_id: P9
  kind: prior_review
  reference: reviews/structured/20261212T234606Z-stream-sediment-glucose-assays-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Juday Creek sediment experiments support reduced assay-estimated nitrification
    and increased oxygen consumption after glucose addition. The private five-node,
    four-edge graph keeps the two assay protocols and experimental units separate.
    Native projection changes only causal_graphs for the selected owner; the proposal
    remains unapplied. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 8cd30f9806018054de47847caa04eca5d0a35cc9d500075bcbae616ab3a2854a
- evidence_id: P10
  kind: prior_review
  reference: reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Two existing groundwater endpoints exceed their native type meanings. The
    private correction represents dissolved uranium concentration as an environmental
    parameter and the Geobacteraceae clone fraction through an explicit clone-library
    assay. It preserves the initial field responses, source and limitations. One minor
    finding remains open until application and acceptance. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: d78fd4da58ae7aaa30b3249a7ffe8edc37d000f3e4fcbfe6e32514c7ba8ce14f
- evidence_id: P11
  kind: prior_review
  reference: reviews/structured/20261213T002104Z-pasture-o-grazing-nitrogen-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Martinsen et al. 2012 explicitly sampled O horizons in a randomized domestic-sheep
    grazing experiment. This resolves material applicability for the selected experiment
    and supports a private four-node, three-edge graph. The existing enrichment finding
    remains open because no graph has been applied to the maintained record. Original
    source-access, measurement, taxonomic, replication and inference limits remain
    attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 0743a584fcc344647fe2f785091e3763b781acf99187db5e0a7cd728ed170cd8
- evidence_id: P12
  kind: prior_review
  reference: reviews/structured/20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: One experiment in defaunated intertidal silty sediment supports higher
    final overlying-water ammonium after copepod addition and a lower fitted initial
    N2O production rate in a post-incubation assay after combined copepod and diatom
    addition. Two private overlays preserve the experimental preparation and endpoint
    scope. They pass focused native checks but remain unapplied. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 917b9b732b77575b61c9643b36b4e667bb2b33af049cf1ded4e6e3c2950b4781
- evidence_id: P13
  kind: prior_review
  reference: reviews/structured/20261213T005832Z-endolithic-three-light-responses-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The maintained endolithic-rock graph combines separate study systems and
    overstates genomic potential as expression and catalysis. Seven proposed graph
    placements separate four measured light-response experiments across three owners.
    A proposed GOLD exclusion removes a contextual parent from the halite material.
    The proposals remain unapplied, and overlap with the existing ENVO endolithic-environment
    identity remains unresolved. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 9b26c8b71dccc06617cae46062a11a7e38028db0cab96e16ff3966547c23669c
- evidence_id: P14
  kind: prior_review
  reference: reviews/structured/20261213T013529Z-pyrite-sediment-assay-and-citation-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The minted sediment identity and broader sediment parent are supported
    by the source context. The current definition overgeneralizes microbial guild
    support and cites an unrelated PMID plus an unresolved DOI. A fully read primary
    study supports a private five-node, four-edge graph covering two laboratory contrasts.
    Two exact-row repairs and the overlay are validated privately; neither finding
    is resolved in maintained inputs. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 3746c8410e228ccf7ee8d36ce9812380ed77ee30a7ce587663ed8bd0553e902e
- evidence_id: P15
  kind: prior_review
  reference: reviews/structured/20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The current ENVO identity, definition and broader parent reproduce their
    native inputs. A primary sediment experiment supports qualitative water-phase
    nitrobenzene and aniline responses to starch addition. The private four-node,
    three-edge overlay preserves the experimental scope and does not identify a microbial
    actor or establish whole-system remediation. Maintained application and full acceptance
    remain pending. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 72a128f7c20f569589517a6292fb07b267724093e42e0880813a1694c2407a6b
- evidence_id: P16
  kind: prior_review
  reference: reviews/structured/20261213T015217Z-solfatara-fumarole-soil-drying-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The current solfatara identity and fumarole parent reproduce the committed
    ontology slice. Smith and Brock provide a drying intervention in soil sampled
    from an explicitly identified fumarole within their solfatara sites. The private
    three-node graph retains that material and assay scope. It preserves existing
    source and taxon metadata, without claiming sulfur metabolism, a modern algal
    strain or field carbon flux. Native persistence, maintained application and full
    acceptance remain pending. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: ce39657c975e051e1abcd42daf95fbe5b46472a2b77c30688f01cec9c71c6ced
- evidence_id: P17
  kind: prior_review
  reference: reviews/structured/20261213T020251Z-coal-core-citations-parent-and-assay-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The core is a coal material, not a kind of the well from which it was collected.
    Its active rationale cites an unrelated PMID and unestablished support from a
    coal-geochemistry methods paper. Two exact-row repairs and one guarded GOLD-parent
    exclusion preserve the native identity, definition and status. Jones et al. support
    two measured responses in broken pieces derived from a drill core; the graph explicitly
    retains that preparation limit. All work remains private pending native persistence
    and maintained acceptance. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 1d4ea2e80884e6b008b805843d4d0cfbb5f8f8e483778991e3a35099f502400a
- evidence_id: P18
  kind: prior_review
  reference: reviews/structured/20261213T021326Z-coal-well-citations-parent-and-field-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The constructed coal-seam well is distinct from its surrounding environmental
    system. Its active rationale cites an unrelated PMID and unestablished coal-geochemistry
    support. The private proposal repairs two rationale rows, excludes the exact context
    parent and adds one field-intervention graph. One amended well and one control
    provide only a bounded comparison; measured methane and stained-cell responses
    do not demonstrate sustainable methane production from coal. Maintained application
    and acceptance remain pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: e42b64b21fbe39754f08dc65bf8b56d831d7e7617887df63537f4ae83692d227
- evidence_id: P19
  kind: prior_review
  reference: reviews/structured/20261213T022921Z-dry-valley-permafrost-temperature-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The ENVO dry-valley identity and broader valley parent reproduce the committed
    ontology slice. Goordial et al. supply a controlled temperature contrast for one
    sampled depth of University Valley permafrost. The three-node proposal describes
    laboratory acetate mineralization, preserving the distinction between the valley,
    sampled material and measured endpoint. Existing source and taxon metadata remain
    unchanged. Maintained application and full acceptance remain pending. Original
    source-access, measurement, taxonomic, replication and inference limits remain
    attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: ddf84dc3d5c9756790cfd33bb5c0f925af9a30dac70c179f5aa2b02fe99bd997
- evidence_id: P20
  kind: prior_review
  reference: reviews/structured/20261213T023746Z-steppe-rainfall-soil-respiration-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The steppe identity and broader grassland-area parent reproduce the committed
    ontology slice. Zhao et al. provide a randomized field rainfall experiment with
    a laboratory assay of sampled topsoil. The proposed four-node graph encodes two
    specific rainfall contrasts and preserves the distinction between field treatment
    and laboratory respiration. Existing ontology synonyms, source units, native status
    and taxon metadata remain unchanged. Maintained application and full acceptance
    are pending. Original source-access, measurement, taxonomic, replication and inference
    limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 3a3187e7e02dca705a14c6f30b4533139b668f92c77f21e1ae150705b1618bea
- evidence_id: P21
  kind: prior_review
  reference: reviews/structured/20261213T024929Z-temperate-grassland-cper-carbon-response-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native biome identity, hierarchy and PREGO metadata reproduce the committed
    inputs. A three-node proposal records one controlled CO2 treatment contrast and
    its isotope-estimated older-soil-carbon respiration endpoint. Primary evidence
    explicitly classifies other CPER soil samples in this biome; using that regional
    setting for the earlier experiment is a stated ecological inference. The proposal
    preserves this distinction and the measurement limitations. Maintained application
    and acceptance remain pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 61c4c9120d182b65ca3c9a0858d780011cae834369908429f98cd238c1c73289
- evidence_id: P22
  kind: prior_review
  reference: reviews/structured/20261213T025518Z-grassland-biome-cper-carbon-response-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The grassland-biome definition, two broader parents and PREGO metadata
    reproduce the committed inputs. A separately owned three-node proposal reuses
    the inspected CPER experiment for one isotope-estimated older-soil-carbon respiration
    response. The regional setting follows a primary temperate-biome classification
    and the committed ontology subclass relation. This ecological and hierarchy inference
    does not equate samples, generalize across all grasslands or establish climax
    status for manipulated patches. Maintained application and acceptance remain pending.
    Original source-access, measurement, taxonomic, replication and inference limits
    remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 9c51073756d8c06416780ab3c0a76adc47346a57c3421127da5ddd4db686ae16
- evidence_id: P23
  kind: prior_review
  reference: reviews/structured/20261213T030239Z-temperate-broadleaf-chloromethane-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native identity, definition, three broader parents and PREGO metadata
    reproduce the committed inputs. A four-node proposal places the studied Steigerwald
    Ah soil compartment within the temperate broadleaf forest setting. Nominal 20
    mM KCN lowers measured headspace chloromethane loss in the July 2016 incubation.
    The result is a local controlled contrast with unresolved poison chemistry and
    replicate wording, not a biome-wide sink estimate or a taxon-specific pathway.
    Maintained application and acceptance remain pending. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 7f1cdf9e17919baf61d043916ecdd9db40df8e9607c6f4a65a4928ec14e3fced
- evidence_id: P24
  kind: prior_review
  reference: reviews/structured/20261213T030731Z-forest-biome-chloromethane-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native identity, definition, two broader parents and PREGO metadata
    reproduce the committed inputs. A four-node proposal places the studied Steigerwald
    Ah soil compartment within a local temperate beech-forest setting. Nominal 20
    mM KCN lowers measured headspace chloromethane loss in the July 2016 incubation.
    The result is a local controlled contrast with unresolved poison chemistry and
    replicate wording, not a biome-wide sink estimate or a taxon-specific pathway.
    Maintained application and acceptance remain pending. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 5e8b7940457487f53ad1e18a3f01e1d400ff4ca44faeca8d556b6033aa766184
- evidence_id: P25
  kind: prior_review
  reference: reviews/structured/20261213T031151Z-coniferous-biome-pine-humus-salt-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native coniferous-biome identity, definition, two parents and PREGO
    metadata reproduce the committed inputs. A five-node proposal places sampled Oe/Oa
    humus within the studied boreal Scots-pine forest. Relative to potassium-sulfate
    controls, ammonium-sulfate treatment raises extractable ammonium and lowers potential
    manganese-peroxidase activity after two days. The complete salt contrast, separate
    measured endpoints and one-site applicability are preserved. Maintained application
    and acceptance remain pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: cc9e86820d75de0812b84021a08295badef1ca548f5caa6aa49d63cde421f5c9
- evidence_id: P26
  kind: prior_review
  reference: reviews/structured/20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native tropical broadleaf biome identity, climax definition, three
    parents and PREGO metadata reproduce the committed inputs. A four-node proposal
    places the studied Xishuangbanna mineral soil in a regional biome setting and
    records higher estimated cumulative priming under one initial glucose pulse than
    monthly or weekly delivery of the same total glucose carbon. The graph preserves
    the complete delivery regimen, isotope-model endpoint and regional applicability
    limits. Maintained application and acceptance remain pending. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: c76d5b211ce55428b0f1401faf3bd3066a8c6d4c91ceb8fda88ec799ee1f9da9
- evidence_id: P27
  kind: prior_review
  reference: reviews/structured/20261213T033914Z-tropical-moist-litter-contrast-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native tropical moist forest identity, climax definition, two parents,
    synonyms and PREGO metadata reproduce the committed inputs. A five-node proposal
    records higher surface-soil carbon concentration and cumulative soil-surface CO2
    release in litter-addition plots than litter-removal plots at an Osa Peninsula
    primary rainforest. The exact 2x-versus-0x comparison, measured endpoints and
    local scope are retained. Neither litter treatment differs significantly from
    ambient controls for cumulative CO2 release. Maintained application and acceptance
    remain pending. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 5531e3c0d3f45c941eb81ddf8511845c2d9ac4c245cbb4da080e988714bbdf7a
- evidence_id: P28
  kind: prior_review
  reference: reviews/structured/20261213T034737Z-mediterranean-spring-glucosidase-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native Mediterranean forest biome identity, climax definition, three
    parents and PREGO metadata reproduce the committed inputs. A four-node proposal
    records lower potential beta-glucosidase activity in May2003 upper soil sampled
    below rainfall-exclusion strips than in controls at the Prades holm-oak site.
    The complete rain/runoff exclusion treatment, within-plot sampling positions and
    laboratory endpoint are retained. Conflicting duration and mass-unit wording is
    explicitly bounded. Maintained application and acceptance remain pending. Original
    source-access, measurement, taxonomic, replication and inference limits remain
    attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: ab6202cdb32d488ca2adeb5d8b1983575749ffef5bc482798e9a3790f4e306bb
- evidence_id: P29
  kind: prior_review
  reference: reviews/structured/20261213T035700Z-temperate-coniferous-lipid-response-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: 'The native temperate coniferous forest identity, definition, three parents
    and PREGO metadata reproduce the committed inputs. A six-node proposal represents
    three separate lipid responses to the Blodgett whole-soil warming regimen: lower
    30-90 cm PLFA concentration, lower 50-90 cm core-lipid brGDGT concentration and
    a lower profile-level anteiso/iso ratio. The full field contrast, depth-subset
    selection and proxy measurements remain explicit. Chloroform-fumigation biomass
    carbon showed no significant treatment effect. Maintained application and acceptance
    remain pending. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.'
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 9dd902378f014afa9679768702c6c0fc1dcce1d114cfac7b82f812c781ac495a
- evidence_id: P30
  kind: prior_review
  reference: reviews/structured/20261213T040546Z-mixed-forest-nitrogen-enzyme-ratio-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native mixed-forest identity, climax definition, two parents and PREGO
    metadata reproduce the committed inputs. A four-node proposal represents the Changbai
    N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase
    activity ratio in each of three sampled layers. Broadleaf and coniferous vegetation
    are explicitly reported. The assay ratio, three-block design, conflicting replication
    wording and incomplete assay protocol remain explicit. Maintained application
    and acceptance remain pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 112f100299cc97f4fdba8c6faf217c8558179b71d7a5146a9914a6b04d185d84
- evidence_id: P31
  kind: prior_review
  reference: reviews/structured/20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native temperate mixed-forest identity, climax definition, three parents
    and PREGO metadata reproduce the committed inputs. A four-node proposal represents
    the Changbai N50-versus-CK field comparison and lower potential beta-glucosidase/acid-phosphatase
    activity ratio in each of three sampled layers. Broadleaf/coniferous vegetation
    and temperate continental monsoon climate are explicitly reported. The assay ratio,
    three-block design, conflicting replication wording and incomplete assay protocol
    remain explicit. Maintained application and acceptance remain pending. Original
    source-access, measurement, taxonomic, replication and inference limits remain
    attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 5473eb200ccb6d2ff725b89ba83b053004ece9e864022d9228019575dfc3d2aa
- evidence_id: P32
  kind: prior_review
  reference: reviews/structured/20261213T042149Z-cropland-tillage-potential-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native cropland identity, definition, two parents and PREGO metadata
    reproduce the committed inputs. A four-node proposal represents the Boigneville
    NT-versus-NN intervention and lower potential nitrite oxidation in 0-5 cm soil
    at four post-intervention dates. Agricultural land use is explicit; regional biome
    and succession conditions remain contextual. The laboratory assay, four-plot design
    and limits of the reported statistical methods remain explicit. Maintained application
    and acceptance are pending. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: e889c8fa3b6aa7e82bfd4be9ba7b41fabeafb1a2650f40e02b80767574cfaf0a
- evidence_id: P33
  kind: prior_review
  reference: reviews/structured/20261213T043521Z-mangrove-maternal-cohort-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native mangrove identity and source metadata reproduce the committed
    inputs. A four-node proposal represents assigned Rhizophora maternal cohorts and
    the sampled soil bacterial community fingerprint. The reported omnibus response
    remains bounded by cohort proxies, selective plot recovery and sequential post-treatment
    adjustment. Maintained application and acceptance are pending. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 3c1f6b321bf96c31b885f24de5644476e49f5551f776f3216bc5463cd8eb4842
- evidence_id: P34
  kind: prior_review
  reference: reviews/structured/20261213T050935Z-tropical-grassland-temperature-co2-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: The native tropical grassland identity and source metadata reproduce the
    committed inputs. A four-node proposal represents a bounded laboratory temperature
    comparison and cumulative released CO2. Assay scope, source discrepancies and
    limits on field generalization are retained. Maintained application and acceptance
    are pending. Original source-access, measurement, taxonomic, replication and inference
    limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 995b7089f93ebc3177b71e44e4baf08b7ecd1d1cba3c65190d2c5caf15ab33e4
- evidence_id: P35
  kind: prior_review
  reference: reviews/structured/20261213T053258Z-river-bed-rainfall-assay-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A bounded experimental example and one source-backed synonym correction
    are privately projected. The complete native record and source associations are
    assessed separately from the assay claim. Maintained application and full acceptance
    remain pending. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 565370d34ce92c0fed2d47bed76a463aa55f76333adcdb657a784c0967b1bf5f
- evidence_id: P36
  kind: prior_review
  reference: reviews/structured/20261213T053311Z-stream-bed-rainfall-assay-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A bounded experimental example and one source-backed synonym correction
    are privately projected. The complete native record and source associations are
    assessed separately from the assay claim. Maintained application and full acceptance
    remain pending. Original source-access, measurement, taxonomic, replication and
    inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 2cbb7858ec719bd9933e83ef802b03dff64e6bbf1e99341c5294910973cd5b87
- evidence_id: P37
  kind: prior_review
  reference: reviews/structured/20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Two unrelated citations, a location-as-parent error and an overbroad exact
    synonym are confirmed. A minimal definition and bounded culture graph are privately
    projected through native inputs. The source-qualified owner and its one ORGANISM
    assertion are retained. Maintained application and full acceptance remain pending.
    Original source-access, measurement, taxonomic, replication and inference limits
    remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 2d835b433e7459a3035b3fb77f6feb90e61f90cc37a6450c91e86dd532954a37
- evidence_id: P38
  kind: prior_review
  reference: reviews/structured/20261213T060718Z-alkaline-flat-residue-co2-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A scoped soil-incubation graph and the chott synonym correction are privately
    projected. Three further ENVO scope corrections are confirmed but blocked by overlapping
    PREGO contributions in the native annotation guard. Maintained application and
    full acceptance remain pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 264b3019c5013931bb806f82ccedb27a46eabaa5c378345554b3dd7aa16abb36
- evidence_id: P39
  kind: prior_review
  reference: reviews/structured/20261213T061453Z-stony-desert-namib-hydration-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A local Namib gravel-plain soil wetting experiment supports a scoped hydrogen-uptake
    graph. The original ontology also supports changing the imported desert synonym
    from exact to broad. Both are privately projected, with maintained application
    and full acceptance pending. Original source-access, measurement, taxonomic, replication
    and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 02f9a178555b39c90ca5a7f4e00bb208d342def6e71f6d02fd4e1b0df6be05c1
- evidence_id: P40
  kind: prior_review
  reference: reviews/structured/20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A controlled water-addition response is privately projected for sampled
    ant refuse. Two unrelated references, whole-nest parent claims and an ant-only
    exact alias require native-input corrections. The minted insect-refuse owner and
    original source attestation remain intact. Maintained application and full acceptance
    are pending. Original source-access, measurement, taxonomic, replication and inference
    limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: c66ee128fefe37d7e5a831a42bb8869b8fa02d51cd04af6fa3a9c95f6cd7f935
- evidence_id: P41
  kind: prior_review
  reference: reviews/structured/20261213T064952Z-rocky-desert-substrate-community-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A local installed marble-versus-travertine comparison supports a bounded
    graph of early adherent community development. The original ontology supports
    restoring desert to a broad synonym. Both changes are privately projected. The
    imported taxon association still requires primary habitat provenance, and maintained
    application and full acceptance remain pending. Original source-access, measurement,
    taxonomic, replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 627c582cf5a06d6460017d70696c7a342467369914fa60aa54f88ceb310c2f77
- evidence_id: P42
  kind: prior_review
  reference: reviews/structured/20261213T072603Z-plain-namib-hydration-proposal/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: A local Namib gravel-plain soil experiment supports a bounded hydrogen-uptake
    graph. The three imported ENVO synonyms have related scope in the inspected ontology.
    Only the singleton interfluve correction is privately projected; two source collisions
    and two unlabeled taxon associations remain unresolved. Maintained application
    and full acceptance are pending. Original source-access, measurement, taxonomic,
    replication and inference limits remain attributed to that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: bc3d2654c4e8418d1cd268319194546903b7d6031fca9ebae46b0a85886f8708
- evidence_id: P43
  kind: prior_review
  reference: reviews/structured/20261213T044056Z-thirteen-material-owners-applied-followup/review.yaml
  locator: Immutable prior scientific assessment and source scope
  summary: Eleven new graphs and two replacements are applied across thirteen owners.
    Eleven prior proposal findings are newly resolved locally and the earlier vermicompost
    material-role resolution remains supported. Poultry-litter PREGO provenance and
    the separately reviewed groundwater endpoint representation remain open. This
    bounded application does not complete the wider corpus goal. Original source-access,
    measurement, taxonomic, replication and inference limits remain attributed to
    that assessment.
  accessed_at: '2026-12-14T01:07:31Z'
  support: supports
  snapshot_sha256: 52b976d70e9b8b5cc2657e8ae7f9c7d0349bc7dce0d417f615c7de0669ca9afa
checks:
- check_id: C1
  name: Complete committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual complete gate at 4d595cc345b60c83bbb6362ab221bf91c5264a14; log and
    terminal hashes verified.
- check_id: C2
  name: 'records: strict'
  command: just validate-strict data/habitats/terrestrial/alpine_soil.yaml data/habitats/terrestrial/cryoconite_deposit.yaml
    data/habitats/terrestrial/soil_bedrock_interface.yaml data/habitats/terrestrial/bulk_soil.yaml
    data/habitats/terrestrial/bulk_soil__6e19ccdc.yaml data/habitats/terrestrial/mineral_soil__7f2d2064.yaml
    data/habitats/terrestrial/paramo_soil.yaml data/habitats/terrestrial/soil__1b8be4ed.yaml
    data/habitats/terrestrial/tropical_soil.yaml data/habitats/terrestrial/anaerobic_sediment.yaml
    data/habitats/terrestrial/regolith.yaml data/habitats/terrestrial/cryoconite.yaml
    data/habitats/terrestrial/peatland.yaml data/habitats/terrestrial/lake_sediment.yaml
    data/habitats/terrestrial/e_horizon_subsurface__32c31b7b.yaml data/habitats/terrestrial/sandy_sediment.yaml
    data/habitats/terrestrial/stream_sediment.yaml data/habitats/aquatic/groundwater__585f08d9.yaml
    data/habitats/terrestrial/o_horizen_organic_layer.yaml data/habitats/terrestrial/silty_sediment.yaml
    data/habitats/terrestrial/intertidal_sediment.yaml data/habitats/terrestrial/halite.yaml
    data/habitats/terrestrial/evaporite.yaml data/habitats/terrestrial/rock_dwelling_endoliths.yaml
    data/habitats/terrestrial/pyrite_containing.yaml data/habitats/terrestrial/nitrobenzene_enriched_sediment.yaml
    data/habitats/terrestrial/solfatara.yaml data/habitats/terrestrial/coal_core.yaml
    data/habitats/terrestrial/coalbed_methane_well.yaml data/habitats/terrestrial/dry_valley.yaml
    data/habitats/terrestrial/steppe.yaml data/habitats/terrestrial/temperate_grassland_biome.yaml
    data/habitats/terrestrial/grassland_biome.yaml data/habitats/terrestrial/temperate_broadleaf_forest_biome.yaml
    data/habitats/terrestrial/forest_biome.yaml data/habitats/terrestrial/coniferous_forest_biome.yaml
    data/habitats/terrestrial/tropical_broadleaf_forest_biome.yaml data/habitats/terrestrial/tropical_moist_broadleaf_forest_biome.yaml
    data/habitats/terrestrial/mediterranean_forest_biome.yaml data/habitats/terrestrial/temperate_coniferous_forest_biome.yaml
    data/habitats/terrestrial/mixed_forest_biome.yaml data/habitats/terrestrial/temperate_mixed_forest_biome.yaml
    data/habitats/terrestrial/cropland_biome.yaml data/habitats/terrestrial/mangrove_biome.yaml
    data/habitats/terrestrial/tropical_grassland_biome.yaml data/habitats/terrestrial/river_bed.yaml
    data/habitats/terrestrial/stream_bed.yaml data/habitats/terrestrial/floor_sediment.yaml
    data/habitats/terrestrial/alkaline_flat.yaml data/habitats/terrestrial/stony_desert.yaml
    data/habitats/terrestrial/nest_dump.yaml data/habitats/terrestrial/rocky_desert.yaml
    data/habitats/terrestrial/plain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 c114e39aa4e92a91c6f4d5e9b2c511959721ae9d540c64c44169bb7b8c508ad8.
    Original failed ontology/regression receipts remain retained.
- check_id: C3
  name: 'records: reproduction'
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae.
    Original failed ontology/regression receipts remain retained.
- check_id: C4
  name: 'records: floor'
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
    Original failed ontology/regression receipts remain retained.
- check_id: C5
  name: 'evidence: evidence'
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/combined-fifty-three-evidence-applied
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 e1147c44f33bf83aa25a8be5d353422a82f1ac219e8adf75ffe3e4d84d1bdea1.
    Original failed ontology/regression receipts remain retained.
- check_id: C6
  name: 'ontology: ontology'
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 cea96e3e72b93b2864ac3b4a2ceb26c9d44db9fe92e926a288a26676f02625d9.
    Original failed ontology/regression receipts remain retained.
- check_id: C7
  name: 'products: stats'
  command: just docs-stats
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c.
    Original failed ontology/regression receipts remain retained.
- check_id: C8
  name: 'products: terms'
  command: just term-requests
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0.
    Original failed ontology/regression receipts remain retained.
- check_id: C9
  name: 'products: map-inputs'
  command: just text-map-inputs --output .temp/soil-causal-20261210/combined-fifty-three-text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 49f72e51caa0dd600ef19296629c593abce2b0369186d04ec440bcc4b0d48548.
    Original failed ontology/regression receipts remain retained.
- check_id: C10
  name: 'products: map-inspect'
  command: uv run python scripts/embedding_pipeline.py inspect --input .temp/soil-causal-20261210/combined-fifty-three-text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 755270855c03e3e7d1ae7d31d01bfc0257f4be88d0b0671356f0c7d29ae08521.
    Original failed ontology/regression receipts remain retained.
- check_id: C11
  name: 'products: map-embed'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py embed --input .temp/soil-causal-20261210/combined-fifty-three-text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile-output .temp/soil-causal-20261210/combined-fifty-three-text-map-profile.json
    --device cpu
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 7100271adea4d34c0e6f2d7085e4323bca76d1385ef1fa93c8bb5c6a1bcf127e.
    Original failed ontology/regression receipts remain retained.
- check_id: C12
  name: 'products: map-project'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py project --input .temp/soil-causal-20261210/combined-fifty-three-text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile .temp/soil-causal-20261210/combined-fifty-three-text-map-profile.json
    --output data/text_map
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 ab89a0c78dcf7f8bd16da10a1c7e17c6482fa091df8bffd85ed17ae28f1bdcc2.
    Original failed ontology/regression receipts remain retained.
- check_id: C13
  name: 'products: map-check'
  command: uv run python scripts/embedding_pipeline.py check --output data/text_map
    --input .temp/soil-causal-20261210/combined-fifty-three-text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 7029dd1fe75904ee793c2c48366a126a1b8dddd00077ccf6363a35b47788456b.
    Original failed ontology/regression receipts remain retained.
- check_id: C14
  name: 'products: redirects'
  command: just redirects
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab.
    Original failed ontology/regression receipts remain retained.
- check_id: C15
  name: 'products: render'
  command: just render
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5.
    Original failed ontology/regression receipts remain retained.
- check_id: C16
  name: 'products: redirect-check'
  command: just redirects-check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb.
    Original failed ontology/regression receipts remain retained.
- check_id: C17
  name: 'regression: groundwater-tests'
  command: uv run pytest -q tests/test_stage2_causal_graph_curation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 706868ca4923dc1588eb4def4ceb2a6a5a9d99699b4698dc2112119a3611bfa5.
    Original failed ontology/regression receipts remain retained.
- check_id: C18
  name: 'regression: groundwater-lint'
  command: uv run ruff check tests/test_stage2_causal_graph_curation.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Historical pre-category-correction check; log SHA-256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
    Original failed ontology/regression receipts remain retained.
- check_id: C19
  name: 'Category/locator correction: full-generation'
  command: just seed-apply --force --prune
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 6276fdd76d5ebf9b606f864c9aed396a99a8b38ea3b19d97097fbbfbc0fc35e2.
    The new complete committed QC is recorded separately.
- check_id: C20
  name: 'Category/locator correction: host-parent-regression'
  command: uv run pytest tests/test_decisions.py::test_host_parentage_and_category_agree
    -q
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 d45654ec960100a68fe6ce93370f46a97bfc1e60abcad3ac970f8cb4b54c8100.
    The new complete committed QC is recorded separately.
- check_id: C21
  name: 'Category/locator correction: overlay-all'
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 fdcac0c3772f0731582811a5d179cf7ab3bc9c3ba67f8574720163de872299a1.
    The new complete committed QC is recorded separately.
- check_id: C22
  name: 'Category/locator correction: history-all'
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 48f3c601d47788f043fca841afa640817296a008b1395826cc1cbcfa9f54ab59.
    The new complete committed QC is recorded separately.
- check_id: C23
  name: 'Category/locator correction: reproduction'
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 9aa640a5fa683ee160ce39bdba5c76cdac4bc3e423790c9c0909304eaf3a7dae.
    The new complete committed QC is recorded separately.
- check_id: C24
  name: 'Category/locator correction: ontology-products'
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 cea96e3e72b93b2864ac3b4a2ceb26c9d44db9fe92e926a288a26676f02625d9.
    The new complete committed QC is recorded separately.
- check_id: C25
  name: 'Category/locator correction: stats'
  command: just docs-stats
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 9844da96161360a93d3eb05736d1db8f6b7003192e0cce7c3295e270f66a8e4c.
    The new complete committed QC is recorded separately.
- check_id: C26
  name: 'Category/locator correction: terms'
  command: just term-requests
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 bb49c0d972fd4672c7371745c240927337ff32b5bc002918305b72c58b4980e0.
    The new complete committed QC is recorded separately.
- check_id: C27
  name: 'Category/locator correction: map-inputs'
  command: just text-map-inputs --output .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 d53791c5196f2d32ba92fe7da4541972bc559b9b86ac38ca6854843104c4f760.
    The new complete committed QC is recorded separately.
- check_id: C28
  name: 'Category/locator correction: map-inspect'
  command: uv run python scripts/embedding_pipeline.py inspect --input .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-inputs.jsonl
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 306e315b81d200f52f7b9f62070cd36836dac9c564e096e9901ae5a3db6046ad.
    The new complete committed QC is recorded separately.
- check_id: C29
  name: 'Category/locator correction: map-embed'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py embed --input .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile-output .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-profile.json
    --device cpu
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 bb7d36fcbd112090b0e7377f9255d7366a31e0c22c849e1ac14f963ad510a16d.
    The new complete committed QC is recorded separately.
- check_id: C30
  name: 'Category/locator correction: map-project'
  command: /Users/marcin/agent-work/HabitatMech/agy-20261210-soils/.temp/text-map-venv/bin/python
    scripts/embedding_pipeline.py project --input .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite --profile .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-profile.json
    --output data/text_map
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 b19347c57fec8f2c29606ea162aafe10cc4b70dc4c597bf5bbb946fb0d95ddb3.
    The new complete committed QC is recorded separately.
- check_id: C31
  name: 'Category/locator correction: map-check'
  command: uv run python scripts/embedding_pipeline.py check --output data/text_map
    --input .temp/soil-causal-20261210/fixed53-category-locator-products/text-map-inputs.jsonl
    --cache .temp/soil-causal-20261210/text-map-vectors.sqlite
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 a4b885167cedd69aa4ff849fecda44a81c6f3b9b2c92cefc6ba92778e8009404.
    The new complete committed QC is recorded separately.
- check_id: C32
  name: 'Category/locator correction: redirects'
  command: just redirects
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 f1d77780bb29c2d5cd2066a7da9c1579c2ab8cbae2e9cdd796130e09a59eddab.
    The new complete committed QC is recorded separately.
- check_id: C33
  name: 'Category/locator correction: render'
  command: just render
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 52592075b261e9c76925b24947a47d44382ae5a7ab3e2f31eed1043152657ac5.
    The new complete committed QC is recorded separately.
- check_id: C34
  name: 'Category/locator correction: redirect-check'
  command: just redirects-check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - ENVO:03000038
  - habitatmech:GOLD.1d9982b7bf
  - ENVO:00005802
  - habitatmech:GOLD.a964ef903a
  - habitatmech:GOLD.cf61f100c6
  - habitatmech:GOLD.f792fe3780
  - habitatmech:GOLD.a73e965336
  - ENVO:00005778
  - ENVO:00002045
  - ENVO:01000747
  - habitatmech:GOLD.2e404ba6a0
  - ENVO:00000044
  - ENVO:00000546
  - habitatmech:GOLD.cd2c75c5f4
  - ENVO:01000118
  - ENVO:00002127
  - ENVO:01001004
  - habitatmech:GOLD.b220a9866e
  - ENVO:01000119
  - ENVO:00002179
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  - habitatmech:GOLD.9de4a94da3
  - habitatmech:GOLD.01c8f74327
  - ENVO:00002182
  - ENVO:00000217
  - habitatmech:GOLD.e3e32db016
  - habitatmech:GOLD.42259a4d7e
  - ENVO:00000128
  - ENVO:00000262
  - ENVO:01000193
  - ENVO:01000177
  - ENVO:01000202
  - ENVO:01000174
  - ENVO:01000196
  - ENVO:01000200
  - ENVO:01000228
  - ENVO:01000199
  - ENVO:01000211
  - ENVO:01000198
  - ENVO:01000212
  - ENVO:01000245
  - ENVO:01000181
  - ENVO:01000192
  - ENVO:00000384
  - ENVO:00000383
  - habitatmech:GOLD.5e356e8cab
  - ENVO:00000196
  - ENVO:00000183
  - habitatmech:GOLD.08b797ed27
  - ENVO:00000173
  - ENVO:00000086
  summary: Actual corrective-stage check; log SHA-256 6d10593ba030d30db4bb63160586a071e7363f0d1c8b94de8bd91025326a8ccb.
    The new complete committed QC is recorded separately.
assessments:
- assessment_id: A1
  area: graph
  topic: 'alpine soil: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: A randomized field-warming experiment provides a bounded alpine-soil example.
    Soil moisture, bacterial ribosomal-gene abundance and a later inhibitor-sensitive
    N2O assay are separate measured responses; the graph does not turn their correlation
    into a causal sequence. Preserve management history, plot replication, assay conditions
    and the source text/figure inconsistencies.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.5194/bg-15-4447-2018. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A2
  area: graph
  topic: 'cryoconite deposit: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:03000038
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: A six-month laboratory experiment with four Arctic cryoconite-derived cyanobacterial
    isolates. The treatment response concerns granule formation in cultures supplied
    with fine mineral particles compared with water-only cultures. It does not measure
    glacier melting, nitrogen transformations, or the separate causal contribution
    of EPS or any particular gene.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/jpy.13372. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A3
  area: graph
  topic: 'soil-bedrock interface: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.1d9982b7bf
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: An experiment with an isolate from soil contacting basaltic bedrock. The
    reported inoculated preparation increases initial dissolved-silicon release relative
    to the abiotic preparation. This is a laboratory assay, not an in situ interface-weathering
    rate or a community-wide response.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.4236/aim.2015.513089. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A4
  area: graph
  topic: 'bulk soil: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00005802
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: Adamczyk et al. 2019 placed prepared organic-horizon soil from a Scots-pine-dominated
    Podzol at Hyytiälä, Finland, in field mesh bags. Visible roots were removed, soil
    was homogenized and sieved at 4 mm, and each bag contained the equivalent of 14.2
    g dry soil. Bags were installed within the organic layer above the mineral horizon
    in May 2013 and harvested in September 2013, 2014 and 2015. This graph compares
    the 50 micrometre mesh, which excludes roots but permits fungal hyphae, with the
    1 micrometre mesh, which excludes both. Both treatments therefore maintain experimentally
    root-excluded soil; no undisturbed naturally root-free patch is implied. The complete
    mesh/access treatment is retained, because mesh effects do not isolate fungal
    nutrient transfer from other physical effects. The source reports 24 replicate
    bags per treatment and figure means, but does not unambiguously explain the per-harvest
    allocation; this is one site, not independent forest replication. The reporting
    summary states random laboratory processing, without establishing randomized field
    placement. The endpoint is third-harvest total nitrogen loss relative to initial
    bag nitrogen. It does not identify nitrogen mineralization, a leaching or fungal-export
    route, a particular fungus, carbon sequestration, or a significant organic-matter
    mass-loss contrast between these two treatments. This is a site-specific experimentally
    root-excluded example for the broad bulk-soil class. Its parallel representation
    in the boreal forest bulk-soil record uses the same experiment and is not independent
    replication or evidence that every bulk soil responds identically.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:31484931. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A5
  area: graph
  topic: 'boreal forest bulk soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a964ef903a
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: Adamczyk et al. 2019 placed prepared organic-horizon soil from a Scots-pine-dominated
    Podzol at Hyytiälä, Finland, in field mesh bags. Visible roots were removed, soil
    was homogenized and sieved at 4 mm, and each bag contained the equivalent of 14.2
    g dry soil. Bags were installed within the organic layer above the mineral horizon
    in May 2013 and harvested in September 2013, 2014 and 2015. This graph compares
    the 50 micrometre mesh, which excludes roots but permits fungal hyphae, with the
    1 micrometre mesh, which excludes both. Both treatments therefore maintain experimentally
    root-excluded soil; no undisturbed naturally root-free patch is implied. The complete
    mesh/access treatment is retained, because mesh effects do not isolate fungal
    nutrient transfer from other physical effects. The source reports 24 replicate
    bags per treatment and figure means, but does not unambiguously explain the per-harvest
    allocation; this is one site, not independent forest replication. The reporting
    summary states random laboratory processing, without establishing randomized field
    placement. The endpoint is third-harvest total nitrogen loss relative to initial
    bag nitrogen. It does not identify nitrogen mineralization, a leaching or fungal-export
    route, a particular fungus, carbon sequestration, or a significant organic-matter
    mass-loss contrast between these two treatments.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:31484931. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A6
  area: graph
  topic: 'boreal forest mineral soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.cf61f100c6
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: Coucheney et al. 2013 sampled the upper 10 cm of the mineral eluvial E
    horizon in the Flakaliden Norway spruce forest in northern Sweden in September
    2009. The complete nutrient-fertigation treatment began in 1987, supplying NH4NO3
    and other macro- and micronutrients; an irrigation-only treatment controls the
    water addition. The selected comparison uses the field-unwarmed plots. Two field
    replicates each supplied three soil cores, rather than six independently treated
    plots. Samples were sieved at 4 mm, retaining finer roots, stored frozen, thawed
    for five hours at 4 C, adjusted to 60% water-holding capacity and preincubated
    for three weeks at 15 C. Forty-gram mineral-soil subsamples were then incubated
    for ten days at 2, 5, 10 or 15 C. CO2 was trapped in NaOH and measured by titration,
    with soil-free jars as blanks. The reported mineralization response is normalized
    per gram of soil carbon. The experiment supports a legacy effect of complete field
    nutrient fertilization on subsequent laboratory CO2 production and fitted temperature
    sensitivity. It does not isolate nitrogen from the other supplied nutrients, assign
    a particular microbial taxon or enzyme, or establish a causal mediator from the
    correlated soil or PLFA measurements. The E-horizon example is not a B-horizon
    experiment. Field respiration, laboratory mineralization per gram of soil carbon,
    and mineralization per gram of soil are distinct endpoints; they are not pooled.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:24455147. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A7
  area: graph
  topic: 'paramo soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: A randomized field experiment provides a bounded example from Colombian
    paramo soil. Open-top chambers altered the field environment; their effects are
    not attributed exclusively to temperature or to a particular microbial pathway.
    Bagged surface-litter decay and total soil carbon and nitrogen concentrations
    are separate measured endpoints. The experiment did not establish enhanced soil
    respiration, nitrogen mineralization or soil organic-carbon storage.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fevo.2021.615006. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A8
  area: graph
  topic: 'salt mine soil: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a73e965336
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: A culture-collection isolate originally obtained from salt-mine tunnel-wall
    soil is compared under two laboratory cultivation regimes. For DSM 26770, replacing
    the recommended marine-broth regime with LB containing 2 percent NaCl lowers the
    reported maximum optical density. This graph concerns a soil-derived isolate in
    broth, not an experiment on intact salt-mine soil or a response shared by its
    microbial community.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fbioe.2026.1923905, https://bacdive.dsmz.de/strain/130352.
    Shared studies are not independent replication; graph placement does not establish
    a universal habitat response.'
- assessment_id: A9
  area: graph
  topic: 'tropical soil: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00005778
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P1
  summary: Qiao et al. 2014 sampled the top 10 cm of mineral soil after litter removal
    in the Xishuangbanna tropical forest, Yunnan, in July 2009. This graph retains
    only that tropical arm, separate from the Ailaoshan subtropical comparison. Thirty
    grams of air-dried, 2-mm-sieved, root-picked soil were incubated in 250 ml bottles
    at 20 C. Seven days of preincubation at 60% water-holding capacity preceded 170
    days at 70%. Total glucose-C equaled 2% of starting soil organic C, supplied once,
    in six monthly portions, or 24 weekly portions; water-only controls and four laboratory
    replicates per treatment were used. Independent field replication is not established.
    Weekly pulses are not a continuous infusion. Weekly NaOH CO2 trapping, titration
    and isotope-ratio measurements, followed by an end-member mixing model, distinguish
    added-glucose from native-soil C. The graph retains three specified endpoint contrasts
    and the complete input regimes, which change both per-pulse amount and timing.
    It does not isolate frequency from pulse dose or infer climate-zone causality,
    direct root exudation, a taxon or enzyme mechanism, stable mineral-associated
    C formation, or a long-term field carbon response. Root removal during preparation
    does not establish a root-free compartment at collection. Original PDF Methods,
    selected Results and Figure 1 were inspected; supplementary tables were unavailable
    to this assessment.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:24293210. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A10
  area: graph
  topic: 'anaerobic sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002045
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P2
  summary: A laboratory example using homogenized Potomac tidal-river sediment preincubated
    anaerobically for at least one month. Table 3 supplies two parallel product responses;
    no organism, molecular mediator, toxicity conclusion or field flux is assigned.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1128/aem.51.4.683-689.1986. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A11
  area: graph
  topic: 'regolith: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000747
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P3
  summary: Curator-scoped component example, not a response of an intact regolith
    layer. Geological profile usage includes saprolite (DOI:10.1002/2016JF003914,
    section3); the experiment used sieved material from an exposed Tontouta mine saprolite.
    This is the same experiment cited for the separate saprolite owner, not independent
    replication. An inoculum-source example from the rindlet-saprolite transition
    within the sampled Guaba Ridge regolith profile. The laboratory substrate was
    fresh ground quartz diorite, not the intact regolith layer. Near-neutral incubation
    and the later nitric-acid extraction are separate assays. This same experiment
    is also represented under the rock and saprolite-bedrock-interface owners; repeated
    placement is not independent evidence.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1073/pnas.1909970117, DOI:10.1139/w03-039. Shared studies
    are not independent replication; graph placement does not establish a universal
    habitat response.'
- assessment_id: A12
  area: evidence
  topic: 'glacier cryoconite environment: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2e404ba6a0
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P4
  summary: The maintained GOLD cryoconite definition/decision notes withdraw the unsupported
    unrelated citation. Its existing graph is unchanged in this batch.
  details: This positive assessment applies only to the citation cleanup. The graph
    mechanism overreach remains an open finding; no fresh support is asserted for
    its genomic EPS or nitrogen-fixation interpretation.
- assessment_id: A13
  area: graph
  topic: 'peatland: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P5
  summary: 'The graph identifier is retained for continuity, while the earlier unsupported
    ecological chain is retired. Genome annotations from Brauer et al. 2015 (Microbiology)
    remain distinct from experimentally measured culture responses in Brauer et al.
    2011. No transporter expression, proton-pumping mechanism, field selection or
    methanogen-to-methanotroph mediation is inferred. Chen et al. 2008, Methods, Table
    1 and Figure 2: one 30 cm peat core was taken under Sphagnum cover at the Moor
    House blanket peatland on 1 September 2005. The 10-15 cm depth with maximum measured
    methane-oxidation potential was selected. Three laboratory subsamples from that
    one core, each equivalent to 3 g dry soil, were incubated in crucibles in an 18
    L gas chamber with 0.8% v/v methane enriched to 99 atom% 13C, for seven days at
    15 C. NaOH removed 13CO2 from the supplied gas and from the chamber. The original
    PDF Figure 2 was visually inspected. These three subsamples are not independent
    field cores. The endpoint is carbon transfer into phospholipid fatty acids. Marker
    specificity and possible cross-feeding prevent an exclusive species or protein
    attribution. Other vegetation-cover samples in the paper are observational comparisons,
    not experimental vegetation manipulation.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:18093158, PMID:20154331, PMID:25998264, UniProtKB:A7I5F0,
    UniProtKB:A7I5T0, UniProtKB:A7I822, UniProtKB:A7IAU8. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A14
  area: graph
  topic: 'lake sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000546
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P6
  summary: Laboratory response of mixed surface sediment from oligotrophic Lawrence
    Lake, Michigan. This example does not establish a field flux, universal lake response,
    or involvement of the record-associated taxon.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1128/aem.45.1.187-192.1983. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A15
  area: graph
  topic: 'tropical forest soil E horizon: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P7
  summary: A bounded physicochemical column experiment on calcined material from a
    tropical forest E horizon. The selected contrast concerns the relative pyrolysis
    profile of peat-water DOM in leachates. It does not demonstrate microbial activity,
    an intact-horizon response, absolute carbon retention, molecular-size distribution
    in untreated water, or a field carbon flux.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1016/j.scitotenv.2022.154144. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A16
  area: graph
  topic: 'sandy sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P8
  summary: A laboratory flow intervention using homogenized subtidal North Sea sandy
    sediment. Randomly ordered flow settings increased measured bulk oxygen consumption
    in the retained reactor measurements. The graph preserves material provenance
    and the measured response without assigning the response to a taxon, gene, isolated
    biological process, specific limiting solute or universal field flux.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1038/s41598-020-60557-7. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A17
  area: graph
  topic: 'stream sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002127
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P9
  summary: Two experiments using Juday Creek sediment distinguish a nitrapyrin-based
    nitrification estimate from oxygen consumption. The graph retains separate assay
    contexts and does not establish competition for ammonium, a responsible organism,
    or a field flux.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.4319/lo.2000.45.8.1854. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A18
  area: graph
  topic: 'groundwater: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01001004
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P10
  summary: 'One uranium-contaminated alluvial aquifer field experiment: acetate injection
    with a bromide tracer, 15 downgradient monitoring wells and three upgradient controls.
    Early dissolved-uranium and DNA-composition responses are separate endpoints;
    later uranium rebound and community succession limit duration. Wells share one
    treatment zone. Specific microbial mediation and absolute population growth were
    not isolated.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: PMID:14532040. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A19
  area: graph
  topic: 'pasture soil O horizon: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.b220a9866e
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P11
  summary: A seven-year randomized field experiment at Hol, Norway supports two measured
    responses in pasture O-horizon soil. Grazing is the combined intervention; neither
    a microbial taxon nor a specific mediator is isolated. The laboratory endpoint
    retains the proportional change tested by the published log-scale model.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1657/1938-4246-44.1.67. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A20
  area: graph
  topic: 'silty sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000119
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P12
  summary: One laboratory experiment in prepared Westerschelde sediment. Copepod addition
    increased final overlying-water ammonium concentration; combined copepod and diatom
    addition lowered the fitted initial N2O production rate in a subsequent acetylene-inhibition
    denitrification-potential assay. The two endpoints use different treatments and
    protocols. Proposed microbial mediators are not established by these comparisons.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1371/journal.pone.0111001. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A21
  area: graph
  topic: 'intertidal sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002179
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P12
  summary: One laboratory experiment in prepared Westerschelde sediment. Copepod addition
    increased final overlying-water ammonium concentration; combined copepod and diatom
    addition lowered the fitted initial N2O production rate in a subsequent acetylene-inhibition
    denitrification-potential assay. The two endpoints use different treatments and
    protocols. Proposed microbial mediators are not established by these comparisons.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1371/journal.pone.0111001. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A22
  area: graph
  topic: 'halite: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:03600066
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P13
  summary: 'Figure 3A and Results Carbon Fixation: illuminated suspensions retained
    more radiocarbon than dark suspensions. Counts per minute quantify the assay response;
    unmeasured dissolved inorganic carbon prevents conversion to an absolute carbon-fixation
    rate. Methods describe time-zero controls, while the figure calls them nonviable
    controls; no killing protocol is inferred. Ammonium-stimulated incorporation and
    oxygen results are excluded from this graph: ammonia oxidation was not isolated,
    and oxygen sampling times conflict between Methods and Figure 3C. Section 3.1
    and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio after 48 h
    with UV-A, approximately 1.7-fold relative to controls, with the reported Tukey
    comparison at P=0.05. The endpoint is a pigment ratio, not a separately established
    absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate irradiations;
    Figure 2 says triplicate. Replicate independence is unresolved. No scyB causal
    mediator is asserted: Table 1''s time-zero mean Ct values subtract to -3.01, whereas
    its printed delta Ct is -2.51. The reported transcription fold change is not independently
    reproduced.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fmicb.2015.01035, DOI:10.3390/microorganisms8111690.
    Shared studies are not independent replication; graph placement does not establish
    a universal habitat response.'
- assessment_id: A23
  area: graph
  topic: 'endolithic evaporite rock environment: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bef31e166b
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P13
  summary: 'Figure 3A and Results Carbon Fixation: illuminated suspensions retained
    more radiocarbon than dark suspensions. Counts per minute quantify the assay response;
    unmeasured dissolved inorganic carbon prevents conversion to an absolute carbon-fixation
    rate. Methods describe time-zero controls, while the figure calls them nonviable
    controls; no killing protocol is inferred. Ammonium-stimulated incorporation and
    oxygen results are excluded from this graph: ammonia oxidation was not isolated,
    and oxygen sampling times conflict between Methods and Figure 3C. Section 3.1
    and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio after 48 h
    with UV-A, approximately 1.7-fold relative to controls, with the reported Tukey
    comparison at P=0.05. The endpoint is a pigment ratio, not a separately established
    absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate irradiations;
    Figure 2 says triplicate. Replicate independence is unresolved. No scyB causal
    mediator is asserted: Table 1''s time-zero mean Ct values subtract to -3.01, whereas
    its printed delta Ct is -2.51. The reported transcription fold change is not independently
    reproduced.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fmicb.2015.01035, DOI:10.3390/microorganisms8111690.
    Shared studies are not independent replication; graph placement does not establish
    a universal habitat response.'
- assessment_id: A24
  area: graph
  topic: 'endolithic rock environment: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P13
  summary: 'Results 3.2 and Figure 3: extracted pigments from far-red-grown cultures
    contained an HPLC chlorophyll-f peak that was absent from visible-light-grown
    cultures. Spectra average three measurements, not three established independent
    cultures. This supports a culture-regime response, not a wavelength-only effect,
    gene knockout mechanism, in-situ flux or universal genus trait. qRT-PCR is not
    a graph endpoint: Methods print identical primer sequences for chlF and rpoC2.
    Reference-proteome proteins are not substituted for the experimental culture.
    Section 3.1 and Figure 2 caption report a higher scytonemin/chlorophyll-a ratio
    after 48 h with UV-A, approximately 1.7-fold relative to controls, with the reported
    Tukey comparison at P=0.05. The endpoint is a pigment ratio, not a separately
    established absolute synthesis rate or survival benefit. Section 2.2 says tetraplicate
    irradiations; Figure 2 says triplicate. Replicate independence is unresolved.
    No scyB causal mediator is asserted: Table 1''s time-zero mean Ct values subtract
    to -3.01, whereas its printed delta Ct is -2.51. The reported transcription fold
    change is not independently reproduced. Results and Figures 2-3 report a far-red
    fluorescence feature around 715-725 nm in far-red-grown CCMEE 010, absent from
    white-light-grown CCMEE 010. The nine other tested strains lacked that response.
    Figure 2 visibly includes the positive CCMEE 010 panel despite its caption referring
    collectively to negative strains. The graph records a strain-specific spectral
    response, not a genus-wide phenotype or a measured oxygen-evolution rate. Genome
    annotation and apcE2 PCR do not by themselves prove expression or causal activity
    of each FaRLiP gene. No numerical fluorescence effect is digitized.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fmicb.2022.933404, DOI:10.3390/microorganisms10061198,
    DOI:10.3390/microorganisms8111690. Shared studies are not independent replication;
    graph placement does not establish a universal habitat response.'
- assessment_id: A25
  area: graph
  topic: 'pyrite-bearing terrestrial sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.01c8f74327
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P14
  summary: Two laboratory experiments use natural riverbed sediment from the near-surface
    volcanic sulfide deposit at Goshogake, Japan. The graph preserves separate sulfate
    and nitrate endpoints. It does not assign exclusive electron-donor chemistry,
    a responsible organism or a field flux.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1002/jgrg.20060. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A26
  area: graph
  topic: 'nitrobenzene enriched sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00002182
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P15
  summary: Laboratory-amended pond sediment provides an example of nitrobenzene-enriched
    sediment. The graph encodes measured aqueous responses; direct microbial reduction
    and microbially mediated chemical reduction are not distinguished.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1016/S0169-7722(98)00139-9. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A27
  area: graph
  topic: 'solfatara: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P16
  summary: A natural fumarole-soil assay represents one sampled compartment of a solfatara.
    It does not equate the soil with the whole vent or establish a habitat-wide physiological
    threshold.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1099/00221287-79-2-219. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A28
  area: graph
  topic: 'subsurface coal core: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e3e32db016
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P17
  summary: A subsurface drill core supplies coal that was broken into pieces before
    incubation. These measured responses do not establish intact-core flow behavior
    or field methane production.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1128/AEM.00728-10. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A29
  area: graph
  topic: 'coalbed methane well: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.42259a4d7e
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P18
  summary: One amended well and one unamended well at Lithgow State Coal Mine were
    monitored for 25 months. Measured cell-count and methane responses support this
    bounded intervention example. There are no independent replicate wells, and coal-to-methane
    conversion was not demonstrated.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/1751-7915.12853. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A30
  area: graph
  topic: 'dry valley: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P19
  summary: Parallel +5 C and -5 C incubations of University Valley IT-5 cm core material
    from 50-55 cm depth show a sample-specific laboratory response. This is not a
    field warming experiment or a universal dry-valley response.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1038/ismej.2015.239. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A31
  area: graph
  topic: 'steppe: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000262
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P20
  summary: A randomized field rainfall experiment in Duolun County supplies topsoil
    for a 2012 laboratory respiration assay. The selected -60% and +40% treatments
    are each compared with ambient rainfall; the response is not assumed to increase
    monotonically across all rainfall levels.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1038/srep24317. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A32
  area: graph
  topic: 'temperate grassland biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000193
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P21
  summary: A field open-top-chamber experiment at the Central Plains Experimental
    Range (CPER), Colorado, supplies a site-specific soil response within the temperate
    grassland biome setting. The endpoint is the 1999 isotope-partitioned respiratory
    loss of older soil organic carbon, with three chambers per carbon-dioxide level.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1029/2001GB001821, DOI:10.1371/journal.pone.0228899.
    Shared studies are not independent replication; graph placement does not establish
    a universal habitat response.'
- assessment_id: A33
  area: graph
  topic: 'grassland biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000177
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P22
  summary: A field open-top-chamber experiment at the Central Plains Experimental
    Range (CPER), Colorado, supplies a site-specific soil response within the grassland
    biome setting. The endpoint is the 1999 isotope-partitioned respiratory loss of
    older soil organic carbon, with three chambers per carbon-dioxide level.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1029/2001GB001821, DOI:10.1371/journal.pone.0228899.
    Shared studies are not independent replication; graph placement does not establish
    a universal habitat response.'
- assessment_id: A34
  area: graph
  topic: 'temperate broadleaf forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000202
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P23
  summary: The July 2016 Ah-horizon compartment assay at the Steigerwald temperate
    beech-dominated forest supplies a local soil example within the temperate broadleaf
    forest biome. The measured response is loss of added headspace chloromethane under
    laboratory incubation, with and without the complete KCN amendment.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1038/s41396-018-0228-4. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A35
  area: graph
  topic: 'forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000174
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P24
  summary: The July 2016 Ah-horizon compartment assay at the Steigerwald temperate
    beech-dominated forest supplies a local soil example within the forest biome.
    The measured response is loss of added headspace chloromethane under laboratory
    incubation, with and without the complete KCN amendment.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1038/s41396-018-0228-4. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A36
  area: graph
  topic: 'coniferous forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000196
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P25
  summary: A two-day field comparison of ammonium sulfate against potassium sulfate
    in boreal Scots-pine humus near Jadraas, Sweden, supplies a local soil example
    within coniferous forest biome. Water-extractable ammonium and potential manganese-peroxidase
    activity are separate measured responses to the complete salt comparison.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/nph.12791. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A37
  area: graph
  topic: 'tropical broadleaf forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000200
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P26
  summary: A 170-day incubation of mineral soil from the Xishuangbanna tropical rainforest
    compares a single initial glucose pulse with monthly or weekly delivery of the
    same total glucose carbon. The outcome is isotope-partitioned cumulative native-soil-carbon
    respiration above the water control.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/gcb.12458, DOI:10.3390/f10030242. Shared studies
    are not independent replication; graph placement does not establish a universal
    habitat response.'
- assessment_id: A38
  area: graph
  topic: 'tropical moist broadleaf forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000228
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P27
  summary: 'A field comparison in primary rainforest on the Osa Peninsula, Costa Rica,
    contrasts doubled leaf-litter inputs with monthly litter removal. It records two
    separate measurements: surface-soil carbon concentration and cumulative soil-surface
    CO2 release over the experimental period.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/j.1365-2486.2012.02749.x. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A39
  area: graph
  topic: 'mediterranean forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000199
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P28
  summary: A local field comparison in the Prades holm-oak forest contrasts below-strip
    soil in rainfall/runoff exclusion plots with control soil. The selected response
    is the potential beta-glucosidase activity of upper soil sampled in May 2003 and
    measured under laboratory assay conditions.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1016/j.soilbio.2004.08.004. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A40
  area: graph
  topic: 'temperate coniferous forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000211
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P29
  summary: 'The Blodgett field experiment compares warmed and control plots in a conifer-dominated
    forest. Three separate lipid measurements respond after 4.5 years: subsoil PLFA
    concentration, deeper core-lipid brGDGT concentration and the profile-level anteiso/iso
    PLFA ratio. Their depth ranges and proxy limitations remain distinct.'
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.5194/soil-7-477-2021. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A41
  area: graph
  topic: 'mixed forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000198
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P30
  summary: The Changbai mixed Korean pine forest experiment compares nitrogen addition
    with a water-matched control under ambient throughfall. A lower potential beta-glucosidase/acid-phosphatase
    activity ratio is reported separately in each of three sampled soil layers. The
    ratio does not itself establish phosphorus limitation or enzyme expression.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3390/f16010004. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A42
  area: graph
  topic: 'temperate mixed forest biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000212
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P31
  summary: The Changbai mixed Korean pine forest experiment compares nitrogen addition
    with a water-matched control under ambient throughfall. A lower potential beta-glucosidase/acid-phosphatase
    activity ratio is reported separately in each of three sampled soil layers. The
    ratio does not itself establish phosphorus limitation or enzyme expression.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3390/f16010004. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A43
  area: graph
  topic: 'cropland biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000245
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P32
  summary: A field-management comparison in a barley, pea and wheat rotation at Boigneville,
    France. The selected NT-versus-NN contrast concerns a laboratory potential assay
    in the upper 5 cm of soil. It does not establish in-situ nitrogen flux, a whole-profile
    response or microbial mediation.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/j.1462-2920.2009.02070.x. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A44
  area: graph
  topic: 'mangrove biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000181
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P33
  summary: A Rhizophora mangle planting experiment at Little Mud Creek, Florida, supports
    a local treatment response among eight single-maternal-cohort plantings. Cohort
    assignment includes genetic and other maternal effects; no isolated genotype,
    named bacterial taxon or microbial process mechanism is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1002/ece3.6989. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A45
  area: graph
  topic: 'tropical grassland biome: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:01000192
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P34
  summary: A local laboratory response; field fire effects, organism-specific mediation
    and universal warming responses are not established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.5194/bg-7-3459-2010. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A46
  area: graph
  topic: 'river bed: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000384
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P35
  summary: A local laboratory comparison on sampled riverbed sediment; no general
    rewetting response or specific microbial mediator is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fmicb.2018.02794. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A47
  area: graph
  topic: 'stream bed: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P36
  summary: A local laboratory comparison on sampled riverbed sediment; no general
    rewetting response or specific microbial mediator is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3389/fmicb.2018.02794. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A48
  area: graph
  topic: 'cave floor sediment: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P37
  summary: A controlled enrichment-culture example; no field response or specific
    microbial mediator is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.4311/2011MB0227. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A49
  area: graph
  topic: 'alkaline flat: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P38
  summary: A local laboratory response in soil from the drained Texcoco lakebed. Carbon
    sources and microbial mediators are not resolved.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.3390/microorganisms9061297. Shared studies are not
    independent replication; graph placement does not establish a universal habitat
    response.'
- assessment_id: A50
  area: graph
  topic: 'stony desert: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000183
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P39
  summary: A local laboratory hydration response. The sampled soil is distinguished
    from its stony-desert setting; no specific taxon, hydrogenase or carbon-fixation
    pathway is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1128/mSystems.01131-20. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A51
  area: graph
  topic: 'insect nest refuse dump: applied evidence scope'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.08b797ed27
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P40
  summary: A laboratory response of stored refuse from Acromyrmex lobicornis colonies
    in north-western Patagonia. The local sampled substrate and water treatment are
    distinguished from the broader insect nest refuse-dump habitat.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/aec.12059. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A52
  area: graph
  topic: 'rocky desert: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000173
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P41
  summary: A local field substrate comparison at the inland Namib array. Marble and
    opaque travertine differ in several properties; the graph records the composite
    treatment and does not isolate light or rainfall as its mechanism.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1111/1758-2229.13290. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A53
  area: graph
  topic: 'plain: applied evidence scope'
  outcome: supported
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  - E6
  - E11
  - P42
  summary: A local laboratory hydration response in soil from one Namib gravel plain.
    The same Namib assay is proposed for the separate stony-desert owner and is not
    independent replication. The sampled soil remains distinct from its plain setting;
    no specific taxon, hydrogenase or carbon-fixation pathway is established.
  details: 'Applied content retains the reviewed sample, treatment and measured-endpoint
    limits. References: DOI:10.1128/mSystems.01131-20. Shared studies are not independent
    replication; graph placement does not establish a universal habitat response.'
- assessment_id: A54
  area: provenance
  topic: One retained taxon lacks a label and association roles remain unresolved
  outcome: concern
  target_ids:
  - ENVO:00002045
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P2
  summary: No taxon-label or original association-role correction is in this application.
- assessment_id: A55
  area: evidence
  topic: The combined causal chain exceeds the cited studies
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2e404ba6a0
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P4
  summary: This owner receives two citation-note repairs only; its unsupported combined
    mechanism remains unchanged.
- assessment_id: A56
  area: consistency
  topic: Five related or broad synonyms are emitted as exact
  outcome: concern
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P5
  summary: Bog and wetland are corrected, but three overlapping ENVO/PREGO contributions
    remain unresolved.
- assessment_id: A57
  area: identity
  topic: The curated rock environment overlaps an existing ENVO identity
  outcome: concern
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P13
  summary: Graph and contextual-parent repairs do not settle equivalence with ENVO:01000303.
- assessment_id: A58
  area: consistency
  topic: Dry-stream-bed synonym remains incorrectly exact
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  summary: The dry-bed source collision is outside the single stream-channel annotation
    correction.
- assessment_id: A59
  area: grounding
  topic: Submerged-parent applicability to dry beds needs adjudication
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  summary: No ontology-parent temporal adjudication or replacement is proposed.
- assessment_id: A60
  area: consistency
  topic: Three ENVO synonym scopes remain incorrect
  outcome: concern
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P38
  summary: Only chott is corrected; kavir, playa and salina source collisions remain.
- assessment_id: A61
  area: evidence
  topic: Imported taxon habitat provenance remains unverified
  outcome: concern
  target_ids:
  - ENVO:00000173
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P41
  summary: The graph and desert synonym correction do not verify original PREGO occurrence.
- assessment_id: A62
  area: consistency
  topic: Three related ENVO synonyms are represented as exact
  outcome: concern
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P42
  summary: Only interfluve is corrected; llanos and outwash plain source collisions
    remain.
- assessment_id: A63
  area: provenance
  topic: Two ranked associations retain missing scientific labels
  outcome: concern
  target_ids:
  - ENVO:00000086
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P42
  summary: No new labels or original sample-role evidence is supplied for the two
    associations.
findings:
- finding_id: F1
  issue_key: nine-soil-assay-endpoints-outside-cellular-state-quality
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  title: Nine assay endpoints exceed the cellular STATE or QUALITY meanings
  description: 'Historical finding: The selected DNA-abundance, nitrogen-loss, granulation-probability,
    fitted-temperature-sensitivity, fitted-decay, optical-density, mineral-release-rate
    and net-carbon-balance nodes describe assay or derived quantities. Their present
    STATE/QUALITY assignments exceed the native cellular meanings. All nine now have
    validated private proposals: a DNA-pool type correction; granule formation with
    a probability predicate; dissolved silicon with an initial-release-rate predicate;
    two total-nitrogen pools with third-harvest percentage-loss predicates; carbon
    mineralization with a fitted-Q10 predicate; and three explicitly named assays
    with fitted annual-decay, maximum-OD600 and calculated net-carbon-balance predicates.
    Each preserves the measured quantity and limitations through a source-specific
    representation. None is applied, so the grouped finding remains open. Applied
    assessment: The inspected applied records and authoritative inputs now contain
    the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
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
  - E2
  - E3
  - E6
  - E9
  - E11
  - P1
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T221647Z-assay-node-types-nine-scoped-proposals
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F2
  issue_key: envo-00002045-bounded-iron-assay-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: The bounded sediment experiment is not represented
  description: 'Historical finding: The private three-node, two-edge proposal has
    not been added to the maintained owner. Its application must preserve the experimentally
    anaerobic material scope and two separate product responses. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:00002045
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/anaerobic_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Goal-specific enrichment gap; graph presence after application
    would not establish comprehensive habitat-mechanism coverage.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T213104Z-anaerobic-sediment-iron-assay-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F3
  issue_key: envo-00002045-prego-36987-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: One retained taxon lacks a label and association roles remain unresolved
  description: 'Historical finding: NCBITaxon:36987 is unlabeled in the frozen rank24
    source row and current record. The ranked list remains source-attributed association
    evidence; membership alone must not become characteristic presence or mechanistic
    participation. No label or source role is invented in this proposal. Applied assessment:
    No taxon-label or original association-role correction is in this application.'
  target_ids:
  - ENVO:00002045
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P2
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO association provenance; resolve through an authoritative guarded
      curation route
  rule_id: docs/CURATION.md
  native_severity: minor
  normalization_reason: A bounded source-provenance gap independent of the proposed
    experimental graph.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T213104Z-anaerobic-sediment-iron-assay-proposal
    finding_id: F2
- finding_id: F4
  issue_key: envo-01000747-saprolitic-component-assay-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: The bounded component experiment is not represented
  description: 'Historical finding: The first three-node, two-edge component graph
    remains unapplied within the two-experiment proposal. Its geological relevance
    is a curator inference combining regolith-profile usage with the Tontouta sampled-saprolite
    provenance. It must remain a component-level laboratory example. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000747
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Goal-specific enrichment gap; a scoped example does not establish
    comprehensive scientific coverage of the habitat.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T223926Z-regolith-two-experimental-contexts-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F5
  issue_key: envo-01000747-interface-inoculum-assay-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: The regolith-inoculum experiment is not represented
  description: 'Historical finding: The second six-node, five-edge private graph is
    supported as an inoculum-source example. Its habitat edge records sampling provenance;
    the experimental culture used fresh ground rock and a separate later acid assay.
    It remains unapplied and does not establish whole-layer weathering. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000747
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/regolith.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: Distinct goal-specific enrichment gap; repeated source placement
    is not an additional independent study.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T223926Z-regolith-two-experimental-contexts-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F6
  issue_key: gold-2e404ba6a0-definition-reference-mismatch
  category: provenance
  severity: major
  native_severity: major
  status: resolved
  certainty: confirmed
  title: Active habitat notes cite unrelated publications
  description: 'Historical finding: The exact decision and definition rows cite a
    medical PMID and an unrelated methods DOI as support for the glacier-cryoconite
    scope distinction. Neither provides that support. The invalid support can be withdrawn
    without asserting a replacement identity or merging owners. A validated private
    proposal now performs this withdrawal in the two exact rows, but it is unapplied
    and the finding remains open. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.2e404ba6a0
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative curation or source input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative curation or source input
  rule_id: docs/CURATION.md; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Confirmed mismatch in the active bibliographic support, independent
    of the unresolved finer habitat boundary.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F7
  issue_key: gold-2e404ba6a0-genomic-eps-nitrogen-causal-overreach
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The combined causal chain exceeds the cited studies
  description: 'Historical finding: The maintained graph converts putative gene content
    and separate granulation or nitrogen observations into a common selective, expression
    and catalytic chain. In particular, genomic EPS annotations do not establish their
    expression; EPS staining does not isolate EPS mediation; and no inspected evidence
    connects these EPS genes to the asserted nitrogen-cycling effect. This finding
    does not reject the individual observed phenomena. Applied assessment: This owner
    receives two citation-note repairs only; its unsupported combined mechanism remains
    unchanged.'
  target_ids:
  - habitatmech:GOLD.2e404ba6a0
  field_paths:
  - causal_graphs[cryoconite_phormidesmis_wzy_abc_eps_granulation_and_redox_stratified_n_cycling].description
  - causal_graphs[cryoconite_phormidesmis_wzy_abc_eps_granulation_and_redox_stratified_n_cycling].edges[mineral_and_redox_gradients_select_for_phormidesmis_and_n_cycling_guild]
  - causal_graphs[cryoconite_phormidesmis_wzy_abc_eps_granulation_and_redox_stratified_n_cycling].edges[cryoconite_guild_expresses_wzy_abc_eps_wps_and_n_cycling_genes]
  - causal_graphs[cryoconite_phormidesmis_wzy_abc_eps_granulation_and_redox_stratified_n_cycling].edges[eps_and_n_genes_catalyze_cryoconite_granulation_and_redox_n_cycling]
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Authoritative graph overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Causal relationships, mediator attribution and combined organism/condition
    scope exceed the selected primary evidence.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal
    finding_id: F2
- finding_id: F8
  issue_key: peatland-ontology-synonym-scope-inflation
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Five related or broad synonyms are emitted as exact
  description: 'Historical finding: Current ENVO types bog, morass, muskeg and peat
    bog as related and wetland as broad. The record emits all five as exact. Two guarded
    corrections pass native projection; the other three overlap PREGO related entries
    and need a non-lossy representation. Do not weaken guards or overwrite PREGO provenance
    to force the full correction. Applied assessment: Bog and wetland are corrected,
    but three overlapping ENVO/PREGO contributions remain unresolved.'
  target_ids:
  - ENVO:00000044
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record/source/text scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Fail-closed collision validation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym representation and native generation
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T230221Z-peatland-locators-and-synonym-proposal
    finding_id: F1
- finding_id: F9
  issue_key: peatland-salt-response-figure-panel-locators
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Two evidence notes cite nonexistent Figure 2 panels
  description: 'Historical finding: Brauer 2011 Figure 2 is a single dual-axis plot.
    Two salt-response notes call it Figure 2A and Figure 2B. Replace those locators
    with Figure 2 and the corresponding axis without changing the supported response
    claims. Applied assessment: The inspected applied records and authoritative inputs
    now contain the exact reviewed correction or bounded graph example. Preserve the
    source-specific assay, compartment, replication and causal-inference limits; the
    rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000044
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Two exact salt-response evidence notes
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T230221Z-peatland-locators-and-synonym-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F10
  issue_key: envo-00000546-bounded-molybdate-assay-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: The bounded lake-sediment experiment is not represented
  description: 'Historical finding: The reviewed two-node, one-edge candidate remains
    private. Integration must retain the exact sediment preparation, intervention
    range and methane-production rate; adding it would not establish all mechanisms
    of the habitat. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000546
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lake_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap; no schema or habitat-identity
    failure is asserted.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T225221Z-lake-sediment-source-resolved-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F11
  issue_key: tropical-e-kaolinite-leachate-response-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: The selected derived-material response is not represented
  description: 'Historical finding: The current owner has no overlay for the inspected
    Peat DOM kaolinite contrast. A private candidate preserves its calcined preparation
    and relative-assay endpoint. This is a bounded enrichment opportunity, not a schema
    defect or a finding that all E-horizon biology is understood. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.cd2c75c5f4
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/e_horizon_subsurface__32c31b7b.yaml
    role: Applied authoritative causal overlay and append-only graph events
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P7
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing supported enrichment; no unsupported
    current causal edge is alleged.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T231314Z-tropical-e-kaolinite-leachate-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F12
  issue_key: sandy-sediment-flow-oxygen-response-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: The supported reactor flow response is not represented
  description: 'Historical finding: The maintained record has no causal overlay for
    the inspected flow intervention. The private proposal preserves material provenance,
    the experimental unit and the measured oxygen endpoint. This is a bounded enrichment
    opportunity under the active goal, not a schema violation or evidence of complete
    sediment biology. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000118
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P8
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific, non-blocking supported enrichment; no unsupported
    existing causal edge is alleged.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T232922Z-sandy-sediment-flow-response-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F13
  issue_key: stream-sediment-glucose-assay-responses-unrepresented
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:00002127
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  title: Supported laboratory glucose responses are not represented
  description: 'Historical finding: The current stream-sediment owner has no graph
    for the selected nitrification and oxygen-consumption experiments. The figure-checked
    private candidate supplies a bounded five-node, four-edge representation without
    adding an ammonium-competition mediator. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Non-blocking goal-specific enrichment supported by an inspected
    primary experiment; no unsupported existing causal edge is alleged.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261212T234606Z-stream-sediment-glucose-assays-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F14
  issue_key: envo-01001004-groundwater-measured-endpoint-types
  category: graph
  severity: minor
  status: resolved
  certainty: confirmed
  target_ids:
  - ENVO:01001004
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.edges.predicate
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P43
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/groundwater.yaml
    role: Authoritative groundwater endpoint types and assay representation
  - repository: CultureBotAI/HabitatMech
    path: tests/test_stage2_causal_graph_curation.py
    role: Existing regression expectations for the curated endpoint predicate
  title: Measured groundwater endpoints use exposure and community types
  description: 'Historical finding: The uranium-concentration node uses ENVIRONMENTAL_FACTOR
    and the Geobacteraceae clone-fraction node uses COMMUNITY. The validated private
    correction uses ENVIRONMENTAL_PARAMETER and an explicit EXPERIMENTAL_FACTOR assay
    with a clone-fraction predicate. Apply the matching existing-test change in the
    same later batch. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  rule_id: CausalNodeTypeEnum; .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded representation mismatch. Existing response directions
    and source support are retained; no source citation or field-effect rejection
    is asserted.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T044056Z-thirteen-material-owners-applied-followup
    finding_id: F14
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F15
  issue_key: gold-b220a9866e-bounded-microbial-causal-evidence-gap
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported pasture O-horizon nitrogen responses remain unrepresented
  description: 'Historical finding: New primary evidence matches both pasture use
    and the O horizon and supports two measured treatment responses. The four-node,
    three-edge candidate is validated privately but has not been applied. The enrichment
    finding therefore remains open with a narrower remaining action. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.b220a9866e
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/o_horizen_organic_layer.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Continue the existing goal-specific enrichment issue; evidence
    availability has improved while maintained implementation remains absent.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T002104Z-pasture-o-grazing-nitrogen-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F16
  issue_key: silty-intertidal-sediment-stock-nitrogen-responses-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: Supported prepared-sediment responses are unrepresented
  description: 'Historical finding: Neither maintained owner has a causal overlay.
    The inspected intervention supports two bounded endpoint contrasts in one source
    experiment, and the private proposals preserve those limits. This is a goal-specific
    enrichment opportunity, not a claim that either existing record violates the schema
    or that all relevant sediment biology is now known. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silty_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P12
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Non-blocking enrichment supported for exactly two owners;
    no unsupported existing causal graph is alleged.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F17
  issue_key: endolithic-rock-bundled-potential-as-active-mechanism
  category: evidence
  severity: major
  native_severity: major
  status: resolved
  certainty: confirmed
  title: The endolithic-rock graph overstates mixed evidence as one active mechanism
  description: 'Historical finding: Four existing edges combine distinct natural systems
    and laboratory cultures. Genomic potential is presented as expression and metabolic
    activity; presence/abundance is presented as experimental selection. Seven candidate
    placements replace the bundle with measured contrasts, but they remain unapplied.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rock_dwelling_endoliths.yaml
    role: Native causal overlay for endolithic rock environment
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P13
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T005832Z-endolithic-three-light-responses-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F18
  issue_key: halite-material-gold-context-parent-not-broader
  category: grounding
  severity: major
  native_severity: major
  status: resolved
  certainty: confirmed
  title: Halite material has an environmental-system context parent
  description: 'Historical finding: The source-derived parent is not a strictly broader
    material class. The native exclusion must use the minted GOLD source identifier
    and exact path, not the resolved ENVO child identifier. Applied assessment: The
    inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:03600066
  field_paths:
  - parent_habitats
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source-context parent exclusion
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P13
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T005832Z-endolithic-three-light-responses-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F19
  issue_key: halite-evaporite-measured-light-responses-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: resolved
  certainty: confirmed
  title: The two salt owners lack supported light-response examples
  description: 'Historical finding: The inspected halite preparations support radiocarbon-incorporation
    and pigment-ratio contrasts for two material/environment placements. These are
    bounded enrichment opportunities; neither placement proves a universal microbial
    mechanism or independent replication. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:03600066
  - habitatmech:GOLD.bef31e166b
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/halite.yaml
    role: Native causal overlay for halite
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/evaporite.yaml
    role: Native causal overlay for endolithic evaporite rock environment
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P13
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T005832Z-endolithic-three-light-responses-proposal
    finding_id: F3
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F20
  issue_key: endolithic-rock-ontology-identity-overlap-unresolved
  category: identity
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The curated rock environment overlaps an existing ENVO identity
  description: 'Historical finding: The two native definitions, an exact synonym and
    the local-scale GOLD triad expose an unresolved correspondence with ENVO:01000303.
    This confirms a reconciliation task, not a demonstrated instruction to merge.
    Both identities and their distinct source annotations remain unchanged. Applied
    assessment: Graph and contextual-parent repairs do not settle equivalence with
    ENVO:01000303.'
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  field_paths:
  - identifier
  - definition
  - synonyms
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-item grounding decision
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P13
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Existing overclaim or incorrect broader-parent relation is
    major; unapplied bounded enrichment and unresolved identity correspondence are
    minor.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T005832Z-endolithic-three-light-responses-proposal
    finding_id: F4
- finding_id: F21
  issue_key: gold-01c8f74327-definition-source-support
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Pyrite definition relies on unrelated and unverified citations
  description: 'Historical finding: The maintained decision and definition cite an
    unrelated hemolysin PMID and an AEM DOI unresolved by the checked Crossref route.
    The definition also makes guild support constitutive without evidence for every
    instance. Two privately projected row replacements correct the source support
    and limit the definition to the material; maintained inputs are still unchanged.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later source-locator
    correction points to Results 3.2 paragraph 26 without changing the assay response
    or source scope.'
  target_ids:
  - habitatmech:GOLD.01c8f74327
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P14
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: ITEM decision and evidence rationale for exact minted owner
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition, synonym and parent for exact minted owner
  rule_id: .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: One source-support repair spans the exact owner decision and
    definition rows; avoid separate duplicate findings for the same defective citation
    rationale.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T013529Z-pyrite-sediment-assay-and-citation-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later source-locator
    correction points to Results 3.2 paragraph 26 without changing the assay response
    or source scope. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14.
    This local disposition does not close an external issue.'
- finding_id: F22
  issue_key: gold-01c8f74327-supported-assay-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Two supported laboratory contrasts remain unrepresented
  description: 'Historical finding: The graphless owner has a source-matched nitrate-addition
    contrast and a separate sterilization contrast. A five-node, four-edge candidate
    is validated privately. This is a goal-specific enrichment opportunity, not a
    claim that an optional graph is schema-required or that all habitat mechanisms
    are known. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC. The later source-locator correction points to Results 3.2 paragraph 26 without
    changing the assay response or source scope.'
  target_ids:
  - habitatmech:GOLD.01c8f74327
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P14
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pyrite_containing.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Track the goal-specific graph addition separately from the
    existing unsupported definition and evidence.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T013529Z-pyrite-sediment-assay-and-citation-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later source-locator
    correction points to Results 3.2 paragraph 26 without changing the assay response
    or source scope. Exact application commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14.
    This local disposition does not close an external issue.'
- finding_id: F23
  issue_key: envo-00002182-supported-starch-assay-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Reported starch-treatment responses are not represented
  description: 'Historical finding: The record has no graph despite an inspected primary
    experiment supporting two qualitative aqueous endpoint contrasts. A four-node,
    three-edge native candidate is prepared, with the design and measurement limits
    retained. This is a goal-specific optional enrichment opportunity and remains
    open until maintained application and acceptance. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:00002182
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P15
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nitrobenzene_enriched_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal; retain evidence limitations without
    creating a separate unsupported gene or taxonomy repair.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F24
  issue_key: envo-00000217-supported-fumarole-drying-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported fumarole-soil drying response is not represented
  description: 'Historical finding: The maintained record is graphless. A three-node,
    two-edge private overlay represents one experimentally supported soil response
    with explicit material and assay limits. This is a goal-specific enrichment opportunity
    and stays open until maintained application and acceptance. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:00000217
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solfatara.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal; unresolved ecological breadth is
    not converted into unsupported taxon or gene repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T015217Z-solfatara-fumarole-soil-drying-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F25
  issue_key: coal-core-active-citation-repair
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Active evidence rationale contains unrelated or unestablished support
  description: 'Historical finding: The core decision and definition rationales cite
    unrelated PMID 20581832 and unverified definition support from the geochemistry-methods
    DOI. A directly inspected primary source supplies core collection context. Applied
    assessment: The inspected applied records and authoritative inputs now contain
    the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.e3e32db016
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P17
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition, genus and supporting rationale
  rule_id: docs/CURATION.md
  normalization_reason: One owner-scoped defect or enrichment; no repairs to neighboring
    coal records are implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T020251Z-coal-core-citations-parent-and-assay-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F26
  issue_key: coal-core-well-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: The well context is emitted as a superclass of coal material
  description: 'Historical finding: The exact GOLD source-path contribution creates
    a material-as-construction hierarchy error. Preserve the independently curated
    coal genus and exclude only the well context. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.e3e32db016
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P17
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path context-parent guard
  rule_id: docs/CURATION.md
  normalization_reason: One owner-scoped defect or enrichment; no repairs to neighboring
    coal records are implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T020251Z-coal-core-citations-parent-and-assay-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F27
  issue_key: coal-core-supported-microcosm-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported core-derived microcosm responses are absent
  description: 'Historical finding: One four-node, four-edge private graph preserves
    the material preparation and reports the two measured contrasts. This goal-specific
    enrichment remains unapplied; it does not resolve intact-core or field-mechanism
    coverage. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - habitatmech:GOLD.e3e32db016
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P17
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_core.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: docs/CURATION.md
  normalization_reason: One owner-scoped defect or enrichment; no repairs to neighboring
    coal records are implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T020251Z-coal-core-citations-parent-and-assay-proposal
    finding_id: F3
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F28
  issue_key: coal-well-active-citation-repair
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The active rationale lacks verified definition support
  description: 'Historical finding: Two owner rationale rows cite unrelated PMID 20581832
    and unestablished support from a coal-geochemistry methods DOI. Replace them with
    inspected well-site evidence. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.42259a4d7e
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Definition, genus and supporting rationale
  rule_id: docs/CURATION.md
  normalization_reason: Owner-scoped evidence/hierarchy defects are major; the bounded
    goal-specific graph enrichment is minor. No neighbor repair is implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T021326Z-coal-well-citations-parent-and-field-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F29
  issue_key: coal-well-deep-subsurface-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: The surrounding environment is emitted as a construction superclass
  description: 'Historical finding: The GOLD path contributes the deep-subsurface
    environmental system as a parent of the constructed well. Preserve the human-construction
    genus and exclude this exact location context. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.42259a4d7e
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-path context-parent guard
  rule_id: docs/CURATION.md
  normalization_reason: Owner-scoped evidence/hierarchy defects are major; the bounded
    goal-specific graph enrichment is minor. No neighbor repair is implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T021326Z-coal-well-citations-parent-and-field-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F30
  issue_key: coal-well-supported-field-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported bounded field-intervention example is absent
  description: 'Historical finding: The private four-node, three-edge graph retains
    one well per arm and measured methane/cell-count endpoints. The enrichment is
    not yet applied and does not prove sustained coal conversion. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.42259a4d7e
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P18
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coalbed_methane_well.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: docs/CURATION.md
  normalization_reason: Owner-scoped evidence/hierarchy defects are major; the bounded
    goal-specific graph enrichment is minor. No neighbor repair is implied.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T021326Z-coal-well-citations-parent-and-field-proposal
    finding_id: F3
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F31
  issue_key: envo-00000128-supported-permafrost-temperature-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported sampled-permafrost temperature response is not represented
  description: 'Historical finding: The maintained record is graphless. A private
    three-node, two-edge overlay represents a controlled laboratory response for one
    sampled core depth. This goal-specific enrichment stays open until maintained
    application and acceptance. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC.'
  target_ids:
  - ENVO:00000128
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P19
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal. Unavailable external taxonomy verification
    is not evidence that any source taxon is wrong and does not justify an invented
    repair.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T022921Z-dry-valley-permafrost-temperature-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F32
  issue_key: envo-00000262-supported-rainfall-soil-respiration-graph-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported rainfall effects on sampled-soil respiration are not represented
  description: 'Historical finding: The maintained record is graphless. A four-node,
    four-edge private overlay captures two experimentally supported contrasts while
    retaining laboratory measurement and field-sampling limits. This goal-specific
    enrichment remains open until maintained application and acceptance. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - ENVO:00000262
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/steppe.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Partial external name checks
    do not establish an incorrect taxon annotation or justify an unsupported repair.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T023746Z-steppe-rainfall-soil-respiration-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F33
  issue_key: envo-01000193-supported-cper-soil-carbon-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported CPER soil-carbon response is absent from the biome graph
  description: 'Historical finding: The maintained owner is graphless. The private
    three-node, two-edge proposal records the controlled CO2 contrast with its regional
    applicability and isotope-estimation limits. This goal-specific enrichment remains
    open until maintained application and acceptance. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:01000193
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P21
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded causal enrichment; upstream blanks and incomplete
    external taxonomy do not justify inventing a definition, taxon label or annotation
    repair.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T024929Z-temperate-grassland-cper-carbon-response-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F34
  issue_key: envo-01000177-supported-cper-soil-carbon-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported CPER soil-carbon response is absent from the grassland-biome
    graph
  description: 'Historical finding: The maintained owner is graphless. The private
    three-node, two-edge proposal records the controlled CO2 contrast with its regional
    applicability and isotope-estimation limits. This goal-specific enrichment remains
    open until maintained application and acceptance. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:01000177
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P22
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One separately scoped causal enrichment. An upstream blank
    taxon label and incomplete external audit do not justify an invented annotation
    repair or broader biome claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T025518Z-grassland-biome-cper-carbon-response-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F35
  issue_key: envo-01000202-supported-ah-chloromethane-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported Ah-soil chloromethane response is absent from the broadleaf-biome
    graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,
    three-edge proposal records the local KCN contrast with its compartment and measurement
    limits. This enrichment remains open until maintained application and acceptance.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000202
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P23
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. An upstream blank taxon label
    and incomplete external audit do not justify an invented annotation repair or
    universal biome claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T030239Z-temperate-broadleaf-chloromethane-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F36
  issue_key: envo-01000174-supported-ah-chloromethane-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: A supported Ah-soil chloromethane response is absent from the forest-biome
    graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,
    three-edge proposal records the local KCN contrast with its compartment and measurement
    limits. This enrichment remains open until maintained application and acceptance.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000174
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P24
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. The source taxon list and incomplete
    external audit do not justify a taxon-specific pathway or universal biome claim.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T030731Z-forest-biome-chloromethane-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F37
  issue_key: envo-01000196-supported-pine-humus-salt-responses-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported pine-humus salt responses are absent from the coniferous-biome
    graph
  description: 'Historical finding: The maintained owner is graphless. A private five-node,
    four-edge proposal preserves a controlled compound comparison and two separate
    measured outcomes. This enrichment remains open until maintained application and
    acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000196
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P25
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coniferous_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. The existing source associations
    and blank label do not justify invented taxonomic repairs or protein-specific
    pathways.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T031151Z-coniferous-biome-pine-humus-salt-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F38
  issue_key: envo-01000200-supported-glucose-regimen-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: The supported glucose-regimen response is absent from the tropical broadleaf
    biome graph
  description: 'Historical finding: The maintained owner is graphless. A four-node,
    three-edge private proposal preserves the controlled delivery comparison and its
    estimated respiratory outcome, with a separate soil compartment and explicit regional
    scope. The enrichment remains open until maintained application and acceptance.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000200
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P26
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Native association rows do not
    justify unsupported taxonomic repairs or an inferred biochemical pathway.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F39
  issue_key: envo-01000228-supported-litter-contrast-carbon-responses-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported litter-contrast carbon responses are absent from the tropical moist
    forest graph
  description: 'Historical finding: The maintained owner is graphless. A five-node,
    four-edge private proposal preserves the addition-versus-removal comparison and
    its two measured carbon outcomes, with a separate soil compartment and explicit
    regional scope. The enrichment remains open until maintained application and acceptance.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000228
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P27
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_moist_broadleaf_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Correlated measurements and
    native taxon associations do not establish molecular mediators or justify speculative
    taxonomic repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T033914Z-tropical-moist-litter-contrast-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F40
  issue_key: envo-01000199-supported-spring-glucosidase-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported spring enzyme-assay response is absent from the Mediterranean forest
    graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,
    three-edge candidate preserves the complete field intervention and its measured
    spring upper-soil response. The enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000199
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P28
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mediterranean_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Other enzyme results and native
    taxon associations do not justify speculative mediation or taxonomic repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T034737Z-mediterranean-spring-glucosidase-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F41
  issue_key: envo-01000211-supported-warming-lipid-responses-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported warming-associated lipid responses are absent from the temperate
    coniferous graph
  description: 'Historical finding: The maintained owner is graphless. A private six-node,
    five-edge candidate preserves the complete field treatment and three separately
    measured lipid endpoints. The enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000211
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P29
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_coniferous_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped causal enrichment. Biomarker interpretations and
    native taxon associations do not justify speculative molecular mediators or taxonomic
    repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T035700Z-temperate-coniferous-lipid-response-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F42
  issue_key: envo-01000198-supported-nitrogen-enzyme-ratio-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported nitrogen-associated enzyme-ratio response is absent from the mixed
    forest graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,three-edge
    candidate preserves the complete N50-versus-CK comparison and measured BG/ACP
    ratio at each sampled depth. The enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000198
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P30
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mixed_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded causal enrichment; the evidence does not justify
    speculative molecular or nutrient-limitation mediators or unrelated taxonomy repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T040546Z-mixed-forest-nitrogen-enzyme-ratio-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F43
  issue_key: envo-01000212-supported-nitrogen-enzyme-ratio-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported nitrogen-associated enzyme-ratio response is absent from the temperate
    mixed forest graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,
    three-edge candidate preserves the complete N50-versus-CK comparison and measured
    BG/ACP ratio at each sampled depth. The enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000212
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P31
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_mixed_forest_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded causal enrichment; the evidence does not justify
    speculative molecular or nutrient-limitation mediators or unrelated taxonomy repairs.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F44
  issue_key: envo-01000245-supported-tillage-potential-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported tillage response is absent from the cropland biome graph
  description: 'Historical finding: The maintained owner is graphless. A private four-node,
    three-edge candidate preserves the NT-versus-NN field comparison and surface-soil
    potential nitrite oxidation endpoint. Enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000245
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P32
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cropland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment with explicit biome and assay limits;
    molecular mediation and unrelated taxonomic repairs are not supported by this
    assessment.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T042149Z-cropland-tillage-potential-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F45
  issue_key: envo-01000181-supported-maternal-cohort-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported maternal-cohort response is absent from the mangrove biome graph
  description: 'Historical finding: The native owner is graphless. A private four-node,
    three-edge candidate represents a randomized planting comparison and its bounded
    soil community fingerprint response. Enrichment remains open until native application
    and acceptance. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:01000181
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P33
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mangrove_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment; no isolated genetic, molecular or
    biogeochemical mechanism is established.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T043521Z-mangrove-maternal-cohort-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F46
  issue_key: envo-01000192-supported-incubation-temperature-response-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported incubation-temperature response is missing from the tropical grassland
    graph
  description: 'Historical finding: The graphless native owner lacks this evidence-backed
    local example. A private four-node, three-edge candidate is validated but unapplied.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:01000192
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P34
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_grassland_biome.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One bounded enrichment, without promoting general biome coverage
    or an unmeasured molecular mechanism.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T050935Z-tropical-grassland-temperature-co2-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F47
  issue_key: envo-00000384-rainfall-assay-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported rainfall-assay example is missing
  description: 'Historical finding: The validated private graph remains unapplied.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:00000384
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P35
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/river_bed.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053258Z-river-bed-rainfall-assay-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F48
  issue_key: envo-00000384-watercourse-synonym-scope
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Imported exact synonym overstates equivalence
  description: 'Historical finding: ''watercourse'' has BROAD_SYNONYM in the inspected
    original ENVO release. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000384
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P35
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053258Z-river-bed-rainfall-assay-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F49
  issue_key: envo-00000383-rainfall-assay-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported rainfall-assay example is missing
  description: 'Historical finding: The validated private graph remains unapplied.
    Applied assessment: The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC.'
  target_ids:
  - ENVO:00000383
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_bed.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053311Z-stream-bed-rainfall-assay-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F50
  issue_key: envo-00000383-stream-channel-synonym-scope
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Imported exact synonym overstates equivalence
  description: 'Historical finding: ''stream channel'' has RELATED_SYNONYM in the
    inspected original ENVO release. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC.'
  target_ids:
  - ENVO:00000383
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053311Z-stream-bed-rainfall-assay-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F51
  issue_key: envo-00000383-dry-stream-bed-source-collision
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Dry-stream-bed synonym remains incorrectly exact
  description: 'Historical finding: A native probe rejects the correction because
    multiple source annotations share the spelling; no guard was bypassed. Applied
    assessment: The dry-bed source collision is outside the single stream-channel
    annotation correction.'
  target_ids:
  - ENVO:00000383
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053311Z-stream-bed-rainfall-assay-proposal
    finding_id: F3
- finding_id: F52
  issue_key: envo-00000383-submerged-parent-temporal-scope
  category: grounding
  severity: major
  status: open
  certainty: provisional
  title: Submerged-parent applicability to dry beds needs adjudication
  description: 'Historical finding: A strict broader-parent reading may conflict with
    the documented dry-bed subtype. No unsupported parent replacement is proposed.
    Applied assessment: No ontology-parent temporal adjudication or replacement is
    proposed.'
  target_ids:
  - ENVO:00000383
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P36
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Retained upstream ENVO hierarchy; an upstream/source correction requires
      a separate reviewed change
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T053311Z-stream-bed-rainfall-assay-proposal
    finding_id: F4
- finding_id: F53
  issue_key: habitatmech-gold.5e356e8cab-culture-ammonia-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported culture example is missing
  description: 'Historical finding: The source-backed graph is privately validated
    but absent from the maintained record. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P37
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floor_sediment.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F54
  issue_key: habitatmech-gold.5e356e8cab-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Definition bibliography identifies unrelated studies
  description: 'Historical finding: Replace the mismatched references and unsupported
    origin enumeration through the decision and definition inputs. Applied assessment:
    The inspected applied records and authoritative inputs now contain the exact reviewed
    correction or bounded graph example. Preserve the source-specific assay, compartment,
    replication and causal-inference limits; the rendered products have been inspected
    and the committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P37
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F55
  issue_key: habitatmech-gold.5e356e8cab-cave-context-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Cave location is incorrectly represented as a broader material
  description: 'Historical finding: The exact GOLD parent contribution is contextual;
    the independent sediment genus remains valid. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P37
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
    finding_id: F3
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F56
  issue_key: habitatmech-gold.5e356e8cab-floor-unspecific-exact-synonym
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Exact synonym omits the defining floor restriction
  description: 'Historical finding: Remove the authored floor-unspecific exact alias
    without changing raw source labels. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - habitatmech:GOLD.5e356e8cab
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P37
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native rubric. Private projections do
    not resolve maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal
    finding_id: F4
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F57
  issue_key: envo-00000196-residue-co2-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported local response graph is missing
  description: 'Historical finding: A scoped laboratory example is privately validated
    but absent from the maintained record. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:00000196
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P38
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_flat.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T060718Z-alkaline-flat-residue-co2-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F58
  issue_key: envo-00000196-chott-synonym-scope
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Chott is incorrectly typed as exact
  description: 'Historical finding: Apply the guarded RELATED correction with its
    native history. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000196
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P38
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T060718Z-alkaline-flat-residue-co2-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F59
  issue_key: envo-00000196-overlapping-source-synonym-scopes
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Three ENVO synonym scopes remain incorrect
  description: 'Historical finding: Kavir, playa and salina require a source-preserving
    resolution. Current native guards reject their overlapping PREGO contributions;
    do not bypass the guard. Applied assessment: Only chott is corrected; kavir, playa
    and salina source collisions remain.'
  target_ids:
  - ENVO:00000196
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P38
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T060718Z-alkaline-flat-residue-co2-proposal
    finding_id: F3
- finding_id: F60
  issue_key: envo-00000183-namib-hydration-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported hydration graph is missing
  description: 'Historical finding: The source-backed graph is privately validated
    but absent from the maintained record. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:00000183
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P39
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stony_desert.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T061453Z-stony-desert-namib-hydration-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F61
  issue_key: envo-00000183-desert-synonym-scope
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Generic desert synonym is incorrectly exact
  description: 'Historical finding: Restore the BROAD scope through the reviewed native
    annotation row. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000183
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P39
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T061453Z-stony-desert-namib-hydration-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F62
  issue_key: habitatmech-gold.08b797ed27-moisture-co2-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported water-addition example is missing
  description: 'Historical finding: The source-backed graph passes private focused
    validation but is absent from the maintained record. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC. The later category correction places the same
    record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed
    graph, material genus and provenance.'
  target_ids:
  - habitatmech:GOLD.08b797ed27
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P40
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/nest_dump.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later category
    correction places the same record at data/habitats/host_associated/nest_dump.yaml
    and preserves its reviewed graph, material genus and provenance. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F63
  issue_key: habitatmech-gold.08b797ed27-unrelated-definition-citations
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Definition bibliography identifies unrelated papers
  description: 'Historical finding: Replace the former PMID/DOI pair and simplify
    the unsupported required waste composition. Applied assessment: The inspected
    applied records and authoritative inputs now contain the exact reviewed correction
    or bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC. The later category correction places the same
    record at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed
    graph, material genus and provenance.'
  target_ids:
  - habitatmech:GOLD.08b797ed27
  field_paths:
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P40
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Item identity decision and supporting citations
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later category
    correction places the same record at data/habitats/host_associated/nest_dump.yaml
    and preserves its reviewed graph, material genus and provenance. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F64
  issue_key: habitatmech-gold.08b797ed27-whole-nest-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Whole nest is incorrectly treated as a broader refuse habitat
  description: 'Historical finding: Repair the genus and exclude the exact GOLD whole-nest
    context contribution. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC. The later category correction places the same record at data/habitats/host_associated/nest_dump.yaml
    and preserves its reviewed graph, material genus and provenance.'
  target_ids:
  - habitatmech:GOLD.08b797ed27
  field_paths:
  - parent_habitats
  - definition
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P40
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-path context-parent exclusions
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal
    finding_id: F3
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later category
    correction places the same record at data/habitats/host_associated/nest_dump.yaml
    and preserves its reviewed graph, material genus and provenance. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F65
  issue_key: habitatmech-gold.08b797ed27-ant-only-exact-synonym
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Ant-only synonym is narrower than the owner
  description: 'Historical finding: Remove the ant-only authored exact alias without
    altering the broad source concept. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC. The later category correction places the same record
    at data/habitats/host_associated/nest_dump.yaml and preserves its reviewed graph,
    material genus and provenance.'
  target_ids:
  - habitatmech:GOLD.08b797ed27
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P40
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authored definition, synonym and genus
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal
    finding_id: F4
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. The later category
    correction places the same record at data/habitats/host_associated/nest_dump.yaml
    and preserves its reviewed graph, material genus and provenance. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F66
  issue_key: envo-00000173-field-substrate-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported field-substrate example is missing
  description: 'Historical finding: The native private graph is validated but absent
    from the maintained record. Applied assessment: The inspected applied records
    and authoritative inputs now contain the exact reviewed correction or bounded
    graph example. Preserve the source-specific assay, compartment, replication and
    causal-inference limits; the rendered products have been inspected and the committed
    batch has passed full QC.'
  target_ids:
  - ENVO:00000173
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P41
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/rocky_desert.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric. Private projections do not resolve
    maintained findings; the taxon finding concerns missing inspected provenance only.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T064952Z-rocky-desert-substrate-community-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F67
  issue_key: envo-00000173-desert-synonym-scope
  category: consistency
  severity: major
  status: resolved
  certainty: confirmed
  title: Generic desert synonym is incorrectly exact
  description: 'Historical finding: Restore the original BROAD scope through the exact
    native correction row. Applied assessment: The inspected applied records and authoritative
    inputs now contain the exact reviewed correction or bounded graph example. Preserve
    the source-specific assay, compartment, replication and causal-inference limits;
    the rendered products have been inspected and the committed batch has passed full
    QC.'
  target_ids:
  - ENVO:00000173
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P41
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded imported synonym scope correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric. Private projections do not resolve
    maintained findings; the taxon finding concerns missing inspected provenance only.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T064952Z-rocky-desert-substrate-community-proposal
    finding_id: F2
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F68
  issue_key: envo-00000173-imported-taxon-provenance-unverified
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Imported taxon habitat provenance remains unverified
  description: 'Historical finding: Inspect the original PREGO isolate/genome annotation
    supporting rock-pavement occurrence; the available type-strain abstract describes
    a hot spring in Black Rock Desert. The confirmed finding is the evidence gap,
    not proven invalid occurrence. Applied assessment: The graph and desert synonym
    correction do not verify original PREGO occurrence.'
  target_ids:
  - ENVO:00000173
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P41
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric. Private projections do not resolve
    maintained findings; the taxon finding concerns missing inspected provenance only.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T064952Z-rocky-desert-substrate-community-proposal
    finding_id: F3
- finding_id: F69
  issue_key: envo-00000086-namib-hydration-example-missing
  category: completeness
  severity: minor
  status: resolved
  certainty: confirmed
  title: Supported hydration graph is missing
  description: 'Historical finding: The source-backed graph is privately validated
    but absent from the maintained record. Applied assessment: The inspected applied
    records and authoritative inputs now contain the exact reviewed correction or
    bounded graph example. Preserve the source-specific assay, compartment, replication
    and causal-inference limits; the rendered products have been inspected and the
    committed batch has passed full QC.'
  target_ids:
  - ENVO:00000086
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P42
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plain.yaml
    role: Applied authoritative causal overlay and append-only graph events
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T072603Z-plain-namib-hydration-proposal
    finding_id: F1
  disposition_reason: 'The inspected applied records and authoritative inputs now
    contain the exact reviewed correction or bounded graph example. Preserve the source-specific
    assay, compartment, replication and causal-inference limits; the rendered products
    have been inspected and the committed batch has passed full QC. Exact application
    commit: 4d595cc345b60c83bbb6362ab221bf91c5264a14. This local disposition does
    not close an external issue.'
- finding_id: F70
  issue_key: envo-00000086-flattened-ontology-synonym-scopes
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Three related ENVO synonyms are represented as exact
  description: 'Historical finding: The inspected original types interfluve, llanos
    and outwash plain as RELATED. A guarded interfluve correction is ready but unapplied.
    The other two names also carry PREGO related annotations; their correction requires
    preserving both sources rather than overwriting one. This major finding remains
    open after the bounded singleton repair until all three scopes are resolved. Applied
    assessment: Only interfluve is corrected; llanos and outwash plain source collisions
    remain.'
  target_ids:
  - ENVO:00000086
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P42
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private preparation does not resolve
    maintained findings.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T072603Z-plain-namib-hydration-proposal
    finding_id: F2
- finding_id: F71
  issue_key: envo-00000086-prego-unlabeled-association-provenance
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Two ranked associations retain missing scientific labels
  description: 'Historical finding: Ranks 8 and 17 retain taxids 104660 and 328552
    without source labels. Original sample roles have not been inspected. Preserve
    the attributed observations without asserting characteristic presence, deleting
    them, or assigning them as the experimental hydrogen-uptake actors. Applied assessment:
    No new labels or original sample-role evidence is supplied for the two associations.'
  target_ids:
  - ENVO:00000086
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  - E9
  - E11
  - P42
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen source associations; trace original provenance and use a supported
      native correction surface
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Bounded source-provenance and label gap; the record habitat
    identity and independent experimental comparison are not rejected.
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261213T072603Z-plain-namib-hydration-proposal
    finding_id: F3
actions:
- action_id: ACT1
  description: 'Address the remaining finding: No taxon-label or original association-role
    correction is in this application.'
  finding_ids:
  - F3
  target_ids:
  - ENVO:00002045
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen PREGO association provenance; resolve through an authoritative guarded
      curation route
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT2
  description: 'Address the remaining finding: This owner receives two citation-note
    repairs only; its unsupported combined mechanism remains unchanged.'
  finding_ids:
  - F7
  target_ids:
  - habitatmech:GOLD.2e404ba6a0
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/cryoconite.yaml
    role: Authoritative graph overlay
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT3
  description: 'Address the remaining finding: Bog and wetland are corrected, but
    three overlapping ENVO/PREGO contributions remain unresolved.'
  finding_ids:
  - F8
  target_ids:
  - ENVO:00000044
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record/source/text scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Fail-closed collision validation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym representation and native generation
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT4
  description: 'Address the remaining finding: Graph and contextual-parent repairs
    do not settle equivalence with ENVO:01000303.'
  finding_ids:
  - F20
  target_ids:
  - habitatmech:GOLD.9de4a94da3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Source-item grounding decision
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT5
  description: 'Address the remaining finding: The dry-bed source collision is outside
    the single stream-channel annotation correction.'
  finding_ids:
  - F51
  target_ids:
  - ENVO:00000383
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT6
  description: 'Address the remaining finding: No ontology-parent temporal adjudication
    or replacement is proposed.'
  finding_ids:
  - F52
  target_ids:
  - ENVO:00000383
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Retained upstream ENVO hierarchy; an upstream/source correction requires
      a separate reviewed change
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT7
  description: 'Address the remaining finding: Only chott is corrected; kavir, playa
    and salina source collisions remain.'
  finding_ids:
  - F59
  target_ids:
  - ENVO:00000196
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT8
  description: 'Address the remaining finding: The graph and desert synonym correction
    do not verify original PREGO occurrence.'
  finding_ids:
  - F68
  target_ids:
  - ENVO:00000173
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT9
  description: 'Address the remaining finding: Only interfluve is corrected; llanos
    and outwash plain source collisions remain.'
  finding_ids:
  - F70
  target_ids:
  - ENVO:00000086
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym correction
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
- action_id: ACT10
  description: 'Address the remaining finding: No new labels or original sample-role
    evidence is supplied for the two associations.'
  finding_ids:
  - F71
  target_ids:
  - ENVO:00000086
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen source associations; trace original provenance and use a supported
      native correction surface
  acceptance_checks:
  - Inspect exact source, authoritative identity or experimental evidence for the
    unresolved claim.
  - Retain source attribution, assertion units, stable record identity and predecessor
    finding continuity.
  - Apply justified edits through maintained inputs; regenerate and inspect complete
    affected records and pass the applicable native gates.
limitations:
- Same-agent partial follow-up; not independent review or exhaustive mechanism coverage.
- Predecessor source-access, figure, assay, replication and taxonomy limitations remain.
  Historical application-pending statements are superseded only for this exact committed
  batch.
- Shared studies across related habitat placements are not independent experiments.
  Biome, landform, horizon, material and sampled compartment identities remain distinct.
- Measured quantities and assay endpoints do not establish viable-cell abundance,
  in situ rates or an unmeasured causal mediator.
- 'Ten unresolved findings remain: anaerobic-sediment provenance, GOLD cryoconite
  mechanism overreach, peatland synonym collisions, endolithic identity overlap, two
  stream-bed boundary issues, alkaline-flat synonyms, rocky-desert occurrence provenance,
  and two plain synonym/association issues.'
- The strict evidence gate retains its prior exceptions. No technical pass validates
  all unquoted notes or native occurrence provenance.
- No source upload occurs in this follow-up. Explicitly local-only sources remain
  local; failed or pending publication is not described as shared.
- Six changed decision TSV rows contain valid empty terminal columns, alongside three
  earlier branch cases. Exact row/column checks retain these bytes without weakening
  whitespace policy.
- The unchanged page renderer omits full node descriptions. Rendered graph summaries
  and edge evidence pass propagation checks, while complete node-specific context
  remains in YAML; no full-node-prose HTML propagation is claimed.
- The failed original full QC is retained and superseded for acceptance only by the
  new complete successful gate on the corrected clean commit. Prior checks remain
  attributed to their actual stage.
- No external issue closure, merge, branch push, independent visual-layout assessment
  or wider-goal completion is asserted.
links:
- reviews/structured/20261212T221647Z-assay-node-types-nine-scoped-proposals/review.yaml
- reviews/structured/20261212T213104Z-anaerobic-sediment-iron-assay-proposal/review.yaml
- reviews/structured/20261212T223926Z-regolith-two-experimental-contexts-proposal/review.yaml
- reviews/structured/20261212T220154Z-glacier-cryoconite-citation-withdrawal-proposal/review.yaml
- reviews/structured/20261212T230221Z-peatland-locators-and-synonym-proposal/review.yaml
- reviews/structured/20261212T225221Z-lake-sediment-source-resolved-proposal/review.yaml
- reviews/structured/20261212T231314Z-tropical-e-kaolinite-leachate-proposal/review.yaml
- reviews/structured/20261212T232922Z-sandy-sediment-flow-response-proposal/review.yaml
- reviews/structured/20261212T234606Z-stream-sediment-glucose-assays-proposal/review.yaml
- reviews/structured/20261213T000719Z-groundwater-endpoint-representation-proposal/review.yaml
- reviews/structured/20261213T002104Z-pasture-o-grazing-nitrogen-proposal/review.yaml
- reviews/structured/20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal/review.yaml
- reviews/structured/20261213T005832Z-endolithic-three-light-responses-proposal/review.yaml
- reviews/structured/20261213T013529Z-pyrite-sediment-assay-and-citation-proposal/review.yaml
- reviews/structured/20261213T014302Z-nitrobenzene-sediment-starch-assay-proposal/review.yaml
- reviews/structured/20261213T015217Z-solfatara-fumarole-soil-drying-proposal/review.yaml
- reviews/structured/20261213T020251Z-coal-core-citations-parent-and-assay-proposal/review.yaml
- reviews/structured/20261213T021326Z-coal-well-citations-parent-and-field-proposal/review.yaml
- reviews/structured/20261213T022921Z-dry-valley-permafrost-temperature-proposal/review.yaml
- reviews/structured/20261213T023746Z-steppe-rainfall-soil-respiration-proposal/review.yaml
- reviews/structured/20261213T024929Z-temperate-grassland-cper-carbon-response-proposal/review.yaml
- reviews/structured/20261213T025518Z-grassland-biome-cper-carbon-response-proposal/review.yaml
- reviews/structured/20261213T030239Z-temperate-broadleaf-chloromethane-proposal/review.yaml
- reviews/structured/20261213T030731Z-forest-biome-chloromethane-proposal/review.yaml
- reviews/structured/20261213T031151Z-coniferous-biome-pine-humus-salt-proposal/review.yaml
- reviews/structured/20261213T032646Z-tropical-broadleaf-glucose-regimen-proposal/review.yaml
- reviews/structured/20261213T033914Z-tropical-moist-litter-contrast-proposal/review.yaml
- reviews/structured/20261213T034737Z-mediterranean-spring-glucosidase-proposal/review.yaml
- reviews/structured/20261213T035700Z-temperate-coniferous-lipid-response-proposal/review.yaml
- reviews/structured/20261213T040546Z-mixed-forest-nitrogen-enzyme-ratio-proposal/review.yaml
- reviews/structured/20261213T041252Z-temperate-mixed-nitrogen-enzyme-ratio-proposal/review.yaml
- reviews/structured/20261213T042149Z-cropland-tillage-potential-proposal/review.yaml
- reviews/structured/20261213T043521Z-mangrove-maternal-cohort-proposal/review.yaml
- reviews/structured/20261213T050935Z-tropical-grassland-temperature-co2-proposal/review.yaml
- reviews/structured/20261213T053258Z-river-bed-rainfall-assay-proposal/review.yaml
- reviews/structured/20261213T053311Z-stream-bed-rainfall-assay-proposal/review.yaml
- reviews/structured/20261213T055305Z-cave-floor-sediment-culture-and-identity-proposal/review.yaml
- reviews/structured/20261213T060718Z-alkaline-flat-residue-co2-proposal/review.yaml
- reviews/structured/20261213T061453Z-stony-desert-namib-hydration-proposal/review.yaml
- reviews/structured/20261213T063743Z-nest-dump-moisture-co2-and-identity-proposal/review.yaml
- reviews/structured/20261213T064952Z-rocky-desert-substrate-community-proposal/review.yaml
- reviews/structured/20261213T072603Z-plain-namib-hydration-proposal/review.yaml
- reviews/structured/20261213T044056Z-thirteen-material-owners-applied-followup/review.yaml
```
