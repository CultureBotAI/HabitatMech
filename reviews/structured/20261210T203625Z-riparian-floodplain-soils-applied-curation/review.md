# Riparian and floodplain soils: applied graphs and three repaired findings

- Review: 20261210T203625Z-riparian-floodplain-soils-applied-curation
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T20:28:52Z
- Finished UTC: 2026-12-10T20:36:25Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Two scoped graphs are applied; four notes now cite appropriate riparian-soil evidence, the erroneous mineral-material identifier is removed, and floodplain soil no longer inherits the containing landform as a parent. Unclassified riparian soil remains graphless. Definition/classification limits and full publication QC remain incomplete.

## Scope And Provenance

All three actual records and every changed source field, applied edge and prior finding target.

Selection: Application of the preceding three-record scientific audit.
Coverage: full; 3 reviewed / 3 in the declared population.
Source: working_tree at Git base 55273db0f08053e53828e12597e88fe3966ba4da.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |
| habitatmech:GOLD.03424a981f | data/habitats/terrestrial/soil__f9434ce0.yaml | generated | Soil |
| habitatmech:GOLD.0a25c948fa | data/habitats/terrestrial/riparian_soil.yaml | generated | unclassified riparian soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Affected gates and exact generation | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Three actual canaries, strict targets, exact 3210-record reproduction, 173 overlays/188 graphs, 1069 histories, 46 affected tests, ontology, evidence with unchanged exceptions, lint, floor, semantic map, term requests and native generated-site checks passed. Full overlay/history input hashes remained unchanged after their initial gates. |
| Complete publication QC | unavailable | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | The retained-base publication block remains unresolved; no full-QC or whole-corpus scientific pass. |
| overlays | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 a02d0e3a50f7778859599218788be2d6aee996e39c30528c5931b9648005bceb. |
| history | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 8ceeefc702c225e3476f7231806df11d7c4b19a0b476f8f346699819f17a013a. |
| affected-tests | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 b91cf355a6cb71a00e5c7ba08a7c542d4423c3d957b50463067890385058b829. 46 passed in 65.10s (0:01:05) |
| lint | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18. |
| floor | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e. |
| ontology | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 466f0e3d23ebedd7c4f95b0f206f27bc771daa0617d16e7249ea706840ec5d3f. |
| evidence | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 7472048eb79e2aa0a99c6d2f7750f8d28bc89207fa5a5dea4b930274825df45f. |
| generated-site | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 0b1bf464972d968c025616c86300974d0f40ec34e7e8899f398d6b0a05c06527. |
| term-requests | passed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674. |
| Default whitespace diagnostics | failed | True | habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa | Current decisions rows 171 and 1304 retain original empty terminal fields; trusted-base diagnostics additionally flag rows 889, 1117, 1339 and 1371. Exact table-cell comparisons confirm notes-only repairs. Default checks outside that table and table-only checks with end-of-line blank detection disabled pass; no clean default result is claimed. |

## Scientific And Domain Assessments

### Overlapping material contexts and separate source identities

identity: supported. Targets: habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f, habitatmech:GOLD.0a25c948fa.

Riparian-zone soil and floodplain soil both encompass the selected constructed streamside-soil experiment. Keep their source mints and native status. A shared experiment does not prove record synonymy. The unclassified definition introduces an absence-of-classification condition that is not established for the experimental samples.

### Exact citations and explanatory ontology identity

evidence: supported. Targets: habitatmech:GOLD.0a25c948fa, habitatmech:GOLD.e87336ed95.

All four notes now use inspected references explicitly for riparian-soil context. Both riparian-zone notes omit the false ENVO:01000256 parenthetical. Every other cell remains unchanged; issues #2410 and #2412 stay open.

### Containing floodplain versus soil superclass

grounding: supported. Targets: habitatmech:GOLD.03424a981f.

One exact-source exclusion removes only the containing floodplain parent. The independent soil parent, source mint, NARROW/SEEDED lifecycle and source assertions are retained; issue #2411 stays open.

### Two contextual projections of one controlled assay

graph: supported. Targets: habitatmech:GOLD.e87336ed95, habitatmech:GOLD.03424a981f.

Each applied graph has one source-context edge and one supported +SW-versus-Dry response. Five site composites, pooled cores and laboratory acetylene/chloramphenicol conditions remain explicit. Water addition does not isolate nitrate, moisture, inoculation or redox. These are the same experimental observations, not two independent confirmations.

### Unclassified riparian-soil applicability gap

completeness: concern. Targets: habitatmech:GOLD.0a25c948fa.

Retain an explicit graph gap while correcting the false citations. The selected source does not establish that its soil lacks a pedological or vegetation classification. Neither a provenance branch nor an empty literature search proves a distinct mechanism or justifies a merge. Identity reconciliation and appropriate evidence remain open.

## Findings

### F1: Two riparian-soil records cite unrelated publications

major / resolved / confirmed; issue key: riparian-soils-unrelated-citation-pairs.

PMID 31085942 and DOI 10.1016/j.scitotenv.2019.04.370 identify different surgery and chemistry papers. Four maintained notes propagate that irrelevant pair into two records.

Disposition: Four exact note occurrences now cite inspected riparian-soil context. All other table cells and definitions are preserved; generated products agree. Issue #2410 remains open. Local resolution does not satisfy pending publication prerequisites.

### F2: Floodplain soil inherits the containing landform as a strict parent

major / resolved / confirmed; issue key: gold-03424a981f-floodplain-context-parent.

The soil material inherits habitatmech:GOLD.2a339523f6 from its GOLD path. A floodplain area is containing context, not a strictly broader material class.

Disposition: The guarded source-path exclusion removes only the containing landform contribution. Native canary, exact reproduction and affected tests preserve the independent soil parent and source state. Issue #2411 remains open. Local resolution does not satisfy pending publication prerequisites.

### F3: Riparian-zone notes misidentify mineral material as a landform

major / resolved / confirmed; issue key: gold-e87336ed95-riparian-mineral-material-id.

Two maintained explanatory notes identify a riparian landform with ENVO:01000256, whose actual canonical label is mineral material. The record's real soil parent remains correct.

Disposition: Both riparian-zone notes and their generated history omit the erroneous mineral-material identifier. Exact OAK and committed ontology evidence support removal; no replacement identity was guessed. Issue #2412 remains open. Local resolution does not satisfy pending publication prerequisites.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/riparian_zone.yaml; data/habitats/terrestrial/soil__f9434ce0.yaml; data/habitats/terrestrial/riparian_soil.yaml; Three complete actual canaries, maintained overlays, four note cells, one exclusion, seven native histories and regenerated products | supports | Only assessed graphs/history and the one floodplain-soil parent change occur. Unclassified riparian soil changes only generated citation history and stays graphless. Every other table cell, source count omission, separate biosample/triad context, definition, synonym and lifecycle is retained. |
| E2 | https://doi.org/10.1029/2012JG001950; Roley, Tank and Williams 2012; original author-hosted PDF pages 1-6,8-9; Methods 2.1-2.2 and 2.4, Results 3.2 paragraph 39 and visually inspected Figure 4a | supports | Five site composites of pooled shallow floodplain cores were tested in laboratory assays. At base flow, +SW exceeded Dry on both reported sampling dates. This is an experimental water-addition response in constructed streamside soil, not proof of isolated nitrate mediation, a randomized flood event, or field nitrogen flux. The source disagrees on the post-flood date; no exact elapsed interval is inferred. |
| E3 | https://doi.org/10.1371/journal.pone.0105149; Manis et al. 2014, PMID 25171209; original publisher XML Study Site and Experimental Design and Flood Experiment; publisher Methods also inspected through Tavily | supports | The study distinguishes riparian-bench soil outside the channel from channel sediments. Its three-day flooding intervention did not yield significant flooded-versus-control pairwise denitrification or nosZ/16S responses. It supports material context and limits generalization; no positive causal edge is derived from its abstract wording. |
| E4 | https://pubmed.ncbi.nlm.nih.gov/31085942/; https://pubmed.ncbi.nlm.nih.gov/31082596/; Exact CBORG Valency PMID/DOI lookups and returned titles | supports | PMID 31085942 is a myelomeningocele flap-surgery paper with DOI 10.1097/SAP.0000000000001668. The existing DOI 10.1016/j.scitotenv.2019.04.370 identifies a quercetin/copper chemistry study, PMID 31082596. Both sources are irrelevant to the habitat claim. |
| E5 | src/habitatmech/seed.py; curation/gold_parent_exclusions.tsv; Native GOLD resolver and private exact-source counterfactual | supports | The Floodplain &gt; Soil source path contributes the containing floodplain mint as a strict parent. One guarded exclusion removes that parent while preserving the independent soil parent, source attestations, NARROW status and category. Only parents and exclusion bookkeeping change. |
| E6 | http://purl.obolibrary.org/obo/ENVO_01000256; Committed ontology slice and exact OAK labels through configured sqlite:obo:envo adapter, exit 0 | supports | ENVO:01000256 is mineral material, not a riparian landform. The lookup also returns soil, flood plain and river bank for their actual identifiers. Remove the erroneous explanatory parenthetical in the two riparian-zone notes without substituting a guessed term or changing the real soil parent. |
| E7 | https://github.com/CultureBotAI/HabitatMech/issues/2410; https://github.com/CultureBotAI/HabitatMech/issues/2411; https://github.com/CultureBotAI/HabitatMech/issues/2412; Issues #2410, #2411, #2412; exact body and OPEN-state readbacks | supports | Three separate confirmed findings record the unrelated references, material-versus-landform parent error and wrong ontology identifier in prose. Bounded all-state exact-target and identifier searches found no prior matching issues. |
| E8 | reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml; Preceding riverside-soil assessment of the same selected experiment | supports | The two candidates reuse the already inspected Roley experiment for two independently assessed material contexts. They are not additional experimental replications or evidence that the source-qualified records should be merged. |
| E9 | reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml; Exact predecessor findings F1-F3 and every affected target | supports | Applied maintained and generated bytes support local resolution of all three findings; the unclassified applicability gap is preserved. |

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
- Default whitespace diagnostics preserve empty terminal fields in six changed decision rows across the branch; no fields were stripped to hide that diagnostic.
- Exact working-tree source hashes attest applied bytes at base 55273db0f08053e53828e12597e88fe3966ba4da before the follow-up commit.
- The corrected floodplain-soil parent changes one semantic input; the complete 3210-point map was reprojected. All other point metadata remain unchanged, and the map HTML changes only its embedded point data. The containing floodplain page is unchanged and has no child link to this soil. Exact OAK label response is durably imported locally; Drive publication remains pending (exit 2).

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T203625Z-riparian-floodplain-soils-applied-curation
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Riparian and floodplain soils: applied graphs and three repaired findings'
started_at: '2026-12-10T20:28:52Z'
finished_at: '2026-12-10T20:36:25Z'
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
summary: Two scoped graphs are applied; four notes now cite appropriate riparian-soil
  evidence, the erroneous mineral-material identifier is removed, and floodplain soil
  no longer inherits the containing landform as a parent. Unclassified riparian soil
  remains graphless. Definition/classification limits and full publication QC remain
  incomplete.
source:
  git_revision: 55273db0f08053e53828e12597e88fe3966ba4da
  state: working_tree
  inputs:
  - path: curation/causal_graphs/riparian_zone.yaml
    sha256: 95c90f23dcd4763286087eff14ae5096a7fd9feef2dc6eef3b05b77b464e4295
    role: context
  - path: curation/causal_graphs/soil__f9434ce0.yaml
    sha256: 42c836824057bbc099a4fce0c5fe3362c38b95bc61a64befe319690f9de0acfe
    role: context
  - path: curation/decisions.tsv
    sha256: e23cabb7b0be9c8ea53a7032d4c86a1e16cb3553e54461f3e237fe05055556ff
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 95d9fc45d6fb9a4b8c2b7164d60eeed66c360056f8f31e33d72b9144416c76a7
    role: context
  - path: curation/evidence_known_findings.tsv
    sha256: faafa1a3a958f407b55722027f1c33e6e13ecb15602a3c3eaf309edb5239c112
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: d0a426a0e078d195302446ee2a46943e6c4decc702a5400cb9d65aba13f7a954
    role: context
  - path: curation/term_requests.tsv
    sha256: f9255fea9f910ea253019280931859f9fb69c2194ec85d5a843e87b8732a530e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    sha256: eec93fe38a90d7fbe5d27e41df7054a74caa2b2be9f600e1c735051e68344f5c
    role: context
  - path: data/habitats/terrestrial/riparian_soil.yaml
    sha256: 7ca7a3911415822f768fd7c741d168d31148258cd9296ac8c0a44821b67fbcd0
    role: target
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 6c07189383d5d86e3c2d832edec09ce8ecd72d4cd00343f12bdab301525f2830
    role: target
  - path: data/habitats/terrestrial/soil__f9434ce0.yaml
    sha256: f510118d1445c3c1208ca12e8c709f70bea5e0934b2987765f4158d8a3efd553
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
  - path: reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
    sha256: 27d4d12bab602be8c6b8951d3f53529f9e68c59ee129407b5e0ae4465330be5f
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
    role: Maintained mechanism overlay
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
    role: Maintained mechanism overlay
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
  description: All three actual records and every changed source field, applied edge
    and prior finding target.
  selection: Application of the preceding three-record scientific audit.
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
  name: Affected gates and exact generation
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Three actual canaries, strict targets, exact 3210-record reproduction,
    173 overlays/188 graphs, 1069 histories, 46 affected tests, ontology, evidence
    with unchanged exceptions, lint, floor, semantic map, term requests and native
    generated-site checks passed. Full overlay/history input hashes remained unchanged
    after their initial gates.
- check_id: C2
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
- check_id: C3
  name: overlays
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 a02d0e3a50f7778859599218788be2d6aee996e39c30528c5931b9648005bceb.
- check_id: C4
  name: history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 8ceeefc702c225e3476f7231806df11d7c4b19a0b476f8f346699819f17a013a.
- check_id: C5
  name: affected-tests
  command: uv run pytest -q tests/test_causal_graph_curations.py tests/test_stage2_causal_graph_curation.py
    tests/test_write_validated.py tests/test_decisions.py::test_curation_notes_do_not_cite_evidence_that_does_not_exist
    tests/test_gold_parent_exclusions.py::test_only_source_contribution_is_excluded
    tests/test_gold_parent_exclusions.py::test_independent_curator_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_independent_gold_source_parent_is_preserved
    tests/test_gold_parent_exclusions.py::test_stale_or_unmatched_exclusion_stops_ingest
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 b91cf355a6cb71a00e5c7ba08a7c542d4423c3d957b50463067890385058b829.
    46 passed in 65.10s (0:01:05)
- check_id: C6
  name: lint
  command: uv run ruff check .
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18.
- check_id: C7
  name: floor
  command: just curation-floor
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 e7ea0f581b47f541199a49936f28fa41d084557c304d6b74e63850d75afa360e.
- check_id: C8
  name: ontology
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 466f0e3d23ebedd7c4f95b0f206f27bc771daa0617d16e7249ea706840ec5d3f.
- check_id: C9
  name: evidence
  command: /Users/marcin/Documents/VIMSS/ontology/KG-Hub/KG-Microbe/culturebotai-claw/.venv/bin/python
    -I scripts/run_shared_evidence_validator.py --strict --output-dir .temp/soil-causal-20261210/riparian-cohort-evidence
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 7472048eb79e2aa0a99c6d2f7750f8d28bc89207fa5a5dea4b930274825df45f.
- check_id: C10
  name: generated-site
  command: uv run python scripts/render_pages.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 0b1bf464972d968c025616c86300974d0f40ec34e7e8899f398d6b0a05c06527.
- check_id: C11
  name: term-requests
  command: uv run python scripts/build_term_requests.py --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Terminal exit 0; log SHA256 d9075e127ac0e140d5242bbdf8b464f452cb59773223d48bc3bf082881485674.
- check_id: C12
  name: Default whitespace diagnostics
  command: git diff --check; git diff --check 39384059ac5cb99733be91b58f54c837d5dc6c85
  status: failed
  required: true
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.03424a981f
  - habitatmech:GOLD.0a25c948fa
  summary: Current decisions rows 171 and 1304 retain original empty terminal fields;
    trusted-base diagnostics additionally flag rows 889, 1117, 1339 and 1371. Exact
    table-cell comparisons confirm notes-only repairs. Default checks outside that
    table and table-only checks with end-of-line blank detection disabled pass; no
    clean default result is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/riparian_zone.yaml; data/habitats/terrestrial/soil__f9434ce0.yaml;
    data/habitats/terrestrial/riparian_soil.yaml
  locator: Three complete actual canaries, maintained overlays, four note cells, one
    exclusion, seven native histories and regenerated products
  summary: Only assessed graphs/history and the one floodplain-soil parent change
    occur. Unclassified riparian soil changes only generated citation history and
    stays graphless. Every other table cell, source count omission, separate biosample/triad
    context, definition, synonym and lifecycle is retained.
  accessed_at: '2026-12-10T20:36:25Z'
  support: supports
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
- evidence_id: E9
  kind: prior_review
  reference: reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
  locator: Exact predecessor findings F1-F3 and every affected target
  summary: Applied maintained and generated bytes support local resolution of all
    three findings; the unclassified applicability gap is preserved.
  accessed_at: '2026-12-10T20:36:25Z'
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
  outcome: supported
  target_ids:
  - habitatmech:GOLD.0a25c948fa
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  - E7
  summary: 'All four notes now use inspected references explicitly for riparian-soil
    context. Both riparian-zone notes omit the false ENVO:01000256 parenthetical.
    Every other cell remains unchanged; issues #2410 and #2412 stay open.'
- assessment_id: A3
  area: grounding
  topic: Containing floodplain versus soil superclass
  outcome: supported
  target_ids:
  - habitatmech:GOLD.03424a981f
  evidence_ids:
  - E1
  - E5
  - E7
  summary: 'One exact-source exclusion removes only the containing floodplain parent.
    The independent soil parent, source mint, NARROW/SEEDED lifecycle and source assertions
    are retained; issue #2411 stays open.'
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
  summary: Each applied graph has one source-context edge and one supported +SW-versus-Dry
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
  status: resolved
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
  - E9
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T202650Z-riparian-floodplain-soil-causal-audit
    finding_id: F1
  disposition_reason: 'Four exact note occurrences now cite inspected riparian-soil
    context. All other table cells and definitions are preserved; generated products
    agree. Issue #2410 remains open. Local resolution does not satisfy pending publication
    prerequisites.'
- finding_id: F2
  issue_key: gold-03424a981f-floodplain-context-parent
  category: grounding
  severity: major
  status: resolved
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
  - E9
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T202650Z-riparian-floodplain-soil-causal-audit
    finding_id: F2
  disposition_reason: 'The guarded source-path exclusion removes only the containing
    landform contribution. Native canary, exact reproduction and affected tests preserve
    the independent soil parent and source state. Issue #2411 remains open. Local
    resolution does not satisfy pending publication prerequisites.'
- finding_id: F3
  issue_key: gold-e87336ed95-riparian-mineral-material-id
  category: grounding
  severity: major
  status: resolved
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
  - E9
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
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T202650Z-riparian-floodplain-soil-causal-audit
    finding_id: F3
  disposition_reason: 'Both riparian-zone notes and their generated history omit the
    erroneous mineral-material identifier. Exact OAK and committed ontology evidence
    support removal; no replacement identity was guessed. Issue #2412 remains open.
    Local resolution does not satisfy pending publication prerequisites.'
actions: []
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
- Default whitespace diagnostics preserve empty terminal fields in six changed decision
  rows across the branch; no fields were stripped to hide that diagnostic.
- Exact working-tree source hashes attest applied bytes at base 55273db0f08053e53828e12597e88fe3966ba4da
  before the follow-up commit.
- The corrected floodplain-soil parent changes one semantic input; the complete 3210-point
  map was reprojected. All other point metadata remain unchanged, and the map HTML
  changes only its embedded point data. The containing floodplain page is unchanged
  and has no child link to this soil. Exact OAK label response is durably imported
  locally; Drive publication remains pending (exit 2).
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T202154Z-riverside-soil-applied-assay-and-citations
  relationship: Reuses inspected experiment with separate material-context and identity
    assessment
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T202650Z-riparian-floodplain-soil-causal-audit
  relationship: Applies two graphs and resolves F1-F3 locally while retaining the
    unclassified graph gap
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2410
- https://github.com/CultureBotAI/HabitatMech/issues/2411
- https://github.com/CultureBotAI/HabitatMech/issues/2412
```
