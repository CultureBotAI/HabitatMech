# Animal habitation: burrow-soil moisture response and contextual parent repair

- Review: 20261213T094055Z-animal-habitation-burrow-soil-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T09:38:51.066764Z
- Finished UTC: 2026-12-13T09:40:55.674616Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph adds a sampled burrow-soil response within animal habitation. One exact GOLD exclusion removes an incorrect biome parent while retaining construction. Two synonym collisions and two missing taxon labels remain unresolved; maintained application is pending.

## Scope And Provenance

Whole animal-habitation record, native identity and hierarchy inputs, one experimental soil-component example and annotation completeness.

Selection: ENVO:00005803 from the expanded frozen terrestrial inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005803 | data/habitats/terrestrial/animal_habitation.yaml | generated | animal habitation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: overlay | passed | True | ENVO:00005803 | Actual exit zero; log SHA256 7f3b19d54d478c9f99fa70ff3e42602d7e7718f448f9ae314b892c213197182d. |
| Native focused validation: current-strict | passed | True | ENVO:00005803 | Actual exit zero; log SHA256 4ce160f963de365da226b5ba4d5b076b466634ded3c53294866b0a050557b01a. |
| Native focused validation: projection-strict | passed | True | ENVO:00005803 | Actual exit zero; log SHA256 d379e4de893f5add8208104c08c1f18925143f1c94488297dbe90001332690d4. |
| Maintained application and full acceptance | unavailable | True | ENVO:00005803 | No maintained application. Actual graph event, native histories, canary, regeneration, products and full acceptance remain pending. The live QC run covers the preceding committed batch. |

## Scientific And Domain Assessments

### Dwelling identity and sampled soil component

identity: supported. Targets: ENVO:00005803.

Occupied communal vizcacha burrows meet the native dwelling definition. Soil from those burrow systems is a component example; the animal and soil are not substituted for habitat identity.

### Remove a contextual biome parent

scope: concern. Targets: ENVO:00005803.

The GOLD path supplies location context, not a broader identity. The exact source-keyed exclusion removes only terrestrial biome and retains the independently supported construction parent.

### Controlled soil moisture response

graph: supported. Targets: ENVO:00005803.

One context edge and one causal response edge preserve the within-burrow-soil treatment comparison. Higher moisture among 50, 75 and 100 percent is not asserted to cause successively larger effects. Net mineralization is not gross mineralization or nitrogen fixation.

### Residual annotations and required application

completeness: concern. Targets: ENVO:00005803.

The private proposal is not maintained. The two synonym collisions and two missing taxon labels survive this plan. Original isolation contexts and current nomenclature were not independently revalidated.

## Findings

### F1: Supported soil-component graph is not maintained

minor / open / confirmed; issue key: envo-00005803-clark2016-burrow-soil-assay-missing.

The current animal-habitation record lacks a graph. The private source-bounded moisture assay passed focused checks but awaits maintained application and acceptance.

### F2: A GOLD location path produces an incorrect biome parent

major / open / confirmed; issue key: envo-00005803-gold-terrestrial-context-parent.

Environmental &gt; Terrestrial &gt; Nest contributes ENVO:00000446, but an animal dwelling is not a biome. The exact exclusion is keyed by habitatmech:GOLD.13ccce210a and preserves the independent construction parent.

### F3: Den and nest retain overstated exact scopes

major / open / confirmed; issue key: envo-00005803-synonym-source-collisions.

Both ENVO synonyms are NARROW in the inspected typed release, but the native record imports them as EXACT alongside PREGO RELATED annotations. The existing correction guard cannot change only the ENVO scopes while preserving both sources.

### F4: Two PREGO taxon associations lack labels

minor / open / confirmed; issue key: envo-00005803-missing-prego-taxon-labels.

NCBITaxon:36987 and NCBITaxon:39946 are unlabeled in the native input and generated record. Their identifiers and provenance must be retained; current names and a guarded blank-label repair remain to be verified.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, persist the proposal and apply the graph plus exact GOLD exclusion.

- Refresh source hashes and all finding heads; preserve historical source provenance and save this proposal before mutation.
- Append one actual graph event and two native session histories. Append only the exact exclusion row to the then-current table; never copy the private table.
- Force and read the full canary, regenerate without pruning, inspect complete record/product differences, and run required causal, strict, evidence, ontology, corpus, product and full-QC checks.
- Commit accepted work and save an applied follow-up before resolving F1/F2; preserve identity, construction parent, all source associations, count units and lifecycle.
- Retain F3/F4 until separate evidence-backed source-preserving repairs pass acceptance.

### R2

Prepare source-preserving annotation support and verify exact names before repairing residuals.

- Preserve both ENVO and PREGO synonym annotations; do not delete a source to satisfy the current guard.
- Verify current exact taxon identifiers and names through authoritative evidence; allow a guarded blank expected label only through reviewed implementation.
- Use meaningful regression checks, complete canaries and full native acceptance before disposing either residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/animal_habitation.yaml; Complete maintained record | supports | EXACT/REVIEWED animal dwelling. BacDive contributes three STRAIN assertions, PREGO contributes 32 TAXON assertions with 25 displayed associations, and GOLD contributes three collapsed Nest node IDs without a positive organism count. No graph is present. |
| E2 | .temp/soil-causal-20261210/animal-habitation-clark2016-private-v2/current-native-rows.json; All 54 selected native rows | supports | Three item decisions support lifecycle and source merging. The pinned ontology gives construction as parent; the GOLD Nest path contributes terrestrial biome. All 28 displayed source-associated taxa retain their provenance, rank and counts. Two PREGO labels are blank. |
| E3 | https://doi.org/10.1016/j.soilbio.2016.08.027; Clark et al. 2016 Methods 2.2-2.3 and 2.5-2.7; selected Results 3.3; original Figure 5b and page 259 | supports | Occupied communal vizcacha burrows supply the sampled dwelling component. Moisture above 25 percent field capacity increased net nitrogen mineralization relative to 25 percent during 12-week incubations, separately at 15 and 25 Celsius. |
| E4 | .temp/soil-causal-20261210/animal-habitation-clark2016-source-reading.json; Source re-reading and verified local library object | supports | Five colony systems and within-colony pooling are distinguished from individual cores. The endpoint is net extractable inorganic nitrogen. No monotonic higher-moisture trend, field rainfall response, taxon mediator or exact pairwise P value is asserted. |
| E5 | .temp/soil-causal-20261210/animal-habitation-clark2016-projection-proof.json; Native private complete-corpus comparison | supports | Only the target changes: one graph, removal of the exact GOLD contextual parent, and derived exclusion history. All 3217 unrelated complete concepts remain unchanged. Identity, source associations, counts and REVIEWED lifecycle are preserved. |
| E6 | .temp/soil-causal-20261210/rodent-burrow-clark2016-private/rodent_burrow.yaml; Rodent-burrow proposal for the same source experiment | supports | The broader animal-habitation placement uses distinct graph/node/edge identifiers but the same experimental observations. It is not independent replication or a claim that all animal habitations are burrows. |
| E7 | https://purl.obolibrary.org/obo/envo.obo; Verified 2026-10-23 animal habitation, terrestrial biome, construction and burrow stanzas | supports | Animal habitation denotes an animal dwelling; den and nest have NARROW scope. A dwelling is not a climactic terrestrial ecosystem. The newer ontology uses animal construction as intermediate parent; the pinned broader construction parent remains valid. |
| E8 | .temp/soil-causal-20261210/animal-habitation-annotation-assessment.json; Native correction guard and unresolved annotation scope | supports | The two ENVO aliases coexist with PREGO annotations. The current guard rejects multiple annotations for one text, and its nonempty expected-value rule cannot express the two blank taxon labels. No source annotations are deleted to force acceptance. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive animal-habitation mechanism coverage.
- Whole current record, all 54 selected native rows, candidate, projection and generated difference read. The raw PREGO inventory and record show 25 of the 32 reported associations; all three BacDive taxa are displayed. Count units are not summed.
- Primary identity, selected Methods and Results, and original Figure 5b/page259 were re-inspected. Prior full-source reading is retained. Supplemental Table S4 was not inspected; no exact pairwise P values, bar digitization or model coefficients are claimed.
- Source depth wording varies; no new precise depth parameter is imposed. The treatment contrast is laboratory moisture within burrow soil, not an experimentally isolated effect of animal behaviour, waste deposition or field rainfall.
- The graph shares observations with the rodent-burrow proposal, not independent replication. Historical source-associated taxa are not assigned mechanistic activity.
- Typed ontology evidence is the verified 2026-10-23 release. Newer direct-parent topology is not bulk imported; the existing construction parent is broader and preserved.
- Two synonym collisions and two missing labels remain. Current taxon nomenclature, original isolation contexts and subordinate-record citations were not exhaustively audited.
- Cached original and registered PDF object hashes match. Prior import returned exit2 with Drive pending; no retry or successful-sharing claim.
- Hidden/ignored-inclusive review traversal and overlay search found no exact prior target review or maintained graph. The failed first private preparation stopped at a list-valued CSV tail before validation; corrected scalar matching completed in a preserved v2 directory.
- No canonical save, maintained mutation, actual graph event/session history, commit or full acceptance is claimed. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094055Z-animal-habitation-burrow-soil-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Animal habitation: burrow-soil moisture response and contextual parent repair'
started_at: '2026-12-13T09:38:51.066764Z'
finished_at: '2026-12-13T09:40:55.674616Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    all 54 selected native rows, original experimental evidence, private candidate,
    whole projection and generated difference. No independent peer review.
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
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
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
  - path: data/habitats/terrestrial/animal_habitation.yaml
    sha256: 895888f4731951e8d77e04040445391c83e8b9f276248ad046ef1e9d458c9141
    role: target
  - path: data/raw/bacdive_isolation_sources.tsv
    sha256: fb1645dd899a43130be9cf38b0e8b27ffbaa0175306917bff20e20ee225875fc
    role: context
  - path: data/raw/bacdive_source_taxa.tsv
    sha256: 08471c12f887882e2a6af8f078166b1f59ed7e2b24eb7edbe43a7fc77dfbad44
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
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
- target_id: ENVO:00005803
  path: data/habitats/terrestrial/animal_habitation.yaml
  label: animal habitation
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_habitation.yaml
    role: Authoritative future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Generated record ownership
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving and blank-label correction constraints
summary: A private three-node, two-edge graph adds a sampled burrow-soil response
  within animal habitation. One exact GOLD exclusion removes an incorrect biome parent
  while retaining construction. Two synonym collisions and two missing taxon labels
  remain unresolved; maintained application is pending.
scope:
  description: Whole animal-habitation record, native identity and hierarchy inputs,
    one experimental soil-component example and annotation completeness.
  selection: ENVO:00005803 from the expanded frozen terrestrial inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005803
  exclusions:
  - target: Every animal dwelling, historical source isolation contexts, all subordinate
      records and all mechanisms
    reason: The selected experiment concerns soil in five vizcacha colony systems;
      broader placement does not establish universal responses or independent replication.
checks:
- check_id: C1
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/animal-habitation-clark2016-private-v2/animal_habitation.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005803
  summary: Actual exit zero; log SHA256 7f3b19d54d478c9f99fa70ff3e42602d7e7718f448f9ae314b892c213197182d.
- check_id: C2
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/animal_habitation.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005803
  summary: Actual exit zero; log SHA256 4ce160f963de365da226b5ba4d5b076b466634ded3c53294866b0a050557b01a.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/animal-habitation-clark2016-private-v2/projection-animal-habitation.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005803
  summary: Actual exit zero; log SHA256 d379e4de893f5add8208104c08c1f18925143f1c94488297dbe90001332690d4.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005803
  summary: No maintained application. Actual graph event, native histories, canary,
    regeneration, products and full acceptance remain pending. The live QC run covers
    the preceding committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/animal_habitation.yaml
  locator: Complete maintained record
  summary: EXACT/REVIEWED animal dwelling. BacDive contributes three STRAIN assertions,
    PREGO contributes 32 TAXON assertions with 25 displayed associations, and GOLD
    contributes three collapsed Nest node IDs without a positive organism count. No
    graph is present.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: 895888f4731951e8d77e04040445391c83e8b9f276248ad046ef1e9d458c9141
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/animal-habitation-clark2016-private-v2/current-native-rows.json
  locator: All 54 selected native rows
  summary: Three item decisions support lifecycle and source merging. The pinned ontology
    gives construction as parent; the GOLD Nest path contributes terrestrial biome.
    All 28 displayed source-associated taxa retain their provenance, rank and counts.
    Two PREGO labels are blank.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: 204ee9622590c78a56c7298a83b6a48c216a5ffbd56e8df7f4f4ce32f02df17f
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2016.08.027
  locator: Clark et al. 2016 Methods 2.2-2.3 and 2.5-2.7; selected Results 3.3; original
    Figure 5b and page 259
  summary: Occupied communal vizcacha burrows supply the sampled dwelling component.
    Moisture above 25 percent field capacity increased net nitrogen mineralization
    relative to 25 percent during 12-week incubations, separately at 15 and 25 Celsius.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: 209a0fe109d904368662cfe986c619cd7f852c8aeaf9b9d60789f76de68fce6e
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/animal-habitation-clark2016-source-reading.json
  locator: Source re-reading and verified local library object
  summary: Five colony systems and within-colony pooling are distinguished from individual
    cores. The endpoint is net extractable inorganic nitrogen. No monotonic higher-moisture
    trend, field rainfall response, taxon mediator or exact pairwise P value is asserted.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: e03a6558c9f909ec1b5dee536ac6fdeb273e5fa6fe0c9e92199436f4ee4bc1cc
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/animal-habitation-clark2016-projection-proof.json
  locator: Native private complete-corpus comparison
  summary: 'Only the target changes: one graph, removal of the exact GOLD contextual
    parent, and derived exclusion history. All 3217 unrelated complete concepts remain
    unchanged. Identity, source associations, counts and REVIEWED lifecycle are preserved.'
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: b0a1d30dc3088494ea0d0ac551a32b6369484d6675951247315bcee20f65f356
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/rodent-burrow-clark2016-private/rodent_burrow.yaml
  locator: Rodent-burrow proposal for the same source experiment
  summary: The broader animal-habitation placement uses distinct graph/node/edge identifiers
    but the same experimental observations. It is not independent replication or a
    claim that all animal habitations are burrows.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: d75a3ebd0577e46dfc337de86bc330091fe8893de0a1858c34bda003fcb2ead5
- evidence_id: E7
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified 2026-10-23 animal habitation, terrestrial biome, construction
    and burrow stanzas
  summary: Animal habitation denotes an animal dwelling; den and nest have NARROW
    scope. A dwelling is not a climactic terrestrial ecosystem. The newer ontology
    uses animal construction as intermediate parent; the pinned broader construction
    parent remains valid.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/animal-habitation-annotation-assessment.json
  locator: Native correction guard and unresolved annotation scope
  summary: The two ENVO aliases coexist with PREGO annotations. The current guard
    rejects multiple annotations for one text, and its nonempty expected-value rule
    cannot express the two blank taxon labels. No source annotations are deleted to
    force acceptance.
  accessed_at: '2026-12-13T09:40:55.674616Z'
  support: supports
  snapshot_sha256: ce9e47d5293850f19c7c8b8237ef9b4bf3ff2fe5d9a34ef2896eeeb0908a3393
assessments:
- assessment_id: A1
  area: identity
  topic: Dwelling identity and sampled soil component
  outcome: supported
  target_ids:
  - ENVO:00005803
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: Occupied communal vizcacha burrows meet the native dwelling definition.
    Soil from those burrow systems is a component example; the animal and soil are
    not substituted for habitat identity.
- assessment_id: A2
  area: scope
  topic: Remove a contextual biome parent
  outcome: concern
  target_ids:
  - ENVO:00005803
  evidence_ids:
  - E1
  - E2
  - E5
  - E7
  summary: The GOLD path supplies location context, not a broader identity. The exact
    source-keyed exclusion removes only terrestrial biome and retains the independently
    supported construction parent.
- assessment_id: A3
  area: graph
  topic: Controlled soil moisture response
  outcome: supported
  target_ids:
  - ENVO:00005803
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: One context edge and one causal response edge preserve the within-burrow-soil
    treatment comparison. Higher moisture among 50, 75 and 100 percent is not asserted
    to cause successively larger effects. Net mineralization is not gross mineralization
    or nitrogen fixation.
- assessment_id: A4
  area: completeness
  topic: Residual annotations and required application
  outcome: concern
  target_ids:
  - ENVO:00005803
  evidence_ids:
  - E1
  - E5
  - E7
  - E8
  summary: The private proposal is not maintained. The two synonym collisions and
    two missing taxon labels survive this plan. Original isolation contexts and current
    nomenclature were not independently revalidated.
findings:
- finding_id: F1
  issue_key: envo-00005803-clark2016-burrow-soil-assay-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported soil-component graph is not maintained
  description: The current animal-habitation record lacks a graph. The private source-bounded
    moisture assay passed focused checks but awaits maintained application and acceptance.
  target_ids:
  - ENVO:00005803
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_habitation.yaml
    role: Authoritative future causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Exact target finding with source and native-input support;
    no universal response inferred.
- finding_id: F2
  issue_key: envo-00005803-gold-terrestrial-context-parent
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: A GOLD location path produces an incorrect biome parent
  description: Environmental > Terrestrial > Nest contributes ENVO:00000446, but an
    animal dwelling is not a biome. The exact exclusion is keyed by habitatmech:GOLD.13ccce210a
    and preserves the independent construction parent.
  target_ids:
  - ENVO:00005803
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Exact target finding with source and native-input support;
    no universal response inferred.
- finding_id: F3
  issue_key: envo-00005803-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Den and nest retain overstated exact scopes
  description: Both ENVO synonyms are NARROW in the inspected typed release, but the
    native record imports them as EXACT alongside PREGO RELATED annotations. The existing
    correction guard cannot change only the ENVO scopes while preserving both sources.
  target_ids:
  - ENVO:00005803
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving and blank-label correction constraints
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Exact target finding with source and native-input support;
    no universal response inferred.
- finding_id: F4
  issue_key: envo-00005803-missing-prego-taxon-labels
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Two PREGO taxon associations lack labels
  description: NCBITaxon:36987 and NCBITaxon:39946 are unlabeled in the native input
    and generated record. Their identifiers and provenance must be retained; current
    names and a guarded blank-label repair remain to be verified.
  target_ids:
  - ENVO:00005803
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving and blank-label correction constraints
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Exact target finding with source and native-input support;
    no universal response inferred.
actions:
- action_id: R1
  description: After fixed53 acceptance, persist the proposal and apply the graph
    plus exact GOLD exclusion.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00005803
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/animal_habitation.yaml
    role: Authoritative future causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact GOLD context-parent exclusion
  generator: Native overlay loader, GOLD parent exclusion, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh source hashes and all finding heads; preserve historical source provenance
    and save this proposal before mutation.
  - Append one actual graph event and two native session histories. Append only the
    exact exclusion row to the then-current table; never copy the private table.
  - Force and read the full canary, regenerate without pruning, inspect complete record/product
    differences, and run required causal, strict, evidence, ontology, corpus, product
    and full-QC checks.
  - Commit accepted work and save an applied follow-up before resolving F1/F2; preserve
    identity, construction parent, all source associations, count units and lifecycle.
  - Retain F3/F4 until separate evidence-backed source-preserving repairs pass acceptance.
- action_id: R2
  description: Prepare source-preserving annotation support and verify exact names
    before repairing residuals.
  finding_ids:
  - F3
  - F4
  target_ids:
  - ENVO:00005803
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record annotation corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving and blank-label correction constraints
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Preserve both ENVO and PREGO synonym annotations; do not delete a source to satisfy
    the current guard.
  - Verify current exact taxon identifiers and names through authoritative evidence;
    allow a guarded blank expected label only through reviewed implementation.
  - Use meaningful regression checks, complete canaries and full native acceptance
    before disposing either residual finding.
limitations:
- Same-agent partial review, not independent peer review or exhaustive animal-habitation
  mechanism coverage.
- Whole current record, all 54 selected native rows, candidate, projection and generated
  difference read. The raw PREGO inventory and record show 25 of the 32 reported associations;
  all three BacDive taxa are displayed. Count units are not summed.
- Primary identity, selected Methods and Results, and original Figure 5b/page259 were
  re-inspected. Prior full-source reading is retained. Supplemental Table S4 was not
  inspected; no exact pairwise P values, bar digitization or model coefficients are
  claimed.
- Source depth wording varies; no new precise depth parameter is imposed. The treatment
  contrast is laboratory moisture within burrow soil, not an experimentally isolated
  effect of animal behaviour, waste deposition or field rainfall.
- The graph shares observations with the rodent-burrow proposal, not independent replication.
  Historical source-associated taxa are not assigned mechanistic activity.
- Typed ontology evidence is the verified 2026-10-23 release. Newer direct-parent
  topology is not bulk imported; the existing construction parent is broader and preserved.
- Two synonym collisions and two missing labels remain. Current taxon nomenclature,
  original isolation contexts and subordinate-record citations were not exhaustively
  audited.
- Cached original and registered PDF object hashes match. Prior import returned exit2
  with Drive pending; no retry or successful-sharing claim.
- Hidden/ignored-inclusive review traversal and overlay search found no exact prior
  target review or maintained graph. The failed first private preparation stopped
  at a list-valued CSV tail before validation; corrected scalar matching completed
  in a preserved v2 directory.
- No canonical save, maintained mutation, actual graph event/session history, commit
  or full acceptance is claimed. Fixed53 remains unchanged.
links:
- https://doi.org/10.1016/j.soilbio.2016.08.027
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/animal-habitation-clark2016-projection-proof.json
- .temp/soil-causal-20261210/animal-habitation-clark2016-source-reading.json
- .temp/soil-causal-20261210/animal-habitation-annotation-assessment.json
```
