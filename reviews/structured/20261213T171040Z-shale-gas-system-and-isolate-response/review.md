# Shale gas reservoir: environmental-system definition and bounded isolate response

- Review: 20261213T171040Z-shale-gas-system-and-isolate-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T17:09:07.615158Z
- Finished UTC: 2026-12-13T17:10:40.958917Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph scopes the live-versus-heat-killed gas-assay response of a produced-fluid-derived culture to a shale-reservoir example. Two input edits distinguish the environmental system from its host rock, remove nonessential defining claims and an authored geological-body alias, and withdraw an unsupported citation pairing. Application and acceptance remain.

## Scope And Provenance

One minted deep shale-gas reservoir habitat, native input rows and one produced-fluid-derived laboratory experiment.

Selection: GOLD.2e9692d86d from the expanded terrestrial graphless queue.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2e9692d86d | data/habitats/terrestrial/shale_gas_reservoir.yaml | generated | shale gas reservoir |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.2e9692d86d | Actual private validation; log SHA256 798d49d12a1dd83bcaa57a69f83d1615c2c26a1b34b3a9f114cf8a69d5d3946e. |
| overlay | passed | True | habitatmech:GOLD.2e9692d86d | Actual private validation; log SHA256 07aa44b29b089f700b53ef4b0d683461c1a5c6de73739f23c89c9be97de205c0. |
| projection-strict | passed | True | habitatmech:GOLD.2e9692d86d | Actual private validation; log SHA256 af5e66e752eb9b6a3ac88c9523e2e5b382dad12cd4f8f50731f4190b22d5489b. |
| Maintained application and full acceptance | unavailable | True | habitatmech:GOLD.2e9692d86d | Actual graph event, native histories, forced canary, full generation, rendering, ontology and fresh QC remain. Running QC concerns the preceding committed batch. |

## Scientific And Domain Assessments

### Gas-bearing shale environmental system

identity: supported. Targets: habitatmech:GOLD.2e9692d86d.

Preserve the minted habitat and terrestrial category. The natural setting remains intelligible before hydraulic access and without requiring every named metabolic guild.

### Rock material and geological-body alias

grounding: concern. Targets: habitatmech:GOLD.2e9692d86d.

Use environmental system as genus while retaining the broader deep-subsurface system parent. Shale remains in the definition as host material; remove the authored geological-body exact synonym.

### Live-cell gas response and source context

graph: supported. Targets: habitatmech:GOLD.2e9692d86d.

One provenance edge and one assay response are supported. Reservoir, extracted fluid and culture remain distinct; reuse supplies no independent experiment.

### Measurement and mediator limits

evidence: supported. Targets: habitatmech:GOLD.2e9692d86d.

The endpoint is incompletely trapped gaseous sulfide, not total sulfide flux, field corrosion or causal gene action. The figure was not visually read; no exact n or effect size is invented.

### Citation pairing and source units

provenance: concern. Targets: habitatmech:GOLD.2e9692d86d.

The unsupported PMID pairing is withdrawn while the verified DOI remains. Vocabulary nodes, separate triad samples and one study are not summed or used as causal evidence.

### Private proposal awaits acceptance

completeness: concern. Targets: habitatmech:GOLD.2e9692d86d.

Actual graph event, session histories, canonical review save and maintained acceptance are outstanding.

## Findings

### F1: Supported culture response is not maintained

minor / open / confirmed; issue key: shale-gas-booker2017-scoped-graph-missing.

The bounded three-node/two-edge graph remains private.

### F2: Reservoir definition mixes system, rock and nonessential practices

major / open / confirmed; issue key: shale-gas-system-material-definition-scope.

The rock genus and geological-body exact alias conflict with the environmental-system owner, while hydraulic access and specific guild occupancy are not general defining requirements.

### F3: Stored citation pairing is unsupported

minor / open / confirmed; issue key: shale-gas-daly2016-pmid-pairing.

The decision and definition notes pair the verified Daly DOI with a PMID unsupported by the inspected publisher bibliography.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed shale-gas graph and two input repairs after preceding batch acceptance.

- Refresh exact inputs and finding heads; preserve the review Git base and save the native scientific assessment.
- Apply the overlay and exact decision/definition row replacements. Preserve identifier, label, category, raw provenance, independent deep-subsurface parent and native REVIEWED derivation.
- Append one actual graph event and three native histories: overlay CREATE, decision EDIT and definition EDIT, with truthful source access and check outcomes.
- Validate overlays, force and read the whole canary, regenerate and inspect the full corpus, render products, and pass evidence, ontology-label, reproduction and fresh full QC gates.
- Keep the produced-fluid/isolate scope, heat-killed comparator, incomplete gas recovery, replication uncertainty and shared-experiment accounting. Do not promote field effects or protein causation.
- Commit accepted work and save an applied follow-up before resolving F1-F3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/shale_gas_reservoir.yaml; Whole maintained record and exact decision/definition rows | supports | Minted UNGROUNDED/REVIEWED habitat currently has shale and deep-terrestrial-system parents, a geological-body alias, and a definition requiring extraction practice and guild occupancy. No graph is present. |
| E2 | https://journals.asm.org/doi/10.1128/mspheredirect.00257-17; Original sampling, isolation, gas-assay Methods; Results/Figure3A caption and Discussion | supports | Earlier original reading establishes a produced-fluid-derived isolate and more trapped gaseous H2S from live than heat-killed cultures. Current publisher context and Discussion were reread. Both arms contain thiosulfate; no isolated substrate-addition effect follows. |
| E3 | .temp/soil-causal-20261210/flowback-booker2017-private/source-reading.json; Preserved earlier original Methods/Results reading and access receipts | supports | Gas assay uses 1 mM thiosulfate without cysteine-HCl, 40 C in darkness for ten days. Incomplete trapping and differing Methods/caption replicate descriptions are retained. Figure pixels were not read. This source is already used for other habitat placements. |
| E4 | data/raw/ontology_terms.tsv; Exact ENVO:00002056 shale and ENVO:01000254 environmental system rows, plus whole deep-subsurface parent | supports | Shale is fine-grained sedimentary rock. The proposed reservoir owner denotes the system within gas-bearing shale, rather than the rock material alone; the existing deep-terrestrial-subsurface system remains strictly broader. |
| E5 | .temp/soil-causal-20261210/shale-gas-private/exact-context.json; All exact owner/source rows; hidden/ignored-inclusive search across four native trees | supports | Two GOLD node IDs have zero frozen organism/sample counts. Separate triads report29 samples in one study; these are not substituted as source assertions or identity. No literal owner matches in the four named review/history/overlay/research trees. |
| E6 | .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/source-reading-followup.json; Original Booker bibliography and earlier Daly publisher identity inspection | supports | The Daly DOI is verified context. Booker bibliography links that title to PMID27595198; primary PubMed content is not verified. Withdraw the stored PMID27642859 pairing without assigning a guessed identity to it. |
| E7 | .temp/soil-causal-20261210/shale-gas-projection-proof.json; Complete-corpus private projection and actual three validation logs | supports | Only this owner changes: graph, definition, genus, authored exact alias and derived history. All3217 other complete concepts are unchanged; identity, category, source attestation and native status derivation are preserved. |
| E8 | .temp/soil-causal-20261210/shale-gas-proposal-reading.json; Whole current/projection, candidate, exact two rows and generated diff | supports | Separate same-agent content assessment supports the system genus and limited assay placement. All findings remain open until maintained application and acceptance. |
| E9 | .temp/soil-causal-20261210/shale-gas-source-reading.json; Current rereading extent, reused evidence and failed acquisition | supports | Current Methods open failed; details are explicitly reused from the earlier original reading. First Europe PMC original-file request timed out. No original file was acquired, registered or shared, and failed library calls were not repeated. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or comprehensive mechanism coverage.
- Methods details are reused from the preserved earlier original reading. Current publisher context and Discussion were reread; a later Methods open failed and part of the Results tool output was truncated.
- No figure-pixel, supplement/raw-data or active taxon/sequence verification. The source reports differing replicate descriptions; no exact n or numerical effect is adopted.
- This is the same experiment used for the flowback proposal and cited by another reservoir graph, not independent replication or review of those other graphs.
- No acquired original file, registration or shared copy. The new Europe PMC request timed out; earlier generic library failures were not retried.
- No maintained application, actual event/history or canonical review save while preceding full QC holds the tree fixed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T171040Z-shale-gas-system-and-isolate-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Shale gas reservoir: environmental-system definition and bounded isolate response'
started_at: '2026-12-13T17:09:07.615158Z'
finished_at: '2026-12-13T17:10:40.958917Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of current/projected content
    and exact owner inputs, with earlier original Methods reading reused and current
    publisher context reread. Not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/deep_subsurface.yaml
    sha256: 5c6d83b25b6e719b59df00fd8e5e5444c711ebcb9651ba3261af4782495f33e4
    role: context
  - path: data/habitats/terrestrial/shale_gas_reservoir.yaml
    sha256: 917ddc6a45c63e98b5c0ac8e662ef974bc5e5035698d2c14b129b4f9281fe9f5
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.2e9692d86d
  path: data/habitats/terrestrial/shale_gas_reservoir.yaml
  label: shale gas reservoir
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shale_gas_reservoir.yaml
    role: Maintained target input
summary: A private graph scopes the live-versus-heat-killed gas-assay response of
  a produced-fluid-derived culture to a shale-reservoir example. Two input edits distinguish
  the environmental system from its host rock, remove nonessential defining claims
  and an authored geological-body alias, and withdraw an unsupported citation pairing.
  Application and acceptance remain.
scope:
  description: One minted deep shale-gas reservoir habitat, native input rows and
    one produced-fluid-derived laboratory experiment.
  selection: GOLD.2e9692d86d from the expanded terrestrial graphless queue.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2e9692d86d
  exclusions:
  - target: All shale reservoirs and field corrosion rates
    reason: One fractured Utica example and a laboratory culture do not establish
      universal processes.
  - target: Other shale-carbon graph claims and exact genes/proteins
    reason: This source reuse does not review or adopt other graphs or verify active
      sequence identities.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/shale_gas_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  summary: Actual private validation; log SHA256 798d49d12a1dd83bcaa57a69f83d1615c2c26a1b34b3a9f114cf8a69d5d3946e.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/shale-gas-private/shale_gas_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  summary: Actual private validation; log SHA256 07aa44b29b089f700b53ef4b0d683461c1a5c6de73739f23c89c9be97de205c0.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/shale-gas-private/projection-shale_gas_reservoir.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  summary: Actual private validation; log SHA256 af5e66e752eb9b6a3ac88c9523e2e5b382dad12cd4f8f50731f4190b22d5489b.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  summary: Actual graph event, native histories, forced canary, full generation, rendering,
    ontology and fresh QC remain. Running QC concerns the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/shale_gas_reservoir.yaml
  locator: Whole maintained record and exact decision/definition rows
  summary: Minted UNGROUNDED/REVIEWED habitat currently has shale and deep-terrestrial-system
    parents, a geological-body alias, and a definition requiring extraction practice
    and guild occupancy. No graph is present.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: 917ddc6a45c63e98b5c0ac8e662ef974bc5e5035698d2c14b129b4f9281fe9f5
- evidence_id: E2
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/mspheredirect.00257-17
  locator: Original sampling, isolation, gas-assay Methods; Results/Figure3A caption
    and Discussion
  summary: Earlier original reading establishes a produced-fluid-derived isolate and
    more trapped gaseous H2S from live than heat-killed cultures. Current publisher
    context and Discussion were reread. Both arms contain thiosulfate; no isolated
    substrate-addition effect follows.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/flowback-booker2017-private/source-reading.json
  locator: Preserved earlier original Methods/Results reading and access receipts
  summary: Gas assay uses 1 mM thiosulfate without cysteine-HCl, 40 C in darkness
    for ten days. Incomplete trapping and differing Methods/caption replicate descriptions
    are retained. Figure pixels were not read. This source is already used for other
    habitat placements.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: ff0e570832c4ffee1e316d2eca1e3e464c8aa981769108212c947daf46e41089
- evidence_id: E4
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Exact ENVO:00002056 shale and ENVO:01000254 environmental system rows,
    plus whole deep-subsurface parent
  summary: Shale is fine-grained sedimentary rock. The proposed reservoir owner denotes
    the system within gas-bearing shale, rather than the rock material alone; the
    existing deep-terrestrial-subsurface system remains strictly broader.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/shale-gas-private/exact-context.json
  locator: All exact owner/source rows; hidden/ignored-inclusive search across four
    native trees
  summary: Two GOLD node IDs have zero frozen organism/sample counts. Separate triads
    report29 samples in one study; these are not substituted as source assertions
    or identity. No literal owner matches in the four named review/history/overlay/research
    trees.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: 81a9ec456b000752d181d7bc9a1eb576d7cd36f78befb27552dd9154e8508a68
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/source-reading-followup.json
  locator: Original Booker bibliography and earlier Daly publisher identity inspection
  summary: The Daly DOI is verified context. Booker bibliography links that title
    to PMID27595198; primary PubMed content is not verified. Withdraw the stored PMID27642859
    pairing without assigning a guessed identity to it.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: f11cf63914955ab009189099c67eafcee2bd5259ecca231980d86e592f94b332
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/shale-gas-projection-proof.json
  locator: Complete-corpus private projection and actual three validation logs
  summary: 'Only this owner changes: graph, definition, genus, authored exact alias
    and derived history. All3217 other complete concepts are unchanged; identity,
    category, source attestation and native status derivation are preserved.'
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: 3fd9100789b635adb6a6bd3f758c95f95d6e11ecda4407e932949856cc26ae3d
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/shale-gas-proposal-reading.json
  locator: Whole current/projection, candidate, exact two rows and generated diff
  summary: Separate same-agent content assessment supports the system genus and limited
    assay placement. All findings remain open until maintained application and acceptance.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: be8db808daffd4d1ecac1833361e515b9f00b7a6760ee794aeeae697e9bcb6aa
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/shale-gas-source-reading.json
  locator: Current rereading extent, reused evidence and failed acquisition
  summary: Current Methods open failed; details are explicitly reused from the earlier
    original reading. First Europe PMC original-file request timed out. No original
    file was acquired, registered or shared, and failed library calls were not repeated.
  accessed_at: '2026-12-13T17:10:40.958917Z'
  support: supports
  snapshot_sha256: 2948d32489f786db80200e3310c069bbcdd789124e9303003650284b56709c8d
assessments:
- assessment_id: A1
  area: identity
  topic: Gas-bearing shale environmental system
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E7
  summary: Preserve the minted habitat and terrestrial category. The natural setting
    remains intelligible before hydraulic access and without requiring every named
    metabolic guild.
- assessment_id: A2
  area: grounding
  topic: Rock material and geological-body alias
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E1
  - E4
  - E7
  summary: Use environmental system as genus while retaining the broader deep-subsurface
    system parent. Shale remains in the definition as host material; remove the authored
    geological-body exact synonym.
- assessment_id: A3
  area: graph
  topic: Live-cell gas response and source context
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E2
  - E3
  - E7
  - E9
  summary: One provenance edge and one assay response are supported. Reservoir, extracted
    fluid and culture remain distinct; reuse supplies no independent experiment.
- assessment_id: A4
  area: evidence
  topic: Measurement and mediator limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E2
  - E3
  - E9
  summary: The endpoint is incompletely trapped gaseous sulfide, not total sulfide
    flux, field corrosion or causal gene action. The figure was not visually read;
    no exact n or effect size is invented.
- assessment_id: A5
  area: provenance
  topic: Citation pairing and source units
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E5
  - E6
  - E7
  summary: The unsupported PMID pairing is withdrawn while the verified DOI remains.
    Vocabulary nodes, separate triad samples and one study are not summed or used
    as causal evidence.
- assessment_id: A6
  area: completeness
  topic: Private proposal awaits acceptance
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  evidence_ids:
  - E7
  - E8
  - E9
  summary: Actual graph event, session histories, canonical review save and maintained
    acceptance are outstanding.
findings:
- finding_id: F1
  issue_key: shale-gas-booker2017-scoped-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported culture response is not maintained
  description: The bounded three-node/two-edge graph remains private.
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shale_gas_reservoir.yaml
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The system/material and defining-scope inconsistency is major.
    The bounded graph gap and unsupported extra citation pairing are minor; private
    validation does not resolve maintained findings.
- finding_id: F2
  issue_key: shale-gas-system-material-definition-scope
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Reservoir definition mixes system, rock and nonessential practices
  description: The rock genus and geological-body exact alias conflict with the environmental-system
    owner, while hydraulic access and specific guild occupancy are not general defining
    requirements.
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  field_paths:
  - definition
  - parent_habitats
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E4
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The system/material and defining-scope inconsistency is major.
    The bounded graph gap and unsupported extra citation pairing are minor; private
    validation does not resolve maintained findings.
- finding_id: F3
  issue_key: shale-gas-daly2016-pmid-pairing
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Stored citation pairing is unsupported
  description: The decision and definition notes pair the verified Daly DOI with a
    PMID unsupported by the inspected publisher bibliography.
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The system/material and defining-scope inconsistency is major.
    The bounded graph gap and unsupported extra citation pairing are minor; private
    validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the reviewed shale-gas graph and two input repairs after preceding
    batch acceptance.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - habitatmech:GOLD.2e9692d86d
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/shale_gas_reservoir.yaml
    role: Maintained target input
  generator: Native maintained-input loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh exact inputs and finding heads; preserve the review Git base and save
    the native scientific assessment.
  - Apply the overlay and exact decision/definition row replacements. Preserve identifier,
    label, category, raw provenance, independent deep-subsurface parent and native
    REVIEWED derivation.
  - 'Append one actual graph event and three native histories: overlay CREATE, decision
    EDIT and definition EDIT, with truthful source access and check outcomes.'
  - Validate overlays, force and read the whole canary, regenerate and inspect the
    full corpus, render products, and pass evidence, ontology-label, reproduction
    and fresh full QC gates.
  - Keep the produced-fluid/isolate scope, heat-killed comparator, incomplete gas
    recovery, replication uncertainty and shared-experiment accounting. Do not promote
    field effects or protein causation.
  - Commit accepted work and save an applied follow-up before resolving F1-F3.
limitations:
- Same-agent partial review, not independent peer review or comprehensive mechanism
  coverage.
- Methods details are reused from the preserved earlier original reading. Current
  publisher context and Discussion were reread; a later Methods open failed and part
  of the Results tool output was truncated.
- No figure-pixel, supplement/raw-data or active taxon/sequence verification. The
  source reports differing replicate descriptions; no exact n or numerical effect
  is adopted.
- This is the same experiment used for the flowback proposal and cited by another
  reservoir graph, not independent replication or review of those other graphs.
- No acquired original file, registration or shared copy. The new Europe PMC request
  timed out; earlier generic library failures were not retried.
- No maintained application, actual event/history or canonical review save while preceding
  full QC holds the tree fixed.
links:
- .temp/soil-causal-20261210/shale-gas-projection-proof.json
- .temp/soil-causal-20261210/shale-gas-proposal-reading.json
- https://doi.org/10.1128/mSphereDirect.00257-17
```
