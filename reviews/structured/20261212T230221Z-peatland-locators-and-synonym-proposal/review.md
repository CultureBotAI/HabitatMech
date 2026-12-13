# Peatland: figure-locator and typed-synonym repair proposals

- Review: 20261212T230221Z-peatland-locators-and-synonym-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T22:58:20.316347Z
- Finished UTC: 2026-12-12T23:02:21.597666Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two salt-response notes cite nonexistent Figure 2 panels, and five ontology synonyms have inflated exact scope. The current-base private proposal corrects both locators and the bog/wetland scopes while preserving all other records. Three overlapping-source synonyms remain unresolved. Nothing has been applied, and the ongoing corpus quality check has no terminal result.

## Scope And Provenance

Complete peatland record and overlay read as context; current scientific adjudication is limited to the two salt-response locators and five typed ontology synonym annotations. The twelve-edge mechanism review from earlier this goal is historical context, not a newly repeated full source audit.

Selection: Recover two concrete unfinished repairs from the earlier private peatland assessment, preserving its limitations and source ownership.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000044 | data/habitats/terrestrial/peatland.yaml | generated | peatland |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current repair validation 1 | passed | True | ENVO:00000044 | Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs/overlay-validation.log SHA256 47059e18909debc1683cb49c4f9e533b588471c3dc8bc36cf70eda5b45375872. Candidate validation is not application. |
| Current repair validation 2 | passed | True | ENVO:00000044 | Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs-current-strict.log SHA256 84000fec049a791f45466a9cd13d2c861b842e8d03bc27263ae8ac2b44badb57. Candidate validation is not application. |
| Current repair validation 3 | passed | True | ENVO:00000044 | Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs-projection-strict.log SHA256 ea38bc24ffed58ff652a4e023bdffae0491e206eaf51be5843f7ea315715eb11. Candidate validation is not application. |
| Complete current quality gate | unavailable | True | ENVO:00000044 | Session 18510 is still running against clean dc13. No terminal success is claimed; maintained files and HEAD remain unchanged. |

## Scientific And Domain Assessments

### Exact ecosystem and source ownership

identity: supported. Targets: ENVO:00000044.

The current record is ENVO:00000044 peatland, with a wetland-ecosystem parent and sole PREGO source. Neither candidate changes its identity, parent, source counts, taxa, protein examples or REVIEWED status.

### Figure 2 axes versus panel locators

evidence: concern. Targets: ENVO:00000044.

Figure 2A/2B are inaccurate. The proposed left-growth-rate and right-one-week-methane descriptions identify the actual series without altering claims, directions or node/edge IDs.

### Typed synonyms and source preservation

consistency: concern. Targets: ENVO:00000044.

All five exact scopes need correction. Bog and wetland can be repaired by exact guarded rows. Morass, muskeg and peat bog remain unresolved because the current representation cannot preserve both contributing sources after scope convergence.

### Bounded change to existing graphs

graph: supported. Targets: ENVO:00000044.

The two proposed strings are the only graph-content changes. Earlier complete mechanism assessment is retained as history; encoding links, isolate assays and PLFA carbon transfer are not newly inferred from source associations.

### Unapplied proposal and incomplete acceptance

completeness: unknown. Targets: ENVO:00000044.

Private projection and narrow validation passed, but full QC, maintained application, actual history, generated-product checks and later finding reconciliation remain pending.

## Findings

### F1: Five related or broad synonyms are emitted as exact

major / open / confirmed; issue key: peatland-ontology-synonym-scope-inflation.

Current ENVO types bog, morass, muskeg and peat bog as related and wetland as broad. The record emits all five as exact. Two guarded corrections pass native projection; the other three overlap PREGO related entries and need a non-lossy representation. Do not weaken guards or overwrite PREGO provenance to force the full correction.

### F2: Two evidence notes cite nonexistent Figure 2 panels

minor / open / confirmed; issue key: peatland-salt-response-figure-panel-locators.

Brauer 2011 Figure 2 is a single dual-axis plot. Two salt-response notes call it Figure 2A and Figure 2B. Replace those locators with Figure 2 and the corresponding axis without changing the supported response claims.

## Recommended Actions And Acceptance Checks

### R1

After the frozen acceptance sequence, compose the two verified bog/wetland rows into the then-current annotation table, preserving every existing byte and row. Keep the broader five-synonym finding open for the three unresolved source collisions.

- Apply only the two exact record/source/text/old-value corrections; retain all PREGO provenance and unchanged mire.
- Do not relax the collision guard or copy a stale complete table.
- Append actual session history, inspect the native canary and whole generated diff, and pass required validation, reproduction, products, rendering and QC.

### R2

Apply the two exact Figure 2 axis-locator replacements to the maintained overlay after current acceptance, preserving stable IDs and every other graph field.

- The only scientific-content changes are the two pinned evidence-note strings.
- Append one actual REVISE_CAUSAL_GRAPH event and appropriate append-only session history.
- Validate the overlay, inspect the regenerated target and complete the required gates before an applied finding disposition.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peatland.yaml; Whole current record and native overlay, read by complete components; both private locator changes read | supports | Peatland is the canonical wetland ecosystem with one reviewed PREGO source. The existing overlay contains two graphs, fourteen nodes and twelve edges. Two salt-response evidence notes say Figure 2A/2B; five ENVO synonyms are exact. |
| E2 | https://www.microbiologyresearch.org/docserver/fulltext/ijsem/61/1/45fig2.gif; Original Brauer et al. 2011 Figure 2 visually reinspected during the preceding current-base preparation | supports | One plot has left specific-growth-rate and right one-week-methane axes, with no A/B panels. Both responses remain nonzero at 50 mM nominal sodium. The proposal corrects only the locators and retains these qualitative limits. |
| E3 | https://doi.org/10.1099/ijs.0.021782-0; Retained publisher extraction: selected sodium-series Methods, Results and complete Figure 2 caption reread during current-base preparation | supports | The experiment raises sodium using NaCl in modified low-sodium supplemented medium. Caption series are specific growth rate and total methane after one week, with triplicate means and SEM. This combined salt intervention does not isolate sodium toxicity. No fresh complete-article or raw-data reanalysis is claimed. |
| E4 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00000044; Whole retained December 12 canonical nonobsolete ENVO response and its typed obo_synonym entries | supports | Bog, morass, muskeg and peat bog are related synonyms; wetland is broad. The current exact annotations conflict with that snapshot. Mire is left unchanged. This is a retained same-day snapshot, not a new network query. |
| E5 | .temp/soil-causal-20261210/peatland-current-repairs-native-rows.json; Complete exact owner/source-mint rows in maintained tables and source inventories, read directly including ignored paths | supports | PREGO.0c117348c7 is the sole reviewed source. Its 1419 TAXON assertions, score 3, two channels and capped 25 displayed associations remain unchanged. Morass, muskeg and peat bog already have PREGO related entries; NCBITaxon:8018 has an unchanged empty source label. |
| E6 | .temp/soil-causal-20261210/peatland-current-repairs-proof.json; Current-base combined native generation with private overlay and two-row annotation table; wrapper session 97992 actually exited zero | supports | Only peatland changes among 3218 complete concepts: two evidence-note strings, two synonym scopes and two projected annotation events. All 3217 other concepts are identical. No actual new graph event or maintained-file write occurred. The proposal contains one future graph revision and two future session histories. |
| E7 | src/habitatmech/curate/record_annotation_corrections.py; Exact synonym precondition and mutation branches; Concept synonym dictionary and emission in seed.py also read | supports | The guard requires exactly one matching text/source/old-scope entry. Concept stores one source per text/scope key. Relaxing that guard for the three overlapping aliases would overwrite provenance; the verified two-row subset does not do so. |
| E8 | .temp/soil-causal-20261210/peatland-current-applied-review-draft.yaml; Earlier private whole-record assessment, reading receipt, complete rendered human prose and all five finding descriptions | supports | The earlier private draft recorded three scoped local resolutions plus the two still-open repair findings. It was never saved. Its original source audit and gate status are historical; this new bounded review does not create terminal dispositions for those three saved predecessor findings. |

## Limits And Additional Notes

- Same-agent partial proposal review. Complete current record and candidate context were read, but full independent source verification of all twelve edges was not repeated in this narrow follow-up.
- No fresh UniProt lookup, Chen figure inspection, whole-article reading or raw-data reanalysis is claimed here. Earlier whole-record assessment remains a separate private artifact.
- The three previously saved mechanism/hierarchy findings are not superseded or silently retired by this two-finding proposal. A later applied assessment must explicitly reconcile their scoped local dispositions.
- The OLS snapshot was previously registered with exit 2, leaving Drive publication pending. No retry, new acquisition or new shared-copy claim occurred. User-designated local-only publications remain local.
- Three synonym collisions remain unresolved. The unchanged mire scope and the blank PREGO taxon label are not independently resolved by this proposal.
- Session 18510 has no observed terminal result. No maintained curation, native review save, actual history, commit, push, issue change or merge has occurred in this preparation.
- The proposal remains outside the fixed twenty-four-owner and twelve-owner application plans. Saving its review will not authorize silently enlarging either execution plan.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T230221Z-peatland-locators-and-synonym-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Peatland: figure-locator and typed-synonym repair proposals'
started_at: '2026-12-12T22:58:20.316347Z'
finished_at: '2026-12-12T23:02:21.597666Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-by-source follow-up of the earlier audit and
    current implementation; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/peatland.yaml
    sha256: a7754fca9d1e8eaff5ac75b037edbdfbc1f2d31a23f9d1cdab7c40cfbf3126e0
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 52c8b4db2241e9de6f0a318b9ff5d2031353027a13227d00d9bdf81955145f40
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/peatland.yaml
    sha256: 000199c99a056fcfc360a26ee50b039417606e583e073c10c3b5c956ff6f6bb7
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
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
- target_id: ENVO:00000044
  path: data/habitats/terrestrial/peatland.yaml
  label: peatland
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Two exact evidence locators
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded source-qualified synonym scopes
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generated-record ownership
summary: Two salt-response notes cite nonexistent Figure 2 panels, and five ontology
  synonyms have inflated exact scope. The current-base private proposal corrects both
  locators and the bog/wetland scopes while preserving all other records. Three overlapping-source
  synonyms remain unresolved. Nothing has been applied, and the ongoing corpus quality
  check has no terminal result.
scope:
  description: Complete peatland record and overlay read as context; current scientific
    adjudication is limited to the two salt-response locators and five typed ontology
    synonym annotations. The twelve-edge mechanism review from earlier this goal is
    historical context, not a newly repeated full source audit.
  selection: Recover two concrete unfinished repairs from the earlier private peatland
    assessment, preserving its limitations and source ownership.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000044
  exclusions:
  - target: Other habitat owners and the three earlier saved peatland mechanism/hierarchy
      findings
    reason: No neighboring owner is changed. Earlier finding dispositions are not
      renewed by this bounded proposal and require explicit reconciliation in a later
      applied review.
checks:
- check_id: C1
  name: Current repair validation 1
  command: just validate-causal .temp/soil-causal-20261210/peatland-current-repairs/peatland-overlay.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs/overlay-validation.log
    SHA256 47059e18909debc1683cb49c4f9e533b588471c3dc8bc36cf70eda5b45375872. Candidate
    validation is not application.
- check_id: C2
  name: Current repair validation 2
  command: just validate-strict data/habitats/terrestrial/peatland.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs-current-strict.log
    SHA256 84000fec049a791f45466a9cd13d2c861b842e8d03bc27263ae8ac2b44badb57. Candidate
    validation is not application.
- check_id: C3
  name: Current repair validation 3
  command: just validate-strict .temp/soil-causal-20261210/peatland-current-repairs/peatland.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000044
  summary: Actual subprocess exit 0; durable log .temp/soil-causal-20261210/peatland-current-repairs-projection-strict.log
    SHA256 ea38bc24ffed58ff652a4e023bdffae0491e206eaf51be5843f7ea315715eb11. Candidate
    validation is not application.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000044
  summary: Session 18510 is still running against clean dc13. No terminal success
    is claimed; maintained files and HEAD remain unchanged.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peatland.yaml
  locator: Whole current record and native overlay, read by complete components; both
    private locator changes read
  summary: Peatland is the canonical wetland ecosystem with one reviewed PREGO source.
    The existing overlay contains two graphs, fourteen nodes and twelve edges. Two
    salt-response evidence notes say Figure 2A/2B; five ENVO synonyms are exact.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 000199c99a056fcfc360a26ee50b039417606e583e073c10c3b5c956ff6f6bb7
- evidence_id: E2
  kind: primary_source
  reference: https://www.microbiologyresearch.org/docserver/fulltext/ijsem/61/1/45fig2.gif
  locator: Original Brauer et al. 2011 Figure 2 visually reinspected during the preceding
    current-base preparation
  summary: One plot has left specific-growth-rate and right one-week-methane axes,
    with no A/B panels. Both responses remain nonzero at 50 mM nominal sodium. The
    proposal corrects only the locators and retains these qualitative limits.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 5282bec53a147028cc309adbe1c86fb7be1bbb2d2ee585901218c86690910cbb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1099/ijs.0.021782-0
  locator: 'Retained publisher extraction: selected sodium-series Methods, Results
    and complete Figure 2 caption reread during current-base preparation'
  summary: The experiment raises sodium using NaCl in modified low-sodium supplemented
    medium. Caption series are specific growth rate and total methane after one week,
    with triplicate means and SEM. This combined salt intervention does not isolate
    sodium toxicity. No fresh complete-article or raw-data reanalysis is claimed.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 07e016df2c073dcf939221f3a44e2c79a31adc4821d0f2f17e7c55f644fc21f4
- evidence_id: E4
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00000044
  locator: Whole retained December 12 canonical nonobsolete ENVO response and its
    typed obo_synonym entries
  summary: Bog, morass, muskeg and peat bog are related synonyms; wetland is broad.
    The current exact annotations conflict with that snapshot. Mire is left unchanged.
    This is a retained same-day snapshot, not a new network query.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 96c248f2dd5bc3ba70841428be01979355186ed5de707f367edbc90a8a82167f
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/peatland-current-repairs-native-rows.json
  locator: Complete exact owner/source-mint rows in maintained tables and source inventories,
    read directly including ignored paths
  summary: PREGO.0c117348c7 is the sole reviewed source. Its 1419 TAXON assertions,
    score 3, two channels and capped 25 displayed associations remain unchanged. Morass,
    muskeg and peat bog already have PREGO related entries; NCBITaxon:8018 has an
    unchanged empty source label.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 621f8651f9fad4570332c387633ecd4fd313ac6063a436a84e8a2fa517c54711
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/peatland-current-repairs-proof.json
  locator: Current-base combined native generation with private overlay and two-row
    annotation table; wrapper session 97992 actually exited zero
  summary: 'Only peatland changes among 3218 complete concepts: two evidence-note
    strings, two synonym scopes and two projected annotation events. All 3217 other
    concepts are identical. No actual new graph event or maintained-file write occurred.
    The proposal contains one future graph revision and two future session histories.'
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 62c45f8385aabe5332750494822b29d2690e487d694c686814f30240d5f4d6c9
- evidence_id: E7
  kind: record_content
  reference: src/habitatmech/curate/record_annotation_corrections.py
  locator: Exact synonym precondition and mutation branches; Concept synonym dictionary
    and emission in seed.py also read
  summary: The guard requires exactly one matching text/source/old-scope entry. Concept
    stores one source per text/scope key. Relaxing that guard for the three overlapping
    aliases would overwrite provenance; the verified two-row subset does not do so.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 464e433a0167a9c41d3d69f3e9f0574aa7a27539c81839854f14bb7fbd4a303a
- evidence_id: E8
  kind: prior_review
  reference: .temp/soil-causal-20261210/peatland-current-applied-review-draft.yaml
  locator: Earlier private whole-record assessment, reading receipt, complete rendered
    human prose and all five finding descriptions
  summary: The earlier private draft recorded three scoped local resolutions plus
    the two still-open repair findings. It was never saved. Its original source audit
    and gate status are historical; this new bounded review does not create terminal
    dispositions for those three saved predecessor findings.
  accessed_at: '2026-12-12T23:02:21.597666Z'
  support: supports
  snapshot_sha256: 49fd8875fd49f9ba6e6675b50740dab92026dc126bf728e43d978c4d71553082
assessments:
- assessment_id: A1
  area: identity
  topic: Exact ecosystem and source ownership
  outcome: supported
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E5
  summary: The current record is ENVO:00000044 peatland, with a wetland-ecosystem
    parent and sole PREGO source. Neither candidate changes its identity, parent,
    source counts, taxa, protein examples or REVIEWED status.
- assessment_id: A2
  area: evidence
  topic: Figure 2 axes versus panel locators
  outcome: concern
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Figure 2A/2B are inaccurate. The proposed left-growth-rate and right-one-week-methane
    descriptions identify the actual series without altering claims, directions or
    node/edge IDs.
- assessment_id: A3
  area: consistency
  topic: Typed synonyms and source preservation
  outcome: concern
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  summary: All five exact scopes need correction. Bog and wetland can be repaired
    by exact guarded rows. Morass, muskeg and peat bog remain unresolved because the
    current representation cannot preserve both contributing sources after scope convergence.
- assessment_id: A4
  area: graph
  topic: Bounded change to existing graphs
  outcome: supported
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E1
  - E6
  - E8
  summary: The two proposed strings are the only graph-content changes. Earlier complete
    mechanism assessment is retained as history; encoding links, isolate assays and
    PLFA carbon transfer are not newly inferred from source associations.
- assessment_id: A5
  area: completeness
  topic: Unapplied proposal and incomplete acceptance
  outcome: unknown
  target_ids:
  - ENVO:00000044
  evidence_ids:
  - E6
  - E8
  summary: Private projection and narrow validation passed, but full QC, maintained
    application, actual history, generated-product checks and later finding reconciliation
    remain pending.
findings:
- finding_id: F1
  issue_key: peatland-ontology-synonym-scope-inflation
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Five related or broad synonyms are emitted as exact
  description: Current ENVO types bog, morass, muskeg and peat bog as related and
    wetland as broad. The record emits all five as exact. Two guarded corrections
    pass native projection; the other three overlap PREGO related entries and need
    a non-lossy representation. Do not weaken guards or overwrite PREGO provenance
    to force the full correction.
  target_ids:
  - ENVO:00000044
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record/source/text scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Fail-closed collision validation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym representation and native generation
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/1249
- finding_id: F2
  issue_key: peatland-salt-response-figure-panel-locators
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Two evidence notes cite nonexistent Figure 2 panels
  description: Brauer 2011 Figure 2 is a single dual-axis plot. Two salt-response
    notes call it Figure 2A and Figure 2B. Replace those locators with Figure 2 and
    the corresponding axis without changing the supported response claims.
  target_ids:
  - ENVO:00000044
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Two exact salt-response evidence notes
actions:
- action_id: R1
  description: After the frozen acceptance sequence, compose the two verified bog/wetland
    rows into the then-current annotation table, preserving every existing byte and
    row. Keep the broader five-synonym finding open for the three unresolved source
    collisions.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000044
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record/source/text scope correction
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Fail-closed collision validation
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Synonym representation and native generation
  generator: Native seeder and write_validated_habitat
  acceptance_checks:
  - Apply only the two exact record/source/text/old-value corrections; retain all
    PREGO provenance and unchanged mire.
  - Do not relax the collision guard or copy a stale complete table.
  - Append actual session history, inspect the native canary and whole generated diff,
    and pass required validation, reproduction, products, rendering and QC.
- action_id: R2
  description: Apply the two exact Figure 2 axis-locator replacements to the maintained
    overlay after current acceptance, preserving stable IDs and every other graph
    field.
  finding_ids:
  - F2
  target_ids:
  - ENVO:00000044
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peatland.yaml
    role: Two exact salt-response evidence notes
  generator: Native causal overlay loader and write_validated_habitat
  acceptance_checks:
  - The only scientific-content changes are the two pinned evidence-note strings.
  - Append one actual REVISE_CAUSAL_GRAPH event and appropriate append-only session
    history.
  - Validate the overlay, inspect the regenerated target and complete the required
    gates before an applied finding disposition.
limitations:
- Same-agent partial proposal review. Complete current record and candidate context
  were read, but full independent source verification of all twelve edges was not
  repeated in this narrow follow-up.
- No fresh UniProt lookup, Chen figure inspection, whole-article reading or raw-data
  reanalysis is claimed here. Earlier whole-record assessment remains a separate private
  artifact.
- The three previously saved mechanism/hierarchy findings are not superseded or silently
  retired by this two-finding proposal. A later applied assessment must explicitly
  reconcile their scoped local dispositions.
- The OLS snapshot was previously registered with exit 2, leaving Drive publication
  pending. No retry, new acquisition or new shared-copy claim occurred. User-designated
  local-only publications remain local.
- Three synonym collisions remain unresolved. The unchanged mire scope and the blank
  PREGO taxon label are not independently resolved by this proposal.
- Session 18510 has no observed terminal result. No maintained curation, native review
  save, actual history, commit, push, issue change or merge has occurred in this preparation.
- The proposal remains outside the fixed twenty-four-owner and twelve-owner application
  plans. Saving its review will not authorize silently enlarging either execution
  plan.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T124736Z-peatland-causal-and-parent-audit
  relationship: Historical mechanism and hierarchy context; this proposal adds two
    different findings and does not supersede its three finding dispositions.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/1249
```
