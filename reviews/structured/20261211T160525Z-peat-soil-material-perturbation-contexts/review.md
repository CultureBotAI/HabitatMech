# Palsa, fen, bog and mire soils: bounded peat incubation responses

- Review: 20261211T160525Z-peat-soil-material-perturbation-contexts
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T16:02:40.691778Z
- Finished UTC: 2026-12-11T16:05:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four soil-material graphs add experimentally bounded CO2 responses from two primary studies. Palsa soil uses litter addition in active-layer peat. Fen and bog peat use surface-material temperature and headspace treatments; mire peat reuses the fen experiment. Native identities and separate provenance remain intact.

## Scope And Provenance

Four whole native records, exact authoritative rows, all fourteen proposed edges, selected original Methods/Results/Discussion and complete projected components.

Selection: Four graph-only soil-material owners outside the frozen thirty-owner application.
Coverage: full; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a369c928f0 | data/habitats/terrestrial/palsa_soil.yaml | generated | palsa soil |
| habitatmech:GOLD.7aa9e7da9a | data/habitats/terrestrial/fen_peat_soil.yaml | generated | fen peat soil |
| habitatmech:GOLD.cdd860b392 | data/habitats/terrestrial/bog_peat_soil.yaml | generated | bog peat soil |
| habitatmech:GOLD.3839b46c20 | data/habitats/terrestrial/mire_peat_soil.yaml | generated | mire peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.a369c928f0 | passed | True | habitatmech:GOLD.a369c928f0 | Terminal exit 0; log SHA256 c4fe382d29a98de0cd4cb93b4c35380f3dec30b0650ace9fdc744cd9679098d3 |
| baseline-strict habitatmech:GOLD.a369c928f0 | passed | True | habitatmech:GOLD.a369c928f0 | Terminal exit 0; log SHA256 8bd6f1a4c86c698ed6dec26c11d4fa6ec7d8475aeba6fbccc8c8768b6e40b9c2 |
| candidate-schema habitatmech:GOLD.7aa9e7da9a | passed | True | habitatmech:GOLD.7aa9e7da9a | Terminal exit 0; log SHA256 822bb90e207a300bae7c07fd8a0bf02aad474375a6e4c3fcf2213ec56e265636 |
| baseline-strict habitatmech:GOLD.7aa9e7da9a | passed | True | habitatmech:GOLD.7aa9e7da9a | Terminal exit 0; log SHA256 af16c9523d4a152b323254daed7ef63d34ae9d8504a5c96da00d33352dae3dcc |
| candidate-schema habitatmech:GOLD.cdd860b392 | passed | True | habitatmech:GOLD.cdd860b392 | Terminal exit 0; log SHA256 45eb222606d701d5ad1c5343e74c94b7c03053b290c7e82a8072e316865c3218 |
| baseline-strict habitatmech:GOLD.cdd860b392 | passed | True | habitatmech:GOLD.cdd860b392 | Terminal exit 0; log SHA256 0c5cc6113a6418776e46db2f3f973e70b85ad5a238484e34046934de20352720 |
| candidate-schema habitatmech:GOLD.3839b46c20 | passed | True | habitatmech:GOLD.3839b46c20 | Terminal exit 0; log SHA256 b143511419cd879b03c106eb99210195fa80aa8ab6ca512286a7e9fe134409d6 |
| baseline-strict habitatmech:GOLD.3839b46c20 | passed | True | habitatmech:GOLD.3839b46c20 | Terminal exit 0; log SHA256 81e0f981fa76567026240da1d92b0a3830f84b40a07d7e31ad906fcfede7a713 |
| Complete native conservation proof | passed | True | habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20 | 3215 other complete concepts and all other target fields unchanged. |
| Actual application gates | skipped | True | habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20 | Actual events/history, forced canaries, regeneration and applied gates remain pending. |

## Scientific And Domain Assessments

### Soil material and source preservation

identity: supported. Targets: habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20.

The owners denote soil material. Sampled peat illustrates the broader palsa-soil or mire-soil class without merging it with narrower owners or with peatland ecosystems. All parents, synonyms, native events and separate source observations are preserved.

### Controlled perturbation direction

graph: supported. Targets: habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20.

Palsa litter addition and Victor surface-peat temperature/headspace manipulations precede measured bulk CO2 responses. Fifteen nodes and fourteen edges contain explicit experimental context and direction; association networks or inferred enzymes are not causal intermediates.

### Site, depth, units and replication

evidence: supported. Targets: habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20.

Victor surface 0-10 cm peat is selected. A single source core per site is distinguished from three microcosm replicates. The 270-hour units are mass of CO2, not carbon. Null responses elsewhere and source time/count inconsistencies limit generalization and quantitative reconstruction.

### Shared experiments are not independent replication

provenance: supported. Targets: habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20.

The palsa-soil graph shares the Ayala experiment with the separately prepared peat-palsa-soil graph. Mire peat reuses the Victor Fen experiment. Bog and fen are separately sampled materials from the same Preston study; there are two primary publications, not four independent studies.

### Original sources and registration

evidence: supported. Targets: habitatmech:GOLD.a369c928f0, habitatmech:GOLD.7aa9e7da9a, habitatmech:GOLD.cdd860b392, habitatmech:GOLD.3839b46c20.

Original sources and relevant figures were inspected. The Preston XML explicitly licenses noncommercial distribution under CC BY-NC 3.0. XML and Figure 4 imports are durable and hash-verified, but publication returned pending; no sharing success is claimed.

## Findings

### F1: Four soil-material owners lack bounded perturbation-response graphs

minor / open / confirmed; issue key: peat-soil-material-experimental-graph-gaps.

Add the four experimentally scoped graph contexts. Preserve one-study reuse, material-versus-ecosystem distinctions, native parents, source counts and the stated assay limitations.

## Recommended Actions And Acceptance Checks

### A1

Re-prove and apply the four soil-material graphs against the actual later base.

- Preserve all four native identities, parent sets, source observations and retirement history.
- Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
- Inspect all fifteen nodes and fourteen edges in forced canaries; retain exact material, assay and shared-study scope.
- Pass causal, strict, evidence, history, reproduction, rendering and full QC gates, then save a linked applied review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/term_requests.tsv; Four whole records and exact native rows | supports | Palsa soil retains its soil parent; fen, bog and mire peat soils retain their peat-soil parent. Retired context-only parent exclusions remain retired. The bog 31 ORGANISM observation and palsa two-node source note remain unchanged; omitted zero counts are not fabricated. |
| E2 | https://doi.org/10.3389/fmolb.2025.1621357; Original XML Methods2.1-2.4 and Results3.2 | supports | Active-layer top 5 cm palsa peat receives ground Eriophorum litter or remains unamended. The 40-day oxic 10 C experiment supports a bulk CO2 response in this peat example of palsa soil, without mineral-soil, priming or metabolite-mediation generalization. |
| E3 | https://doi.org/10.3389/fmolb.2025.1621357; Original Figure3B | supports | The plotted litter-amended peat produces more CO2 than peat-only controls. The article credits these gas data to Hough (2020). The separately prepared peat-palsa graph and this broader soil graph reuse one experiment. |
| E4 | https://doi.org/10.3389/fmicb.2012.00070; Original publisher XML, sampling and temperature/aeration Methods | supports | One core per peatland; the selected Victor Fen and Victor Bog material is surface 0-10 cm peat. Randomly allocated microcosms receive 4/14 C and oxic/N2-exchanged anoxic treatments, with 3 microcosm replicates per treatment. |
| E5 | https://doi.org/10.3389/fmicb.2012.00070; Original Figure 4 and corresponding Results | supports | At 270 h the oxic surface-peat CO2 endpoint is higher at 14 than 4 C in both Victor sites; oxic rates also exceed anoxic rates. Units are mgCO2 per g dry peat per day. Kinoje Bog and deeper-peat warming responses are excluded. |
| E6 | https://doi.org/10.3389/fmicb.2012.00070; Original Results and Environmental change Discussion | supports | No temperature response in methane is reported, and enzyme measurements do not establish mediation of the CO2 response. Intermediate time 144/180 h and some CART count labels are inconsistent; qualitative 270-hour treatment directions are retained without reconstructing raw counts, P values or effect sizes. |
| E7 | src/habitatmech/seed.py; Complete four-owner native conservation proof | supports | Only four causal_graphs fields change. All 3215 other complete concepts and every other target field are identical. Eight causal/strict checks and four closed-schema writes pass. |
| E8 | reviews/structured; Ignored-inclusive prior-review search | supports | All 4954 regular review files, including hidden and ignored entries, were searched for the exact four identifiers, labels and source paths, with no matches or read errors. This is not a literature-absence or independent-review claim. |

## Limits And Additional Notes

- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained application, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original gas measurements were not reanalyzed.
- No exact field emission factor, sterile-control partition, named organism or enzyme-mediated pathway is established.
- The palsa source credits gas data to Hough (2020), whose dissertation was not inspected; the displayed published endpoint and Methods support the limited edge.
- Preston Methods give 144 h and Results 180 h for an intermediate sample. Some Figure 4 observation counts do not sum to the root count. The 270-hour endpoint and qualitative treatment directions are used without repairing the publication.
- The fen and mire graphs share one experiment. The palsa graph likewise shares its experiment with an existing private preparation; this is not new independent replication.
- Selected source imports are locally durable; publication is pending.
- Full clean-baseline QC remains active; actual application gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T160525Z-peat-soil-material-perturbation-contexts
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Palsa, fen, bog and mire soils: bounded peat incubation responses'
started_at: '2026-12-11T16:02:40.691778Z'
finished_at: '2026-12-11T16:05:25Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source, original evidence and private proof
    assessment; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Four soil-material graphs add experimentally bounded CO2 responses from two
  primary studies. Palsa soil uses litter addition in active-layer peat. Fen and bog
  peat use surface-material temperature and headspace treatments; mire peat reuses
  the fen experiment. Native identities and separate provenance remain intact.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/b_horizon_subsoil.yaml
    sha256: b0f78e33392da6a84a30cd6ae0f03ace7ec93e452a84be55f17dea755236483e
    role: context
  - path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    sha256: 3d258c419b8d78b1c70c0d3061b87543daca1c6f0b29e8aea7ec7c9a37a8652f
    role: context
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/bog_peat_soil.yaml
    sha256: 00659abf3e71bfe8b6a1c872340ea69989f01bdc34da164408a127a2f3649c3d
    role: target
  - path: data/habitats/terrestrial/fen_peat_soil.yaml
    sha256: f4e844e6d62aa10a0c5fa87f3cb2629b953f77d0f95323bc768e9ff0329d5da7
    role: target
  - path: data/habitats/terrestrial/mire_peat_soil.yaml
    sha256: 93d69822a65a291b227278fe866878cc4015605fa72bb3374a0e39bc9b896876
    role: target
  - path: data/habitats/terrestrial/palsa_soil.yaml
    sha256: 8d34bd69035a35b51c17929ebbb66e1011a421458e88ce8af27a5eb3c459bb32
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.a369c928f0
  path: data/habitats/terrestrial/palsa_soil.yaml
  label: palsa soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.7aa9e7da9a
  path: data/habitats/terrestrial/fen_peat_soil.yaml
  label: fen peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.cdd860b392
  path: data/habitats/terrestrial/bog_peat_soil.yaml
  label: bog peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.3839b46c20
  path: data/habitats/terrestrial/mire_peat_soil.yaml
  label: mire peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/b_horizon_subsoil__3269183d.yaml
    role: Authoritative native input or schema
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Native causal overlay to create
scope:
  description: Four whole native records, exact authoritative rows, all fourteen proposed
    edges, selected original Methods/Results/Discussion and complete projected components.
  selection: Four graph-only soil-material owners outside the frozen thirty-owner
    application.
  coverage: full
  population_size: 4
  reviewed_target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  exclusions:
  - target: Mineral palsa soil, frozen permafrost, deeper peat, Kinoje Bog treatment
      responses and whole-ecosystem field effects
    reason: The inspected interventions concern active-layer palsa peat or Victor
      surface peat in laboratory microcosms. Other materials and nonresponsive strata
      are not generalized.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/term_requests.tsv
  locator: Four whole records and exact native rows
  summary: Palsa soil retains its soil parent; fen, bog and mire peat soils retain
    their peat-soil parent. Retired context-only parent exclusions remain retired.
    The bog 31 ORGANISM observation and palsa two-node source note remain unchanged;
    omitted zero counts are not fabricated.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 40debdc33d69e3a7cf39e2a697bdc87326733f42a478db2dea36d438d637122c
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fmolb.2025.1621357
  locator: Original XML Methods2.1-2.4 and Results3.2
  summary: Active-layer top 5 cm palsa peat receives ground Eriophorum litter or remains
    unamended. The 40-day oxic 10 C experiment supports a bulk CO2 response in this
    peat example of palsa soil, without mineral-soil, priming or metabolite-mediation
    generalization.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: ada688bdb90d9f3e4183f95ece5c106d0a3b2a5b63781f07770098e3e3546008
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmolb.2025.1621357
  locator: Original Figure3B
  summary: The plotted litter-amended peat produces more CO2 than peat-only controls.
    The article credits these gas data to Hough (2020). The separately prepared peat-palsa
    graph and this broader soil graph reuse one experiment.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: e2ad1c3d9f3f157fe22f70e5b721abaf439ee2f9da3b90d911724bd3c77a1aaf
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2012.00070
  locator: Original publisher XML, sampling and temperature/aeration Methods
  summary: One core per peatland; the selected Victor Fen and Victor Bog material
    is surface 0-10 cm peat. Randomly allocated microcosms receive 4/14 C and oxic/N2-exchanged
    anoxic treatments, with 3 microcosm replicates per treatment.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 5f0316fcc30e910b091da0ff1c7196aec26e48709c34f63a77b8500a9504d134
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2012.00070
  locator: Original Figure 4 and corresponding Results
  summary: At 270 h the oxic surface-peat CO2 endpoint is higher at 14 than 4 C in
    both Victor sites; oxic rates also exceed anoxic rates. Units are mgCO2 per g
    dry peat per day. Kinoje Bog and deeper-peat warming responses are excluded.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 786dde2b2d2568838fa5c16d7174033ca102e349e0dfa02b33422dba14219161
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2012.00070
  locator: Original Results and Environmental change Discussion
  summary: No temperature response in methane is reported, and enzyme measurements
    do not establish mediation of the CO2 response. Intermediate time 144/180 h and
    some CART count labels are inconsistent; qualitative 270-hour treatment directions
    are retained without reconstructing raw counts, P values or effect sizes.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 5f0316fcc30e910b091da0ff1c7196aec26e48709c34f63a77b8500a9504d134
- evidence_id: E7
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete four-owner native conservation proof
  summary: Only four causal_graphs fields change. All 3215 other complete concepts
    and every other target field are identical. Eight causal/strict checks and four
    closed-schema writes pass.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 1cf29e059ff6232d3d36f7e8c37711af9d06e61fa7c71502dcb554533102115c
- evidence_id: E8
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: All 4954 regular review files, including hidden and ignored entries, were
    searched for the exact four identifiers, labels and source paths, with no matches
    or read errors. This is not a literature-absence or independent-review claim.
  accessed_at: '2026-12-11T16:05:25Z'
  support: supports
  snapshot_sha256: 06f1c8ac2ff858e55eb386ae2bad56a677e045284d93cc5b75dab1a803fc2caa
findings:
- finding_id: F1
  issue_key: peat-soil-material-experimental-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Four soil-material owners lack bounded perturbation-response graphs
  description: Add the four experimentally scoped graph contexts. Preserve one-study
    reuse, material-versus-ecosystem distinctions, native parents, source counts and
    the stated assay limitations.
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Native causal overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed enrichment under the active goal; no structural
    schema defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.a369c928f0
  command: just validate-causal .temp/soil-causal-20261210/peat-soil-four-drafts/palsa_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: Terminal exit 0; log SHA256 c4fe382d29a98de0cd4cb93b4c35380f3dec30b0650ace9fdc744cd9679098d3
- check_id: C2
  name: baseline-strict habitatmech:GOLD.a369c928f0
  command: just validate-strict data/habitats/terrestrial/palsa_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  summary: Terminal exit 0; log SHA256 8bd6f1a4c86c698ed6dec26c11d4fa6ec7d8475aeba6fbccc8c8768b6e40b9c2
- check_id: C3
  name: candidate-schema habitatmech:GOLD.7aa9e7da9a
  command: just validate-causal .temp/soil-causal-20261210/peat-soil-four-drafts/fen_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: Terminal exit 0; log SHA256 822bb90e207a300bae7c07fd8a0bf02aad474375a6e4c3fcf2213ec56e265636
- check_id: C4
  name: baseline-strict habitatmech:GOLD.7aa9e7da9a
  command: just validate-strict data/habitats/terrestrial/fen_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  summary: Terminal exit 0; log SHA256 af16c9523d4a152b323254daed7ef63d34ae9d8504a5c96da00d33352dae3dcc
- check_id: C5
  name: candidate-schema habitatmech:GOLD.cdd860b392
  command: just validate-causal .temp/soil-causal-20261210/peat-soil-four-drafts/bog_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: Terminal exit 0; log SHA256 45eb222606d701d5ad1c5343e74c94b7c03053b290c7e82a8072e316865c3218
- check_id: C6
  name: baseline-strict habitatmech:GOLD.cdd860b392
  command: just validate-strict data/habitats/terrestrial/bog_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.cdd860b392
  summary: Terminal exit 0; log SHA256 0c5cc6113a6418776e46db2f3f973e70b85ad5a238484e34046934de20352720
- check_id: C7
  name: candidate-schema habitatmech:GOLD.3839b46c20
  command: just validate-causal .temp/soil-causal-20261210/peat-soil-four-drafts/mire_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: Terminal exit 0; log SHA256 b143511419cd879b03c106eb99210195fa80aa8ab6ca512286a7e9fe134409d6
- check_id: C8
  name: baseline-strict habitatmech:GOLD.3839b46c20
  command: just validate-strict data/habitats/terrestrial/mire_peat_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.3839b46c20
  summary: Terminal exit 0; log SHA256 81e0f981fa76567026240da1d92b0a3830f84b40a07d7e31ad906fcfede7a713
- check_id: C9
  name: Complete native conservation proof
  command: uv run python .temp/soil-causal-20261210/prove_peat_soil_four.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  summary: 3215 other complete concepts and all other target fields unchanged.
- check_id: C10
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  summary: Actual events/history, forced canaries, regeneration and applied gates
    remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Soil material and source preservation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E1
  - E2
  - E4
  - E7
  summary: The owners denote soil material. Sampled peat illustrates the broader palsa-soil
    or mire-soil class without merging it with narrower owners or with peatland ecosystems.
    All parents, synonyms, native events and separate source observations are preserved.
- assessment_id: A2
  area: graph
  topic: Controlled perturbation direction
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Palsa litter addition and Victor surface-peat temperature/headspace manipulations
    precede measured bulk CO2 responses. Fifteen nodes and fourteen edges contain
    explicit experimental context and direction; association networks or inferred
    enzymes are not causal intermediates.
- assessment_id: A3
  area: evidence
  topic: Site, depth, units and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E4
  - E5
  - E6
  summary: Victor surface 0-10 cm peat is selected. A single source core per site
    is distinguished from three microcosm replicates. The 270-hour units are mass
    of CO2, not carbon. Null responses elsewhere and source time/count inconsistencies
    limit generalization and quantitative reconstruction.
- assessment_id: A4
  area: provenance
  topic: Shared experiments are not independent replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: The palsa-soil graph shares the Ayala experiment with the separately prepared
    peat-palsa-soil graph. Mire peat reuses the Victor Fen experiment. Bog and fen
    are separately sampled materials from the same Preston study; there are two primary
    publications, not four independent studies.
- assessment_id: A5
  area: evidence
  topic: Original sources and registration
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  evidence_ids:
  - E2
  - E3
  - E4
  - E5
  summary: Original sources and relevant figures were inspected. The Preston XML explicitly
    licenses noncommercial distribution under CC BY-NC 3.0. XML and Figure 4 imports
    are durable and hash-verified, but publication returned pending; no sharing success
    is claimed.
actions:
- action_id: A1
  description: Re-prove and apply the four soil-material graphs against the actual
    later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a369c928f0
  - habitatmech:GOLD.7aa9e7da9a
  - habitatmech:GOLD.cdd860b392
  - habitatmech:GOLD.3839b46c20
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/palsa_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fen_peat_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bog_peat_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mire_peat_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all four native identities, parent sets, source observations and retirement
    history.
  - Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
  - Inspect all fifteen nodes and fourteen edges in forced canaries; retain exact
    material, assay and shared-study scope.
  - Pass causal, strict, evidence, history, reproduction, rendering and full QC gates,
    then save a linked applied review.
limitations:
- Private preparation outside frozen thirty-owner/twenty-eight-review plans; no maintained
  application, actual events/history or scientific-completion credit.
- Same-agent assessment, not independent peer review; original gas measurements were
  not reanalyzed.
- No exact field emission factor, sterile-control partition, named organism or enzyme-mediated
  pathway is established.
- The palsa source credits gas data to Hough (2020), whose dissertation was not inspected;
  the displayed published endpoint and Methods support the limited edge.
- Preston Methods give 144 h and Results 180 h for an intermediate sample. Some Figure
  4 observation counts do not sum to the root count. The 270-hour endpoint and qualitative
  treatment directions are used without repairing the publication.
- The fen and mire graphs share one experiment. The palsa graph likewise shares its
  experiment with an existing private preparation; this is not new independent replication.
- Selected source imports are locally durable; publication is pending.
- Full clean-baseline QC remains active; actual application gates remain pending.
links:
- https://doi.org/10.3389/fmolb.2025.1621357
- https://doi.org/10.3389/fmicb.2012.00070
- https://pubmed.ncbi.nlm.nih.gov/40919573/
- https://pubmed.ncbi.nlm.nih.gov/22393328/
```
