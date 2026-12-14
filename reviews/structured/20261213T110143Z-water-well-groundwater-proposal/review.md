# Water well: bounded groundwater methane response and context-parent repair

- Review: 20261213T110143Z-water-well-groundwater-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T10:59:18.965749Z
- Finished UTC: 2026-12-13T11:01:43.542649Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph adds one well-water culture example. One exact GOLD source-path exclusion removes deep subsurface as an asserted broader parent while retaining the ontology-supported well parent. The experiment is shared with the deep-aquifer proposal; maintained application and full acceptance remain pending.

## Scope And Provenance

Whole water-well record and native source context, one controlled sampled-water experiment, and exact hierarchy contribution.

Selection: ENVO:01000002 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000002 | data/habitats/terrestrial/water_well.yaml | generated | water well |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:01000002 | Actual exit zero; log SHA256 8d225b8e9ffc368a2c97b80e4f9d4991e741cea8f0eb4fe5f295a05638b4cb3b. |
| Focused native validation: overlay | passed | True | ENVO:01000002 | Actual exit zero; log SHA256 d48fb34ebccab12865b8887b5ec494edf3ff4c16f5969bebfa2ed1f870fac2ef. |
| Focused native validation: projection-strict | passed | True | ENVO:01000002 | Actual exit zero; log SHA256 866161d8c6c17479cd96767da4b1c1f387be0e6d72e303742d3d2e6445ffe7ab. |
| Maintained application and full acceptance | unavailable | True | ENVO:01000002 | Private proposal only. Actual graph event, two native histories, forced canary, maintained regeneration, products and full acceptance are pending. Live QC covers an earlier committed batch. |

## Scientific And Domain Assessments

### Well feature, sampled water and source context

identity: supported. Targets: ENVO:01000002.

The exact identity is a water-access feature. The sampled groundwater is its material component and the aquifer is a distinct environmental entity. The later biofilm medium and aquatic-biome broad slot do not replace the well identity.

### Deep subsurface contributes context rather than is-a

scope: concern. Targets: ENVO:01000002.

Exclude only source habitatmech:GOLD.867c673e5f with the exact path and expected parent. Deep subsurface is not a strictly broader class for water wells. Retain the independent ENVO well parent and all source attestations.

### Controlled combined-gas culture response

graph: supported. Targets: ENVO:01000002.

The well10 comparison supports the direction of methane response. The source disagrees on exact duration and some units, so no numerical rate, fold change or precise duration is adopted. No separate gas effect, coal-carbon conversion, taxon mediator or field flux is inferred.

### Counts, MIxS roles and lifecycle

provenance: supported. Targets: ENVO:01000002.

Preserve seven ORGANISM assertions and both source node IDs. Later BioSample and triad observations retain their separate units and roles; none identifies the experimental groundwater. Mapping remains SEEDED and grounding EXACT.

### Privately verified proposal awaits maintained acceptance

completeness: concern. Targets: ENVO:01000002.

The graph and source-parent repair remain unapplied. Focused projection checks are not a whole-corpus scientific review or completed full QC.

## Findings

### F1: Supported well-water culture response is not maintained

minor / open / confirmed; issue key: envo-01000002-grundger2015-water-culture-graph-missing.

The current water-well record lacks a graph. The privately validated combined-gas culture example awaits maintained application and full acceptance.

### F2: GOLD deep-subsurface context is emitted as a broader parent

major / open / confirmed; issue key: envo-01000002-gold-deep-context-parent.

The GOLD source path contributes habitatmech:GOLD.151ba43519 as an is-a parent, although the water-well identity is a constructed access feature without a universal deep-crust requirement.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, preserve the review and apply the bounded graph and exact GOLD context-parent exclusion.

- Refresh current source hashes and all finding heads; persist the native scientific proposal before mutation.
- Append one actual graph event, one exact exclusion row and two native histories; preserve the independent well parent and all source counts.
- Force and read the whole target canary, regenerate without pruning, inspect complete record/site differences, and run causal, strict, evidence, ontology, corpus, product and full QC.
- Commit accepted work and save an applied follow-up before resolving either finding. Record shared-experiment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/water_well.yaml; Complete maintained YAML | supports | EXACT/SEEDED water well currently has well and deep-terrestrial-subsurface parents. One GOLD path contributes seven ORGANISM assertions through two node IDs. No graph, displayed taxa, measured parameters or synonyms occur. |
| E2 | .temp/soil-causal-20261210/water-well-native-rows.json; All nine selected native rows | supports | The GOLD source path, ontology terms/subclass rows, PATHS and later BioSample/MIxS rows distinguish the well feature, aquatic broad context and biofilm medium. Later two-BioSample/one-study triad counts are not added to the frozen seven organism assertions. |
| E3 | https://doi.org/10.3389/fmicb.2015.00200; Original groundwater Sampling/Cultivation, in vitro rate Results and Figure2A, well10 | supports | A continuously running groundwater-management well near a German lignite mine supplied water for cultures. Combined hydrogen/carbon dioxide gave higher methane production than no additional substrate in the selected well10 comparison. Three culture bottles per condition are laboratory replicates; this is the same experiment as the deep-aquifer proposal. |
| E4 | https://purl.obolibrary.org/obo/envo.obo; Verified 2026-10-23 ENVO:01000002 and ENVO:00000026 stanzas | supports | A water well is a well providing access to aquifer groundwater. A well is a drilled or dug access feature. The source establishes well as the broader class and partially overlaps aquifer as a different relation; it does not make deep subsurface a universal broader class. |
| E5 | data/habitats/terrestrial/deep_subsurface.yaml; Identifier, label, definition and parent fields only | supports | The contributed GOLD parent denotes an environmental system deep in continental crust below soil and shallow regolith. This describes source context rather than an is-a category containing every water well. Its separate mechanism graph was not reassessed here. |
| E6 | .temp/soil-causal-20261210/water-well-grundger2015-projection-proof.json; Exact guarded source exclusion and complete projection | supports | Three focused checks passed. The private projection changes only graph, derived history and one parent contribution. ENVO:00000026 remains. Seven ORGANISM assertions, complete source path and lifecycle are preserved; all 3217 other complete concepts remain equal. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive well mechanism coverage.
- The whole current record, candidate, projection and complete difference, all nine native rows and the exact exclusion row were read.
- Only identity/definition fields of the contributed deep-subsurface parent were inspected for this hierarchy assessment; its separate graph and history are not reviewed here.
- Primary reading covers original selected sampling, cultivation, in vitro rate Results and Figure2A. The full molecular analysis, raw data and entire source paper were not independently audited.
- Three culture bottles per condition come from one well sample. Duration/unit discrepancies prevent adopting precise numerical rates or duration; no field flux or specific organism mechanism is claimed.
- The experiment is the same as the deep-aquifer proposal, not additional independent evidence. The groundwater example does not identify the later GOLD biofilm samples.
- Later BioSample/MIxS observations use separate units and cannot replace or be summed with frozen organism counts.
- The verified local Gründger article and figure imports have pending Drive publication; no retry or shared-status claim.
- Hidden/ignored-inclusive overlay search and native loading found no existing target graph; no exact native target review or incidental review hit was found.
- No canonical save, actual event/native history, maintained mutation, commit or applied acceptance occurred. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T110143Z-water-well-groundwater-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Water well: bounded groundwater methane response and context-parent repair'
started_at: '2026-12-13T10:59:18.965749Z'
finished_at: '2026-12-13T11:01:43.542649Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    nine native rows, two original ontology stanzas, contextual parent identity/definition,
    primary groundwater methods/results and Figure2, exact exclusion row, and whole
    private candidate/projection/difference. No independent peer review.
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
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: context
  - path: data/habitats/terrestrial/water_well.yaml
    sha256: b45b90f6acc72b20c9bd16cf77abfae5a08e20b65c1619c06e53d1d215bf7d10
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
- target_id: ENVO:01000002
  path: data/habitats/terrestrial/water_well.yaml
  label: water well
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/water_well.yaml
    role: Authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source context-parent exclusion
summary: A private three-node, two-edge graph adds one well-water culture example.
  One exact GOLD source-path exclusion removes deep subsurface as an asserted broader
  parent while retaining the ontology-supported well parent. The experiment is shared
  with the deep-aquifer proposal; maintained application and full acceptance remain
  pending.
scope:
  description: Whole water-well record and native source context, one controlled sampled-water
    experiment, and exact hierarchy contribution.
  selection: ENVO:01000002 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000002
  exclusions:
  - target: Other wells, historical GOLD organisms, biofilm triad material and universal
      groundwater responses
    reason: The experiment uses one well-water sample. It does not identify historical
      GOLD samples or establish all-well or in situ effects.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/water_well.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000002
  summary: Actual exit zero; log SHA256 8d225b8e9ffc368a2c97b80e4f9d4991e741cea8f0eb4fe5f295a05638b4cb3b.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/water-well-grundger2015-private/water_well.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000002
  summary: Actual exit zero; log SHA256 d48fb34ebccab12865b8887b5ec494edf3ff4c16f5969bebfa2ed1f870fac2ef.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/water-well-grundger2015-private/projection-water-well.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000002
  summary: Actual exit zero; log SHA256 866161d8c6c17479cd96767da4b1c1f387be0e6d72e303742d3d2e6445ffe7ab.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000002
  summary: Private proposal only. Actual graph event, two native histories, forced
    canary, maintained regeneration, products and full acceptance are pending. Live
    QC covers an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/water_well.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED water well currently has well and deep-terrestrial-subsurface
    parents. One GOLD path contributes seven ORGANISM assertions through two node
    IDs. No graph, displayed taxa, measured parameters or synonyms occur.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: b45b90f6acc72b20c9bd16cf77abfae5a08e20b65c1619c06e53d1d215bf7d10
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/water-well-native-rows.json
  locator: All nine selected native rows
  summary: The GOLD source path, ontology terms/subclass rows, PATHS and later BioSample/MIxS
    rows distinguish the well feature, aquatic broad context and biofilm medium. Later
    two-BioSample/one-study triad counts are not added to the frozen seven organism
    assertions.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: da851838dc0e6f64d322cb9c5153f551593d863a8c9c088356150e122d8cdd0a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2015.00200
  locator: Original groundwater Sampling/Cultivation, in vitro rate Results and Figure2A,
    well10
  summary: A continuously running groundwater-management well near a German lignite
    mine supplied water for cultures. Combined hydrogen/carbon dioxide gave higher
    methane production than no additional substrate in the selected well10 comparison.
    Three culture bottles per condition are laboratory replicates; this is the same
    experiment as the deep-aquifer proposal.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: d14e610397135b39b3f205a1535f3816fa32cbfa5329ea38650449259c2e3020
- evidence_id: E4
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified 2026-10-23 ENVO:01000002 and ENVO:00000026 stanzas
  summary: A water well is a well providing access to aquifer groundwater. A well
    is a drilled or dug access feature. The source establishes well as the broader
    class and partially overlaps aquifer as a different relation; it does not make
    deep subsurface a universal broader class.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E5
  kind: record_content
  reference: data/habitats/terrestrial/deep_subsurface.yaml
  locator: Identifier, label, definition and parent fields only
  summary: The contributed GOLD parent denotes an environmental system deep in continental
    crust below soil and shallow regolith. This describes source context rather than
    an is-a category containing every water well. Its separate mechanism graph was
    not reassessed here.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/water-well-grundger2015-projection-proof.json
  locator: Exact guarded source exclusion and complete projection
  summary: Three focused checks passed. The private projection changes only graph,
    derived history and one parent contribution. ENVO:00000026 remains. Seven ORGANISM
    assertions, complete source path and lifecycle are preserved; all 3217 other complete
    concepts remain equal.
  accessed_at: '2026-12-13T11:01:43.542649Z'
  support: supports
  snapshot_sha256: 1fbcbf2fbadd32ee35a8740309aef6340e63977eaf0f5c0959e8dff31e42a8c9
assessments:
- assessment_id: A1
  area: identity
  topic: Well feature, sampled water and source context
  outcome: supported
  target_ids:
  - ENVO:01000002
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The exact identity is a water-access feature. The sampled groundwater is
    its material component and the aquifer is a distinct environmental entity. The
    later biofilm medium and aquatic-biome broad slot do not replace the well identity.
- assessment_id: A2
  area: scope
  topic: Deep subsurface contributes context rather than is-a
  outcome: concern
  target_ids:
  - ENVO:01000002
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: Exclude only source habitatmech:GOLD.867c673e5f with the exact path and
    expected parent. Deep subsurface is not a strictly broader class for water wells.
    Retain the independent ENVO well parent and all source attestations.
- assessment_id: A3
  area: graph
  topic: Controlled combined-gas culture response
  outcome: supported
  target_ids:
  - ENVO:01000002
  evidence_ids:
  - E3
  - E6
  summary: The well10 comparison supports the direction of methane response. The source
    disagrees on exact duration and some units, so no numerical rate, fold change
    or precise duration is adopted. No separate gas effect, coal-carbon conversion,
    taxon mediator or field flux is inferred.
- assessment_id: A4
  area: provenance
  topic: Counts, MIxS roles and lifecycle
  outcome: supported
  target_ids:
  - ENVO:01000002
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve seven ORGANISM assertions and both source node IDs. Later BioSample
    and triad observations retain their separate units and roles; none identifies
    the experimental groundwater. Mapping remains SEEDED and grounding EXACT.
- assessment_id: A5
  area: completeness
  topic: Privately verified proposal awaits maintained acceptance
  outcome: concern
  target_ids:
  - ENVO:01000002
  evidence_ids:
  - E6
  summary: The graph and source-parent repair remain unapplied. Focused projection
    checks are not a whole-corpus scientific review or completed full QC.
findings:
- finding_id: F1
  issue_key: envo-01000002-grundger2015-water-culture-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported well-water culture response is not maintained
  description: The current water-well record lacks a graph. The privately validated
    combined-gas culture example awaits maintained application and full acceptance.
  target_ids:
  - ENVO:01000002
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/water_well.yaml
    role: Authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing component example, not a universal mechanism
    for every water well.
- finding_id: F2
  issue_key: envo-01000002-gold-deep-context-parent
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: GOLD deep-subsurface context is emitted as a broader parent
  description: The GOLD source path contributes habitatmech:GOLD.151ba43519 as an
    is-a parent, although the water-well identity is a constructed access feature
    without a universal deep-crust requirement.
  target_ids:
  - ENVO:01000002
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source context-parent exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: A source-context relationship is not the strictly broader
    relationship required by parent_habitats.
actions:
- action_id: R1
  description: After fixed53 acceptance, preserve the review and apply the bounded
    graph and exact GOLD context-parent exclusion.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:01000002
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/water_well.yaml
    role: Authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD source context-parent exclusion
  generator: Native causal overlay and GOLD-parent-exclusion loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current source hashes and all finding heads; persist the native scientific
    proposal before mutation.
  - Append one actual graph event, one exact exclusion row and two native histories;
    preserve the independent well parent and all source counts.
  - Force and read the whole target canary, regenerate without pruning, inspect complete
    record/site differences, and run causal, strict, evidence, ontology, corpus, product
    and full QC.
  - Commit accepted work and save an applied follow-up before resolving either finding.
    Record shared-experiment scope.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive well mechanism
  coverage.
- The whole current record, candidate, projection and complete difference, all nine
  native rows and the exact exclusion row were read.
- Only identity/definition fields of the contributed deep-subsurface parent were inspected
  for this hierarchy assessment; its separate graph and history are not reviewed here.
- Primary reading covers original selected sampling, cultivation, in vitro rate Results
  and Figure2A. The full molecular analysis, raw data and entire source paper were
  not independently audited.
- Three culture bottles per condition come from one well sample. Duration/unit discrepancies
  prevent adopting precise numerical rates or duration; no field flux or specific
  organism mechanism is claimed.
- The experiment is the same as the deep-aquifer proposal, not additional independent
  evidence. The groundwater example does not identify the later GOLD biofilm samples.
- Later BioSample/MIxS observations use separate units and cannot replace or be summed
  with frozen organism counts.
- The verified local Gründger article and figure imports have pending Drive publication;
  no retry or shared-status claim.
- Hidden/ignored-inclusive overlay search and native loading found no existing target
  graph; no exact native target review or incidental review hit was found.
- No canonical save, actual event/native history, maintained mutation, commit or applied
  acceptance occurred. Fixed53 remains unchanged.
links:
- https://doi.org/10.3389/fmicb.2015.00200
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/water-well-grundger2015-projection-proof.json
- .temp/soil-causal-20261210/water-well-grundger2015-source-reading.json
```
