# Plateau: a bounded fertilizer response in its meadow-soil component

- Review: 20261213T085109Z-plateau-soil-enzyme-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T08:50:08.856082Z
- Finished UTC: 2026-12-13T08:51:09.813075Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private five-node, four-edge graph records three parallel soil-enzyme assay responses following the P20 field treatment at a documented plateau site. All existing identity and PREGO fields remain unchanged. The graph is not yet maintained or accepted.

## Scope And Provenance

Whole current plateau record and native source context; one source-bounded graph on a sampled soil component.

Selection: ENVO:00000182 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000182 | data/habitats/terrestrial/plateau.yaml | generated | plateau |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00000182 | Actual exit zero; log SHA256 11255019262d7152dcc9652cedcf0f79055ff4f7e84d2c6c1915be8f9df16e2b. |
| Native focused validation: current-strict | passed | True | ENVO:00000182 | Actual exit zero; log SHA256 1d0c02af5ccaf28f381a0a083235498d5969e8af1f1cfb62959ba5b5093855e0. |
| Native focused validation: projection-strict | passed | True | ENVO:00000182 | Actual exit zero; log SHA256 8ff88a2d542dfc33a5d89e0f7b61eacc49327a226265ffc02a718c20793ea2c5. |
| Maintained application and acceptance | unavailable | True | ENVO:00000182 | Private preparation only. Actual graph event and native history, forced canary, maintained regeneration, product checks and full QC remain pending. The live QC covers an earlier committed batch. |

## Scientific And Domain Assessments

### Landform and sampled component

identity: supported. Targets: ENVO:00000182.

The source explicitly locates the experimental meadow within the plateau. Its sampled soil remains a component, not a synonym or replacement identity. The native flattened-elevation parent remains strictly broader.

### Three parallel experimental responses

graph: supported. Targets: ENVO:00000182.

One context edge and three treatment-response edges preserve the P20 versus CK comparison and August 2013 sampling. Calcium-superphosphate is the manipulated regime, not isolated phosphorus chemistry. The three enzyme endpoints do not cause each other.

### Native source associations and shared experiment

provenance: supported. Targets: ENVO:00000182.

The seven strains are traced to the existing PREGO input and are not linked to treatment response. Their score, rank and candidate-pool values are not abundance, independent experiments or effect sizes. Reusing the meadow experiment supplies no additional replication.

### Graph application remains pending

completeness: concern. Targets: ENVO:00000182.

The supported proposal is private. Actual native application, required full acceptance and an applied scientific follow-up are needed before resolving the graph gap. This review does not claim whole-habitat scientific completeness.

## Findings

### F1: Supported plateau soil-component example is not maintained

minor / open / confirmed; issue key: envo-00000182-zi2022-soil-assay-example-missing.

The current plateau record lacks a graph. A primary field experiment supports a bounded soil-component example, now privately validated but not yet applied or accepted.

## Recommended Actions And Acceptance Checks

### R1

After the fixed 53-record batch acceptance, persist the scientific proposal and apply this exact source-bounded overlay.

- Refresh the exact current owner, source hashes and finding lineage; retain the historical proposal hashes and approved provenance tag.
- Save the native proposal before adding the overlay; append one actual ADD_CAUSAL_GRAPH event and one native session history.
- Force and read the whole canary before full native regeneration without pruning. Preserve identity, parent, synonyms, source units, taxa and EXACT/SEEDED lifecycle.
- Inspect the complete record and product differences and run required causal, strict, evidence, ontology, corpus, product and full-QC acceptance checks.
- Commit accepted changes and save an applied scientific follow-up before resolving F1. Keep inherited isolation-context uncertainty explicit.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/plateau.yaml; Complete maintained record | supports | An ENVO-defined landform with flattened-elevation parent, ENVO and PREGO synonyms, seven TAXON assertions and seven ranked PREGO strains. No graph or environmental-parameter measurements. EXACT/SEEDED is preserved. |
| E2 | .temp/soil-causal-20261210/plateau-zi2022-private/native-rows.json; All thirteen exact rows | supports | The definition, parent and synonyms trace to the native ontology slice; counts, ranks, labels and score 3 trace to the annotated_genomes_isolates PREGO channel. Its corroboration fields are empty, not negative observations. |
| E3 | https://doi.org/10.3389/fpls.2022.829381; All Materials and Methods, selected enzyme Results and Discussion, Figure 3 | supports | The original identifies the Hongyuan site within the Qinghai-Tibet Plateau, its randomized fertilizer treatment and soil assay measurements. The source supports a component-level example, not a change to landform identity. |
| E4 | .temp/soil-causal-20261210/plateau-zi2022-source-reading.json; Primary original figure and scope reading | supports | P20 has distinct letter groups from CK for higher invertase and acid-phosphatase and lower peroxidase. P30 phosphatase shares a letter with CK, so the broader Discussion claim is not extended to that treatment. No bar or box values were digitized. |
| E5 | .temp/soil-causal-20261210/plateau-zi2022-projection-proof.json; Full private corpus comparison | supports | Only this owner gains causal_graphs. All other target fields and 3217 unrelated complete concepts are unchanged. No actual history/event or maintained application is claimed. |
| E6 | curation/causal_graphs/meadow_ecosystem.yaml; Existing meadow-ecosystem representation | supports | The same primary experiment is already represented for the meadow ecosystem. New owner-specific identifiers and component scope prevent confusing graph placement with independent replication or habitat equivalence. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive plateau mechanism coverage.
- The complete current record, overlay, projection, generated diff and all thirteen native rows were read. Current taxon labels and source scores were traced to inputs, not independently revalidated against each original isolate publication.
- The broader plateau includes many distinct ecosystems. A result in the documented meadow soil does not establish that every plateau or every native PREGO strain responds similarly.
- All original Methods subsections, selected enzyme Results/Discussion and Figure 3 were inspected. Raw observations and every other source claim were not audited.
- Three sampled subplots per treatment supply field replication. Five pooled cores and three repeated assays do not supply additional independent plots.
- The inspected Methods do not provide full assay incubation conditions. Operational enzyme assays cannot assign plant, microbial or stabilized extracellular sources or an exact protein sequence.
- P30 phosphatase, fitted SEM mediation, phosphorus-only chemistry and field nutrient flux are not inferred from the selected contrast.
- Native ontology synonyms are preserved; similar words such as upland or highland are not used to transfer this graph to other owners.
- Hidden/ignored-inclusive overlay search/native loading and recursive canonical review.yaml traversal found no current plateau overlay or target mention. A first inspection command used a Python environment lacking yaml; the corrected uv command succeeded, and the failed command is not absence evidence.
- Original XML and Figure 3 bytes match local registered objects. Last recorded publication receipts were exit 2 / pending; no upload retry or successful-sharing claim.
- No canonical review save, maintained input mutation, actual history/event, commit or applied acceptance. The fixed 53-record batch remains frozen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T085109Z-plateau-soil-enzyme-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Plateau: a bounded fertilizer response in its meadow-soil component'
started_at: '2026-12-13T08:50:08.856082Z'
finished_at: '2026-12-13T08:51:09.813075Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    all thirteen native rows, original source sections and Figure 3, candidate, projection
    and complete generated diff. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 5536409ae824f2227103baaea1b50b56f1b974e0
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/meadow_ecosystem.yaml
    sha256: 7312ed1e97cf620d860f1876475d5c3fd3d51ee5c8fc354c04958b39e2656a20
    role: context
  - path: curation/decisions.tsv
    sha256: e038c64f8393d20834b79ef1240b2f275d70b78cd8beec3168e4945be49b1a35
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 5b71ba862e359bd4e7f41b4dd727e4aae676cf848ea10cd78ea7e278a8b3344b
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/plateau.yaml
    sha256: 69b43b66610ae75e09d94d5a6cd78338aa6fe6f63dd58c3ca2d89b38d09baa38
    role: target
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000182
  path: data/habitats/terrestrial/plateau.yaml
  label: plateau
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plateau.yaml
    role: Future authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: A private five-node, four-edge graph records three parallel soil-enzyme assay
  responses following the P20 field treatment at a documented plateau site. All existing
  identity and PREGO fields remain unchanged. The graph is not yet maintained or accepted.
scope:
  description: Whole current plateau record and native source context; one source-bounded
    graph on a sampled soil component.
  selection: ENVO:00000182 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000182
  exclusions:
  - target: Individual historical PREGO isolation provenance and universal plateau
      mechanisms
    reason: The selected experiment does not resolve the original seven strain-isolation
      contexts or establish the response in all plateaus. No new taxon or protein
      assertion is made.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/plateau-zi2022-private/plateau.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000182
  summary: Actual exit zero; log SHA256 11255019262d7152dcc9652cedcf0f79055ff4f7e84d2c6c1915be8f9df16e2b.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/plateau.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000182
  summary: Actual exit zero; log SHA256 1d0c02af5ccaf28f381a0a083235498d5969e8af1f1cfb62959ba5b5093855e0.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/plateau-zi2022-private/projection-plateau.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000182
  summary: Actual exit zero; log SHA256 8ff88a2d542dfc33a5d89e0f7b61eacc49327a226265ffc02a718c20793ea2c5.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000182
  summary: Private preparation only. Actual graph event and native history, forced
    canary, maintained regeneration, product checks and full QC remain pending. The
    live QC covers an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/plateau.yaml
  locator: Complete maintained record
  summary: An ENVO-defined landform with flattened-elevation parent, ENVO and PREGO
    synonyms, seven TAXON assertions and seven ranked PREGO strains. No graph or environmental-parameter
    measurements. EXACT/SEEDED is preserved.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: 69b43b66610ae75e09d94d5a6cd78338aa6fe6f63dd58c3ca2d89b38d09baa38
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/plateau-zi2022-private/native-rows.json
  locator: All thirteen exact rows
  summary: The definition, parent and synonyms trace to the native ontology slice;
    counts, ranks, labels and score 3 trace to the annotated_genomes_isolates PREGO
    channel. Its corroboration fields are empty, not negative observations.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: c8a30420988d3d6f71665073f966e80c44e16193486e50092b729880434df444
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2022.829381
  locator: All Materials and Methods, selected enzyme Results and Discussion, Figure
    3
  summary: The original identifies the Hongyuan site within the Qinghai-Tibet Plateau,
    its randomized fertilizer treatment and soil assay measurements. The source supports
    a component-level example, not a change to landform identity.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: 6bd271a6bb54b98c9f9a304e8b59c166e63caa3aa97eed97b65adbde2942795c
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/plateau-zi2022-source-reading.json
  locator: Primary original figure and scope reading
  summary: P20 has distinct letter groups from CK for higher invertase and acid-phosphatase
    and lower peroxidase. P30 phosphatase shares a letter with CK, so the broader
    Discussion claim is not extended to that treatment. No bar or box values were
    digitized.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: 53c97984af1c7dd4a24c20b6a0e1e1765c50eac379b4ae0a9022a13b0f453ebf
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/plateau-zi2022-projection-proof.json
  locator: Full private corpus comparison
  summary: Only this owner gains causal_graphs. All other target fields and 3217 unrelated
    complete concepts are unchanged. No actual history/event or maintained application
    is claimed.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: 9154f2cf54cf3a446cf41d2f5a5bec71da64082c133e291033c9d5c74d04b4a6
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/meadow_ecosystem.yaml
  locator: Existing meadow-ecosystem representation
  summary: The same primary experiment is already represented for the meadow ecosystem.
    New owner-specific identifiers and component scope prevent confusing graph placement
    with independent replication or habitat equivalence.
  accessed_at: '2026-12-13T08:51:09.813075Z'
  support: supports
  snapshot_sha256: 7312ed1e97cf620d860f1876475d5c3fd3d51ee5c8fc354c04958b39e2656a20
assessments:
- assessment_id: A1
  area: identity
  topic: Landform and sampled component
  outcome: supported
  target_ids:
  - ENVO:00000182
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The source explicitly locates the experimental meadow within the plateau.
    Its sampled soil remains a component, not a synonym or replacement identity. The
    native flattened-elevation parent remains strictly broader.
- assessment_id: A2
  area: graph
  topic: Three parallel experimental responses
  outcome: supported
  target_ids:
  - ENVO:00000182
  evidence_ids:
  - E3
  - E4
  - E5
  summary: One context edge and three treatment-response edges preserve the P20 versus
    CK comparison and August 2013 sampling. Calcium-superphosphate is the manipulated
    regime, not isolated phosphorus chemistry. The three enzyme endpoints do not cause
    each other.
- assessment_id: A3
  area: provenance
  topic: Native source associations and shared experiment
  outcome: supported
  target_ids:
  - ENVO:00000182
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The seven strains are traced to the existing PREGO input and are not linked
    to treatment response. Their score, rank and candidate-pool values are not abundance,
    independent experiments or effect sizes. Reusing the meadow experiment supplies
    no additional replication.
- assessment_id: A4
  area: completeness
  topic: Graph application remains pending
  outcome: concern
  target_ids:
  - ENVO:00000182
  evidence_ids:
  - E1
  - E5
  summary: The supported proposal is private. Actual native application, required
    full acceptance and an applied scientific follow-up are needed before resolving
    the graph gap. This review does not claim whole-habitat scientific completeness.
findings:
- finding_id: F1
  issue_key: envo-00000182-zi2022-soil-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported plateau soil-component example is not maintained
  description: The current plateau record lacks a graph. A primary field experiment
    supports a bounded soil-component example, now privately validated but not yet
    applied or accepted.
  target_ids:
  - ENVO:00000182
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plateau.yaml
    role: Future authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing experimental example, not proof of a
    universal plateau mechanism or an error in the inherited taxon associations.
actions:
- action_id: R1
  description: After the fixed 53-record batch acceptance, persist the scientific
    proposal and apply this exact source-bounded overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000182
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/plateau.yaml
    role: Future authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh the exact current owner, source hashes and finding lineage; retain the
    historical proposal hashes and approved provenance tag.
  - Save the native proposal before adding the overlay; append one actual ADD_CAUSAL_GRAPH
    event and one native session history.
  - Force and read the whole canary before full native regeneration without pruning.
    Preserve identity, parent, synonyms, source units, taxa and EXACT/SEEDED lifecycle.
  - Inspect the complete record and product differences and run required causal, strict,
    evidence, ontology, corpus, product and full-QC acceptance checks.
  - Commit accepted changes and save an applied scientific follow-up before resolving
    F1. Keep inherited isolation-context uncertainty explicit.
limitations:
- Same-agent partial review, not independent peer review or exhaustive plateau mechanism
  coverage.
- The complete current record, overlay, projection, generated diff and all thirteen
  native rows were read. Current taxon labels and source scores were traced to inputs,
  not independently revalidated against each original isolate publication.
- The broader plateau includes many distinct ecosystems. A result in the documented
  meadow soil does not establish that every plateau or every native PREGO strain responds
  similarly.
- All original Methods subsections, selected enzyme Results/Discussion and Figure
  3 were inspected. Raw observations and every other source claim were not audited.
- Three sampled subplots per treatment supply field replication. Five pooled cores
  and three repeated assays do not supply additional independent plots.
- The inspected Methods do not provide full assay incubation conditions. Operational
  enzyme assays cannot assign plant, microbial or stabilized extracellular sources
  or an exact protein sequence.
- P30 phosphatase, fitted SEM mediation, phosphorus-only chemistry and field nutrient
  flux are not inferred from the selected contrast.
- Native ontology synonyms are preserved; similar words such as upland or highland
  are not used to transfer this graph to other owners.
- Hidden/ignored-inclusive overlay search/native loading and recursive canonical review.yaml
  traversal found no current plateau overlay or target mention. A first inspection
  command used a Python environment lacking yaml; the corrected uv command succeeded,
  and the failed command is not absence evidence.
- Original XML and Figure 3 bytes match local registered objects. Last recorded publication
  receipts were exit 2 / pending; no upload retry or successful-sharing claim.
- No canonical review save, maintained input mutation, actual history/event, commit
  or applied acceptance. The fixed 53-record batch remains frozen.
links:
- https://doi.org/10.3389/fpls.2022.829381
- https://pubmed.ncbi.nlm.nih.gov/35310625/
- .temp/soil-causal-20261210/plateau-zi2022-projection-proof.json
- .temp/soil-causal-20261210/plateau-zi2022-source-reading.json
```
