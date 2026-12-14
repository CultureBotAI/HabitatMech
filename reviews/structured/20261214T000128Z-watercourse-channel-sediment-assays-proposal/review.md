# Watercourse channel: two scoped sediment glucose responses

- Review: 20261214T000128Z-watercourse-channel-sediment-assays-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T23:59:58.599345Z
- Finished UTC: 2026-12-14T00:01:28.639424Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private graph adds two controlled responses in sediment and water collected from a Juday Creek channel: glucose lowered the inhibitor-difference nitrification estimate and increased oxygen consumption in separate experiments. The channel is the source setting, not an experimental confinement variable. No maintained application, status promotion or full acceptance has occurred.

## Scope And Provenance

One ENVO channel owner, its PREGO input, hierarchy and two laboratory assay responses.

Selection: ENVO:00000395 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000395 | data/habitats/terrestrial/channel_of_a_watercourse.yaml | generated | channel of a watercourse |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000395 | Focused native check passed; log SHA256 9b3c60412d7b71d56157808babaa95c6ab96b680c4e795b4a0979ed3a52c0fe1. |
| current-strict | passed | True | ENVO:00000395 | Focused native check passed; log SHA256 bbae9ffbe7256aaff51e4413a5dd101c9a31e9de2141fb624ed5a209089d94ad. |
| projection-strict | passed | True | ENVO:00000395 | Focused native check passed; log SHA256 e461119eddfc1f0bba5156e7ca001393ed01a97a0dc07d2bb9b2a53183869675. |
| Complete-concept isolation | passed | True | ENVO:00000395 | Only the owner causal_graphs field changes; all 3217 other complete concepts remain identical. |
| Applied quality gate | unavailable | True | ENVO:00000395 | Unapplied proposal. Applied validation remains required; the preceding corrected commit has its own full QC still running. |
| Applied ontology correspondence | unavailable | True | ENVO:00000395 | Unapplied proposal. Applied validation remains required; the preceding corrected commit has its own full QC still running. |

## Scientific And Domain Assessments

### Landform versus associated sediment and water

identity: supported. Targets: ENVO:00000395.

The owner remains a channel landform. The graph explicitly places the experiment in associated stream-margin material and midchannel water without equating those materials with the landform.

### Ontology parent and native lifecycle

grounding: supported. Targets: ENVO:00000395.

Preserve the depressed-landform superclass, ontology definition, source synonyms and EXACT/SEEDED derivation. A graph example does not replace an item-level PREGO review or promote status.

### PREGO counts and ranked taxon associations

provenance: supported. Targets: ENVO:00000395.

1430 TAXON units and 25 displayed source associations are not cell abundance, channel samples or experimental replication. Preserve their scores and labels or omissions without assigning them to the experiment.

### Separate glucose responses in operational assays

graph: supported. Targets: ENVO:00000395.

Controlled amendment supports the two response directions. Their distinct incubation designs and measurement assumptions are explicit; no unsupported edge connects respiration, competition and nitrification.

### Missing supported laboratory examples

completeness: concern. Targets: ENVO:00000395.

The maintained owner has no graph. A bounded, evidence-backed example is privately prepared but has not been applied.

## Findings

### F1: Two supported sediment-assay responses are absent

minor / open / confirmed; issue key: watercourse-channel-causal-graph-gap.

Add the reviewed graph with separate assay conditions, operational endpoints and an explicit channel-associated source context.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed channel-associated sediment assay graph after preceding acceptance.

- Wait for preceding fixed53 acceptance; refresh source hashes and current finding heads.
- Apply only the reviewed overlay. Preserve identity, definition, superclass, source attestation, count/score semantics, synonyms, taxa and native lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and one native overlay CREATE history with the actual agent, evidence and checks.
- Force and read the complete canary, regenerate and inspect corpus/site products, and pass strict validation, reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1; retain laboratory, source-membership, assay and local-only evidence limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/channel_of_a_watercourse.yaml; Whole maintained record | supports | EXACT/SEEDED ENVO depressed landform with one PREGO attestation, 18 related synonyms, 1430 TAXON units and 25 displayed ranked associations; no graph. |
| E2 | .temp/soil-causal-20261210/watercourse-channel-private/exact-context.json; PREGO habitat 59; taxa 4756-4780; PATHS 563; ontology terms 6892/6975; outgoing subclass edge 5047 | supports | The ontology-supported depressed-landform parent is retained. Incoming channel-subclass edges are distinguished from its superclass. Three frozen taxon labels are absent. Hidden/ignored-inclusive bounded discovery found 85 matching files but no exact target review after parsing target fields. |
| E3 | https://doi.org/10.4319/lo.2000.45.8.1854; Experimental design and Procedures, published pp 1855-1856 | supports | Stream-margin sand/silt and midchannel water from Juday Creek support a channel-associated laboratory context. Experiment 1 uses four flask pairs per treatment and an inhibitor-difference ammonium estimate; experiment 2 uses five flasks and oxygen consumption. |
| E4 | https://doi.org/10.4319/lo.2000.45.8.1854; Original Figure 2A/B pixels and caption, p 1857 | supports | Glucose-only differs from the unamended control in both assays: lower nitrification estimate and higher respiration response. The caption identifies Tukey groups and one-SE bars. No exact digitized effect or carbon mass is assigned. |
| E5 | .temp/soil-causal-20261210/watercourse-channel-strauss2000-source-reading.json; Owner-specific scope assessment and prior publisher-original validation | supports | Keep distinct assay conditions, operational measurements and laboratory replication. No demonstrated ammonium-competition mediator, whole-channel confinement effect, taxon responsibility or universal C:N threshold. |
| E6 | .temp/soil-causal-20261210/watercourse-channel-strauss2000-projection-proof.json; Private overlay and complete projection | supports | One graph, five nodes, two context edges and two measured responses. Three focused checks pass and all other complete concepts are unchanged. No actual event/history or canonical save. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive channel mechanism coverage.
- One stream source and laboratory flask replication; no independent watercourse replication or in-situ rates.
- The channel is the source setting, not sediment material, water mass or a manipulated hydraulic variable.
- Nitrification is an operational inhibitor-difference estimate with assay assumptions, not a measured taxon, enzyme or gene response.
- Respiration is inferred from oxygen consumption; no exact RQ-derived carbon amount, fold change or exclusive heterotroph mediation.
- No causal link from respiration to nitrification, proven ammonium-competition mediator, universal C:N threshold or leaf-leachate response.
- PREGO taxon associations and label omissions are preserved without current taxonomic or specimen-level revalidation.
- Original assay sections and Figure 2 were re-read for this target; no new complete bibliography, supplement or raw-data audit.
- The original licensed publisher PDF remains local. The existing acquisition and library failure receipts are retained; no new ingestion or sharing.
- One unselected malformed BioSample row was recorded during context capture; no selected row is malformed and no unrelated raw-data repair is included.
- CBORG budgets remain exhausted; no paid retry or configuration change.
- No maintained application, actual event/history, canonical review save or full acceptance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T000128Z-watercourse-channel-sediment-assays-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Watercourse channel: two scoped sediment glucose responses'
started_at: '2026-12-13T23:59:58.599345Z'
finished_at: '2026-12-14T00:01:28.639424Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of the whole current and projected
    records, exact native source rows, original assay Methods/Results and Figure 2
    pixels. No independent peer review.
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
  - path: data/habitats/terrestrial/channel_of_a_watercourse.yaml
    sha256: fda8a4048f187d4f7003edd95506216bba968255f1284677e68d9ac5cc575f66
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000395
  path: data/habitats/terrestrial/channel_of_a_watercourse.yaml
  label: channel of a watercourse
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
    path: curation/causal_graphs/channel_of_a_watercourse.yaml
    role: Maintained target input
summary: 'A private graph adds two controlled responses in sediment and water collected
  from a Juday Creek channel: glucose lowered the inhibitor-difference nitrification
  estimate and increased oxygen consumption in separate experiments. The channel is
  the source setting, not an experimental confinement variable. No maintained application,
  status promotion or full acceptance has occurred.'
scope:
  description: One ENVO channel owner, its PREGO input, hierarchy and two laboratory
    assay responses.
  selection: ENVO:00000395 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000395
  exclusions:
  - target: Whole-channel hydrology, marine straits and all PREGO-associated taxa
    reason: Neither assay manipulates channel geometry or establishes responses of
      all watercourse types or listed taxa.
  - target: Independent stream-sediment record and other channel-associated habitats
    reason: Separate identities; no propagation or maintained edits to neighboring
      owners.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/watercourse-channel-private/channel_of_a_watercourse.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000395
  summary: Focused native check passed; log SHA256 9b3c60412d7b71d56157808babaa95c6ab96b680c4e795b4a0979ed3a52c0fe1.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/channel_of_a_watercourse.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000395
  summary: Focused native check passed; log SHA256 bbae9ffbe7256aaff51e4413a5dd101c9a31e9de2141fb624ed5a209089d94ad.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/watercourse-channel-private/projection-channel_of_a_watercourse.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000395
  summary: Focused native check passed; log SHA256 e461119eddfc1f0bba5156e7ca001393ed01a97a0dc07d2bb9b2a53183869675.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_watercourse_channel_strauss2000.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000395
  summary: Only the owner causal_graphs field changes; all 3217 other complete concepts
    remain identical.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000395
  summary: Unapplied proposal. Applied validation remains required; the preceding
    corrected commit has its own full QC still running.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000395
  summary: Unapplied proposal. Applied validation remains required; the preceding
    corrected commit has its own full QC still running.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/channel_of_a_watercourse.yaml
  locator: Whole maintained record
  summary: EXACT/SEEDED ENVO depressed landform with one PREGO attestation, 18 related
    synonyms, 1430 TAXON units and 25 displayed ranked associations; no graph.
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: fda8a4048f187d4f7003edd95506216bba968255f1284677e68d9ac5cc575f66
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/watercourse-channel-private/exact-context.json
  locator: PREGO habitat 59; taxa 4756-4780; PATHS 563; ontology terms 6892/6975;
    outgoing subclass edge 5047
  summary: The ontology-supported depressed-landform parent is retained. Incoming
    channel-subclass edges are distinguished from its superclass. Three frozen taxon
    labels are absent. Hidden/ignored-inclusive bounded discovery found 85 matching
    files but no exact target review after parsing target fields.
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: 9fb6dafc30dcc974a10ac821a0f8c10120ac5e408ee1ad11b98bb6e7a5b5fd3a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2000.45.8.1854
  locator: Experimental design and Procedures, published pp 1855-1856
  summary: Stream-margin sand/silt and midchannel water from Juday Creek support a
    channel-associated laboratory context. Experiment 1 uses four flask pairs per
    treatment and an inhibitor-difference ammonium estimate; experiment 2 uses five
    flasks and oxygen consumption.
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: 83f8f2fef5e5734d8803c9cddeaf4034a0437a010adbef5463821487246d6690
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2000.45.8.1854
  locator: Original Figure 2A/B pixels and caption, p 1857
  summary: 'Glucose-only differs from the unamended control in both assays: lower
    nitrification estimate and higher respiration response. The caption identifies
    Tukey groups and one-SE bars. No exact digitized effect or carbon mass is assigned.'
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: 1be2ebf96c597c9b209d99b6271ec251b14cb5d2202d77ed1f9749fd6a9b66fb
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/watercourse-channel-strauss2000-source-reading.json
  locator: Owner-specific scope assessment and prior publisher-original validation
  summary: Keep distinct assay conditions, operational measurements and laboratory
    replication. No demonstrated ammonium-competition mediator, whole-channel confinement
    effect, taxon responsibility or universal C:N threshold.
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: b96dbaeedd82cf81ab72c304bf8db6a9f4e727c72b55eb137fd593bcd6788a77
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/watercourse-channel-strauss2000-projection-proof.json
  locator: Private overlay and complete projection
  summary: One graph, five nodes, two context edges and two measured responses. Three
    focused checks pass and all other complete concepts are unchanged. No actual event/history
    or canonical save.
  accessed_at: '2026-12-14T00:01:28.639424Z'
  support: supports
  snapshot_sha256: 0939c5e68e51b699e48c343c6cc26b9add3490be2ae6d7ea4066c71485422ecc
assessments:
- assessment_id: A1
  area: identity
  topic: Landform versus associated sediment and water
  outcome: supported
  target_ids:
  - ENVO:00000395
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The owner remains a channel landform. The graph explicitly places the experiment
    in associated stream-margin material and midchannel water without equating those
    materials with the landform.
- assessment_id: A2
  area: grounding
  topic: Ontology parent and native lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000395
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve the depressed-landform superclass, ontology definition, source
    synonyms and EXACT/SEEDED derivation. A graph example does not replace an item-level
    PREGO review or promote status.
- assessment_id: A3
  area: provenance
  topic: PREGO counts and ranked taxon associations
  outcome: supported
  target_ids:
  - ENVO:00000395
  evidence_ids:
  - E1
  - E2
  summary: 1430 TAXON units and 25 displayed source associations are not cell abundance,
    channel samples or experimental replication. Preserve their scores and labels
    or omissions without assigning them to the experiment.
- assessment_id: A4
  area: graph
  topic: Separate glucose responses in operational assays
  outcome: supported
  target_ids:
  - ENVO:00000395
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: Controlled amendment supports the two response directions. Their distinct
    incubation designs and measurement assumptions are explicit; no unsupported edge
    connects respiration, competition and nitrification.
- assessment_id: A5
  area: completeness
  topic: Missing supported laboratory examples
  outcome: concern
  target_ids:
  - ENVO:00000395
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  summary: The maintained owner has no graph. A bounded, evidence-backed example is
    privately prepared but has not been applied.
findings:
- finding_id: F1
  issue_key: watercourse-channel-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two supported sediment-assay responses are absent
  description: Add the reviewed graph with separate assay conditions, operational
    endpoints and an explicit channel-associated source context.
  target_ids:
  - ENVO:00000395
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
    path: curation/causal_graphs/channel_of_a_watercourse.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: The optional mechanism-example gap is minor; it remains open
    until accepted native application.
actions:
- action_id: R1
  description: Apply the reviewed channel-associated sediment assay graph after preceding
    acceptance.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000395
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/channel_of_a_watercourse.yaml
    role: Maintained target input
  generator: Native causal overlay and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 acceptance; refresh source hashes and current finding
    heads.
  - Apply only the reviewed overlay. Preserve identity, definition, superclass, source
    attestation, count/score semantics, synonyms, taxa and native lifecycle.
  - Append one actual ADD_CAUSAL_GRAPH event and one native overlay CREATE history
    with the actual agent, evidence and checks.
  - Force and read the complete canary, regenerate and inspect corpus/site products,
    and pass strict validation, reproduction, ontology correspondence and fresh full
    QC.
  - Save an applied scientific follow-up before resolving F1; retain laboratory, source-membership,
    assay and local-only evidence limits.
limitations:
- Same-agent partial review, not independent peer review or exhaustive channel mechanism
  coverage.
- One stream source and laboratory flask replication; no independent watercourse replication
  or in-situ rates.
- The channel is the source setting, not sediment material, water mass or a manipulated
  hydraulic variable.
- Nitrification is an operational inhibitor-difference estimate with assay assumptions,
  not a measured taxon, enzyme or gene response.
- Respiration is inferred from oxygen consumption; no exact RQ-derived carbon amount,
  fold change or exclusive heterotroph mediation.
- No causal link from respiration to nitrification, proven ammonium-competition mediator,
  universal C:N threshold or leaf-leachate response.
- PREGO taxon associations and label omissions are preserved without current taxonomic
  or specimen-level revalidation.
- Original assay sections and Figure 2 were re-read for this target; no new complete
  bibliography, supplement or raw-data audit.
- The original licensed publisher PDF remains local. The existing acquisition and
  library failure receipts are retained; no new ingestion or sharing.
- One unselected malformed BioSample row was recorded during context capture; no selected
  row is malformed and no unrelated raw-data repair is included.
- CBORG budgets remain exhausted; no paid retry or configuration change.
- No maintained application, actual event/history, canonical review save or full acceptance.
links:
- .temp/soil-causal-20261210/watercourse-channel-strauss2000-projection-proof.json
- .temp/soil-causal-20261210/watercourse-channel-strauss2000-projection-reading.json
- .temp/soil-causal-20261210/watercourse-channel-strauss2000-source-reading.json
```
