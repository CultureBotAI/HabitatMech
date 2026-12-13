# Solfatara: add a bounded fumarole-soil drying response

- Review: 20261213T015217Z-solfatara-fumarole-soil-drying-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T01:49:46.524333Z
- Finished UTC: 2026-12-13T01:52:17.337779Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current solfatara identity and fumarole parent reproduce the committed ontology slice. Smith and Brock provide a drying intervention in soil sampled from an explicitly identified fumarole within their solfatara sites. The private three-node graph retains that material and assay scope. It preserves existing source and taxon metadata, without claiming sulfur metabolism, a modern algal strain or field carbon flux. Native persistence, maintained application and full acceptance remain pending.

## Scope And Provenance

Entire solfatara record, contributing PREGO and ontology rows, source main article text, private overlay and native projected record.

Selection: One graphless terrestrial owner from the hidden/ignored-inclusive routing scan outside the original soil worklist and existing queue.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000217 | data/habitats/terrestrial/solfatara.yaml | generated | solfatara |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:00000217 | Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-overlay-validation.log SHA256 7385f312a4c33c58aa3ec5d94b63c6d76bfec10d5c92664f4e717d3151cf966a. |
| Native overlay or strict record check 2 | passed | True | ENVO:00000217 | Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-current-validation.log SHA256 7e3ba15d247155a3fd6fd146ad719dbe76b6394b5f75342afce60a158dbe3c43. |
| Native overlay or strict record check 3 | passed | True | ENVO:00000217 | Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-projection-validation.log SHA256 e04e520301ec74bbbd8b0729a353981d908c6d2973cece2bc98c69872ed9b8f3. |
| Complete maintained acceptance | unavailable | True | ENVO:00000217 | The frozen ed3 QC run excludes this private candidate. Application requires its own complete reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Vent identity and sampled material

identity: supported. Targets: ENVO:00000217.

Solfatara remains a sulfurous-gas-emitting fumarole. The graph habitat node denotes that feature, while treatment notes explicitly denote its sampled soil. The author-named solfatara sites establish the bounded setting; the paper does not establish the separate runoff-adjacent soil owner.

### Intervention, measurement and direction

graph: supported. Targets: ENVO:00000217.

Drying is an experimental factor and radiocarbon uptake a measured environmental parameter. The two edges preserve a sampled-material context and an observed decrease. No taxon, gene, protein or inferred physiological mediator is inserted.

### Design and attribution limits

evidence: concern. Targets: ENVO:00000217.

The fumarole-specific sample count and inferential test are unspecified. Other-site replication and viability results cannot supply them. Historical algal identification is not converted into a modern taxon instance, and no universal water-potential threshold or in-situ flux is inferred.

### Source provenance and native status

consistency: supported. Targets: ENVO:00000217.

The two TAXON units, scores, ranks and candidate pools remain association provenance. There is no merged source or ITEM decision and no basis to promote SEEDED to REVIEWED. No host/anatomy or MIxS triad identity is introduced.

### Supported graph remains a private proposal

completeness: concern. Targets: ENVO:00000217.

The complete record is reviewed, but this is one bounded experimental enrichment. Maintained application, actual audit history, full acceptance and an applied review remain necessary. It is not comprehensive habitat mechanistic coverage.

## Findings

### F1: A supported fumarole-soil drying response is not represented

minor / open / confirmed; issue key: envo-00000217-supported-fumarole-drying-graph-missing.

The maintained record is graphless. A three-node, two-edge private overlay represents one experimentally supported soil response with explicit material and assay limits. This is a goal-specific enrichment opportunity and stays open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded sampled-soil drying graph after preceding work is accepted and reviewed.

- Recheck the accepted execution-base record, input rows and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session-history record with actual agent identity and checks.
- Inspect the native canary and complete generated diff; pass causal/strict checks, reproduction, rendering and full QC.
- Preserve the vent versus sampled-soil distinction, SEEDED status, TAXON count units and existing PREGO associations.
- Retain sample-accounting and historical identification limits; save an evidence-backed applied follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/solfatara.yaml; Entire generated record | supports | The EXACT, SEEDED ENVO record has its canonical definition, fumarole parent, two related PREGO synonyms, one TAXON-unit attestation of two and two ranked source taxon associations. It has a seeding event and no causal graph. |
| E2 | .temp/soil-causal-20261210/solfatara-current-native-context.json; Physical lines: PATHS 520; PREGO habitat 516; taxa 4344-4345; ontology 6806-6807 | supports | Identity and parent labels/definitions match the committed slice; neither entry has a deprecated flag or is label-only. PREGO score and annotated_genomes_isolates channel remain source metadata. Exact-owner table selection yields no decision, definition or annotation-correction row. Physical overlay scans and hidden/ignored-inclusive structured-review searches found no existing exact-owner overlay or review. |
| E3 | https://www.researchgate.net/profile/Thomas-D-Brock/publication/247608136_The_Water_Relations_of_the_Alga_Cyanidium_caldarium_in_Soil/links/573a403708ae9ace840dcbdf/The-Water-Relations-of-the-Alga-Cyanidium-caldarium-in-Soil.pdf; Smith and Brock 1973, Methods pages 221-223 and Results pages 223-226 | supports | The explicitly named fumarole soil provides owner applicability and the drying/uptake contrast. The complete main prose and figure captions were read through the original PDF web reader; this hash identifies the reading assessment, not an original source file. |
| E4 | https://doi.org/10.1099/00221287-79-2-219; Natural-soil controls and normalization page 223; fumarole result pages 225-226; Discussion pages 228-230 | supports | The selected response is experimentally measured and material-specific. The draft preserves the controls, historical organism attribution and limited sample accounting, avoiding transfer of other-site replicates, viability or pure-culture thresholds. |
| E5 | https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=340102; NCBI taxon 340102 and 399549 pages, as returned by the web reader | supports | Both existing PREGO IDs retain their listed current strain names. The two cached web pages were crawled two and four months earlier. This is an identifier/name check, not an isolation-source, current-release or habitat-prevalence audit. Neither archaeon is assigned to the algal assay. |
| E6 | .temp/soil-causal-20261210/solfatara-smith-projection-proof.json; Three native focused checks and complete native before/after comparison | supports | Overlay and current/projected strict validation each returned zero. Only causal_graphs changes in this owner, and all 3217 other complete native concepts remain equal. No actual curation event or session history has been written. |

## Limits And Additional Notes

- Same-agent assessment of one primary experiment, not independent peer review or comprehensive scientific coverage.
- Main article text, table and figure captions were read through the public PDF web reader. The screenshot response delivered no pixels; no original figure inspection, plot digitization or raw-data reanalysis is claimed.
- The fumarole result does not supply a separate n or inferential test. Other soils and culture experiments are excluded from this causal edge. Sulfur metabolism, field carbon flux and modern taxonomic attribution remain outside the evidence.
- The NCBI pages returned by the web reader were cached snapshots. Existing strain IDs/names match those pages; original isolation metadata and environmental prevalence were not audited. No protein or gene instance is proposed.
- Prior shared-library list returned an empty object and get failed generically; neither is a verified remote absence. A publisher text loader failed. The already opened author-posted PDF remained readable. No source original was downloaded, registered or represented as shared. Free content is not an open redistribution license.
- Ontology identity and parent labels were checked in the committed slice, not a freshly resolved ontology release. Exact physical CSV locators are preserved in the context receipt.
- This private review awaits native persistence. No maintained overlay, actual curation event/history, generated record, commit or completed acceptance is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T015217Z-solfatara-fumarole-soil-drying-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Solfatara: add a bounded fumarole-soil drying response'
started_at: '2026-12-13T01:49:46.524333Z'
finished_at: '2026-12-13T01:52:17.337779Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    exact native rows, primary article text, complete candidate and native projection;
    no independent review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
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
  - path: data/habitats/terrestrial/solfatara.yaml
    sha256: 769b5f6cad14e69e6435109cff6b15a968e6f0088f64915ea2594b1c1b36f5ca
    role: target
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:00000217
  path: data/habitats/terrestrial/solfatara.yaml
  label: solfatara
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solfatara.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen source attestation
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen reported taxon associations
summary: The current solfatara identity and fumarole parent reproduce the committed
  ontology slice. Smith and Brock provide a drying intervention in soil sampled from
  an explicitly identified fumarole within their solfatara sites. The private three-node
  graph retains that material and assay scope. It preserves existing source and taxon
  metadata, without claiming sulfur metabolism, a modern algal strain or field carbon
  flux. Native persistence, maintained application and full acceptance remain pending.
scope:
  description: Entire solfatara record, contributing PREGO and ontology rows, source
    main article text, private overlay and native projected record.
  selection: One graphless terrestrial owner from the hidden/ignored-inclusive routing
    scan outside the original soil worklist and existing queue.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000217
  exclusions:
  - target: Other sampled soils, pure cultures, membrane filters and the broader fumarole
      record
    reason: These are not pooled into the selected fumarole-soil causal response.
      No scientific acceptance of the parent record graph is implied.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/solfatara-smith-candidate/solfatara.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000217
  summary: Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-overlay-validation.log
    SHA256 7385f312a4c33c58aa3ec5d94b63c6d76bfec10d5c92664f4e717d3151cf966a.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/solfatara.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000217
  summary: Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-current-validation.log
    SHA256 7e3ba15d247155a3fd6fd146ad719dbe76b6394b5f75342afce60a158dbe3c43.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/solfatara-smith-projection/solfatara.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000217
  summary: Actual exit zero; log .temp/soil-causal-20261210/solfatara-smith-projection-validation.log
    SHA256 e04e520301ec74bbbd8b0729a353981d908c6d2973cece2bc98c69872ed9b8f3.
- check_id: C4
  name: Complete maintained acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000217
  summary: The frozen ed3 QC run excludes this private candidate. Application requires
    its own complete reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/solfatara.yaml
  locator: Entire generated record
  summary: The EXACT, SEEDED ENVO record has its canonical definition, fumarole parent,
    two related PREGO synonyms, one TAXON-unit attestation of two and two ranked source
    taxon associations. It has a seeding event and no causal graph.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 769b5f6cad14e69e6435109cff6b15a968e6f0088f64915ea2594b1c1b36f5ca
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/solfatara-current-native-context.json
  locator: 'Physical lines: PATHS 520; PREGO habitat 516; taxa 4344-4345; ontology
    6806-6807'
  summary: Identity and parent labels/definitions match the committed slice; neither
    entry has a deprecated flag or is label-only. PREGO score and annotated_genomes_isolates
    channel remain source metadata. Exact-owner table selection yields no decision,
    definition or annotation-correction row. Physical overlay scans and hidden/ignored-inclusive
    structured-review searches found no existing exact-owner overlay or review.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 3416055bac850544aaf9536ff1579e27832e6ac27134e82bf1e91b49f34d14a0
- evidence_id: E3
  kind: primary_source
  reference: https://www.researchgate.net/profile/Thomas-D-Brock/publication/247608136_The_Water_Relations_of_the_Alga_Cyanidium_caldarium_in_Soil/links/573a403708ae9ace840dcbdf/The-Water-Relations-of-the-Alga-Cyanidium-caldarium-in-Soil.pdf
  locator: Smith and Brock 1973, Methods pages 221-223 and Results pages 223-226
  summary: The explicitly named fumarole soil provides owner applicability and the
    drying/uptake contrast. The complete main prose and figure captions were read
    through the original PDF web reader; this hash identifies the reading assessment,
    not an original source file.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 150905a8286edb00d156ebe8a90c7d029159f2276053d981a772d9cc8bcb6372
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1099/00221287-79-2-219
  locator: Natural-soil controls and normalization page 223; fumarole result pages
    225-226; Discussion pages 228-230
  summary: The selected response is experimentally measured and material-specific.
    The draft preserves the controls, historical organism attribution and limited
    sample accounting, avoiding transfer of other-site replicates, viability or pure-culture
    thresholds.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 150905a8286edb00d156ebe8a90c7d029159f2276053d981a772d9cc8bcb6372
- evidence_id: E5
  kind: primary_source
  reference: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=340102
  locator: NCBI taxon 340102 and 399549 pages, as returned by the web reader
  summary: Both existing PREGO IDs retain their listed current strain names. The two
    cached web pages were crawled two and four months earlier. This is an identifier/name
    check, not an isolation-source, current-release or habitat-prevalence audit. Neither
    archaeon is assigned to the algal assay.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 150905a8286edb00d156ebe8a90c7d029159f2276053d981a772d9cc8bcb6372
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/solfatara-smith-projection-proof.json
  locator: Three native focused checks and complete native before/after comparison
  summary: Overlay and current/projected strict validation each returned zero. Only
    causal_graphs changes in this owner, and all 3217 other complete native concepts
    remain equal. No actual curation event or session history has been written.
  accessed_at: '2026-12-13T01:52:17.337779Z'
  support: supports
  snapshot_sha256: 8b56186cac372b332ea46a02e8e5e4e503c75ff3400b62fae56836485e4b6d92
assessments:
- assessment_id: A1
  area: identity
  topic: Vent identity and sampled material
  outcome: supported
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Solfatara remains a sulfurous-gas-emitting fumarole. The graph habitat
    node denotes that feature, while treatment notes explicitly denote its sampled
    soil. The author-named solfatara sites establish the bounded setting; the paper
    does not establish the separate runoff-adjacent soil owner.
- assessment_id: A2
  area: graph
  topic: Intervention, measurement and direction
  outcome: supported
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E3
  - E4
  summary: Drying is an experimental factor and radiocarbon uptake a measured environmental
    parameter. The two edges preserve a sampled-material context and an observed decrease.
    No taxon, gene, protein or inferred physiological mediator is inserted.
- assessment_id: A3
  area: evidence
  topic: Design and attribution limits
  outcome: concern
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E3
  - E4
  summary: The fumarole-specific sample count and inferential test are unspecified.
    Other-site replication and viability results cannot supply them. Historical algal
    identification is not converted into a modern taxon instance, and no universal
    water-potential threshold or in-situ flux is inferred.
- assessment_id: A4
  area: consistency
  topic: Source provenance and native status
  outcome: supported
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E1
  - E2
  - E5
  - E6
  summary: The two TAXON units, scores, ranks and candidate pools remain association
    provenance. There is no merged source or ITEM decision and no basis to promote
    SEEDED to REVIEWED. No host/anatomy or MIxS triad identity is introduced.
- assessment_id: A5
  area: completeness
  topic: Supported graph remains a private proposal
  outcome: concern
  target_ids:
  - ENVO:00000217
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The complete record is reviewed, but this is one bounded experimental enrichment.
    Maintained application, actual audit history, full acceptance and an applied review
    remain necessary. It is not comprehensive habitat mechanistic coverage.
findings:
- finding_id: F1
  issue_key: envo-00000217-supported-fumarole-drying-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported fumarole-soil drying response is not represented
  description: The maintained record is graphless. A three-node, two-edge private
    overlay represents one experimentally supported soil response with explicit material
    and assay limits. This is a goal-specific enrichment opportunity and stays open
    until maintained application and acceptance.
  target_ids:
  - ENVO:00000217
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solfatara.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal; unresolved ecological breadth is
    not converted into unsupported taxon or gene repairs.
actions:
- action_id: R1
  description: Apply the bounded sampled-soil drying graph after preceding work is
    accepted and reviewed.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000217
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/solfatara.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the accepted execution-base record, input rows and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session-history record
    with actual agent identity and checks.
  - Inspect the native canary and complete generated diff; pass causal/strict checks,
    reproduction, rendering and full QC.
  - Preserve the vent versus sampled-soil distinction, SEEDED status, TAXON count
    units and existing PREGO associations.
  - Retain sample-accounting and historical identification limits; save an evidence-backed
    applied follow-up.
limitations:
- Same-agent assessment of one primary experiment, not independent peer review or
  comprehensive scientific coverage.
- Main article text, table and figure captions were read through the public PDF web
  reader. The screenshot response delivered no pixels; no original figure inspection,
  plot digitization or raw-data reanalysis is claimed.
- The fumarole result does not supply a separate n or inferential test. Other soils
  and culture experiments are excluded from this causal edge. Sulfur metabolism, field
  carbon flux and modern taxonomic attribution remain outside the evidence.
- The NCBI pages returned by the web reader were cached snapshots. Existing strain
  IDs/names match those pages; original isolation metadata and environmental prevalence
  were not audited. No protein or gene instance is proposed.
- Prior shared-library list returned an empty object and get failed generically; neither
  is a verified remote absence. A publisher text loader failed. The already opened
  author-posted PDF remained readable. No source original was downloaded, registered
  or represented as shared. Free content is not an open redistribution license.
- Ontology identity and parent labels were checked in the committed slice, not a freshly
  resolved ontology release. Exact physical CSV locators are preserved in the context
  receipt.
- This private review awaits native persistence. No maintained overlay, actual curation
  event/history, generated record, commit or completed acceptance is claimed.
links:
- https://doi.org/10.1099/00221287-79-2-219
- https://www.researchgate.net/profile/Thomas-D-Brock/publication/247608136_The_Water_Relations_of_the_Alga_Cyanidium_caldarium_in_Soil/links/573a403708ae9ace840dcbdf/The-Water-Relations-of-the-Alga-Cyanidium-caldarium-in-Soil.pdf
- https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=399549
```
