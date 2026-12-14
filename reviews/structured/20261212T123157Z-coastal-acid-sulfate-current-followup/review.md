# Coastal acid sulfate soil: leaching evidence, restored material parent and broader alias

- Review: 20261212T123157Z-coastal-acid-sulfate-current-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T12:29:51.647637Z
- Finished UTC: 2026-12-12T12:31:57.111077Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The three current leaching edges remain supported within their reactor scope, and the restored coastal-soil parent is valid after the material-source unmerge. One new major finding concerns the unqualified exact synonym Acid sulfate soil. A private native two-table proposal removes the alias and prevents automatic reintroduction while leaving every other owner unchanged. It has not been applied.

## Scope And Provenance

Whole coastal acid sulfate soil record, all four nodes and three edges, both current material parents, native definition and synonym provenance, and exact comparison with the earlier assessment.

Selection: Changed graph-bearing soil owner requiring current follow-up after quote removal and parent-route retirement.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.6d518b2c16 | data/habitats/terrestrial/acid_sulfate_soil.yaml | generated | coastal acid sulfate soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.6d518b2c16 | Observed actual terminal session 28607 exit 0; log SHA256 02af2e8c2adc084773287822389fe8c83e5b763cd687d0ef97956632976f069f. |
| Current overlay | passed | True | habitatmech:GOLD.6d518b2c16 | Observed actual terminal session 40332 exit 0; log SHA256 6d92d21e928a6bf87b0c2514920eec6c41ca53aebe443d5448a349b1a21a08d6. |
| Native current and historical comparison | passed | True | habitatmech:GOLD.6d518b2c16 | Observed actual terminal session 64695 exit 0; log SHA256 03c24df6653c6ce3a34613ad5b65d2eceb5ff44dd583b9e130bf71036d8dd5c0. |
| Private synonym-correction native proof | passed | True | habitatmech:GOLD.6d518b2c16 | Observed actual terminal session 7546 exit 0; log SHA256 49d706c39a9d3c5af94f7db3c12bd2cb2215ba8452fd7897cd66d220c6eed455. |
| Complete current quality gate | unavailable | True | habitatmech:GOLD.6d518b2c16 | Actual session 32292 remains live at frozen HEAD 98f7b6. No terminal success or completed enrichment is claimed. |

## Scientific And Domain Assessments

### Coastal material identity and current parent route

identity: supported. Targets: habitatmech:GOLD.6d518b2c16.

The material definition fits the coastal source path and the studied Finnish soil. Restoring the coastal-soil parent is valid after its source unmerge from the landform. The independent soil parent and native ITEM status remain intact.

### Exact synonym broader than the coastal owner

identity: concern. Targets: habitatmech:GOLD.6d518b2c16.

Acid sulfate soil includes inland materials, as acknowledged in Wu Introduction and independently studied by Creeper. It is broader than the coastal definition and should not be an exact synonym. The source label remains valid verbatim provenance inside the coastal GOLD path.

### Three measured reactor responses

graph: supported. Targets: habitatmech:GOLD.6d518b2c16.

Enrichment-culture addition increases total leached iron at day eight and accelerates the pH decline; thymol treatment suppresses the observed acidification while initial abiotic oxidation remains possible. The factor is the added enrichment culture, not a purified organism or enzyme. The reported ANOVA value 0.02 is not independently established as two separate pairwise tests. Unequal small replication and the complete culture intervention bound inference.

### Corrected citations, retained graph evidence and source counts

provenance: supported. Targets: habitatmech:GOLD.6d518b2c16.

The current definition/decision references identify Wu et al., with borehole explicitly rejected as a habitat mapping. Quotation removal does not remove the cited Results support. The upstream zero organism count is omitted rather than invented as an occurrence count; nine later BioSamples and triad summaries remain separate units.

### Private correction and pending full gate

completeness: unknown. Targets: habitatmech:GOLD.6d518b2c16.

The synonym correction is concretely proved but unapplied, outside the exact eighteen-owner batch. The running full gate, native review persistence and actual curation history remain pending. No whole-class mechanism or protein-coverage claim is made.

## Findings

### F1: Generic acid sulfate soil is an exact synonym of its coastal subset

major / open / confirmed; issue key: coastal-acid-sulfate-soil-broader-exact-synonym.

The maintained definition explicitly restricts this owner to coastal lowlands or estuarine plains, while its exact synonym also denotes inland acid sulfate soils. Remove the authored exact alias and exclude automatic displaced-source-label retention. Preserve the original GOLD label and full path in source attestations, the source mint, valid material parents and all three graph edges. A private native proposal is validated but has not been applied.

## Recommended Actions And Acceptance Checks

### R1

Apply the two-table synonym correction after the frozen full-QC run and previously ordered batch; append actual curation history and regenerate through native writers.

- Remove Acid sulfate soil as an exact synonym without losing the original source label or coastal path.
- Keep identity, definition, status, soil/coastal-soil parents, graph IDs, all three edges and evidence unchanged.
- Require exactly this owner to change in the native corpus; inspect the canary and actual history.
- Save and read the follow-up; complete required corpus, site, evidence and full quality checks before reporting applied completion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/acid_sulfate_soil.yaml; Whole current record, all three edges, synonyms and native history | supports | The source-defined coastal soil remains UNGROUNDED/REVIEWED, with soil and coastal-soil parents. Its unqualified source label is also projected as an exact curated synonym. There are no projected taxon or environmental-parameter assignments. |
| E2 | https://doi.org/10.1111/1574-6941.12084; Retained original PMC HTML: Introduction, site and enrichment/leaching Methods, selected Results, Table 1 notes and Figure 2 caption; text reread, no new figure-image inspection | supports | Wu et al. studied the Risofladan coastal soil in aerated 1.5-L reactors at 22 plus or minus 1 C with 10 percent soil. The selected comparisons use partially oxidized soil and initial pH 4.2. Equal volumes of three enrichment cultures were added; the inoculated treatment has two replicates while controls have at least three. Thymol is 0.08 percent. Total leached iron includes soluble and secondary precipitated iron, excluding unoxidized pyrite in the acid extraction. |
| E3 | https://bsssjournals.onlinelibrary.wiley.com/doi/abs/10.1111/sum.12019; Freshly opened publisher abstract and verified article identity | supports | Creeper, Fitzpatrick and Shand report inland acid sulfate soils in Murray-Darling floodplain wetlands. This establishes noncoastal instances of the generic material. It is used only to distinguish synonym scope, not to add a reactor or ecological mechanism. |
| E4 | .temp/soil-causal-20261210/acid-sulfate-current-native-rows-98f7b6.json; Definition line 317; ITEM decision 673; parent exclusion 744 and hash-retirement line 2; exact source and triad rows | supports | The exact synonym comes from term_requests.tsv. No source-label exclusion exists for this owner in the fully read authoritative table. The old sea-coast parent exclusion is retired by hash 7bbc7ccf1825becd0716fc4b9606e9bcf223087e5e1d8ab8166b1c691f51fa37 after the source now resolves to coastal soil. |
| E5 | data/habitats/terrestrial/coastal_soil.yaml; Identity, native definition, parents and source attestations only | supports | Coastal soil denotes soil in the terrestrial zone bordering a sea or ocean, with soil as its parent. It is therefore broader material context for this coastal acid-sulfate soil; it is distinct from the sea-coast landform. |
| E6 | .temp/soil-causal-20261210/acid-sulfate-current-bridge-98f7b6.json; Native current projection and exact historical/current comparison | supports | Both native construction and validated emission reproduce the maintained record. Only two quotation fields were removed from the earlier graph; its nodes, edge directions, references and notes are unchanged. The parent/history changes are separately captured. |
| E7 | reviews/structured/20261210T111202Z-acid_sulfate_soil-causal-pending-checks/review.yaml; Complete human assessment and structured identity, evidence, source and findings | supports | The earlier review did not certify every synonym. It has no findings to resolve and records the historical unsuccessful quality gate. Its former provenance-tag authorization limitation has been superseded by the user; no old gate is relabeled as a current pass. |
| E8 | .temp/soil-causal-20261210/acid-sulfate-synonym-proposal-proof-98f7b6.json; Private two-table native proposal, all candidate history changes and generated record | supports | Removing the authored exact alias and adding its source-label exclusion changes only this owner among 3218 native documents. All graph content, source attestations, identity, parent IDs and other fields remain unchanged. Actual application and append-only session history remain pending. |

## Limits And Additional Notes

- Partial same-agent follow-up; the major synonym finding is open. The private proposal is not a maintained correction or completed enrichment.
- Selected original Wu HTML sections and the Figure 2 caption were reread; no fresh visual Figure 2, full supplement or organism-specific enzyme assessment occurred. The enrichment culture combines inoculum and growth-medium carryover; no pure-cell causal contrast is asserted.
- The native graph cites the reported ANOVA 0.02 and qualitative pH responses. The study does not identify a causal protein, establish field fluxes, or eliminate every abiotic oxidation step.
- The Creeper source was inspected at publisher abstract level for inland habitat occurrence only. No full article acquisition or mechanism transfer is claimed.
- The earlier Wu import was recorded as durable/pending in its saved review. No new library status verification, upload, sync or provider retry occurred. All user-designated local-only sources stay local.
- No maintained edit, saved review, commit, push, tag, issue mutation or merge occurred. The exact eighteen-owner application sequence is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123157Z-coastal-acid-sulfate-current-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coastal acid sulfate soil: leaching evidence, restored material parent and
  broader alias'
started_at: '2026-12-12T12:29:51.647637Z'
finished_at: '2026-12-12T12:31:57.111077Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent current follow-up with whole current record, exact
    native inputs, selected original study sections and independent inland-soil context;
    no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The three current leaching edges remain supported within their reactor scope,
  and the restored coastal-soil parent is valid after the material-source unmerge.
  One new major finding concerns the unqualified exact synonym Acid sulfate soil.
  A private native two-table proposal removes the alias and prevents automatic reintroduction
  while leaving every other owner unchanged. It has not been applied.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/acid_sulfate_soil.yaml
    sha256: 3e75f3580d3c643e37e1519abc3fc139eaab0ae62a5734246e3ed6b66a5ca338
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
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/acid_sulfate_soil.yaml
    sha256: b127a454890f3e2094981f49ea06ccb2fb24b03ea9f83beb2d8da1d8a3bfda20
    role: target
  - path: data/habitats/terrestrial/coastal_soil.yaml
    sha256: 1754a436ca0969de7a6c0fde072c5f5206cfa4f22d0138d0b41111499e2afb67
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
  - path: reports/yaml_record_review/20260923T023423Z-acid_sulfate_soil.md
    sha256: 466f7478901fbd1e0c01e9238e98b7d69c3f3bddb3f827d9e504eb2d13a7b639
    role: context
  - path: reviews/structured/20261210T111202Z-acid_sulfate_soil-causal-pending-checks/review.yaml
    sha256: 918f46a60cceb0fde6bd48aef9205b15754b4a23c99d562971c1300526d674c2
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.6d518b2c16
  path: data/habitats/terrestrial/acid_sulfate_soil.yaml
  label: coastal acid sulfate soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/acid_sulfate_soil.yaml
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/input_retirements.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, graph, source or routing input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native source harmonization or exact identifier-path routing
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native source harmonization or exact identifier-path routing
scope:
  description: Whole coastal acid sulfate soil record, all four nodes and three edges,
    both current material parents, native definition and synonym provenance, and exact
    comparison with the earlier assessment.
  selection: Changed graph-bearing soil owner requiring current follow-up after quote
    removal and parent-route retirement.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.6d518b2c16
  exclusions:
  - target: Full scientific reassessment of the separate coastal-soil owner
    reason: Its identity, definition and parent list are read as hierarchy context;
      its graph is not transferred or assessed here.
  - target: Every acid-sulfate-soil mechanism and taxon/protein coverage
    reason: The selected study supports community-level reactor responses. No isolated
      species or protein mechanism is established.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/acid_sulfate_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Observed actual terminal session 28607 exit 0; log SHA256 02af2e8c2adc084773287822389fe8c83e5b763cd687d0ef97956632976f069f.
- check_id: C2
  name: Current overlay
  command: just validate-causal curation/causal_graphs/acid_sulfate_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Observed actual terminal session 40332 exit 0; log SHA256 6d92d21e928a6bf87b0c2514920eec6c41ca53aebe443d5448a349b1a21a08d6.
- check_id: C3
  name: Native current and historical comparison
  command: uv run python .temp/soil-causal-20261210/bridge_acid_sulfate_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Observed actual terminal session 64695 exit 0; log SHA256 03c24df6653c6ce3a34613ad5b65d2eceb5ff44dd583b9e130bf71036d8dd5c0.
- check_id: C4
  name: Private synonym-correction native proof
  command: uv run python .temp/soil-causal-20261210/prepare_acid_sulfate_synonym_proposal_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Observed actual terminal session 7546 exit 0; log SHA256 49d706c39a9d3c5af94f7db3c12bd2cb2215ba8452fd7897cd66d220c6eed455.
- check_id: C5
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  summary: Actual session 32292 remains live at frozen HEAD 98f7b6. No terminal success
    or completed enrichment is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/acid_sulfate_soil.yaml
  locator: Whole current record, all three edges, synonyms and native history
  summary: The source-defined coastal soil remains UNGROUNDED/REVIEWED, with soil
    and coastal-soil parents. Its unqualified source label is also projected as an
    exact curated synonym. There are no projected taxon or environmental-parameter
    assignments.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: b127a454890f3e2094981f49ea06ccb2fb24b03ea9f83beb2d8da1d8a3bfda20
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1574-6941.12084
  locator: 'Retained original PMC HTML: Introduction, site and enrichment/leaching
    Methods, selected Results, Table 1 notes and Figure 2 caption; text reread, no
    new figure-image inspection'
  summary: Wu et al. studied the Risofladan coastal soil in aerated 1.5-L reactors
    at 22 plus or minus 1 C with 10 percent soil. The selected comparisons use partially
    oxidized soil and initial pH 4.2. Equal volumes of three enrichment cultures were
    added; the inoculated treatment has two replicates while controls have at least
    three. Thymol is 0.08 percent. Total leached iron includes soluble and secondary
    precipitated iron, excluding unoxidized pyrite in the acid extraction.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 92ce8050bdfa23cf9d76d037378446c74e998e56c91fe20bc33afd0329cb692e
- evidence_id: E3
  kind: primary_source
  reference: https://bsssjournals.onlinelibrary.wiley.com/doi/abs/10.1111/sum.12019
  locator: Freshly opened publisher abstract and verified article identity
  summary: Creeper, Fitzpatrick and Shand report inland acid sulfate soils in Murray-Darling
    floodplain wetlands. This establishes noncoastal instances of the generic material.
    It is used only to distinguish synonym scope, not to add a reactor or ecological
    mechanism.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/acid-sulfate-current-native-rows-98f7b6.json
  locator: Definition line 317; ITEM decision 673; parent exclusion 744 and hash-retirement
    line 2; exact source and triad rows
  summary: The exact synonym comes from term_requests.tsv. No source-label exclusion
    exists for this owner in the fully read authoritative table. The old sea-coast
    parent exclusion is retired by hash 7bbc7ccf1825becd0716fc4b9606e9bcf223087e5e1d8ab8166b1c691f51fa37
    after the source now resolves to coastal soil.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 61df0a0a2a0716eee9f571e312a4c325c4fc0dd4965fd492207d6b97146c6fcc
- evidence_id: E5
  kind: record_content
  reference: data/habitats/terrestrial/coastal_soil.yaml
  locator: Identity, native definition, parents and source attestations only
  summary: Coastal soil denotes soil in the terrestrial zone bordering a sea or ocean,
    with soil as its parent. It is therefore broader material context for this coastal
    acid-sulfate soil; it is distinct from the sea-coast landform.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 1754a436ca0969de7a6c0fde072c5f5206cfa4f22d0138d0b41111499e2afb67
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/acid-sulfate-current-bridge-98f7b6.json
  locator: Native current projection and exact historical/current comparison
  summary: Both native construction and validated emission reproduce the maintained
    record. Only two quotation fields were removed from the earlier graph; its nodes,
    edge directions, references and notes are unchanged. The parent/history changes
    are separately captured.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 03c24df6653c6ce3a34613ad5b65d2eceb5ff44dd583b9e130bf71036d8dd5c0
- evidence_id: E7
  kind: prior_review
  reference: reviews/structured/20261210T111202Z-acid_sulfate_soil-causal-pending-checks/review.yaml
  locator: Complete human assessment and structured identity, evidence, source and
    findings
  summary: The earlier review did not certify every synonym. It has no findings to
    resolve and records the historical unsuccessful quality gate. Its former provenance-tag
    authorization limitation has been superseded by the user; no old gate is relabeled
    as a current pass.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 918f46a60cceb0fde6bd48aef9205b15754b4a23c99d562971c1300526d674c2
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/acid-sulfate-synonym-proposal-proof-98f7b6.json
  locator: Private two-table native proposal, all candidate history changes and generated
    record
  summary: Removing the authored exact alias and adding its source-label exclusion
    changes only this owner among 3218 native documents. All graph content, source
    attestations, identity, parent IDs and other fields remain unchanged. Actual application
    and append-only session history remain pending.
  accessed_at: '2026-12-12T12:31:57.111077Z'
  support: supports
  snapshot_sha256: 26111db0664b428350e79e34ab0fefba97d1ab27ef8d8d3e57e4d7ef2e1b4223
assessments:
- assessment_id: A1
  area: identity
  topic: Coastal material identity and current parent route
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: The material definition fits the coastal source path and the studied Finnish
    soil. Restoring the coastal-soil parent is valid after its source unmerge from
    the landform. The independent soil parent and native ITEM status remain intact.
- assessment_id: A2
  area: identity
  topic: Exact synonym broader than the coastal owner
  outcome: concern
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Acid sulfate soil includes inland materials, as acknowledged in Wu Introduction
    and independently studied by Creeper. It is broader than the coastal definition
    and should not be an exact synonym. The source label remains valid verbatim provenance
    inside the coastal GOLD path.
- assessment_id: A3
  area: graph
  topic: Three measured reactor responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Enrichment-culture addition increases total leached iron at day eight and
    accelerates the pH decline; thymol treatment suppresses the observed acidification
    while initial abiotic oxidation remains possible. The factor is the added enrichment
    culture, not a purified organism or enzyme. The reported ANOVA value 0.02 is not
    independently established as two separate pairwise tests. Unequal small replication
    and the complete culture intervention bound inference.
- assessment_id: A4
  area: provenance
  topic: Corrected citations, retained graph evidence and source counts
  outcome: supported
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E1
  - E2
  - E4
  - E6
  summary: The current definition/decision references identify Wu et al., with borehole
    explicitly rejected as a habitat mapping. Quotation removal does not remove the
    cited Results support. The upstream zero organism count is omitted rather than
    invented as an occurrence count; nine later BioSamples and triad summaries remain
    separate units.
- assessment_id: A5
  area: completeness
  topic: Private correction and pending full gate
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  evidence_ids:
  - E6
  - E7
  - E8
  summary: The synonym correction is concretely proved but unapplied, outside the
    exact eighteen-owner batch. The running full gate, native review persistence and
    actual curation history remain pending. No whole-class mechanism or protein-coverage
    claim is made.
findings:
- finding_id: F1
  issue_key: coastal-acid-sulfate-soil-broader-exact-synonym
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Generic acid sulfate soil is an exact synonym of its coastal subset
  description: The maintained definition explicitly restricts this owner to coastal
    lowlands or estuarine plains, while its exact synonym also denotes inland acid
    sulfate soils. Remove the authored exact alias and exclude automatic displaced-source-label
    retention. Preserve the original GOLD label and full path in source attestations,
    the source mint, valid material parents and all three graph edges. A private native
    proposal is validated but has not been applied.
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Remove the generic authored exact synonym for this exact mint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Suppress automatic reintroduction of the displaced broader source label
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native regeneration and preservation of source provenance
actions:
- action_id: R1
  description: Apply the two-table synonym correction after the frozen full-QC run
    and previously ordered batch; append actual curation history and regenerate through
    native writers.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.6d518b2c16
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Remove the generic authored exact synonym for this exact mint
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Suppress automatic reintroduction of the displaced broader source label
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native regeneration and preservation of source provenance
  generator: src/habitatmech/seed.py via write_validated_habitat
  acceptance_checks:
  - Remove Acid sulfate soil as an exact synonym without losing the original source
    label or coastal path.
  - Keep identity, definition, status, soil/coastal-soil parents, graph IDs, all three
    edges and evidence unchanged.
  - Require exactly this owner to change in the native corpus; inspect the canary
    and actual history.
  - Save and read the follow-up; complete required corpus, site, evidence and full
    quality checks before reporting applied completion.
limitations:
- Partial same-agent follow-up; the major synonym finding is open. The private proposal
  is not a maintained correction or completed enrichment.
- Selected original Wu HTML sections and the Figure 2 caption were reread; no fresh
  visual Figure 2, full supplement or organism-specific enzyme assessment occurred.
  The enrichment culture combines inoculum and growth-medium carryover; no pure-cell
  causal contrast is asserted.
- The native graph cites the reported ANOVA 0.02 and qualitative pH responses. The
  study does not identify a causal protein, establish field fluxes, or eliminate every
  abiotic oxidation step.
- The Creeper source was inspected at publisher abstract level for inland habitat
  occurrence only. No full article acquisition or mechanism transfer is claimed.
- The earlier Wu import was recorded as durable/pending in its saved review. No new
  library status verification, upload, sync or provider retry occurred. All user-designated
  local-only sources stay local.
- No maintained edit, saved review, commit, push, tag, issue mutation or merge occurred.
  The exact eighteen-owner application sequence is unchanged.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T111202Z-acid_sulfate_soil-causal-pending-checks
  relationship: Current follow-up of the earlier scoped graph and hierarchy assessment;
    its no-finding verdict explicitly excluded synonym certification.
```
