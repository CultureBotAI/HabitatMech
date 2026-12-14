# Tundra area and biome: distinct owners and measured experimental endpoints

- Review: 20261212T121624Z-tundra-pair-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T12:11:12.794254Z
- Finished UTC: 2026-12-12T12:16:24.458876Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three current graphs retain twelve scoped evidence-backed edges. The area/soil source conflation and three earlier biome evidence defects are resolved locally. The biome remains SEEDED. Full current QC and native review persistence are pending; the separate organic-horizon findings are not disposed here.

## Scope And Provenance

Whole current area-of-tundra and tundra-biome records, three graphs with fifteen nodes and twelve edges, exact native sources and four scoped prior findings.

Selection: Two graph-bearing soil-priority owners changed after their saved scientific reviews.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000112 | data/habitats/terrestrial/area_of_tundra.yaml | generated | area of tundra |
| ENVO:01000180 | data/habitats/terrestrial/tundra_biome.yaml | generated | tundra biome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Both current strict records | passed | True | ENVO:00000112, ENVO:01000180 | Observed actual terminal session 36255 exit 0; log SHA256 9f99bb46496e49e82f4e837d2421184da360017ffe7ac8e4259f2c6017b2ef37. |
| Current area overlay | passed | True | ENVO:00000112 | Observed actual terminal session 17478 exit 0; log SHA256 525b4e758d6815df7f3828fdec5ba5489024747898ef0f705215363bddec79ab. |
| Current biome overlay | passed | True | ENVO:01000180 | Observed actual terminal session 92683 exit 0; log SHA256 a8a67e765b68cba5e3de9cffe1aea4f5bdf371a20f9ef6dbfc04f2bb30d50246. |
| Native current and historical projections | passed | True | ENVO:00000112, ENVO:01000180 | Observed actual terminal session 36181 exit 0; log SHA256 6525640656b35ff6b11699d84828f022f7417189baa7400784c9d9c7077b121d. |
| Complete current quality gate | unavailable | True | ENVO:00000112, ENVO:01000180 | Actual session 32292 remains live at frozen HEAD 98f7b6. No complete quality-gate pass or completed enrichment is claimed. |

## Scientific And Domain Assessments

### Area, biome and soil boundaries

identity: supported. Targets: ENVO:00000112, ENVO:01000180.

The area and biome retain different ontology identities and parent classes. GOLD soil observations now belong to tundra soil. Bulk soil inherits that material; organic horizon and permafrost use their own broader genera under REPLACE. Containment is not silently asserted as subclassing.

### Native status, source units and capped taxa

provenance: supported. Targets: ENVO:00000112, ENVO:01000180.

The area source has its ITEM review; the biome source has no ITEM decision and remains SEEDED. Each contains twenty-five ranked PREGO taxa, not its complete taxon pool. The area retains blank labels for 139174 and 3218; the biome retains blank 139174. No biological characteristic or mechanism is inferred from a score of four.

### Field warming and DNA measurements

graph: supported. Targets: ENVO:00000112, ENVO:01000180.

Both graphs preserve the same context-specific experimental comparison. Six fence-paired plots and separate depth analyses support the measured changes: deep Methanosarcinales relative abundance 0.54 to 1.61 percent and shallow CAZy annotation proportion plus 7.9 percent. The first denominator is total recovered bacterial/archaeal 16S fragments; the second uses Swiss-Prot annotations. No transcript, protein, enzyme rate or mediated greenhouse-gas claim is encoded.

### Independent acetate experiments

graph: supported. Targets: ENVO:01000180.

Teller and Council treatments remain distinct. The three-gram wet-soil, 26-mL, nitrogen-flushed incubations and sodium-acetate dose are stated. Teller day-180 methane is 50.3 versus 20.5 micromol per gram dry soil; Council day-60 methane is about 0.7 versus 2.1 and CO2 about 62 percent of control. The first sixty days in Teller do not show the same sustained enhancement. Sodium, pH, iron cycling and specific microbial mediators are not isolated.

### Retired composite and accession claims

evidence: supported. Targets: ENVO:01000180.

The four obsolete edges and four nodes are named in append-only corrective history. The retained graph identifier does not reactivate its former iron-redox mediation. Earlier history is not overwritten; the correction explicitly withdraws the global protein-absence inference.

### Scoped support and remaining review work

completeness: unknown. Targets: ENVO:00000112, ENVO:01000180.

All twelve current edges have inspected support at their stated scope. This does not establish exhaustive tundra mechanism coverage, validate every taxon, or dispose the separate organic-horizon findings. Fresh typed-ontology verification of the unchanged area synonyms was not performed.

## Findings

### F1: A GOLD soil concept is merged into a vegetated-area identity

major / resolved / confirmed; issue key: tundra-gold-soil-area-conflation.

The GOLD soil source is separated under its existing minted identifier, retains 98 ORGANISM assertions and has a soil genus. The area retains PREGO 73 TAXON assertions and only its vegetated-area parent. Child parent effects and the old GOLD URL destination were inspected; the latter resolves to live tundra soil.

Disposition: The GOLD soil source is separated under its existing minted identifier, retains 98 ORGANISM assertions and has a soil genus. The area retains PREGO 73 TAXON assertions and only its vegetated-area parent. Child parent effects and the old GOLD URL destination were inspected; the latter resolves to live tundra soil. Scoped local disposition only; external issue status and full-gate completion are unchanged.

### F2: Gene-family DNA abundance is encoded as expression

major / resolved / confirmed; issue key: tundra-metagenomic-abundance-as-expression.

The former Romanowicz expression edge and molecular node are explicitly retired. Current warming edges name DNA relative abundance or functional annotation proportions, and the gas experiment has separate measurement nodes.

Disposition: The former Romanowicz expression edge and molecular node are explicitly retired. Current warming edges name DNA relative abundance or functional annotation proportions, and the gas experiment has separate measurement nodes. Scoped local disposition only; external issue status and full-gate completion are unchanged.

### F3: Separate studies are joined into an unisolated iron-protein-methane mechanism

major / resolved / confirmed; issue key: tundra-composite-iron-methane-causal-scope.

The current graph separates controlled sodium-acetate comparisons by site and the CiPEHR field-warming comparison. No cross-study iron-cycling, protein or methanogenesis causal mediator is asserted.

Disposition: The current graph separates controlled sodium-acetate comparisons by site and the CiPEHR field-warming comparison. No cross-study iron-cycling, protein or methanogenesis causal mediator is asserted. Scoped local disposition only; external issue status and full-gate completion are unchanged.

### F4: Protein-example absence claim exceeds the documented search scope

minor / resolved / confirmed; issue key: tundra-uniprot-absence-scope.

The corrective native history explicitly states that no global absence of active UniProt accessions is asserted. The earlier historical note is retained as history, and no current protein node or unsupported accession absence claim remains.

Disposition: The corrective native history explicitly states that no global absence of active UniProt accessions is asserted. The earlier historical note is retained as history, and no current protein node or unsupported accession absence claim remains. Scoped local disposition only; external issue status and full-gate completion are unchanged.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/area_of_tundra.yaml; Whole current area record and all three graph edges | supports | Area of tundra is EXACT/REVIEWED, with only a vegetated-area parent and PREGO 73 TAXON assertions. Its graph root denotes the area despite a retained historical node-ID spelling. |
| E2 | data/habitats/terrestrial/tundra_biome.yaml; Whole current biome record, both graphs, nine edges and append-only history | supports | Tundra biome is EXACT/SEEDED with terrestrial-biome and tundra-ecosystem parents. Four obsolete iron/protein-chain edges and four nodes are explicitly retired; the historical accession-absence note is superseded. |
| E3 | https://doi.org/10.1073/pnas.1901307116; Johnston 2019 retained original HTML: selected site, sequencing, annotation and statistical Methods plus response Results; original Figures 1 and 3 visually reinspected | supports | The CiPEHR experiment uses six fence-paired warming/control plots in three blocks, with spring snow removal. After 4.5 years, 45-55 cm Methanosarcinales DNA relative abundance and 15-25 cm CAZy annotation proportions increased. Depths, denominators and mixed-model pairing remain separate. These are DNA measurements, not expression or isolated enzyme effects. |
| E4 | https://doi.org/10.1039/d0em00124d; Philben 2020 retained accepted manuscript: Methods 2.1-2.2, Results 3.2, Supplementary Table S1 and original Figure 1 visually reinspected | supports | Homogenized upper organic-horizon soils from Teller and Council received 9.2 micromol sodium acetate per gram wet soil or degassed-water control. Triplicate destructive microcosms at 8 C show increased Teller CO2/CH4 by 180 days and lower Council CO2/CH4 by 60 days. Gas totals are corrected for dissolved gas and normalized to dry soil; these endpoints are not field fluxes. |
| E5 | .temp/soil-causal-20261210/tundra-area-current-native-rows-98f7b6.json; Exact area-source decisions, source inventories, definition and retired-URL map | supports | GOLD.d808a23d62 is a distinct tundra-soil material with 98 ORGANISM assertions, while PREGO.3fc815db55 supplies the reviewed area. Later 455 BioSamples and 10 triad samples are not the same observation unit. The unqualified source label is retained in the attestation without asserting exact material synonymy. |
| E6 | .temp/soil-causal-20261210/tundra-biome-current-native-rows-98f7b6.json; Exact biome ontology and PREGO rows, including all twenty-five committed taxa | supports | The 1971-taxon summary and 2049 direct assertions differ. All twenty-five projected rows retain score and channel metadata; the source label for NCBITaxon:139174 is absent. This is association provenance, not causal support. |
| E7 | .temp/soil-causal-20261210/tundra-pair-current-context-v2-98f7b6.json; Four context definitions and parent lists, complete exact source-decision lookup and current redirect | supports | The split preserves soil, bulk-soil, organic-horizon and permafrost class distinctions. The old GOLD URL now targets live tundra soil. No decision row exists for exact native biome key PREGO.5d275865c4 in the fully read authoritative file, consistent with SEEDED status. |
| E8 | .temp/soil-causal-20261210/tundra-area-current-bridge-98f7b6.json; Current native projection and exact historical area comparison | supports | The area is byte-identical to native generation; changed fields are graphs, history, parent, source attestations and synonyms. |
| E9 | .temp/soil-causal-20261210/tundra-biome-current-bridge-98f7b6.json; Current native projection and exact historical biome comparison | supports | The biome is byte-identical to native generation; only graphs and history changed. The shared construction contains 3218 owners. |
| E10 | reviews/structured/20261210T121425Z-tundra-material-identity-audit/review.yaml; Whole earlier two-owner review; only F1 is reassessed for disposition | supports | The earlier source-identity finding concerns the area. Its two organic-horizon findings remain outside this two-target follow-up. |
| E11 | reviews/structured/20261210T115913Z-tundra-causal-evidence-audit/review.yaml; Whole earlier biome review and all three findings | supports | The earlier Romanowicz assessment distinguished genomic DNA from expression and found no isolated iron-protein-methane mediation. That source is reused as historical assessment; it was not freshly reread or turned into a global UniProt absence claim. |

## Limits And Additional Notes

- Partial same-agent follow-up; full QC remains running. This private draft is unsaved and earns no completed-enrichment credit.
- Selected original Johnston Methods and Results and original Figures 1 and 3 were reinspected; selected Philben Methods, Results, Supplementary Table S1 and Figure 1 were reinspected. No raw sequence or gas-data reanalysis was performed.
- Romanowicz 2023 is retained as a prior scientific assessment, not a freshly reinspected source. The narrow current intervention graphs do not establish the retired molecular mechanism or exhaustive protein coverage.
- The area predecessor also contains two organic-horizon findings. They are not superseded by this review. Only child identity and parent context was checked, without full child-graph review.
- The unchanged area ontology synonyms Arctic land and TundraEcosystem were not freshly verified for typed scope. PREGO variants remain related synonyms. The global synonym-extraction problem is not declared solved.
- Source taxon pools are capped at twenty-five displayed rows per owner and were not independently verified organism by organism. Missing upstream labels remain explicit.
- Retained Johnston and Philben original receipts report locally durable registration with publication pending; both local object hashes match. No upload or retry occurred, and all user-designated local-only sources remain local.
- Two diagnostic BeautifulSoup imports failed because the optional module is absent; the original HTML was inspected with the standard-library parser. An initial redirect lookup used the wrong directory; an ignore-independent search found and verified the actual pages/habitats path. Neither diagnostic was a scientific or quality-gate failure.
- The first draft validation rejected the non-native assessment outcome uncertain; it was corrected to the schema value unknown before the draft was produced. No scientific conclusion was changed by that vocabulary correction.
- No maintained edit, saved review, commit, push, provenance tag, issue mutation, merge or change to the exact eighteen-owner application sequence occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T121624Z-tundra-pair-current-applied-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Tundra area and biome: distinct owners and measured experimental endpoints'
started_at: '2026-12-12T12:11:12.794254Z'
finished_at: '2026-12-12T12:16:24.458876Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up of earlier scientific findings, current
    authoritative inputs and selected original evidence; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: Three current graphs retain twelve scoped evidence-backed edges. The area/soil
  source conflation and three earlier biome evidence defects are resolved locally.
  The biome remains SEEDED. Full current QC and native review persistence are pending;
  the separate organic-horizon findings are not disposed here.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/add-yaml-record/SKILL.md
    sha256: cf0871b27771864c2551ebf281ddb6e2b7c735957029669c117236f5e27eeb03
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/manage-identifiers/SKILL.md
    sha256: 104633f97017afc436c14da21cf92d3949bab8e3b577f2af1004129901f290bd
    role: context
  - path: curation/causal_graphs/area_of_tundra.yaml
    sha256: d2958c97c8c5d56acc5cd42c172cd561d58666ac1f850633149f600f07770c71
    role: context
  - path: curation/causal_graphs/tundra_biome.yaml
    sha256: 170c1b9a819cbcbbc2380cd6d1abc72c68e503905fc0e6081a93eeb054ae00a6
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/redirects_retracted.tsv
    sha256: 0f1e9af8881f5a5db19f87de06b3b3d1800cfac8101699b380388c0a1a1e9a19
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/RETIRED.tsv
    sha256: e1f5d932ca09b583879aa1e5c5725b7486dae03829d3b857b7742c6491e8501f
    role: context
  - path: data/habitats/terrestrial/area_of_tundra.yaml
    sha256: 4bc332f9a48945957a9a9713a1f081fa103e8b06f513d99274e53034c4bef241
    role: target
  - path: data/habitats/terrestrial/bulk_soil__9c49c281.yaml
    sha256: 36e03a1f9638a185633ebc8afaf3795c09645477c58d0e625f067f5eb9fa38af
    role: context
  - path: data/habitats/terrestrial/organic_layer.yaml
    sha256: cb5cf71dc57d61936b535c7238db8e513425e41fd811151c00e111c951ee2ae7
    role: context
  - path: data/habitats/terrestrial/permafrost__db55a8c6.yaml
    sha256: 011a73296a00f14d4525d1a8418615525dd01e69f29ec977f9416ec2369a21ed
    role: context
  - path: data/habitats/terrestrial/tundra_biome.yaml
    sha256: 6d7dee2d9b2856fe8e77dfc5b5043a19d104edf3c821ecd8de3ef5cc06727e3a
    role: target
  - path: data/habitats/terrestrial/tundra_soil.yaml
    sha256: c6a34999fd9b50d4a5207ee4099aac54941ca22ab42248ee686cb64429545a06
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
  - path: pages/habitats/tundra-habitatmech-gold-d808a23d62.html
    sha256: 4b23566958bd4facbe06f1da08efc4178fc8246543c6b6dc13f1c63dde1fab22
    role: context
  - path: pages/habitats/tundra-soil-habitatmech-gold-d808a23d62.html
    sha256: 44b4d7afb677a77d91d24c32837de1357317571bbbbdebe2ea036bd6229af6ce
    role: context
  - path: reviews/structured/20261210T115913Z-tundra-causal-evidence-audit/review.yaml
    sha256: 74a6c98ae7dbaed8e1131c9b4a72340507105691c113465aeab25811387f357a
    role: context
  - path: reviews/structured/20261210T121425Z-tundra-material-identity-audit/review.yaml
    sha256: 789246671e81c156f9be9cf7fb03be44b3e456938537aa6ed38dffdc21f12a41
    role: context
  - path: scripts/build_redirects.py
    sha256: 4b15f3417fe03ae3cc8e884adcbc331281f8ee62999e7520b2761c976a0aa3b7
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000112
  path: data/habitats/terrestrial/area_of_tundra.yaml
  label: area of tundra
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/area_of_tundra.yaml
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/redirects_retracted.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source, graph or routing input
- target_id: ENVO:01000180
  path: data/habitats/terrestrial/tundra_biome.yaml
  label: tundra biome
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source, graph or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source, graph or routing input
scope:
  description: Whole current area-of-tundra and tundra-biome records, three graphs
    with fifteen nodes and twelve edges, exact native sources and four scoped prior
    findings.
  selection: Two graph-bearing soil-priority owners changed after their saved scientific
    reviews.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00000112
  - ENVO:01000180
  exclusions:
  - target: Organic-horizon predecessor F2/F3 and complete reviews of the three GOLD
      soil children
    reason: Only identity and parent effects of the area/soil split are checked. These
      records are not targets; their remaining scientific findings require their own
      follow-ups.
  - target: Exhaustive tundra mechanisms, fresh protein-coverage searches and independent
      verification of all PREGO taxa
    reason: The inspected comparisons support bounded DNA and cumulative gas endpoints.
      They do not establish global coverage or molecular mediation.
checks:
- check_id: C1
  name: Both current strict records
  command: just validate-strict data/habitats/terrestrial/area_of_tundra.yaml data/habitats/terrestrial/tundra_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  summary: Observed actual terminal session 36255 exit 0; log SHA256 9f99bb46496e49e82f4e837d2421184da360017ffe7ac8e4259f2c6017b2ef37.
- check_id: C2
  name: Current area overlay
  command: just validate-causal curation/causal_graphs/area_of_tundra.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000112
  summary: Observed actual terminal session 17478 exit 0; log SHA256 525b4e758d6815df7f3828fdec5ba5489024747898ef0f705215363bddec79ab.
- check_id: C3
  name: Current biome overlay
  command: just validate-causal curation/causal_graphs/tundra_biome.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000180
  summary: Observed actual terminal session 92683 exit 0; log SHA256 a8a67e765b68cba5e3de9cffe1aea4f5bdf371a20f9ef6dbfc04f2bb30d50246.
- check_id: C4
  name: Native current and historical projections
  command: uv run python .temp/soil-causal-20261210/bridge_tundra_pair_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  summary: Observed actual terminal session 36181 exit 0; log SHA256 6525640656b35ff6b11699d84828f022f7417189baa7400784c9d9c7077b121d.
- check_id: C5
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  summary: Actual session 32292 remains live at frozen HEAD 98f7b6. No complete quality-gate
    pass or completed enrichment is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/area_of_tundra.yaml
  locator: Whole current area record and all three graph edges
  summary: Area of tundra is EXACT/REVIEWED, with only a vegetated-area parent and
    PREGO 73 TAXON assertions. Its graph root denotes the area despite a retained
    historical node-ID spelling.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 4bc332f9a48945957a9a9713a1f081fa103e8b06f513d99274e53034c4bef241
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/tundra_biome.yaml
  locator: Whole current biome record, both graphs, nine edges and append-only history
  summary: Tundra biome is EXACT/SEEDED with terrestrial-biome and tundra-ecosystem
    parents. Four obsolete iron/protein-chain edges and four nodes are explicitly
    retired; the historical accession-absence note is superseded.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 6d7dee2d9b2856fe8e77dfc5b5043a19d104edf3c821ecd8de3ef5cc06727e3a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1901307116
  locator: 'Johnston 2019 retained original HTML: selected site, sequencing, annotation
    and statistical Methods plus response Results; original Figures 1 and 3 visually
    reinspected'
  summary: The CiPEHR experiment uses six fence-paired warming/control plots in three
    blocks, with spring snow removal. After 4.5 years, 45-55 cm Methanosarcinales
    DNA relative abundance and 15-25 cm CAZy annotation proportions increased. Depths,
    denominators and mixed-model pairing remain separate. These are DNA measurements,
    not expression or isolated enzyme effects.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: ccd387f743758b05273bb0c0dd8c51246bee7a3735d8c12bd94a02e2a080d170
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1039/d0em00124d
  locator: 'Philben 2020 retained accepted manuscript: Methods 2.1-2.2, Results 3.2,
    Supplementary Table S1 and original Figure 1 visually reinspected'
  summary: Homogenized upper organic-horizon soils from Teller and Council received
    9.2 micromol sodium acetate per gram wet soil or degassed-water control. Triplicate
    destructive microcosms at 8 C show increased Teller CO2/CH4 by 180 days and lower
    Council CO2/CH4 by 60 days. Gas totals are corrected for dissolved gas and normalized
    to dry soil; these endpoints are not field fluxes.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 93bdae8e020546866574dbfd7aaa2d567e33c82bd8e2be1d84c2162fa92336d2
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/tundra-area-current-native-rows-98f7b6.json
  locator: Exact area-source decisions, source inventories, definition and retired-URL
    map
  summary: GOLD.d808a23d62 is a distinct tundra-soil material with 98 ORGANISM assertions,
    while PREGO.3fc815db55 supplies the reviewed area. Later 455 BioSamples and 10
    triad samples are not the same observation unit. The unqualified source label
    is retained in the attestation without asserting exact material synonymy.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 4445be05a5c916a3e9f7bad3016daca440e942f4f8d9cef6dba86417c6650370
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/tundra-biome-current-native-rows-98f7b6.json
  locator: Exact biome ontology and PREGO rows, including all twenty-five committed
    taxa
  summary: The 1971-taxon summary and 2049 direct assertions differ. All twenty-five
    projected rows retain score and channel metadata; the source label for NCBITaxon:139174
    is absent. This is association provenance, not causal support.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 29c2041d9835f728c48db767c16e150f102e0b59a707e7c9a9c19a10c2ad3d12
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/tundra-pair-current-context-v2-98f7b6.json
  locator: Four context definitions and parent lists, complete exact source-decision
    lookup and current redirect
  summary: The split preserves soil, bulk-soil, organic-horizon and permafrost class
    distinctions. The old GOLD URL now targets live tundra soil. No decision row exists
    for exact native biome key PREGO.5d275865c4 in the fully read authoritative file,
    consistent with SEEDED status.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 4fdc384a0b692e77341d0c3bc5116730a5b3d819cb2fa7a50e3615f3c56ad8c1
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/tundra-area-current-bridge-98f7b6.json
  locator: Current native projection and exact historical area comparison
  summary: The area is byte-identical to native generation; changed fields are graphs,
    history, parent, source attestations and synonyms.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: e9ca6e2e163dafa51ac1e71d5c47561a3515924bfb4011736f76f29b265b2360
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/tundra-biome-current-bridge-98f7b6.json
  locator: Current native projection and exact historical biome comparison
  summary: The biome is byte-identical to native generation; only graphs and history
    changed. The shared construction contains 3218 owners.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 4397b59603ff64748cd1a47f62700e2785671fa7120279c84f6a18278f520eb8
- evidence_id: E10
  kind: prior_review
  reference: reviews/structured/20261210T121425Z-tundra-material-identity-audit/review.yaml
  locator: Whole earlier two-owner review; only F1 is reassessed for disposition
  summary: The earlier source-identity finding concerns the area. Its two organic-horizon
    findings remain outside this two-target follow-up.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 789246671e81c156f9be9cf7fb03be44b3e456938537aa6ed38dffdc21f12a41
- evidence_id: E11
  kind: prior_review
  reference: reviews/structured/20261210T115913Z-tundra-causal-evidence-audit/review.yaml
  locator: Whole earlier biome review and all three findings
  summary: The earlier Romanowicz assessment distinguished genomic DNA from expression
    and found no isolated iron-protein-methane mediation. That source is reused as
    historical assessment; it was not freshly reread or turned into a global UniProt
    absence claim.
  accessed_at: '2026-12-12T12:16:24.458876Z'
  support: supports
  snapshot_sha256: 74a6c98ae7dbaed8e1131c9b4a72340507105691c113465aeab25811387f357a
assessments:
- assessment_id: A1
  area: identity
  topic: Area, biome and soil boundaries
  outcome: supported
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
  - E5
  - E7
  - E8
  - E9
  summary: The area and biome retain different ontology identities and parent classes.
    GOLD soil observations now belong to tundra soil. Bulk soil inherits that material;
    organic horizon and permafrost use their own broader genera under REPLACE. Containment
    is not silently asserted as subclassing.
- assessment_id: A2
  area: provenance
  topic: Native status, source units and capped taxa
  outcome: supported
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E7
  summary: The area source has its ITEM review; the biome source has no ITEM decision
    and remains SEEDED. Each contains twenty-five ranked PREGO taxa, not its complete
    taxon pool. The area retains blank labels for 139174 and 3218; the biome retains
    blank 139174. No biological characteristic or mechanism is inferred from a score
    of four.
- assessment_id: A3
  area: graph
  topic: Field warming and DNA measurements
  outcome: supported
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  evidence_ids:
  - E1
  - E2
  - E3
  summary: 'Both graphs preserve the same context-specific experimental comparison.
    Six fence-paired plots and separate depth analyses support the measured changes:
    deep Methanosarcinales relative abundance 0.54 to 1.61 percent and shallow CAZy
    annotation proportion plus 7.9 percent. The first denominator is total recovered
    bacterial/archaeal 16S fragments; the second uses Swiss-Prot annotations. No transcript,
    protein, enzyme rate or mediated greenhouse-gas claim is encoded.'
- assessment_id: A4
  area: graph
  topic: Independent acetate experiments
  outcome: supported
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E2
  - E4
  summary: Teller and Council treatments remain distinct. The three-gram wet-soil,
    26-mL, nitrogen-flushed incubations and sodium-acetate dose are stated. Teller
    day-180 methane is 50.3 versus 20.5 micromol per gram dry soil; Council day-60
    methane is about 0.7 versus 2.1 and CO2 about 62 percent of control. The first
    sixty days in Teller do not show the same sustained enhancement. Sodium, pH, iron
    cycling and specific microbial mediators are not isolated.
- assessment_id: A5
  area: evidence
  topic: Retired composite and accession claims
  outcome: supported
  target_ids:
  - ENVO:01000180
  evidence_ids:
  - E2
  - E9
  - E11
  summary: The four obsolete edges and four nodes are named in append-only corrective
    history. The retained graph identifier does not reactivate its former iron-redox
    mediation. Earlier history is not overwritten; the correction explicitly withdraws
    the global protein-absence inference.
- assessment_id: A6
  area: completeness
  topic: Scoped support and remaining review work
  outcome: unknown
  target_ids:
  - ENVO:00000112
  - ENVO:01000180
  evidence_ids:
  - E3
  - E4
  - E7
  - E10
  - E11
  summary: All twelve current edges have inspected support at their stated scope.
    This does not establish exhaustive tundra mechanism coverage, validate every taxon,
    or dispose the separate organic-horizon findings. Fresh typed-ontology verification
    of the unchanged area synonyms was not performed.
findings:
- finding_id: F1
  issue_key: tundra-gold-soil-area-conflation
  category: identity
  severity: major
  status: resolved
  certainty: confirmed
  title: A GOLD soil concept is merged into a vegetated-area identity
  description: The GOLD soil source is separated under its existing minted identifier,
    retains 98 ORGANISM assertions and has a soil genus. The area retains PREGO 73
    TAXON assertions and only its vegetated-area parent. Child parent effects and
    the old GOLD URL destination were inspected; the latter resolves to live tundra
    soil.
  target_ids:
  - ENVO:00000112
  field_paths:
  - identifier
  - source_attestations
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  - E11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact GOLD source-concept identity decision
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native material definition and strictly broader genus
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact-source context-parent suppression when required
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2388
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T121425Z-tundra-material-identity-audit
    finding_id: F1
  disposition_reason: The GOLD soil source is separated under its existing minted
    identifier, retains 98 ORGANISM assertions and has a soil genus. The area retains
    PREGO 73 TAXON assertions and only its vegetated-area parent. Child parent effects
    and the old GOLD URL destination were inspected; the latter resolves to live tundra
    soil. Scoped local disposition only; external issue status and full-gate completion
    are unchanged.
- finding_id: F2
  issue_key: tundra-metagenomic-abundance-as-expression
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Gene-family DNA abundance is encoded as expression
  description: The former Romanowicz expression edge and molecular node are explicitly
    retired. Current warming edges name DNA relative abundance or functional annotation
    proportions, and the gas experiment has separate measurement nodes.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.edges
  - causal_graphs.nodes
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  - E11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T115913Z-tundra-causal-evidence-audit
    finding_id: F1
  disposition_reason: The former Romanowicz expression edge and molecular node are
    explicitly retired. Current warming edges name DNA relative abundance or functional
    annotation proportions, and the gas experiment has separate measurement nodes.
    Scoped local disposition only; external issue status and full-gate completion
    are unchanged.
- finding_id: F3
  issue_key: tundra-composite-iron-methane-causal-scope
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Separate studies are joined into an unisolated iron-protein-methane mechanism
  description: The current graph separates controlled sodium-acetate comparisons by
    site and the CiPEHR field-warming comparison. No cross-study iron-cycling, protein
    or methanogenesis causal mediator is asserted.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.description
  - causal_graphs.edges
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  - E11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T115913Z-tundra-causal-evidence-audit
    finding_id: F2
  disposition_reason: The current graph separates controlled sodium-acetate comparisons
    by site and the CiPEHR field-warming comparison. No cross-study iron-cycling,
    protein or methanogenesis causal mediator is asserted. Scoped local disposition
    only; external issue status and full-gate completion are unchanged.
- finding_id: F4
  issue_key: tundra-uniprot-absence-scope
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Protein-example absence claim exceeds the documented search scope
  description: The corrective native history explicitly states that no global absence
    of active UniProt accessions is asserted. The earlier historical note is retained
    as history, and no current protein node or unsupported accession absence claim
    remains.
  target_ids:
  - ENVO:01000180
  field_paths:
  - causal_graphs.nodes.description
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E7
  - E8
  - E9
  - E10
  - E11
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/tundra_biome.yaml
    role: authoritative mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2387
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T115913Z-tundra-causal-evidence-audit
    finding_id: F3
  disposition_reason: The corrective native history explicitly states that no global
    absence of active UniProt accessions is asserted. The earlier historical note
    is retained as history, and no current protein node or unsupported accession absence
    claim remains. Scoped local disposition only; external issue status and full-gate
    completion are unchanged.
actions: []
limitations:
- Partial same-agent follow-up; full QC remains running. This private draft is unsaved
  and earns no completed-enrichment credit.
- Selected original Johnston Methods and Results and original Figures 1 and 3 were
  reinspected; selected Philben Methods, Results, Supplementary Table S1 and Figure
  1 were reinspected. No raw sequence or gas-data reanalysis was performed.
- Romanowicz 2023 is retained as a prior scientific assessment, not a freshly reinspected
  source. The narrow current intervention graphs do not establish the retired molecular
  mechanism or exhaustive protein coverage.
- The area predecessor also contains two organic-horizon findings. They are not superseded
  by this review. Only child identity and parent context was checked, without full
  child-graph review.
- The unchanged area ontology synonyms Arctic land and TundraEcosystem were not freshly
  verified for typed scope. PREGO variants remain related synonyms. The global synonym-extraction
  problem is not declared solved.
- Source taxon pools are capped at twenty-five displayed rows per owner and were not
  independently verified organism by organism. Missing upstream labels remain explicit.
- Retained Johnston and Philben original receipts report locally durable registration
  with publication pending; both local object hashes match. No upload or retry occurred,
  and all user-designated local-only sources remain local.
- Two diagnostic BeautifulSoup imports failed because the optional module is absent;
  the original HTML was inspected with the standard-library parser. An initial redirect
  lookup used the wrong directory; an ignore-independent search found and verified
  the actual pages/habitats path. Neither diagnostic was a scientific or quality-gate
  failure.
- The first draft validation rejected the non-native assessment outcome uncertain;
  it was corrected to the schema value unknown before the draft was produced. No scientific
  conclusion was changed by that vocabulary correction.
- No maintained edit, saved review, commit, push, provenance tag, issue mutation,
  merge or change to the exact eighteen-owner application sequence occurred.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T121425Z-tundra-material-identity-audit
  relationship: Follow-up of F1 only for ENVO:00000112; F2/F3 for the separate organic
    horizon are explicitly outside this disposition.
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T115913Z-tundra-causal-evidence-audit
  relationship: Current applied follow-up of all three biome findings.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2388
- https://github.com/CultureBotAI/HabitatMech/issues/2387
```
