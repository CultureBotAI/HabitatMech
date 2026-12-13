# Three desert graph placements: correct emitted-N2O node typing

- Review: 20261212T205219Z-desert-emitted-n2o-node-type-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T20:42:57.926993Z
- Finished UTC: 2026-12-12T20:52:19Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Three existing graphs contain one confirmed emitted-N2O node-type mismatch each. Private corrections preserve every edge and all unrelated record content. One shared minor finding remains open pending maintained application and acceptance; no new graph coverage is claimed.

## Scope And Provenance

One measured emitted-gas node on each of the exact desert-landform, desert-sand and desert-soil owners; all current record components read for preservation.

Selection: Three existing placements sharing the observed STATE mismatch, selected after correcting the separate queued desert-area proposal.
Coverage: partial; 3 reviewed / 3 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01001357 | data/habitats/terrestrial/desert.yaml | generated | desert |
| ENVO:00005800 | data/habitats/terrestrial/desert_sand.yaml | generated | desert sand |
| habitatmech:GOLD.e2cd238930 | data/habitats/terrestrial/desert__f8795d72.yaml | generated | desert soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Three corrected overlay schemas | passed | True | ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930 | Observed just validate-causal sessions 25802 (landform), 83329 (sand) and 52544 (soil), each exit zero. Exact candidate paths are retained in the preparation receipt. |
| Independent full-corpus projection | passed | True | ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930 | Observed terminal session 48929 exit zero. Native closed-schema writes and exact three-owner difference assertions passed. |
| Current source and prior-review capture | passed | True | ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930 | Observed capture session 22901 exit zero. Native inspect_source/assert_current_source returned successfully again with the two inspected prior review inputs. |
| Maintained correction and applied acceptance | skipped | True | ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930 | Actual graph events, native histories, forced canaries, regeneration, render, required gates and an applied finding disposition remain pending. This correction is separate from the fourteen-owner plan and has not been composed after that plan. |

## Scientific And Domain Assessments

### desert: emitted chemical endpoint

graph: supported. Targets: ENVO:01001357.

The existing endpoint is emitted nitrous oxide measured cumulatively. The proposed CHEMICAL node aligns with that observable and preserves its measurement description, IDs, evidence and comparison. This does not independently re-establish the source experiment or isolate biological mediation.

### desert sand: emitted chemical endpoint

graph: supported. Targets: ENVO:00005800.

The existing endpoint is emitted nitrous oxide measured cumulatively. The proposed CHEMICAL node aligns with that observable and preserves its measurement description, IDs, evidence and comparison. This does not independently re-establish the source experiment or isolate biological mediation.

### desert soil: emitted chemical endpoint

graph: supported. Targets: habitatmech:GOLD.e2cd238930.

The existing endpoint is emitted nitrous oxide measured cumulatively. The proposed CHEMICAL node aligns with that observable and preserves its measurement description, IDs, evidence and comparison. This does not independently re-establish the source experiment or isolate biological mediation.

### Bounded precision correction remains unapplied

completeness: concern. Targets: ENVO:01001357, ENVO:00005800, habitatmech:GOLD.e2cd238930.

Three existing graphs need the node-type correction. No new graph, node or edge coverage is added. Earlier whole-record scientific status and unrelated findings are not superseded by this partial observation.

## Findings

### F1: Emitted nitrous oxide is typed as a cellular state

minor / open / confirmed; issue key: desert-krichels2023-emitted-n2o-node-type.

Each of three Krichels-2023 graph placements uses STATE for a cumulative emitted-gas endpoint, although that native enum denotes a cellular bioenergetic or molecular state. Represent the emitted N2O as CHEMICAL and preserve the measured cumulative amount in its description. The experimental direction and evidence are unchanged.

## Recommended Actions And Acceptance Checks

### R1

Apply the three exact node refinements with actual native provenance after current acceptance gates.

- Recheck complete target/overlay/source hashes and compose against any intervening maintained changes; do not overwrite an intervening overlay.
- Preserve every existing graph/node/edge ID and history event; append three actual graph-update events and three native session histories.
- Force-canary and inspect all three targets, regenerate and render through native commands, then run required gates and preserve every unrelated record.
- Save an applied follow-up with this exact shared finding predecessor and all three affected targets.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/desert.yaml; data/habitats/terrestrial/desert_sand.yaml; data/habitats/terrestrial/desert__f8795d72.yaml; Complete desert.yaml, desert_sand.yaml and desert__f8795d72.yaml components, plus their exact maintained overlays | supports | All three complete overlays were read. Every remaining record field was read separately after verifying graph equality with its overlay. Identity, parents, counts, taxa, synonyms and existing history remain outside the proposed node changes. |
| E2 | src/habitatmech/schema/habitatmech.yaml; CausalNodeTypeEnum: STATE and CHEMICAL | supports | STATE denotes a cellular bioenergetic or molecular steady state. CHEMICAL denotes a chemical entity. The existing nodes explicitly describe cumulative emitted N2O, not a cellular state. |
| E3 | .temp/soil-causal-20261210/desert-endpoint-type-candidate-preparation.json; Exact before/after node in each of the three owners | supports | Each candidate replaces STATE with CHEMICAL, names the emitted nitrous oxide and retains cumulative amount in the description. All graph/node/edge identifiers, experimental factors, directions, evidence and existing events remain unchanged. No new event has yet been written. |
| E4 | .temp/soil-causal-20261210/desert-endpoint-type-projection-proof.json; Independent full native corpus projection at dc13ac850509bfb6ff0809621c8e9381bded7871 | supports | Observed session 48929 exit zero: only the three intended causal_graphs fields change, with exactly the assessed node substitutions. All 3215 unrelated complete concepts and all non-graph target fields remain equal. The private outputs were written through write_validated_habitat. |
| E5 | reviews/structured/20261210T214318Z-desert-applied-graphs-identity-and-retirement/review.yaml; Entire human-readable applied review, including F1-F4 and limitations | supports | The prior landform/sand review assessed two experimental result edges and two context edges per graph. Identity and synonym findings were dispositioned there; the mixed-unit category display finding remained open. This new observation neither reopens those resolved findings nor re-adjudicates the unrelated display finding. |
| E6 | reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml; Selected desert-soil assessment A33, resolved finding F8, summary and limitations; not the full 82-owner review | supports | The earlier desert-soil graph-addition finding was resolved after application. The present node-type mismatch is a distinct newly observed defect; the presence of that graph and prior bounded experimental support remain historical evidence, not proof that every representation detail was correct. |
| E7 | .temp/soil-causal-20261210/desert-endpoint-followup-predecessor-index.json; All five exact-target prior bundles found by physical recursive traversal | supports | Hidden and ignored review bundles were included. The exact-target index contains no previous emitted-N2O node-type finding. Two latest relevant review surfaces were read at the stated scopes; other indexed bundles supply lineage context only. |

## Limits And Additional Notes

- Partial same-agent endpoint-type review; no fresh primary-paper, raw-measurement, taxonomy or source-sample audit. Earlier source reading and interpretation remain at their recorded scope.
- The three habitat placements reuse one experiment; they are not independent replication. Context edges remain explicitly non-causal, and neither biological fraction nor unique pathway is inferred.
- The prior mixed-unit public-display finding and historical identity/retirement findings are not dispositioned here. The selected desert-soil assessment from the 82-owner review is not a re-review of that entire batch.
- Private proposals preserve earlier events but add none. Actual event/history, application, products, required gates and finding resolution remain outstanding.
- The separate fourteen-owner application plan does not include these edits. Independent projection does not establish compatibility with a future changed integration base.
- No new publication download, shared-library upload, tag push, external issue action or maintained edit occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T205219Z-desert-emitted-n2o-node-type-proposal
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Three desert graph placements: correct emitted-N2O node typing'
started_at: '2026-12-12T20:42:57.926993Z'
finished_at: '2026-12-12T20:52:19Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent full current-component reading and bounded schema/measurement-type
    reassessment; prior source assessments retained without claiming fresh independent
    experimental review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Three existing graphs contain one confirmed emitted-N2O node-type mismatch
  each. Private corrections preserve every edge and all unrelated record content.
  One shared minor finding remains open pending maintained application and acceptance;
  no new graph coverage is claimed.
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/desert.yaml
    sha256: fc269c9dae7266bdb7e441a5c27bf511c4986a80a2c31bf8100dde891588ee1c
    role: context
  - path: curation/causal_graphs/desert__f8795d72.yaml
    sha256: 3521fa82db9a446229ba297cbea4857fa64c9f43d26a56bea70e5e3c2f54b4fe
    role: context
  - path: curation/causal_graphs/desert_sand.yaml
    sha256: 38e26267d7c86e0252f2334e39ff784487f9561b611cd100ef29a08b149ecea6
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
  - path: data/habitats/terrestrial/desert.yaml
    sha256: 0c5fdae9fd9d5f79b9f1ee79a08efba96857eadb553f6e3259bc8694882cc4c8
    role: target
  - path: data/habitats/terrestrial/desert__f8795d72.yaml
    sha256: d3639664d32d95e24949c654cdcf07605b54ce97afff4f7fdcdb6a1f480a4b81
    role: target
  - path: data/habitats/terrestrial/desert_sand.yaml
    sha256: d0c4feccc83d34a3a1a38dafa912007e28107382df20e9ce819db234bfad666e
    role: target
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
  - path: reviews/structured/20261210T214318Z-desert-applied-graphs-identity-and-retirement/review.yaml
    sha256: 9fffc045bb0e3380560a06d21734b394b482ae41b39dd8bb2114482750611980
    role: context
  - path: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
    sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01001357
  path: data/habitats/terrestrial/desert.yaml
  label: desert
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained graph nodes and append-only curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: ENVO:00005800
  path: data/habitats/terrestrial/desert_sand.yaml
  label: desert sand
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained graph nodes and append-only curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
- target_id: habitatmech:GOLD.e2cd238930
  path: data/habitats/terrestrial/desert__f8795d72.yaml
  label: desert soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Maintained graph nodes and append-only curation event
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native node-type meanings
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
scope:
  description: One measured emitted-gas node on each of the exact desert-landform,
    desert-sand and desert-soil owners; all current record components read for preservation.
  selection: Three existing placements sharing the observed STATE mismatch, selected
    after correcting the separate queued desert-area proposal.
  coverage: partial
  population_size: 3
  reviewed_target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  exclusions:
  - target: Fresh full-paper review, underlying taxon/sample provenance and earlier
      unrelated findings
    reason: The correction aligns the existing explicitly stated endpoint with native
      type semantics; it does not claim broad scientific reacceptance or close historical
      findings.
  - target: Fourteen-owner queued additions and other STATE/QUALITY nodes
    reason: Separate changes require their own compatibility and scientific review;
      selection in a diagnostic is not a defect verdict.
checks:
- check_id: C1
  name: Three corrected overlay schemas
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  summary: Observed just validate-causal sessions 25802 (landform), 83329 (sand) and
    52544 (soil), each exit zero. Exact candidate paths are retained in the preparation
    receipt.
- check_id: C2
  name: Independent full-corpus projection
  command: uv run python .temp/soil-causal-20261210/project_desert_endpoint_type.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  summary: Observed terminal session 48929 exit zero. Native closed-schema writes
    and exact three-owner difference assertions passed.
- check_id: C3
  name: Current source and prior-review capture
  status: passed
  required: true
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  summary: Observed capture session 22901 exit zero. Native inspect_source/assert_current_source
    returned successfully again with the two inspected prior review inputs.
- check_id: C4
  name: Maintained correction and applied acceptance
  status: skipped
  required: true
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  summary: Actual graph events, native histories, forced canaries, regeneration, render,
    required gates and an applied finding disposition remain pending. This correction
    is separate from the fourteen-owner plan and has not been composed after that
    plan.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/desert.yaml; data/habitats/terrestrial/desert_sand.yaml;
    data/habitats/terrestrial/desert__f8795d72.yaml
  locator: Complete desert.yaml, desert_sand.yaml and desert__f8795d72.yaml components,
    plus their exact maintained overlays
  summary: All three complete overlays were read. Every remaining record field was
    read separately after verifying graph equality with its overlay. Identity, parents,
    counts, taxa, synonyms and existing history remain outside the proposed node changes.
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: src/habitatmech/schema/habitatmech.yaml
  locator: 'CausalNodeTypeEnum: STATE and CHEMICAL'
  summary: STATE denotes a cellular bioenergetic or molecular steady state. CHEMICAL
    denotes a chemical entity. The existing nodes explicitly describe cumulative emitted
    N2O, not a cellular state.
  snapshot_sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/desert-endpoint-type-candidate-preparation.json
  locator: Exact before/after node in each of the three owners
  summary: Each candidate replaces STATE with CHEMICAL, names the emitted nitrous
    oxide and retains cumulative amount in the description. All graph/node/edge identifiers,
    experimental factors, directions, evidence and existing events remain unchanged.
    No new event has yet been written.
  snapshot_sha256: 551794a4c5d25cab2e25a8cb1b623c57e3c0020c1d4dd10f1c83e69ead7657e8
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/desert-endpoint-type-projection-proof.json
  locator: Independent full native corpus projection at dc13ac850509bfb6ff0809621c8e9381bded7871
  summary: 'Observed session 48929 exit zero: only the three intended causal_graphs
    fields change, with exactly the assessed node substitutions. All 3215 unrelated
    complete concepts and all non-graph target fields remain equal. The private outputs
    were written through write_validated_habitat.'
  snapshot_sha256: 1edfd791ac1eed1e5d467478f4d62a25b6dbe163abcd6e7a364fa6e749010c23
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T214318Z-desert-applied-graphs-identity-and-retirement/review.yaml
  locator: Entire human-readable applied review, including F1-F4 and limitations
  summary: The prior landform/sand review assessed two experimental result edges and
    two context edges per graph. Identity and synonym findings were dispositioned
    there; the mixed-unit category display finding remained open. This new observation
    neither reopens those resolved findings nor re-adjudicates the unrelated display
    finding.
  snapshot_sha256: 9fffc045bb0e3380560a06d21734b394b482ae41b39dd8bb2114482750611980
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261212T130307Z-eighty-two-soil-owners-applied-followup/review.yaml
  locator: Selected desert-soil assessment A33, resolved finding F8, summary and limitations;
    not the full 82-owner review
  summary: The earlier desert-soil graph-addition finding was resolved after application.
    The present node-type mismatch is a distinct newly observed defect; the presence
    of that graph and prior bounded experimental support remain historical evidence,
    not proof that every representation detail was correct.
  snapshot_sha256: 76931f811460adc67a89a21a271df60b85551a4dbd98946ef7367352004e1dac
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/desert-endpoint-followup-predecessor-index.json
  locator: All five exact-target prior bundles found by physical recursive traversal
  summary: Hidden and ignored review bundles were included. The exact-target index
    contains no previous emitted-N2O node-type finding. Two latest relevant review
    surfaces were read at the stated scopes; other indexed bundles supply lineage
    context only.
  snapshot_sha256: 677b85254bd859f14e5e0806f16bb5498ac35e6b5aef3665ca4f7246918fa599
  accessed_at: '2026-12-12T20:51:31Z'
  support: supports
assessments:
- assessment_id: A1
  area: graph
  topic: 'desert: emitted chemical endpoint'
  outcome: supported
  target_ids:
  - ENVO:01001357
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The existing endpoint is emitted nitrous oxide measured cumulatively. The
    proposed CHEMICAL node aligns with that observable and preserves its measurement
    description, IDs, evidence and comparison. This does not independently re-establish
    the source experiment or isolate biological mediation.
- assessment_id: A2
  area: graph
  topic: 'desert sand: emitted chemical endpoint'
  outcome: supported
  target_ids:
  - ENVO:00005800
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The existing endpoint is emitted nitrous oxide measured cumulatively. The
    proposed CHEMICAL node aligns with that observable and preserves its measurement
    description, IDs, evidence and comparison. This does not independently re-establish
    the source experiment or isolate biological mediation.
- assessment_id: A3
  area: graph
  topic: 'desert soil: emitted chemical endpoint'
  outcome: supported
  target_ids:
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The existing endpoint is emitted nitrous oxide measured cumulatively. The
    proposed CHEMICAL node aligns with that observable and preserves its measurement
    description, IDs, evidence and comparison. This does not independently re-establish
    the source experiment or isolate biological mediation.
- assessment_id: A4
  area: completeness
  topic: Bounded precision correction remains unapplied
  outcome: concern
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E7
  summary: Three existing graphs need the node-type correction. No new graph, node
    or edge coverage is added. Earlier whole-record scientific status and unrelated
    findings are not superseded by this partial observation.
findings:
- finding_id: F1
  issue_key: desert-krichels2023-emitted-n2o-node-type
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: Emitted nitrous oxide is typed as a cellular state
  description: Each of three Krichels-2023 graph placements uses STATE for a cumulative
    emitted-gas endpoint, although that native enum denotes a cellular bioenergetic
    or molecular state. Represent the emitted N2O as CHEMICAL and preserve the measured
    cumulative amount in its description. The experimental direction and evidence
    are unchanged.
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  field_paths:
  - causal_graphs.nodes.node_type
  - causal_graphs.nodes.label
  - causal_graphs.nodes.description
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  rule_id: CausalNodeTypeEnum meanings; .claude/skills/curate-causal-graphs/SKILL.md
  native_severity: minor
  normalization_reason: A bounded representation defect in one endpoint per graph.
    The habitat identities, treatment contrasts, directions and source evidence remain
    intact; no whole-graph rejection or new causal mechanism is inferred.
actions:
- action_id: R1
  description: Apply the three exact node refinements with actual native provenance
    after current acceptance gates.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01001357
  - ENVO:00005800
  - habitatmech:GOLD.e2cd238930
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert_sand.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/desert__f8795d72.yaml
    role: Maintained node type, label, measured-endpoint description and actual curation
      event
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck complete target/overlay/source hashes and compose against any intervening
    maintained changes; do not overwrite an intervening overlay.
  - Preserve every existing graph/node/edge ID and history event; append three actual
    graph-update events and three native session histories.
  - Force-canary and inspect all three targets, regenerate and render through native
    commands, then run required gates and preserve every unrelated record.
  - Save an applied follow-up with this exact shared finding predecessor and all three
    affected targets.
limitations:
- Partial same-agent endpoint-type review; no fresh primary-paper, raw-measurement,
  taxonomy or source-sample audit. Earlier source reading and interpretation remain
  at their recorded scope.
- The three habitat placements reuse one experiment; they are not independent replication.
  Context edges remain explicitly non-causal, and neither biological fraction nor
  unique pathway is inferred.
- The prior mixed-unit public-display finding and historical identity/retirement findings
  are not dispositioned here. The selected desert-soil assessment from the 82-owner
  review is not a re-review of that entire batch.
- Private proposals preserve earlier events but add none. Actual event/history, application,
  products, required gates and finding resolution remain outstanding.
- The separate fourteen-owner application plan does not include these edits. Independent
  projection does not establish compatibility with a future changed integration base.
- No new publication download, shared-library upload, tag push, external issue action
  or maintained edit occurred.
links:
- .temp/soil-causal-20261210/desert-endpoint-type-projection-proof.json
- .temp/soil-causal-20261210/desert-endpoint-followup-predecessor-index.json
```
