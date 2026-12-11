# Four climate-qualified forest soils: scoped experimental response graphs

- Review: 20261211T145825Z-climate-qualified-forest-soil-experiments
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:55:42.216183Z
- Finished UTC: 2026-12-11T14:58:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Original experiments support four additions to boreal, temperate, tropical and subtropical forest-soil records. The graphs retain laboratory preparation, complete treatment regimes, measured or model-derived endpoints, and limits on replication and habitat scope.

## Scope And Provenance

Four whole current records, native inputs including retired exclusions, all 12 proposed edges, and relevant original Methods/Results/figures.

Selection: The current climate-qualified forest-soil material owners, outside the frozen thirty-owner batch.
Coverage: full; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.a653b66a73 | data/habitats/terrestrial/boreal_forest_soil.yaml | generated | boreal forest soil |
| habitatmech:GOLD.fa541933af | data/habitats/terrestrial/temperate_forest_soil.yaml | generated | temperate forest soil |
| habitatmech:GOLD.afbd4f90f7 | data/habitats/terrestrial/tropical_forest_soil.yaml | generated | tropical forest soil |
| habitatmech:GOLD.5276c32abd | data/habitats/terrestrial/subtropical_forest_soil.yaml | generated | subtropical forest soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema habitatmech:GOLD.a653b66a73 | passed | True | habitatmech:GOLD.a653b66a73 | Terminal exit 0; log SHA256 dcc78b7d60c1c1254669c5d2f1248f902f2f282466db6b0d81e340d749e1de6c |
| baseline-strict habitatmech:GOLD.a653b66a73 | passed | True | habitatmech:GOLD.a653b66a73 | Terminal exit 0; log SHA256 e858ceca8acc294dc255d479074d9d3de946b6729d9ee80066e1cf4988b64c29 |
| candidate-schema habitatmech:GOLD.fa541933af | passed | True | habitatmech:GOLD.fa541933af | Terminal exit 0; log SHA256 496efc3b738acfc895e2d6fc747990a5073dab1e74a3381ed45a5f789ebcccc4 |
| baseline-strict habitatmech:GOLD.fa541933af | passed | True | habitatmech:GOLD.fa541933af | Terminal exit 0; log SHA256 9560b542b8265fccdb3564c740fcedc10708b46138abb782436135e9e1ea9d13 |
| candidate-schema habitatmech:GOLD.afbd4f90f7 | passed | True | habitatmech:GOLD.afbd4f90f7 | Terminal exit 0; log SHA256 56ec98291a84c42f5f7d0c84b631dddfdd8fbc2bababd977f457329d94510928 |
| baseline-strict habitatmech:GOLD.afbd4f90f7 | passed | True | habitatmech:GOLD.afbd4f90f7 | Terminal exit 0; log SHA256 0691666e32460c316695ae8bad7047f3741b0e92aa331e4bf405d557a44659c6 |
| candidate-schema habitatmech:GOLD.5276c32abd | passed | True | habitatmech:GOLD.5276c32abd | Terminal exit 0; log SHA256 9797c5f5f105a527c840a29493b57fcc2fd89967e40d7fb009c8e59681568d70 |
| baseline-strict habitatmech:GOLD.5276c32abd | passed | True | habitatmech:GOLD.5276c32abd | Terminal exit 0; log SHA256 d07c65c14997a7c05b88cdcb2f184de28a82fd3e73097580902c7c88da47a1a9 |
| Four-owner isolated regeneration and field conservation | passed | True | habitatmech:GOLD.a653b66a73, habitatmech:GOLD.fa541933af, habitatmech:GOLD.afbd4f90f7, habitatmech:GOLD.5276c32abd | All 3215 other complete concepts and all other target fields unchanged. Four closed-schema projections verified. |
| Actual application gates | skipped | True | habitatmech:GOLD.a653b66a73, habitatmech:GOLD.fa541933af, habitatmech:GOLD.afbd4f90f7, habitatmech:GOLD.5276c32abd | Private preparation only. Actual events/history, canaries, regeneration and applied quality gates remain pending. |

## Scientific And Domain Assessments

### Climate-qualified soil materials

identity: supported. Targets: habitatmech:GOLD.a653b66a73, habitatmech:GOLD.fa541933af, habitatmech:GOLD.afbd4f90f7, habitatmech:GOLD.5276c32abd.

Each experimental site has the required forest-climate context. Soil and forest-soil parents, source observations and synonym exclusions remain unchanged. Selected mineral or bulk fractions are scoped examples of broader soil materials, not new claims about all their samples.

### Boreal endpoint-specific temperature and moisture responses

graph: supported. Targets: habitatmech:GOLD.a653b66a73.

Retain three separate response contrasts: overall temperature versus stabilized CO2, wettest treatment at 7 C versus stabilized CO2, and intermediate moisture at 21 C versus initial CO2. No enzyme mediation, taxon causality or field carbon budget is inferred.

### Temperate combined gap treatment

graph: supported. Targets: habitatmech:GOLD.fa541933af.

Large-gap felling plus surrounding debris removal supports a lower August biomass-C estimate in the bulk fraction. Transect positions are at and beyond the boundary. Treatment effects are not assigned separately to temperature, light, moisture or an enzyme.

### Glucose delivery and calculated priming

graph: supported. Targets: habitatmech:GOLD.afbd4f90f7, habitatmech:GOLD.5276c32abd.

Single versus divided glucose inputs support greater cumulative priming in each selected soil. Full pulse dose and timing are retained. Weekly additions are discrete pulses; modeled SOC-derived CO2 and net carbon balance are distinct quantities.

### Replication, evidence reuse and conserved observations

provenance: supported. Targets: habitatmech:GOLD.a653b66a73, habitatmech:GOLD.fa541933af, habitatmech:GOLD.afbd4f90f7, habitatmech:GOLD.5276c32abd.

Pooled laboratory jars are not independent field sites. Temperate soil reuses the Fei and Guan experiment already represented for bulk-soil owners. Tropical and subtropical arms share one publication. Graph count is not independent study count, and organism counts remain separate from raw BioSamples.

## Findings

### F1: Four forest-soil materials lack scoped experimental graphs

minor / open / confirmed; issue key: climate-qualified-forest-soil-experimental-graph-gaps.

Add the boreal temperature/moisture graph, temperate gap-treatment graph, and separate tropical/subtropical glucose-schedule graphs. Keep their soil identity, source observations, assay fractions and endpoint limits. The private drafts have not changed the maintained corpus.

## Recommended Actions And Acceptance Checks

### A1

Apply four graphs after re-proving the actual later base.

- Re-prove on the actual later base; retain five native source concepts across the four records and all unrelated fields.
- Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
- Inspect four forced canaries and retain all 12 supported edges with treatment and endpoint limits.
- Pass causal, strict, evidence, history, reproduction, rendering and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/boreal_forest_soil.yaml; All four whole maintained records and exact authoritative inputs | supports | Four minted forest-soil materials retain soil and forest-soil parents. Boreal soil has two reviewed source concepts, with one and three ORGANISM observations. Temperate and tropical soil each retain three ORGANISM observations; the subtropical record retains an uncounted attestation because the source count is zero. Raw BioSample counts of 106, 488 and 123 remain distinct from those organism observations. |
| E2 | curation/input_retirements.tsv; Exact matching retirement rows, verified against the source commit | supports | Historical soil-parent exclusions for the two boreal source concepts are retired. Their original rows remain preserved and inactive. The restored soil parent is appropriate to the material identity. Separate horizon records retain their independently reviewed boundaries. |
| E3 | https://doi.org/10.1093/femsec/fiag003; Original Methods, Table 2 and Respiration Results | supports | Pooled upper-30-cm mineral soil from four nearby Scots-pine locations in Finland was dried, sieved and rewetted before a crossed four-temperature/four-moisture incubation. Four jars per combination are laboratory aliquots. Initial and stabilized CO2 endpoints use different time windows. Nominal and achieved matric potentials differ. |
| E4 | https://doi.org/10.1093/femsec/fiag003; Original Figure 2, visually inspected | supports | Stabilized respiration increases overall across the temperature range. At 7 C the wettest treatment has lower stabilized CO2 than the other moisture arms. At 21 C the intermediate -10 kPa treatment has higher initial CO2 than -25 and -8 kPa, but not a significant difference from -14 kPa. No universally positive wetting response is supported. |
| E5 | https://doi.org/10.5424/fs/2025341-20913; Original Methods pages 3-5, Results page 9 and Figure 7a page 10 | supports | Warm-temperate plantation gaps were assigned in three replicate gaps per size, with closed-canopy controls. The selected 12 m-radius gap plus debris-removal treatment lowered August 2017 bulk-soil microbial biomass C. Samples came from the boundary and beyond the gap at 12, 24 and 36 m north, with five cores composited per station. The effect does not isolate canopy opening from debris removal. |
| E6 | https://doi.org/10.1111/gcb.12458; Original Materials and methods pages 3-4, Results page 5, Figure 1e-f page 6 and caption page 7 | supports | Tropical Xishuangbanna and subtropical Ailaoshan mineral soils received equal total glucose-C in single, monthly or weekly regimens. Single delivery produced greater cumulative isotope-partitioned SOC priming than repeated delivery in each soil arm. The priming endpoint subtracts glucose-derived CO2 and water-control CO2; it is not total respiration, an identified enzyme mechanism or stable carbon sequestration. |
| E7 | src/habitatmech/seed.py; Isolated four-owner complete-corpus proof, version 2 | supports | Four graph-only changes with 16 nodes and 12 edges preserve all 3215 other complete concepts and every other target field. Both internal and emitted attestations are conserved. Eight causal/strict gates exited zero and every projection was written through the closed-schema validator. |
| E8 | reviews/structured; Ignored-inclusive prior-review search | supports | All 4954 files in the maintained structured-review tree were traversed, including hidden and ignored entries. No exact-target or contextual identifier match was found for these four current owners. This is a limited repository-tree search, not a claim that no literature or external review exists. |

## Limits And Additional Notes

- Private partial preparation outside the frozen thirty-owner and twenty-eight-review plans. No maintained mutation or scientific-completion credit.
- Same-agent review, not independent peer review. Whole maintained records and relevant original Methods/Results/figures were inspected; raw experimental data were not reanalyzed.
- The boreal experiment used pooled nearby collections and prolonged transport/dry storage before incubation. Jar response rates are not in situ forest fluxes. The unavailable supplement is not used to fill missing methods.
- The temperate experiment concerns a warm-temperate plantation and the selected August 2017 bulk-soil biomass endpoint. The full felling/debris-removal treatment is retained; no universal seasonal or isolated canopy-opening effect is asserted.
- The Qiao study uses air-dried, sieved soil with added glucose at 20 C. The model partitions carbon sources and defines priming by a control subtraction. No live-root, climate-zone, taxon-specific or long-term sequestration mechanism is established.
- The institute-hosted Qiao original is an advance PDF with 2013 Wiley copyright and DOI; its bibliography publication year is 2014. No equivalence to final pagination is fabricated. Supplementary tables were not separately inspected.
- All four original source files match verified local library objects. Existing Gaimaro article/figure and Fei receipts remain publication-pending; the old Qiao receipt records deferred publication, which does not establish permanent exclusion from future synchronization. No upload or sync retry was made and no sharing success is claimed.
- The first private proof stopped on comparison of internal attestation order with serialized order in the merged boreal record. Version 2 compares each representation consistently and preserves the complete emitted-record equality check. This was a helper correction, not a change to source attestations or the graph.
- The full clean-baseline quality gate remains live. Applied gates and the linked applied scientific assessment remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T145825Z-climate-qualified-forest-soil-experiments
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Four climate-qualified forest soils: scoped experimental response graphs'
started_at: '2026-12-11T14:55:42.216183Z'
finished_at: '2026-12-11T14:58:25Z'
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
summary: Original experiments support four additions to boreal, temperate, tropical
  and subtropical forest-soil records. The graphs retain laboratory preparation, complete
  treatment regimes, measured or model-derived endpoints, and limits on replication
  and habitat scope.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    sha256: 2480f146eada37c97a1a4442b20caa05ffcb4efa6e76c96f876848346a30c7f6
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
  - path: data/habitats/terrestrial/boreal_forest_soil.yaml
    sha256: 6505231e085e8ee4646720332649d010f581729418435fb49d4a183c7701de9e
    role: target
  - path: data/habitats/terrestrial/subtropical_forest_soil.yaml
    sha256: 52a11352b74ed2d5805e7a45b7f52a997126fa633536ed6d2e2f097bac7cab6e
    role: target
  - path: data/habitats/terrestrial/temperate_forest_soil.yaml
    sha256: 7e06df3eee8784697687aeca04ef466f6a0c0cc2e3cbca4637da3d93eac5edd2
    role: target
  - path: data/habitats/terrestrial/tropical_forest_soil.yaml
    sha256: c9845eb01c97a77cefada2f67cf0277172926b5d9bfca5bcf29cf0d1e5fe07be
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
- target_id: habitatmech:GOLD.a653b66a73
  path: data/habitats/terrestrial/boreal_forest_soil.yaml
  label: boreal forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Inactive historical parent exclusions and retained source identities
- target_id: habitatmech:GOLD.fa541933af
  path: data/habitats/terrestrial/temperate_forest_soil.yaml
  label: temperate forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Inactive historical parent exclusions and retained source identities
- target_id: habitatmech:GOLD.afbd4f90f7
  path: data/habitats/terrestrial/tropical_forest_soil.yaml
  label: tropical forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Inactive historical parent exclusions and retained source identities
- target_id: habitatmech:GOLD.5276c32abd
  path: data/habitats/terrestrial/subtropical_forest_soil.yaml
  label: subtropical forest soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bulk_soil__865abf7b.yaml
    role: Authoritative input, schema or existing experiment reuse
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Inactive historical parent exclusions and retained source identities
scope:
  description: Four whole current records, native inputs including retired exclusions,
    all 12 proposed edges, and relevant original Methods/Results/figures.
  selection: The current climate-qualified forest-soil material owners, outside the
    frozen thirty-owner batch.
  coverage: full
  population_size: 4
  reviewed_target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  exclusions:
  - target: Forest biome and A, E, C or O horizon records
    reason: The selected experiments support forest-soil material; sampling depth
      alone does not identify a named horizon or a biome-level response.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/boreal_forest_soil.yaml
  locator: All four whole maintained records and exact authoritative inputs
  summary: Four minted forest-soil materials retain soil and forest-soil parents.
    Boreal soil has two reviewed source concepts, with one and three ORGANISM observations.
    Temperate and tropical soil each retain three ORGANISM observations; the subtropical
    record retains an uncounted attestation because the source count is zero. Raw
    BioSample counts of 106, 488 and 123 remain distinct from those organism observations.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: 90bafc46f05551fe003eef7efe5a4c16f31fab416e1faeb803e741ed9d7d6338
- evidence_id: E2
  kind: record_content
  reference: curation/input_retirements.tsv
  locator: Exact matching retirement rows, verified against the source commit
  summary: Historical soil-parent exclusions for the two boreal source concepts are
    retired. Their original rows remain preserved and inactive. The restored soil
    parent is appropriate to the material identity. Separate horizon records retain
    their independently reviewed boundaries.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: e8d97084c12ce44364b853904d2470b494f1357e973873e2f74485c098c2d06b
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiag003
  locator: Original Methods, Table 2 and Respiration Results
  summary: Pooled upper-30-cm mineral soil from four nearby Scots-pine locations in
    Finland was dried, sieved and rewetted before a crossed four-temperature/four-moisture
    incubation. Four jars per combination are laboratory aliquots. Initial and stabilized
    CO2 endpoints use different time windows. Nominal and achieved matric potentials
    differ.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: f03157b8b5588dbf1adf9865d9bada0aca59049847c009919c1130383064fba2
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiag003
  locator: Original Figure 2, visually inspected
  summary: Stabilized respiration increases overall across the temperature range.
    At 7 C the wettest treatment has lower stabilized CO2 than the other moisture
    arms. At 21 C the intermediate -10 kPa treatment has higher initial CO2 than -25
    and -8 kPa, but not a significant difference from -14 kPa. No universally positive
    wetting response is supported.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: 42b4d7e047863e1117b36d7023a9f3c27bbb83c4ada587e7d6cdb3aec67c6ec5
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.5424/fs/2025341-20913
  locator: Original Methods pages 3-5, Results page 9 and Figure 7a page 10
  summary: Warm-temperate plantation gaps were assigned in three replicate gaps per
    size, with closed-canopy controls. The selected 12 m-radius gap plus debris-removal
    treatment lowered August 2017 bulk-soil microbial biomass C. Samples came from
    the boundary and beyond the gap at 12, 24 and 36 m north, with five cores composited
    per station. The effect does not isolate canopy opening from debris removal.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: ff4c831ca69129752ba32e8628ceb10f5894ebcb0408544db1529d008afbcc74
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12458
  locator: Original Materials and methods pages 3-4, Results page 5, Figure 1e-f page
    6 and caption page 7
  summary: Tropical Xishuangbanna and subtropical Ailaoshan mineral soils received
    equal total glucose-C in single, monthly or weekly regimens. Single delivery produced
    greater cumulative isotope-partitioned SOC priming than repeated delivery in each
    soil arm. The priming endpoint subtracts glucose-derived CO2 and water-control
    CO2; it is not total respiration, an identified enzyme mechanism or stable carbon
    sequestration.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: fa0a2e074be03b9b2d308c4b8d4a9dcf8262aee043b77f558bee2939da232b81
- evidence_id: E7
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Isolated four-owner complete-corpus proof, version 2
  summary: Four graph-only changes with 16 nodes and 12 edges preserve all 3215 other
    complete concepts and every other target field. Both internal and emitted attestations
    are conserved. Eight causal/strict gates exited zero and every projection was
    written through the closed-schema validator.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: a5c20746b953cb452e84a7e41917b7d892789fda4c2d88ef2308e24194fcff84
- evidence_id: E8
  kind: validation
  reference: reviews/structured
  locator: Ignored-inclusive prior-review search
  summary: All 4954 files in the maintained structured-review tree were traversed,
    including hidden and ignored entries. No exact-target or contextual identifier
    match was found for these four current owners. This is a limited repository-tree
    search, not a claim that no literature or external review exists.
  accessed_at: '2026-12-11T14:58:25Z'
  support: supports
  snapshot_sha256: 705b7ce145d2c5645715062aa24800429570bc7f6d3fbbbba5553bad145f4e21
findings:
- finding_id: F1
  issue_key: climate-qualified-forest-soil-experimental-graph-gaps
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Four forest-soil materials lack scoped experimental graphs
  description: Add the boreal temperature/moisture graph, temperate gap-treatment
    graph, and separate tropical/subtropical glucose-schedule graphs. Keep their soil
    identity, source observations, assay fractions and endpoint limits. The private
    drafts have not changed the maintained corpus.
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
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
  normalization_reason: Evidence-backed enrichment under the active goal, not a schema
    defect.
checks:
- check_id: C1
  name: candidate-schema habitatmech:GOLD.a653b66a73
  command: just validate-causal .temp/soil-causal-20261210/climate-forest-soil-drafts/boreal_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  summary: Terminal exit 0; log SHA256 dcc78b7d60c1c1254669c5d2f1248f902f2f282466db6b0d81e340d749e1de6c
- check_id: C2
  name: baseline-strict habitatmech:GOLD.a653b66a73
  command: just validate-strict data/habitats/terrestrial/boreal_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  summary: Terminal exit 0; log SHA256 e858ceca8acc294dc255d479074d9d3de946b6729d9ee80066e1cf4988b64c29
- check_id: C3
  name: candidate-schema habitatmech:GOLD.fa541933af
  command: just validate-causal .temp/soil-causal-20261210/climate-forest-soil-drafts/temperate_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: Terminal exit 0; log SHA256 496efc3b738acfc895e2d6fc747990a5073dab1e74a3381ed45a5f789ebcccc4
- check_id: C4
  name: baseline-strict habitatmech:GOLD.fa541933af
  command: just validate-strict data/habitats/terrestrial/temperate_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.fa541933af
  summary: Terminal exit 0; log SHA256 9560b542b8265fccdb3564c740fcedc10708b46138abb782436135e9e1ea9d13
- check_id: C5
  name: candidate-schema habitatmech:GOLD.afbd4f90f7
  command: just validate-causal .temp/soil-causal-20261210/climate-forest-soil-drafts/tropical_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: Terminal exit 0; log SHA256 56ec98291a84c42f5f7d0c84b631dddfdd8fbc2bababd977f457329d94510928
- check_id: C6
  name: baseline-strict habitatmech:GOLD.afbd4f90f7
  command: just validate-strict data/habitats/terrestrial/tropical_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  summary: Terminal exit 0; log SHA256 0691666e32460c316695ae8bad7047f3741b0e92aa331e4bf405d557a44659c6
- check_id: C7
  name: candidate-schema habitatmech:GOLD.5276c32abd
  command: just validate-causal .temp/soil-causal-20261210/climate-forest-soil-drafts/subtropical_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: Terminal exit 0; log SHA256 9797c5f5f105a527c840a29493b57fcc2fd89967e40d7fb009c8e59681568d70
- check_id: C8
  name: baseline-strict habitatmech:GOLD.5276c32abd
  command: just validate-strict data/habitats/terrestrial/subtropical_forest_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.5276c32abd
  summary: Terminal exit 0; log SHA256 d07c65c14997a7c05b88cdcb2f184de28a82fd3e73097580902c7c88da47a1a9
- check_id: C9
  name: Four-owner isolated regeneration and field conservation
  command: uv run python .temp/soil-causal-20261210/prove_climate_forest_soil_graphs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  summary: All 3215 other complete concepts and all other target fields unchanged.
    Four closed-schema projections verified.
- check_id: C10
  name: Actual application gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  summary: Private preparation only. Actual events/history, canaries, regeneration
    and applied quality gates remain pending.
assessments:
- assessment_id: A1
  area: identity
  topic: Climate-qualified soil materials
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E6
  summary: Each experimental site has the required forest-climate context. Soil and
    forest-soil parents, source observations and synonym exclusions remain unchanged.
    Selected mineral or bulk fractions are scoped examples of broader soil materials,
    not new claims about all their samples.
- assessment_id: A2
  area: graph
  topic: Boreal endpoint-specific temperature and moisture responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a653b66a73
  evidence_ids:
  - E3
  - E4
  summary: 'Retain three separate response contrasts: overall temperature versus stabilized
    CO2, wettest treatment at 7 C versus stabilized CO2, and intermediate moisture
    at 21 C versus initial CO2. No enzyme mediation, taxon causality or field carbon
    budget is inferred.'
- assessment_id: A3
  area: graph
  topic: Temperate combined gap treatment
  outcome: supported
  target_ids:
  - habitatmech:GOLD.fa541933af
  evidence_ids:
  - E5
  summary: Large-gap felling plus surrounding debris removal supports a lower August
    biomass-C estimate in the bulk fraction. Transect positions are at and beyond
    the boundary. Treatment effects are not assigned separately to temperature, light,
    moisture or an enzyme.
- assessment_id: A4
  area: graph
  topic: Glucose delivery and calculated priming
  outcome: supported
  target_ids:
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E6
  summary: Single versus divided glucose inputs support greater cumulative priming
    in each selected soil. Full pulse dose and timing are retained. Weekly additions
    are discrete pulses; modeled SOC-derived CO2 and net carbon balance are distinct
    quantities.
- assessment_id: A5
  area: provenance
  topic: Replication, evidence reuse and conserved observations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  - E7
  summary: Pooled laboratory jars are not independent field sites. Temperate soil
    reuses the Fei and Guan experiment already represented for bulk-soil owners. Tropical
    and subtropical arms share one publication. Graph count is not independent study
    count, and organism counts remain separate from raw BioSamples.
actions:
- action_id: A1
  description: Apply four graphs after re-proving the actual later base.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.a653b66a73
  - habitatmech:GOLD.fa541933af
  - habitatmech:GOLD.afbd4f90f7
  - habitatmech:GOLD.5276c32abd
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/boreal_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/temperate_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tropical_forest_soil.yaml
    role: Native causal overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/subtropical_forest_soil.yaml
    role: Native causal overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove on the actual later base; retain five native source concepts across the
    four records and all unrelated fields.
  - Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
  - Inspect four forced canaries and retain all 12 supported edges with treatment
    and endpoint limits.
  - Pass causal, strict, evidence, history, reproduction, rendering and full quality
    gates; save a linked applied assessment.
limitations:
- Private partial preparation outside the frozen thirty-owner and twenty-eight-review
  plans. No maintained mutation or scientific-completion credit.
- Same-agent review, not independent peer review. Whole maintained records and relevant
  original Methods/Results/figures were inspected; raw experimental data were not
  reanalyzed.
- The boreal experiment used pooled nearby collections and prolonged transport/dry
  storage before incubation. Jar response rates are not in situ forest fluxes. The
  unavailable supplement is not used to fill missing methods.
- The temperate experiment concerns a warm-temperate plantation and the selected August
  2017 bulk-soil biomass endpoint. The full felling/debris-removal treatment is retained;
  no universal seasonal or isolated canopy-opening effect is asserted.
- The Qiao study uses air-dried, sieved soil with added glucose at 20 C. The model
  partitions carbon sources and defines priming by a control subtraction. No live-root,
  climate-zone, taxon-specific or long-term sequestration mechanism is established.
- The institute-hosted Qiao original is an advance PDF with 2013 Wiley copyright and
  DOI; its bibliography publication year is 2014. No equivalence to final pagination
  is fabricated. Supplementary tables were not separately inspected.
- All four original source files match verified local library objects. Existing Gaimaro
  article/figure and Fei receipts remain publication-pending; the old Qiao receipt
  records deferred publication, which does not establish permanent exclusion from
  future synchronization. No upload or sync retry was made and no sharing success
  is claimed.
- The first private proof stopped on comparison of internal attestation order with
  serialized order in the merged boreal record. Version 2 compares each representation
  consistently and preserves the complete emitted-record equality check. This was
  a helper correction, not a change to source attestations or the graph.
- The full clean-baseline quality gate remains live. Applied gates and the linked
  applied scientific assessment remain pending.
links:
- https://doi.org/10.1093/femsec/fiag003
- https://doi.org/10.5424/fs/2025341-20913
- https://doi.org/10.1111/gcb.12458
- https://pubmed.ncbi.nlm.nih.gov/24293210/
```
