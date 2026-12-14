# Coal mine lake sediment: bounded pH-treatment response proposal

- Review: 20261213T124131Z-coal-mine-lake-sediment-ph-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T12:40:02.243248Z
- Finished UTC: 2026-12-13T12:41:31.860947Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One privately validated two-node, one-edge graph supplies a bounded laboratory example. The current record remains unchanged; maintained application and full acceptance are pending.

## Scope And Provenance

Whole coal-mine-lake sediment record, its PREGO and ontology inputs, and one selected primary experiment.

Selection: ENVO:00002147 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002147 | data/habitats/terrestrial/coal_mine_lake_sediment.yaml | generated | coal mine lake sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:00002147 | Actual exit zero; log SHA256 20292172192865f6598a352747d8d1c1599628b70c88f6b25509c4ccc383a57b. |
| Focused native validation: overlay | passed | True | ENVO:00002147 | Actual exit zero; log SHA256 7c284f555eb3a97bb5f87d80a87b1fdb6e3eb0ad2cbce13c5f118f528bbba537. |
| Focused native validation: projection-strict | passed | True | ENVO:00002147 | Actual exit zero; log SHA256 b0575c2e498d317d623e565ddf8f602e31d47a8eb7202dc7a8d763980b3c0ead. |
| Maintained application and full acceptance | unavailable | True | ENVO:00002147 | Private proposal only. The frozen53 application remains separate; actual event/history, forced canary, regeneration, required checks and applied follow-up are pending. |

## Scientific And Domain Assessments

### Sediment identity and strictly broader parent

identity: supported. Targets: ENVO:00002147.

The record denotes sampled environmental material, not its associated organism. The exact ENVO identity and broader lake-sediment parent agree with the inspected term/subclass rows.

### Source units, synonym and taxon association

provenance: supported. Targets: ENVO:00002147.

Preserve the one TAXON assertion, score 3, annotated-genomes/isolate evidence channel, rank and candidate-pool size. The strain association is not evidence that this strain mediates the experimental response. The related plural synonym retains its original strength.

### Protocol-to-measured-pool response

graph: supported. Targets: ENVO:00002147.

The protocol increases the late measured Fe(II) pool in the selected comparison. EXPERIMENTAL_FACTOR and CHEMICAL describe the intervention and endpoint faithfully. No pathway, organism mediator, generalized field response, numeric effect size or statistical significance is inferred.

### Laboratory conditions and lifecycle

scope: supported. Targets: ENVO:00002147.

Experimental conditions remain in the graph rather than becoming representative habitat parameters. Mapping stays SEEDED and grounding stays EXACT. The graph adds no item-level source decision or status promotion.

### Proposal awaits maintained curation

completeness: concern. Targets: ENVO:00002147.

A supported bounded example is missing from the maintained record. Focused private validation does not establish completed curation or exhaustive mechanism coverage.

## Findings

### F1: Supported sediment response is not maintained

minor / open / confirmed; issue key: envo-00002147-blothe2008-ph-response-graph-missing.

The current record lacks a graph. The privately checked bounded proposal requires maintained application and full acceptance.

## Recommended Actions And Acceptance Checks

### R1

After the current frozen batch, refresh and apply the reviewed bounded proposal through its maintained overlay.

- Refresh all current owner inputs and finding heads; preserve the canonical scientific review and its Git base before application.
- Append one actual graph event and one native session history, preserving existing metadata, taxa, source counts and lifecycle.
- Validate the overlay, force and inspect the full target canary, regenerate without pruning, and inspect complete generated differences.
- Run strict, causal, evidence, ontology, corpus, rendered-product and full QC checks; commit and save an applied follow-up before resolving the finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/coal_mine_lake_sediment.yaml; Complete maintained YAML | supports | EXACT/SEEDED record with one PREGO TAXON assertion, one source-associated strain, a related plural synonym and a lake-sediment parent; no causal graph or measured environmental parameters. |
| E2 | .temp/soil-causal-20261210/coal-mine-lake-native-owner-rows.json; All matching rows and input-file hashes | supports | PATHS, PREGO habitat/taxon rows and ontology term/subclass rows explain the emitted claims. Minted source key habitatmech:PREGO.148518e606 has no row in the five inspected curation tables. No input correction is proposed. |
| E3 | https://doi.org/10.1128/AEM.01194-07; Sediment microcosm Methods, analytical Methods and selected Results | supports | Pooled Lake 77 upper-zone sediment was incubated with NaOH adjustment from pH 2.9 to 5.3 versus native pH, using three bottles per condition. This tests the combined protocol response; it does not isolate pH from changes in mineral or substrate chemistry. |
| E4 | https://doi.org/10.1128/AEM.01194-07; Original Figure 3, both complete panels, with publisher caption | supports | Both original panels were read. Panel A has more extractable Fe(II) in the adjusted treatment at its final two sampling times. Earlier points do not support a uniform increase. Panel B illustrates why a slower reported rate cannot be treated as a persistently smaller chemical pool. |
| E5 | https://doi.org/10.1128/AEM.01538-08; Complete substantive correction text | supports | The correction was checked against the selected interpretation; the retracted iron-oxidation assertion is excluded. |
| E6 | .temp/soil-causal-20261210/coal-mine-blothe2008-projection-proof-v2.json; Private overlay, full native projection and generated diff | supports | All three focused validators passed. Only causal_graphs changes, and 3217 other complete concepts are equal. No actual graph event, session history or maintained mutation has occurred. |

## Limits And Additional Notes

- Same-agent partial review; no independent peer review or exhaustive literature search.
- The whole current record, candidate, private projection, complete diff and all matching native rows were read.
- The original publisher body, selected methods/results and correction were read; the full figure was inspected. Supplementary files and raw data were not audited.
- The accepted source file is the original figure only. The purported full-article download was an HTML CAPTCHA and was rejected; it is not a publication source.
- The figure remains in private local staging; no redistribution license or shared-library publication is claimed.
- The separate older-paper library retrieval ended with a generic failure. This does not establish global source absence, a particular authentication failure, or permission for a challenge workaround.
- Ignored and hidden files were included in exact identifier, minted source key and slug searches of overlays and the native review archive; no prior target review was found in that bounded scope.
- No current decision/definition/parent/annotation change is proposed. Optional unpopulated fields are not filled from inference.
- The graph and generated projection are private proposals. No canonical save, actual graph event, session history, maintained application or applied acceptance has occurred.
- The frozen53 and already composed later20 batches are unchanged; this proposal is a separate subsequent candidate.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T124131Z-coal-mine-lake-sediment-ph-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Coal mine lake sediment: bounded pH-treatment response proposal'
started_at: '2026-12-13T12:40:02.243248Z'
finished_at: '2026-12-13T12:41:31.860947Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the full current record, native
    input rows, original primary methods/results and correction, complete Figure 3,
    and the whole private overlay/projection/diff. No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 8793f10dd3a3e1d53f2039c989e20e4657995d59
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
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/coal_mine_lake_sediment.yaml
    sha256: 65bb46605cdc96a10f88a7d47e58b0cc08b4c6bb322438d701600cdb0ff2c4bf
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
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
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
- target_id: ENVO:00002147
  path: data/habitats/terrestrial/coal_mine_lake_sediment.yaml
  label: coal mine lake sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine_lake_sediment.yaml
    role: Proposed authoritative causal overlay
summary: One privately validated two-node, one-edge graph supplies a bounded laboratory
  example. The current record remains unchanged; maintained application and full acceptance
  are pending.
scope:
  description: Whole coal-mine-lake sediment record, its PREGO and ontology inputs,
    and one selected primary experiment.
  selection: ENVO:00002147 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002147
  exclusions:
  - target: Other sediment layers, isolates and habitat-wide mechanisms
    reason: The selected endpoint does not establish those causal claims.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/coal_mine_lake_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002147
  summary: Actual exit zero; log SHA256 20292172192865f6598a352747d8d1c1599628b70c88f6b25509c4ccc383a57b.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/coal-mine-blothe2008-private-v2/coal_mine_lake_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002147
  summary: Actual exit zero; log SHA256 7c284f555eb3a97bb5f87d80a87b1fdb6e3eb0ad2cbce13c5f118f528bbba537.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/coal-mine-blothe2008-private-v2/projection-coal-mine-lake-sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002147
  summary: Actual exit zero; log SHA256 b0575c2e498d317d623e565ddf8f602e31d47a8eb7202dc7a8d763980b3c0ead.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002147
  summary: Private proposal only. The frozen53 application remains separate; actual
    event/history, forced canary, regeneration, required checks and applied follow-up
    are pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/coal_mine_lake_sediment.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED record with one PREGO TAXON assertion, one source-associated
    strain, a related plural synonym and a lake-sediment parent; no causal graph or
    measured environmental parameters.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
  snapshot_sha256: 65bb46605cdc96a10f88a7d47e58b0cc08b4c6bb322438d701600cdb0ff2c4bf
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-lake-native-owner-rows.json
  locator: All matching rows and input-file hashes
  summary: PATHS, PREGO habitat/taxon rows and ontology term/subclass rows explain
    the emitted claims. Minted source key habitatmech:PREGO.148518e606 has no row
    in the five inspected curation tables. No input correction is proposed.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
  snapshot_sha256: 7c8f2de8dcb9599ff2f92112fe40173f9b796f8ce06bf63e7617e9d5f82b8e20
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01194-07
  locator: Sediment microcosm Methods, analytical Methods and selected Results
  summary: Pooled Lake 77 upper-zone sediment was incubated with NaOH adjustment from
    pH 2.9 to 5.3 versus native pH, using three bottles per condition. This tests
    the combined protocol response; it does not isolate pH from changes in mineral
    or substrate chemistry.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01194-07
  locator: Original Figure 3, both complete panels, with publisher caption
  summary: Both original panels were read. Panel A has more extractable Fe(II) in
    the adjusted treatment at its final two sampling times. Earlier points do not
    support a uniform increase. Panel B illustrates why a slower reported rate cannot
    be treated as a persistently smaller chemical pool.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
  snapshot_sha256: 235141b0306bd633149794e31740ea2c36635ee97e3b9b555b3824cddd2b0ebc
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01538-08
  locator: Complete substantive correction text
  summary: The correction was checked against the selected interpretation; the retracted
    iron-oxidation assertion is excluded.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/coal-mine-blothe2008-projection-proof-v2.json
  locator: Private overlay, full native projection and generated diff
  summary: All three focused validators passed. Only causal_graphs changes, and 3217
    other complete concepts are equal. No actual graph event, session history or maintained
    mutation has occurred.
  accessed_at: '2026-12-13T12:40:53.980163Z'
  support: supports
  snapshot_sha256: 13e0c2c74877626daaae1ef3f5be86c5b9723b2777816ead340be10b251aaea7
assessments:
- assessment_id: A1
  area: identity
  topic: Sediment identity and strictly broader parent
  outcome: supported
  target_ids:
  - ENVO:00002147
  evidence_ids:
  - E1
  - E2
  summary: The record denotes sampled environmental material, not its associated organism.
    The exact ENVO identity and broader lake-sediment parent agree with the inspected
    term/subclass rows.
- assessment_id: A2
  area: provenance
  topic: Source units, synonym and taxon association
  outcome: supported
  target_ids:
  - ENVO:00002147
  evidence_ids:
  - E1
  - E2
  summary: Preserve the one TAXON assertion, score 3, annotated-genomes/isolate evidence
    channel, rank and candidate-pool size. The strain association is not evidence
    that this strain mediates the experimental response. The related plural synonym
    retains its original strength.
- assessment_id: A3
  area: graph
  topic: Protocol-to-measured-pool response
  outcome: supported
  target_ids:
  - ENVO:00002147
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: The protocol increases the late measured Fe(II) pool in the selected comparison.
    EXPERIMENTAL_FACTOR and CHEMICAL describe the intervention and endpoint faithfully.
    No pathway, organism mediator, generalized field response, numeric effect size
    or statistical significance is inferred.
- assessment_id: A4
  area: scope
  topic: Laboratory conditions and lifecycle
  outcome: supported
  target_ids:
  - ENVO:00002147
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Experimental conditions remain in the graph rather than becoming representative
    habitat parameters. Mapping stays SEEDED and grounding stays EXACT. The graph
    adds no item-level source decision or status promotion.
- assessment_id: A5
  area: completeness
  topic: Proposal awaits maintained curation
  outcome: concern
  target_ids:
  - ENVO:00002147
  evidence_ids:
  - E1
  - E6
  summary: A supported bounded example is missing from the maintained record. Focused
    private validation does not establish completed curation or exhaustive mechanism
    coverage.
findings:
- finding_id: F1
  issue_key: envo-00002147-blothe2008-ph-response-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported sediment response is not maintained
  description: The current record lacks a graph. The privately checked bounded proposal
    requires maintained application and full acceptance.
  target_ids:
  - ENVO:00002147
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine_lake_sediment.yaml
    role: Proposed authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing supported example; no claim that one
    experiment exhausts this habitat mechanism space.
actions:
- action_id: R1
  description: After the current frozen batch, refresh and apply the reviewed bounded
    proposal through its maintained overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002147
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/coal_mine_lake_sediment.yaml
    role: Proposed authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh all current owner inputs and finding heads; preserve the canonical scientific
    review and its Git base before application.
  - Append one actual graph event and one native session history, preserving existing
    metadata, taxa, source counts and lifecycle.
  - Validate the overlay, force and inspect the full target canary, regenerate without
    pruning, and inspect complete generated differences.
  - Run strict, causal, evidence, ontology, corpus, rendered-product and full QC checks;
    commit and save an applied follow-up before resolving the finding.
limitations:
- Same-agent partial review; no independent peer review or exhaustive literature search.
- The whole current record, candidate, private projection, complete diff and all matching
  native rows were read.
- The original publisher body, selected methods/results and correction were read;
  the full figure was inspected. Supplementary files and raw data were not audited.
- The accepted source file is the original figure only. The purported full-article
  download was an HTML CAPTCHA and was rejected; it is not a publication source.
- The figure remains in private local staging; no redistribution license or shared-library
  publication is claimed.
- The separate older-paper library retrieval ended with a generic failure. This does
  not establish global source absence, a particular authentication failure, or permission
  for a challenge workaround.
- Ignored and hidden files were included in exact identifier, minted source key and
  slug searches of overlays and the native review archive; no prior target review
  was found in that bounded scope.
- No current decision/definition/parent/annotation change is proposed. Optional unpopulated
  fields are not filled from inference.
- The graph and generated projection are private proposals. No canonical save, actual
  graph event, session history, maintained application or applied acceptance has occurred.
- The frozen53 and already composed later20 batches are unchanged; this proposal is
  a separate subsequent candidate.
links:
- https://doi.org/10.1128/AEM.01194-07
- https://doi.org/10.1128/AEM.01538-08
- .temp/soil-causal-20261210/coal-mine-blothe2008-projection-proof-v2.json
- .temp/soil-causal-20261210/coal-mine-blothe2008-source-screen.json
- .temp/soil-causal-20261210/coal-mine-blothe2008-figure3-visual-followup.json
```
