# GOLD floodplain: a sampled-soil assay and a context-parent correction

- Review: 20261213T083503Z-gold-floodplain-soil-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T08:33:42.726180Z
- Finished UTC: 2026-12-13T08:35:03.859775Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph records a measured stream-water-addition response in a sampled soil component of a terrestrial floodplain. A guarded parent exclusion removes an unsupported biome superclass while retaining the flood-plain parent. Both findings remain open until native application and acceptance.

## Scope And Provenance

Complete current source-qualified floodplain record and exact native context; bounded graph addition and one path-parent correction. No source merge or new definition.

Selection: Graphless habitatmech:GOLD.2a339523f6 from the frozen expanded terrestrial inventory, distinct from the ENVO flood-plain and GOLD floodplain-soil owners.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2a339523f6 | data/habitats/terrestrial/floodplain__bd388f78.yaml | generated | Floodplain |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | habitatmech:GOLD.2a339523f6 | Actual exit zero; log SHA256 6ea7705224e1d3174dc8a928d4f2ead5c9439049ccc962228336bf9ba9d672e8. |
| Native focused validation: current-strict | passed | True | habitatmech:GOLD.2a339523f6 | Actual exit zero; log SHA256 b4f60fcf0c0c9bd7f0b72ff6bb1bb7ffa9f1c175d85e5eee0c67b2c69337a6e0. |
| Native focused validation: projection-strict | passed | True | habitatmech:GOLD.2a339523f6 | Actual exit zero; log SHA256 ed3424d55e6c61ceec51e7f0c49f1f567d150d761a4d8f261de5b02cf7f4f837. |
| Maintained application and acceptance | unavailable | True | habitatmech:GOLD.2a339523f6 | Private projection only. Actual event/history, native forced canary, maintained regeneration, product checks and full QC remain pending. The running QC covers an earlier committed batch. |

## Scientific And Domain Assessments

### Area and sampled soil component

identity: supported. Targets: habitatmech:GOLD.2a339523f6.

The native path identifies a terrestrial floodplain context. The experiment is scoped to soil sampled within one constructed floodplain area. It does not equate soil material with the area or establish historical GOLD membership.

### Path context versus strict superclass

grounding: concern. Targets: habitatmech:GOLD.2a339523f6.

The path-level Terrestrial category resolves to terrestrial biome. A floodplain area can occur within a biome without being a biome. The private exact-path exclusion removes that contribution and preserves the independent flood-plain parent; no new grounding target is introduced.

### Measured response and causal scope

graph: supported. Targets: habitatmech:GOLD.2a339523f6.

One contextual edge identifies the sampled-area assay and one causal edge records increased assayed denitrification. Water, nutrients and possible organisms change together. No nitrate-only, gene, taxon, natural flood or field-flux causal chain is inferred.

### Native counts, status and related owners

provenance: supported. Targets: habitatmech:GOLD.2a339523f6.

The zero source tallies remain omitted, the path is retained, and no source-label synonym, definition, count or taxon is invented. NARROW/SEEDED and the minted identifier are preserved. Positive evidence would be required before merging with the ENVO owner.

### Application and acceptance

completeness: concern. Targets: habitatmech:GOLD.2a339523f6.

The reviewed proposal is private. Neither its parent correction nor its graph is maintained; both findings remain open until native application, complete checks and an applied follow-up.

## Findings

### F1: Floodplain inherits a path context as a biome superclass

major / open / confirmed; issue key: gold-2a339523f6-terrestrial-biome-context-parent.

The maintained record treats ENVO:00000446 terrestrial biome as a strictly broader parent. The GOLD path supplies terrestrial context, not evidence that every instance of this floodplain-area concept is a biome. A private exact-path exclusion removes this contribution, but it remains unapplied.

### F2: Supported sampled-soil response is not yet maintained

minor / open / confirmed; issue key: gold-2a339523f6-roley2012-soil-assay-example-missing.

The exact current record lacks a graph. A bounded primary experiment supports a local sampled-soil assay example, now privately projected but not maintained or accepted.

## Recommended Actions And Acceptance Checks

### R1

After the fixed fifty-three-owner batch is accepted, persist the scientific proposal and apply the exact graph and one parent exclusion through native inputs.

- Keep the fixed batch unchanged. Refresh source hashes, current native finding heads and the absence of an overlay/exclusion for this owner.
- Append the one exact exclusion to the actual execution-base table without replacing other rows. Preserve the flood-plain parent, source mint and NARROW/SEEDED lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native session histories, covering graph and parent exclusion. Force and read the complete canary before bulk generation.
- Regenerate without pruning; inspect the complete record and product diff and pass required causal, record, evidence, ontology, corpus, product and full-QC gates.
- Commit reviewed products and save an applied scientific follow-up with both issue keys. Resolve findings only after actual acceptance; preserve source-identity uncertainty.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/floodplain__bd388f78.yaml; Complete current record | supports | One GOLD floodplain attestation, two parents, no definition, taxa, parameters, numeric assertion or graph. NARROW/SEEDED is retained, without a status promotion from this graph review. |
| E2 | .temp/soil-causal-20261210/gold-floodplain-roley-private-v2/current-native-rows.json; All nine rows: current source, containing branch, parent labels and subclass edges, paths and existing child exclusion | supports | The exact floodplain path has one vocabulary node and zero count fields. The Terrestrial path contributes a biome parent; this does not establish that a floodplain area is a biome. Its broader flood-plain parent remains. The separate soil child already excludes this area as a soil superclass. |
| E3 | https://doi.org/10.1029/2012JG001950; Original Methods 2.1-2.2, 2.4, 2.7; Results 3.2; Figure 4a | supports | The publication identifies restored lateral floodplains and an experiment on their soil. Stream-water addition increases the operational denitrification assay relative to Dry on both base-flow dates. It does not identify an isolated mediator. |
| E4 | .temp/soil-causal-20261210/gold-floodplain-roley-source-reading.json; Bounded primary reading and original figure interpretation | supports | Figure 4a shows distinct within-date letters and SE bars. Core allocation, sample-date and significance-threshold limitations are preserved. Original remains local; no fresh acquisition or shared status. |
| E5 | .temp/soil-causal-20261210/gold-floodplain-roley-projection-v2-proof.json; Complete private corpus comparison and exact exclusion | supports | Only this owner changes: graph, one parent and derived exclusion history. All 3217 unrelated complete concepts remain identical; no actual event, maintained table mutation or future-batch acceptance. |
| E6 | curation/causal_graphs/flood_plain.yaml; Already maintained ENVO flood-plain graph used as a source-reviewed representation template | supports | The newly assigned graph and node/edge IDs belong to this distinct GOLD owner. Reuse of the experiment is explicit and is not independent scientific replication or evidence of source synonymy. |

## Limits And Additional Notes

- Same-agent partial scientific assessment, not independent peer review or exhaustive floodplain mechanism coverage.
- Complete current record, candidate, projection, generated diff and all nine captured native rows were read. No new definition or exact-equivalence decision is made.
- Hidden/ignored-inclusive canonical review traversal found two mentions in other-target reviews and no prior exact target. Recursive maintained-overlay search and loading found no current owner overlay. These are bounded repository searches, not literature-absence claims.
- Original text pages 2-6 and 8-9 plus Figure 4a were inspected, not every original page, supplement or raw dataset.
- This one-stream assay reuses the same evidence as related owners. Multiple graph placements do not count as independent experiments.
- Five site composites and pooled cores do not establish the effect in every floodplain. No exact per-site core count, field flux, isolated mediator or numerical bar height is asserted.
- The source date and statistical-threshold inconsistencies remain explicit. New protein or taxon examples are not selected.
- Roley2012 remains local under the user instruction; no new upload, catalog/get retry or shared-source claim.
- The first private attempt failed because the new overlay omitted required curation_history. The preserved v2 includes an empty history list and passes three native checks. No invented event was inserted to satisfy validation.
- No canonical save, maintained mutation, actual graph event, native session history, commit or applied acceptance. The running QC cannot accept this separate proposal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T083503Z-gold-floodplain-soil-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'GOLD floodplain: a sampled-soil assay and a context-parent correction'
started_at: '2026-12-13T08:33:42.726180Z'
finished_at: '2026-12-13T08:35:03.859775Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate assessment of the whole record, nine native
    rows, original source sections and Figure 4a, candidate, projection and complete
    diff. No independent peer review.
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
  - path: curation/causal_graphs/flood_plain.yaml
    sha256: ac90534b622ebf96a8c19fbde6ee2f64990ca9cde178f6bc61ed701936038901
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
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/flood_plain.yaml
    sha256: d72a5286d6033f54bf3901e46fc572e44f799d05efe9d50150c15eefff98f48e
    role: context
  - path: data/habitats/terrestrial/floodplain__bd388f78.yaml
    sha256: eec93fe38a90d7fbe5d27e41df7054a74caa2b2be9f600e1c735051e68344f5c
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261210T202650Z-riparian-floodplain-soil-causal-audit/review.yaml
    sha256: 27d4d12bab602be8c6b8951d3f53529f9e68c59ee129407b5e0ae4465330be5f
    role: context
  - path: reviews/structured/20261210T203625Z-riparian-floodplain-soils-applied-curation/review.yaml
    sha256: c19c1678d9788e8e1405835c38a6e84b2d03724e05f7d45333590a265017f56e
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
- target_id: habitatmech:GOLD.2a339523f6
  path: data/habitats/terrestrial/floodplain__bd388f78.yaml
  label: Floodplain
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain__bd388f78.yaml
    role: Authoritative future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
summary: A private three-node, two-edge graph records a measured stream-water-addition
  response in a sampled soil component of a terrestrial floodplain. A guarded parent
  exclusion removes an unsupported biome superclass while retaining the flood-plain
  parent. Both findings remain open until native application and acceptance.
scope:
  description: Complete current source-qualified floodplain record and exact native
    context; bounded graph addition and one path-parent correction. No source merge
    or new definition.
  selection: Graphless habitatmech:GOLD.2a339523f6 from the frozen expanded terrestrial
    inventory, distinct from the ENVO flood-plain and GOLD floodplain-soil owners.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2a339523f6
  exclusions:
  - target: Historical sample identity, exact equivalence with the ENVO owner and
      whole floodplain-mechanism coverage
    reason: The selected soil experiment supplies a local example but cannot decide
      historical source membership or justify a merge.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/gold-floodplain-roley-private-v2/floodplain__bd388f78.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2a339523f6
  summary: Actual exit zero; log SHA256 6ea7705224e1d3174dc8a928d4f2ead5c9439049ccc962228336bf9ba9d672e8.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/floodplain__bd388f78.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2a339523f6
  summary: Actual exit zero; log SHA256 b4f60fcf0c0c9bd7f0b72ff6bb1bb7ffa9f1c175d85e5eee0c67b2c69337a6e0.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/gold-floodplain-roley-private-v2/projection-floodplain.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2a339523f6
  summary: Actual exit zero; log SHA256 ed3424d55e6c61ceec51e7f0c49f1f567d150d761a4d8f261de5b02cf7f4f837.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.2a339523f6
  summary: Private projection only. Actual event/history, native forced canary, maintained
    regeneration, product checks and full QC remain pending. The running QC covers
    an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/floodplain__bd388f78.yaml
  locator: Complete current record
  summary: One GOLD floodplain attestation, two parents, no definition, taxa, parameters,
    numeric assertion or graph. NARROW/SEEDED is retained, without a status promotion
    from this graph review.
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: eec93fe38a90d7fbe5d27e41df7054a74caa2b2be9f600e1c735051e68344f5c
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/gold-floodplain-roley-private-v2/current-native-rows.json
  locator: 'All nine rows: current source, containing branch, parent labels and subclass
    edges, paths and existing child exclusion'
  summary: The exact floodplain path has one vocabulary node and zero count fields.
    The Terrestrial path contributes a biome parent; this does not establish that
    a floodplain area is a biome. Its broader flood-plain parent remains. The separate
    soil child already excludes this area as a soil superclass.
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: dd593bafba2051e6104933d41f70cd38060281e475aeceea46b09e0142382863
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.1-2.2, 2.4, 2.7; Results 3.2; Figure 4a
  summary: The publication identifies restored lateral floodplains and an experiment
    on their soil. Stream-water addition increases the operational denitrification
    assay relative to Dry on both base-flow dates. It does not identify an isolated
    mediator.
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/gold-floodplain-roley-source-reading.json
  locator: Bounded primary reading and original figure interpretation
  summary: Figure 4a shows distinct within-date letters and SE bars. Core allocation,
    sample-date and significance-threshold limitations are preserved. Original remains
    local; no fresh acquisition or shared status.
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: cf96b4d57da5f683216c6f3181213c4e40db76fa538bf787645cd11219daa8da
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/gold-floodplain-roley-projection-v2-proof.json
  locator: Complete private corpus comparison and exact exclusion
  summary: 'Only this owner changes: graph, one parent and derived exclusion history.
    All 3217 unrelated complete concepts remain identical; no actual event, maintained
    table mutation or future-batch acceptance.'
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: 69ad855d43a17957e458ad45364cfe722cf6ed1e9cb12b6097598855e5e22b1f
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/flood_plain.yaml
  locator: Already maintained ENVO flood-plain graph used as a source-reviewed representation
    template
  summary: The newly assigned graph and node/edge IDs belong to this distinct GOLD
    owner. Reuse of the experiment is explicit and is not independent scientific replication
    or evidence of source synonymy.
  accessed_at: '2026-12-13T08:35:03.859775Z'
  support: supports
  snapshot_sha256: ac90534b622ebf96a8c19fbde6ee2f64990ca9cde178f6bc61ed701936038901
assessments:
- assessment_id: A1
  area: identity
  topic: Area and sampled soil component
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2a339523f6
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The native path identifies a terrestrial floodplain context. The experiment
    is scoped to soil sampled within one constructed floodplain area. It does not
    equate soil material with the area or establish historical GOLD membership.
- assessment_id: A2
  area: grounding
  topic: Path context versus strict superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2a339523f6
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The path-level Terrestrial category resolves to terrestrial biome. A floodplain
    area can occur within a biome without being a biome. The private exact-path exclusion
    removes that contribution and preserves the independent flood-plain parent; no
    new grounding target is introduced.
- assessment_id: A3
  area: graph
  topic: Measured response and causal scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2a339523f6
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: One contextual edge identifies the sampled-area assay and one causal edge
    records increased assayed denitrification. Water, nutrients and possible organisms
    change together. No nitrate-only, gene, taxon, natural flood or field-flux causal
    chain is inferred.
- assessment_id: A4
  area: provenance
  topic: Native counts, status and related owners
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2a339523f6
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The zero source tallies remain omitted, the path is retained, and no source-label
    synonym, definition, count or taxon is invented. NARROW/SEEDED and the minted
    identifier are preserved. Positive evidence would be required before merging with
    the ENVO owner.
- assessment_id: A5
  area: completeness
  topic: Application and acceptance
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2a339523f6
  evidence_ids:
  - E1
  - E5
  summary: The reviewed proposal is private. Neither its parent correction nor its
    graph is maintained; both findings remain open until native application, complete
    checks and an applied follow-up.
findings:
- finding_id: F1
  issue_key: gold-2a339523f6-terrestrial-biome-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Floodplain inherits a path context as a biome superclass
  description: The maintained record treats ENVO:00000446 terrestrial biome as a strictly
    broader parent. The GOLD path supplies terrestrial context, not evidence that
    every instance of this floodplain-area concept is a biome. A private exact-path
    exclusion removes this contribution, but it remains unapplied.
  target_ids:
  - habitatmech:GOLD.2a339523f6
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  rule_id: docs/CURATION.md; AGENTS.md strictly-broader parent rule
  normalization_reason: Unsupported is-a interpretation of a source occurrence-context
    edge; no ontology disjointness or source-identity merge is asserted.
- finding_id: F2
  issue_key: gold-2a339523f6-roley2012-soil-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported sampled-soil response is not yet maintained
  description: The exact current record lacks a graph. A bounded primary experiment
    supports a local sampled-soil assay example, now privately projected but not maintained
    or accepted.
  target_ids:
  - habitatmech:GOLD.2a339523f6
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain__bd388f78.yaml
    role: Authoritative future causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific completeness finding for a supported local example,
    not a claim of a universal floodplain mechanism.
actions:
- action_id: R1
  description: After the fixed fifty-three-owner batch is accepted, persist the scientific
    proposal and apply the exact graph and one parent exclusion through native inputs.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.2a339523f6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/floodplain__bd388f78.yaml
    role: Authoritative future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  generator: Native causal overlay and GOLD parent-exclusion loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Keep the fixed batch unchanged. Refresh source hashes, current native finding
    heads and the absence of an overlay/exclusion for this owner.
  - Append the one exact exclusion to the actual execution-base table without replacing
    other rows. Preserve the flood-plain parent, source mint and NARROW/SEEDED lifecycle.
  - Append one actual ADD_CAUSAL_GRAPH event and two native session histories, covering
    graph and parent exclusion. Force and read the complete canary before bulk generation.
  - Regenerate without pruning; inspect the complete record and product diff and pass
    required causal, record, evidence, ontology, corpus, product and full-QC gates.
  - Commit reviewed products and save an applied scientific follow-up with both issue
    keys. Resolve findings only after actual acceptance; preserve source-identity
    uncertainty.
limitations:
- Same-agent partial scientific assessment, not independent peer review or exhaustive
  floodplain mechanism coverage.
- Complete current record, candidate, projection, generated diff and all nine captured
  native rows were read. No new definition or exact-equivalence decision is made.
- Hidden/ignored-inclusive canonical review traversal found two mentions in other-target
  reviews and no prior exact target. Recursive maintained-overlay search and loading
  found no current owner overlay. These are bounded repository searches, not literature-absence
  claims.
- Original text pages 2-6 and 8-9 plus Figure 4a were inspected, not every original
  page, supplement or raw dataset.
- This one-stream assay reuses the same evidence as related owners. Multiple graph
  placements do not count as independent experiments.
- Five site composites and pooled cores do not establish the effect in every floodplain.
  No exact per-site core count, field flux, isolated mediator or numerical bar height
  is asserted.
- The source date and statistical-threshold inconsistencies remain explicit. New protein
  or taxon examples are not selected.
- Roley2012 remains local under the user instruction; no new upload, catalog/get retry
  or shared-source claim.
- The first private attempt failed because the new overlay omitted required curation_history.
  The preserved v2 includes an empty history list and passes three native checks.
  No invented event was inserted to satisfy validation.
- No canonical save, maintained mutation, actual graph event, native session history,
  commit or applied acceptance. The running QC cannot accept this separate proposal.
links:
- https://doi.org/10.1029/2012JG001950
- .temp/soil-causal-20261210/gold-floodplain-roley-projection-v2-proof.json
- .temp/soil-causal-20261210/gold-floodplain-roley-source-reading.json
```
