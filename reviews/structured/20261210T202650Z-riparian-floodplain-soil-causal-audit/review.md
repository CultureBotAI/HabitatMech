# Riparian and floodplain soils: assay scope, citations and hierarchy audit

- Review: 20261210T202650Z-riparian-floodplain-soil-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:24:36Z
- Finished UTC: 2026-12-10T20:26:50Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two private graphs have support for the same controlled stream-water assay in riparian-zone and floodplain soil contexts. Three confirmed findings require four note repairs and one guarded parent exclusion. Unclassified riparian soil retains an applicability gap; definitions and publication QC remain incomplete.

## Scope And Provenance

All three whole records, native source and parent context, every candidate graph edge and each exact note defect.

Selection: Three additional graphless soil-priority records adjacent to the completed riverside assessment.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base c907ffbe9366d17a9e5dfafe9cf482a69ffe221d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |
| habitatmech:GOLD.03424a981f | data/habitats/terrestrial/soil__f9434ce0.yaml | generated | Soil |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Whole current target strict checks | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | All three complete current records pass native strict validation. |
| Private graph validation | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f | Two two-edge drafts validated and were read in full. The unclassified record has no candidate graph. |
| Parent exclusion counterfactual and exact ontology labels | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f | Native ingest_gold confirms the minimal parent delta; OAK and the committed slice agree on the four inspected labels. Arbitrary prose is not assumed to be covered by normal product-label gates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | The retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass. |

## Scientific And Domain Assessments

### Overlapping material contexts and separate source identities

identity: supported. Targets: habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa.

Riparian-zone soil and floodplain soil both encompass the selected constructed streamside-soil experiment. Keep their source mints and native status. A shared experiment does not prove record synonymy. The unclassified definition introduces an absence-of-classification condition that is not established for the experimental samples.

### Exact citations and explanatory ontology identity

evidence: concern. Targets: habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.e87336ed95.

Replace the unrelated pair in four notes, explicitly limiting the replacements to riparian-soil context. Remove only the incorrect ENVO:01000256 parenthetical from the two riparian-zone notes. Other cells and current definitions remain unchanged.

### Containing floodplain versus soil superclass

grounding: concern. Targets: habitatmech:GOLD.03424a981f.

Exclude only the exact GOLD floodplain contribution. Preserve the independent soil parent and the source-qualified NARROW/SEEDED record; no definition is invented for this hierarchy repair.

### Two contextual projections of one controlled assay

graph: supported. Targets: habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f.

Each graph has one source-context edge and one supported +SW-versus-Dry response. Five site composites, pooled cores and laboratory acetylene/chloramphenicol conditions remain explicit. Water addition does not isolate nitrate, moisture, inoculation or redox. These are the same experimental observations, not two independent confirmations.

### Unclassified riparian-soil applicability gap

completeness: concern. Targets: habitatmech:GOLD.0a25c948fa.

Retain an explicit graph gap while correcting the false citations. The selected source does not establish that its soil lacks a pedological or vegetation classification. Neither a provenance branch nor an empty literature search proves a distinct mechanism or justifies a merge. Identity reconciliation and appropriate evidence remain open.

## Findings

### F1: Two riparian-soil records cite unrelated publications

major / open / confirmed; issue key: riparian-soils-unrelated-citation-pairs.

PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370 identify different surgery and chemistry papers. Four maintained notes propagate that irrelevant pair into two records.

### F2: Floodplain soil inherits the containing landform as a strict parent

major / open / confirmed; issue key: gold-03424a981f-floodplain-context-parent.

The soil material inherits habitatmech:GOLD.2a339523f6 from its GOLD path. A floodplain area is containing context, not a strictly broader material class.

### F3: Riparian-zone notes misidentify mineral material as a landform

major / open / confirmed; issue key: gold-e87336ed95-riparian-mineral-material-id.

Two maintained explanatory notes identify a riparian landform with ENVO:01000256, whose actual canonical label is mineral material. The record's real soil parent remains correct.

## Recommended Actions And Acceptance Checks

### A1

Apply both two-edge overlays, four note repairs and one exact parent exclusion, preserving the unclassified graph gap.

- Append seven actual native histories: two overlays, four note cells and one parent exclusion.
- Inspect forced canaries for all three targets; unclassified riparian soil must remain graphless with only generated note-history changes.
- Verify exact source-table cells, minimal parent change, all source units/statuses, reproduction, affected tests, strict records, ontology/evidence, histories, site and term-request products.
- Save applied finding dispositions while preserving classification, definition and publication limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_zone.yaml; data/habitats/terrestrial/soil__f9434ce0.yaml; data/habitats/terrestrial/riparian_soil.yaml; All three whole records; raw GOLD rows 1607,1686,1709; decisions 171,1304; definitions 263,377; label exclusions 118,168; PATHS 1281,1339,3021 | supports | Floodplain soil has two GOLD nodes and NARROW/SEEDED status; riparian-zone soil has two nodes and unclassified riparian soil one, both UNGROUNDED/REVIEWED. All three omit zero assertion counts. Separate riparian-zone biosample context counts 129, while triads summarize 128 samples and two studies: broad terrestrial biome, local river bank, medium soil. These roles/counts are not identity replacements or summable quantities. Bounded ignored-inclusive searches found no existing overlays or directly targeted native reviews. |
| E2 | https://doi.org/10.1029/2012JG001950; Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9; Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure 4a | supports | Five site composites of pooled shallow floodplain cores were tested in laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates. This is an experimental water-addition response in constructed streamside soil, not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen flux. The source disagrees on the post-flood date; no exact elapsed interval is inferred. |
| E3 | https://doi.org/10.1371/journal.pone.0105149; Manis et al. 2014, PMID 25171209; original publisher XML Study Site and Experimental Design and Flood Experiment; publisher Methods also inspected through Tavily | supports | The study distinguishes riparian-bench soil outside the channel from channel sediments. Its three-day flooding intervention did not yield significant flooded-versus-control pairwise denitrification or nosZ/16S responses. It supports material context and limits generalization; no positive causal edge is derived from its abstract wording. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/; Exact CBORG Valency PMID/DOI lookups and returned titles | supports | PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668. The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim. |
| E5 | src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; Native GOLD resolver and private exact-source counterfactual | supports | The Floodplain &gt; Soil source path contributes the containing floodplain mint as a strict parent. One guarded exclusion removes that parent while preserving the independent soil parent, source attestations, NARROW status and category. Only parents and exclusion bookkeeping change. |
| E6 | http://purl.obolibrary.org/obo/ENVO_01000256; Committed ontology slice and exact OAK labels through configured sqlite:obo:envo adapter, exit 0 | supports | ENVO:01000256 is mineral material, not a riparian landform. The lookup also returns soil, flood plain and river bank for their actual identifiers. Remove the erroneous explanatory parenthetical in the two riparian-zone notes without substituting a guessed term or changing the real soil parent. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2410; https://github.com/CultureBotAI/HabitatMech/issues/2411; https://github.com/CultureBotAI/HabitatMech/issues/2412; Issues #2410, #2411, #2412; exact body and OPEN-state readbacks | supports | Three separate confirmed findings record the unrelated references, material-versus-landform parent error and wrong ontology identifier in prose. Bounded all-state exact-target and identifier searches found no prior matching issues. |
| E8 | reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml; Preceding riverside-soil assessment of the same selected experiment | supports | The two candidates reuse the already inspected Roley experiment for two independently assessed material contexts. They are not additional experimental replications or evidence that the source-qualified records should be merged. |

## Limits And Additional Notes

- Same-agent review, not independent peer review.
- A one-stream laboratory contrast does not establish a universal effect of river flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results and Figure 4a identify July. This unresolved inconsistency does not alter the within-date contrast; no exact post-flood duration is asserted.
- The text reports P &lt; 0.02 for the selected pairwise comparisons; Figure 4 caption states a letter threshold P &lt; 0.01. The graph uses the text threshold and does not infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with Drive publication pending. Its original query-bearing download URL is retained privately; the library field uses the canonical DOI because query URLs are refused. Three public Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload was attempted; no shared-source status is claimed. Selected pages and figure were inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion is unavailable.
- The two candidates represent the same Roley experiment already used for riverside soil. Graph coverage is not a count of independent experiments.
- No source-record merge, new definition or re-grounding is performed. Unclassified riparian-soil identity and experimental applicability remain unresolved.
- Riparian-zone redox and active-denitrification definition clauses are not comprehensively validated for every member of the class.
- Context7 did not return matching OAK documentation; the installed official CLI help documented the exact read-only labels command. The ontology cache release was not captured and is not represented as a fresh ontology release.
- The candidates and input repairs are still private and unapplied.
- Exact historical source hashes verified at c907ffbe9366d17a9e5dfafe9cf482a69ffe221d.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T202650Z-riparian-floodplain-soil-causal-audit
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Riparian and floodplain soils: assay scope, citations and hierarchy audit'
started_at: '2026-12-10T20:24:36Z'
finished_at: '2026-12-10T20:26:50Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate adversarial assessment by the curation agent; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Two private graphs have support for the same controlled stream-water assay
  in riparian-zone and floodplain soil contexts. Three confirmed findings require
  four note repairs and one guarded parent exclusion. Unclassified riparian soil retains
  an applicability gap; definitions and publication QC remain incomplete.
source:
  git_revision: c907ffbe9366d17a9e5dfafe9cf482a69ffe221d
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: baf15bb06d5db4e68348a6c04caf2d12395aaf53394491c2571bb0fd7315ec3f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 7c983bf0f8595b825edf78998c38d796e7c8c5b96b6a1cbe5783521287672373
    role: context
  - path: curation/term_requests.tsv
    sha256: 1a0b651ff61e8f044f7f7f495e6e04ec1123286c651c37c32b4228eb7f930465
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    sha256: eec93fe38a90d7fbe5d27e41df7054a74caa2b2be9f600e1c735051e68344f5c
    role: context
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: df48a7ad1d29b2c74e3d5cbdbd549b2dc166e8ab79375bea4c8ebff3ce5e96f0
    role: target
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 088eb7dc9bb857f663fa7e7112372f9eed8af383d1230e5c906b56a2f8f1f546
    role: target
  - path: data/habitats/terrestrial/soil__f9434ce0.yaml
    sha256: c1184468a50d9815c38ade6b0c07283e1ab1d3805925ec42bc7efa081dba0c90
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.e87336ed95
  path: data/habitats/terrestrial/riparian_zone.yaml
  label: riparian zone soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Prospective mechanism overlay
- target_id: habitatmech:GOLD.03424a981f
  path: data/habitats/terrestrial/soil__f9434ce0.yaml
  label: Soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Prospective mechanism overlay
- target_id: habitatmech:GOLD.0a25c948fa
  path: data/habitats/terrestrial/riparian_soil.yaml
  label: unclassified riparian soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/isolation_source_groundings.tsv
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    role: Maintained source, identity or projection input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained source, identity or projection input
scope:
  description: All three whole records, native source and parent context, every candidate
    graph edge and each exact note defect.
  selection: Three additional graphless soil-priority records adjacent to the completed
    riverside assessment.
  coverage: full
  population_size: 3
  reviewed_target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  exclusions:
  - target: Universal field flooding effects, unclassified-sample assignment, synonymy
      merges and full definition-process proof
    reason: The inspected experiment and native inputs do not establish these broader
      claims.
checks:
- check_id: C1
  name: Whole current target strict checks
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: All three complete current records pass native strict validation.
- check_id: C2
  name: Private graph validation
  command: uv run python scripts/validate_causal_graph_curations.py --root .temp/soil-causal-20261210/riparian-cohort-drafts
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  summary: Two two-edge drafts validated and were read in full. The unclassified record
    has no candidate graph.
- check_id: C3
  name: Parent exclusion counterfactual and exact ontology labels
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  summary: Native ingest_gold confirms the minimal parent delta; OAK and the committed
    slice agree on the four inspected labels. Arbitrary prose is not assumed to be
    covered by normal product-label gates.
- check_id: C4
  name: Complete publication QC
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: The retained-base publication block remains unresolved; no full-QC or whole-corpus
    scientific pass.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_zone.yaml; data/habitats/terrestrial/soil__f9434ce0.yaml;
    data/habitats/terrestrial/riparian_soil.yaml
  locator: All three whole records; raw GOLD rows 1607,1686,1709; decisions 171,1304;
    definitions 263,377; label exclusions 118,168; PATHS 1281,1339,3021
  summary: 'Floodplain soil has two GOLD nodes and NARROW/SEEDED status; riparian-zone
    soil has two nodes and unclassified riparian soil one, both UNGROUNDED/REVIEWED.
    All three omit zero assertion counts. Separate riparian-zone biosample context
    counts 129, while triads summarize 128 samples and two studies: broad terrestrial
    biome, local river bank, medium soil. These roles/counts are not identity replacements
    or summable quantities. Bounded ignored-inclusive searches found no existing overlays
    or directly targeted native reviews.'
  accessed_at: '2026-12-10T20:26:50Z'
  support: supports
  snapshot_sha256: 826105b73dfa6f67d8677d3676f1e199c33d4eb46d90abc212a3a4f23767d004
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9;
    Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure
    4a
  summary: Five site composites of pooled shallow floodplain cores were tested in
    laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates.
    This is an experimental water-addition response in constructed streamside soil,
    not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen
    flux. The source disagrees on the post-flood date; no exact elapsed interval is
    inferred.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0105149
  locator: Manis et al. 2014, PMID 25171209; original publisher XML Study Site and
    Experimental Design and Flood Experiment; publisher Methods also inspected through
    Tavily
  summary: The study distinguishes riparian-bench soil outside the channel from channel
    sediments. Its three-day flooding intervention did not yield significant flooded-versus-control
    pairwise denitrification or nosZ/16S responses. It supports material context and
    limits generalization; no positive causal edge is derived from its abstract wording.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: a1bfd81b8f01078c82ccba153d4b29a5124a7ab7f25b2142e101fd494eddd9da
- evidence_id: E4
  kind: database
  reference: https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/
  locator: Exact CBORG Valency PMID/DOI lookups and returned titles
  summary: PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668.
    The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper
    chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim.
  accessed_at: '2026-12-10T20:15:59Z'
  support: supports
  snapshot_sha256: 2b595836b360b979f05050902847228d2c3d970455cf77e33b541d7efa0017e7
- evidence_id: E5
  kind: record_content
  reference: src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv
  locator: Native GOLD resolver and private exact-source counterfactual
  summary: The Floodplain > Soil source path contributes the containing floodplain
    mint as a strict parent. One guarded exclusion removes that parent while preserving
    the independent soil parent, source attestations, NARROW status and category.
    Only parents and exclusion bookkeeping change.
  accessed_at: '2026-12-10T20:26:50Z'
  support: supports
  snapshot_sha256: ad488ec85b026a24f4fdbd8ec9a792c7d32c701e15588ff47fa2d2d4b6fbc4d0
- evidence_id: E6
  kind: authority
  reference: http://purl.obolibrary.org/obo/ENVO_01000256
  locator: Committed ontology slice and exact OAK labels through configured sqlite:obo:envo
    adapter, exit 0
  summary: ENVO:01000256 is mineral material, not a riparian landform. The lookup
    also returns soil, flood plain and river bank for their actual identifiers. Remove
    the erroneous explanatory parenthetical in the two riparian-zone notes without
    substituting a guessed term or changing the real soil parent.
  accessed_at: '2026-12-10T20:26:50Z'
  support: supports
  snapshot_sha256: 0b4f1670b4cd06fec0a5c9b6d7be911bad659ec8ab28ff14300e7d2ba3ebdafe
- evidence_id: E7
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2410; https://github.com/CultureBotAI/HabitatMech/issues/2411;
    https://github.com/CultureBotAI/HabitatMech/issues/2412
  locator: 'Issues #2410, #2411, #2412; exact body and OPEN-state readbacks'
  summary: Three separate confirmed findings record the unrelated references, material-versus-landform
    parent error and wrong ontology identifier in prose. Bounded all-state exact-target
    and identifier searches found no prior matching issues.
  accessed_at: '2026-12-10T20:26:50Z'
  support: supports
- evidence_id: E8
  kind: prior_review
  reference: reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml
  locator: Preceding riverside-soil assessment of the same selected experiment
  summary: The two candidates reuse the already inspected Roley experiment for two
    independently assessed material contexts. They are not additional experimental
    replications or evidence that the source-qualified records should be merged.
  accessed_at: '2026-12-10T20:26:50Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Overlapping material contexts and separate source identities
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  summary: Riparian-zone soil and floodplain soil both encompass the selected constructed
    streamside-soil experiment. Keep their source mints and native status. A shared
    experiment does not prove record synonymy. The unclassified definition introduces
    an absence-of-classification condition that is not established for the experimental
    samples.
- assessment_id: A2
  area: evidence
  topic: Exact citations and explanatory ontology identity
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  summary: Replace the unrelated pair in four notes, explicitly limiting the replacements
    to riparian-soil context. Remove only the incorrect ENVO:01000256 parenthetical
    from the two riparian-zone notes. Other cells and current definitions remain unchanged.
- assessment_id: A3
  area: grounding
  topic: Containing floodplain versus soil superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.03424a981f
  evidence_ids:
  - E1
  - E5
  - E7
  summary: Exclude only the exact GOLD floodplain contribution. Preserve the independent
    soil parent and the source-qualified NARROW/SEEDED record; no definition is invented
    for this hierarchy repair.
- assessment_id: A4
  area: graph
  topic: Two contextual projections of one controlled assay
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  evidence_ids:
  - E2
  - E3
  - E8
  summary: Each graph has one source-context edge and one supported +SW-versus-Dry
    response. Five site composites, pooled cores and laboratory acetylene/chloramphenicol
    conditions remain explicit. Water addition does not isolate nitrate, moisture,
    inoculation or redox. These are the same experimental observations, not two independent
    confirmations.
- assessment_id: A5
  area: completeness
  topic: Unclassified riparian-soil applicability gap
  outcome: concern
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Retain an explicit graph gap while correcting the false citations. The
    selected source does not establish that its soil lacks a pedological or vegetation
    classification. Neither a provenance branch nor an empty literature search proves
    a distinct mechanism or justifies a merge. Identity reconciliation and appropriate
    evidence remain open.
findings:
- finding_id: F1
  issue_key: riparian-soils-unrelated-citation-pairs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two riparian-soil records cite unrelated publications
  description: PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370 identify different
    surgery and chemistry papers. Four maintained notes propagate that irrelevant
    pair into two records.
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.e87336ed95
  field_paths:
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  - curation_history.changes
  evidence_ids:
  - E1
  - E3
  - E4
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative repair surface
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative repair surface
  rule_id: 'docs/CURATION.md: evidence-backed curation'
  native_severity: major
  normalization_reason: PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370 identify
    different surgery and chemistry papers. Four maintained notes propagate that irrelevant
    pair into two records.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2410
- finding_id: F2
  issue_key: gold-03424a981f-floodplain-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Floodplain soil inherits the containing landform as a strict parent
  description: The soil material inherits habitatmech:GOLD.2a339523f6 from its GOLD
    path. A floodplain area is containing context, not a strictly broader material
    class.
  target_ids:
  - habitatmech:GOLD.03424a981f
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative repair surface
  rule_id: 'AGENTS.md: parent_habitats means strictly broader'
  native_severity: major
  normalization_reason: The soil material inherits habitatmech:GOLD.2a339523f6 from
    its GOLD path. A floodplain area is containing context, not a strictly broader
    material class.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2411
- finding_id: F3
  issue_key: gold-e87336ed95-riparian-mineral-material-id
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Riparian-zone notes misidentify mineral material as a landform
  description: Two maintained explanatory notes identify a riparian landform with
    ENVO:01000256, whose actual canonical label is mineral material. The record's
    real soil parent remains correct.
  target_ids:
  - habitatmech:GOLD.e87336ed95
  field_paths:
  - curation/decisions.tsv.notes
  - curation/term_requests.tsv.notes
  - curation_history.changes
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative repair surface
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative repair surface
  rule_id: 'id-label-correspondence: every ID carries its own label'
  native_severity: major
  normalization_reason: Two maintained explanatory notes identify a riparian landform
    with ENVO:01000256, whose actual canonical label is mineral material. The record's
    real soil parent remains correct.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2412
actions:
- action_id: A1
  description: Apply both two-edge overlays, four note repairs and one exact parent
    exclusion, preserving the unclassified graph gap.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative scoped curation input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative scoped curation input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Authoritative scoped curation input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Authoritative scoped curation input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__f9434ce0.yaml
    role: Authoritative scoped curation input
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - 'Append seven actual native histories: two overlays, four note cells and one parent
    exclusion.'
  - Inspect forced canaries for all three targets; unclassified riparian soil must
    remain graphless with only generated note-history changes.
  - Verify exact source-table cells, minimal parent change, all source units/statuses,
    reproduction, affected tests, strict records, ontology/evidence, histories, site
    and term-request products.
  - Save applied finding dispositions while preserving classification, definition
    and publication limitations.
limitations:
- Same-agent review, not independent peer review.
- A one-stream laboratory contrast does not establish a universal effect of river
  flooding, nitrate alone, anoxia alone or vegetation.
- Fifteen cores per site are pooled; bottle treatments and individual cores are not
  additional field replicates.
- The endpoint is acetylene-block assayed denitrification, not natural nitrous-oxide
  emission or field nitrogen removal. No taxon, gene or protein identity is inferred.
- The source Methods describes post-flood sampling one month after 5 May, while Results
  and Figure 4a identify July. This unresolved inconsistency does not alter the within-date
  contrast; no exact post-flood duration is asserted.
- The text reports P < 0.02 for the selected pairwise comparisons; Figure 4 caption
  states a letter threshold P < 0.01. The graph uses the text threshold and does not
  infer an exact P value.
- The definition process clauses are preserved and not all comprehensively supported
  by this scoped investigation; overall scientific completion remains partial.
- Manis publisher XML has verified CC BY 4.0 and a durable local library import with
  Drive publication pending. Its original query-bearing download URL is retained privately;
  the library field uses the canonical DOI because query URLs are refused. Three public
  Valency response imports are likewise durable and pending.
- Roley original PDF is copyright All Rights Reserved and remains private. No upload
  was attempted; no shared-source status is claimed. Selected pages and figure were
  inspected, not the entire article or supplement.
- The full underlying GOLD sample/genome inventory was not reanalyzed; organism and
  biosample counts retain separate units.
- Earlier publication/tag refusal remains in force without retry. Native full-QC completion
  is unavailable.
- The two candidates represent the same Roley experiment already used for riverside
  soil. Graph coverage is not a count of independent experiments.
- No source-record merge, new definition or re-grounding is performed. Unclassified
  riparian-soil identity and experimental applicability remain unresolved.
- Riparian-zone redox and active-denitrification definition clauses are not comprehensively
  validated for every member of the class.
- Context7 did not return matching OAK documentation; the installed official CLI help
  documented the exact read-only labels command. The ontology cache release was not
  captured and is not represented as a fresh ontology release.
- The candidates and input repairs are still private and unapplied.
- Exact historical source hashes verified at c907ffbe9366d17a9e5dfafe9cf482a69ffe221d.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T202154Z-riverside-soil-applied-assay-and-citations
  relationship: Reuses inspected experiment with separate material-context and identity
    assessment
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2410
- https://github.com/CultureBotAI/HabitatMech/issues/2411
- https://github.com/CultureBotAI/HabitatMech/issues/2412
```
