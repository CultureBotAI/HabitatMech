# Six Roley graph placements: corrected soil-core allocation

- Review: 20261213T044041Z-roley-six-soil-core-precision-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T18:49:46Z
- Finished UTC: 2026-12-13T04:40:41Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Six existing graphs now avoid an unsupported fifteen-cores-per-site detail. Five site composites and all measured treatment responses remain intact. No new graph coverage is claimed; the catchment-soil equivalence finding remains open.

## Scope And Provenance

Source-count precision correction on six existing placements of the same Roley 2012 experiment.

Selection: Exact six maintained graph owners identified by ignored-inclusive source and review searches; the queued unclassified-riparian proposal is separate and not applied here.
Coverage: partial; 6 reviewed / 6 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.07fe1c5b62 | data/habitats/terrestrial/floodplain.yaml | generated | floodplain soil |
| habitatmech:GOLD.e87336ed95 | data/habitats/terrestrial/riparian_zone.yaml | generated | riparian zone soil |
| habitatmech:GOLD.2b005cd432 | data/habitats/terrestrial/watershed_soil.yaml | generated | watershed soil |
| habitatmech:GOLD.f3498a50c0 | data/habitats/terrestrial/drainage_basin_soil.yaml | generated | drainage basin soil |
| habitatmech:GOLD.c520027f8e | data/habitats/terrestrial/riverside.yaml | generated | riverside soil |
| ENVO:00000291 | data/habitats/terrestrial/drainage_basin.yaml | generated | drainage basin |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete committed quality gate | passed | True | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | Actual terminal receipt, log hash and clean unchanged commit verified. |
| Native corpus reproduction | passed | True | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | The applied focused check passed after forced canaries and full regeneration. |
| Overlay validation | passed | True | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | All 334 overlay files and 357 graphs passed before canaries; the complete gate checks the final committed corpus. |
| Initial private page inspection | failed | False | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | Focused gates passed; subsequent page assertion failed because of helper whitespace handling. Superseded by the corrected inspection. |
| Second private page inspection | failed | False | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | The helper assumed full node descriptions appear in HTML. Inspected pre-change pages show the same existing omission. |
| Corrected native-output page inspection | passed | True | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | Actual node identities, labels, graph descriptions, directed edges, evidence notes and history propagate; omitted node descriptions are explicitly recorded and match pre-change behavior. |
| Previous full gate before regression repair | failed | False | habitatmech:GOLD.07fe1c5b62, habitatmech:GOLD.e87336ed95, habitatmech:GOLD.2b005cd432, habitatmech:GOLD.f3498a50c0, habitatmech:GOLD.c520027f8e, ENVO:00000291 | Historical run at dc13: 1301 passed,27 skipped and2 failed. Both failures asserted the retired groundwater graph. The exact two-file test-only commit updates those assertions; the fresh passed C1 is authoritative. |

## Scientific And Domain Assessments

### floodplain soil: source-core precision

evidence: supported. Targets: habitatmech:GOLD.07fe1c5b62.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### riparian zone soil: source-core precision

evidence: supported. Targets: habitatmech:GOLD.e87336ed95.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### watershed soil: source-core precision

evidence: supported. Targets: habitatmech:GOLD.2b005cd432.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### drainage basin soil: source-core precision

evidence: supported. Targets: habitatmech:GOLD.f3498a50c0.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### riverside soil: source-core precision

evidence: supported. Targets: habitatmech:GOLD.c520027f8e.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### drainage basin: source-core precision

evidence: supported. Targets: ENVO:00000291.

The applied wording preserves five sampled sites and within-site pooling while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers and the previously supported stream-water versus Dry response remain unchanged. This remains one shared experiment, not independent replication across habitat placements.

### Catchment-soil native equivalence remains unresolved

identity: unknown. Targets: habitatmech:GOLD.2b005cd432.

No new merge, narrower identity or ecological disjointness claim is introduced. The two existing source identities retain the unresolved equivalence question.

## Findings

### F1: The supported catchment meaning overlaps another retained source owner

minor / open / confirmed; issue key: gold-2b005cd432-catchment-soil-native-equivalence-gap.

Historical proposal finding: The supported watershed-soil meaning overlaps habitatmech:GOLD.f3498a50c0 drainage-basin soil. The proposal explicitly preserves both source identifiers for provenance and does not claim they denote distinct habitat types. Native equivalence reconciliation remains unresolved; no fabricated narrower definition or unreviewed merge is used. Current remaining work: The catchment-soil meaning still overlaps drainage-basin soil. Preserve both source identifiers until an evidence-backed native equivalence decision is reviewed. This source-count correction leaves both nominal catchment-soil identities and their existing overlap unchanged; the native-equivalence question remains open.

## Recommended Actions And Acceptance Checks

### ACT1

Reconcile the existing watershed-soil and drainage-basin-soil overlap through an evidence-backed native equivalence decision.

- Retain both source histories and resolve exact source-concept equivalence.
- Regenerate through maintained inputs and preserve predecessor finding lineage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | https://doi.org/10.1029/2012JG001950; Original Methods 2.4 paragraph 24; complete original page 5 visually inspected | supports | The paper reports fifteen cores collected at five evenly spaced sites and pooling within each site. It does not unambiguously assign fifteen cores to each site. Retain five site composites and the within-site pooling, without asserting either fifteen total or fifteen per site. |
| E2 | data/habitats/; Six complete graph components and entire generated delta | supports | Exactly one experimental-factor description and one context-edge evidence note change in each graph, followed by one actual curation event. All identifiers, treatment-response edges, source references, habitat identities, source annotations and earlier histories are preserved. The 3212 other records are byte-identical. |
| E3 | scripts/run_qc.py; Complete committed gate at ed3f143d5d0419f213fe266a971054fd37e02d94 | supports | The authoritative gate exited zero at the unchanged clean commit. Focused overlay, history, forced-canary, strict-record, reproduction, map and rendered-product checks also passed. |
| E4 | pages/; Six generated pages and source-precision text | supports | Changed context-edge evidence notes and appended history propagate to all six pages. Full node descriptions are verified in the YAML; the existing renderer omits them, as did the pre-change pages. URL identity and semantic map input bytes are unchanged. No visual-layout review is asserted. |
| E5 | reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml; F23 and watershed-soil assessment | supports | The supported catchment-soil meaning overlaps drainage-basin soil. Preserve the existing unresolved equivalence finding and its exact predecessor identity. The present source-count edit does not adjudicate that separate question. |
| E6 | src/habitatmech/templates/habitat.html; Correction of private inspection assumptions | supports | The initial page helper exited 1 because its stripped text-node join inserted spaces around a linked history entry. A second inspection exited 1 because it assumed node descriptions appear in HTML. The corrected inspection preserves raw text-node concatenation and verifies the existing node-description omission against each pre-change page; no maintained product was changed for these helper corrections. |
| REPAIR_E1 | .temp/soil-causal-20261210/thirteen-plus-roley-full-qc-terminal.json; Historical terminal report and exact test-only Git delta | supports | The two obsolete groundwater expectations were repaired in ed3f143d5d0419f213fe266a971054fd37e02d94. Both focused regressions then passed. All curated domain/product bytes and all144 historical proposal inputs remain unchanged; the current capture also includes the two repaired test files. |

## Limits And Additional Notes

- Same-agent partial precision follow-up; no independent peer review or exhaustive scientific approval.
- The local original PDF remains local under user instruction; no upload or new sharing occurred.
- Five site composites, pooled cores and assay bottles retain distinct experimental-unit roles. Repeated habitat placements are shared evidence rather than independent replication.
- The existing source inconsistency between the reported post-flood date and elapsed-time wording remains explicit. No exact elapsed time, molecular mediator, field flux or taxon-specific mechanism is inferred.
- Existing broader process language in riparian and riverside habitat definitions was not resolved by this count correction.
- The watershed-soil native-equivalence finding is carried forward. Prior multi-target continuity and citation findings are not resuperseded by an incomplete target subset; their immutable applied reviews remain authoritative historical observations.
- The existing page renderer omits full node descriptions. These are retained and checked in native YAML; no complete description propagation or visual-layout inspection is claimed.
- No external issue closure, branch publication or merge is asserted.
- The first combined full gate failed on two stale regression expectations. That failure is retained as historical evidence; acceptance relies on the fresh full gate at the test-only successor commit, not on relabeling the failed receipt.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T044041Z-roley-six-soil-core-precision-followup
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Six Roley graph placements: corrected soil-core allocation'
started_at: '2026-12-12T18:49:46Z'
finished_at: '2026-12-13T04:40:41Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scoped source correction with renewed original-page
    inspection, complete graph-component and delta reading, and native committed checks.
    Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Six existing graphs now avoid an unsupported fifteen-cores-per-site detail.
  Five site composites and all measured treatment responses remain intact. No new
  graph coverage is claimed; the catchment-soil equivalence finding remains open.
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/causal_graphs/drainage_basin.yaml
    sha256: 0529fdaed13395d8c19b70d76603f131298a07951a95aef99ea2797a0153d19a
    role: context
  - path: curation/causal_graphs/drainage_basin_soil.yaml
    sha256: 6caf0f22b6e5508f287d6414883bed3d12b7b795668f313ac957dc84ae060fcc
    role: context
  - path: curation/causal_graphs/floodplain_soil.yaml
    sha256: 2c61194e5c8bcf03773dfba861713dabb185c1c9b1b801c8832baba26825a488
    role: context
  - path: curation/causal_graphs/riparian_zone.yaml
    sha256: 4d5eb3cdcfd5c90f413a003e8b77c86e976460dc40ebdcae6d8805c03bcfd750
    role: context
  - path: curation/causal_graphs/riverside.yaml
    sha256: 04c917f336207170567c2906eec62a035b1bce276b8b568618dbcaf78f821a41
    role: context
  - path: curation/causal_graphs/watershed_soil.yaml
    sha256: 7b8595d4410f6786bf6774cd50988fba3d9ac7977ac894f6c02a75c54686b5af
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/drainage_basin.yaml
    sha256: 9ab79f3714fe4ad98929992eec688f587e5cebbba31655252da4e45d85ed9b30
    role: target
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 5701fe1a012b31d44564828030ac7506867af164a35e260a67c9f4e3507ee7ef
    role: target
  - path: data/habitats/terrestrial/floodplain.yaml
    sha256: fde5aa3f4d538b758a19fb7fcff71cffaae67bf2877fe09649400796ee815ba1
    role: target
  - path: data/habitats/terrestrial/riparian_zone.yaml
    sha256: 8326c72963f1d731cfb6db3e77ef693a760859c4e2300f8d094d8a44c64a3178
    role: target
  - path: data/habitats/terrestrial/riverside.yaml
    sha256: 5946266133abc322388942a67d078e53d6f4ffd740a0a0ed2ce29c6cb58355ae
    role: target
  - path: data/habitats/terrestrial/watershed_soil.yaml
    sha256: 88d6beb9b4c85b7158a948a45164544076995b3a244911c4e993be7c94527eb0
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: history/other/drainage_basin/2026-12-12T191910Z-codex-gpt-6-358a52.yaml
    sha256: 5555d3ab59fd020ce548711e3f2dc3dc57593e8daf486e0c3a6a620412318b46
    role: context
  - path: history/other/drainage_basin_soil/2026-12-12T191905Z-codex-gpt-6-e048d9.yaml
    sha256: 7f38ba0ed7ad158c3d66f7e2a8757e55656621669cb1b4bc788d3cfd42c9472e
    role: context
  - path: history/other/floodplain_soil/2026-12-12T191859Z-codex-gpt-6-37d1ca.yaml
    sha256: b39bc3dd64ff5632091fc79a6ae9b02ad8e769926ac92e5bc80e5cf38b489150
    role: context
  - path: history/other/riparian_zone/2026-12-12T191901Z-codex-gpt-6-5aeb7b.yaml
    sha256: d3b7a09de48ba21e965ec25d557ab6862d5c93fe70e44a5450d72ffb61e4bd00
    role: context
  - path: history/other/riverside/2026-12-12T191908Z-codex-gpt-6-679e7b.yaml
    sha256: d689a53f24a8a3d077e395dcf8d549780fe3a5a9ed3a40c54f1252a4aa55ed6d
    role: context
  - path: history/other/watershed_soil/2026-12-12T191903Z-codex-gpt-6-a09914.yaml
    sha256: bfa8c16f0b2b5201f10533a2620277b69745d2edb4ccfd3e4769f464f7407f30
    role: context
  - path: pages/habitats/drainage-basin-envo-00000291.html
    sha256: 8b71fbb45bf3e19c9a7420c2a5b564e27cbf129d9fe155450cf92e7d4c127c45
    role: context
  - path: pages/habitats/drainage-basin-soil-habitatmech-gold-f3498a50c0.html
    sha256: 569ff78791c5755baf9a126a081c4533eda5175038f07c650e1849a6d0067fd7
    role: context
  - path: pages/habitats/floodplain-soil-habitatmech-gold-07fe1c5b62.html
    sha256: c6de9340ed73afe746d3cb8c98ca7dcf7275d51c2c59299816561d21fd7ae515
    role: context
  - path: pages/habitats/riparian-zone-soil-habitatmech-gold-e87336ed95.html
    sha256: 7751ab77df150a93eeb794dc9edbd45e42129233c4b4a54911f212e0ea6a38a6
    role: context
  - path: pages/habitats/riverside-soil-habitatmech-gold-c520027f8e.html
    sha256: 8f078ee51a2d296dabbe909dfdbaf280573816f21ea6c33e24c11a2edc8d29b7
    role: context
  - path: pages/habitats/watershed-soil-habitatmech-gold-2b005cd432.html
    sha256: 221552add7af17292b5e3a2bc92bbac240c7c25ce002df9abf45ff90b2456461
    role: context
  - path: reviews/structured/20261210T201559Z-riverside-soil-causal-and-citation-audit/review.yaml
    sha256: bbb4f16e54ed7242c20939f1287c9fed80b5a7511aa87a1a16d34a4e215df51b
    role: context
  - path: reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml
    sha256: 36b7d60a822697b946175cd77e76759b822604446f48fe87c125055484e89db0
    role: context
  - path: reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
    sha256: 27d4d12bab602be8c6b8951d3f53529f9e68c59ee129407b5e0ae4465330be5f
    role: context
  - path: reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
    sha256: c19c1678d9788e8e1405835c38a6e84b2d03724e05f7d45333590a265017f56e
    role: context
  - path: reviews/structured/20261211T120054Z-upstream-soil-graph-continuity/review.yaml
    sha256: db39660d93ea275a3061760b17208d9cb9836b333d05314ff78f9906b0f1fade
    role: context
  - path: reviews/structured/20261211T173713Z-drainage-basin-soil-denitrification-assay/review.yaml
    sha256: c0abfa2f53062ab4389110a3bdc3e7846baabd0f168ff774ecc85206080c3b63
    role: context
  - path: reviews/structured/20261211T212533Z-drainage-basin-area-component-assay/review.yaml
    sha256: 446c414f1d920bc92d72f3fb53e1330cbb09205e193e08d018e9d3f60f33852b
    role: context
  - path: reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
    sha256: b0b2b6dd1e0ba41d46c8e67c2af0a6922524e0cdbf9690b0694fa31f390bf160
    role: context
  - path: reviews/structured/20261212T130213Z-upstream-soil-graph-continuity-applied/review.yaml
    sha256: 985877667fc40b7c8a145d3d5fa3f2358a2aa1ac08e21d0a5de03780b99cd07e
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
    sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
  - path: tests/test_render_pages.py
    sha256: 5cfc335462fae0627de0e44542ee6cbc094aeb22c230bf78d3a0c4a844a6508e
    role: context
  - path: tests/test_stage2_causal_graph_curation.py
    sha256: b1ac7a44e523f1397982db2540b992d7bf1f9635bdb32af004c68e307a221095
    role: context
targets:
- target_id: habitatmech:GOLD.07fe1c5b62
  path: data/habitats/terrestrial/floodplain.yaml
  label: floodplain soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain_soil.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
- target_id: habitatmech:GOLD.e87336ed95
  path: data/habitats/terrestrial/riparian_zone.yaml
  label: riparian zone soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riparian_zone.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
- target_id: habitatmech:GOLD.2b005cd432
  path: data/habitats/terrestrial/watershed_soil.yaml
  label: watershed soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
- target_id: habitatmech:GOLD.f3498a50c0
  path: data/habitats/terrestrial/drainage_basin_soil.yaml
  label: drainage basin soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin_soil.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
- target_id: habitatmech:GOLD.c520027f8e
  path: data/habitats/terrestrial/riverside.yaml
  label: riverside soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/riverside.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
- target_id: ENVO:00000291
  path: data/habitats/terrestrial/drainage_basin.yaml
  label: drainage basin
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_basin.yaml
    role: Maintained graph context and evidence notes; all identifiers and treatment-response
      edges preserved
scope:
  description: Source-count precision correction on six existing placements of the
    same Roley 2012 experiment.
  selection: Exact six maintained graph owners identified by ignored-inclusive source
    and review searches; the queued unclassified-riparian proposal is separate and
    not applied here.
  coverage: partial
  population_size: 6
  reviewed_target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  exclusions:
  - target: Fresh complete-paper, field-flux and broad identity reassessment
    reason: This follow-up renews Methods 2.4 source-count inspection and checks its
      exact native application; original treatment-response assessments are retained.
evidence:
- evidence_id: E1
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.4 paragraph 24; complete original page 5 visually inspected
  summary: The paper reports fifteen cores collected at five evenly spaced sites and
    pooling within each site. It does not unambiguously assign fifteen cores to each
    site. Retain five site composites and the within-site pooling, without asserting
    either fifteen total or fifteen per site.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E2
  kind: record_content
  reference: data/habitats/
  locator: Six complete graph components and entire generated delta
  summary: Exactly one experimental-factor description and one context-edge evidence
    note change in each graph, followed by one actual curation event. All identifiers,
    treatment-response edges, source references, habitat identities, source annotations
    and earlier histories are preserved. The 3212 other records are byte-identical.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 5a02e9077b446a1924dc7b870aa1407f3dbda308919e0d7443f3f36093d085f6
- evidence_id: E3
  kind: validation
  reference: scripts/run_qc.py
  locator: Complete committed gate at ed3f143d5d0419f213fe266a971054fd37e02d94
  summary: The authoritative gate exited zero at the unchanged clean commit. Focused
    overlay, history, forced-canary, strict-record, reproduction, map and rendered-product
    checks also passed.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 78e70426ed8d7234783f74327a9008efa3ab5f293f49ccd7792bfc37b0e0dc59
- evidence_id: E4
  kind: record_content
  reference: pages/
  locator: Six generated pages and source-precision text
  summary: Changed context-edge evidence notes and appended history propagate to all
    six pages. Full node descriptions are verified in the YAML; the existing renderer
    omits them, as did the pre-change pages. URL identity and semantic map input bytes
    are unchanged. No visual-layout review is asserted.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: a689f3a07301ae36e5f93283eed97f91c179318840f9c45c93e12a3a5178463b
- evidence_id: E5
  kind: record_content
  reference: reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
  locator: F23 and watershed-soil assessment
  summary: The supported catchment-soil meaning overlaps drainage-basin soil. Preserve
    the existing unresolved equivalence finding and its exact predecessor identity.
    The present source-count edit does not adjudicate that separate question.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 914c7203d50c4cf948de92100a240e49288a2379d9d2790d9e705eb0589a8ecc
- evidence_id: E6
  kind: validation
  reference: src/habitatmech/templates/habitat.html
  locator: Correction of private inspection assumptions
  summary: The initial page helper exited 1 because its stripped text-node join inserted
    spaces around a linked history entry. A second inspection exited 1 because it
    assumed node descriptions appear in HTML. The corrected inspection preserves raw
    text-node concatenation and verifies the existing node-description omission against
    each pre-change page; no maintained product was changed for these helper corrections.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 60b0bb2a204487cfd6d3a63217d48ed91e494a2f07e37a5ef601dfc1da05e3ee
- evidence_id: REPAIR_E1
  kind: validation
  reference: .temp/soil-causal-20261210/thirteen-plus-roley-full-qc-terminal.json
  locator: Historical terminal report and exact test-only Git delta
  summary: The two obsolete groundwater expectations were repaired in ed3f143d5d0419f213fe266a971054fd37e02d94.
    Both focused regressions then passed. All curated domain/product bytes and all144
    historical proposal inputs remain unchanged; the current capture also includes
    the two repaired test files.
  accessed_at: '2026-12-13T04:40:41Z'
  support: supports
  snapshot_sha256: 641d66ee1d5ef125a027f13ee857f3b5e142009fac01604ce6b5d693afdc75c6
checks:
- check_id: C1
  name: Complete committed quality gate
  command: just qc
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: Actual terminal receipt, log hash and clean unchanged commit verified.
- check_id: C2
  name: Native corpus reproduction
  command: just verify-corpus
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: The applied focused check passed after forced canaries and full regeneration.
- check_id: C3
  name: Overlay validation
  command: just validate-causal-all
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: All 334 overlay files and 357 graphs passed before canaries; the complete
    gate checks the final committed corpus.
- check_id: C4
  name: Initial private page inspection
  command: uv run python .temp/soil-causal-20261210/check_roley_six_precision.py
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: Focused gates passed; subsequent page assertion failed because of helper
    whitespace handling. Superseded by the corrected inspection.
- check_id: C5
  name: Second private page inspection
  command: uv run python .temp/soil-causal-20261210/inspect_roley_six_products_v2.py
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: The helper assumed full node descriptions appear in HTML. Inspected pre-change
    pages show the same existing omission.
- check_id: C6
  name: Corrected native-output page inspection
  command: uv run python .temp/soil-causal-20261210/inspect_roley_six_products_v3.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: Actual node identities, labels, graph descriptions, directed edges, evidence
    notes and history propagate; omitted node descriptions are explicitly recorded
    and match pre-change behavior.
- check_id: REPAIR1
  name: Previous full gate before regression repair
  command: just qc
  status: failed
  required: false
  exit_code: 1
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  - habitatmech:GOLD.e87336ed95
  - habitatmech:GOLD.2b005cd432
  - habitatmech:GOLD.f3498a50c0
  - habitatmech:GOLD.c520027f8e
  - ENVO:00000291
  summary: 'Historical run at dc13: 1301 passed,27 skipped and2 failed. Both failures
    asserted the retired groundwater graph. The exact two-file test-only commit updates
    those assertions; the fresh passed C1 is authoritative.'
findings:
- finding_id: F1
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
    reviewed. This source-count correction leaves both nominal catchment-soil identities
    and their existing overlap unchanged; the native-equivalence question remains
    open.'
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - identifier
  - definition
  evidence_ids:
  - E2
  - E5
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
    review_id: 20261212T183231Z-eighteen-owners-applied-followup
    finding_id: F23
assessments:
- assessment_id: A1
  area: evidence
  topic: 'floodplain soil: source-core precision'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.07fe1c5b62
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A2
  area: evidence
  topic: 'riparian zone soil: source-core precision'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e87336ed95
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A3
  area: evidence
  topic: 'watershed soil: source-core precision'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A4
  area: evidence
  topic: 'drainage basin soil: source-core precision'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f3498a50c0
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A5
  area: evidence
  topic: 'riverside soil: source-core precision'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.c520027f8e
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A6
  area: evidence
  topic: 'drainage basin: source-core precision'
  outcome: supported
  target_ids:
  - ENVO:00000291
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The applied wording preserves five sampled sites and within-site pooling
    while withdrawing the unsupported fifteen-per-site allocation. All graph identifiers
    and the previously supported stream-water versus Dry response remain unchanged.
    This remains one shared experiment, not independent replication across habitat
    placements.
- assessment_id: A7
  area: identity
  topic: Catchment-soil native equivalence remains unresolved
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E2
  - E5
  summary: No new merge, narrower identity or ecological disjointness claim is introduced.
    The two existing source identities retain the unresolved equivalence question.
actions:
- action_id: ACT1
  description: Reconcile the existing watershed-soil and drainage-basin-soil overlap
    through an evidence-backed native equivalence decision.
  finding_ids:
  - F1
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
  - Retain both source histories and resolve exact source-concept equivalence.
  - Regenerate through maintained inputs and preserve predecessor finding lineage.
limitations:
- Same-agent partial precision follow-up; no independent peer review or exhaustive
  scientific approval.
- The local original PDF remains local under user instruction; no upload or new sharing
  occurred.
- Five site composites, pooled cores and assay bottles retain distinct experimental-unit
  roles. Repeated habitat placements are shared evidence rather than independent replication.
- The existing source inconsistency between the reported post-flood date and elapsed-time
  wording remains explicit. No exact elapsed time, molecular mediator, field flux
  or taxon-specific mechanism is inferred.
- Existing broader process language in riparian and riverside habitat definitions
  was not resolved by this count correction.
- The watershed-soil native-equivalence finding is carried forward. Prior multi-target
  continuity and citation findings are not resuperseded by an incomplete target subset;
  their immutable applied reviews remain authoritative historical observations.
- The existing page renderer omits full node descriptions. These are retained and
  checked in native YAML; no complete description propagation or visual-layout inspection
  is claimed.
- No external issue closure, branch publication or merge is asserted.
- The first combined full gate failed on two stale regression expectations. That failure
  is retained as historical evidence; acceptance relies on the fresh full gate at
  the test-only successor commit, not on relabeling the failed receipt.
links:
- reviews/structured/20261211T212533Z-drainage-basin-area-component-assay/review.yaml
- reviews/structured/20261211T120054Z-upstream-soil-graph-continuity/review.yaml
- reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
- reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
- reviews/structured/20261210T201559Z-riverside-soil-causal-and-citation-audit/review.yaml
- reviews/structured/20261212T130213Z-upstream-soil-graph-continuity-applied/review.yaml
- reviews/structured/20261212T183231Z-eighteen-owners-applied-followup/review.yaml
- reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
- reviews/structured/20261210T202154Z-riverside-soil-applied-assay-and-citations/review.yaml
- reviews/structured/20261212T045738Z-watershed-soil-scope-and-assay-proposal/review.yaml
- reviews/structured/20261211T173713Z-drainage-basin-soil-denitrification-assay/review.yaml
```
