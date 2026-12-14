# Bank: a scoped glucose response, synonym scopes and a source-association concern

- Review: 20261213T220615Z-bank-glucose-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T21:51:04Z
- Finished UTC: 2026-12-13T22:06:15.863526Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private proposal restores two imported synonym scopes and adds the siteA glucose response from a riverbank-soil microcosm experiment. The pre-existing PREGO taxon association conflicts with reported seawater isolation and remains unresolved.

## Scope And Provenance

One bank owner, its exact PREGO inputs and one experimental contrast.

Selection: ENVO:00000141 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000141 | data/habitats/terrestrial/bank.yaml | generated | bank |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000141 | Focused validation passed; log SHA256 d43b005607bc182e53b1fa36bad68347c781be9b57882f97d60bc13496116d24. |
| current-strict | passed | True | ENVO:00000141 | Focused validation passed; log SHA256 b7fb55c919bef210cb5b7c8c6de4158be6f3a18073958c8f1d91fa45f9146f50. |
| projection-strict | passed | True | ENVO:00000141 | Focused validation passed; log SHA256 04fa5fe11af265f7cb9c64cb80045a932892d1b274c4d4e61b1f3179b608c387. |
| Complete-concept isolation | passed | True | ENVO:00000141 | All3217 other complete concepts remain unchanged. |
| Applied quality gate | unavailable | True | ENVO:00000141 | Private proposal only. The active QC belongs to the preceding committed batch. |
| Applied ontology correspondence | unavailable | True | ENVO:00000141 | Private proposal only. The active QC belongs to the preceding committed batch. |

## Scientific And Domain Assessments

### Habitat identity and hierarchy

identity: supported. Targets: ENVO:00000141.

The canonical sloping-watercourse-margin identity and slope superclass remain intact.

### Imported synonym scopes

identity: concern. Targets: ENVO:00000141.

Restore mount to BROAD and shore to RELATED using two exact native correction rows.

### Experimental glucose response

graph: supported. Targets: ENVO:00000141.

The siteA substrate contrast supports the measured assay response. No universal rate, environmental optimum, molecular mediator or taxon attribution is asserted.

### Existing taxon association

provenance: concern. Targets: ENVO:00000141.

Reported seawater isolation conflicts with treating DSM18339 as characteristic evidence for this bank identity. Exact upstream provenance must be traced before correcting the association; preserve counts until that work is complete.

### Unapplied proposal and retained gap

completeness: concern. Targets: ENVO:00000141.

The native record remains graphless and the provenance concern remains open. This is partial scientific review, not complete mechanism coverage.

## Findings

### F1: Two imported synonyms have overly strong scopes

minor / open / confirmed; issue key: bank-imported-synonym-scopes.

Restore the exact original ENVO scopes for mount and shore.

### F2: A supported riverbank assay is absent

minor / open / confirmed; issue key: bank-causal-graph-gap.

Add the siteA microcosm response and explicit laboratory endpoint.

### F3: The taxon association conflicts with reported seawater isolation

minor / open / confirmed; issue key: bank-prego-seawater-association.

Trace the exact PREGO source edge and underlying isolation record, then design a provenance-preserving correction if warranted. The geographic-wording explanation is an inference, not a verified extraction trace.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed graph and synonym corrections after preceding acceptance.

- Wait for preceding fixed53 QC acceptance; refresh source pins and finding heads.
- Apply only the reviewed overlay and two exact annotation rows; preserve identity, source assertion and taxon association.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force and inspect the complete canary, regenerate corpus/site, inspect changes, and pass reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1-F2; retain F3 open and all experimental limits.

### R2

Trace the upstream DSM18339 association before proposing a source correction.

- Inspect the exact PREGO edge and primary isolation provenance.
- Use an authorized provenance-preserving correction surface; do not silently delete the taxon or alter source counts.
- Validate and review any separate change before resolving F3.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/bank.yaml; Complete maintained record | supports | EXACT/SEEDED bank with slope parent, one TAXON assertion and DSM18339 association; no graph. Existing provenance fields are preserved. |
| E2 | .temp/soil-causal-20261210/bank-uchida2018-private/exact-context.json; PATHS496; PREGO habitat668 and taxon4137; ontology6726/7159; subclass4772/4773 | supports | All captured rows read. Hidden/ignored-inclusive owner/mint search found no text match in the four named native trees. The incoming stream-bank edge is not an additional parent. |
| E3 | https://doi.org/10.1155/2018/2530946; Methods2.1,2.3,2.5; Results3.2; Figure1a, original pages2-4 | supports | Original methods and figure support the siteA glucose-plus-nitrate versus nitrate-only assay contrast. The siteB nitrate-only bar shares significance letters with the combined treatment, so that site is excluded. |
| E4 | .temp/soil-causal-20261210/bank-uchida2018-source-reading.json; Original-page reading and scope | supports | Acetylene-blocked laboratory endpoint; composite soil and assay replication retained. The separate48h community experiment, pH regression and inconsistent published rate units do not enter the graph. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original ENVO release2026-10-23; complete bank and slope stanzas | supports | Bank has mount as BROAD and shore as RELATED. Slope is its superclass; channel is a part-of context. No raw ontology refresh. |
| E6 | https://www.dsmz.de/collection/catalogue/details/culture/DSM-18339; Identity, strain aliases and isolation metadata | supports | DSM18339 equals Y-2 and is reported from surface seawater near Haitian Dock, Xiamen. West bank of Taiwan Strait is geographic wording, not proof of sampling a sloping watercourse margin. |
| E7 | https://bacdive.dsmz.de/strain/13832; Identity and Isolation, sampling and environmental information | supports | BacDive connects the strain to NCBITaxon1121479 and repeats surface seawater as the isolation material. |
| E8 | https://doi.org/10.1099/ijs.0.000901-0; Tan et al.2009; publisher abstract | supports | Matching type-strain aliases identify Y-2, reported from Taiwan Strait seawater. Full article and supplements were not inspected. |
| E9 | .temp/soil-causal-20261210/bank-provenance-followup.json; Native correction implementation and bounded upstream search | supports | The annotation implementation accepts synonym types or taxon labels, not association exclusion. The configured upstream edge file was absent; the broader hidden/ignored-inclusive search was interrupted after permission errors. No global absence or precise PREGO extraction cause is claimed. |
| E10 | .temp/soil-causal-20261210/bank-uchida2018-projection-proof.json; Two annotation appends and one graph projection | supports | Complete current/projection/diff and focused logs read; no maintained edit, actual graph event or native session history exists yet. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- One composite siteA topsoil sample with three assay replicates; no independent field replication or universal bank response.
- The endpoint is laboratory denitrification potential under acetylene, not ambient N2O emission or directly measured N2 flux. No mediator taxon/gene or pH causal mechanism is added.
- Original assay Methods/Results and Figure1 pixels were read. Supplements, all references and raw numerical data were not reviewed; no exact rate is curated.
- The disputed pre-existing taxon association remains. DSMZ/BacDive metadata and the Tan2009 abstract support seawater origin; the exact upstream PREGO extraction cause is unresolved. The broader source-file search was incomplete due to permission errors and interruption.
- The unchanged Uchida2018 article is locally validated under its explicit Creative Commons Attribution statement; version is unspecified. Library ingestion exited1 with a generic error, so durable library import and publication are not verified. The original is preserved and no retry was made.
- No maintained edit, actual graph event, native history or canonical review save has occurred. Combined compatibility and fresh applied acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T220615Z-bank-glucose-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Bank: a scoped glucose response, synonym scopes and a source-association concern'
started_at: '2026-12-13T21:51:04Z'
finished_at: '2026-12-13T22:06:15.863526Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent inspection of complete current and projected
    records, exact inputs, original assay pages and Figure1 pixels, ontology stanzas
    and primary strain-isolation metadata. No independent peer review.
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
  - path: conf/sources.yaml
    sha256: a8e069f9278068b57fa234f43e03c8d893f857827b83fd10cfa92d6815aed642
    role: context
  - path: curation/decisions.tsv
    sha256: 8c1ca9baf3fb75c5ab6a796d64db4ace6f0727c73e21f9adff5e2e7fc80c7a4a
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
  - path: data/habitats/terrestrial/bank.yaml
    sha256: 356b707ade8825cda7d74d35671aa81c6844772901669fdd8ffb9955717cd561
    role: target
  - path: data/habitats/terrestrial/slope.yaml
    sha256: d6127a034b03df1ca8d9526c4e64910796a1684c5766a663553dff9b5be4fe4f
    role: context
  - path: data/raw/MANIFEST.yaml
    sha256: 4657672d429be35e551ceef4a1204ab0a8120558ce63e2a2b74188eee94b8480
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
  - path: src/habitatmech/curate/record_annotation_corrections.py
    sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
    role: context
  - path: src/habitatmech/extract.py
    sha256: 4d9397bda649381a5daf81937369531c6dc8b4518d6c7047e6f3f14e605bf860
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000141
  path: data/habitats/terrestrial/bank.yaml
  label: bank
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
summary: The private proposal restores two imported synonym scopes and adds the siteA
  glucose response from a riverbank-soil microcosm experiment. The pre-existing PREGO
  taxon association conflicts with reported seawater isolation and remains unresolved.
scope:
  description: One bank owner, its exact PREGO inputs and one experimental contrast.
  selection: ENVO:00000141 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000141
  exclusions:
  - target: Slope, stream bank and other river-associated owners
    reason: Related or broader habitat types remain distinct; this review does not
      apply the example to other owners.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/bank-uchida2018-private/bank.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: Focused validation passed; log SHA256 d43b005607bc182e53b1fa36bad68347c781be9b57882f97d60bc13496116d24.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/bank.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: Focused validation passed; log SHA256 b7fb55c919bef210cb5b7c8c6de4158be6f3a18073958c8f1d91fa45f9146f50.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/bank-uchida2018-private/projection-bank.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: Focused validation passed; log SHA256 04fa5fe11af265f7cb9c64cb80045a932892d1b274c4d4e61b1f3179b608c387.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_bank_uchida2018.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000141
  summary: All3217 other complete concepts remain unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000141
  summary: Private proposal only. The active QC belongs to the preceding committed
    batch.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000141
  summary: Private proposal only. The active QC belongs to the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/bank.yaml
  locator: Complete maintained record
  summary: EXACT/SEEDED bank with slope parent, one TAXON assertion and DSM18339 association;
    no graph. Existing provenance fields are preserved.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: 356b707ade8825cda7d74d35671aa81c6844772901669fdd8ffb9955717cd561
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/bank-uchida2018-private/exact-context.json
  locator: PATHS496; PREGO habitat668 and taxon4137; ontology6726/7159; subclass4772/4773
  summary: All captured rows read. Hidden/ignored-inclusive owner/mint search found
    no text match in the four named native trees. The incoming stream-bank edge is
    not an additional parent.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: 91517b0861aedb4bb581d0469657060926f7cd8b4cd824bc62fbdb0aa72dc420
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1155/2018/2530946
  locator: Methods2.1,2.3,2.5; Results3.2; Figure1a, original pages2-4
  summary: Original methods and figure support the siteA glucose-plus-nitrate versus
    nitrate-only assay contrast. The siteB nitrate-only bar shares significance letters
    with the combined treatment, so that site is excluded.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: d9721f5b55993299e01412e66429ed410bc1f232daae02bc0c2c523dafa7fd6d
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/bank-uchida2018-source-reading.json
  locator: Original-page reading and scope
  summary: Acetylene-blocked laboratory endpoint; composite soil and assay replication
    retained. The separate48h community experiment, pH regression and inconsistent
    published rate units do not enter the graph.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: c8a4a02634dbb6aee7ca648b7f845278b710f3efdaa783314f02b95e25d05979
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original ENVO release2026-10-23; complete bank and slope stanzas
  summary: Bank has mount as BROAD and shore as RELATED. Slope is its superclass;
    channel is a part-of context. No raw ontology refresh.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: primary_source
  reference: https://www.dsmz.de/collection/catalogue/details/culture/DSM-18339
  locator: Identity, strain aliases and isolation metadata
  summary: DSM18339 equals Y-2 and is reported from surface seawater near Haitian
    Dock, Xiamen. West bank of Taiwan Strait is geographic wording, not proof of sampling
    a sloping watercourse margin.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
- evidence_id: E7
  kind: primary_source
  reference: https://bacdive.dsmz.de/strain/13832
  locator: Identity and Isolation, sampling and environmental information
  summary: BacDive connects the strain to NCBITaxon1121479 and repeats surface seawater
    as the isolation material.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.000901-0
  locator: Tan et al.2009; publisher abstract
  summary: Matching type-strain aliases identify Y-2, reported from Taiwan Strait
    seawater. Full article and supplements were not inspected.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/bank-provenance-followup.json
  locator: Native correction implementation and bounded upstream search
  summary: The annotation implementation accepts synonym types or taxon labels, not
    association exclusion. The configured upstream edge file was absent; the broader
    hidden/ignored-inclusive search was interrupted after permission errors. No global
    absence or precise PREGO extraction cause is claimed.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: 025f1ec877ac6a371b38d8635b4cffdb39ff59a14f5c4b4876bdf6856d24b984
- evidence_id: E10
  kind: validation
  reference: .temp/soil-causal-20261210/bank-uchida2018-projection-proof.json
  locator: Two annotation appends and one graph projection
  summary: Complete current/projection/diff and focused logs read; no maintained edit,
    actual graph event or native session history exists yet.
  accessed_at: '2026-12-13T22:06:15.863526Z'
  support: supports
  snapshot_sha256: abfb9dd460c728842a1221faf620b92c0aa5d4706cc3136ae19368e6ff7266d5
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat identity and hierarchy
  outcome: supported
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The canonical sloping-watercourse-margin identity and slope superclass
    remain intact.
- assessment_id: A2
  area: identity
  topic: Imported synonym scopes
  outcome: concern
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E5
  - E10
  summary: Restore mount to BROAD and shore to RELATED using two exact native correction
    rows.
- assessment_id: A3
  area: graph
  topic: Experimental glucose response
  outcome: supported
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E3
  - E4
  - E10
  summary: The siteA substrate contrast supports the measured assay response. No universal
    rate, environmental optimum, molecular mediator or taxon attribution is asserted.
- assessment_id: A4
  area: provenance
  topic: Existing taxon association
  outcome: concern
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E8
  - E9
  summary: Reported seawater isolation conflicts with treating DSM18339 as characteristic
    evidence for this bank identity. Exact upstream provenance must be traced before
    correcting the association; preserve counts until that work is complete.
- assessment_id: A5
  area: completeness
  topic: Unapplied proposal and retained gap
  outcome: concern
  target_ids:
  - ENVO:00000141
  evidence_ids:
  - E1
  - E9
  - E10
  summary: The native record remains graphless and the provenance concern remains
    open. This is partial scientific review, not complete mechanism coverage.
findings:
- finding_id: F1
  issue_key: bank-imported-synonym-scopes
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Two imported synonyms have overly strong scopes
  description: Restore the exact original ENVO scopes for mount and shore.
  target_ids:
  - ENVO:00000141
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation, optional graph and source-association
    concerns do not change canonical identity. The graph does not assign the disputed
    taxon as a mediator. F3 remains open after the proposed application.
- finding_id: F2
  issue_key: bank-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported riverbank assay is absent
  description: Add the siteA microcosm response and explicit laboratory endpoint.
  target_ids:
  - ENVO:00000141
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation, optional graph and source-association
    concerns do not change canonical identity. The graph does not assign the disputed
    taxon as a mediator. F3 remains open after the proposed application.
- finding_id: F3
  issue_key: bank-prego-seawater-association
  category: provenance
  severity: minor
  status: open
  certainty: confirmed
  title: The taxon association conflicts with reported seawater isolation
  description: Trace the exact PREGO source edge and underlying isolation record,
    then design a provenance-preserving correction if warranted. The geographic-wording
    explanation is an inference, not a verified extraction trace.
  target_ids:
  - ENVO:00000141
  field_paths:
  - characteristic_taxa
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation, optional graph and source-association
    concerns do not change canonical identity. The graph does not assign the disputed
    taxon as a mediator. F3 remains open after the proposed application.
actions:
- action_id: R1
  description: Apply the reviewed graph and synonym corrections after preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000141
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/bank.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation corrections and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 QC acceptance; refresh source pins and finding heads.
  - Apply only the reviewed overlay and two exact annotation rows; preserve identity,
    source assertion and taxon association.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force and inspect the complete canary, regenerate corpus/site, inspect changes,
    and pass reproduction, ontology correspondence and fresh full QC.
  - Save an applied scientific follow-up before resolving F1-F2; retain F3 open and
    all experimental limits.
- action_id: R2
  description: Trace the upstream DSM18339 association before proposing a source correction.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000141
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Source association requiring provenance review before any correction
  acceptance_checks:
  - Inspect the exact PREGO edge and primary isolation provenance.
  - Use an authorized provenance-preserving correction surface; do not silently delete
    the taxon or alter source counts.
  - Validate and review any separate change before resolving F3.
limitations:
- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- One composite siteA topsoil sample with three assay replicates; no independent field
  replication or universal bank response.
- The endpoint is laboratory denitrification potential under acetylene, not ambient
  N2O emission or directly measured N2 flux. No mediator taxon/gene or pH causal mechanism
  is added.
- Original assay Methods/Results and Figure1 pixels were read. Supplements, all references
  and raw numerical data were not reviewed; no exact rate is curated.
- The disputed pre-existing taxon association remains. DSMZ/BacDive metadata and the
  Tan2009 abstract support seawater origin; the exact upstream PREGO extraction cause
  is unresolved. The broader source-file search was incomplete due to permission errors
  and interruption.
- The unchanged Uchida2018 article is locally validated under its explicit Creative
  Commons Attribution statement; version is unspecified. Library ingestion exited1
  with a generic error, so durable library import and publication are not verified.
  The original is preserved and no retry was made.
- No maintained edit, actual graph event, native history or canonical review save
  has occurred. Combined compatibility and fresh applied acceptance remain required.
links:
- .temp/soil-causal-20261210/bank-uchida2018-projection-proof.json
- .temp/soil-causal-20261210/bank-uchida2018-projection-reading.json
- .temp/soil-causal-20261210/bank-uchida2018-source-reading.json
- .temp/soil-causal-20261210/bank-provenance-followup.json
```
