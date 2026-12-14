# Wadi: nitrate tracer conversion and source-specific synonym scopes

- Review: 20261213T104842Z-wadi-nitrate-tracer-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T10:48:03.691681Z
- Finished UTC: 2026-12-13T10:48:42.571229Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A private three-node, two-edge graph describes nitrate tracer nitrogen reaching dinitrogen in intact wadi soil crusts. Four unique synonym scopes can be corrected through the existing native table; four overlapping ENVO/PREGO annotations remain unresolved. Maintained application and full acceptance are pending.

## Scope And Provenance

Whole current wadi record and authoritative inputs, with one laboratory soil-crust tracer example.

Selection: ENVO:00000031 from the frozen expanded terrestrial graphless inventory.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5536409ae824f2227103baaea1b50b56f1b974e0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000031 | data/habitats/terrestrial/wadi.yaml | generated | wadi |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Focused native validation: current-strict | passed | True | ENVO:00000031 | Actual exit zero; log SHA256 157c167553f580e498c2e8df8f9b69d34a2481e98a8492c59227bf8cb5e69d41. |
| Focused native validation: overlay | passed | True | ENVO:00000031 | Actual exit zero; log SHA256 10b8228fe756d9fb95c7df3f78eb3a8cf55f444f7dbbce2a6931df6d927917c0. |
| Focused native validation: projection-strict | passed | True | ENVO:00000031 | Actual exit zero; log SHA256 a9a222a99ccc22b66d273cee2e660e2ad2e5f5700662a47d24d9f9761a190fff. |
| Maintained application and full acceptance | unavailable | True | ENVO:00000031 | This is a private projection. Actual graph event, two native histories, forced canary, maintained regeneration, products and full acceptance are pending. The live QC covers the earlier committed batch. |

## Scientific And Domain Assessments

### Landform identity and valley hierarchy

identity: supported. Targets: ENVO:00000031.

The ENVO identity denotes a seasonal watercourse valley, a real environmental habitat. The soil crust assay is a material-component example at the named wadi and does not redefine the landform. The original ontology supports the strictly broader valley parent.

### Nitrate-derived nitrogen reaches dinitrogen

graph: supported. Targets: ENVO:00000031.

The primary isotope assay and killed controls support the bounded conversion edge. The separate anammox assay was undetectable under its tested conditions, consistent with the authors’ denitrification interpretation. No universal anammox absence, gene-based mediation or field nitrogen budget is asserted.

### Eight overstated ENVO alias scopes

scope: concern. Targets: ENVO:00000031.

Four unique entries have supported guarded repairs. Four ENVO entries share their text with PREGO annotations and remain open because provenance must be preserved. The source alias wadis remains exact.

### Imported taxon associations and lifecycle

provenance: supported. Targets: ENVO:00000031.

All six labeled PREGO associations, their ranks and source score, six TAXON assertions, definition and parent remain unchanged. They are not assigned to this experiment. Mapping status remains SEEDED and grounding EXACT.

### Private proposal and residual scope repairs

completeness: concern. Targets: ENVO:00000031.

Focused private validation is not maintained acceptance. The graph and four safe annotation repairs await application; four overlapping source annotations require separate implementation review.

## Findings

### F1: Supported nitrate tracer conversion is not maintained

minor / open / confirmed; issue key: envo-00000031-abed2013-tracer-graph-missing.

The current record lacks a graph. The privately checked soil-crust tracer example awaits actual curation and full acceptance.

### F2: Four unique ENVO synonyms have overstated exact scopes

major / open / confirmed; issue key: envo-00000031-unique-synonym-scopes.

Coulee, gully and wash should be related; wadi mouth should be narrow. The four privately projected corrections preserve all other annotations and source evidence.

### F3: Four remaining scope corrections require preserving both sources

major / open / confirmed; issue key: envo-00000031-synonym-source-collisions.

Arroyo, nullah, wadi bend and wadi junction have overstated ENVO exact scopes alongside distinct PREGO related entries. The current native correction guard rejects these multiple matches.

## Recommended Actions And Acceptance Checks

### R1

After fixed53 acceptance, preserve this review and apply the bounded tracer graph and four unique scope corrections.

- Refresh current source hashes and all finding heads; persist the native proposal before mutation.
- Append one actual graph event and two native histories, retaining source annotations and lifecycle.
- Force and read the entire target canary, regenerate without pruning, inspect complete record/site differences, and run causal, strict, evidence, ontology, corpus, product and full QC.
- Commit accepted work and save an applied follow-up before resolving F1 or F2. Keep F3 open.

### R2

Review source-preserving annotation support before changing the four overlapping ENVO aliases.

- Retain independent ENVO and PREGO provenance when correcting just the ENVO scope.
- Use meaningful regression checks, canaries and full native acceptance before resolving the residual finding.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wadi.yaml; Complete maintained YAML | supports | EXACT/SEEDED wadi with an ENVO definition and strictly broader valley parent. One PREGO attestation has six TAXON assertions; all six labeled associations are displayed. No graph or measured parameter instance is present. |
| E2 | .temp/soil-causal-20261210/wadi-native-rows.json; All ten selected native rows | supports | PATHS, PREGO habitat and taxon rows, ontology term and subclass input account for identity, definition, parent, aliases and associations. Counts, ranks and source scores do not quantify the experiment. |
| E3 | https://doi.org/10.1038/ismej.2013.55; Original sampling and intact-crust tracer Methods, denitrification Results and Figure 2 | supports | Topmost crusts from Wadi Al-Khoud were kept dry and incubated within three months. Intact pieces supplied labeled nitrate produced labeled dinitrogen; autoclaved controls lacked reported activity. The tracer assay used triplicates at 26 Celsius in light without shaking, initially under 80% helium and 20% oxygen. This establishes nitrogen-source conversion rather than a dose response. |
| E4 | https://purl.obolibrary.org/obo/envo.obo; Verified 2026-10-23 wadi and valley stanzas | supports | The original supports the current label, definition and valley parent. Coulee, gully and wash are related, wadi mouth is narrow, and wadis is exact. Arroyo and nullah are related; wadi bend and wadi junction are narrow. |
| E5 | .temp/soil-causal-20261210/wadi-context-baseline.json; Exact source/text/scope assessment and native input capture | supports | Coulee, gully, wadi mouth and wash have unique ENVO annotations and are eligible for native guarded correction. Arroyo, nullah, wadi bend and wadi junction also have distinct PREGO annotations; the current native guard does not preserve a source-specific correction across such matches. |
| E6 | .temp/soil-causal-20261210/wadi-abed2013-projection-proof-v2.json; Focused checks and complete corpus comparison | supports | Three focused checks passed. The private projection changes only causal_graphs, four synonym scopes and derived curation history. All 3217 other complete concepts remain equal. No maintained input or actual event was changed. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive wadi mechanism coverage.
- The whole current record, all ten selected native rows, two original ontology stanzas, entire candidate/projection and complete difference were read.
- Primary inspection covers sampling, selected tracer and control methods/results and original Figure 2. Full molecular analyses, supplementary data and independent raw-data reanalysis are outside this assessment.
- Laboratory triplicates are not independent field sites. The source describes crust types and a named collection locality; no exact number of independent field collections is inferred.
- Tracer conversion does not prove increased total dinitrogen emission with nitrate dose, complete attribution to a named taxon, or a natural nitrogen budget.
- The existing PREGO isolation contexts and current taxon nomenclature were not independently revalidated; all associations are preserved as source assertions.
- Ontology scopes come from the verified 2026-10-23 release. Four ENVO/PREGO collisions remain unresolved.
- The public PMC PDF route returned a browser challenge and the publisher PDF URL returned an abstract/metadata HTML page. Neither response is treated as full-text evidence. Validated original evidence and figure remain local; no upload or shared-status claim.
- Hidden/ignored-inclusive overlay searching and native loading found no prior graph; no exact native target review was found.
- No canonical save, actual graph event/session history, maintained mutation, commit or applied acceptance occurred. Fixed53 remains unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T104842Z-wadi-nitrate-tracer-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Wadi: nitrate tracer conversion and source-specific synonym scopes'
started_at: '2026-12-13T10:48:03.691681Z'
finished_at: '2026-12-13T10:48:42.571229Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    all ten selected native rows, two original ontology stanzas, selected primary
    methods/results and original Figure 2, and the entire private candidate, projection
    and difference. No independent peer review.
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
  - path: curation/record_annotation_corrections.tsv
    sha256: d35322a7e81205a0a6322999fde0f29ef97f5cf5e74e96e7844e2737f8b462a5
    role: context
  - path: curation/term_requests.tsv
    sha256: 73132b3bddef8449363d244f52f83aa3b7554f6d7aea27a00bb35dd0886eba4e
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/wadi.yaml
    sha256: 68cc6500c13f6f5db6df6b0244a319cbdd30a10e8deac0938e7ebefef97b4d17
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
- target_id: ENVO:00000031
  path: data/habitats/terrestrial/wadi.yaml
  label: wadi
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wadi.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
summary: A private three-node, two-edge graph describes nitrate tracer nitrogen reaching
  dinitrogen in intact wadi soil crusts. Four unique synonym scopes can be corrected
  through the existing native table; four overlapping ENVO/PREGO annotations remain
  unresolved. Maintained application and full acceptance are pending.
scope:
  description: Whole current wadi record and authoritative inputs, with one laboratory
    soil-crust tracer example.
  selection: ENVO:00000031 from the frozen expanded terrestrial graphless inventory.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000031
  exclusions:
  - target: Other wadis, field nitrogen budgets, historical PREGO samples and molecular
      mediators
    reason: The selected laboratory assay cannot establish wadi-wide fluxes, nitrate
      dose responses, exact field replication or causal assignment to taxa, genes
      or proteins.
checks:
- check_id: C1
  name: 'Focused native validation: current-strict'
  command: just validate-strict data/habitats/terrestrial/wadi.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000031
  summary: Actual exit zero; log SHA256 157c167553f580e498c2e8df8f9b69d34a2481e98a8492c59227bf8cb5e69d41.
- check_id: C2
  name: 'Focused native validation: overlay'
  command: just validate-causal .temp/soil-causal-20261210/wadi-abed2013-private-v2/wadi.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000031
  summary: Actual exit zero; log SHA256 10b8228fe756d9fb95c7df3f78eb3a8cf55f444f7dbbce2a6931df6d927917c0.
- check_id: C3
  name: 'Focused native validation: projection-strict'
  command: just validate-strict .temp/soil-causal-20261210/wadi-abed2013-private-v2/projection-wadi.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000031
  summary: Actual exit zero; log SHA256 a9a222a99ccc22b66d273cee2e660e2ad2e5f5700662a47d24d9f9761a190fff.
- check_id: C4
  name: Maintained application and full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000031
  summary: This is a private projection. Actual graph event, two native histories,
    forced canary, maintained regeneration, products and full acceptance are pending.
    The live QC covers the earlier committed batch.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wadi.yaml
  locator: Complete maintained YAML
  summary: EXACT/SEEDED wadi with an ENVO definition and strictly broader valley parent.
    One PREGO attestation has six TAXON assertions; all six labeled associations are
    displayed. No graph or measured parameter instance is present.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: 68cc6500c13f6f5db6df6b0244a319cbdd30a10e8deac0938e7ebefef97b4d17
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/wadi-native-rows.json
  locator: All ten selected native rows
  summary: PATHS, PREGO habitat and taxon rows, ontology term and subclass input account
    for identity, definition, parent, aliases and associations. Counts, ranks and
    source scores do not quantify the experiment.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: a02035a61abc17df3950f67e412044a738343c9640f5d175b3d02f7394461b14
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2013.55
  locator: Original sampling and intact-crust tracer Methods, denitrification Results
    and Figure 2
  summary: Topmost crusts from Wadi Al-Khoud were kept dry and incubated within three
    months. Intact pieces supplied labeled nitrate produced labeled dinitrogen; autoclaved
    controls lacked reported activity. The tracer assay used triplicates at 26 Celsius
    in light without shaking, initially under 80% helium and 20% oxygen. This establishes
    nitrogen-source conversion rather than a dose response.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: 142461df7e1809f5e5d519fecec959af9220179f1eed0eb6200c5bc19b84cc3b
- evidence_id: E4
  kind: primary_source
  reference: https://purl.obolibrary.org/obo/envo.obo
  locator: Verified 2026-10-23 wadi and valley stanzas
  summary: The original supports the current label, definition and valley parent.
    Coulee, gully and wash are related, wadi mouth is narrow, and wadis is exact.
    Arroyo and nullah are related; wadi bend and wadi junction are narrow.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/wadi-context-baseline.json
  locator: Exact source/text/scope assessment and native input capture
  summary: Coulee, gully, wadi mouth and wash have unique ENVO annotations and are
    eligible for native guarded correction. Arroyo, nullah, wadi bend and wadi junction
    also have distinct PREGO annotations; the current native guard does not preserve
    a source-specific correction across such matches.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: 2853d607c34c5745579e82ddcc502fd0a73b240b11b5adef6db890074bf0f286
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/wadi-abed2013-projection-proof-v2.json
  locator: Focused checks and complete corpus comparison
  summary: Three focused checks passed. The private projection changes only causal_graphs,
    four synonym scopes and derived curation history. All 3217 other complete concepts
    remain equal. No maintained input or actual event was changed.
  accessed_at: '2026-12-13T10:48:42.571229Z'
  support: supports
  snapshot_sha256: e5f0f38fce6cb54ae2c6b3f4203bfd311994453def25ea96136b63c311f0ca7b
assessments:
- assessment_id: A1
  area: identity
  topic: Landform identity and valley hierarchy
  outcome: supported
  target_ids:
  - ENVO:00000031
  evidence_ids:
  - E1
  - E2
  - E4
  summary: The ENVO identity denotes a seasonal watercourse valley, a real environmental
    habitat. The soil crust assay is a material-component example at the named wadi
    and does not redefine the landform. The original ontology supports the strictly
    broader valley parent.
- assessment_id: A2
  area: graph
  topic: Nitrate-derived nitrogen reaches dinitrogen
  outcome: supported
  target_ids:
  - ENVO:00000031
  evidence_ids:
  - E3
  - E6
  summary: The primary isotope assay and killed controls support the bounded conversion
    edge. The separate anammox assay was undetectable under its tested conditions,
    consistent with the authors’ denitrification interpretation. No universal anammox
    absence, gene-based mediation or field nitrogen budget is asserted.
- assessment_id: A3
  area: scope
  topic: Eight overstated ENVO alias scopes
  outcome: concern
  target_ids:
  - ENVO:00000031
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  summary: Four unique entries have supported guarded repairs. Four ENVO entries share
    their text with PREGO annotations and remain open because provenance must be preserved.
    The source alias wadis remains exact.
- assessment_id: A4
  area: provenance
  topic: Imported taxon associations and lifecycle
  outcome: supported
  target_ids:
  - ENVO:00000031
  evidence_ids:
  - E1
  - E2
  - E6
  summary: All six labeled PREGO associations, their ranks and source score, six TAXON
    assertions, definition and parent remain unchanged. They are not assigned to this
    experiment. Mapping status remains SEEDED and grounding EXACT.
- assessment_id: A5
  area: completeness
  topic: Private proposal and residual scope repairs
  outcome: concern
  target_ids:
  - ENVO:00000031
  evidence_ids:
  - E5
  - E6
  summary: Focused private validation is not maintained acceptance. The graph and
    four safe annotation repairs await application; four overlapping source annotations
    require separate implementation review.
findings:
- finding_id: F1
  issue_key: envo-00000031-abed2013-tracer-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported nitrate tracer conversion is not maintained
  description: The current record lacks a graph. The privately checked soil-crust
    tracer example awaits actual curation and full acceptance.
  target_ids:
  - ENVO:00000031
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wadi.yaml
    role: Potential authoritative causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific missing bounded mechanism example, not a universal
    mechanism for every wadi.
- finding_id: F2
  issue_key: envo-00000031-unique-synonym-scopes
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Four unique ENVO synonyms have overstated exact scopes
  description: Coulee, gully and wash should be related; wadi mouth should be narrow.
    The four privately projected corrections preserve all other annotations and source
    evidence.
  target_ids:
  - ENVO:00000031
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Source-typed synonyms are materially broader equivalence claims
    when flattened to exact.
- finding_id: F3
  issue_key: envo-00000031-synonym-source-collisions
  category: scope
  severity: major
  status: open
  certainty: confirmed
  title: Four remaining scope corrections require preserving both sources
  description: Arroyo, nullah, wadi bend and wadi junction have overstated ENVO exact
    scopes alongside distinct PREGO related entries. The current native correction
    guard rejects these multiple matches.
  target_ids:
  - ENVO:00000031
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Correcting source scope must not remove the independently
    imported PREGO annotations.
actions:
- action_id: R1
  description: After fixed53 acceptance, preserve this review and apply the bounded
    tracer graph and four unique scope corrections.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000031
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wadi.yaml
    role: Potential authoritative causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Native causal overlay and annotation loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Refresh current source hashes and all finding heads; persist the native proposal
    before mutation.
  - Append one actual graph event and two native histories, retaining source annotations
    and lifecycle.
  - Force and read the entire target canary, regenerate without pruning, inspect complete
    record/site differences, and run causal, strict, evidence, ontology, corpus, product
    and full QC.
  - Commit accepted work and save an applied follow-up before resolving F1 or F2.
    Keep F3 open.
- action_id: R2
  description: Review source-preserving annotation support before changing the four
    overlapping ENVO aliases.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000031
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/curate/record_annotation_corrections.py
    role: Source-preserving annotation correction constraints
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded record-specific annotation corrections
  generator: Guarded native annotation correction path
  acceptance_checks:
  - Retain independent ENVO and PREGO provenance when correcting just the ENVO scope.
  - Use meaningful regression checks, canaries and full native acceptance before resolving
    the residual finding.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive wadi mechanism
  coverage.
- The whole current record, all ten selected native rows, two original ontology stanzas,
  entire candidate/projection and complete difference were read.
- Primary inspection covers sampling, selected tracer and control methods/results
  and original Figure 2. Full molecular analyses, supplementary data and independent
  raw-data reanalysis are outside this assessment.
- Laboratory triplicates are not independent field sites. The source describes crust
  types and a named collection locality; no exact number of independent field collections
  is inferred.
- Tracer conversion does not prove increased total dinitrogen emission with nitrate
  dose, complete attribution to a named taxon, or a natural nitrogen budget.
- The existing PREGO isolation contexts and current taxon nomenclature were not independently
  revalidated; all associations are preserved as source assertions.
- Ontology scopes come from the verified 2026-10-23 release. Four ENVO/PREGO collisions
  remain unresolved.
- The public PMC PDF route returned a browser challenge and the publisher PDF URL
  returned an abstract/metadata HTML page. Neither response is treated as full-text
  evidence. Validated original evidence and figure remain local; no upload or shared-status
  claim.
- Hidden/ignored-inclusive overlay searching and native loading found no prior graph;
  no exact native target review was found.
- No canonical save, actual graph event/session history, maintained mutation, commit
  or applied acceptance occurred. Fixed53 remains unchanged.
links:
- https://doi.org/10.1038/ismej.2013.55
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3749496/
- https://purl.obolibrary.org/obo/envo.obo
- .temp/soil-causal-20261210/wadi-abed2013-projection-proof-v2.json
- .temp/soil-causal-20261210/wadi-abed2013-source-reading.json
```
