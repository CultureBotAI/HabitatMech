# Canyon: temperature response of a gorge-rock culture

- Review: 20261213T224307Z-canyon-temperature-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T22:34:44Z
- Finished UTC: 2026-12-13T22:43:07.582095Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The private proposal adds one temperature response from UTEX1581 and restores five original synonym scopes. Five source collisions remain unresolved. Existing PREGO2349 is not assigned the experimental response.

## Scope And Provenance

One canyon owner, exact native inputs, five safe annotation corrections and one laboratory temperature contrast.

Selection: ENVO:00000169 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000169 | data/habitats/terrestrial/canyon.yaml | generated | canyon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000169 | Focused validation passed; log SHA256 83acc2f634c7a5c3b9fafcef13a0fc763edba1fcaddc4c3f5fa284496c09597a. |
| current-strict | passed | True | ENVO:00000169 | Focused validation passed; log SHA256 6b96f0047c8e96bd11b911fc895f345891fc308ea9d6ff42755ffe69bdd3929c. |
| projection-strict | passed | True | ENVO:00000169 | Focused validation passed; log SHA256 6a0d395cbf475e1bfe0eb43d31ac5d763881a70909065a55b62d60a414c76d49. |
| Complete-concept isolation and source-collision guard | passed | True | ENVO:00000169 | All3217 other complete concepts unchanged. Five safe corrections apply; five conflicting same-text pairs remain intact under the native guard. |
| Applied quality gate | unavailable | True | ENVO:00000169 | Private proposal only; preceding committed batch full QC is still separate. |
| Applied ontology correspondence | unavailable | True | ENVO:00000169 | Private proposal only; preceding committed batch full QC is still separate. |

## Scientific And Domain Assessments

### Canonical canyon and parent

identity: supported. Targets: ENVO:00000169.

Keep canonical canyon and the original valley superclass; no merge or reclassification.

### Synonym scopes and source preservation

identity: concern. Targets: ENVO:00000169.

Five corrections are ready. Five other known scope discrepancies require a provenance-preserving representation before correction.

### Culture provenance and temperature response

graph: supported. Targets: ENVO:00000169.

The catalog connects experimental UTEX1581 to gorge rocks. The selected laboratory temperature contrast supports higher reported biomass, without assigning the response to PREGO2349.

### Unapplied graph and partial coverage

completeness: concern. Targets: ENVO:00000169.

The maintained owner remains graphless. The underlying PREGO edge was not reconstructed and no exhaustive mechanism coverage is claimed.

## Findings

### F1: Five imported synonym scopes are too strong

minor / open / confirmed; issue key: canyon-five-safe-synonym-scopes.

Restore chasm,gap,gulch,ravine,valley from EXACT to their original RELATED scope.

### F2: A supported culture response is absent

minor / open / confirmed; issue key: canyon-causal-graph-gap.

Add the UTEX1581 day35 temperature comparison, retaining exact culture identity and laboratory conditions.

### F3: Five scope corrections collide with existing source annotations

minor / open / confirmed; issue key: canyon-synonym-source-collisions.

Original ENVO RELATED scopes for barranca,defile,flume(natural),gorge,quebrada cannot replace the current EXACT entries without colliding with PREGO RELATED. Preserve both sources and keep this finding open.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed temperature example and five safe synonym corrections after preceding acceptance.

- Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
- Apply only the reviewed overlay and five safe annotation rows; preserve all five colliding pairs, identity, parent, source assertion, taxon and lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and annotation EDIT.
- Force/read the complete canary; regenerate corpus/site, inspect changes, and pass reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1-F2. Retain F3 and all culture/provenance limits.

### R2

Retain the five source collisions for a separately reviewed provenance-preserving representation.

- Preserve ENVO and PREGO source evidence for every colliding synonym.
- Do not bypass the native guard or overwrite a source to force these corrections.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/canyon.yaml; Whole current record | supports | EXACT/SEEDED canyon with valley superclass, one TAXON assertion and one ranked PREGO taxon; no graph. Preserve identity, sources and lifecycle. |
| E2 | .temp/soil-causal-20261210/canyon-kacan2007-private/exact-context.json; PATHS502; PREGO habitat670 and taxon4171; ontology6687/6753; subclass4799/4901 | supports | All captured exact rows read. Native owner/mint search in four named trees included hidden/ignored files and found no match. The named valley parent was also read; no parent repair is proposed. |
| E3 | https://utex.org/products/utex-b-1581; Algae Details | supports | UTEX1581 origin is rocks along the Gorge trail at Watkins Glen State Park. It is listed as xenic; no axenic or exact equivalence to UTEX2349 claim. |
| E4 | https://parks.ny.gov/visit/state-parks/watkins-glen-state-park; Welcome; Finger Lakes Story | supports | Official descriptions establish a steep-sided erosional gorge. Canyon applicability is a geographic inference consistent with the maintained definition, not an exact synonym assertion. |
| E5 | https://doi.org/10.18453/rosdok_id00000307; Methods2.1.1,2.2.1.2,2.3.1.2,2.4; Results3.1.2 and Figure17; printed9,11-12,21,25,33 | supports | The original108-page thesis identifies UTEX1581 and reports higher day35 biomass at25C than30C under the selected medium, light and aeration conditions. The endpoint is dry-mass-equivalent biomass; Figure17 shows medians/minima/maxima,n3. |
| E6 | .temp/soil-causal-20261210/canyon-kacan2007-source-reading.json; Original Methods, Results, figure and provenance assessment | supports | Original PDFpages1,15,18,27,31,39 visually read; Figure17 is separate from growth-rate Figure16 and modeled carrying capacity. Long laboratory maintenance prevents a field-performance inference. |
| E7 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Original release2026-10-23; complete canyon and valley stanzas | supports | All ten canyon synonym strings have RELATED scope. Five have unique current text/source keys and can be corrected; five already coexist with PREGO RELATED entries. |
| E8 | .temp/soil-causal-20261210/canyon-annotation-preparation.json; Five safe appends and five native rejections | supports | The native application guard refuses barranca,defile,flume(natural),gorge,quebrada. No mutation occurs on refusal; retain both sources. Safe chasm,gap,gulch,ravine,valley corrections pass native load/application. |
| E9 | .temp/soil-causal-20261210/canyon-kacan2007-projection-proof.json; Complete private projection and isolation | supports | Only causal graphs, derived annotation history and five synonym scopes change; all3217 other complete concepts remain unchanged. No actual event/history or canonical save. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or comprehensive habitat-mechanism coverage.
- One long-maintained laboratory culture and three experiment replicates; no independent habitat-isolate replication, axenic claim, field biomass/productivity or universal temperature optimum.
- Figure17 biomass is in dry-mass-equivalent units, distinct from cell counts, Figure16 growth rates and modeled carrying capacity. The source reports a significant difference using its stated asymptotic Mann-Whitney procedure; no independent statistical reanalysis or exactp claim.
- The source catalog establishes UTEX1581 provenance. The steep-sided gorge is interpreted as canyon-consistent. Neither is an exact ontology synonym or a verified identity equivalence between1581 and2349. ExistingPREGO2349 association remains unchanged; its underlying mapping was not reconstructed.
- Only selected experimental Methods/Results and Figure17 were assessed. Other thesis assays, all appendices/references and raw data were not comprehensively reviewed. Ecological interpretations for Everglades communities are not imported into this graph.
- The108-page thesis original matches repositoryMD5 and is retained privately. Repository notice is all rights reserved; metadataCC0 does not license the thesis. No upload, registration or sharing claim. The exactPDF get failed generically. NativeACCESS0 saved bot-challengeHTML and was rejected; the separate publicPDFURL returned the validated original. No challenge bypass, configuration change or message sent.
- Five ENVO/PREGO synonym collisions remain open under the native guard; no source is discarded.
- No maintained input, actual graph event, native history or canonical save. Combined compatibility and applied acceptance remain required.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T224307Z-canyon-temperature-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Canyon: temperature response of a gorge-rock culture'
started_at: '2026-12-13T22:34:44Z'
finished_at: '2026-12-13T22:43:07.582095Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of whole current/projected records,
    exact inputs, original ontology stanzas, culture catalog and geographic provenance,
    original experimental Methods/Results and Figure17 pixels. No independent peer
    review.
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
  - path: data/habitats/terrestrial/canyon.yaml
    sha256: 76a95376ad84bf86ca3ddac57e23f2c3aa8f539f0150cb14645b98ce6a102269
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
- target_id: ENVO:00000169
  path: data/habitats/terrestrial/canyon.yaml
  label: canyon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Maintained target input
summary: The private proposal adds one temperature response from UTEX1581 and restores
  five original synonym scopes. Five source collisions remain unresolved. Existing
  PREGO2349 is not assigned the experimental response.
scope:
  description: One canyon owner, exact native inputs, five safe annotation corrections
    and one laboratory temperature contrast.
  selection: ENVO:00000169 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000169
  exclusions:
  - target: Valley, rock and aquatic owners; other thesis assays
    reason: These remain separate owners or unselected experiments; no graph propagation.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/canyon-kacan2007-private/canyon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  summary: Focused validation passed; log SHA256 83acc2f634c7a5c3b9fafcef13a0fc763edba1fcaddc4c3f5fa284496c09597a.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/canyon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  summary: Focused validation passed; log SHA256 6b96f0047c8e96bd11b911fc895f345891fc308ea9d6ff42755ffe69bdd3929c.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/canyon-kacan2007-private/projection-canyon.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  summary: Focused validation passed; log SHA256 6a0d395cbf475e1bfe0eb43d31ac5d763881a70909065a55b62d60a414c76d49.
- check_id: C4
  name: Complete-concept isolation and source-collision guard
  command: uv run python .temp/soil-causal-20261210/project_canyon_kacan2007.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000169
  summary: All3217 other complete concepts unchanged. Five safe corrections apply;
    five conflicting same-text pairs remain intact under the native guard.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000169
  summary: Private proposal only; preceding committed batch full QC is still separate.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000169
  summary: Private proposal only; preceding committed batch full QC is still separate.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/canyon.yaml
  locator: Whole current record
  summary: EXACT/SEEDED canyon with valley superclass, one TAXON assertion and one
    ranked PREGO taxon; no graph. Preserve identity, sources and lifecycle.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: 76a95376ad84bf86ca3ddac57e23f2c3aa8f539f0150cb14645b98ce6a102269
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/canyon-kacan2007-private/exact-context.json
  locator: PATHS502; PREGO habitat670 and taxon4171; ontology6687/6753; subclass4799/4901
  summary: All captured exact rows read. Native owner/mint search in four named trees
    included hidden/ignored files and found no match. The named valley parent was
    also read; no parent repair is proposed.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: c678ffce1ff06fd9b2f1716153b094820c713aa378fceb8fb3e284c5a6fb2213
- evidence_id: E3
  kind: primary_source
  reference: https://utex.org/products/utex-b-1581
  locator: Algae Details
  summary: UTEX1581 origin is rocks along the Gorge trail at Watkins Glen State Park.
    It is listed as xenic; no axenic or exact equivalence to UTEX2349 claim.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://parks.ny.gov/visit/state-parks/watkins-glen-state-park
  locator: Welcome; Finger Lakes Story
  summary: Official descriptions establish a steep-sided erosional gorge. Canyon applicability
    is a geographic inference consistent with the maintained definition, not an exact
    synonym assertion.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.18453/rosdok_id00000307
  locator: Methods2.1.1,2.2.1.2,2.3.1.2,2.4; Results3.1.2 and Figure17; printed9,11-12,21,25,33
  summary: The original108-page thesis identifies UTEX1581 and reports higher day35
    biomass at25C than30C under the selected medium, light and aeration conditions.
    The endpoint is dry-mass-equivalent biomass; Figure17 shows medians/minima/maxima,n3.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: d7c92f5e030c819582959bc4c54fadead5bda0e51fb627fd463c2f3d75bf1162
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/canyon-kacan2007-source-reading.json
  locator: Original Methods, Results, figure and provenance assessment
  summary: Original PDFpages1,15,18,27,31,39 visually read; Figure17 is separate from
    growth-rate Figure16 and modeled carrying capacity. Long laboratory maintenance
    prevents a field-performance inference.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: cccc6b7d96cd5c88baaa29189f073292ef9068e487b4921a2916ed0fb19ad593
- evidence_id: E7
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Original release2026-10-23; complete canyon and valley stanzas
  summary: All ten canyon synonym strings have RELATED scope. Five have unique current
    text/source keys and can be corrected; five already coexist with PREGO RELATED
    entries.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/canyon-annotation-preparation.json
  locator: Five safe appends and five native rejections
  summary: The native application guard refuses barranca,defile,flume(natural),gorge,quebrada.
    No mutation occurs on refusal; retain both sources. Safe chasm,gap,gulch,ravine,valley
    corrections pass native load/application.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: 2c3024e8973c045350e59c8605e31c5650e922b2ce7c5c679c68231294e1407d
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/canyon-kacan2007-projection-proof.json
  locator: Complete private projection and isolation
  summary: Only causal graphs, derived annotation history and five synonym scopes
    change; all3217 other complete concepts remain unchanged. No actual event/history
    or canonical save.
  accessed_at: '2026-12-13T22:43:07.582095Z'
  support: supports
  snapshot_sha256: 762a46e53dc6d952f6cc4ebfa25b536add0812ffaf4d61dec6f2695aa1abb7d8
assessments:
- assessment_id: A1
  area: identity
  topic: Canonical canyon and parent
  outcome: supported
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Keep canonical canyon and the original valley superclass; no merge or reclassification.
- assessment_id: A2
  area: identity
  topic: Synonym scopes and source preservation
  outcome: concern
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E1
  - E7
  - E8
  - E9
  summary: Five corrections are ready. Five other known scope discrepancies require
    a provenance-preserving representation before correction.
- assessment_id: A3
  area: graph
  topic: Culture provenance and temperature response
  outcome: supported
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  - E9
  summary: The catalog connects experimental UTEX1581 to gorge rocks. The selected
    laboratory temperature contrast supports higher reported biomass, without assigning
    the response to PREGO2349.
- assessment_id: A4
  area: completeness
  topic: Unapplied graph and partial coverage
  outcome: concern
  target_ids:
  - ENVO:00000169
  evidence_ids:
  - E1
  - E6
  - E9
  summary: The maintained owner remains graphless. The underlying PREGO edge was not
    reconstructed and no exhaustive mechanism coverage is claimed.
findings:
- finding_id: F1
  issue_key: canyon-five-safe-synonym-scopes
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Five imported synonym scopes are too strong
  description: Restore chasm,gap,gulch,ravine,valley from EXACT to their original
    RELATED scope.
  target_ids:
  - ENVO:00000169
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E7
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation and optional graph-coverage concerns;
    preserve canonical identity and source provenance. Resolution requires accepted
    application.
- finding_id: F2
  issue_key: canyon-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported culture response is absent
  description: Add the UTEX1581 day35 temperature comparison, retaining exact culture
    identity and laboratory conditions.
  target_ids:
  - ENVO:00000169
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation and optional graph-coverage concerns;
    preserve canonical identity and source provenance. Resolution requires accepted
    application.
- finding_id: F3
  issue_key: canyon-synonym-source-collisions
  category: identity
  severity: minor
  status: open
  certainty: confirmed
  title: Five scope corrections collide with existing source annotations
  description: Original ENVO RELATED scopes for barranca,defile,flume(natural),gorge,quebrada
    cannot replace the current EXACT entries without colliding with PREGO RELATED.
    Preserve both sources and keep this finding open.
  target_ids:
  - ENVO:00000169
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E7
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Localized annotation and optional graph-coverage concerns;
    preserve canonical identity and source provenance. Resolution requires accepted
    application.
actions:
- action_id: R1
  description: Apply the reviewed temperature example and five safe synonym corrections
    after preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000169
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/canyon.yaml
    role: Maintained target input
  generator: Native causal overlay, annotation corrections and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 QC acceptance and refresh source pins/finding heads.
  - Apply only the reviewed overlay and five safe annotation rows; preserve all five
    colliding pairs, identity, parent, source assertion, taxon and lifecycle.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and annotation EDIT.'
  - Force/read the complete canary; regenerate corpus/site, inspect changes, and pass
    reproduction, ontology correspondence and fresh full QC.
  - Save an applied scientific follow-up before resolving F1-F2. Retain F3 and all
    culture/provenance limits.
- action_id: R2
  description: Retain the five source collisions for a separately reviewed provenance-preserving
    representation.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000169
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained target input
  acceptance_checks:
  - Preserve ENVO and PREGO source evidence for every colliding synonym.
  - Do not bypass the native guard or overwrite a source to force these corrections.
limitations:
- Same-agent partial review, not independent peer review or comprehensive habitat-mechanism
  coverage.
- One long-maintained laboratory culture and three experiment replicates; no independent
  habitat-isolate replication, axenic claim, field biomass/productivity or universal
  temperature optimum.
- Figure17 biomass is in dry-mass-equivalent units, distinct from cell counts, Figure16
  growth rates and modeled carrying capacity. The source reports a significant difference
  using its stated asymptotic Mann-Whitney procedure; no independent statistical reanalysis
  or exactp claim.
- The source catalog establishes UTEX1581 provenance. The steep-sided gorge is interpreted
  as canyon-consistent. Neither is an exact ontology synonym or a verified identity
  equivalence between1581 and2349. ExistingPREGO2349 association remains unchanged;
  its underlying mapping was not reconstructed.
- Only selected experimental Methods/Results and Figure17 were assessed. Other thesis
  assays, all appendices/references and raw data were not comprehensively reviewed.
  Ecological interpretations for Everglades communities are not imported into this
  graph.
- The108-page thesis original matches repositoryMD5 and is retained privately. Repository
  notice is all rights reserved; metadataCC0 does not license the thesis. No upload,
  registration or sharing claim. The exactPDF get failed generically. NativeACCESS0
  saved bot-challengeHTML and was rejected; the separate publicPDFURL returned the
  validated original. No challenge bypass, configuration change or message sent.
- Five ENVO/PREGO synonym collisions remain open under the native guard; no source
  is discarded.
- No maintained input, actual graph event, native history or canonical save. Combined
  compatibility and applied acceptance remain required.
links:
- .temp/soil-causal-20261210/canyon-kacan2007-projection-proof.json
- .temp/soil-causal-20261210/canyon-kacan2007-projection-reading.json
- .temp/soil-causal-20261210/canyon-kacan2007-source-reading.json
- .temp/soil-causal-20261210/canyon-annotation-preparation.json
```
