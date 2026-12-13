# Silty and intertidal sediment: prepared-microcosm nitrogen responses

- Review: 20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T00:39:17.665015Z
- Finished UTC: 2026-12-13T00:39:56.411708Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

One experiment in defaunated intertidal silty sediment supports higher final overlying-water ammonium after copepod addition and a lower fitted initial N2O production rate in a post-incubation assay after combined copepod and diatom addition. Two private overlays preserve the experimental preparation and endpoint scope. They pass focused native checks but remain unapplied.

## Scope And Provenance

Whole current silty-sediment and intertidal-sediment records, exact maintained source rows, complete proposed overlays and generated projections, and selected primary Stock et al. 2014 evidence.

Selection: Two ungraphed soil-adjacent sediment owners whose material descriptions match the inspected experiment; this is a bounded explicit batch, not a sample-based corpus verdict.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000119 | data/habitats/terrestrial/silty_sediment.yaml | generated | silty sediment |
| ENVO:00002179 | data/habitats/terrestrial/intertidal_sediment.yaml | generated | intertidal sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:01000119 | Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-overlay-validation.log SHA256 7f5279a7d76c0094eb9364ff07d12805cc9c9a26be387dcc3b31e9390a08e8ca. Focused validation only. |
| Native overlay or strict record check 2 | passed | True | ENVO:01000119 | Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-current-validation.log SHA256 80d592548e9aa500a785804683907860f1b290b1430476bdb6e75147908b9bd3. Focused validation only. |
| Native overlay or strict record check 3 | passed | True | ENVO:00002179 | Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-overlay-validation.log SHA256 8500be4bcb3510c15462a2a29ef09fdcf51153e12cadd3b390351710b0cbba62. Focused validation only. |
| Native overlay or strict record check 4 | passed | True | ENVO:00002179 | Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-current-validation.log SHA256 df1ea92ed36ccf113b25e9ec5ed28b6114f3915cc913d14055ae06aac2362659. Focused validation only. |
| Native overlay or strict record check 5 | passed | True | ENVO:01000119 | Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-projection-validation.log SHA256 4864290e2600c4c985f4a81a8ec7c812e51fc87c9d087d267f3e94f4b22cec77. Focused validation only. |
| Native overlay or strict record check 6 | passed | True | ENVO:00002179 | Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-projection-validation.log SHA256 54e6f8fefe57d0f5e59bb7da58746f109b0032fae0c00eaa9b538b6c2e8523ff. Focused validation only. |
| Frozen full quality gate and future application acceptance | unavailable | True | ENVO:01000119, ENVO:00002179 | The full quality run at frozen ed3 remains active, session 14218. It does not include these private candidates. Future maintained application, history, generation, rendering and full QC remain required. |

## Scientific And Domain Assessments

### Material placement

identity: supported. Targets: ENVO:01000119, ENVO:00002179.

The source explicitly supplies intertidal silty sediment. Both owners retain their native TERRESTRIAL classification, which is not treated as a marine-material exclusion. These are two material descriptions of one experiment, not equivalent habitat identities or independent replicates.

### Contrasts, directions and endpoint types

graph: supported. Targets: ENVO:01000119, ENVO:00002179.

Copepod-only and combined additions are separate EXPERIMENTAL_FACTOR nodes. Ammonium concentration is an ENVIRONMENTAL_PARAMETER. The post-incubation assay is an EXPERIMENTAL_FACTOR; its edge explicitly decreases the fitted initial N2O rate measured by that assay. The graph does not substitute an assay for a biological process.

### Preparation, statistics and mediation limits

evidence: supported. Targets: ENVO:01000119, ENVO:00002179.

Four microcosms per treatment per light condition and the defaunation preparation are explicit. The fitted rate is limited to the supplemented post-incubation assay. Conflicting post-hoc test descriptions remain disclosed. Proposed DNRA, sulfide, carbon-excretion and diatom-survival mediators are not encoded as established.

### Preserved native source metadata

consistency: supported. Targets: ENVO:01000119, ENVO:00002179.

EXACT grounding, SEEDED status, source counts and units, scores, parent, synonyms and all 30 displayed taxon associations are preserved. No taxon association is treated as an experimental actor, and graph addition alone will not promote mapping status.

### Unapplied bounded enrichment

completeness: unknown. Targets: ENVO:01000119, ENVO:00002179.

Two supported material placements are prepared but unapplied. Native events and histories, regenerated records and products, acceptance checks and applied follow-up remain outstanding. This source does not resolve all mechanisms or microbial actors in either habitat.

## Findings

### F1: Supported prepared-sediment responses are unrepresented

minor / open / confirmed; issue key: silty-intertidal-sediment-stock-nitrogen-responses-unrepresented.

Neither maintained owner has a causal overlay. The inspected intervention supports two bounded endpoint contrasts in one source experiment, and the private proposals preserve those limits. This is a goal-specific enrichment opportunity, not a claim that either existing record violates the schema or that all relevant sediment biology is now known.

## Recommended Actions And Acceptance Checks

### R1

Apply both reviewed overlays after frozen-run acceptance and recheck of their actual execution base.

- Recheck source, candidate and owner hashes and exact overlay absence; preserve earlier application scopes.
- Append one actual ADD_CAUSAL_GRAPH event and one native curation history per owner.
- Validate overlays, inspect both native canaries and all generated changes, then complete strict validation, corpus reproduction, rendering and full QC.
- Keep both source placements tied to one experiment, preserve source metadata and SEEDED status, and retain assay and mediation limits.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/silty_sediment.yaml; Whole maintained silty-sediment record | supports | ENVO:01000119 is EXACT and SEEDED with sediment ENVO:00002007 as parent. The ENVO definition specifies average particle diameter 3.9-62.5 micrometers. PREGO contributes 57 TAXON assertions and 25 displayed associations. Every existing field remains unchanged in the private projection. |
| E2 | data/habitats/terrestrial/intertidal_sediment.yaml; Whole maintained intertidal-sediment record | supports | ENVO:00002179 is EXACT and SEEDED, with sediment ENVO:00002007 as parent and no ontology definition. PREGO contributes five TAXON assertions and five displayed associations. No definition is invented, and every existing field remains unchanged in the projection. |
| E3 | .temp/soil-causal-20261210/stock-sediment-current-native-context.json; PATHS rows 662 and 771; ontology rows 7260 and 7619; subclass rows 5377 and 5769; PREGO habitat rows 217 and 397; taxa rows 6214-6218 and 7679-7703 | supports | Exact rows reproduce the owners, parent, source counts, synonyms, channels and displayed taxon associations. Physical recursive searches including hidden and ignored YAML found no exact-owner maintained overlay or prior canonical target review. This is bounded to the stated maintained trees, not an assertion that no private work exists. |
| E4 | https://doi.org/10.1371/journal.pone.0111001; Original PDF page 2: Field sampling and Experimental setup | supports | The February 2013 collection comprised surface 0-3 cm silty sediment from the Paulina intertidal mudflat. Sieved material had average median grain size 56.89 +/- 0.25 micrometers, N=3. Frozen, thawed and mixed 80-g aliquots supplied microcosms. The explicitly stated material supports both placements; the median is not an arithmetic mean or a complete particle-size distribution. |
| E5 | https://doi.org/10.1371/journal.pone.0111001; Original PDF pages 2-3: experimental design and nutrient results; Table 1, page 4, visually inspected | supports | There were four microcosms per treatment per light regime, at 15 C for 7.5 days, with half-water renewals on days 5 and 6. Copepod-only addition (200 per microcosm) produced higher final overlying-water ammonium than blank: 467.19 +/- 9.70 versus 360.03 +/- 24.42 micromolar, mean +/- SE. The reported DTK superscripts differ. This is a final concentration contrast, not a pathway-specific production rate. |
| E6 | https://doi.org/10.1371/journal.pone.0111001; Original PDF pages 2-3: acetylene assay, exponential model and Results; Figure 1, page 5, visually inspected | supports | The combined 200-copepod plus 4 x 10^5 Navicula-cell treatment lowered fitted initial N2O production in a subsequent anaerobic acetylene assay relative to blank. The assay supplemented 30 g wet sediment and 20 mL water with nitrate and glucose at 25 C. Results report P&lt;0.001, but the Methods and caption name different post-hoc tests. No exact rate, field flux or independent significance reconstruction is claimed. |
| E7 | https://doi.org/10.1371/journal.pone.0111001; Discussion and original Figure 2 caption, pages 4-5, visually inspected | supports | The proposed DNRA, sulfur and excretion interactions are explicitly described as assumed explanations. These comparisons do not isolate those mediators. Both overlays reference the same experiment, with no increase in experimental replication. |
| E8 | .temp/soil-causal-20261210/stock-sediment-projection-proof.json; Complete native composition and six focused checks | supports | Only the two selected owners gain causal_graphs; all 3216 other complete concepts are unchanged. Both overlay checks and strict checks of both current and projected records returned zero. No actual event, maintained application or append-only history has occurred. |

## Limits And Additional Notes

- Same-agent assessment of one primary experiment; no independent peer review, complete habitat survey or corpus-wide scientific completion.
- Original Methods and Results on pages 2-3 and Table 1 and Figures 1-2 on pages 4-5 were visually inspected. Supplements and raw data were not reanalyzed.
- The DOI, PMID 25360602 and PMCID PMC4215923 were verified against primary publication metadata. The original publisher PDF is locally validated. Its CC BY registration attempt, session 68812, exited 1 with a generic failure; shared publication and durable library import are not verified.
- The source reports a median grain size, whereas the silty-sediment ontology definition says average particle diameter. Placement relies on the explicit source material description; no equality of these statistics is inferred.
- The Methods and Figure 1 caption conflict about post-hoc tests for fitted rates. The reported contrast and visible direction are retained without an independent statistics reconstruction.
- Imported PREGO associations, including named taxa, were read as source annotations. Their residency and taxonomic correspondence were not independently audited; none is selected as a causal actor.
- There is no direct field N2O flux, isolated DNRA effect, identified bacterial actor, protein mechanism or generalization to all silty or intertidal sediment.
- The proposals remain private and unapplied while full QC is pending. No actual graph event, native history, canonical review save or commit is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T003956Z-silty-intertidal-sediment-nitrogen-proposal
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Silty and intertidal sediment: prepared-microcosm nitrogen responses'
started_at: '2026-12-13T00:39:17.665015Z'
finished_at: '2026-12-13T00:39:56.411708Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-source inspection and complete candidate
    review, without independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: ed3f143d5d0419f213fe266a971054fd37e02d94
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: 18f9f999048d1ebe180a3d7cd3e471ab7c254d604c667ded3cec391c79322d4b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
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
  - path: data/habitats/terrestrial/intertidal_sediment.yaml
    sha256: c2b898ba5e281b6dc9d8f6f2dd34977f720bc62701c3758e54a38ee76852c914
    role: target
  - path: data/habitats/terrestrial/silty_sediment.yaml
    sha256: 3c7eb46adaa4fbccec1a34d7488a8399841eadef836960a5c16d74c76b78c273
    role: target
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
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000119
  path: data/habitats/terrestrial/silty_sediment.yaml
  label: silty sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silty_sediment.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
- target_id: ENVO:00002179
  path: data/habitats/terrestrial/intertidal_sediment.yaml
  label: intertidal sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Proposed native causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator
summary: One experiment in defaunated intertidal silty sediment supports higher final
  overlying-water ammonium after copepod addition and a lower fitted initial N2O production
  rate in a post-incubation assay after combined copepod and diatom addition. Two
  private overlays preserve the experimental preparation and endpoint scope. They
  pass focused native checks but remain unapplied.
scope:
  description: Whole current silty-sediment and intertidal-sediment records, exact
    maintained source rows, complete proposed overlays and generated projections,
    and selected primary Stock et al. 2014 evidence.
  selection: Two ungraphed soil-adjacent sediment owners whose material descriptions
    match the inspected experiment; this is a bounded explicit batch, not a sample-based
    corpus verdict.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:01000119
  - ENVO:00002179
  exclusions:
  - target: Other sediment owners and broader corpus coverage
    reason: No transfer beyond the two exact material owners and no claim of scientific
      completeness for all sediments.
  - target: Experimental roles or residency of PREGO taxa
    reason: Imported taxon associations are retained but not independently authenticated
      or used as causal actors.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/stock-sediment-candidates/silty_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000119
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-overlay-validation.log
    SHA256 7f5279a7d76c0094eb9364ff07d12805cc9c9a26be387dcc3b31e9390a08e8ca. Focused
    validation only.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/silty_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000119
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-current-validation.log
    SHA256 80d592548e9aa500a785804683907860f1b290b1430476bdb6e75147908b9bd3. Focused
    validation only.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-causal .temp/soil-causal-20261210/stock-sediment-candidates/intertidal_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-overlay-validation.log
    SHA256 8500be4bcb3510c15462a2a29ef09fdcf51153e12cadd3b390351710b0cbba62. Focused
    validation only.
- check_id: C4
  name: Native overlay or strict record check 4
  command: just validate-strict data/habitats/terrestrial/intertidal_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-current-validation.log
    SHA256 df1ea92ed36ccf113b25e9ec5ed28b6114f3915cc913d14055ae06aac2362659. Focused
    validation only.
- check_id: C5
  name: Native overlay or strict record check 5
  command: just validate-strict .temp/soil-causal-20261210/stock-sediment-projections/silty_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000119
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-silty_sediment-projection-validation.log
    SHA256 4864290e2600c4c985f4a81a8ec7c812e51fc87c9d087d267f3e94f4b22cec77. Focused
    validation only.
- check_id: C6
  name: Native overlay or strict record check 6
  command: just validate-strict .temp/soil-causal-20261210/stock-sediment-projections/intertidal_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002179
  summary: Observed exit zero. Log .temp/soil-causal-20261210/stock-intertidal_sediment-projection-validation.log
    SHA256 54e6f8fefe57d0f5e59bb7da58746f109b0032fae0c00eaa9b538b6c2e8523ff. Focused
    validation only.
- check_id: C7
  name: Frozen full quality gate and future application acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  summary: The full quality run at frozen ed3 remains active, session 14218. It does
    not include these private candidates. Future maintained application, history,
    generation, rendering and full QC remain required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/silty_sediment.yaml
  locator: Whole maintained silty-sediment record
  summary: ENVO:01000119 is EXACT and SEEDED with sediment ENVO:00002007 as parent.
    The ENVO definition specifies average particle diameter 3.9-62.5 micrometers.
    PREGO contributes 57 TAXON assertions and 25 displayed associations. Every existing
    field remains unchanged in the private projection.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 3c7eb46adaa4fbccec1a34d7488a8399841eadef836960a5c16d74c76b78c273
- evidence_id: E2
  kind: record_content
  reference: data/habitats/terrestrial/intertidal_sediment.yaml
  locator: Whole maintained intertidal-sediment record
  summary: ENVO:00002179 is EXACT and SEEDED, with sediment ENVO:00002007 as parent
    and no ontology definition. PREGO contributes five TAXON assertions and five displayed
    associations. No definition is invented, and every existing field remains unchanged
    in the projection.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: c2b898ba5e281b6dc9d8f6f2dd34977f720bc62701c3758e54a38ee76852c914
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/stock-sediment-current-native-context.json
  locator: PATHS rows 662 and 771; ontology rows 7260 and 7619; subclass rows 5377
    and 5769; PREGO habitat rows 217 and 397; taxa rows 6214-6218 and 7679-7703
  summary: Exact rows reproduce the owners, parent, source counts, synonyms, channels
    and displayed taxon associations. Physical recursive searches including hidden
    and ignored YAML found no exact-owner maintained overlay or prior canonical target
    review. This is bounded to the stated maintained trees, not an assertion that
    no private work exists.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: f5760e8ab329c1eb66f58c02a01c15800c82ee8f0d9340f5488165d715038b85
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0111001
  locator: 'Original PDF page 2: Field sampling and Experimental setup'
  summary: The February 2013 collection comprised surface 0-3 cm silty sediment from
    the Paulina intertidal mudflat. Sieved material had average median grain size
    56.89 +/- 0.25 micrometers, N=3. Frozen, thawed and mixed 80-g aliquots supplied
    microcosms. The explicitly stated material supports both placements; the median
    is not an arithmetic mean or a complete particle-size distribution.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 631c49642fc8214b7823d28865888bc7b03cceb04937bee23a69dcad2d541256
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0111001
  locator: 'Original PDF pages 2-3: experimental design and nutrient results; Table
    1, page 4, visually inspected'
  summary: 'There were four microcosms per treatment per light regime, at 15 C for
    7.5 days, with half-water renewals on days 5 and 6. Copepod-only addition (200
    per microcosm) produced higher final overlying-water ammonium than blank: 467.19
    +/- 9.70 versus 360.03 +/- 24.42 micromolar, mean +/- SE. The reported DTK superscripts
    differ. This is a final concentration contrast, not a pathway-specific production
    rate.'
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 631c49642fc8214b7823d28865888bc7b03cceb04937bee23a69dcad2d541256
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0111001
  locator: 'Original PDF pages 2-3: acetylene assay, exponential model and Results;
    Figure 1, page 5, visually inspected'
  summary: The combined 200-copepod plus 4 x 10^5 Navicula-cell treatment lowered
    fitted initial N2O production in a subsequent anaerobic acetylene assay relative
    to blank. The assay supplemented 30 g wet sediment and 20 mL water with nitrate
    and glucose at 25 C. Results report P<0.001, but the Methods and caption name
    different post-hoc tests. No exact rate, field flux or independent significance
    reconstruction is claimed.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 631c49642fc8214b7823d28865888bc7b03cceb04937bee23a69dcad2d541256
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0111001
  locator: Discussion and original Figure 2 caption, pages 4-5, visually inspected
  summary: The proposed DNRA, sulfur and excretion interactions are explicitly described
    as assumed explanations. These comparisons do not isolate those mediators. Both
    overlays reference the same experiment, with no increase in experimental replication.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 631c49642fc8214b7823d28865888bc7b03cceb04937bee23a69dcad2d541256
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/stock-sediment-projection-proof.json
  locator: Complete native composition and six focused checks
  summary: Only the two selected owners gain causal_graphs; all 3216 other complete
    concepts are unchanged. Both overlay checks and strict checks of both current
    and projected records returned zero. No actual event, maintained application or
    append-only history has occurred.
  accessed_at: '2026-12-13T00:39:56.411708Z'
  support: supports
  snapshot_sha256: 629808762479850dea61fc9f6c8901fccbccc0bf8d0ca48801aec6f66f1ac4aa
assessments:
- assessment_id: A1
  area: identity
  topic: Material placement
  outcome: supported
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The source explicitly supplies intertidal silty sediment. Both owners retain
    their native TERRESTRIAL classification, which is not treated as a marine-material
    exclusion. These are two material descriptions of one experiment, not equivalent
    habitat identities or independent replicates.
- assessment_id: A2
  area: graph
  topic: Contrasts, directions and endpoint types
  outcome: supported
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  evidence_ids:
  - E5
  - E6
  summary: Copepod-only and combined additions are separate EXPERIMENTAL_FACTOR nodes.
    Ammonium concentration is an ENVIRONMENTAL_PARAMETER. The post-incubation assay
    is an EXPERIMENTAL_FACTOR; its edge explicitly decreases the fitted initial N2O
    rate measured by that assay. The graph does not substitute an assay for a biological
    process.
- assessment_id: A3
  area: evidence
  topic: Preparation, statistics and mediation limits
  outcome: supported
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: Four microcosms per treatment per light condition and the defaunation preparation
    are explicit. The fitted rate is limited to the supplemented post-incubation assay.
    Conflicting post-hoc test descriptions remain disclosed. Proposed DNRA, sulfide,
    carbon-excretion and diatom-survival mediators are not encoded as established.
- assessment_id: A4
  area: consistency
  topic: Preserved native source metadata
  outcome: supported
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  summary: EXACT grounding, SEEDED status, source counts and units, scores, parent,
    synonyms and all 30 displayed taxon associations are preserved. No taxon association
    is treated as an experimental actor, and graph addition alone will not promote
    mapping status.
- assessment_id: A5
  area: completeness
  topic: Unapplied bounded enrichment
  outcome: unknown
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  evidence_ids:
  - E7
  - E8
  summary: Two supported material placements are prepared but unapplied. Native events
    and histories, regenerated records and products, acceptance checks and applied
    follow-up remain outstanding. This source does not resolve all mechanisms or microbial
    actors in either habitat.
findings:
- finding_id: F1
  issue_key: silty-intertidal-sediment-stock-nitrogen-responses-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Supported prepared-sediment responses are unrepresented
  description: Neither maintained owner has a causal overlay. The inspected intervention
    supports two bounded endpoint contrasts in one source experiment, and the private
    proposals preserve those limits. This is a goal-specific enrichment opportunity,
    not a claim that either existing record violates the schema or that all relevant
    sediment biology is now known.
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silty_sediment.yaml
    role: Proposed native causal overlay for silty sediment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Proposed native causal overlay for intertidal sediment
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E7
  - E8
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Non-blocking enrichment supported for exactly two owners;
    no unsupported existing causal graph is alleged.
actions:
- action_id: R1
  description: Apply both reviewed overlays after frozen-run acceptance and recheck
    of their actual execution base.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000119
  - ENVO:00002179
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/silty_sediment.yaml
    role: Proposed native causal overlay for silty sediment
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/intertidal_sediment.yaml
    role: Proposed native causal overlay for intertidal sediment
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck source, candidate and owner hashes and exact overlay absence; preserve
    earlier application scopes.
  - Append one actual ADD_CAUSAL_GRAPH event and one native curation history per owner.
  - Validate overlays, inspect both native canaries and all generated changes, then
    complete strict validation, corpus reproduction, rendering and full QC.
  - Keep both source placements tied to one experiment, preserve source metadata and
    SEEDED status, and retain assay and mediation limits.
limitations:
- Same-agent assessment of one primary experiment; no independent peer review, complete
  habitat survey or corpus-wide scientific completion.
- Original Methods and Results on pages 2-3 and Table 1 and Figures 1-2 on pages 4-5
  were visually inspected. Supplements and raw data were not reanalyzed.
- The DOI, PMID 25360602 and PMCID PMC4215923 were verified against primary publication
  metadata. The original publisher PDF is locally validated. Its CC BY registration
  attempt, session 68812, exited 1 with a generic failure; shared publication and
  durable library import are not verified.
- The source reports a median grain size, whereas the silty-sediment ontology definition
  says average particle diameter. Placement relies on the explicit source material
  description; no equality of these statistics is inferred.
- The Methods and Figure 1 caption conflict about post-hoc tests for fitted rates.
  The reported contrast and visible direction are retained without an independent
  statistics reconstruction.
- Imported PREGO associations, including named taxa, were read as source annotations.
  Their residency and taxonomic correspondence were not independently audited; none
  is selected as a causal actor.
- There is no direct field N2O flux, isolated DNRA effect, identified bacterial actor,
  protein mechanism or generalization to all silty or intertidal sediment.
- The proposals remain private and unapplied while full QC is pending. No actual graph
  event, native history, canonical review save or commit is claimed.
```
