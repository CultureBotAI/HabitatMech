# Alkaline hot spring: source-bounded isolate growth response

- Review: 20261213T112129Z-alkaline-hot-spring-isolate-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T11:20:22.767594Z
- Finished UTC: 2026-12-13T11:21:29.861209Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A privately validated three-node, two-edge graph places one reported combined-gas growth response under the documented source habitat. Source-water pH and temperature establish habitat context, not the experimental factor. No maintained application has occurred.

## Scope And Provenance

Whole current alkaline-hot-spring record and one historical source-isolate experiment.

Selection: ENVO:00002119 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002119 | data/habitats/terrestrial/alkaline_hot_spring.yaml | generated | alkaline hot spring |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation: current-strict | passed | True | ENVO:00002119 | Actual exit zero; log SHA256 32d7788f02d1095a8ae6ada86edb4b33c7c6a10c1bf0c83f7e84da207d21bcfc. |
| Native focused validation: overlay | passed | True | ENVO:00002119 | Actual exit zero; log SHA256 3d1ecca1b7f492e90fdf170f4e3087473d14245e7b5d978f0db0a741c42274a4. |
| Native focused validation: projection-strict | passed | True | ENVO:00002119 | Actual exit zero; log SHA256 5be0df82f88e80e392a32e82d24e64959fdef92767dcd3e510ff5cc721a24de0. |
| Maintained application and acceptance | unavailable | True | ENVO:00002119 | Private preparation only. Actual graph event/history, forced canary, maintained corpus and product regeneration, evidence/ontology checks and full QC remain pending. The live QC covers the earlier committed batch. |

## Scientific And Domain Assessments

### Habitat and study-source match

identity: supported. Targets: ENVO:00002119.

The source explicitly reports a hot alkaline spring outflow. It supports placement of a studied isolate example, while both native parents, definition and exact identity remain unchanged. The culture vessel is not assigned the habitat identity.

### Combined treatment and qualitative growth response

graph: supported. Targets: ENVO:00002119.

One noncausal context edge links habitat to its studied isolate treatment; one causal edge records the reported joint gas response. Oxygen increase and hydrogen addition cannot be separated. No pH or thermal manipulation, field production rate or precise response magnitude is asserted.

### Source units, taxon and evidence reuse

provenance: supported. Targets: ENVO:00002119.

The native Chloroflexus row is preserved as an independent PREGO association; it is not the Thermocrinis experiment. Score 3, rank 1 and pool 1 are source annotations, not abundance or experimental replication. The new placement reuses one publication.

### Maintained graph and applied acceptance

completeness: concern. Targets: ENVO:00002119.

The current record remains graphless. A supported private proposal does not close the gap before native application, full acceptance and an applied scientific follow-up.

## Findings

### F1: Supported source-isolate example is not maintained

minor / open / confirmed; issue key: envo-00002119-huber1998-culture-example-missing.

The current alkaline-hot-spring record has no graph. The selected primary report supports a bounded combined-treatment growth response in a source isolate, now privately projected but not applied.

## Recommended Actions And Acceptance Checks

### R1

After the fixed 53-record batch acceptance, persist this scientific proposal and apply the exact bounded overlay.

- Refresh current owner/input hashes and all native finding heads; retain the historical review and approved provenance tag.
- Save the native proposal before mutation; append one actual ADD_CAUSAL_GRAPH event and one native session history.
- Force and read the complete target canary, then regenerate without pruning. Preserve all identity, hierarchy, source, taxon, synonym and lifecycle fields.
- Inspect full record and product differences; run causal, strict, evidence, ontology, corpus, product and full-QC checks.
- Commit accepted changes and save an applied scientific follow-up before resolving F1. Keep the original article local.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alkaline_hot_spring.yaml; Whole current record | supports | EXACT/SEEDED ENVO identity, hot-spring and alkaline-spring parents, one PREGO plural synonym and one TAXON assertion/association; no graph or environmental-parameter measurements. |
| E2 | .temp/soil-causal-20261210/alkaline-hot-spring-native-rows.json; All six rows with file and line locators | supports | The ontology definition, two subclass edges and PATHS row match the record. PREGO habitat and taxon rows preserve Chloroflexus aurantiacus Y-400-fl, NCBITaxon:480224, rank 1 and score 3 from annotated_genomes_isolates. |
| E3 | https://purl.obolibrary.org/obo/envo.obo; Pinned ENVO 2026-10-23: alkaline hot spring, hot spring and alkaline spring stanzas | supports | The original term is a hot spring and an alkaline spring. Both parents are strictly broader. The inherited grammatical article is source wording, not a curator-authored definition. |
| E4 | https://doi.org/10.1128/AEM.64.10.3576-3583.1998; Original Culture conditions, Collection of samples and Enrichment and isolation | supports | Octopus Spring streamers were collected in October 1994 at 82–88 degrees C and pH 8.0. OC 1/4 was selected into pure culture. In thiosulfate-containing medium, raising oxygen while adding hydrogen was reported to stimulate growth. Cell counts were the stated growth method. |
| E5 | .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-source-reading.json; Source and whole-projection reading receipt | supports | Source-water pH 8.0 and routine culture pH 7 are distinguished. Only qualitative joint-treatment direction is adopted; no replicate count, significance, field flux, gas-specific effect or pH causality. |
| E6 | .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-projection-proof.json; Private projection and complete concept comparison | supports | Only causal_graphs changes for this owner; all other fields and 3217 unrelated complete concepts remain unchanged. Three focused checks exit 0. No actual event/history or maintained acceptance. |
| E7 | .temp/soil-causal-20261210/spring-huber1998-private/spring.yaml; Separate spring proposal using the same experiment | supports | Owner-specific graph identifiers preserve habitat distinctions. The same paper also appears in the maintained hot-spring overlay; neither placement supplies independent replication. |

## Limits And Additional Notes

- Same-agent partial scientific review, not an independent peer review or whole-habitat completeness claim.
- Complete current record, six native rows, candidate, projection and generated diff were read. Source and ontology readings cover the stated sections/stanzas, not every article claim or raw observation.
- The combined-treatment report does not state experimental replicate counts or statistical testing. No exact effect size, uncertainty or significance is inferred.
- Routine medium pH 7 differs from source-water pH 8.0; field collection context is not an experimentally imposed alkaline condition.
- The historical OC 1/4 designation is used without assigning a current culture-collection accession or protein sequence. No PREGO taxon is assigned to the causal response.
- The one PREGO association is traced to native source rows. Its original strain-isolation publication and current taxonomy were not independently audited; blank corroboration is not a negative observation.
- Hidden/ignored-inclusive overlay search and native loading found no current owner overlay; recursive canonical review traversal found no target or incidental review occurrence.
- The previously validated public PMC original and derived text remain local. Prior generic library retrieval failure does not establish remote absence. No fresh upload or retrieval was attempted.
- No canonical review save, maintained mutation, actual event/history, commit or applied acceptance has occurred. The fixed 53-record batch remains frozen.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112129Z-alkaline-hot-spring-isolate-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Alkaline hot spring: source-bounded isolate growth response'
started_at: '2026-12-13T11:20:22.767594Z'
finished_at: '2026-12-13T11:21:29.861209Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    six native rows, three original ENVO stanzas, selected original article sections,
    complete candidate, generated projection and diff. No independent peer review.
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
  - path: curation/causal_graphs/hot_spring.yaml
    sha256: ee0f6d7f7eff179b44e1e934c1c801524062a7e71f3199e16e9ef35e7bad81ed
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
  - path: data/habitats/terrestrial/alkaline_hot_spring.yaml
    sha256: 2b7a9f5b2c5172d7de42f06ddc1c4feb646f7cebec5d061070eec01edf4156f0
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
  - path: references_cache/PMID_9758770.md
    sha256: 169ffd54282c1f71870a7189e2d9b18f6d78a96a27c1d6622af887641b931063
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002119
  path: data/habitats/terrestrial/alkaline_hot_spring.yaml
  label: alkaline hot spring
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_hot_spring.yaml
    role: Potential authoritative causal overlay
summary: A privately validated three-node, two-edge graph places one reported combined-gas
  growth response under the documented source habitat. Source-water pH and temperature
  establish habitat context, not the experimental factor. No maintained application
  has occurred.
scope:
  description: Whole current alkaline-hot-spring record and one historical source-isolate
    experiment.
  selection: ENVO:00002119 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002119
  exclusions:
  - target: Universal alkaline-hot-spring mechanisms and the original PREGO strain
      isolation
    reason: The inspected study establishes one historical isolate and one combined
      treatment. The separate PREGO association is preserved, not independently re-curated
      from its isolation publication.
checks:
- check_id: C1
  name: 'Native focused validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/alkaline_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002119
  summary: Actual exit zero; log SHA256 32d7788f02d1095a8ae6ada86edb4b33c7c6a10c1bf0c83f7e84da207d21bcfc.
- check_id: C2
  name: 'Native focused validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-private/alkaline_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002119
  summary: Actual exit zero; log SHA256 3d1ecca1b7f492e90fdf170f4e3087473d14245e7b5d978f0db0a741c42274a4.
- check_id: C3
  name: 'Native focused validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-private/projection-alkaline_hot_spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002119
  summary: Actual exit zero; log SHA256 5be0df82f88e80e392a32e82d24e64959fdef92767dcd3e510ff5cc721a24de0.
- check_id: C4
  name: Maintained application and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00002119
  summary: Private preparation only. Actual graph event/history, forced canary, maintained
    corpus and product regeneration, evidence/ontology checks and full QC remain pending.
    The live QC covers the earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alkaline_hot_spring.yaml
  locator: Whole current record
  summary: EXACT/SEEDED ENVO identity, hot-spring and alkaline-spring parents, one
    PREGO plural synonym and one TAXON assertion/association; no graph or environmental-parameter
    measurements.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: 2b7a9f5b2c5172d7de42f06ddc1c4feb646f7cebec5d061070eec01edf4156f0
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/alkaline-hot-spring-native-rows.json
  locator: All six rows with file and line locators
  summary: The ontology definition, two subclass edges and PATHS row match the record.
    PREGO habitat and taxon rows preserve Chloroflexus aurantiacus Y-400-fl, NCBITaxon:480224,
    rank 1 and score 3 from annotated_genomes_isolates.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: de10668a910fd7bbf74c1aab755a3829022f8da91b5d21e98f87c775c9c11eac
- evidence_id: E3
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: 'Pinned ENVO 2026-10-23: alkaline hot spring, hot spring and alkaline spring
    stanzas'
  summary: The original term is a hot spring and an alkaline spring. Both parents
    are strictly broader. The inherited grammatical article is source wording, not
    a curator-authored definition.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.10.3576-3583.1998
  locator: Original Culture conditions, Collection of samples and Enrichment and isolation
  summary: Octopus Spring streamers were collected in October 1994 at 82–88 degrees
    C and pH 8.0. OC 1/4 was selected into pure culture. In thiosulfate-containing
    medium, raising oxygen while adding hydrogen was reported to stimulate growth.
    Cell counts were the stated growth method.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: 6f016f449b06f23bd874e69b8f667aa8d51bd880acabfda9a1916886b6a624b4
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-source-reading.json
  locator: Source and whole-projection reading receipt
  summary: Source-water pH 8.0 and routine culture pH 7 are distinguished. Only qualitative
    joint-treatment direction is adopted; no replicate count, significance, field
    flux, gas-specific effect or pH causality.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: 48c7905eac17ce1dee95d228efdc8405335394eb27c4c56c8491ba1a83cbc4b2
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-projection-proof.json
  locator: Private projection and complete concept comparison
  summary: Only causal_graphs changes for this owner; all other fields and 3217 unrelated
    complete concepts remain unchanged. Three focused checks exit 0. No actual event/history
    or maintained acceptance.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: 4a5e416c4b430603d995a893cf2c6d344a867f47aaf65defc034e4594d5406d8
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/spring-huber1998-private/spring.yaml
  locator: Separate spring proposal using the same experiment
  summary: Owner-specific graph identifiers preserve habitat distinctions. The same
    paper also appears in the maintained hot-spring overlay; neither placement supplies
    independent replication.
  accessed_at: '2026-12-13T11:21:29.861209Z'
  support: supports
  snapshot_sha256: f1099120f279d1b74b4f11c2012434a4d40c4891c1d6026e0b48e91573700c64
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat and study-source match
  outcome: supported
  target_ids:
  - ENVO:00002119
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The source explicitly reports a hot alkaline spring outflow. It supports
    placement of a studied isolate example, while both native parents, definition
    and exact identity remain unchanged. The culture vessel is not assigned the habitat
    identity.
- assessment_id: A2
  area: graph
  topic: Combined treatment and qualitative growth response
  outcome: supported
  target_ids:
  - ENVO:00002119
  evidence_ids:
  - E4
  - E5
  - E6
  summary: One noncausal context edge links habitat to its studied isolate treatment;
    one causal edge records the reported joint gas response. Oxygen increase and hydrogen
    addition cannot be separated. No pH or thermal manipulation, field production
    rate or precise response magnitude is asserted.
- assessment_id: A3
  area: provenance
  topic: Source units, taxon and evidence reuse
  outcome: supported
  target_ids:
  - ENVO:00002119
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: The native Chloroflexus row is preserved as an independent PREGO association;
    it is not the Thermocrinis experiment. Score 3, rank 1 and pool 1 are source annotations,
    not abundance or experimental replication. The new placement reuses one publication.
- assessment_id: A4
  area: completeness
  topic: Maintained graph and applied acceptance
  outcome: concern
  target_ids:
  - ENVO:00002119
  evidence_ids:
  - E1
  - E6
  summary: The current record remains graphless. A supported private proposal does
    not close the gap before native application, full acceptance and an applied scientific
    follow-up.
findings:
- finding_id: F1
  issue_key: envo-00002119-huber1998-culture-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported source-isolate example is not maintained
  description: The current alkaline-hot-spring record has no graph. The selected primary
    report supports a bounded combined-treatment growth response in a source isolate,
    now privately projected but not applied.
  target_ids:
  - ENVO:00002119
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_hot_spring.yaml
    role: Potential authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific absent experimental example; this does not establish
    a universal habitat mechanism or invalidate the historical PREGO association.
actions:
- action_id: R1
  description: After the fixed 53-record batch acceptance, persist this scientific
    proposal and apply the exact bounded overlay.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002119
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_hot_spring.yaml
    role: Potential authoritative causal overlay
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current owner/input hashes and all native finding heads; retain the historical
    review and approved provenance tag.
  - Save the native proposal before mutation; append one actual ADD_CAUSAL_GRAPH event
    and one native session history.
  - Force and read the complete target canary, then regenerate without pruning. Preserve
    all identity, hierarchy, source, taxon, synonym and lifecycle fields.
  - Inspect full record and product differences; run causal, strict, evidence, ontology,
    corpus, product and full-QC checks.
  - Commit accepted changes and save an applied scientific follow-up before resolving
    F1. Keep the original article local.
limitations:
- Same-agent partial scientific review, not an independent peer review or whole-habitat
  completeness claim.
- Complete current record, six native rows, candidate, projection and generated diff
  were read. Source and ontology readings cover the stated sections/stanzas, not every
  article claim or raw observation.
- The combined-treatment report does not state experimental replicate counts or statistical
  testing. No exact effect size, uncertainty or significance is inferred.
- Routine medium pH 7 differs from source-water pH 8.0; field collection context is
  not an experimentally imposed alkaline condition.
- The historical OC 1/4 designation is used without assigning a current culture-collection
  accession or protein sequence. No PREGO taxon is assigned to the causal response.
- The one PREGO association is traced to native source rows. Its original strain-isolation
  publication and current taxonomy were not independently audited; blank corroboration
  is not a negative observation.
- Hidden/ignored-inclusive overlay search and native loading found no current owner
  overlay; recursive canonical review traversal found no target or incidental review
  occurrence.
- The previously validated public PMC original and derived text remain local. Prior
  generic library retrieval failure does not establish remote absence. No fresh upload
  or retrieval was attempted.
- No canonical review save, maintained mutation, actual event/history, commit or applied
  acceptance has occurred. The fixed 53-record batch remains frozen.
links:
- https://doi.org/10.1128/AEM.64.10.3576-3583.1998
- https://pmc.ncbi.nlm.nih.gov/articles/PMC106467/
- .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-projection-proof.json
- .temp/soil-causal-20261210/alkaline-hot-spring-huber1998-source-reading.json
```
