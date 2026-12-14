# Mineral deposit: scoped flowstone-isolate culture proposal

- Review: 20261214T040420Z-mineral-deposit-flowstone-culture-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-14T03:58:03Z
- Finished UTC: 2026-12-14T04:04:20Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A restricted flowstone-isolate precipitation example is supported under the broader mineral-deposit owner. The validated private graph remains unapplied. Separate collection evidence supports the inherited strain occurrence without assigning it a graph role.

## Scope And Provenance

Whole current record, exact ontology and PREGO rows, private graph projection and selected primary evidence.

Selection: ENVO:01000255 from the remaining terrestrial graphless inventory; outside the frozen 68-owner batch.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2df8c288b3e8f44b9980a2d033fbfe3a77028c09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000255 | data/habitats/terrestrial/mineral_deposit.yaml | generated | mineral deposit |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate | passed | True | ENVO:01000255 | Actual command exited 0; the complete output log and private projection were read. |
| just validate-strict | passed | True | ENVO:01000255 | Actual command exited 0; the complete output log and private projection were read. |
| just validate-causal | passed | True | ENVO:01000255 | Actual command exited 0; the complete output log and private projection were read. |
| just validate-strict | passed | True | ENVO:01000255 | Actual command exited 0; the complete output log and private projection were read. |
| Applied curation acceptance | unavailable | True | ENVO:01000255 | Actual events/history, forced canary, regeneration, full QC and applied scientific assessment remain pending. |

## Scientific And Domain Assessments

### Subtype and habitat scope

identity: supported. Targets: ENVO:01000255.

The frozen speleothem superclass relation supports this explicitly restricted carbonate-deposit example. The graph does not claim every mineral deposit yields equivalent isolates or responses.

### Experimental contrast and endpoint

graph: supported. Targets: ENVO:01000255.

Live-isolate cultures versus uninoculated and autoclaved-cell controls support qualitative detectable carbonate precipitation. Laboratory triplicates are not independent field sites. No enzyme, exclusive pathway, quantitative temperature response or field formation rate is inferred.

### Preservation of unrelated record fields

consistency: supported. Targets: ENVO:01000255.

Only causal_graphs differs. Definition, parent, category, synonyms, source count and unit, taxon annotation, native status and prior history are unchanged.

### Inherited strain correspondence and isolation provenance

evidence: supported. Targets: ENVO:01000255.

Current catalog and nomenclatural records support the identifier/name correspondence and isolation from an ore deposit. This is distinct from the Stiffe flowstone culture experiment and supplies no graph role for DSM 9293.

### Characteristic prevalence and synonym breadth

scope: unknown. Targets: ENVO:01000255.

Isolation provenance does not establish characteristic frequency or dominance across mineral deposits. Broad ore-deposit synonym equivalence is inherited without a new scientific endorsement.

## Findings

### F1: Supported flowstone-culture graph remains unapplied

minor / open / confirmed; issue key: mineral-deposit-supported-flowstone-culture-graph-not-applied.

The maintained record lacks the bounded graph represented by the inspected private candidate. Actual graph event, session history, forced canary, regeneration and applied acceptance remain outstanding.

## Recommended Actions And Acceptance Checks

### A1

After the frozen 68-owner batch, reconcile current findings and inputs and apply the scoped graph through its authoritative overlay.

- Recheck current source hashes and native finding heads before writing.
- Preserve the three nodes, two edges and explicit flowstone-subtype limits; append real native graph and session history.
- Inspect a forced canary and full generated diff; regenerate corpus and site and pass required applied checks.
- Save a linked applied scientific assessment without claiming a mechanism for DSM 9293 or resolving unknown prevalence and synonym breadth.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_deposit.yaml; Complete current record | supports | Graphless EXACT/SEEDED mineral-deposit record with a surface-landform parent, one PREGO TAXON assertion, one ranked Sulfobacillus strain association and its historical seed event. |
| E2 | data/raw/ontology_terms.tsv; Rows 7760 and 9375; ontology_subclass_edges.tsv rows 4971, 5966 and 7902; PATHS.tsv row 815 | supports | The frozen definition describes a feature unusually rich in minerals. Speleothem is a subtype of mineral deposit; this supports a restricted flowstone example, not a universal ore-deposit mechanism. |
| E3 | data/raw/prego_habitats.tsv; Row 720; prego_habitat_taxa.tsv row 8496 | supports | The single TAXON assertion, score, rank and candidate pool are preserved. They do not identify organisms in the carbonate-precipitation experiment. |
| E4 | DOI:10.5038/1827-806X.30.1.6; Ercole et al. (2001), previously read extracted original text pp. 69-79; Methods and Results pp. 72-75 | supports | The retained complete-text reading reports flowstone-isolate cultures, uninoculated and autoclaved-cell controls, laboratory triplicates and detectable carbonate precipitation absent from controls. This review reuses that inspected experiment; it is not independent replication or a new original-paper reading. |
| E5 | .temp/soil-causal-20261210/mineral-deposit-ercole-private/mineral_deposit.yaml; Complete private graph and generated projection | supports | Three nodes and two edges distinguish flowstone sampling context from the laboratory inoculation contrast and carbonate-crystal endpoint. |
| E6 | .temp/soil-causal-20261210/mineral-deposit-ercole-projection-proof.json; Four actual native checks and complete concept comparison | supports | All checks passed. Only this owner gains a graph; 3,217 other complete concepts are unchanged. No actual event, session history or maintained write occurred. |
| E7 | .temp/soil-causal-20261210/mineral-deposit-ercole-source-reading.json; Retained source reading, exact rows and access limitations | supports | The source receipt pins the earlier full extracted-text reading and scientific proposal. Its unverified taxon-provenance note is superseded narrowly by the later catalog follow-up. |
| E8 | https://www.dsmz.de/collection/catalogue/details/culture/DSM-9293; Strain identity, isolation, country, date and history fields | supports | The DSMZ catalog identifies DSM 9293 as the type strain isolated from a spontaneously heated ore deposit at the Nikolaev copper-zinc-pyrite deposit in Kazakhstan. |
| E9 | https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=929705; Complete returned taxonomy page | supports | NCBI taxid 929705 corresponds to Sulfobacillus thermosulfidooxidans DSM 9293 with AT-1 and VKM B-1269 synonyms. |
| E10 | https://www.lpsn.dsmz.de/species/sulfobacillus-thermosulfidooxidans; Complete short species page including type-strain entry | supports | LPSN lists the validly published correct name and DSM 9293 among type-strain identifiers. |
| E11 | .temp/soil-causal-20261210/mineral-deposit-taxon-source-followup.json; Catalog follow-up reading scope | supports | The follow-up also checks BacDive identity links, without auditing its predicted pathways or treating them as experimental evidence. Collection provenance and identifier correspondence are supported; frequency and ecological dominance remain unestablished. |

## Limits And Additional Notes

- Private unapplied proposal; canonical persistence is deferred while the existing archive check runs.
- The primary experiment was already read for the speleothem proposal. Reusing it for a broader owner does not constitute independent replication or new evidence.
- The complete extracted original article was previously read; no fresh original-paper reading is claimed here. Original PDF and figure pixels remain unavailable, uploader authorship is unverified and apparent OCR errors remain.
- Only qualitative culture precipitation is represented. No statistical significance, quantitative effect, field rate or universal mechanism is asserted.
- The library list returned an empty object, get failed generically and publisher download returned 403. No original source file was acquired, imported or shared.
- The taxon follow-up supports name/identifier correspondence and collection provenance only. It does not connect the ore-deposit strain to the flowstone experiment.
- No actual event/history, full applied QC or whole-goal completion is claimed. The frozen 68-owner plan is unchanged.
- The ignored/hidden-inclusive exact-owner search of canonical review YAMLs returned no match. This is a bounded canonical search, not an absence claim for all private historical material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T040420Z-mineral-deposit-flowstone-culture-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mineral deposit: scoped flowstone-isolate culture proposal'
started_at: '2026-12-14T03:58:03Z'
finished_at: '2026-12-14T04:04:20Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source assessment and complete private projection
    review; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: 2df8c288b3e8f44b9980a2d033fbfe3a77028c09
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/review-yaml-record/SKILL.md
    sha256: d429c8bb74f521df9a77a90b216a44fc6959ee28efb1fa17a93582536caa8bce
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
  - path: data/habitats/terrestrial/mineral_deposit.yaml
    sha256: e90051939a440c35f07c3047028d9a059159327f2f126ba860773ec80e389e73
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
- target_id: ENVO:01000255
  path: data/habitats/terrestrial/mineral_deposit.yaml
  label: mineral deposit
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_deposit.yaml
    role: Potential authoritative graph overlay; not applied
summary: A restricted flowstone-isolate precipitation example is supported under the
  broader mineral-deposit owner. The validated private graph remains unapplied. Separate
  collection evidence supports the inherited strain occurrence without assigning it
  a graph role.
scope:
  description: Whole current record, exact ontology and PREGO rows, private graph
    projection and selected primary evidence.
  selection: ENVO:01000255 from the remaining terrestrial graphless inventory; outside
    the frozen 68-owner batch.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000255
  exclusions:
  - target: Universal mineral-deposit or ore-formation mechanisms and field rates
    reason: The selected intervention was performed on flowstone isolates in laboratory
      culture.
  - target: Quantitative temperature effects and figure-derived measurements
    reason: Original figure pixels were unavailable; extracted article text has apparent
      OCR errors.
  - target: Exact breadth of ore-deposit synonyms and ecological prevalence of the
      listed strain
    reason: The source terms and association are preserved; collection isolation does
      not establish prevalence.
checks:
- check_id: C1
  name: just validate
  command: just validate data/habitats/terrestrial/mineral_deposit.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete output log and private projection
    were read.
- check_id: C2
  name: just validate-strict
  command: just validate-strict data/habitats/terrestrial/mineral_deposit.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete output log and private projection
    were read.
- check_id: C3
  name: just validate-causal
  command: just validate-causal .temp/soil-causal-20261210/mineral-deposit-ercole-private/mineral_deposit.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete output log and private projection
    were read.
- check_id: C4
  name: just validate-strict
  command: just validate-strict .temp/soil-causal-20261210/mineral-deposit-ercole-private/projection-mineral-deposit.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E6
  summary: Actual command exited 0; the complete output log and private projection
    were read.
- check_id: C5
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000255
  summary: Actual events/history, forced canary, regeneration, full QC and applied
    scientific assessment remain pending.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_deposit.yaml
  locator: Complete current record
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: Graphless EXACT/SEEDED mineral-deposit record with a surface-landform parent,
    one PREGO TAXON assertion, one ranked Sulfobacillus strain association and its
    historical seed event.
  snapshot_sha256: e90051939a440c35f07c3047028d9a059159327f2f126ba860773ec80e389e73
- evidence_id: E2
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: Rows 7760 and 9375; ontology_subclass_edges.tsv rows 4971, 5966 and 7902;
    PATHS.tsv row 815
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The frozen definition describes a feature unusually rich in minerals. Speleothem
    is a subtype of mineral deposit; this supports a restricted flowstone example,
    not a universal ore-deposit mechanism.
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: record_content
  reference: data/raw/prego_habitats.tsv
  locator: Row 720; prego_habitat_taxa.tsv row 8496
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The single TAXON assertion, score, rank and candidate pool are preserved.
    They do not identify organisms in the carbonate-precipitation experiment.
  snapshot_sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.5038/1827-806X.30.1.6
  locator: Ercole et al. (2001), previously read extracted original text pp. 69-79;
    Methods and Results pp. 72-75
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The retained complete-text reading reports flowstone-isolate cultures,
    uninoculated and autoclaved-cell controls, laboratory triplicates and detectable
    carbonate precipitation absent from controls. This review reuses that inspected
    experiment; it is not independent replication or a new original-paper reading.
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/mineral-deposit-ercole-private/mineral_deposit.yaml
  locator: Complete private graph and generated projection
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: Three nodes and two edges distinguish flowstone sampling context from the
    laboratory inoculation contrast and carbonate-crystal endpoint.
  snapshot_sha256: 28f6174871314cca6a8ff7d53250af62239d4ac51b521418de3ee95ca6c4b807
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/mineral-deposit-ercole-projection-proof.json
  locator: Four actual native checks and complete concept comparison
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: All checks passed. Only this owner gains a graph; 3,217 other complete
    concepts are unchanged. No actual event, session history or maintained write occurred.
  snapshot_sha256: afb0dd7d600df659e05673053feb4e673411903353e4816501653b82afe3ddc5
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/mineral-deposit-ercole-source-reading.json
  locator: Retained source reading, exact rows and access limitations
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The source receipt pins the earlier full extracted-text reading and scientific
    proposal. Its unverified taxon-provenance note is superseded narrowly by the later
    catalog follow-up.
  snapshot_sha256: b553dde2a0bfed3f69a50b5a72a1ee14f6dd55b93a7a42f18cbeed94e3c4af59
- evidence_id: E8
  kind: authority
  reference: https://www.dsmz.de/collection/catalogue/details/culture/DSM-9293
  locator: Strain identity, isolation, country, date and history fields
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The DSMZ catalog identifies DSM 9293 as the type strain isolated from a
    spontaneously heated ore deposit at the Nikolaev copper-zinc-pyrite deposit in
    Kazakhstan.
- evidence_id: E9
  kind: authority
  reference: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=929705
  locator: Complete returned taxonomy page
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: NCBI taxid 929705 corresponds to Sulfobacillus thermosulfidooxidans DSM
    9293 with AT-1 and VKM B-1269 synonyms.
- evidence_id: E10
  kind: authority
  reference: https://www.lpsn.dsmz.de/species/sulfobacillus-thermosulfidooxidans
  locator: Complete short species page including type-strain entry
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: LPSN lists the validly published correct name and DSM 9293 among type-strain
    identifiers.
- evidence_id: E11
  kind: record_content
  reference: .temp/soil-causal-20261210/mineral-deposit-taxon-source-followup.json
  locator: Catalog follow-up reading scope
  accessed_at: '2026-12-14T04:04:20Z'
  support: supports
  summary: The follow-up also checks BacDive identity links, without auditing its
    predicted pathways or treating them as experimental evidence. Collection provenance
    and identifier correspondence are supported; frequency and ecological dominance
    remain unestablished.
  snapshot_sha256: 836f580ff47c55c7377c53094ed28626d9b9de6330649b6520fb11266603a8a4
assessments:
- assessment_id: A1
  area: identity
  topic: Subtype and habitat scope
  outcome: supported
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The frozen speleothem superclass relation supports this explicitly restricted
    carbonate-deposit example. The graph does not claim every mineral deposit yields
    equivalent isolates or responses.
- assessment_id: A2
  area: graph
  topic: Experimental contrast and endpoint
  outcome: supported
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E4
  - E5
  - E7
  summary: Live-isolate cultures versus uninoculated and autoclaved-cell controls
    support qualitative detectable carbonate precipitation. Laboratory triplicates
    are not independent field sites. No enzyme, exclusive pathway, quantitative temperature
    response or field formation rate is inferred.
- assessment_id: A3
  area: consistency
  topic: Preservation of unrelated record fields
  outcome: supported
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E1
  - E3
  - E5
  - E6
  summary: Only causal_graphs differs. Definition, parent, category, synonyms, source
    count and unit, taxon annotation, native status and prior history are unchanged.
- assessment_id: A4
  area: evidence
  topic: Inherited strain correspondence and isolation provenance
  outcome: supported
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E3
  - E8
  - E9
  - E10
  - E11
  summary: Current catalog and nomenclatural records support the identifier/name correspondence
    and isolation from an ore deposit. This is distinct from the Stiffe flowstone
    culture experiment and supplies no graph role for DSM 9293.
- assessment_id: A5
  area: scope
  topic: Characteristic prevalence and synonym breadth
  outcome: unknown
  target_ids:
  - ENVO:01000255
  evidence_ids:
  - E1
  - E2
  - E3
  - E11
  summary: Isolation provenance does not establish characteristic frequency or dominance
    across mineral deposits. Broad ore-deposit synonym equivalence is inherited without
    a new scientific endorsement.
findings:
- finding_id: F1
  issue_key: mineral-deposit-supported-flowstone-culture-graph-not-applied
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported flowstone-culture graph remains unapplied
  target_ids:
  - ENVO:01000255
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_deposit.yaml
    role: Potential authoritative graph overlay; not applied
  description: The maintained record lacks the bounded graph represented by the inspected
    private candidate. Actual graph event, session history, forced canary, regeneration
    and applied acceptance remain outstanding.
  normalization_reason: Supported optional experimental enrichment within the requested
    goal; graph absence does not invalidate the habitat identity.
actions:
- action_id: A1
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000255
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_deposit.yaml
    role: Potential authoritative graph overlay; not applied
  description: After the frozen 68-owner batch, reconcile current findings and inputs
    and apply the scoped graph through its authoritative overlay.
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck current source hashes and native finding heads before writing.
  - Preserve the three nodes, two edges and explicit flowstone-subtype limits; append
    real native graph and session history.
  - Inspect a forced canary and full generated diff; regenerate corpus and site and
    pass required applied checks.
  - Save a linked applied scientific assessment without claiming a mechanism for DSM
    9293 or resolving unknown prevalence and synonym breadth.
limitations:
- Private unapplied proposal; canonical persistence is deferred while the existing
  archive check runs.
- The primary experiment was already read for the speleothem proposal. Reusing it
  for a broader owner does not constitute independent replication or new evidence.
- The complete extracted original article was previously read; no fresh original-paper
  reading is claimed here. Original PDF and figure pixels remain unavailable, uploader
  authorship is unverified and apparent OCR errors remain.
- Only qualitative culture precipitation is represented. No statistical significance,
  quantitative effect, field rate or universal mechanism is asserted.
- The library list returned an empty object, get failed generically and publisher
  download returned 403. No original source file was acquired, imported or shared.
- The taxon follow-up supports name/identifier correspondence and collection provenance
  only. It does not connect the ore-deposit strain to the flowstone experiment.
- No actual event/history, full applied QC or whole-goal completion is claimed. The
  frozen 68-owner plan is unchanged.
notes:
- The ignored/hidden-inclusive exact-owner search of canonical review YAMLs returned
  no match. This is a bounded canonical search, not an absence claim for all private
  historical material.
links:
- https://digitalcommons.usf.edu/ijs/vol30/iss1/6/
- https://www.academia.edu/49959507/Deposition_of_calcium_carbonate_in_karst_caves_role_of_bacteria_in_Stiffes_Cave
- https://www.dsmz.de/collection/catalogue/details/culture/DSM-9293
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=929705
```
