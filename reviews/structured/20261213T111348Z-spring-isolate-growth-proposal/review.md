# Spring: bounded isolate growth and synonym scope

- Review: 20261213T111348Z-spring-isolate-growth-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T11:12:15.826077Z
- Finished UTC: 2026-12-13T11:13:48.641628Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph supplies a bounded spring-isolate culture response. One exact annotation row restores the source scope of seep. One PREGO association lacks a source label. Maintained application and full acceptance remain pending.

## Scope And Provenance

Whole spring record and selected authoritative context, one culture-response example and synonym provenance.

Selection: ENVO:00000027 from the expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000027 | data/habitats/terrestrial/spring.yaml | generated | spring |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:00000027 | Actual exit zero; log SHA256 2df5e5877d96150b52b3f0089988d0845888178bc58d529ccf5a51eec51554d6. |
| Focused native validation: overlay | passed | True | ENVO:00000027 | Actual exit zero; log SHA256 38380de4d1cbc55bb3a84b4f29c52fac94192e4c84d761c09aeafc46f59c18e0. |
| Focused native validation: projection-strict | passed | True | ENVO:00000027 | Actual exit zero; log SHA256 1ebea30d0abf17de884ee739b4bcb1311a0655a11a7bf78d713a6ea9b690630a. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000027 | Private proposal only. Actual event, two native histories, forced canary, maintained regeneration, products and full acceptance are pending. The running full gate concerns an earlier committed batch. |

## Scientific And Domain Assessments

### Spring feature and sampled organism context

identity: supported. Targets: ENVO:00000027.

Retain the spring identity and surface-landform parent. The sampled hot-spring component supplies one culture example without replacing the broad feature by water, a stream channel or an organism.

### Joint treatment response in a historical isolate

graph: supported. Targets: ENVO:00000027.

The narrow qualitative response follows an explicit combined treatment in the original account. No separate oxygen or hydrogen effect, growth rate, effect size, significance, field flux or universal response is asserted. This is not added independent replication.

### Source-defined seep scope

scope: concern. Targets: ENVO:00000027.

The unique ENVO annotation can be restored from EXACT to RELATED through the guarded table. The PREGO plural remains separate; no source collision is present for seep.

### One missing source taxon label

provenance: concern. Targets: ENVO:00000027.

NCBITaxon:2738467 remains unlabeled in both the source row and the generated record. A current name is not invented or assigned from an unrelated study. All 25 displayed source associations and 56 counted assertions remain unchanged.

### Private proposal awaits application

completeness: concern. Targets: ENVO:00000027.

The graph and annotation repair are privately verified but unapplied. The broader corpus goal remains incomplete.

## Findings

### F1: Supported spring-isolate response is not maintained

minor / open / confirmed; issue key: envo-00000027-isolate-growth-graph-missing.

The current owner lacks a graph; the bounded private culture response awaits actual application and full acceptance.

### F2: Seep is emitted with an over-broad equivalence claim

major / open / confirmed; issue key: envo-00000027-seep-source-scope.

The original spring stanza makes seep a related synonym. The generated exact scope incorrectly treats the terms as equivalent.

### F3: One PREGO association lacks its source label

minor / open / confirmed; issue key: envo-00000027-prego-2738467-missing-label.

The source and generated NCBITaxon:2738467 association have no taxon_label. The graph proposal does not resolve that provenance gap.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, preserve the review and apply the bounded graph and exact seep annotation row.

- Refresh current source hashes and all finding heads; persist the native scientific proposal before mutation.
- Append one actual graph event, one exact annotation row and two native histories.
- Force and read the whole canary; regenerate without pruning, inspect complete record/site differences and run causal, strict, evidence, ontology, corpus, product and full QC.
- Commit accepted work and save an applied follow-up before resolving F1 or F2. Keep F3 open and preserve shared-source and replication limits.

### R2

Verify the unlabeled source taxon identity before proposing any label repair.

- Check authoritative current taxon identity and original PREGO provenance; distinguish an absent source label from an obsolete or merged identifier.
- If a supported native correction is available, preserve the original association and assertion unit, regenerate and validate. Otherwise retain the scoped finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/spring.yaml; Complete maintained YAML | supports | EXACT/SEEDED spring under surface landform, with 56 PREGO TAXON assertions and 25 displayed associations. Seep is incorrectly emitted as an exact ENVO synonym; one displayed association has no label. No graph or measured parameter is present. |
| E2 | .temp/soil-causal-20261210/spring-native-rows.json; All 42 selected native rows | supports | PREGO supplies the counted attestation, plural synonym and displayed associations. Other rows mention spring as a child-definition parent, a MIxS local context or a lexical mapping candidate; they do not create additional spring source attestations. The row for NCBITaxon:2738467 has an empty source label. |
| E3 | https://purl.obolibrary.org/obo/envo.obo; Original 2026-10-23 spring, surface-landform, seep and hot-spring stanzas | supports | Spring is a surface landform, seep is a spring subtype, and the spring stanza assigns seep RELATED synonym scope. Hot spring is a spring subtype. Preserve these identity distinctions. |
| E4 | https://doi.org/10.1128/AEM.64.10.3576-3583.1998; Original Culture conditions, Collection, Enrichment and isolation, and Metabolism text | supports | The historical OC1/4 isolate came from Octopus Spring outflow streamers. The original reports a qualitative growth increase when oxygen and hydrogen were changed together. Direct cell counting is described; the selected account supplies no replicate count. This does not isolate either gas effect. |
| E5 | .temp/soil-causal-20261210/spring-huber1998-projection-proof.json; Whole private projection, difference and exact row | supports | Three focused checks passed. Only graph, derived history and seep synonym scope change; all 3217 other complete concepts remain equal. Identity, parent, separate source units, displayed associations and lifecycle are preserved. |
| E6 | curation/causal_graphs/hot_spring.yaml; Existing overlay read for reference reuse only | supports | The existing hot-spring overlay already cites PMID9758770 for physiological claims. This proposal is not independent publication evidence. The whole hot-spring record and its scientific adequacy were not audited here. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive spring mechanism coverage.
- The whole current record, private candidate/projection/difference, all 42 selected native rows, four original ontology stanzas and exact annotation row were read.
- Source reading covers selected original cultivation and result sections. The entire paper, raw data, replication and figure pixels were not independently audited. The selected joint-treatment statement is textual and no figure-derived value is adopted.
- The historical isolate label is retained without asserting a current culture-collection accession equivalence. The paper is reused by the existing hot-spring overlay; this adds no independent experiment.
- All 25 displayed PREGO associations remain attributed to that source. The 56 TAXON count is not a new organism/sample count or a laboratory replication count.
- One blank source taxon label remains unresolved. No occurrence or microbial mediator is inferred from the cultured-isolate result.
- The library list returned an empty catalog result and get ended in generic failure; this does not prove global absence or an authentication cause. The native ladder encountered a publisher 403; an ordinary public PMC request then returned a validated original.
- The article asserts ASM copyright without an established redistribution licence. Original HTML and derived text remain private local evidence; no ingest, publication or shared-status claim.
- Hidden/ignored-inclusive overlay search and native loading found no target graph. No exact native target review was found; incidental review references are recorded in the baseline.
- The current annotation loader requires every field, including expected, to be nonempty. It cannot repair this blank taxon label through the existing guarded table; no implementation change or invented expected value is introduced.
- No maintained mutation, actual event/history, canonical save, commit or applied acceptance occurred. Fixed53 is unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T111348Z-spring-isolate-growth-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Spring: bounded isolate growth and synonym scope'
started_at: '2026-12-13T11:12:15.826077Z'
finished_at: '2026-12-13T11:13:48.641628Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the whole current record,
    42 selected native rows, four original ontology stanzas, selected original cultivation
    text, complete private candidate/projection/difference and exact annotation row.
    No independent peer review.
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
  - path: data/habitats/terrestrial/spring.yaml
    sha256: 043473b7f899b5951000f9b173cf709f86f0632018fc3f60a1329d04e3795d6f
    role: target
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: references_cache/PMID_9758770.md
    sha256: 169ffd54282c1f71870a7189e2d9b18f6d78a96a27c1d6622af887641b931063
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
- target_id: ENVO:00000027
  path: data/habitats/terrestrial/spring.yaml
  label: spring
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spring.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact guarded synonym scope correction
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source-attributed taxon label provenance
summary: A private three-node, two-edge graph supplies a bounded spring-isolate culture
  response. One exact annotation row restores the source scope of seep. One PREGO
  association lacks a source label. Maintained application and full acceptance remain
  pending.
scope:
  description: Whole spring record and selected authoritative context, one culture-response
    example and synonym provenance.
  selection: ENVO:00000027 from the expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000027
  exclusions:
  - target: All spring mechanisms, current strain-collection equivalence and independent
      validation of 56 historical taxon occurrences
    reason: The proposal uses one historical cultured isolate. The 25 displayed source
      associations are retained, not experimentally validated by that culture.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000027
  summary: Actual exit zero; log SHA256 2df5e5877d96150b52b3f0089988d0845888178bc58d529ccf5a51eec51554d6.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/spring-huber1998-private/spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000027
  summary: Actual exit zero; log SHA256 38380de4d1cbc55bb3a84b4f29c52fac94192e4c84d761c09aeafc46f59c18e0.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/spring-huber1998-private/projection-spring.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000027
  summary: Actual exit zero; log SHA256 1ebea30d0abf17de884ee739b4bcb1311a0655a11a7bf78d713a6ea9b690630a.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000027
  summary: Private proposal only. Actual event, two native histories, forced canary,
    maintained regeneration, products and full acceptance are pending. The running
    full gate concerns an earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/spring.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED spring under surface landform, with 56 PREGO TAXON assertions
    and 25 displayed associations. Seep is incorrectly emitted as an exact ENVO synonym;
    one displayed association has no label. No graph or measured parameter is present.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: 043473b7f899b5951000f9b173cf709f86f0632018fc3f60a1329d04e3795d6f
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/spring-native-rows.json
  locator: All 42 selected native rows
  summary: PREGO supplies the counted attestation, plural synonym and displayed associations.
    Other rows mention spring as a child-definition parent, a MIxS local context or
    a lexical mapping candidate; they do not create additional spring source attestations.
    The row for NCBITaxon:2738467 has an empty source label.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: 00e49341e8d8cbaf9fc4692c9a7a961692653833a14c1ffe232e8c7764fd0845
- evidence_id: E3
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Original 2026-10-23 spring, surface-landform, seep and hot-spring stanzas
  summary: Spring is a surface landform, seep is a spring subtype, and the spring
    stanza assigns seep RELATED synonym scope. Hot spring is a spring subtype. Preserve
    these identity distinctions.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.64.10.3576-3583.1998
  locator: Original Culture conditions, Collection, Enrichment and isolation, and
    Metabolism text
  summary: The historical OC1/4 isolate came from Octopus Spring outflow streamers.
    The original reports a qualitative growth increase when oxygen and hydrogen were
    changed together. Direct cell counting is described; the selected account supplies
    no replicate count. This does not isolate either gas effect.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: 6f016f449b06f23bd874e69b8f667aa8d51bd880acabfda9a1916886b6a624b4
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/spring-huber1998-projection-proof.json
  locator: Whole private projection, difference and exact row
  summary: Three focused checks passed. Only graph, derived history and seep synonym
    scope change; all 3217 other complete concepts remain equal. Identity, parent,
    separate source units, displayed associations and lifecycle are preserved.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: 6cc081601d199f39d9e81b6cbbaccf0a0a4b11afe4a0583e44ce8e08441deb4b
- evidence_id: E6
  kind: record_content
  reference: curation/causal_graphs/hot_spring.yaml
  locator: Existing overlay read for reference reuse only
  summary: The existing hot-spring overlay already cites PMID9758770 for physiological
    claims. This proposal is not independent publication evidence. The whole hot-spring
    record and its scientific adequacy were not audited here.
  accessed_at: '2026-12-13T11:13:48.641628Z'
  support: supports
  snapshot_sha256: ee0f6d7f7eff179b44e1e934c1c801524062a7e71f3199e16e9ef35e7bad81ed
assessments:
- assessment_id: A1
  area: identity
  topic: Spring feature and sampled organism context
  outcome: supported
  target_ids:
  - ENVO:00000027
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: Retain the spring identity and surface-landform parent. The sampled hot-spring
    component supplies one culture example without replacing the broad feature by
    water, a stream channel or an organism.
- assessment_id: A2
  area: graph
  topic: Joint treatment response in a historical isolate
  outcome: supported
  target_ids:
  - ENVO:00000027
  evidence_ids:
  - E4
  - E5
  - E6
  summary: The narrow qualitative response follows an explicit combined treatment
    in the original account. No separate oxygen or hydrogen effect, growth rate, effect
    size, significance, field flux or universal response is asserted. This is not
    added independent replication.
- assessment_id: A3
  area: scope
  topic: Source-defined seep scope
  outcome: concern
  target_ids:
  - ENVO:00000027
  evidence_ids:
  - E1
  - E3
  - E5
  summary: The unique ENVO annotation can be restored from EXACT to RELATED through
    the guarded table. The PREGO plural remains separate; no source collision is present
    for seep.
- assessment_id: A4
  area: provenance
  topic: One missing source taxon label
  outcome: concern
  target_ids:
  - ENVO:00000027
  evidence_ids:
  - E1
  - E2
  - E5
  summary: NCBITaxon:2738467 remains unlabeled in both the source row and the generated
    record. A current name is not invented or assigned from an unrelated study. All
    25 displayed source associations and 56 counted assertions remain unchanged.
- assessment_id: A5
  area: completeness
  topic: Private proposal awaits application
  outcome: concern
  target_ids:
  - ENVO:00000027
  evidence_ids:
  - E5
  summary: The graph and annotation repair are privately verified but unapplied. The
    broader corpus goal remains incomplete.
findings:
- finding_id: F1
  issue_key: envo-00000027-isolate-growth-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported spring-isolate response is not maintained
  description: The current owner lacks a graph; the bounded private culture response
    awaits actual application and full acceptance.
  target_ids:
  - ENVO:00000027
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spring.yaml
    role: Potential authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing bounded culture example; no universal
    spring response is implied.
- finding_id: F2
  issue_key: envo-00000027-seep-source-scope
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Seep is emitted with an over-broad equivalence claim
  description: The original spring stanza makes seep a related synonym. The generated
    exact scope incorrectly treats the terms as equivalent.
  target_ids:
  - ENVO:00000027
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E3
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact guarded synonym scope correction
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: An exact synonym asserts identity equivalence beyond the original
    RELATED scope.
- finding_id: F3
  issue_key: envo-00000027-prego-2738467-missing-label
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: One PREGO association lacks its source label
  description: The source and generated NCBITaxon:2738467 association have no taxon_label.
    The graph proposal does not resolve that provenance gap.
  target_ids:
  - ENVO:00000027
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source-attributed taxon label provenance
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: The blank source label is a bounded provenance defect; source
    occurrence identity is retained.
actions:
- action_id: R1
  description: After fixed53 acceptance, preserve the review and apply the bounded
    graph and exact seep annotation row.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000027
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/spring.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact guarded synonym scope correction
  generator: Native overlay and annotation loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current source hashes and all finding heads; persist the native scientific
    proposal before mutation.
  - Append one actual graph event, one exact annotation row and two native histories.
  - Force and read the whole canary; regenerate without pruning, inspect complete
    record/site differences and run causal, strict, evidence, ontology, corpus, product
    and full QC.
  - Commit accepted work and save an applied follow-up before resolving F1 or F2.
    Keep F3 open and preserve shared-source and replication limits.
- action_id: R2
  description: Verify the unlabeled source taxon identity before proposing any label
    repair.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000027
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source-attributed taxon label provenance
  acceptance_checks:
  - Check authoritative current taxon identity and original PREGO provenance; distinguish
    an absent source label from an obsolete or merged identifier.
  - If a supported native correction is available, preserve the original association
    and assertion unit, regenerate and validate. Otherwise retain the scoped finding.
limitations:
- Same-agent partial review, not independent peer review or exhaustive spring mechanism
  coverage.
- The whole current record, private candidate/projection/difference, all 42 selected
  native rows, four original ontology stanzas and exact annotation row were read.
- Source reading covers selected original cultivation and result sections. The entire
  paper, raw data, replication and figure pixels were not independently audited. The
  selected joint-treatment statement is textual and no figure-derived value is adopted.
- The historical isolate label is retained without asserting a current culture-collection
  accession equivalence. The paper is reused by the existing hot-spring overlay; this
  adds no independent experiment.
- All 25 displayed PREGO associations remain attributed to that source. The 56 TAXON
  count is not a new organism/sample count or a laboratory replication count.
- One blank source taxon label remains unresolved. No occurrence or microbial mediator
  is inferred from the cultured-isolate result.
- The library list returned an empty catalog result and get ended in generic failure;
  this does not prove global absence or an authentication cause. The native ladder
  encountered a publisher 403; an ordinary public PMC request then returned a validated
  original.
- The article asserts ASM copyright without an established redistribution licence.
  Original HTML and derived text remain private local evidence; no ingest, publication
  or shared-status claim.
- Hidden/ignored-inclusive overlay search and native loading found no target graph.
  No exact native target review was found; incidental review references are recorded
  in the baseline.
- The current annotation loader requires every field, including expected, to be nonempty.
  It cannot repair this blank taxon label through the existing guarded table; no implementation
  change or invented expected value is introduced.
- No maintained mutation, actual event/history, canonical save, commit or applied
  acceptance occurred. Fixed53 is unchanged.
links:
- https://doi.org/10.1128/AEM.64.10.3576-3583.1998
- https://pmc.ncbi.nlm.nih.gov/articles/PMC106467/
- .temp/soil-causal-20261210/spring-huber1998-projection-proof.json
- .temp/soil-causal-20261210/spring-huber1998-source-reading.json
```
