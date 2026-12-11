# Pasture and ranch soils: controlled wetting and measured CO2 response

- Review: 20261211T140627Z-pasture-ranch-soil-wetting-responses
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T14:03:14.479352Z
- Finished UTC: 2026-12-11T14:06:27Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four current livestock-soil owners have coherent native identities and lack graphs. One controlled water-addition study supports a qualitative bulk-soil CO2 pulse under explicit incubation conditions. Four graph-only drafts retain source counts, parents, lexical scope and complete record content. Shared-study provenance, pooled-soil replication and limits on microbial attribution remain explicit.

## Scope And Provenance

Four whole native records and all eight proposed edges, with bounded original-source assessment.

Selection: Current pasture soil, pasture agricultural soil, ranch soil and ranch agricultural soil owners, separately from the conservative thirty-owner application.
Coverage: full; 4 reviewed / 4 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005773 | data/habitats/terrestrial/pasture_soil.yaml | generated | pasture soil |
| habitatmech:GOLD.b43776b642 | data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml | generated | pasture agricultural soil |
| habitatmech:GOLD.b102e734ce | data/habitats/terrestrial/ranch_soil.yaml | generated | ranch soil |
| habitatmech:GOLD.84791b320c | data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml | generated | ranch agricultural soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| candidate-schema ENVO:00005773 | passed | True | ENVO:00005773 | Observed terminal exit 0; log SHA256 82f5781d936caf550dbb98a7057a817e7e8124df8cc017c75cd000980e516851 |
| baseline-strict ENVO:00005773 | passed | True | ENVO:00005773 | Observed terminal exit 0; log SHA256 0bbd286a5fe9d3c5bdc1766f81852481a85dabdbefdc051453ce02375df96970 |
| candidate-schema habitatmech:GOLD.b43776b642 | passed | True | habitatmech:GOLD.b43776b642 | Observed terminal exit 0; log SHA256 1c308af6ec3fc924cabefd0ea4150760806552389429d40148929e8cd73a5838 |
| baseline-strict habitatmech:GOLD.b43776b642 | passed | True | habitatmech:GOLD.b43776b642 | Observed terminal exit 0; log SHA256 c782342156eacd55877ba12284488c68c0960bbe5b0e98789c233e5e9a001ad5 |
| candidate-schema habitatmech:GOLD.b102e734ce | passed | True | habitatmech:GOLD.b102e734ce | Observed terminal exit 0; log SHA256 b2fffaedfeeab493e8d619cda1b84264b904ceccbcceb6eb9fd544ba46871f9a |
| baseline-strict habitatmech:GOLD.b102e734ce | passed | True | habitatmech:GOLD.b102e734ce | Observed terminal exit 0; log SHA256 67c695f80c7bd0b78acc7d50532dc5a4cbd7ac1d4845ec376889c1ad41c2b24d |
| candidate-schema habitatmech:GOLD.84791b320c | passed | True | habitatmech:GOLD.84791b320c | Observed terminal exit 0; log SHA256 41553e4bc33c6da0a96c2565ae837deb180e30aabb99578f69d48e6288831f82 |
| baseline-strict habitatmech:GOLD.84791b320c | passed | True | habitatmech:GOLD.84791b320c | Observed terminal exit 0; log SHA256 d631d66986dc9c3a83bafa50b04dd73b6f60fadebb50bf72f7f0242a6f61fb85 |
| Four-owner complete native projection proof | passed | True | ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c | Observed session 10417 exit 0; graph-only changes in four owners, all 3215 other complete concepts unchanged. |
| Actual application and publication gates | skipped | True | ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c | Private preparation only. Actual events/history, forced canaries, regeneration, applied checks and linked scientific assessment remain pending; baseline full QC is still running. |

## Scientific And Domain Assessments

### Four distinct livestock-soil owners

identity: supported. Targets: ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c.

Retain the exact pasture-soil class and three qualified minted materials. Cattle-grazed annual rangeland supports the livestock-forage land-use context of the experiment. This interpretation does not rename the study location, assert it was a GOLD sample, merge owners or equate whole grazing land with soil.

### Source observations and parent continuity

provenance: supported. Targets: ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c.

Preserve all five source observations, organism-count units, zero-count omission, independent BioSample inventories and native parents. Historical parent-preservation issue 2430 is closed and the valid soil parents remain present. No taxa or environmental ranges are added to record-level fields.

### Controlled wetting and bulk CO2

graph: supported. Targets: ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c.

The manipulated input is water addition; the endpoint is measured bulk-soil CO2 efflux with an observed pulse and decay. Use an environmental-parameter node for the endpoint and do not infer microbial-only respiration, priming, a nitrogen pathway, a gene/protein instance or an annual field response.

### One shared experiment and bounded replication

evidence: supported. Targets: ENVO:00005773, habitatmech:GOLD.b43776b642, habitatmech:GOLD.b102e734ce, habitatmech:GOLD.84791b320c.

Five incubation jars derive from soil composited by field treatment. They are not five independent field sites. All four graph owners reuse this experiment; neither the number of records nor their different labels creates independent scientific replication.

## Findings

### F1: Four livestock-soil records lack a scoped wetting-response graph

minor / open / confirmed; issue key: pasture-ranch-soil-wetting-co2-experiment-gap.

Add one experimental-context edge and one measured bulk-CO2 response edge to each target. The four compatible land-use records reuse one controlled cattle-grazed annual-rangeland experiment; they must not be counted as independent studies or imply different response strengths among record labels.

## Recommended Actions And Acceptance Checks

### A1

Apply the four graph-only additions after reassessing the actual later base.

- Re-prove all four candidates on the actual post-batch base.
- Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
- Inspect four forced canaries and preserve every other native record field.
- Keep the single-study status, treatment-pooled replication and measured-endpoint limits explicit.
- Pass causal, strict, evidence, history, reproduction, site and full-QC gates; save a linked applied scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/PATHS.tsv; Four whole current records and exact native definition/decision/GOLD/ontology rows | supports | Keep pasture soil as ENVO:00005773 and the three qualified minted owners. Preserve all five source observations, distinct six- and two-ORGANISM pasture paths, the one-ORGANISM agricultural pasture path, and omitted zero counts for both ranch records. BioSample counts are separate inventories and do not replace organism counts. Preserve all parents and the Pasture RELATED synonym. |
| E2 | https://doi.org/10.1890/12-0620.1; Ryals and Silver 2013 original PDF: Study sites, Experimental design, Soil greenhouse gas emissions Methods; selected Results and Discussion | supports | The valley site is long-standing cattle-grazed annual grassland in Browns Valley, with rotational grazing maintained during the field experiment. The selected laboratory assay composited soil by field treatment and incubated approximately 200 g soil in 0.9 L jars, with five jars per incubation treatment. Water addition was 40 mL to about 4% gravimetric dry-season moisture, with dark daily 20-35 C temperature variation and 30 days of gas measurement. The selected graph uses unamended soil only. |
| E3 | https://doi.org/10.1890/12-0620.1; Original Figure 3a and caption, printed page 52, visually inspected at 150 dpi | supports | The unamended control curve rises sharply after wetting and declines afterward. The caption P=0.018 for 22 days compares compost-amended and control soil, not wetting versus dry soil. Retain a qualitative bulk-CO2 pulse without an exact wetting P value, digitized peak, source-carbon partition or microbial-only attribution. The five jars do not represent five independent sites. |
| E4 | src/habitatmech/seed.py; Isolated complete-corpus proof and closed-schema projections | supports | All four targets change only by adding causal_graphs; all 3215 other complete concepts and every other target field remain identical. Eight candidate/strict checks passed. Each graph has three nodes and two cited edges. Shared scientific text was compared after explicit owner-ID/label normalization, and every target-specific projection component was inspected. |
| E5 | https://pubmed.ncbi.nlm.nih.gov/36389419/; Exact-ID Valency bibliographic record and abstract for the historical pasture definition source | supports | The cited paper concerns pasture soil under herbivore camping. Its abstract supports the broad pasture-material context; putative gene abundance and community-network interpretations are not adopted as causal or exact-protein edges. |
| E6 | https://pubmed.ncbi.nlm.nih.gov/38968891/; Exact-ID Valency bibliographic record and abstract for the historical ranch agricultural-soil definition source | supports | The cited paper concerns burned/grazed temperate rangeland and potential nitrogen-process assays. It is context for the existing definition and a future research lead; its abstract alone is not used for a new burn/grazing, denitrification or gene edge. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2430; Closed parent-preservation finding and current native ranch-soil parent set | supports | Issue 2430 required preserving valid inherited soil parents when adding definitions. It is currently CLOSED. The maintained ranch-soil record retains both ENVO:00001998 and ENVO:00005749, and this graph-only proof leaves them intact. |

## Limits And Additional Notes

- Private partial batch only. The four additions are outside the frozen thirty-owner application and twenty-eight-review save plan. No maintained graph, actual event/history or scientific-completion credit is claimed.
- Same-agent assessment, not independent peer review.
- All four whole maintained records, exact native rows and complete projection components were inspected. Selected original Methods/Results/Discussion and original Figure 3 were read; the entire paper and supplementary modeling data were not reanalyzed.
- The laboratory source is unamended annual-rangeland soil from one valley site. Habitat fit is a bounded interpretation of livestock-forage land use; the paper does not use each database label or establish effects unique to pasture versus ranch records.
- The five jars are subdivisions of treatment-composited soil. Sampling depth and root-removal details were not resolved for this incubation, and details from the separate soil-carbon protocol are not transferred.
- No isotope partition, killed-process control or exact microbial strain connects the bulk CO2 endpoint to a particular carbon pool, taxon, enzyme or protein.
- The caption significance tests concern compost-amended versus unamended soil. They are not adopted as significance tests for water addition, and field-level N2O/methane effects are not inferred.
- The licensed Wiley original PDF and its derived inspection page remain private and unregistered. They are not reported shared. The three explicitly restricted Eichorst, Romani and Nuccio sources remain local without upload retries.
- Historical definition-source abstracts were checked by exact PMID, but their full methods were not used for these new graph edges. A 2018 California report remains a lead because of unresolved replication details.
- A hidden/ignored-inclusive search of maintained causal overlays and structured reviews found no exact-target overlay or review for these four current owners. This is not a universal literature-absence claim.
- The pasture owner ENVO:00005773 is a current result of source routing; the older remaining-ID list does not establish its scientific completion. No completion credit is inherited from a retired alias.
- Baseline full QC is active. Actual curation events/history and applied quality gates remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T140627Z-pasture-ranch-soil-wetting-responses
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Pasture and ranch soils: controlled wetting and measured CO2 response'
started_at: '2026-12-11T14:03:14.479352Z'
finished_at: '2026-12-11T14:06:27Z'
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
summary: Four current livestock-soil owners have coherent native identities and lack
  graphs. One controlled water-addition study supports a qualitative bulk-soil CO2
  pulse under explicit incubation conditions. Four graph-only drafts retain source
  counts, parents, lexical scope and complete record content. Shared-study provenance,
  pooled-soil replication and limits on microbial attribution remain explicit.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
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
  - path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
    sha256: 415ab874702f22aa873f7b80373eb432b4e5d9fb13f785397fb1a01ce1727391
    role: target
  - path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
    sha256: 5814100e4941a3b9a5197ab0e492759a321c99b1a104fb2969b338b6ed2dc4d6
    role: target
  - path: data/habitats/terrestrial/pasture_soil.yaml
    sha256: 7d2d8a6e97da14ef0c693e4b2d66ff09af9ce6ff8580d7dd60cd8024fb27cbe6
    role: target
  - path: data/habitats/terrestrial/ranch_soil.yaml
    sha256: 4813ddfce0f7d76b6c6da2f3e18b32f587bd9bfa3b430cb34cfb4852e56756bc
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
- target_id: ENVO:00005773
  path: data/habitats/terrestrial/pasture_soil.yaml
  label: pasture soil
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
    path: curation/causal_graphs/pasture_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.b43776b642
  path: data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  label: pasture agricultural soil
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
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.b102e734ce
  path: data/habitats/terrestrial/ranch_soil.yaml
  label: ranch soil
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
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native causal overlay to create
- target_id: habitatmech:GOLD.84791b320c
  path: data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  label: ranch agricultural soil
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
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Native causal overlay to create
scope:
  description: Four whole native records and all eight proposed edges, with bounded
    original-source assessment.
  selection: Current pasture soil, pasture agricultural soil, ranch soil and ranch
    agricultural soil owners, separately from the conservative thirty-owner application.
  coverage: full
  population_size: 4
  reviewed_target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  exclusions:
  - target: Pasture O-horizon soil, pasture bulk soil and all other pasture/ranch
      compartments
    reason: This selected assay does not resolve a specific horizon or bulk-versus-root
      compartment. Other records require their own scope assessment; the already prepared
      pasture-bulk graph is separate.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/PATHS.tsv
  locator: Four whole current records and exact native definition/decision/GOLD/ontology
    rows
  summary: Keep pasture soil as ENVO:00005773 and the three qualified minted owners.
    Preserve all five source observations, distinct six- and two-ORGANISM pasture
    paths, the one-ORGANISM agricultural pasture path, and omitted zero counts for
    both ranch records. BioSample counts are separate inventories and do not replace
    organism counts. Preserve all parents and the Pasture RELATED synonym.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: cbb9e995355fa9d974f4012a20d965534e0dd8d1912df5d2eb5a8dfc33ddaf03
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: 'Ryals and Silver 2013 original PDF: Study sites, Experimental design,
    Soil greenhouse gas emissions Methods; selected Results and Discussion'
  summary: The valley site is long-standing cattle-grazed annual grassland in Browns
    Valley, with rotational grazing maintained during the field experiment. The selected
    laboratory assay composited soil by field treatment and incubated approximately
    200 g soil in 0.9 L jars, with five jars per incubation treatment. Water addition
    was 40 mL to about 4% gravimetric dry-season moisture, with dark daily 20-35 C
    temperature variation and 30 days of gas measurement. The selected graph uses
    unamended soil only.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: 589912e3a98dacc8aa25524699d27f36a9e0d3f7328247652ae8ed790530a3e6
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1890/12-0620.1
  locator: Original Figure 3a and caption, printed page 52, visually inspected at
    150 dpi
  summary: The unamended control curve rises sharply after wetting and declines afterward.
    The caption P=0.018 for 22 days compares compost-amended and control soil, not
    wetting versus dry soil. Retain a qualitative bulk-CO2 pulse without an exact
    wetting P value, digitized peak, source-carbon partition or microbial-only attribution.
    The five jars do not represent five independent sites.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: 594204bd231e68f01ad2c3865799d9ecd4b7bfb754dc2a2e32d8188985cec4eb
- evidence_id: E4
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Isolated complete-corpus proof and closed-schema projections
  summary: All four targets change only by adding causal_graphs; all 3215 other complete
    concepts and every other target field remain identical. Eight candidate/strict
    checks passed. Each graph has three nodes and two cited edges. Shared scientific
    text was compared after explicit owner-ID/label normalization, and every target-specific
    projection component was inspected.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: 15de5fb409e669209644b0959fc73ba1e0abaa8a1b07dbee7d5db06c31b3ce66
- evidence_id: E5
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/36389419/
  locator: Exact-ID Valency bibliographic record and abstract for the historical pasture
    definition source
  summary: The cited paper concerns pasture soil under herbivore camping. Its abstract
    supports the broad pasture-material context; putative gene abundance and community-network
    interpretations are not adopted as causal or exact-protein edges.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: 9eecff0f5498311877bc8d7b2cdc996b166d59e8369c3f37e3f94b80edf45f99
- evidence_id: E6
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/38968891/
  locator: Exact-ID Valency bibliographic record and abstract for the historical ranch
    agricultural-soil definition source
  summary: The cited paper concerns burned/grazed temperate rangeland and potential
    nitrogen-process assays. It is context for the existing definition and a future
    research lead; its abstract alone is not used for a new burn/grazing, denitrification
    or gene edge.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: c236087709937806a59c9fe030c197ba0ab5c604fd50b26a8e202d4ef43e3f2d
- evidence_id: E7
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2430
  locator: Closed parent-preservation finding and current native ranch-soil parent
    set
  summary: Issue 2430 required preserving valid inherited soil parents when adding
    definitions. It is currently CLOSED. The maintained ranch-soil record retains
    both ENVO:00001998 and ENVO:00005749, and this graph-only proof leaves them intact.
  accessed_at: '2026-12-11T14:06:27Z'
  support: supports
  snapshot_sha256: 4c0e6fa4c904689b47cd8c2e48e31d7343d9c017508a318af2a8d2675d4f0ace
findings:
- finding_id: F1
  issue_key: pasture-ranch-soil-wetting-co2-experiment-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Four livestock-soil records lack a scoped wetting-response graph
  description: Add one experimental-context edge and one measured bulk-CO2 response
    edge to each target. The four compatible land-use records reuse one controlled
    cattle-grazed annual-rangeland experiment; they must not be counted as independent
    studies or imply different response strengths among record labels.
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Native overlay to create
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md; docs/CURATION.md
  normalization_reason: Evidence-backed graph enrichment under the active goal; graph
    absence alone is not a schema defect.
checks:
- check_id: C1
  name: candidate-schema ENVO:00005773
  command: just validate-causal .temp/soil-causal-20261210/rangeland-wetting-drafts/pasture_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: Observed terminal exit 0; log SHA256 82f5781d936caf550dbb98a7057a817e7e8124df8cc017c75cd000980e516851
- check_id: C2
  name: baseline-strict ENVO:00005773
  command: just validate-strict data/habitats/terrestrial/pasture_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005773
  summary: Observed terminal exit 0; log SHA256 0bbd286a5fe9d3c5bdc1766f81852481a85dabdbefdc051453ce02375df96970
- check_id: C3
  name: candidate-schema habitatmech:GOLD.b43776b642
  command: just validate-causal .temp/soil-causal-20261210/rangeland-wetting-drafts/agricultural_land__3b8e1d48.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: Observed terminal exit 0; log SHA256 1c308af6ec3fc924cabefd0ea4150760806552389429d40148929e8cd73a5838
- check_id: C4
  name: baseline-strict habitatmech:GOLD.b43776b642
  command: just validate-strict data/habitats/terrestrial/agricultural_land__3b8e1d48.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b43776b642
  summary: Observed terminal exit 0; log SHA256 c782342156eacd55877ba12284488c68c0960bbe5b0e98789c233e5e9a001ad5
- check_id: C5
  name: candidate-schema habitatmech:GOLD.b102e734ce
  command: just validate-causal .temp/soil-causal-20261210/rangeland-wetting-drafts/ranch_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: Observed terminal exit 0; log SHA256 b2fffaedfeeab493e8d619cda1b84264b904ceccbcceb6eb9fd544ba46871f9a
- check_id: C6
  name: baseline-strict habitatmech:GOLD.b102e734ce
  command: just validate-strict data/habitats/terrestrial/ranch_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.b102e734ce
  summary: Observed terminal exit 0; log SHA256 67c695f80c7bd0b78acc7d50532dc5a4cbd7ac1d4845ec376889c1ad41c2b24d
- check_id: C7
  name: candidate-schema habitatmech:GOLD.84791b320c
  command: just validate-causal .temp/soil-causal-20261210/rangeland-wetting-drafts/agricultural_land__b27d5e0e.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: Observed terminal exit 0; log SHA256 41553e4bc33c6da0a96c2565ae837deb180e30aabb99578f69d48e6288831f82
- check_id: C8
  name: baseline-strict habitatmech:GOLD.84791b320c
  command: just validate-strict data/habitats/terrestrial/agricultural_land__b27d5e0e.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.84791b320c
  summary: Observed terminal exit 0; log SHA256 d631d66986dc9c3a83bafa50b04dd73b6f60fadebb50bf72f7f0242a6f61fb85
- check_id: C9
  name: Four-owner complete native projection proof
  command: uv run python .temp/soil-causal-20261210/prove_rangeland_wetting_graphs.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  summary: Observed session 10417 exit 0; graph-only changes in four owners, all 3215
    other complete concepts unchanged.
- check_id: C10
  name: Actual application and publication gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  summary: Private preparation only. Actual events/history, forced canaries, regeneration,
    applied checks and linked scientific assessment remain pending; baseline full
    QC is still running.
assessments:
- assessment_id: A1
  area: identity
  topic: Four distinct livestock-soil owners
  outcome: supported
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: Retain the exact pasture-soil class and three qualified minted materials.
    Cattle-grazed annual rangeland supports the livestock-forage land-use context
    of the experiment. This interpretation does not rename the study location, assert
    it was a GOLD sample, merge owners or equate whole grazing land with soil.
- assessment_id: A2
  area: provenance
  topic: Source observations and parent continuity
  outcome: supported
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E1
  - E4
  - E7
  summary: Preserve all five source observations, organism-count units, zero-count
    omission, independent BioSample inventories and native parents. Historical parent-preservation
    issue 2430 is closed and the valid soil parents remain present. No taxa or environmental
    ranges are added to record-level fields.
- assessment_id: A3
  area: graph
  topic: Controlled wetting and bulk CO2
  outcome: supported
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E2
  - E3
  - E4
  summary: The manipulated input is water addition; the endpoint is measured bulk-soil
    CO2 efflux with an observed pulse and decay. Use an environmental-parameter node
    for the endpoint and do not infer microbial-only respiration, priming, a nitrogen
    pathway, a gene/protein instance or an annual field response.
- assessment_id: A4
  area: evidence
  topic: One shared experiment and bounded replication
  outcome: supported
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  evidence_ids:
  - E2
  - E3
  summary: Five incubation jars derive from soil composited by field treatment. They
    are not five independent field sites. All four graph owners reuse this experiment;
    neither the number of records nor their different labels creates independent scientific
    replication.
actions:
- action_id: A1
  description: Apply the four graph-only additions after reassessing the actual later
    base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00005773
  - habitatmech:GOLD.b43776b642
  - habitatmech:GOLD.b102e734ce
  - habitatmech:GOLD.84791b320c
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/pasture_soil.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__3b8e1d48.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/ranch_soil.yaml
    role: Native overlay to create
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/agricultural_land__b27d5e0e.yaml
    role: Native overlay to create
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Re-prove all four candidates on the actual post-batch base.
  - Append four actual ADD_CAUSAL_GRAPH events and four append-only histories.
  - Inspect four forced canaries and preserve every other native record field.
  - Keep the single-study status, treatment-pooled replication and measured-endpoint
    limits explicit.
  - Pass causal, strict, evidence, history, reproduction, site and full-QC gates;
    save a linked applied scientific assessment.
limitations:
- Private partial batch only. The four additions are outside the frozen thirty-owner
  application and twenty-eight-review save plan. No maintained graph, actual event/history
  or scientific-completion credit is claimed.
- Same-agent assessment, not independent peer review.
- All four whole maintained records, exact native rows and complete projection components
  were inspected. Selected original Methods/Results/Discussion and original Figure
  3 were read; the entire paper and supplementary modeling data were not reanalyzed.
- The laboratory source is unamended annual-rangeland soil from one valley site. Habitat
  fit is a bounded interpretation of livestock-forage land use; the paper does not
  use each database label or establish effects unique to pasture versus ranch records.
- The five jars are subdivisions of treatment-composited soil. Sampling depth and
  root-removal details were not resolved for this incubation, and details from the
  separate soil-carbon protocol are not transferred.
- No isotope partition, killed-process control or exact microbial strain connects
  the bulk CO2 endpoint to a particular carbon pool, taxon, enzyme or protein.
- The caption significance tests concern compost-amended versus unamended soil. They
  are not adopted as significance tests for water addition, and field-level N2O/methane
  effects are not inferred.
- The licensed Wiley original PDF and its derived inspection page remain private and
  unregistered. They are not reported shared. The three explicitly restricted Eichorst,
  Romani and Nuccio sources remain local without upload retries.
- Historical definition-source abstracts were checked by exact PMID, but their full
  methods were not used for these new graph edges. A 2018 California report remains
  a lead because of unresolved replication details.
- A hidden/ignored-inclusive search of maintained causal overlays and structured reviews
  found no exact-target overlay or review for these four current owners. This is not
  a universal literature-absence claim.
- The pasture owner ENVO:00005773 is a current result of source routing; the older
  remaining-ID list does not establish its scientific completion. No completion credit
  is inherited from a retired alias.
- Baseline full QC is active. Actual curation events/history and applied quality gates
  remain pending.
links:
- https://doi.org/10.1890/12-0620.1
- https://pubmed.ncbi.nlm.nih.gov/36389419/
- https://pubmed.ncbi.nlm.nih.gov/38968891/
- https://github.com/CultureBotAI/HabitatMech/issues/2430
```
