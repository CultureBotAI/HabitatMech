# Carbon dioxide isotope response to mixed enrichment in ditch sediment

- Review: 20261215T101304Z-drainage-ditch-assay-review
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T10:08:53.542733Z
- Finished UTC: 2026-12-15T10:13:04.749977Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Adding mixed enrichment to brackish ditch-sediment microcosms increased the observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13 methane. The separately unamended third arm is outside the contrast.

## Scope And Provenance

Review of the complete c384 target, native input rows, current finding heads and evidence for the selected experimental graph.

Selection: One wetland record with a direct experimental comparison and an unoccupied graph slot.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000140 | data/habitats/aquatic/drainage_ditch.yaml | generated | drainage ditch |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Committed input and row identity | passed | True | ENVO:00000140 | Current record and tracked inputs match the captured c384 commit. Checked source identifiers: ENVO:00000140, habitatmech:GOLD.a4179e8fdc, gold.ecosystem:7922, gold.ecosystem:7923, Drainage ditch. Four source tables changed since the earlier reading. Comparison of all added and removed rows found zero matching target or source rows in curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. |
| Native graph and closed-schema projection | passed | True | ENVO:00000140 | The native generator reproduced the original target byte for byte. All three selected owners were the only changed records among 3218. This owner gained only its graph. |
| Native finding lineage | passed | True | ENVO:00000140 | Checked 2795 local canonical review pairs with native aggregation of the pertinent families. envo-00000140-context-parent resolved (20261012T005543Z-drainage_ditch-followup F1); envo-00000140-ontology-synonym-scope open (20261012T005543Z-drainage_ditch-followup F2) |

## Scientific And Domain Assessments

### Sample and habitat identity

identity: supported. Targets: ENVO:00000140.

The studied peat sediment and water came from a brackish ditch at Westzaan. The native habitat is the channel with parent ENVO:00000037. GOLD nodes 7922 and 7923 share its frozen source path. The record omits source count and unit and preserves the freshwater-material parent exclusion.

### Assigned contrast and observed response

graph: supported. Targets: ENVO:00000140.

Adding mixed enrichment to brackish ditch-sediment microcosms increased the observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13 methane. The separately unamended third arm is outside the contrast.

### Sampling and outcome units

quantity: supported. Targets: ENVO:00000140.

The experiment prepared four bottles for each treatment and sacrificed one for DNA extraction, leaving three for the measured response. The bottles contained sediment and site water and were incubated under dark anoxic conditions. Allocation was not reported as random.

### Record inputs and finding continuity

provenance: supported. Targets: ENVO:00000140.

Current record and tracked inputs match the captured c384 commit. Checked source identifiers: ENVO:00000140, habitatmech:GOLD.a4179e8fdc, gold.ecosystem:7922, gold.ecosystem:7923, Drainage ditch. Four source tables changed since the earlier reading. Comparison of all added and removed rows found zero matching target or source rows in curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv, curation/record_annotation_corrections.tsv, curation/term_requests.tsv. envo-00000140-context-parent resolved (20261012T005543Z-drainage_ditch-followup F1); envo-00000140-ontology-synonym-scope open (20261012T005543Z-drainage_ditch-followup F2)

### Synonym provenance

scope: concern. Targets: ENVO:00000140.

The native record still labels canal and rhyne as exact synonyms. Earlier synonym-scope evidence remains relevant to issue 1249.

## Findings

### F1: Related or broader/narrower ontology names are promoted to exact

major / open / confirmed; issue key: envo-00000140-ontology-synonym-scope.

The current generated record still presents canal and rhyne as exact synonyms, while the historical inspected official OWL classified them as related. The source snapshot loses type information. This graph-only increment preserves the existing shared issue rather than silently disposing of it or changing shared extraction infrastructure.

### F2: The supported ditch microcosm example is not yet represented

minor / open / confirmed; issue key: envo-00000140-isotope-assay-graph-not-applied.

The committed record has no causal graph. Adding mixed enrichment to brackish ditch-sediment microcosms increased the observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13 methane. The separately unamended third arm is outside the contrast.

## Recommended Actions And Acceptance Checks

### A1

Resolve shared1249 with governed typed-synonym ingestion. Retain genuine exact names and PREGO related names; test multiscope and unknown cases rather than globally downgrading every synonym.

- Change only maintained inputs with exact source/edge keys; preserve independent parents, identities, source counts/units and native lifecycle.
- Inspect claim-level sources; append required curation history, add focused regressions, inspect a seed canary and regenerate affected products.
- Pass schema, strict, product-label, corpus reproduction, causal/history, review-integrity and full QC; save a linked successor for each finding disposition.

### A2

Apply the reviewed comparison to this habitat through its authoritative causal overlay.

- Save this assessment with its committed source inputs.
- Append one graph event and one native history, seed and inspect the full target canary, and validate the overlay and generated record.
- Keep the reviewed treatment, experimental units and measured endpoint. Confirm the generated products and full suite on the integrated commit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/aquatic/drainage_ditch.yaml; Complete record and source attestations at c384dd71b7917fc104fb73438564508349d91169 | supports | The native owner is a drainage channel with parent ENVO:00000037. The frozen GOLD path has two node IDs, 7922 and 7923. Its generated source count and unit are absent. The freshwater-material parent is excluded. |
| E2 | https://doi.org/10.1093/femsle/fnad041; Methods on location and microcosms, brackish-sediment methane results and Figure 3A | supports | The studied peat sediment and water came from a brackish ditch at Westzaan. Adding mixed enrichment to brackish ditch-sediment microcosms increased the observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13 methane. The separately unamended third arm is outside the contrast. The experiment prepared four bottles for each treatment and sacrificed one for DNA extraction, leaving three for the measured response. The bottles contained sediment and site water and were incubated under dark anoxic conditions. Allocation was not reported as random. |
| E3 | src/habitatmech/seed.py; Native projected record before its new event | supports | Among 3218 generated concepts, this record gains only the causal_graphs field. The validated graph content before its event has SHA-256 5c2e34f8372454081f7462d5969f5cefa74de80f592a73139fc6c436ca154374. |
| E4 | reviews/structured/20261012T005543Z-drainage_ditch-followup/review.yaml; F1 | supports | Verified current resolved head for envo-00000140-context-parent. |
| E5 | reviews/structured/20261012T005543Z-drainage_ditch-followup/review.yaml; F2 | supports | Verified current open head for envo-00000140-ontology-synonym-scope. |

## Limits And Additional Notes

- The headspace ratio measures a labelled carbon response. It does not give an absolute methane consumption rate, organism-specific activity or a field emission change.
- Adding the whole enrichment leaves biomass and associated contributions inseparable. The study does not establish exclusive nitrate-pathway mediation.
- The native record still labels canal and rhyne as exact synonyms. Earlier synonym-scope evidence remains relevant to issue 1249.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T101304Z-drainage-ditch-assay-review
kind: record
repository: CultureBotAI/HabitatMech
title: Carbon dioxide isotope response to mixed enrichment in ditch sediment
started_at: '2026-12-15T10:08:53.542733Z'
finished_at: '2026-12-15T10:13:04.749977Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the complete target, the original study
    and the corrected candidate in this worktree before application. This is a self-review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Adding mixed enrichment to brackish ditch-sediment microcosms increased the
  observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated
  tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13
  methane. The separately unamended third arm is outside the contrast.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 1e3b4c9c7d6b0c399500d8a11c8c74593621a3a53b7a6e9b14b59869477457e3
    role: context
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: 42d81baf2b08d6c6ab55e3f987d89e6e14c6a06b39e054dfaac21319746e9d65
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 4e4c9240315750d4537b713c16dc7133827fe735e74746f06b8b05d1248fb432
    role: context
  - path: curation/term_requests.tsv
    sha256: 3e6df9fbf2122dbe38cb37a996678428b846c664a128eb7a876a441e26501304
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/drainage_ditch.yaml
    sha256: 4cd9104f15f7225f123c47ab7eae51828ec541abf8499f02136b81003e417ff1
    role: target
  - path: data/habitats/engineered/bioreactor.yaml
    sha256: e16c558a11a93aee99cb6d3fc40b2892697dee2597015de4ec7d3b2dda3b632d
    role: context
  - path: data/habitats/engineered/denitrification.yaml
    sha256: 85375959477925ff87ea02ce44887a1675e1857cef1d5cf74b501453d1cbae06
    role: context
  - path: data/habitats/engineered/ditch.yaml
    sha256: b3611f2505267fa2627bcca6ce3ab0f00c688e5b0a7dd68942d6bc5b40370819
    role: context
  - path: data/habitats/engineered/woodchip_bioreactor_wbr.yaml
    sha256: aef29b55757ebfb604265c66b81052bfe180c231dc64566429cce52dc59783fb
    role: context
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: reviews/structured/20261012T001737Z-drainage_ditch/review.yaml
    sha256: 0de83c46e7abfe394722c044670bc87a03695403ad8d11739df0e398ace8e426
    role: context
  - path: reviews/structured/20261012T005543Z-drainage_ditch-followup/review.yaml
    sha256: ab89d949a2ae96b90ff48e5945ae938bd939001bca464aa8306b3d224ea7b5cb
    role: context
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000140
  path: data/habitats/aquatic/drainage_ditch.yaml
  label: drainage ditch
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_ditch.yaml
    role: Potential exact-owner mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source decision
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Reviewed distinction between ditch and contained freshwater
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Frozen source attestation
scope:
  description: Review of the complete c384 target, native input rows, current finding
    heads and evidence for the selected experimental graph.
  selection: One wetland record with a direct experimental comparison and an unoccupied
    graph slot.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000140
  exclusions: []
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/aquatic/drainage_ditch.yaml
  locator: Complete record and source attestations at c384dd71b7917fc104fb73438564508349d91169
  summary: The native owner is a drainage channel with parent ENVO:00000037. The frozen
    GOLD path has two node IDs, 7922 and 7923. Its generated source count and unit
    are absent. The freshwater-material parent is excluded.
  accessed_at: '2026-12-15T10:13:04.749977Z'
  support: supports
  snapshot_sha256: 4cd9104f15f7225f123c47ab7eae51828ec541abf8499f02136b81003e417ff1
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsle/fnad041
  locator: Methods on location and microcosms, brackish-sediment methane results and
    Figure 3A
  summary: The studied peat sediment and water came from a brackish ditch at Westzaan.
    Adding mixed enrichment to brackish ditch-sediment microcosms increased the observed
    headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated tracer-amended
    comparison. Both selected arms received labelled nitrate and carbon-13 methane.
    The separately unamended third arm is outside the contrast. The experiment prepared
    four bottles for each treatment and sacrificed one for DNA extraction, leaving
    three for the measured response. The bottles contained sediment and site water
    and were incubated under dark anoxic conditions. Allocation was not reported as
    random.
  accessed_at: '2026-12-15T10:13:04.749977Z'
  support: supports
  snapshot_sha256: 2451c28118a7475db8814ea42c1077c5858d18b8c46c99e72fe2180a536c772c
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Native projected record before its new event
  summary: Among 3218 generated concepts, this record gains only the causal_graphs
    field. The validated graph content before its event has SHA-256 5c2e34f8372454081f7462d5969f5cefa74de80f592a73139fc6c436ca154374.
  accessed_at: '2026-12-15T10:13:04.749977Z'
  support: supports
  snapshot_sha256: e15a6c334a73cee01258edb24770720eacdcfb1f43708867691f7f10dbec0c81
- evidence_id: E4
  kind: prior_review
  reference: reviews/structured/20261012T005543Z-drainage_ditch-followup/review.yaml
  locator: F1
  summary: Verified current resolved head for envo-00000140-context-parent.
  accessed_at: '2026-12-15T10:13:04.749977Z'
  support: supports
  snapshot_sha256: ab89d949a2ae96b90ff48e5945ae938bd939001bca464aa8306b3d224ea7b5cb
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261012T005543Z-drainage_ditch-followup/review.yaml
  locator: F2
  summary: Verified current open head for envo-00000140-ontology-synonym-scope.
  accessed_at: '2026-12-15T10:13:04.749977Z'
  support: supports
  snapshot_sha256: ab89d949a2ae96b90ff48e5945ae938bd939001bca464aa8306b3d224ea7b5cb
checks:
- check_id: C1
  name: Committed input and row identity
  required: true
  status: passed
  target_ids:
  - ENVO:00000140
  summary: 'Current record and tracked inputs match the captured c384 commit. Checked
    source identifiers: ENVO:00000140, habitatmech:GOLD.a4179e8fdc, gold.ecosystem:7922,
    gold.ecosystem:7923, Drainage ditch. Four source tables changed since the earlier
    reading. Comparison of all added and removed rows found zero matching target or
    source rows in curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/record_annotation_corrections.tsv, curation/term_requests.tsv.'
- check_id: C2
  name: Native graph and closed-schema projection
  required: true
  status: passed
  target_ids:
  - ENVO:00000140
  summary: The native generator reproduced the original target byte for byte. All
    three selected owners were the only changed records among 3218. This owner gained
    only its graph.
- check_id: C3
  name: Native finding lineage
  required: true
  status: passed
  target_ids:
  - ENVO:00000140
  summary: Checked 2795 local canonical review pairs with native aggregation of the
    pertinent families. envo-00000140-context-parent resolved (20261012T005543Z-drainage_ditch-followup
    F1); envo-00000140-ontology-synonym-scope open (20261012T005543Z-drainage_ditch-followup
    F2)
assessments:
- assessment_id: A1
  area: identity
  topic: Sample and habitat identity
  outcome: supported
  target_ids:
  - ENVO:00000140
  evidence_ids:
  - E1
  - E2
  summary: The studied peat sediment and water came from a brackish ditch at Westzaan.
    The native habitat is the channel with parent ENVO:00000037. GOLD nodes 7922 and
    7923 share its frozen source path. The record omits source count and unit and
    preserves the freshwater-material parent exclusion.
- assessment_id: A2
  area: graph
  topic: Assigned contrast and observed response
  outcome: supported
  target_ids:
  - ENVO:00000140
  evidence_ids:
  - E2
  - E3
  summary: Adding mixed enrichment to brackish ditch-sediment microcosms increased
    the observed headspace carbon-13 to carbon-12 CO2 ratio relative to the uninoculated
    tracer-amended comparison. Both selected arms received labelled nitrate and carbon-13
    methane. The separately unamended third arm is outside the contrast.
- assessment_id: A3
  area: quantity
  topic: Sampling and outcome units
  outcome: supported
  target_ids:
  - ENVO:00000140
  evidence_ids:
  - E2
  summary: The experiment prepared four bottles for each treatment and sacrificed
    one for DNA extraction, leaving three for the measured response. The bottles contained
    sediment and site water and were incubated under dark anoxic conditions. Allocation
    was not reported as random.
- assessment_id: A4
  area: provenance
  topic: Record inputs and finding continuity
  outcome: supported
  target_ids:
  - ENVO:00000140
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: 'Current record and tracked inputs match the captured c384 commit. Checked
    source identifiers: ENVO:00000140, habitatmech:GOLD.a4179e8fdc, gold.ecosystem:7922,
    gold.ecosystem:7923, Drainage ditch. Four source tables changed since the earlier
    reading. Comparison of all added and removed rows found zero matching target or
    source rows in curation/definition_source_label_exclusions.tsv, curation/gold_parent_exclusions.tsv,
    curation/record_annotation_corrections.tsv, curation/term_requests.tsv. envo-00000140-context-parent
    resolved (20261012T005543Z-drainage_ditch-followup F1); envo-00000140-ontology-synonym-scope
    open (20261012T005543Z-drainage_ditch-followup F2)'
- assessment_id: A5
  area: scope
  topic: Synonym provenance
  outcome: concern
  target_ids:
  - ENVO:00000140
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The native record still labels canal and rhyne as exact synonyms. Earlier
    synonym-scope evidence remains relevant to issue 1249.
findings:
- finding_id: F1
  issue_key: envo-00000140-ontology-synonym-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Related or broader/narrower ontology names are promoted to exact
  description: The current generated record still presents canal and rhyne as exact
    synonyms, while the historical inspected official OWL classified them as related.
    The source snapshot loses type information. This graph-only increment preserves
    the existing shared issue rather than silently disposing of it or changing shared
    extraction infrastructure.
  target_ids:
  - ENVO:00000140
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/references/review-checklist.md
  native_severity: major
  normalization_reason: Material hierarchy, scope, entity typing or comparison-contract
    defect.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261012T005543Z-drainage_ditch-followup
    finding_id: F2
- finding_id: F2
  issue_key: envo-00000140-isotope-assay-graph-not-applied
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The supported ditch microcosm example is not yet represented
  description: The committed record has no causal graph. Adding mixed enrichment to
    brackish ditch-sediment microcosms increased the observed headspace carbon-13
    to carbon-12 CO2 ratio relative to the uninoculated tracer-amended comparison.
    Both selected arms received labelled nitrate and carbon-13 methane. The separately
    unamended third arm is outside the contrast.
  target_ids:
  - ENVO:00000140
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_ditch.yaml
    role: Potential exact-owner mechanism overlay
actions:
- action_id: A1
  description: Resolve shared1249 with governed typed-synonym ingestion. Retain genuine
    exact names and PREGO related names; test multiscope and unknown cases rather
    than globally downgrading every synonym.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000140
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/extract.py
    role: Typed ontology synonym ingestion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Governed source snapshot
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Preserve declared scopes
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Change only maintained inputs with exact source/edge keys; preserve independent
    parents, identities, source counts/units and native lifecycle.
  - Inspect claim-level sources; append required curation history, add focused regressions,
    inspect a seed canary and regenerate affected products.
  - Pass schema, strict, product-label, corpus reproduction, causal/history, review-integrity
    and full QC; save a linked successor for each finding disposition.
- action_id: A2
  description: Apply the reviewed comparison to this habitat through its authoritative
    causal overlay.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000140
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/drainage_ditch.yaml
    role: Potential exact-owner mechanism overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Save this assessment with its committed source inputs.
  - Append one graph event and one native history, seed and inspect the full target
    canary, and validate the overlay and generated record.
  - Keep the reviewed treatment, experimental units and measured endpoint. Confirm
    the generated products and full suite on the integrated commit.
limitations:
- The headspace ratio measures a labelled carbon response. It does not give an absolute
  methane consumption rate, organism-specific activity or a field emission change.
- Adding the whole enrichment leaves biomass and associated contributions inseparable.
  The study does not establish exclusive nitrate-pathway mediation.
- The native record still labels canal and rhyne as exact synonyms. Earlier synonym-scope
  evidence remains relevant to issue 1249.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261012T005543Z-drainage_ditch-followup
  relationship: Prior target review with current finding lineage checked at c384.
links:
- https://doi.org/10.1093/femsle/fnad041
```
