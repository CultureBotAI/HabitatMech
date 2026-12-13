from __future__ import annotations

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
CAUSAL_GRAPHS_DIR = REPO_ROOT / "curation" / "causal_graphs"


def test_groundwater_causal_graph_overlay_is_present_and_grounded():
    overlay_path = CAUSAL_GRAPHS_DIR / "groundwater.yaml"
    assert overlay_path.exists()
    doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
    assert doc["identifier"] == "ENVO:01001004"
    graphs = doc["causal_graphs"]
    assert len(graphs) == 1
    graph = graphs[0]
    assert graph["graph_id"] == "groundwater_rifle_acetate_initial_field_response"
    nodes = {n["node_id"]: n for n in graph["nodes"]}
    treatment = "rifle_groundwater_acetate_injection"
    assert nodes[treatment]["node_type"] == "EXPERIMENTAL_FACTOR"
    assert nodes["rifle_groundwater_early_dissolved_uranium"]["node_type"] == "ENVIRONMENTAL_PARAMETER"
    assert (
        nodes["rifle_groundwater_early_geobacteraceae_dna_fraction"]["node_type"]
        == "EXPERIMENTAL_FACTOR"
    )
    assert set(nodes) == {
        treatment,
        "rifle_groundwater_early_dissolved_uranium",
        "rifle_groundwater_early_geobacteraceae_dna_fraction",
    }
    # The field intervention has parallel measured endpoints, not an isolated
    # microbial mechanism connecting community composition to uranium removal.
    assert {
        (edge["subject"], edge["predicate"], edge["object"])
        for edge in graph["edges"]
    } == {
        (treatment, "decreases", "rifle_groundwater_early_dissolved_uranium"),
        (
            treatment,
            "increases_geobacteraceae_clone_fraction_measured_by",
            "rifle_groundwater_early_geobacteraceae_dna_fraction",
        ),
    }
    refs = {
        ev["reference"]
        for edge in graph["edges"]
        for ev in edge.get("evidence", [])
    }
    assert refs == {"PMID:14532040"}
    for edge in graph["edges"]:
        assert edge["evidence"]
        for evidence in edge["evidence"]:
            assert evidence["evidence_source"] == "FIELD_STUDY"
            assert evidence["supports"] == "SUPPORT"


def test_forested_area_stursova_edges_use_fems_doi_not_schneider_pmid():
    overlay_path = CAUSAL_GRAPHS_DIR / "forested_area.yaml"
    doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
    edges = {
        edge["edge_id"]: edge
        for edge in doc["causal_graphs"][0]["edges"]
    }
    for edge_id in (
        "forested_area_litter_cellulose_carbon_reaches_co2",
        "forested_area_litter_cellulose_carbon_reaches_fungal_dna",
        "forested_area_litter_cellulose_carbon_reaches_bacterial_dna",
        "forested_area_organic_soil_cellulose_carbon_reaches_co2",
        "forested_area_organic_soil_cellulose_carbon_reaches_fungal_dna",
        "forested_area_organic_soil_cellulose_carbon_reaches_bacterial_dna",
    ):
        refs = [ev["reference"] for ev in edges[edge_id]["evidence"]]
        assert "PMID:22402400" not in refs
        assert "DOI:10.1111/j.1574-6941.2012.01343.x" in refs


def test_all_18_previously_single_event_overlays_record_revision_history():
    revised_slugs = [
        "agricultural_soil",
        "aquatic_biome",
        "forest_soil",
        "forested_area",
        "fungi_associated_environment",
        "grassland_soil",
        "intestine_environment",
        "leaf",
        "milk",
        "peat_soil",
        "plant_associated_environment",
        "plant_litter",
        "root_nodule",
        "sediment",
        "sludge",
        "soil",
        "terrestrial_biome",
        "waste_water",
    ]
    for slug in revised_slugs:
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        history = doc.get("curation_history", [])
        assert len(history) >= 2, f"{slug}.yaml missing revision history"
        assert any(event["action"] == "REVISE_CAUSAL_GRAPH" for event in history), slug


def test_cycle2_stage2_ten_new_causal_graph_overlays_are_present_and_grounded():
    expected = {
        "root": (
            "PO:0009005",
            "root_microbiome_two_step_selection",
            {"PMID:22859206", "PMID:22859207", "PMID:23373698"},
        ),
        "rhizosphere": (
            "ENVO:00005801",
            "rhizosphere_exudate_disease_suppressive_assembly",
            {"PMID:18820082"},
        ),
        "volcano": (
            "ENVO:00000247",
            "volcano_geothermal_chemolithoautotrophic_colonization",
            {"PMID:15970992", "PMID:23720654", "PMID:15184674"},
        ),
        "endolithic_environment": (
            "ENVO:01000303",
            "endolithic_rock_pore_uv_desiccation_refuge",
            {"PMID:17506683", "PMID:39228380", "PMID:19850879"},
        ),
        "petroleum": (
            "ENVO:00002984",
            "petroleum_anaerobic_hydrocarbon_methanogenic_souring",
            {"PMID:25104386", "PMID:14628064", "PMID:18075503"},
        ),
        "skin_environment": (
            "ENVO:2100003",
            "skin_lipid_acid_mantle_commensal_colonization",
            {"PMID:29332945", "PMID:42267822", "PMID:21407241", "PMID:26733066"},
        ),
        "mouth_environment": (
            "ENVO:08000002",
            "mouth_salivary_flow_multispecies_biofilm_succession",
            {"PMID:20514044", "PMID:30301974"},
        ),
        "vagina": (
            "UBERON:0000996",
            "vagina_glycogen_amylase_lactobacillus_acidification",
            {"PMID:24737800", "PMID:20534435", "PMID:28435139", "PMID:26171967"},
        ),
        "nasopharynx": (
            "UBERON:0001728",
            "nasopharynx_corynebacterium_gatekeeper_colonization_resistance",
            {"PMID:28316330", "PMID:26733066", "PMID:39705185"},
        ),
        "fecal_environment": (
            "ENVO:01001029",
            "fecal_complex_polysaccharide_fermentation_and_methanogenesis",
            {"PMID:22572875", "PMID:22343308", "PMID:21357460", "PMID:22859731", "PMID:31162794"},
        ),
    }
    for slug, (expected_id, expected_graph_id, expected_refs) in expected.items():
        overlay_path = CAUSAL_GRAPHS_DIR / f"{slug}.yaml"
        assert overlay_path.exists(), f"{slug}.yaml missing"
        doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
        assert doc["identifier"] == expected_id
        graphs = doc["causal_graphs"]
        assert len(graphs) == 1
        graph = graphs[0]
        assert graph["graph_id"] == expected_graph_id
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        assert nodes[slug]["node_type"] == "HABITAT"
        assert nodes[slug]["grounding"] == expected_id
        refs = {
            ev["reference"]
            for edge in graph["edges"]
            for ev in edge.get("evidence", [])
        }
        assert refs == expected_refs
        assert doc["curation_history"][0]["action"] == "ADD_CAUSAL_GRAPH"
        for edge in graph["edges"]:
            for ev in edge.get("evidence", []):
                snippet = ev.get("snippet", "")
                assert "<i>" not in snippet and "</i>" not in snippet
                assert "\u00a0" not in snippet

    volcano_nodes = {
        n["node_id"]: n
        for n in yaml.safe_load((CAUSAL_GRAPHS_DIR / "volcano.yaml").read_text(encoding="utf-8"))[
            "causal_graphs"
        ][0]["nodes"]
    }
    assert volcano_nodes["hyperthermophilic_and_thermoacidophilic_archaea"]["node_type"] == "COMMUNITY"
    assert volcano_nodes["acidotolerant_thermophilic_anaerobic_bacteria"]["node_type"] == "COMMUNITY"

    fecal_nodes = {
        n["node_id"]: n
        for n in yaml.safe_load(
            (CAUSAL_GRAPHS_DIR / "fecal_environment.yaml").read_text(encoding="utf-8")
        )["causal_graphs"][0]["nodes"]
    }
    assert fecal_nodes["keystone_amylolytic_and_cellulolytic_degraders"]["node_type"] == "COMMUNITY"

    vagina_nodes = {
        n["node_id"]: n
        for n in yaml.safe_load((CAUSAL_GRAPHS_DIR / "vagina.yaml").read_text(encoding="utf-8"))[
            "causal_graphs"
        ][0]["nodes"]
    }
    assert (
        vagina_nodes["epithelial_glycogen_and_mucosal_alpha_amylase"]["node_type"]
        == "BIOLOGICAL_PROCESS"
    )

    nasopharynx_graph = yaml.safe_load(
        (CAUSAL_GRAPHS_DIR / "nasopharynx.yaml").read_text(encoding="utf-8")
    )["causal_graphs"][0]
    nasopharynx_nodes = {n["node_id"]: n for n in nasopharynx_graph["nodes"]}
    assert (
        nasopharynx_nodes["upper_airway_mucosal_and_triacylglycerol_surface"]["node_type"]
        == "ENVIRONMENTAL_FACTOR"
    )
    assert nasopharynx_nodes["commensal_airway_corynebacterium_guild"]["node_type"] == "COMMUNITY"
    nasopharynx_edges = {e["edge_id"]: e for e in nasopharynx_graph["edges"]}
    supply_refs = {
        ev["reference"]
        for ev in nasopharynx_edges[
            "nasopharynx_provides_upper_airway_mucosal_and_triacylglycerol_surface"
        ]["evidence"]
    }
    assert supply_refs == {"PMID:28316330", "PMID:26733066"}


def test_cycle2_stage3_protein_examples_and_source_limited_notes_are_present():
    habitat_paths = {
        "fresh_water": REPO_ROOT / "data" / "habitats" / "aquatic" / "fresh_water.yaml",
        "root_nodule": REPO_ROOT / "data" / "habitats" / "host_associated" / "root_nodule__0f1c7944.yaml",
        "sea_water": REPO_ROOT / "data" / "habitats" / "aquatic" / "sea_water.yaml",
        "vagina": REPO_ROOT / "data" / "habitats" / "host_associated" / "vagina__96a5db8d.yaml",
        "milk": REPO_ROOT / "data" / "habitats" / "host_associated" / "milk.yaml",
        "nasopharynx": REPO_ROOT / "data" / "habitats" / "host_associated" / "nasopharynx__087171fc.yaml",
        "skin_environment": REPO_ROOT / "data" / "habitats" / "other" / "skin_environment.yaml",
        "fecal_environment": REPO_ROOT / "data" / "habitats" / "other" / "fecal_environment.yaml",
        "peat_soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "peat_soil.yaml",
        "forest_soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "forest_soil.yaml",
        "plant_litter": REPO_ROOT / "data" / "habitats" / "terrestrial" / "plant_litter.yaml",
        "soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "soil.yaml",
        "terrestrial_biome": REPO_ROOT / "data" / "habitats" / "terrestrial" / "terrestrial_biome.yaml",
    }
    expected_protein_nodes = {
        "fresh_water": {
            "mechanosensitive_channels": ["UniProtKB:P0C0S1", "UniProtKB:P0A742"],
        },
        "root_nodule": {
            "leghemoglobin": ["UniProtKB:P02233", "UniProtKB:O48668", "UniProtKB:O80405"],
            "nitrogenase": [
                "UniProtKB:Q1M7Z2",
                "UniProtKB:Q1M7Z3",
                "UniProtKB:Q1M7Z4",
                "UniProtKB:Q0RAV4",
                "UniProtKB:Q0RAV5",
                "UniProtKB:Q0RAV6",
            ],
        },
        "sea_water": {
            "nutrient_transport_systems": [
                "UniProtKB:Q4FMH4",
                "UniProtKB:Q4FKZ8",
                "UniProtKB:Q4FM26",
                "UniProtKB:Q4FMK2",
            ],
        },
        "vagina": {
            "mucosal_alpha_amylase": ["UniProtKB:P0DUB6", "UniProtKB:P04746"],
        },
        "milk": {
            "bifidobacterial_hmo_transporters_and_glycosidases": [
                "UniProtKB:B7GPC7",
                "UniProtKB:B7GNN8",
                "UniProtKB:B7GNP9",
            ],
        },
    }
    total_examples = 0
    for slug, node_map in expected_protein_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        for node_id, expected_ids in node_map.items():
            node = nodes[node_id]
            assert node["node_type"] == "GENE_OR_PROTEIN"
            examples = node.get("protein_examples", [])
            assert [ex["accession"] for ex in examples] == expected_ids
            for ex in examples:
                assert ex.get("crc64") and len(ex["crc64"]) == 16
                assert ex.get("sequence_length", 0) > 0
                assert ex.get("evidence")
                if ex["accession"] == "UniProtKB:B7GNN8":
                    assert "GH29 alpha-L-fucosidase Blon_2336" in ex["evidence"][0]["notes"]
            total_examples += len(examples)
    assert total_examples == 20

    expected_documented_nodes = {
        "nasopharynx": (
            "lips1_free_fatty_acid_and_protease_secretion",
            "COMMUNITY_PROCESS",
            "UPI0003FCC60A",
        ),
        "skin_environment": (
            "microbial_triacylglycerol_lipase_hydrolysis",
            "COMMUNITY_PROCESS",
            "UPI0003FCC60A",
        ),
        "fecal_environment": (
            "fecal_methylotrophic_methanogenesis",
            "COMMUNITY_PROCESS",
            "UniProtKB:G3EKH7",
        ),
        "peat_soil": (
            "methane_oxidation",
            "PATHWAY",
            "UniProtKB:Q93K59",
        ),
        "forest_soil": (
            "forest_soil_mor_potential_mn_peroxidase_activity",
            "COMMUNITY_PROCESS",
            "This community assay does not identify a particular protein",
        ),
        "plant_litter": (
            "fungal_extracellular_enzymes",
            "MOLECULAR_FUNCTION",
            "Multispecies community pool",
        ),
        "soil": (
            "extracellular_enzyme_activity",
            "MOLECULAR_FUNCTION",
            "no single-organism UniProt exemplar is warranted",
        ),
        "terrestrial_biome": (
            "extracellular_enzymes",
            "MOLECULAR_FUNCTION",
            "Multispecies community pool",
        ),
    }
    for slug, (node_id, expected_type, expected_substr) in expected_documented_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        graph = doc["causal_graphs"][0]
        if slug == "peat_soil":
            # Issue #2378: the independent B2T culture has its own scoped graph.
            graph = next(
                g for g in doc["causal_graphs"]
                if g["graph_id"] == "peat_derived_methylocapsa_methane_use"
            )
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        node = nodes[node_id]
        assert node["node_type"] == expected_type
        assert expected_substr in node.get("description", "")


def test_cycle3_stage2_ten_new_causal_graph_overlays_are_present_and_grounded():
    expected = {
        "permafrost": (
            "ENVO:00000134",
            "permafrost_subzero_cryoadaptation_and_thaw_methanogenesis",
            {
                "PMID:20154119",
                "UniProtKB:Q4FVA1",
                "UniProtKB:Q4FUB4",
                "UniProtKB:Q4FT63",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "permafrost.yaml",
        ),
        "peatland": (
            "ENVO:00000044",
            "peatland_acidiphilic_methanogenesis_and_type_ii_methanotrophy",
            {
                "PMID:20154331",
                "PMID:25998264",
                "UniProtKB:A7I5F0",
                "UniProtKB:A7I822",
                "UniProtKB:A7IAU8",
                "UniProtKB:A7I5T0",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "peatland.yaml",
        ),
        "paddy_field_soil": (
            "ENVO:00005740",
            "paddy_field_soil_rhizosphere_methanogenesis_and_methane_oxidation",
            {
                "DOI:10.1038/s41467-026-68640-9",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "paddy_field_soil.yaml",
        ),
        "marine_salt_marsh_biome": (
            "ENVO:01000022",
            "marine_salt_marsh_spartina_sulfur_cycling_and_diazotrophy",
            {
                "PMID:38684658",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "marine_salt_marsh_biome.yaml",
        ),
        "freshwater_biome": (
            "ENVO:00000873",
            "freshwater_biome_dom_photolysis_and_ph_bacterioplankton_sorting",
            {
                "PMID:20636377",
                "PMID:22452571",
                "PMID:33148818",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "freshwater_biome.yaml",
        ),
        "sea_grass_bed": (
            "ENVO:01000059",
            "sea_grass_bed_rhizosphere_rol_sulfide_and_nitrogen_cycling",
            {
                "PMID:29687545",
                "PMID:40508259",
                "PMID:39503478",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "sea_grass_bed.yaml",
        ),
        "black_smoker": (
            "ENVO:00000218",
            "black_smoker_hydrothermal_chemolithoautotrophy_and_archaeoglobus_sulfate_reduction",
            {
                "PMID:24414410",
                "PMID:28484604",
                "PMID:34335500",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "black_smoker.yaml",
        ),
        "nectar": (
            "BTO:0000537",
            "nectar_osmotic_climatic_selection_and_pollinator_attractiveness",
            {
                "PMID:25041632",
                "PMID:33370885",
            },
            REPO_ROOT / "data" / "habitats" / "host_associated" / "nectar.yaml",
        ),
        "pitcher": (
            "BTO:0001069",
            "pitcher_phytotelm_prey_digestion_and_diazotrophic_nutrient_supply",
            {
                "PMID:35734258",
                "PMID:35384233",
                "PMID:38995889",
                "PMID:38441172",
            },
            REPO_ROOT / "data" / "habitats" / "host_associated" / "pitcher.yaml",
        ),
        "sewage": (
            "ENVO:00002018",
            "sewage_conveyance_selection_and_antibiotic_resistance_reservoir",
            {
                "PMID:35762794",
                "PMID:30682717",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "sewage.yaml",
        ),
    }
    assert len(list(CAUSAL_GRAPHS_DIR.glob("*.yaml"))) >= 53
    for slug, (expected_id, expected_graph_id, expected_refs, hab_path) in expected.items():
        overlay_path = CAUSAL_GRAPHS_DIR / f"{slug}.yaml"
        assert overlay_path.exists(), f"{slug}.yaml missing"
        assert hab_path.exists(), f"{hab_path} missing"
        doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(hab_path.read_text(encoding="utf-8"))
        assert doc["identifier"] == expected_id
        assert hab_doc["identifier"] == expected_id
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        graphs = doc["causal_graphs"]
        assert len(graphs) == (2 if slug in {"permafrost", "peatland"} else 1)
        graph = graphs[0]
        assert graph["graph_id"] == expected_graph_id
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        assert nodes[slug]["node_type"] == "HABITAT"
        assert nodes[slug]["grounding"] == expected_id
        refs = {
            ev["reference"]
            for edge in graph["edges"]
            for ev in edge.get("evidence", [])
        }
        assert refs == expected_refs
        if slug == "peatland":
            tracer = graphs[1]
            assert tracer["graph_id"] == "peatland_moor_house_methane_carbon_into_plfa"
            assert {ev["reference"] for e in tracer["edges"] for ev in e["evidence"]} == {
                "PMID:18093158"
            }
            assert {e["predicate"] for e in tracer["edges"]} == {
                "has_studied_perturbation", "supplies_carbon_to"
            }
            assert all(e["predicate"] not in {"expresses", "selects for"} for e in graph["edges"])
            assert "AtpC/K" in nodes["methanoregula_6a8_atpa"]["description"]
            assert "unresolved" in nodes["methanoregula_6a8_mtre"]["description"]
        assert doc["curation_history"][0]["action"] == "ADD_CAUSAL_GRAPH"
        for edge in graph["edges"]:
            for ev in edge.get("evidence", []):
                snippet = ev.get("snippet", "")
                assert "<i>" not in snippet and "</i>" not in snippet
                assert "\u00a0" not in snippet


def test_cycle3_stage3_protein_examples_and_source_limited_notes_are_present():
    habitat_paths = {
        "permafrost": REPO_ROOT / "data" / "habitats" / "terrestrial" / "permafrost.yaml",
        "peatland": REPO_ROOT / "data" / "habitats" / "terrestrial" / "peatland.yaml",
        "paddy_field_soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "paddy_field_soil.yaml",
        "black_smoker": REPO_ROOT / "data" / "habitats" / "aquatic" / "black_smoker.yaml",
        "pitcher": REPO_ROOT / "data" / "habitats" / "host_associated" / "pitcher.yaml",
        "sewage": REPO_ROOT / "data" / "habitats" / "engineered" / "sewage.yaml",
    }
    expected_protein_nodes = {
        "permafrost": {
            "psychrobacter_273_4_acsa": ["UniProtKB:Q4FVA1"],
            "psychrobacter_273_4_cspa": ["UniProtKB:Q4FUB4"],
            "psychrobacter_273_4_capb": ["UniProtKB:Q4FT63"],
        },
        "peatland": {
            "methanoregula_6a8_kdpa": ["UniProtKB:A7I5F0"],
            "methanoregula_6a8_kup": ["UniProtKB:A7I822"],
            "methanoregula_6a8_atpa": ["UniProtKB:A7IAU8"],
            "methanoregula_6a8_mtre": ["UniProtKB:A7I5T0"],
        },
    }
    new_examples = 0
    for slug, node_map in expected_protein_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert any(
            event["action"] == "REVISE_CAUSAL_GRAPH"
            for event in doc["curation_history"]
        )
        assert all(event in hab_doc["curation_history"] for event in doc["curation_history"])
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        for node_id, expected_ids in node_map.items():
            node = nodes[node_id]
            assert node["node_type"] == "GENE_OR_PROTEIN"
            examples = node.get("protein_examples", [])
            assert [ex["accession"] for ex in examples] == expected_ids
            for ex in examples:
                assert ex.get("crc64") and len(ex["crc64"]) == 16
                assert ex.get("sequence_length", 0) > 0
                assert ex.get("evidence")
            if slug == "permafrost":
                assert examples[0]["accession"] == expected_ids[0]
                assert all(ex["role_in_node"] == "strain_exemplar" for ex in examples)
                assert all(ex["taxon_id"] == "NCBITaxon:259536" for ex in examples)
            if slug == "peatland":
                assert all(ex["role_in_node"] == "strain_exemplar" for ex in examples)
                assert all(ex["taxon_id"] == "NCBITaxon:456442" for ex in examples)
            new_examples += len(examples)
    assert new_examples == 7

    expected_documented_nodes = {
        "permafrost": (
            "psychrobacter_specific_growth_rate_acetate",
            "BIOLOGICAL_PROCESS",
            "OD600-derived growth rate",
        ),
        "peatland": (
            "methanoregula_6a8_salt_growth_rate",
            "BIOLOGICAL_PROCESS",
            "Growth rate inferred from methanogenesis",
        ),
        # The current paddy graph records directly measured greenhouse emissions;
        # the former community-network causal claim was retired in issue #2377.
        "paddy_field_soil": (
            "cumulative_soil_methane_emission",
            "COMMUNITY_PROCESS",
            "Area under the methane-flux curve",
        ),
        "black_smoker": (
            "hyperthermophilic_archaeoglobus_sulfate_reducing_guild",
            "TAXON",
            "UPI00159774D1",
        ),
        "pitcher": (
            "pitcher_hydrolytic_and_nifH_diazotrophic_bacteriome",
            "COMMUNITY",
            "community nifH gene detection",
        ),
        "sewage": (
            "in_pipe_waste_biotransformation_and_beta_lactamase_propagation",
            "COMMUNITY_PROCESS",
            "blaCTX-M, blaOXA, blaTEM; profiled via city-scale shotgun metagenomics",
        ),
    }
    for slug, (node_id, expected_type, expected_substr) in expected_documented_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert any(
            event["action"] == "REVISE_CAUSAL_GRAPH"
            for event in doc["curation_history"]
        )
        assert all(event in hab_doc["curation_history"] for event in doc["curation_history"])
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        node = nodes[node_id]
        assert node["node_type"] == expected_type
        assert expected_substr in node.get("description", "")


def test_cycle4_stage2_ten_new_causal_graph_overlays_are_present_and_grounded():
    expected = {
        "spacecraft_assembly_cleanrooms": (
            "habitatmech:GOLD.013b99db03",
            "spacecraft_assembly_cleanroom_oligotrophic_desiccation_selection",
            {
                "PMID:23051695",
                "PMID:34861887",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "spacecraft_assembly_cleanrooms.yaml",
        ),
        "uasb_upflow_anaerobic_sludge_blanket": (
            "habitatmech:GOLD.0d77d00b06",
            "uasb_granular_sludge_syntrophic_diet_methanogenesis",
            {
                "PMID:34838566",
                "PMID:35584587",
                "PMID:36341859",
                "PMID:23378508",
                "PMID:21966920",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "uasb_upflow_anaerobic_sludge_blanket.yaml",
        ),
        "ssf_solid_state_fermentation": (
            "habitatmech:GOLD.3af6ca6cc3",
            "ssf_moist_solid_bed_heat_mass_transfer_and_fungal_polysaccharide_hydrolysis",
            {
                "PMID:12115405",
                "PMID:21080102",
                "PMID:29408199",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "ssf_solid_state_fermentation.yaml",
        ),
        "anaerobic_aerobic": (
            "habitatmech:GOLD.4a2450370b",
            "anaerobic_aerobic_ebpr_polyp_pha_dual_biopolymer_cycling",
            {
                "PMID:33638876",
                "PMID:34134440",
                "PMID:41432927",
                "PMID:35467400",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "anaerobic_aerobic.yaml",
        ),
        "partial_nitrification_anammox_pna": (
            "habitatmech:GOLD.5f3cbd7563",
            "partial_nitrification_anammox_do_control_and_stratified_nitrogen_removal",
            {
                "PMID:41577104",
                "PMID:42285533",
                "PMID:42946263",
                "PMID:21964329",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "partial_nitrification_anammox_pna.yaml",
        ),
        "anaerobic_aerobic__c424253c": (
            "habitatmech:GOLD.c07aaa941d",
            "sbr_ebpr_cyclic_feast_famine_granulation_and_pao_selection",
            {
                "PMID:37615362",
                "PMID:38163067",
                "PMID:41207536",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "anaerobic_aerobic__c424253c.yaml",
        ),
        "algae_raceway_pond": (
            "habitatmech:GOLD.e474187df8",
            "algae_raceway_pond_paddlewheel_flashing_light_and_phycosphere_selection",
            {
                "PMID:25919934",
                "PMID:35166894",
                "PMID:36905416",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "algae_raceway_pond.yaml",
        ),
        "sulphur_autotrophic_denitrification": (
            "habitatmech:GOLD.f07ee97491",
            "sulfur_autotrophic_denitrification_alkalinity_buffering_and_nar_sulfur_oxidation",
            {
                "PMID:41108976",
                "PMID:41579775",
                "PMID:41922114",
                "PMID:16980503",
            },
            REPO_ROOT / "data" / "habitats" / "engineered" / "sulphur_autotrophic_denitrification.yaml",
        ),
        "marine_pelagic_zone": (
            "ENVO:00000208",
            "marine_pelagic_oligotrophic_prochlorococcus_sar11_cross_feeding_and_phosphonate_cycling",
            {
                "PMID:23789085",
                "PMID:30742057",
                "PMID:35254902",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "marine_pelagic_zone.yaml",
        ),
        "air": (
            "ENVO:00002005",
            "air_atmospheric_uv_desiccation_filtering_and_biological_ice_nucleation",
            {
                "PMID:31316133",
                "PMID:30483227",
            },
            REPO_ROOT / "data" / "habitats" / "air" / "air.yaml",
        ),
    }
    assert len(list(CAUSAL_GRAPHS_DIR.glob("*.yaml"))) >= 63
    for slug, (expected_id, expected_graph_id, expected_refs, hab_path) in expected.items():
        overlay_path = CAUSAL_GRAPHS_DIR / f"{slug}.yaml"
        assert overlay_path.exists(), f"{slug}.yaml missing"
        assert hab_path.exists(), f"{hab_path} missing"
        doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(hab_path.read_text(encoding="utf-8"))
        assert doc["identifier"] == expected_id
        assert hab_doc["identifier"] == expected_id
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        graphs = doc["causal_graphs"]
        assert len(graphs) == 1
        graph = graphs[0]
        assert graph["graph_id"] == expected_graph_id
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        assert nodes[slug]["node_type"] == "HABITAT"
        assert nodes[slug]["grounding"] == expected_id
        refs = {
            ev["reference"]
            for edge in graph["edges"]
            for ev in edge.get("evidence", [])
        }
        assert refs == expected_refs
        assert doc["curation_history"][0]["action"] == "ADD_CAUSAL_GRAPH"
        for edge in graph["edges"]:
            for ev in edge.get("evidence", []):
                snippet = ev.get("snippet", "")
                assert "<i>" not in snippet and "</i>" not in snippet
                assert "\u00a0" not in snippet


def test_cycle5_stage2_ten_new_causal_graph_overlays_are_present_and_grounded():
    expected = {
        "surface_soil": (
            "ENVO:02000059",
            "surface_soil_edaphic_niche_differentiation_and_ammonia_oxidation",
            {
                "PMID:32009017",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "surface_soil.yaml",
        ),
        "subpolar_coniferous_forest_biome": (
            "ENVO:01000250",
            "boreal_coniferous_forest_cortinarius_peroxidase_humus_oxidation",
            {
                "PMID:24725281",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "terrestrial"
            / "subpolar_coniferous_forest_biome.yaml",
        ),
        "tundra_biome": (
            "ENVO:01000180",
            "tundra_permafrost_thaw_iron_redox_and_methanogenesis_partitioning",
            {
                "PMID:33084697",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "tundra_biome.yaml",
        ),
        "oil_contaminated_soil": (
            "ENVO:00002875",
            "oil_contaminated_soil_rhodococcus_biosurfactant_and_alkb_hydrocarbon_catabolism",
            {
                "PMID:25288551",
                "https://rest.uniprot.org/uniprotkb/S5Z076.json",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "terrestrial"
            / "oil_contaminated_soil.yaml",
        ),
        "solar_salterns": (
            "habitatmech:GOLD.67571e7dc1",
            "coastal_solar_saltern_haloquadratum_salinibacter_retinal_phototrophy",
            {
                "PMID:18515390",
                "PMID:21559517",
                "PMID:28673248",
                "PMID:36229623",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "solar_salterns.yaml",
        ),
        "diffuse_flow": (
            "habitatmech:GOLD.5c80d6475a",
            "diffuse_flow_vent_campylobacterota_sulrs_sox_sulfur_chemolithoautotrophy",
            {
                "PMID:23847608",
                "PMID:32336020",
                "PMID:41767251",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "diffuse_flow.yaml",
        ),
        "rock_dwelling_subaerial_biofilms": (
            "habitatmech:GOLD.02bb8b9d08",
            "subaerial_rock_biofilm_desiccation_uv_crtb_scytonemin_bioprotection",
            {
                "PMID:35208882",
                "PMID:36669662",
                "PMID:37517730",
                "PMID:40358234",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "terrestrial"
            / "rock_dwelling_subaerial_biofilms.yaml",
        ),
        "leaf_surface": (
            "habitatmech:GOLD.82f62476b8",
            "leaf_surface_methylobacterium_lanthanide_xoxf_methanol_methylotrophy",
            {
                "PMID:20447995",
                "PMID:30653750",
            },
            REPO_ROOT / "data" / "habitats" / "host_associated" / "leaf_surface.yaml",
        ),
        "fruiting_body": (
            "habitatmech:GOLD.92cbc36828",
            "fungal_fruiting_body_bradyrhizobium_nifh_symbiosis_and_pseudomonas_gacs_edb_defense",
            {
                "PMID:23426012",
                "PMID:33943006",
                "PMID:35237850",
                "PMID:38692852",
            },
            REPO_ROOT / "data" / "habitats" / "host_associated" / "fruiting_body.yaml",
        ),
        "dairy_processing_facility": (
            "habitatmech:GOLD.b69e4553bb",
            "dairy_processing_facility_stainless_steel_biofilm_and_pseudomonas_aprx_casein_proteolysis",
            {
                "PMID:28217561",
                "PMID:28303120",
                "PMID:33336988",
                "PMID:37732743",
                "PMID:41794443",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "engineered"
            / "dairy_processing_facility.yaml",
        ),
    }
    assert len(list(CAUSAL_GRAPHS_DIR.glob("*.yaml"))) >= 73
    for slug, (expected_id, expected_graph_id, expected_refs, hab_path) in expected.items():
        overlay_path = CAUSAL_GRAPHS_DIR / f"{slug}.yaml"
        assert overlay_path.exists(), f"{slug}.yaml missing"
        assert hab_path.exists(), f"{hab_path} missing"
        doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(hab_path.read_text(encoding="utf-8"))
        assert doc["identifier"] == expected_id
        assert hab_doc["identifier"] == expected_id
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        graphs = doc["causal_graphs"]
        assert len(graphs) == (2 if slug in {"tundra_biome", "oil_contaminated_soil"} else 1)
        graph = graphs[0]
        assert graph["graph_id"] == expected_graph_id
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        assert nodes[slug]["node_type"] == "HABITAT"
        assert nodes[slug]["grounding"] == expected_id
        refs = {
            ev["reference"]
            for edge in graph["edges"]
            for ev in edge.get("evidence", [])
        }
        assert refs == expected_refs
        if slug == "oil_contaminated_soil":
            isolate = nodes["oil_soil_ibbpo1_isolate"]
            assert isolate["label"] == "Rhodococcus erythropolis IBBPo1"
            assert isolate["xrefs"] == ["NCBITaxon:1833"]
            assert "grounding" not in isolate
            assert {edge["predicate"] for edge in graph["edges"]} == {
                "has_reported_isolate", "has_annotated_genomic_sequence",
            }
            washing = graphs[1]
            assert washing["graph_id"] == "oil_soil_atcc4277_product_washing"
            assert {
                ev["reference"] for edge in washing["edges"] for ev in edge["evidence"]
            } == {"PMID:24031544"}
            assert all(not node.get("protein_examples") for node in washing["nodes"])
            assert set(hab_doc["parent_habitats"]) == {"ENVO:00001998", "ENVO:00002116"}
            assert "PMID:31546635" not in yaml.safe_dump(graphs)
        assert doc["curation_history"][0]["action"] == "ADD_CAUSAL_GRAPH"
        for edge in graph["edges"]:
            for ev in edge.get("evidence", []):
                snippet = ev.get("snippet", "")
                assert "<i>" not in snippet and "</i>" not in snippet
                assert "\u00a0" not in snippet


def test_cycle4_stage3_protein_examples_and_source_limited_notes_are_present():
    habitat_paths = {
        "uasb_upflow_anaerobic_sludge_blanket": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "uasb_upflow_anaerobic_sludge_blanket.yaml"
        ),
        "anaerobic_aerobic": REPO_ROOT / "data" / "habitats" / "engineered" / "anaerobic_aerobic.yaml",
        "partial_nitrification_anammox_pna": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "partial_nitrification_anammox_pna.yaml"
        ),
        "sulphur_autotrophic_denitrification": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "sulphur_autotrophic_denitrification.yaml"
        ),
        "marine_pelagic_zone": REPO_ROOT / "data" / "habitats" / "aquatic" / "marine_pelagic_zone.yaml",
        "air": REPO_ROOT / "data" / "habitats" / "air" / "air.yaml",
        "ssf_solid_state_fermentation": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "ssf_solid_state_fermentation.yaml"
        ),
    }
    expected_protein_nodes = {
        "uasb_upflow_anaerobic_sludge_blanket": {
            "syntrophus_re_citrate_synthase_and_reverse_electron_transfer_proteins": [
                "UniProtKB:Q2LTE1",
                "UniProtKB:Q2LPK2",
                "UniProtKB:Q2LWR1",
                "UniProtKB:Q2LWR0",
            ],
        },
        "anaerobic_aerobic": {
            "accumulibacter_ppk1_and_nitrate_reductase_enzymes": [
                "UniProtKB:A0ABX1TZ70",
                "UniProtKB:A0ABX1TYP4",
                "UniProtKB:A0A1A8XUQ5",
            ],
        },
        "partial_nitrification_anammox_pna": {
            "anammox_hydrazine_synthase_and_dehydrogenase_complexes": [
                "UniProtKB:Q1Q0T2",
                "UniProtKB:Q1Q0T4",
                "UniProtKB:Q1Q0T3",
                "UniProtKB:Q1PW30",
            ],
        },
        "sulphur_autotrophic_denitrification": {
            "thiobacillus_denitrificans_nar_dsr_and_cbbm_enzymes": [
                "UniProtKB:Q3SJ14",
                "UniProtKB:Q60028",
                "UniProtKB:Q3SGR9",
                "UniProtKB:Q3SFJ8",
            ],
        },
        "marine_pelagic_zone": {
            "prochlorococcus_and_sar11_phosphonate_biosynthesis_and_c1_oxidation_enzymes": [
                "UniProtKB:Q7V822",
                "UniProtKB:Q7V823",
                "UniProtKB:Q4FLG1",
                "UniProtKB:Q4FMU1",
            ],
        },
    }
    new_examples = 0
    for slug, node_map in expected_protein_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert doc["curation_history"][-1]["action"] == "REVISE_CAUSAL_GRAPH"
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        for node_id, expected_ids in node_map.items():
            node = nodes[node_id]
            assert node["node_type"] == "GENE_OR_PROTEIN"
            examples = node.get("protein_examples", [])
            assert [ex["accession"] for ex in examples] == expected_ids
            for ex in examples:
                assert ex.get("crc64") and len(ex["crc64"]) == 16
                assert ex.get("sequence_length", 0) > 0
                assert ex.get("evidence")
            new_examples += len(examples)
    assert new_examples == 19

    expected_documented_nodes = {
        "marine_pelagic_zone": (
            "prochlorococcus_and_sar11_phosphonate_biosynthesis_and_c1_oxidation_enzymes",
            "GENE_OR_PROTEIN",
            "UPI0005161340",
        ),
        "air": (
            "cell_associated_proteinaceous_ice_nucleation_active_compounds",
            "GENE_OR_PROTEIN",
            "Source-limited unsequenced phenotype",
        ),
        "ssf_solid_state_fermentation": (
            "extracellular_beta_mannan_and_polysaccharide_hydrolytic_enzymes",
            "COMMUNITY_PROCESS",
            "without resolving a single sequenced UniProtKB polypeptide",
        ),
    }
    for slug, (node_id, expected_type, expected_substr) in expected_documented_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert doc["curation_history"][-1]["action"] == "REVISE_CAUSAL_GRAPH"
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        node = nodes[node_id]
        assert node["node_type"] == expected_type
        assert expected_substr in node.get("description", "")


def test_cycle5_stage3_protein_examples_and_source_limited_notes_are_present():
    habitat_paths = {
        "surface_soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "surface_soil.yaml",
        "soil": REPO_ROOT / "data" / "habitats" / "terrestrial" / "soil.yaml",
        "subpolar_coniferous_forest_biome": (
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "subpolar_coniferous_forest_biome.yaml"
        ),
        "tundra_biome": REPO_ROOT / "data" / "habitats" / "terrestrial" / "tundra_biome.yaml",
        "oil_contaminated_soil": (
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "oil_contaminated_soil.yaml"
        ),
        "solar_salterns": REPO_ROOT / "data" / "habitats" / "aquatic" / "solar_salterns.yaml",
        "diffuse_flow": REPO_ROOT / "data" / "habitats" / "aquatic" / "diffuse_flow.yaml",
        "rock_dwelling_subaerial_biofilms": (
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "rock_dwelling_subaerial_biofilms.yaml"
        ),
        "leaf_surface": REPO_ROOT / "data" / "habitats" / "host_associated" / "leaf_surface.yaml",
        "fruiting_body": REPO_ROOT / "data" / "habitats" / "host_associated" / "fruiting_body.yaml",
        "dairy_processing_facility": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "dairy_processing_facility.yaml"
        ),
    }
    # EN76's sampling depth is unreported. Its exact genomic subunits survive
    # under generic soil, separate from the surface-soil community assay.
    surface = yaml.safe_load(habitat_paths["surface_soil"].read_text(encoding="utf-8"))
    assert all(
        not node.get("protein_examples")
        for graph in surface["causal_graphs"] for node in graph["nodes"]
    )
    expected_protein_nodes = {
        "soil": {
            "soil_en76_genomic_amo_subunits": [
                "UniProtKB:A0A060HNG6",
                "UniProtKB:A0A060HVN7",
                "UniProtKB:A0A060HM27",
            ],
        },
        "subpolar_coniferous_forest_biome": {
            "cortinarius_manganese_dependent_peroxidases": [
                "UniProtKB:K7RT95",
                "UniProtKB:K7R7Q1",
                "UniProtKB:K7R0E4",
            ],
        },
        "oil_contaminated_soil": {
            "oil_soil_ibbpo1_otsa1_genomic_annotation": [
                "UniProtKB:S5Z076",
            ],
        },
        "solar_salterns": {
            "bacteriorhodopsin_halomucin_and_salinixanthin_xanthorhodopsin_pumps": [
                "UniProtKB:Q18DH8",
                "UniProtKB:Q18DN4",
                "UniProtKB:Q18KV5",
                "UniProtKB:Q2S2F8",
            ],
        },
        "rock_dwelling_subaerial_biofilms": {
            "cyanoexosortase_b_crtb_pep_cterm_and_scytonemin_gene_clusters": [
                "UniProtKB:B2J727",
                "UniProtKB:B2IXH4",
                "UniProtKB:B2IXH1",
                "UniProtKB:B2IXH0",
            ],
        },
        "leaf_surface": {
            "lanthanide_methanol_dehydrogenase_xoxf_and_tonb_ree_transporter": [
                "UniProtKB:C5B120",
                "UniProtKB:C5ATJ3",
            ],
        },
        "dairy_processing_facility": {
            "thermostable_alkaline_metalloprotease_aprx_and_proteinaceous_biofilm_matrix": [
                "UniProtKB:Q9KJ19",
                "UniProtKB:B0FXD9",
                "UniProtKB:B0FXE0",
            ],
        },
    }
    new_examples = 0
    for slug, node_map in expected_protein_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert any(e["action"] == "REVISE_CAUSAL_GRAPH" for e in doc["curation_history"])
        graph = doc["causal_graphs"][0]
        if slug == "soil":
            graph = next(
                g for g in doc["causal_graphs"]
                if g["graph_id"] == "soil_en76_ammonia_oxidation_and_genomic_subunits"
            )
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        if slug == "soil":
            assert nodes["soil_en76_isolation_soil"]["grounding"] == "ENVO:00001998"
        for node_id, expected_ids in node_map.items():
            node = nodes[node_id]
            assert node["node_type"] == "GENE_OR_PROTEIN"
            examples = node.get("protein_examples", [])
            assert [ex["accession"] for ex in examples] == expected_ids
            for ex in examples:
                assert ex.get("crc64") and len(ex["crc64"]) == 16
                assert ex.get("sequence_length", 0) > 0
                assert ex.get("evidence")
                if slug == "soil":
                    assert ex["taxon_id"] == "NCBITaxon:926571"
                    assert ex["role_in_node"] == "subunit"
                if slug == "oil_contaminated_soil":
                    assert ex["sequence_length"] == 151
                    assert ex["crc64"] == "FC5587C204985205"
                    assert ex["gene_symbol"] == "otsA1"
                    assert ex["taxon_id"] == "NCBITaxon:1833"
                    assert ex["role_in_node"] == "strain_exemplar"
                    assert "predicted" in node["description"]
                    assert "fragment" in node["description"]
            new_examples += len(examples)
    assert new_examples == 20

    expected_documented_nodes = {
        "tundra_biome": (
            "cipehr_transition_methanosarcinales_dna_relative_abundance",
            "ENVIRONMENTAL_PARAMETER",
            "a community composition measure",
        ),
        "diffuse_flow": (
            "sulrs_two_component_system_and_soxabxy1z1_soxcdy2z2_clusters",
            "GENE_OR_PROTEIN",
            "UPI00125EE4C6",
        ),
        "fruiting_body": (
            "bradyrhizobium_nifh_glnii_and_pseudomonas_gacs_edb_repellence_cluster",
            "GENE_OR_PROTEIN",
            "UPI0002D29261",
        ),
    }
    for slug, (node_id, expected_type, expected_substr) in expected_documented_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert doc["curation_history"][-1]["action"] == "REVISE_CAUSAL_GRAPH"
        graph = doc["causal_graphs"][1 if slug == "tundra_biome" else 0]
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        node = nodes[node_id]
        assert node["node_type"] == expected_type
        assert expected_substr in node.get("description", "")


def test_cycle6_stage2_ten_new_causal_graph_overlays_are_present_and_grounded():
    expected = {
        "coral_reef": (
            "ENVO:00000150",
            "coral_reef_holobiont_dmsp_dddd_lyase_and_pseudovibrio_tda_defense",
            {
                "PMID:19346350",
                "PMID:27602265",
                "PMID:36683362",
                "PMID:37992165",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "coral_reef.yaml",
        ),
        "tidal_mudflat": (
            "ENVO:00000241",
            "tidal_mudflat_cable_bacteria_esox_and_desulfobulbaceae_srb_redox_connector",
            {
                "PMID:31427514",
                "PMID:39173361",
                "PMID:39629215",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "tidal_mudflat.yaml",
        ),
        "hypersaline_soda_lake": (
            "habitatmech:GOLD.3098ee8fe8",
            "hypersaline_soda_lake_thioalkalivibrio_halorhodospira_fcc_sox_soe_hdr_dsr_and_cbbl_cbbm_cycling",
            {
                "PMID:21073490",
                "PMID:21984678",
                "PMID:30837958",
            },
            REPO_ROOT / "data" / "habitats" / "aquatic" / "hypersaline_soda_lake.yaml",
        ),
        "soil_crust": (
            "habitatmech:GOLD.b1b5044bde",
            "soil_crust_microcoleus_vaginatus_eps_filtering_and_uc_ah_cyanosphere_urea_mutualism",
            {
                "PMID:23739051",
                "PMID:39673195",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "soil_crust.yaml",
        ),
        "glacier_forefield": (
            "habitatmech:GOLD.fa0932d6fe",
            "glacier_forefield_chronosequence_nifh_cluster_i_iii_diazotrophy_and_asynchronous_cn_accumulation",
            {
                "PMID:29901729",
                "DOI:10.1007/s00248-008-9408-5",
            },
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "glacier_forefield.yaml",
        ),
        "fungus_garden_fungus_gallery": (
            "habitatmech:GOLD.98c192f558",
            "fungus_garden_leucoagaricus_lac1lg_cellulase_and_enterobacteriaceae_n2_fixation_symbiosis",
            {
                "PMID:19965433",
                "PMID:22378535",
                "PMID:23584789",
                "PMID:26543788",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "terrestrial"
            / "fungus_garden_fungus_gallery.yaml",
        ),
        "light_organ": (
            "habitatmech:GOLD.200051736e",
            "squid_light_organ_vha_acidic_mucus_vibrio_fischeri_rscs_syp_lapv_biofilm_and_lux_symbiosis",
            {
                "PMID:10913092",
                "PMID:17087775",
                "PMID:38270381",
                "PMID:39695176",
            },
            REPO_ROOT / "data" / "habitats" / "host_associated" / "light_organ.yaml",
        ),
        "accessory_nidamental_gland_ang": (
            "habitatmech:GOLD.453b1756ab",
            "accessory_nidamental_gland_leisingera_indigoidine_and_antifungal_egg_defense",
            {
                "PMID:22504817",
                "PMID:27660622",
                "PMID:31662458",
                "PMID:36656023",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "host_associated"
            / "accessory_nidamental_gland_ang.yaml",
        ),
        "sourdough": (
            "habitatmech:GOLD.3153798c1a",
            "sourdough_fructilactobacillus_sanfranciscensis_levansucrase_and_adi_acidification",
            {
                "PMID:12450844",
                "PMID:15735966",
                "PMID:30172443",
                "PMID:42195949",
            },
            REPO_ROOT / "data" / "habitats" / "food" / "sourdough.yaml",
        ),
        "anaerobic_digester_sludge": (
            "ENVO:00003965",
            "anaerobic_digester_sludge_syntrophic_vfa_oxidation_and_methanothrix_methanogenesis",
            {
                "PMID:41242256",
                "PMID:41654532",
                "PMID:42954465",
            },
            REPO_ROOT
            / "data"
            / "habitats"
            / "engineered"
            / "anaerobic_digester_sludge.yaml",
        ),
    }
    assert len(list(CAUSAL_GRAPHS_DIR.glob("*.yaml"))) >= 83
    for slug, (expected_id, expected_graph_id, expected_refs, hab_path) in expected.items():
        overlay_path = CAUSAL_GRAPHS_DIR / f"{slug}.yaml"
        assert overlay_path.exists(), f"{slug}.yaml missing"
        assert hab_path.exists(), f"{hab_path} missing"
        doc = yaml.safe_load(overlay_path.read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(hab_path.read_text(encoding="utf-8"))
        assert doc["identifier"] == expected_id
        assert hab_doc["identifier"] == expected_id
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        graphs = doc["causal_graphs"]
        assert len(graphs) == (2 if slug == "glacier_forefield" else 1)
        if slug == "glacier_forefield":
            assert graphs[1]["graph_id"] == "glacier_forefield_soil_stage_specific_nutrient_limitation"
            assert {
                ev["reference"] for edge in graphs[1]["edges"] for ev in edge["evidence"]
            } == {"DOI:10.3402/polar.v26i1.6201"}
        graph = graphs[0]
        assert graph["graph_id"] == expected_graph_id
        nodes = {n["node_id"]: n for n in graph["nodes"]}
        assert nodes[slug]["node_type"] == "HABITAT"
        assert nodes[slug]["grounding"] == expected_id
        refs = {
            ev["reference"]
            for edge in graph["edges"]
            for ev in edge.get("evidence", [])
        }
        assert refs == expected_refs
        assert doc["curation_history"][0]["action"] == "ADD_CAUSAL_GRAPH"
        for edge in graph["edges"]:
            for ev in edge.get("evidence", []):
                if slug in {"glacier_forefield", "soil_crust"}:
                    assert ev.get("notes")
                    assert ev.get("supports") == "SUPPORT"
                    expected_sources = (
                        {"FIELD_STUDY", "LABORATORY"}
                        if slug == "glacier_forefield"
                        else {"MESOCOSM", "IN_VITRO"}
                    )
                    assert ev.get("evidence_source") in expected_sources
                    assert not ev.get("snippet")
                    continue
                snippet = ev.get("snippet", "")
                ref = ev["reference"]
                assert ref.startswith("PMID:")
                pmid = ref.split(":", 1)[1]
                cache_path = REPO_ROOT / "references_cache" / f"PMID_{pmid}.md"
                assert cache_path.exists(), f"{cache_path} missing"
                cache_text = cache_path.read_text(encoding="utf-8")
                assert "<i>" not in snippet and "</i>" not in snippet
                for ch in ("\u00a0", "\u2009", "\u200a"):
                    assert ch not in snippet
                    assert ch not in cache_text
                assert snippet in cache_text, f"Snippet not verbatim in {cache_path}: {snippet!r}"


def test_cycle6_stage3_protein_examples_and_source_limited_notes_are_present():
    habitat_paths = {
        "coral_reef": REPO_ROOT / "data" / "habitats" / "aquatic" / "coral_reef.yaml",
        "tidal_mudflat": REPO_ROOT / "data" / "habitats" / "aquatic" / "tidal_mudflat.yaml",
        "hypersaline_soda_lake": (
            REPO_ROOT / "data" / "habitats" / "aquatic" / "hypersaline_soda_lake.yaml"
        ),
        "soil_crust": REPO_ROOT / "data" / "habitats" / "terrestrial" / "soil_crust.yaml",
        "glacier_forefield": (
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "glacier_forefield.yaml"
        ),
        "fungus_garden_fungus_gallery": (
            REPO_ROOT / "data" / "habitats" / "terrestrial" / "fungus_garden_fungus_gallery.yaml"
        ),
        "light_organ": REPO_ROOT / "data" / "habitats" / "host_associated" / "light_organ.yaml",
        "accessory_nidamental_gland_ang": (
            REPO_ROOT
            / "data"
            / "habitats"
            / "host_associated"
            / "accessory_nidamental_gland_ang.yaml"
        ),
        "sourdough": REPO_ROOT / "data" / "habitats" / "food" / "sourdough.yaml",
        "anaerobic_digester_sludge": (
            REPO_ROOT / "data" / "habitats" / "engineered" / "anaerobic_digester_sludge.yaml"
        ),
    }
    expected_protein_nodes = {
        "coral_reef": {
            "endozoicomonas_dddd_dmsp_lyase_dsyb_and_pseudovibrio_tda_gene_clusters": [
                "UniProtKB:B7U9V7",
                "UniProtKB:B7U9V8",
                "UniProtKB:B7U9V6",
                "UniProtKB:B7U9V5",
            ],
        },
        "tidal_mudflat": {
            "cable_bacterial_periplasmic_cytochromes_reversed_dsr_and_wood_ljungdahl_genes": [
                "UniProtKB:A0A191KRT4",
                "UniProtKB:A0A192W3X1",
                "UniProtKB:A0A3S3QW80",
                "UniProtKB:A0A3S3QHY2",
                "UniProtKB:A0A444J3A3",
                "UniProtKB:A0A521G5H7",
            ],
        },
        "hypersaline_soda_lake": {
            "haloalkaliphilic_fcc_sox_soe_hdr_dsr_and_cbbl_cbbm_aclb_enzymes": [
                "UniProtKB:B8GQP8",
                "UniProtKB:B8GQP7",
                "UniProtKB:B8GUE5",
                "UniProtKB:B8GUE6",
                "UniProtKB:B8GN83",
            ],
        },
        "light_organ": {
            "vibrio_fischeri_rscs_syp_lapv_and_luxa_luxi_luxr_bioluminescence_system": [
                "UniProtKB:Q5E0Y9",
                "UniProtKB:Q5DYP3",
                "UniProtKB:Q5DZ05",
                "UniProtKB:P35328",
                "UniProtKB:P35327",
            ],
        },
        "sourdough": {
            "fructilactobacillus_sanfranciscensis_levansucrase_and_adi_otc_ck_enzymes": [
                "UniProtKB:Q70XJ9",
            ],
        },
    }
    new_examples = 0
    for slug, node_map in expected_protein_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert doc["curation_history"][-1]["action"] == "REVISE_CAUSAL_GRAPH"
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        for node_id, expected_ids in node_map.items():
            node = nodes[node_id]
            assert node["node_type"] == "GENE_OR_PROTEIN"
            examples = node.get("protein_examples", [])
            assert [ex["accession"] for ex in examples] == expected_ids
            for ex in examples:
                assert ex.get("crc64") and len(ex["crc64"]) == 16
                assert ex.get("sequence_length", 0) > 0
                assert ex.get("evidence")
            new_examples += len(examples)
    assert new_examples == 21

    expected_documented_nodes = {
        "soil_crust": (
            "pcc9802_urea_metabolism_transcripts",
            "GENE_OR_PROTEIN",
            "No protein instance is asserted.",
        ),
        "glacier_forefield": (
            "forefield_metagenomic_nif_sequences",
            "GENE_OR_PROTEIN",
            "No protein instance is asserted.",
        ),
        "fungus_garden_fungus_gallery": (
            "leucoagaricus_cellulase_lac1lg_and_enterobacterial_gh_n2_fixation_biosynthetic_proteins",
            "GENE_OR_PROTEIN",
            "UPI000181409B",
        ),
        "accessory_nidamental_gland_ang": (
            "leisingera_indigoidine_biosynthetic_gene_cluster_and_ang_antifungal_pathways",
            "GENE_OR_PROTEIN",
            "UPI0008034E33",
        ),
        "anaerobic_digester_sludge": (
            "syntrophic_vfa_oxidation_glycine_cleavage_and_methanothrix_methanogenesis_pathways",
            "GENE_OR_PROTEIN",
            "Source-limited for UniProtKB protein_examples: PMID:42954465",
        ),
    }
    for slug, (node_id, expected_type, expected_substr) in expected_documented_nodes.items():
        doc = yaml.safe_load((CAUSAL_GRAPHS_DIR / f"{slug}.yaml").read_text(encoding="utf-8"))
        hab_doc = yaml.safe_load(habitat_paths[slug].read_text(encoding="utf-8"))
        assert hab_doc["causal_graphs"] == doc["causal_graphs"]
        assert doc["curation_history"][-1]["action"] == "REVISE_CAUSAL_GRAPH"
        nodes = {n["node_id"]: n for n in doc["causal_graphs"][0]["nodes"]}
        node = nodes[node_id]
        assert node["node_type"] == expected_type
        assert expected_substr in node.get("description", "")

