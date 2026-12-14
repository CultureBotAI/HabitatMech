# Shale gas flowback and produced fluid: gas assay and metadata proposal

- Review: 20261213T133429Z-shale-fluid-gas-assay-and-metadata-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T13:29:29.614654Z
- Finished UTC: 2026-12-13T13:34:29.675474Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph supplies one measured isolate-culture response. Three table changes remove a context parent, withdraw an unsupported citation pairing and remove a narrower authored exact alias. None is applied.

## Scope And Provenance

One fluid record, its native identity/provenance, a produced-fluid-derived culture experiment and three exact input changes.

Selection: habitatmech:GOLD.d96dd38f86 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8793f10dd3a3e1d53f2039c989e20e4657995d59.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.d96dd38f86 | data/habitats/terrestrial/flow_back_produced_fluids.yaml | generated | shale gas flowback and produced fluid |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: overlay | passed | True | habitatmech:GOLD.d96dd38f86 | Actual exit zero; retained log SHA256 d4b050c3e2e117da323eed01608a3e5337aa97eb7bd22bf613b3de55df2e7f6a. The maintained current-record check is reused only for the same unchanged hash. |
| Focused native validation: projection-strict | passed | True | habitatmech:GOLD.d96dd38f86 | Actual exit zero; retained log SHA256 330d8c8603bd052b7aa12184553affcd6a755b731c2c346fd75d80d229c0e0a3. The maintained current-record check is reused only for the same unchanged hash. |
| Focused native validation: current-strict | passed | True | habitatmech:GOLD.d96dd38f86 | Actual exit zero; retained log SHA256 5d9c2c970332e8db5b9b76dbf2c42bb250f92f4b569b6b162ca5c4f3843214c8. The maintained current-record check is reused only for the same unchanged hash. |
| Maintained application and acceptance | unavailable | True | habitatmech:GOLD.d96dd38f86 | Actual graph event, session histories, forced canary, full regeneration, product/ontology checks and full QC remain outstanding. |

## Scientific And Domain Assessments

### Returned fluid and sampled produced-fluid example

identity: supported. Targets: habitatmech:GOLD.d96dd38f86.

Keep the broader fluid class distinct from the geological reservoir, input fluid and derived culture. The publication sampling supports a produced-fluid example within that class; no historical GOLD specimen identity is inferred.

### Viability comparison and measured gas endpoint

graph: supported. Targets: habitatmech:GOLD.d96dd38f86.

Both live and heat-killed cultures receive thiosulfate. The graph represents their gas-phase contrast, not a thiosulfate-addition effect or total sulfide flux. Context and response edges remain distinct.

### Mediator and replication limits

evidence: supported. Targets: habitatmech:GOLD.d96dd38f86.

Culture purity checks do not supply a currently verified active taxon identifier. Proteomic abundance and field gene associations are not causal enzyme perturbations. No exact sequence or protein exemplar, field corrosion response or broad sulfidogenesis claim is authored.

### Reservoir context is not a fluid superclass

consistency: concern. Targets: habitatmech:GOLD.d96dd38f86.

The GOLD geological-reservoir parent is contextual. The exact exclusion preserves the waste-water genus, source attestation and independent curated identity.

### Citation pairing

provenance: concern. Targets: habitatmech:GOLD.d96dd38f86.

The stored PMID/DOI pairing is unsupported by the inspected publisher evidence. The proposal preserves the verified DOI and records withdrawal of the unverified pairing, without assigning a guessed identity to the PMID.

### Narrow authored alias

nomenclature: concern. Targets: habitatmech:GOLD.d96dd38f86.

Shale gas flowback fluid denotes only part of the maintained flowback-and-produced-fluid class. Remove it from the authored exact-synonym list while preserving the combined source label. The existing imported-annotation guard is unchanged.

### Counts, context triads and status

provenance: supported. Targets: habitatmech:GOLD.d96dd38f86.

Preserve the vocabulary provenance and ITEM decision. Do not sum vocabulary nodes, organism assertions, BioSamples, triad reports or study paths. Context triads are not promoted to identity or mechanism evidence. Native REVIEWED remains an input state, not scientific completion.

### Same experiment across habitat placements

scope: supported. Targets: habitatmech:GOLD.d96dd38f86.

The selected study is already cited by the shale-carbon-reservoir graph, which was not comprehensively reviewed here. This proposal adds no independent experiment and does not adopt that graph’s other claims.

### Private proposal is not maintained acceptance

completeness: concern. Targets: habitatmech:GOLD.d96dd38f86.

The maintained record still lacks the graph and all three input repairs. Private validation cannot resolve these findings; actual native application and required acceptance remain necessary.

## Findings

### F1: Supported isolate response is not maintained

minor / open / confirmed; issue key: shale-fluid-booker2017-graph-missing.

The reviewed three-node/two-edge graph remains private.

### F2: Geological reservoir is a contextual parent

major / open / confirmed; issue key: shale-fluid-reservoir-context-parent.

The fluid record currently treats its geological source formation as a broader habitat class.

### F3: Stored citation pairing needs withdrawal

minor / open / confirmed; issue key: shale-fluid-daly2016-pmid-pairing.

Decision and definition notes pair a verified Daly DOI with a PMID not supported by the inspected publisher references.

### F4: An authored alias is narrower than the record

minor / open / confirmed; issue key: shale-fluid-narrow-exact-alias.

The exact alias shale gas flowback fluid omits the produced-fluid portion of the defined class.

## Recommended Actions And Acceptance Checks

### R1

After frozen53 acceptance, apply the reviewed overlay and three exact table changes.

- Refresh owner hashes and current finding heads; save the scientific review against its verified Git base before applying.
- Append one actual ADD_CAUSAL_GRAPH event and four native histories with exact slug flow_back_produced_fluids: overlay CREATE and three table EDIT events.
- Preserve identity, definition, source attestation, native lifecycle and all unrelated table bytes; remove only the authored narrower alias and exact context-parent contribution.
- Keep the verified DOI and explicit citation withdrawal; do not substitute an uninspected PMID record or copy the laboratory response into other owners automatically.
- Validate overlays, force and read the whole canary, regenerate without pruning, inspect complete record/site differences, and run required evidence, ontology, corpus, product and full QC checks.
- Commit accepted work and save an applied follow-up before resolving F1-F4. Retain the assay, replication, taxonomy and raw-data limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/flow_back_produced_fluids.yaml; Complete maintained YAML | supports | Minted UNGROUNDED/REVIEWED fluid class with a curated definition, two exact aliases, two parents and one GOLD attestation. No causal graph, characteristic taxa or measured parameters. |
| E2 | .temp/soil-causal-20261210/flowback-booker2017-native-context.json; All ten selected rows across twelve native tables and matching archive target lists | supports | One GOLD vocabulary node has zero frozen organism assertions; a separate table reports12 BioSamples. Three source triad rows and one study spanning two paths are not independent evidence of identity or the selected experiment. The reviewed source decision and definition are item-level inputs. |
| E3 | https://journals.asm.org/doi/10.1128/mspheredirect.00257-17; Results, Figure3 caption, Discussion and fluid/isolation/sulfide Methods | supports | The source supplies a produced-fluid-derived culture and a live-versus-heat-killed comparison in thiosulfate-containing medium. The captured gas endpoint and experimental conditions are explicit. |
| E4 | .temp/soil-causal-20261210/flowback-booker2017-private/source-reading.json; Primary inspection and library attempt receipts | supports | The gas assay differs from the growth/proteomics experiments. The trapped gas is incompletely recovered, and Methods/caption replicate descriptions differ. No exact n, numerical effect, raw-data reanalysis or gene-specific mediator is adopted. |
| E5 | https://www.nature.com/articles/nmicrobiol2016146; Title, abstract, introduction and produced-fluid description | supports | The publisher identifies Daly et al.2016 and DOI10.1038/nmicrobiol.2016.146 and describes returned produced fluids. This is identity context, not an additional experimentally established graph response. |
| E6 | https://journals.asm.org/doi/10.1128/mspheredirect.00257-17; Reference3 and its DOI/PubMed hyperlinks | supports | The bibliography links the Daly title to DOI10.1038/nmicrobiol.2016.146 and PMID27595198. Primary PubMed content was unavailable; the stored PMID27642859 was not resolved or assigned an alternate title. |
| E7 | .temp/soil-causal-20261210/flowback-booker2017-projection-proof-v2.json; Whole candidate, projection, diff and all three table changes | supports | Native overlay and projection checks pass; the unchanged maintained record also passed. All3217 other complete concepts match. New graph, history, parent and synonym fields are the only projected differences. |
| E8 | .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/source-reading-followup.json; Citation/alias ownership and graph label follow-up | supports | Both source-note repairs retain the verified DOI. The narrower curated exact alias is removed through its authoritative definition row. The graph habitat node uses the full native owner label and scopes the produced-fluid example explicitly. |

## Limits And Additional Notes

- Same-agent partial review; no independent peer review or exhaustive mechanism, taxonomy or field-process assessment.
- Whole current record, v2 candidate/projection/diff/capture, all ten selected native rows and complete three table changes were read. Hidden/ignored-inclusive archive search found only incidental formation-fluid targets, not an exact owner review.
- Original publisher text and relevant captions were read; figure pixels, supplements and raw data were not inspected. The image URL alone did not establish visual inspection.
- Methods and Figure3 caption differ in replicate descriptions. No exact n, effect-size digitization, growth advantage, full sulfide balance or field corrosion rate is inferred.
- The source describes WG8, but no current taxon identity or sequence accession was independently verified. No protein node or gene-specific causal claim is added.
- Daly2016 was read only for identity and source context. The publisher bibliography corroborates its DOI and PubMed link; primary PubMed content remains unavailable. Other citation-bearing owners remain outside this assessment.
- Exact DOI library lists were empty and gets ended1 with generic refusal/failure messages. No source file was acquired, registered or published; no authentication, rights or auto-review diagnosis is inferred. No lookup retry was made.
- An initial private table editor stopped on a blank-line indexing assumption before projection. The corrected version preserves all unrelated bytes and passed native checks; no maintained inputs were affected.
- No canonical save, maintained mutation, actual graph event, session history, commit or applied acceptance has occurred. All four findings remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T133429Z-shale-fluid-gas-assay-and-metadata-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Shale gas flowback and produced fluid: gas assay and metadata proposal'
started_at: '2026-12-13T13:29:29.614654Z'
finished_at: '2026-12-13T13:34:29.675474Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent review of the complete record, selected
    native source rows, original publisher evidence and full private candidate/projection/diff.
    No independent peer review.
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
  - path: data/habitats/terrestrial/flow_back_produced_fluids.yaml
    sha256: 65ef13f4822cceb448191b75e7aebd2b5903ce895935c0423c662a2aef14ef04
    role: target
  - path: data/habitats/terrestrial/shale_gas_reservoir.yaml
    sha256: 917ddc6a45c63e98b5c0ac8e662ef974bc5e5035698d2c14b129b4f9281fe9f5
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
  - path: src/habitatmech/curate/definitions.py
    sha256: decd02eea029e884ab1a8bbb51dd870edb5544906b3ddd39598147b27ce572c9
    role: context
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.d96dd38f86
  path: data/habitats/terrestrial/flow_back_produced_fluids.yaml
  label: shale gas flowback and produced fluid
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/flow_back_produced_fluids.yaml
    role: Proposed native overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Existing decision citation under investigation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing definition and aliases
summary: A private graph supplies one measured isolate-culture response. Three table
  changes remove a context parent, withdraw an unsupported citation pairing and remove
  a narrower authored exact alias. None is applied.
scope:
  description: One fluid record, its native identity/provenance, a produced-fluid-derived
    culture experiment and three exact input changes.
  selection: habitatmech:GOLD.d96dd38f86 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.d96dd38f86
  exclusions:
  - target: All shale records, field causal mediation and exhaustive mechanism coverage
    reason: The experiment supports a bounded culture response; the other citation-bearing
      owners remain separate leads.
checks:
- check_id: C1
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/flow_back_produced_fluids.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  summary: Actual exit zero; retained log SHA256 d4b050c3e2e117da323eed01608a3e5337aa97eb7bd22bf613b3de55df2e7f6a.
    The maintained current-record check is reused only for the same unchanged hash.
- check_id: C2
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/projection-flowback.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  summary: Actual exit zero; retained log SHA256 330d8c8603bd052b7aa12184553affcd6a755b731c2c346fd75d80d229c0e0a3.
    The maintained current-record check is reused only for the same unchanged hash.
- check_id: C3
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/flow_back_produced_fluids.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  summary: Actual exit zero; retained log SHA256 5d9c2c970332e8db5b9b76dbf2c42bb250f92f4b569b6b162ca5c4f3843214c8.
    The maintained current-record check is reused only for the same unchanged hash.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  summary: Actual graph event, session histories, forced canary, full regeneration,
    product/ontology checks and full QC remain outstanding.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/flow_back_produced_fluids.yaml
  locator: Complete maintained YAML
  summary: Minted UNGROUNDED/REVIEWED fluid class with a curated definition, two exact
    aliases, two parents and one GOLD attestation. No causal graph, characteristic
    taxa or measured parameters.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
  snapshot_sha256: 65ef13f4822cceb448191b75e7aebd2b5903ce895935c0423c662a2aef14ef04
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/flowback-booker2017-native-context.json
  locator: All ten selected rows across twelve native tables and matching archive
    target lists
  summary: One GOLD vocabulary node has zero frozen organism assertions; a separate
    table reports12 BioSamples. Three source triad rows and one study spanning two
    paths are not independent evidence of identity or the selected experiment. The
    reviewed source decision and definition are item-level inputs.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
  snapshot_sha256: c968be4b1283ed4c69f1fb859af712674a8e8a877e7a9febea1b1ff99298943f
- evidence_id: E3
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/mspheredirect.00257-17
  locator: Results, Figure3 caption, Discussion and fluid/isolation/sulfide Methods
  summary: The source supplies a produced-fluid-derived culture and a live-versus-heat-killed
    comparison in thiosulfate-containing medium. The captured gas endpoint and experimental
    conditions are explicit.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/flowback-booker2017-private/source-reading.json
  locator: Primary inspection and library attempt receipts
  summary: The gas assay differs from the growth/proteomics experiments. The trapped
    gas is incompletely recovered, and Methods/caption replicate descriptions differ.
    No exact n, numerical effect, raw-data reanalysis or gene-specific mediator is
    adopted.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
  snapshot_sha256: ff0e570832c4ffee1e316d2eca1e3e464c8aa981769108212c947daf46e41089
- evidence_id: E5
  kind: primary_source
  reference: https://www.nature.com/articles/nmicrobiol2016146
  locator: Title, abstract, introduction and produced-fluid description
  summary: The publisher identifies Daly et al.2016 and DOI10.1038/nmicrobiol.2016.146
    and describes returned produced fluids. This is identity context, not an additional
    experimentally established graph response.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://journals.asm.org/doi/10.1128/mspheredirect.00257-17
  locator: Reference3 and its DOI/PubMed hyperlinks
  summary: The bibliography links the Daly title to DOI10.1038/nmicrobiol.2016.146
    and PMID27595198. Primary PubMed content was unavailable; the stored PMID27642859
    was not resolved or assigned an alternate title.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/flowback-booker2017-projection-proof-v2.json
  locator: Whole candidate, projection, diff and all three table changes
  summary: Native overlay and projection checks pass; the unchanged maintained record
    also passed. All3217 other complete concepts match. New graph, history, parent
    and synonym fields are the only projected differences.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
  snapshot_sha256: 952a5d5aa6a9fd30f0ef426b15a75a1328a65e297c8154a675d457b7dd8093de
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/flowback-booker2017-private-v2-rows/source-reading-followup.json
  locator: Citation/alias ownership and graph label follow-up
  summary: Both source-note repairs retain the verified DOI. The narrower curated
    exact alias is removed through its authoritative definition row. The graph habitat
    node uses the full native owner label and scopes the produced-fluid example explicitly.
  accessed_at: '2026-12-13T13:34:29.675474Z'
  support: supports
  snapshot_sha256: f11cf63914955ab009189099c67eafcee2bd5259ecca231980d86e592f94b332
assessments:
- assessment_id: A1
  area: identity
  topic: Returned fluid and sampled produced-fluid example
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  - E8
  summary: Keep the broader fluid class distinct from the geological reservoir, input
    fluid and derived culture. The publication sampling supports a produced-fluid
    example within that class; no historical GOLD specimen identity is inferred.
- assessment_id: A2
  area: graph
  topic: Viability comparison and measured gas endpoint
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E3
  - E4
  - E7
  summary: Both live and heat-killed cultures receive thiosulfate. The graph represents
    their gas-phase contrast, not a thiosulfate-addition effect or total sulfide flux.
    Context and response edges remain distinct.
- assessment_id: A3
  area: evidence
  topic: Mediator and replication limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E3
  - E4
  summary: Culture purity checks do not supply a currently verified active taxon identifier.
    Proteomic abundance and field gene associations are not causal enzyme perturbations.
    No exact sequence or protein exemplar, field corrosion response or broad sulfidogenesis
    claim is authored.
- assessment_id: A4
  area: consistency
  topic: Reservoir context is not a fluid superclass
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: The GOLD geological-reservoir parent is contextual. The exact exclusion
    preserves the waste-water genus, source attestation and independent curated identity.
- assessment_id: A5
  area: provenance
  topic: Citation pairing
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E8
  summary: The stored PMID/DOI pairing is unsupported by the inspected publisher evidence.
    The proposal preserves the verified DOI and records withdrawal of the unverified
    pairing, without assigning a guessed identity to the PMID.
- assessment_id: A6
  area: nomenclature
  topic: Narrow authored alias
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E2
  - E5
  - E8
  summary: Shale gas flowback fluid denotes only part of the maintained flowback-and-produced-fluid
    class. Remove it from the authored exact-synonym list while preserving the combined
    source label. The existing imported-annotation guard is unchanged.
- assessment_id: A7
  area: provenance
  topic: Counts, context triads and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Preserve the vocabulary provenance and ITEM decision. Do not sum vocabulary
    nodes, organism assertions, BioSamples, triad reports or study paths. Context
    triads are not promoted to identity or mechanism evidence. Native REVIEWED remains
    an input state, not scientific completion.
- assessment_id: A8
  area: scope
  topic: Same experiment across habitat placements
  outcome: supported
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E3
  - E4
  - E7
  summary: The selected study is already cited by the shale-carbon-reservoir graph,
    which was not comprehensively reviewed here. This proposal adds no independent
    experiment and does not adopt that graph’s other claims.
- assessment_id: A9
  area: completeness
  topic: Private proposal is not maintained acceptance
  outcome: concern
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  evidence_ids:
  - E1
  - E7
  summary: The maintained record still lacks the graph and all three input repairs.
    Private validation cannot resolve these findings; actual native application and
    required acceptance remain necessary.
findings:
- finding_id: F1
  issue_key: shale-fluid-booker2017-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported isolate response is not maintained
  description: The reviewed three-node/two-edge graph remains private.
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/flow_back_produced_fluids.yaml
    role: Proposed native overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped maintained defects remain open; the private proposal
    does not establish applied resolution.
- finding_id: F2
  issue_key: shale-fluid-reservoir-context-parent
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Geological reservoir is a contextual parent
  description: The fluid record currently treats its geological source formation as
    a broader habitat class.
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped maintained defects remain open; the private proposal
    does not establish applied resolution.
- finding_id: F3
  issue_key: shale-fluid-daly2016-pmid-pairing
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: Stored citation pairing needs withdrawal
  description: Decision and definition notes pair a verified Daly DOI with a PMID
    not supported by the inspected publisher references.
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  field_paths:
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Existing decision citation under investigation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing definition and aliases
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped maintained defects remain open; the private proposal
    does not establish applied resolution.
- finding_id: F4
  issue_key: shale-fluid-narrow-exact-alias
  category: nomenclature
  severity: minor
  status: open
  certainty: confirmed
  title: An authored alias is narrower than the record
  description: The exact alias shale gas flowback fluid omits the produced-fluid portion
    of the defined class.
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E5
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing definition and aliases
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Scoped maintained defects remain open; the private proposal
    does not establish applied resolution.
actions:
- action_id: R1
  description: After frozen53 acceptance, apply the reviewed overlay and three exact
    table changes.
  finding_ids:
  - F1
  - F2
  - F3
  - F4
  target_ids:
  - habitatmech:GOLD.d96dd38f86
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/flow_back_produced_fluids.yaml
    role: Proposed native overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Existing decision citation under investigation
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing definition and aliases
  generator: Native overlay, decision, definition and parent-exclusion loaders; seeder
    and write_validated_habitat
  acceptance_checks:
  - Refresh owner hashes and current finding heads; save the scientific review against
    its verified Git base before applying.
  - 'Append one actual ADD_CAUSAL_GRAPH event and four native histories with exact
    slug flow_back_produced_fluids: overlay CREATE and three table EDIT events.'
  - Preserve identity, definition, source attestation, native lifecycle and all unrelated
    table bytes; remove only the authored narrower alias and exact context-parent
    contribution.
  - Keep the verified DOI and explicit citation withdrawal; do not substitute an uninspected
    PMID record or copy the laboratory response into other owners automatically.
  - Validate overlays, force and read the whole canary, regenerate without pruning,
    inspect complete record/site differences, and run required evidence, ontology,
    corpus, product and full QC checks.
  - Commit accepted work and save an applied follow-up before resolving F1-F4. Retain
    the assay, replication, taxonomy and raw-data limitations.
limitations:
- Same-agent partial review; no independent peer review or exhaustive mechanism, taxonomy
  or field-process assessment.
- Whole current record, v2 candidate/projection/diff/capture, all ten selected native
  rows and complete three table changes were read. Hidden/ignored-inclusive archive
  search found only incidental formation-fluid targets, not an exact owner review.
- Original publisher text and relevant captions were read; figure pixels, supplements
  and raw data were not inspected. The image URL alone did not establish visual inspection.
- Methods and Figure3 caption differ in replicate descriptions. No exact n, effect-size
  digitization, growth advantage, full sulfide balance or field corrosion rate is
  inferred.
- The source describes WG8, but no current taxon identity or sequence accession was
  independently verified. No protein node or gene-specific causal claim is added.
- Daly2016 was read only for identity and source context. The publisher bibliography
  corroborates its DOI and PubMed link; primary PubMed content remains unavailable.
  Other citation-bearing owners remain outside this assessment.
- Exact DOI library lists were empty and gets ended1 with generic refusal/failure
  messages. No source file was acquired, registered or published; no authentication,
  rights or auto-review diagnosis is inferred. No lookup retry was made.
- An initial private table editor stopped on a blank-line indexing assumption before
  projection. The corrected version preserves all unrelated bytes and passed native
  checks; no maintained inputs were affected.
- No canonical save, maintained mutation, actual graph event, session history, commit
  or applied acceptance has occurred. All four findings remain open.
links:
- https://journals.asm.org/doi/10.1128/mspheredirect.00257-17
- https://doi.org/10.1038/nmicrobiol.2016.146
- .temp/soil-causal-20261210/flowback-booker2017-projection-proof-v2.json
- .temp/soil-causal-20261210/flowback-booker2017-proposal-v2-reading.json
```
