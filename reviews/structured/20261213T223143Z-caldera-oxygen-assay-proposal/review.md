# Caldera: oxygen-dependent respiration in a soil isolate

- Review: 20261213T223143Z-caldera-oxygen-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T22:23:22Z
- Finished UTC: 2026-12-13T22:31:43.194796Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private proposal adds an oxygen-dependent whole-cell respiration response from a caldera soil isolate and restores the original RELATED scope of crater. It preserves the canonical habitat and existing source assertions.

## Scope And Provenance

One caldera owner, its exact PREGO/ontology inputs, and one laboratory respiratory comparison.

Selection: ENVO:00000096 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000096 | data/habitats/terrestrial/caldera.yaml | generated | caldera |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000096 | Focused validation passed; log SHA256 be6520c95ff5b52e642855a160b93304a721507974a523b56116d5a0db447e06. |
| current-strict | passed | True | ENVO:00000096 | Focused validation passed; log SHA256 77bedc515624b0ff4930280ce20367d026cdfdccbd7cceb5b8d1e1ef781b8b20. |
| projection-strict | passed | True | ENVO:00000096 | Focused validation passed; log SHA256 75cda9a5f475f2d4487ba665a5a8bfd63a35b6a0629df0df1cd4e54031546fc3. |
| Complete-concept isolation | passed | True | ENVO:00000096 | All3217 other complete concepts remain unchanged. |
| Applied quality gate | unavailable | True | ENVO:00000096 | Private proposal only; current full QC belongs to the preceding committed batch. |
| Applied ontology correspondence | unavailable | True | ENVO:00000096 | Private proposal only; current full QC belongs to the preceding committed batch. |

## Scientific And Domain Assessments

### Canonical identity and superclass

identity: supported. Targets: ENVO:00000096.

Preserve caldera identity and the original crater superclass; no reclassification or merge.

### Imported crater synonym scope

identity: concern. Targets: ENVO:00000096.

Crater should be RELATED according to the original source; a single native correction row is ready.

### Oxygen-dependent laboratory respiration

graph: supported. Targets: ENVO:00000096.

A defined dissolvedO2 contrast supports higher H2-supportedO2 consumption under the lowerO2 condition in the selected cell suspension. The graph preserves the measured endpoint and culture history.

### Partial review and unapplied graph

completeness: concern. Targets: ENVO:00000096.

The native record remains graphless. Existing PREGO taxa are preserved but not independently re-audited here; no exhaustive mechanism-coverage claim.

## Findings

### F1: An imported synonym has overly strong scope

minor / open / confirmed; issue key: caldera-crater-synonym-scope.

Restore crater from EXACT to the original RELATED scope.

### F2: A supported isolate respiration response is absent

minor / open / confirmed; issue key: caldera-causal-graph-gap.

Add the Table1 rowg oxygen comparison with the stated culture history and assay endpoint.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed assay example and synonym correction after preceding acceptance.

- Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
- Apply only the reviewed overlay and one exact annotation row; preserve identity, parent, source assertions, taxa, other synonyms and lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force and read the complete canary, regenerate corpus/site, inspect changes and pass reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1-F2; retain all experimental and review-coverage limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/caldera.yaml; Complete maintained record | supports | EXACT/SEEDED caldera with crater superclass, three TAXON assertions and three ranked taxa; no graph. Existing identity/provenance/lifecycle remain unchanged. |
| E2 | .temp/soil-causal-20261210/caldera-polg2014-private/exact-context.json; PATHS475; PREGO habitat456 and taxa3824-3826; ontology6683/7091; subclass4727 | supports | All exact captured rows read. Native owner/mint search in four trees included hidden/ignored files and returned no matches. Crater has no PATHS row; no global file-absence claim. |
| E3 | https://doi.org/10.3389/fmicb.2019.02352; Methods p3; Results p4; Table1 row markedg and footnotes p5 | supports | Methane-grown oxygen-limited4AC cells without pre-aeration have higher H2-supportedO2 consumption below40micromolar chamberO2 than at100micromolar. The table reports duplicate assay measurements differing by at most10percent. |
| E4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6813726/fullTextXML; Complete Results, Discussion and Conclusion; exact DOI/PMCID and permissions | supports | Native EuropePMC JATS confirms article identity andCCBY4.0. Wholecell physiology and gene annotation are distinguished from direct perturbation of the proposed enzyme. |
| E5 | .temp/soil-causal-20261210/caldera-mohammadi2019-source-reading.json; Original source reading and selected comparison | supports | Primary Methods directly identify the isolate origin as Solfatara soil within the CampiFlegrei caldera. The graph uses one Table1 comparison, with no field extrapolation, universal oxygen threshold, direct hydrogenase-gene claim or PREGO-taxon attribution. |
| E6 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original ENVO release2026-10-23; complete caldera and crater stanzas | supports | Crater has RELATED scope in the original caldera stanza and is also the original superclass. Restore the imported annotation scope without refreshing raw ontology data. |
| E7 | .temp/soil-causal-20261210/caldera-mohammadi2019-projection-proof.json; One exact annotation append and one overlay projection | supports | Whole current/projection/diff and focused logs read. One graph and one synonym change only; all3217 other concepts unchanged. No actual event/history or maintained mutation. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- Wholecell laboratory assay from one cultured soil isolate. Duplicate assay measurements do not establish independent field replication; no Table1 significance test is claimed.
- O2 consumption withH2 is the measured endpoint. No directH2 flux substitution, field rate, universal oxygen optimum/threshold or methane mitigation estimate.
- Genome annotation and physiology are not direct perturbation of the specific hydrogenase. No causal gene/protein edge, new taxon accession or assignment to the three PREGO taxa. Existing taxon associations were not independently re-audited.
- Original Methods, full Table1 pixels and assay Results read; complete Results/Discussion/Conclusion read in JATS. Molecular phylogeny, all references, supplement and raw data were not assessed.
- Both exact article originals areCCBY4.0 and locally validated. pdf ingest exit2; verified durable import=True, verified sharing=False. fulltext registration has not started; no verified import/sharing claim. Preserve originals and truthful receipts; a generic exit1 does not establish whether internal import steps occurred.
- Library PDF and fulltext lookups failed generically; the latter also failed under sandbox escalation for the configured cache. Cause and remote availability remain undetermined. No library code, configuration or credentials were changed.
- No maintained edit, actual graph event, native history or canonical review save. Combined compatibility and fresh applied acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T223143Z-caldera-oxygen-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Caldera: oxygen-dependent respiration in a soil isolate'
started_at: '2026-12-13T22:23:22Z'
finished_at: '2026-12-13T22:31:43.194796Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of complete current/projected records,
    exact input rows, original ontology stanzas, primary assay Methods/Results and
    original Table1 pixels. No independent peer review.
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
  - path: data/habitats/terrestrial/caldera.yaml
    sha256: a86721ef29df51ac551cc7baffea01e16dc13fe7d81c64963f9ccbf078475272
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
- target_id: ENVO:00000096
  path: data/habitats/terrestrial/caldera.yaml
  label: caldera
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/caldera.yaml
    role: Maintained target input
summary: The private proposal adds an oxygen-dependent whole-cell respiration response
  from a caldera soil isolate and restores the original RELATED scope of crater. It
  preserves the canonical habitat and existing source assertions.
scope:
  description: One caldera owner, its exact PREGO/ontology inputs, and one laboratory
    respiratory comparison.
  selection: ENVO:00000096 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000096
  exclusions:
  - target: Crater, volcanic feature, soil and other geothermal owners
    reason: They remain distinct owners; this review does not apply the example to
      them.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/caldera-polg2014-private/caldera.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000096
  summary: Focused validation passed; log SHA256 be6520c95ff5b52e642855a160b93304a721507974a523b56116d5a0db447e06.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/caldera.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000096
  summary: Focused validation passed; log SHA256 77bedc515624b0ff4930280ce20367d026cdfdccbd7cceb5b8d1e1ef781b8b20.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/caldera-polg2014-private/projection-caldera.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000096
  summary: Focused validation passed; log SHA256 75cda9a5f475f2d4487ba665a5a8bfd63a35b6a0629df0df1cd4e54031546fc3.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_caldera_mohammadi2019.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000096
  summary: All3217 other complete concepts remain unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000096
  summary: Private proposal only; current full QC belongs to the preceding committed
    batch.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000096
  summary: Private proposal only; current full QC belongs to the preceding committed
    batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/caldera.yaml
  locator: Complete maintained record
  summary: EXACT/SEEDED caldera with crater superclass, three TAXON assertions and
    three ranked taxa; no graph. Existing identity/provenance/lifecycle remain unchanged.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: a86721ef29df51ac551cc7baffea01e16dc13fe7d81c64963f9ccbf078475272
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/caldera-polg2014-private/exact-context.json
  locator: PATHS475; PREGO habitat456 and taxa3824-3826; ontology6683/7091; subclass4727
  summary: All exact captured rows read. Native owner/mint search in four trees included
    hidden/ignored files and returned no matches. Crater has no PATHS row; no global
    file-absence claim.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: b7c7448416e3ab3a81e8a5ebf000db5da4b3fc7dafec7ccc95b1142965654253
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2019.02352
  locator: Methods p3; Results p4; Table1 row markedg and footnotes p5
  summary: Methane-grown oxygen-limited4AC cells without pre-aeration have higher
    H2-supportedO2 consumption below40micromolar chamberO2 than at100micromolar. The
    table reports duplicate assay measurements differing by at most10percent.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: c121205a794970d61c0064bc8adc54be97cacc18cc75940e2f0786703eb4be38
- evidence_id: E4
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6813726/fullTextXML
  locator: Complete Results, Discussion and Conclusion; exact DOI/PMCID and permissions
  summary: Native EuropePMC JATS confirms article identity andCCBY4.0. Wholecell physiology
    and gene annotation are distinguished from direct perturbation of the proposed
    enzyme.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: ae4d1bef71c597bb0c82f73d63c69b86311c29d52b346a018adaef161eb5646b
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/caldera-mohammadi2019-source-reading.json
  locator: Original source reading and selected comparison
  summary: Primary Methods directly identify the isolate origin as Solfatara soil
    within the CampiFlegrei caldera. The graph uses one Table1 comparison, with no
    field extrapolation, universal oxygen threshold, direct hydrogenase-gene claim
    or PREGO-taxon attribution.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: d7ebaead5919792db9101e5801abb0a19249c51bacd3142e040143e61a803005
- evidence_id: E6
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original ENVO release2026-10-23; complete caldera and crater stanzas
  summary: Crater has RELATED scope in the original caldera stanza and is also the
    original superclass. Restore the imported annotation scope without refreshing
    raw ontology data.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/caldera-mohammadi2019-projection-proof.json
  locator: One exact annotation append and one overlay projection
  summary: Whole current/projection/diff and focused logs read. One graph and one
    synonym change only; all3217 other concepts unchanged. No actual event/history
    or maintained mutation.
  accessed_at: '2026-12-13T22:31:43.194796Z'
  support: supports
  snapshot_sha256: 1025fe05b4f865f1f3aff76a35fb0184153e244f466eea9415ee69324153941b
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical identity and superclass
  outcome: supported
  target_ids:
  - ENVO:00000096
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Preserve caldera identity and the original crater superclass; no reclassification
    or merge.
- assessment_id: A2
  area: identity
  topic: Imported crater synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000096
  evidence_ids:
  - E1
  - E6
  - E7
  summary: Crater should be RELATED according to the original source; a single native
    correction row is ready.
- assessment_id: A3
  area: graph
  topic: Oxygen-dependent laboratory respiration
  outcome: supported
  target_ids:
  - ENVO:00000096
  evidence_ids:
  - E3
  - E4
  - E5
  - E7
  summary: A defined dissolvedO2 contrast supports higher H2-supportedO2 consumption
    under the lowerO2 condition in the selected cell suspension. The graph preserves
    the measured endpoint and culture history.
- assessment_id: A4
  area: completeness
  topic: Partial review and unapplied graph
  outcome: concern
  target_ids:
  - ENVO:00000096
  evidence_ids:
  - E1
  - E5
  - E7
  summary: The native record remains graphless. Existing PREGO taxa are preserved
    but not independently re-audited here; no exhaustive mechanism-coverage claim.
findings:
- finding_id: F1
  issue_key: caldera-crater-synonym-scope
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: An imported synonym has overly strong scope
  description: Restore crater from EXACT to the original RELATED scope.
  target_ids:
  - ENVO:00000096
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional mechanism-coverage concerns;
    identity and source provenance remain intact. Resolution requires accepted application.
- finding_id: F2
  issue_key: caldera-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported isolate respiration response is absent
  description: Add the Table1 rowg oxygen comparison with the stated culture history
    and assay endpoint.
  target_ids:
  - ENVO:00000096
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/caldera.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized synonym-scope and optional mechanism-coverage concerns;
    identity and source provenance remain intact. Resolution requires accepted application.
actions:
- action_id: R1
  description: Apply the reviewed assay example and synonym correction after preceding
    acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000096
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/caldera.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation correction and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
  - Apply only the reviewed overlay and one exact annotation row; preserve identity,
    parent, source assertions, taxa, other synonyms and lifecycle.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force and read the complete canary, regenerate corpus/site, inspect changes and
    pass reproduction, ontology correspondence and fresh full QC.
  - Save an applied scientific follow-up before resolving F1-F2; retain all experimental
    and review-coverage limits.
limitations:
- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- Wholecell laboratory assay from one cultured soil isolate. Duplicate assay measurements
  do not establish independent field replication; no Table1 significance test is claimed.
- O2 consumption withH2 is the measured endpoint. No directH2 flux substitution, field
  rate, universal oxygen optimum/threshold or methane mitigation estimate.
- Genome annotation and physiology are not direct perturbation of the specific hydrogenase.
  No causal gene/protein edge, new taxon accession or assignment to the three PREGO
  taxa. Existing taxon associations were not independently re-audited.
- Original Methods, full Table1 pixels and assay Results read; complete Results/Discussion/Conclusion
  read in JATS. Molecular phylogeny, all references, supplement and raw data were
  not assessed.
- Both exact article originals areCCBY4.0 and locally validated. pdf ingest exit2;
  verified durable import=True, verified sharing=False. fulltext registration has
  not started; no verified import/sharing claim. Preserve originals and truthful receipts;
  a generic exit1 does not establish whether internal import steps occurred.
- Library PDF and fulltext lookups failed generically; the latter also failed under
  sandbox escalation for the configured cache. Cause and remote availability remain
  undetermined. No library code, configuration or credentials were changed.
- No maintained edit, actual graph event, native history or canonical review save.
  Combined compatibility and fresh applied acceptance remain required.
links:
- .temp/soil-causal-20261210/caldera-mohammadi2019-projection-proof.json
- .temp/soil-causal-20261210/caldera-mohammadi2019-projection-reading.json
- .temp/soil-causal-20261210/caldera-mohammadi2019-source-reading.json
- .temp/soil-causal-20261210/caldera-annotation-preparation.json
```
