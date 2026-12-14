# Oil reservoir: parent corrections and a produced-water isolate assay

- Review: 20261213T233611Z-oil-reservoir-guar-isolate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T23:34:18.031010Z
- Finished UTC: 2026-12-13T23:36:11.430651Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private proposal removes three GOLD context-parent contributions while retaining the subsurface-landform superclass. A controlled guar amendment of a produced-water isolate supports parallel sulfide and acetate concentration responses. The broad ENVO class includes gas reservoirs, but the legacy shale-source mapping rationale and its exact source scope remain unresolved. The maintained record is still graphless.

## Scope And Provenance

One ENVO reservoir owner, all four contributing source concepts, hierarchy and a bounded laboratory example.

Selection: ENVO:00002185 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002185 | data/habitats/terrestrial/oil_reservoir.yaml | generated | oil reservoir |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00002185 | Focused native validation passed; log SHA256 7e066ef11c7e68b59897e1727487c0773ec4da45cad426071a26f2eeba32fbbc. |
| current-strict | passed | True | ENVO:00002185 | Focused native validation passed; log SHA256 08484fa56f98b1109a8fe0cc692569985941221f485942573eeef3701685887d. |
| projection-strict | passed | True | ENVO:00002185 | Focused native validation passed; log SHA256 dcf75ece2a854e7d321b59897fd7ed1bd976ca2606450c0a3acbf31fdd7918ab. |
| Complete-concept isolation | passed | True | ENVO:00002185 | One exact owner changes only causal_graphs, parent_habitats and derived exclusion history; all 3217 other complete concepts are unchanged. |
| Applied quality gate | unavailable | True | ENVO:00002185 | Unapplied proposal. The preceding corrected commit has a separate full quality gate still running. |
| Applied ontology correspondence | unavailable | True | ENVO:00002185 | Unapplied proposal. The preceding corrected commit has a separate full quality gate still running. |

## Scientific And Domain Assessments

### Broad fluid-hydrocarbon reservoir

identity: supported. Targets: ENVO:00002185.

The independent ENVO definition includes gas reservoirs and supports the scoped laboratory example. It remains a landform, distinct from equipment or extracted water.

### GOLD context contributions versus strict broader classes

grounding: concern. Targets: ENVO:00002185.

Remove only the three guarded context contributions; preserve the independent subsurface-landform superclass and all source provenance.

### Attestation and taxon evidence semantics

provenance: supported. Targets: ENVO:00002185.

Keep organism, taxon, later BioSample and study counts separate. Ranked PREGO associations are not independent experimental replicates or proof of characteristic abundance. Existing native REVIEWED status is not a new scientific sign-off.

### Parallel guar-associated culture responses

graph: supported. Targets: ENVO:00002185.

The no-guar and heat-killed controls support the selected responses in DL-01 cultures. The context edge records sample association; neither response is inferred solely from taxon occurrence.

### Legacy shale-source rationale and specificity

grounding: concern. Targets: ENVO:00002185.

Decision 909 explains CLOSE by saying ENVO excludes gas, contrary to its current definition and synonym. Shale specificity and exact source equivalence require a new item-level mapping assessment. The proposed graph does not endorse that historical rationale or convert CLOSE to exact.

## Findings

### F1: Three source-context parents are not established broader classes

major / open / confirmed; issue key: oil-reservoir-gold-context-parents.

Apply the three exact exclusions while preserving the independent ENVO subsurface-landform edge.

### F2: A supported isolate experiment is absent

minor / open / confirmed; issue key: oil-reservoir-causal-graph-gap.

Add the reviewed guar-to-sulfide and guar-to-acetate culture responses with explicit produced-water origin and measurement scope.

### F3: Shale-source mapping rationale conflicts with the current ontology scope

major / open / confirmed; issue key: oil-reservoir-shale-source-mapping-rationale.

The maintained decision claims ENVO covers oil but not gas; the ontology explicitly describes fluid hydrocarbons and has an oil-and-gas-reservoir synonym. A new item-level assessment must also address shale specificity and whether source identity should remain merged or use a broader-parent relation. This parent/graph proposal leaves that source mapping unchanged and does not resolve this finding.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and exact context-parent corrections after preceding acceptance.

- Wait for preceding fixed53 acceptance; refresh exact inputs and finding heads.
- Apply only the reviewed overlay and three exact parent-exclusion rows. Preserve the independent subsurface-landform parent, broad identity, synonyms, source counts/units or omissions, taxa and native lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: CREATE for the overlay and EDIT for hierarchy.
- Force and read the complete canary, regenerate and inspect all corpus/site products, and pass strict validation, reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1/F2. Retain F3 and all laboratory, source-membership and evidence-access limits.

### R2

Reassess the shale-specific source mapping against the current broad reservoir definition.

- Read the exact source identity and current ontology scope; distinguish shale specificity from oil-versus-gas coverage.
- Choose an evidence-backed native source resolution and append provenance without rewriting committed history. No assumed exact equivalence or automatic graph propagation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/oil_reservoir.yaml; Whole maintained record | supports | EXACT/REVIEWED ENVO fluid-hydrocarbon subsurface landform. Four source attestations, four current parents, five synonyms, 25 ranked PREGO associations and native history; no graph. |
| E2 | .temp/soil-causal-20261210/oil-reservoir-private/exact-context.json; Decisions 909/929/954/1485; GOLD paths 234/1400/1440; PREGO habitat 270 and taxa 6220-6244; PATHS 664; all 19 selected study-path rows | supports | The three GOLD source paths and one PREGO source resolve to this ENVO owner. Frozen count semantics are 77 ORGANISM and 28 TAXON units; the two other GOLD source rows have no positive count. Neighbor-only selected rows are distinguished from owner rows. Bounded hidden/ignored-inclusive review discovery found no exact native target review. |
| E3 | .temp/soil-causal-20261210/oil-reservoir-private/exact-context.json; Ontology terms 7024/7265/7266/8453 and subclass edge 5384 | supports | The reservoir definition contains fluid hydrocarbons in porous or fractured rock; oil and gas reservoir is an ontology synonym. The maintained ontology edge supports subsurface landform. A biome and industrial wastewater are different kinds of entity. |
| E4 | data/habitats/aquatic/deep_subsurface__45e0aabf.yaml; Whole aquatic Deep subsurface parent record | supports | The GOLD parent denotes a broad aquatic subsurface setting. It does not by itself establish that the reservoir landform is a subtype of that whole environment. |
| E5 | https://doi.org/10.3389/fmicb.2016.00988; Methods: Site Description and Samples Collection, Enrichment and Isolation, Analytical Techniques; Results: Isolation and Characterization, Acetate and Sulfide Production | supports | DL-01 was isolated from upstream commingled produced water at a Barnett Shale gas facility. Guar and thiosulfate were tested in culture; dissolved sulfide and acetate were measured by methylene-blue assay and HPLC. Source sampling does not establish native reservoir residency. |
| E6 | https://www.frontiersin.org/files/Articles/184051/xml-images/fmicb-07-00988-g004.webp; Original Figure 4A/B pixels and original JATS caption | supports | Live cultures with 0.5 percent guar and thiosulfate show greater dissolved sulfide and acetate accumulation than no-guar and autoclaved-cell controls. These are parallel culture concentration responses; no exact replicate count, error definition, rate or significance level is assigned. |
| E7 | .temp/soil-causal-20261210/oil-reservoir-liang2016-source-assessment.json; Scientific scope and source provenance | supports | One produced-water isolate is an associated laboratory example for the broad reservoir class. No gene, protein, sulfate-reduction, field corrosion, exact GOLD specimen or universal reservoir claim is introduced. |
| E8 | .temp/soil-causal-20261210/oil-reservoir-liang2016-projection-proof.json; Private graph, three exact exclusions and complete projection | supports | One graph, four nodes and three edges: one context link and two measured responses. All focused checks pass; no actual graph event, native history, canonical review or maintained mutation yet. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- No proof of reservoir residency or in-situ activity; introduced organisms and surface transport are not excluded.
- No exact assay replicate count or error-bar definition established. MPN triplicates and September field-library replicates are different experiments.
- The abstract reports37C but Methods describe31C enrichment and37C biocide assays; no exact Figure4 assay temperature is encoded.
- Raw figure concentrations include background; no exact net effect size, slope, rate, p-value or field flux is inferred.
- No sulfate-reduction, corrosion, acetate-to-sulfide, particular enzyme, gene or protein edge. The authors report sulfate was not used with guar.
- DL-01 remains a source-reported strain name; it is not equated with H.kushneri or PREGO-listed H.salsuginis. No independent sequence or current taxonomic audit.
- No exact original GOLD specimen reconstructed. Supplements, other figure pixels, rawdata and all current PREGO taxonomy were not audited.
- The complete current and projected records, original Methods/Results, original Figure 4 pixels and caption were read. Other original figure pixels, supplements and raw measurements were not audited.
- The independent broad ENVO identity is retained, but exact source membership and the legacy shale-source mapping rationale remain unresolved. The original 77-organism cohort was not reconstructed.
- Both the original CC-BY4 JATS and selected publisher figure are locally durable after separate exit-2 ingestions; Drive publication remains pending. No immediate retry or sharing claim.
- One malformed, unselected raw BioSample inventory row was recorded during context extraction. No selected row is malformed and no unrelated inventory fix is included.
- CBORG provider budgets were exhausted earlier; no paid retry, credential/configuration change or outbound message.
- No maintained application, actual event/history, canonical save or full acceptance. Native status remains derived from existing inputs.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T233611Z-oil-reservoir-guar-isolate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Oil reservoir: parent corrections and a produced-water isolate assay'
started_at: '2026-12-13T23:34:18.031010Z'
finished_at: '2026-12-13T23:36:11.430651Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of the whole current and projected
    records, all exact source rows, original assay Methods/Results and Figure 4 pixels.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 4d595cc345b60c83bbb6362ab221bf91c5264a14
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: c279e6d24969c0c9f0cf4f486bfde70a118762b4af3b706f20eb152710a15dd9
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
    role: context
  - path: conf/record_review.yaml
    sha256: c2f5d0eb4c5744f5fe354c92184ddab144dc2688dba952b032b4f3d597bc08d6
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 3d61a60c6ecc28ff9889a12b3e4d640557cdc75eb5efa56e8ebbc5ff600293f8
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/deep_subsurface__45e0aabf.yaml
    sha256: 83df42364069e6c1fd73c5720c79f0ad14b2147273a9c7e3f3c499c23ad503ea
    role: context
  - path: data/habitats/terrestrial/oil_reservoir.yaml
    sha256: 091dd4b2be2cf7a26ad7c42451a8b60b1214aecab56bd3b7ac9219082aea1d9a
    role: target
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002185
  path: data/habitats/terrestrial/oil_reservoir.yaml
  label: oil reservoir
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_reservoir.yaml
    role: Maintained target input
summary: A private proposal removes three GOLD context-parent contributions while
  retaining the subsurface-landform superclass. A controlled guar amendment of a produced-water
  isolate supports parallel sulfide and acetate concentration responses. The broad
  ENVO class includes gas reservoirs, but the legacy shale-source mapping rationale
  and its exact source scope remain unresolved. The maintained record is still graphless.
scope:
  description: One ENVO reservoir owner, all four contributing source concepts, hierarchy
    and a bounded laboratory example.
  selection: ENVO:00002185 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002185
  exclusions:
  - target: Oil-well equipment, produced-water materials, mixed Fracking water source
      and neighboring sediment records
    reason: Distinct identities; no graph propagation, sample equivalence or native
      edit to these neighbors.
  - target: Reservoir-wide microbial pathways and pipeline corrosion
    reason: The selected culture experiment does not establish in-situ activity, strain
      residency, field rates or corrosion causation.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/oil-reservoir-private/oil_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002185
  summary: Focused native validation passed; log SHA256 7e066ef11c7e68b59897e1727487c0773ec4da45cad426071a26f2eeba32fbbc.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/oil_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002185
  summary: Focused native validation passed; log SHA256 08484fa56f98b1109a8fe0cc692569985941221f485942573eeef3701685887d.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/oil-reservoir-private/projection-oil_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002185
  summary: Focused native validation passed; log SHA256 dcf75ece2a854e7d321b59897fd7ed1bd976ca2606450c0a3acbf31fdd7918ab.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_oil_reservoir_liang2016.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002185
  summary: One exact owner changes only causal_graphs, parent_habitats and derived
    exclusion history; all 3217 other complete concepts are unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002185
  summary: Unapplied proposal. The preceding corrected commit has a separate full
    quality gate still running.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002185
  summary: Unapplied proposal. The preceding corrected commit has a separate full
    quality gate still running.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/oil_reservoir.yaml
  locator: Whole maintained record
  summary: EXACT/REVIEWED ENVO fluid-hydrocarbon subsurface landform. Four source
    attestations, four current parents, five synonyms, 25 ranked PREGO associations
    and native history; no graph.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 091dd4b2be2cf7a26ad7c42451a8b60b1214aecab56bd3b7ac9219082aea1d9a
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-private/exact-context.json
  locator: Decisions 909/929/954/1485; GOLD paths 234/1400/1440; PREGO habitat 270
    and taxa 6220-6244; PATHS 664; all 19 selected study-path rows
  summary: The three GOLD source paths and one PREGO source resolve to this ENVO owner.
    Frozen count semantics are 77 ORGANISM and 28 TAXON units; the two other GOLD
    source rows have no positive count. Neighbor-only selected rows are distinguished
    from owner rows. Bounded hidden/ignored-inclusive review discovery found no exact
    native target review.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 2beca35150841e0cd8eaa02b2df22d9e33918137489cb410aab4a7868c9f1a3b
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-private/exact-context.json
  locator: Ontology terms 7024/7265/7266/8453 and subclass edge 5384
  summary: The reservoir definition contains fluid hydrocarbons in porous or fractured
    rock; oil and gas reservoir is an ontology synonym. The maintained ontology edge
    supports subsurface landform. A biome and industrial wastewater are different
    kinds of entity.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 2beca35150841e0cd8eaa02b2df22d9e33918137489cb410aab4a7868c9f1a3b
- evidence_id: E4
  kind: record_content
  reference: data/habitats/aquatic/deep_subsurface__45e0aabf.yaml
  locator: Whole aquatic Deep subsurface parent record
  summary: The GOLD parent denotes a broad aquatic subsurface setting. It does not
    by itself establish that the reservoir landform is a subtype of that whole environment.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 83df42364069e6c1fd73c5720c79f0ad14b2147273a9c7e3f3c499c23ad503ea
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2016.00988
  locator: 'Methods: Site Description and Samples Collection, Enrichment and Isolation,
    Analytical Techniques; Results: Isolation and Characterization, Acetate and Sulfide
    Production'
  summary: DL-01 was isolated from upstream commingled produced water at a Barnett
    Shale gas facility. Guar and thiosulfate were tested in culture; dissolved sulfide
    and acetate were measured by methylene-blue assay and HPLC. Source sampling does
    not establish native reservoir residency.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 0ac5c1155311aa6b636b52ee03835ef472b1b4702699ffe826b8bd9f6bba1224
- evidence_id: E6
  kind: primary_source
  reference: https://www.frontiersin.org/files/Articles/184051/xml-images/fmicb-07-00988-g004.webp
  locator: Original Figure 4A/B pixels and original JATS caption
  summary: Live cultures with 0.5 percent guar and thiosulfate show greater dissolved
    sulfide and acetate accumulation than no-guar and autoclaved-cell controls. These
    are parallel culture concentration responses; no exact replicate count, error
    definition, rate or significance level is assigned.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 98cf572405253dd33035f238c6183c7733a7fc0ca7ab93631da2d8ebc0597c8a
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/oil-reservoir-liang2016-source-assessment.json
  locator: Scientific scope and source provenance
  summary: One produced-water isolate is an associated laboratory example for the
    broad reservoir class. No gene, protein, sulfate-reduction, field corrosion, exact
    GOLD specimen or universal reservoir claim is introduced.
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 5dce9b1b922095dda84a54503f200ec8c9ab8876cf6cb5dc3d3463c3a11c11c7
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/oil-reservoir-liang2016-projection-proof.json
  locator: Private graph, three exact exclusions and complete projection
  summary: 'One graph, four nodes and three edges: one context link and two measured
    responses. All focused checks pass; no actual graph event, native history, canonical
    review or maintained mutation yet.'
  accessed_at: '2026-12-13T23:36:11.430651Z'
  support: supports
  snapshot_sha256: 15508aee522153d837399475c7cbe5b8ba802a7a349ed1c78201a8d598463ee9
assessments:
- assessment_id: A1
  area: identity
  topic: Broad fluid-hydrocarbon reservoir
  outcome: supported
  target_ids:
  - ENVO:00002185
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The independent ENVO definition includes gas reservoirs and supports the
    scoped laboratory example. It remains a landform, distinct from equipment or extracted
    water.
- assessment_id: A2
  area: grounding
  topic: GOLD context contributions versus strict broader classes
  outcome: concern
  target_ids:
  - ENVO:00002185
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E8
  summary: Remove only the three guarded context contributions; preserve the independent
    subsurface-landform superclass and all source provenance.
- assessment_id: A3
  area: provenance
  topic: Attestation and taxon evidence semantics
  outcome: supported
  target_ids:
  - ENVO:00002185
  evidence_ids:
  - E1
  - E2
  summary: Keep organism, taxon, later BioSample and study counts separate. Ranked
    PREGO associations are not independent experimental replicates or proof of characteristic
    abundance. Existing native REVIEWED status is not a new scientific sign-off.
- assessment_id: A4
  area: graph
  topic: Parallel guar-associated culture responses
  outcome: supported
  target_ids:
  - ENVO:00002185
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
  summary: The no-guar and heat-killed controls support the selected responses in
    DL-01 cultures. The context edge records sample association; neither response
    is inferred solely from taxon occurrence.
- assessment_id: A5
  area: grounding
  topic: Legacy shale-source rationale and specificity
  outcome: concern
  target_ids:
  - ENVO:00002185
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Decision 909 explains CLOSE by saying ENVO excludes gas, contrary to its
    current definition and synonym. Shale specificity and exact source equivalence
    require a new item-level mapping assessment. The proposed graph does not endorse
    that historical rationale or convert CLOSE to exact.
findings:
- finding_id: F1
  issue_key: oil-reservoir-gold-context-parents
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Three source-context parents are not established broader classes
  description: Apply the three exact exclusions while preserving the independent ENVO
    subsurface-landform edge.
  target_ids:
  - ENVO:00002185
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Hierarchy and source identity/grounding reasoning are major.
    The optional graph gap is minor. No finding closes before accepted application
    or a separately supported mapping decision.
- finding_id: F2
  issue_key: oil-reservoir-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported isolate experiment is absent
  description: Add the reviewed guar-to-sulfide and guar-to-acetate culture responses
    with explicit produced-water origin and measurement scope.
  target_ids:
  - ENVO:00002185
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E6
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_reservoir.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Hierarchy and source identity/grounding reasoning are major.
    The optional graph gap is minor. No finding closes before accepted application
    or a separately supported mapping decision.
- finding_id: F3
  issue_key: oil-reservoir-shale-source-mapping-rationale
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Shale-source mapping rationale conflicts with the current ontology scope
  description: The maintained decision claims ENVO covers oil but not gas; the ontology
    explicitly describes fluid hydrocarbons and has an oil-and-gas-reservoir synonym.
    A new item-level assessment must also address shale specificity and whether source
    identity should remain merged or use a broader-parent relation. This parent/graph
    proposal leaves that source mapping unchanged and does not resolve this finding.
  target_ids:
  - ENVO:00002185
  field_paths:
  - source_attestations.mapping_predicate
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Hierarchy and source identity/grounding reasoning are major.
    The optional graph gap is minor. No finding closes before accepted application
    or a separately supported mapping decision.
actions:
- action_id: R1
  description: Apply the reviewed graph and exact context-parent corrections after
    preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00002185
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/oil_reservoir.yaml
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  generator: Native causal overlay, GOLD parent exclusions and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 acceptance; refresh exact inputs and finding heads.
  - Apply only the reviewed overlay and three exact parent-exclusion rows. Preserve
    the independent subsurface-landform parent, broad identity, synonyms, source counts/units
    or omissions, taxa and native lifecycle.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: CREATE for
    the overlay and EDIT for hierarchy.'
  - Force and read the complete canary, regenerate and inspect all corpus/site products,
    and pass strict validation, reproduction, ontology correspondence and fresh full
    QC.
  - Save an applied scientific follow-up before resolving F1/F2. Retain F3 and all
    laboratory, source-membership and evidence-access limits.
- action_id: R2
  description: Reassess the shale-specific source mapping against the current broad
    reservoir definition.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00002185
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  acceptance_checks:
  - Read the exact source identity and current ontology scope; distinguish shale specificity
    from oil-versus-gas coverage.
  - Choose an evidence-backed native source resolution and append provenance without
    rewriting committed history. No assumed exact equivalence or automatic graph propagation.
limitations:
- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- No proof of reservoir residency or in-situ activity; introduced organisms and surface
  transport are not excluded.
- No exact assay replicate count or error-bar definition established. MPN triplicates
  and September field-library replicates are different experiments.
- The abstract reports37C but Methods describe31C enrichment and37C biocide assays;
  no exact Figure4 assay temperature is encoded.
- Raw figure concentrations include background; no exact net effect size, slope, rate,
  p-value or field flux is inferred.
- No sulfate-reduction, corrosion, acetate-to-sulfide, particular enzyme, gene or
  protein edge. The authors report sulfate was not used with guar.
- DL-01 remains a source-reported strain name; it is not equated with H.kushneri or
  PREGO-listed H.salsuginis. No independent sequence or current taxonomic audit.
- No exact original GOLD specimen reconstructed. Supplements, other figure pixels,
  rawdata and all current PREGO taxonomy were not audited.
- The complete current and projected records, original Methods/Results, original Figure
  4 pixels and caption were read. Other original figure pixels, supplements and raw
  measurements were not audited.
- The independent broad ENVO identity is retained, but exact source membership and
  the legacy shale-source mapping rationale remain unresolved. The original 77-organism
  cohort was not reconstructed.
- Both the original CC-BY4 JATS and selected publisher figure are locally durable
  after separate exit-2 ingestions; Drive publication remains pending. No immediate
  retry or sharing claim.
- One malformed, unselected raw BioSample inventory row was recorded during context
  extraction. No selected row is malformed and no unrelated inventory fix is included.
- CBORG provider budgets were exhausted earlier; no paid retry, credential/configuration
  change or outbound message.
- No maintained application, actual event/history, canonical save or full acceptance.
  Native status remains derived from existing inputs.
links:
- .temp/soil-causal-20261210/oil-reservoir-liang2016-projection-proof.json
- .temp/soil-causal-20261210/oil-reservoir-liang2016-projection-reading.json
- .temp/soil-causal-20261210/oil-reservoir-liang2016-source-assessment.json
```
