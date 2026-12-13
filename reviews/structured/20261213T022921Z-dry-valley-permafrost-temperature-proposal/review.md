# Dry valley: add a bounded permafrost incubation-temperature response

- Review: 20261213T022921Z-dry-valley-permafrost-temperature-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T02:17:24.674573Z
- Finished UTC: 2026-12-13T02:29:21.695226Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The ENVO dry-valley identity and broader valley parent reproduce the committed ontology slice. Goordial et al. supply a controlled temperature contrast for one sampled depth of University Valley permafrost. The three-node proposal describes laboratory acetate mineralization, preserving the distinction between the valley, sampled material and measured endpoint. Existing source and taxon metadata remain unchanged. Maintained application and full acceptance remain pending.

## Scope And Provenance

Entire dry-valley record, contributing PREGO and ontology rows, selected primary experiment, private overlay and complete native projection.

Selection: One graphless terrestrial owner from the hidden/ignored-inclusive routing scan outside the original soil worklist and existing queue.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ed3f143d5d0419f213fe266a971054fd37e02d94.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000128 | data/habitats/terrestrial/dry_valley.yaml | generated | dry valley |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:00000128 | Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-overlay-validation.log SHA256 4a195dc41552a01f6a27179a3ce2d740e4568d63468f8c2c04268087bc1666c0. |
| Native overlay or strict record check 2 | passed | True | ENVO:00000128 | Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-current-validation.log SHA256 4f9c80a544e01c71ae27c67bf7efe44c1145a34111da7d1c61bff357f31ed316. |
| Native overlay or strict record check 3 | passed | True | ENVO:00000128 | Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-projection-validation.log SHA256 35f5d7f09206682fd66156256f835129ecbc969dac214fdfd2e2626f277bc244. |
| Complete maintained acceptance | unavailable | True | ENVO:00000128 | The frozen ed3 QC run excludes this private candidate. Maintained application requires complete reproduction, rendering and full QC. |

## Scientific And Domain Assessments

### Valley identity and permafrost sampling

identity: supported. Targets: ENVO:00000128.

The dry-valley definition and valley superclass are retained. University Valley is described as lacking aquatic habitats, despite having a small glacier at its head and subsurface ice. Its permafrost core supplies the assayed material; the graph does not make soil, ice or a geographic name interchangeable with the valley feature.

### Controlled temperature and measured endpoint

graph: supported. Targets: ENVO:00000128.

Incubation temperature is an experimental factor; cumulative labelled-acetate mineralization is a measured environmental parameter. A context edge and an increases edge retain the exact sampled depth and temperature comparison. No unmeasured liquid-water mediator, taxon, gene or protein is inserted.

### Replication and environmental transfer

evidence: concern. Targets: ENVO:00000128.

Triplicate aliquots from one selected depth do not provide independent valley replication. Fixed-temperature parallel bottles are not a within-bottle warming intervention. Neither a cross-temperature P value nor a digitized effect size is claimed. Added acetate, long incubation and other nonresponsive samples preclude universal or field-flux interpretation.

### Source status and association provenance

consistency: supported. Targets: ENVO:00000128.

Five TAXON units, source scores, ranks and candidate pools remain PREGO association metadata. The graph does not assign these isolates activity in the experiment. There is no source-concept decision or basis to promote SEEDED. No host, anatomy or MIxS role is introduced.

### Graph enrichment and unverified external taxonomy

completeness: concern. Targets: ENVO:00000128.

One bounded experimental enrichment is supported, but not comprehensive habitat mechanisms. Fresh external taxonomy and original isolation-source verification remain unavailable after browser-verification responses; native IDs and names are preserved without claiming a successful external audit. Maintained application and an applied review remain necessary.

## Findings

### F1: A supported sampled-permafrost temperature response is not represented

minor / open / confirmed; issue key: envo-00000128-supported-permafrost-temperature-graph-missing.

The maintained record is graphless. A private three-node, two-edge overlay represents a controlled laboratory response for one sampled core depth. This goal-specific enrichment stays open until maintained application and acceptance.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded permafrost incubation-temperature graph after preceding curation is accepted and reviewed.

- Recheck accepted execution-base record, source rows and overlay absence.
- Append one actual ADD_CAUSAL_GRAPH event and one native session-history record with actual agent identity and checks.
- Inspect the native canary and complete generated diff; pass causal/strict checks, reproduction, rendering and full QC.
- Preserve SEEDED status, TAXON count units, PREGO associations and the valley versus sampled-compartment distinction.
- Retain fixed-temperature, sampled-depth, substrate and replication limits; save an evidence-backed applied follow-up.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/dry_valley.yaml; Entire generated record | supports | The EXACT, SEEDED record has an ENVO definition, broader valley parent, one related PREGO synonym, one TAXON-unit attestation of five and five ranked associations. A source seeding event is present; no graph is present. |
| E2 | .temp/soil-causal-20261210/dry-valley-current-native-context.json; Physical lines: PATHS 491; PREGO habitat 394; taxa 4097-4101; ontology 6693 and 6720; subclass edge 4760 | supports | Current identity, parent, labels and taxon metadata reproduce the committed input rows. Ontology rows have no deprecated or label-only flag. Exact-owner table selections contain no decision, definition, parent-exclusion or annotation-correction row. Physical overlay scanning and hidden/ignored-inclusive structured-review searches found no exact-owner overlay or review. |
| E3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4918446/; Goordial et al. 2016, Methods and Results; original PDF printed page 1619, Figure 3 middle column | supports | University Valley provides the sampled dry-valley compartment. Parallel fixed-temperature microcosms at +5 C and -5 C use labelled acetate and killed controls. Diamonds identify the 50-55 cm depth of the IT-5 cm core. The original plot visually supports greater live mineralization at +5 C. The snapshot hash identifies the validated publisher PDF. |
| E4 | https://doi.org/10.1038/ismej.2015.239; Sample collection and radiorespiration Methods; Results and Figure 3; original PDF pages 7-8 | supports | The source reading records aliquot replication, frozen storage, substrate addition, long incubation and the restriction to one responsive sample. Four of seven soils showed no detectable acetate mineralization at +5 C. Introduced-biomass and cryptoendolith assays are explicitly excluded. This snapshot hashes the reading assessment, not a second source original. |
| E5 | .temp/soil-causal-20261210/dry-valley-goordial-v2-projection-proof.json; Three actual native focused checks and complete before/after concept comparison | supports | Overlay and current/projected strict validation passed. Only causal_graphs changes in this owner; all 3217 other complete native concepts remain equal. No maintained event, history or record has been written. |

## Limits And Additional Notes

- Same-agent assessment of one selected primary experiment, not independent peer review or comprehensive dry-valley mechanisms.
- Primary main text and captions were read; original PDF pages 7-8 were visually inspected. Table 1 cells, supplementary data and all other PDF pages were not fully audited. No plot digitization, raw-data reanalysis, cross-temperature P value or measured detection threshold is claimed.
- One responsive core depth is selected. Four of seven sampled soils showed no detectable acetate mineralization even at +5 C. Laboratory replication is not independent field replication. This radiolabel assay does not estimate native soil-organic-matter turnover or field carbon release.
- The initial introduced-Planococcus experiment was excluded because it is not activation of the native community and has sample, inoculum-unit and label inconsistencies. Cryptoendolith comparisons are different materials.
- Existing taxon metadata match committed inputs. The five-page external web response was truncated; subsequent NCBI requests for two IDs returned browser-verification pages. No successful current external taxonomy or isolation-source verification is claimed.
- The fulltext XML matches an existing catalog object. Generic get failures do not establish remote absence. The current documented PMC public Cloud Service provided the original PDF and article metadata; provider MD5, identity and license were checked. Both new imports returned exit2 and remain durably local with Drive publication pending. No successful shared publication or retry is claimed.
- Ontology identity and parent labels were checked against the committed slice, not a fresh ontology release. Exact physical input locators are retained.
- This private review awaits native persistence. No maintained overlay, actual curation event/history, generated change, commit or full acceptance is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T022921Z-dry-valley-permafrost-temperature-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Dry valley: add a bounded permafrost incubation-temperature response'
started_at: '2026-12-13T02:17:24.674573Z'
finished_at: '2026-12-13T02:29:21.695226Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of the complete current record,
    exact native rows, primary main text, original Figures 3-5, complete candidate
    and native projection; no independent review.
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
  - path: data/habitats/terrestrial/dry_valley.yaml
    sha256: 85b321bf41c4e4e2a1e33864559f91d5038f8fe988fd8de1c56f8feca37b5867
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000128
  path: data/habitats/terrestrial/dry_valley.yaml
  label: dry valley
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Frozen PREGO habitat assertion
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Frozen taxon associations, not causal mediators
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact ontology identity and definition
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Proposed native causal overlay
summary: The ENVO dry-valley identity and broader valley parent reproduce the committed
  ontology slice. Goordial et al. supply a controlled temperature contrast for one
  sampled depth of University Valley permafrost. The three-node proposal describes
  laboratory acetate mineralization, preserving the distinction between the valley,
  sampled material and measured endpoint. Existing source and taxon metadata remain
  unchanged. Maintained application and full acceptance remain pending.
scope:
  description: Entire dry-valley record, contributing PREGO and ontology rows, selected
    primary experiment, private overlay and complete native projection.
  selection: One graphless terrestrial owner from the hidden/ignored-inclusive routing
    scan outside the original soil worklist and existing queue.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000128
  exclusions:
  - target: Other soil depths, introduced-biomass controls and sandstone cryptoendolith
      assays
    reason: These experiments are not pooled with the selected native-soil temperature
      response. No wider permafrost-owner acceptance is implied.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/dry-valley-goordial-v2-candidate/dry_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-overlay-validation.log
    SHA256 4a195dc41552a01f6a27179a3ce2d740e4568d63468f8c2c04268087bc1666c0.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/dry_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-current-validation.log
    SHA256 4f9c80a544e01c71ae27c67bf7efe44c1145a34111da7d1c61bff357f31ed316.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/dry-valley-goordial-v2-projection/dry_valley.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000128
  summary: Actual exit zero; log .temp/soil-causal-20261210/dry-valley-goordial-v2-projection-validation.log
    SHA256 35f5d7f09206682fd66156256f835129ecbc969dac214fdfd2e2626f277bc244.
- check_id: C4
  name: Complete maintained acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000128
  summary: The frozen ed3 QC run excludes this private candidate. Maintained application
    requires complete reproduction, rendering and full QC.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/dry_valley.yaml
  locator: Entire generated record
  summary: The EXACT, SEEDED record has an ENVO definition, broader valley parent,
    one related PREGO synonym, one TAXON-unit attestation of five and five ranked
    associations. A source seeding event is present; no graph is present.
  accessed_at: '2026-12-13T02:29:21.695226Z'
  support: supports
  snapshot_sha256: 85b321bf41c4e4e2a1e33864559f91d5038f8fe988fd8de1c56f8feca37b5867
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/dry-valley-current-native-context.json
  locator: 'Physical lines: PATHS 491; PREGO habitat 394; taxa 4097-4101; ontology
    6693 and 6720; subclass edge 4760'
  summary: Current identity, parent, labels and taxon metadata reproduce the committed
    input rows. Ontology rows have no deprecated or label-only flag. Exact-owner table
    selections contain no decision, definition, parent-exclusion or annotation-correction
    row. Physical overlay scanning and hidden/ignored-inclusive structured-review
    searches found no exact-owner overlay or review.
  accessed_at: '2026-12-13T02:29:21.695226Z'
  support: supports
  snapshot_sha256: f9c107866fdf58758e0df99b96975a89478e58866070df54d08bde101a9c5735
- evidence_id: E3
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4918446/
  locator: Goordial et al. 2016, Methods and Results; original PDF printed page 1619,
    Figure 3 middle column
  summary: University Valley provides the sampled dry-valley compartment. Parallel
    fixed-temperature microcosms at +5 C and -5 C use labelled acetate and killed
    controls. Diamonds identify the 50-55 cm depth of the IT-5 cm core. The original
    plot visually supports greater live mineralization at +5 C. The snapshot hash
    identifies the validated publisher PDF.
  accessed_at: '2026-12-13T02:29:21.695226Z'
  support: supports
  snapshot_sha256: 1c1a40e324b5d3801c014d97d32c6ffb8c13ee7109d49293dd8b33ab578981bf
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2015.239
  locator: Sample collection and radiorespiration Methods; Results and Figure 3; original
    PDF pages 7-8
  summary: The source reading records aliquot replication, frozen storage, substrate
    addition, long incubation and the restriction to one responsive sample. Four of
    seven soils showed no detectable acetate mineralization at +5 C. Introduced-biomass
    and cryptoendolith assays are explicitly excluded. This snapshot hashes the reading
    assessment, not a second source original.
  accessed_at: '2026-12-13T02:29:21.695226Z'
  support: supports
  snapshot_sha256: ddfd3a174f01ea25d799ac7598c438e52977d5e7fc9f4ffa81b49a9c49e55e08
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/dry-valley-goordial-v2-projection-proof.json
  locator: Three actual native focused checks and complete before/after concept comparison
  summary: Overlay and current/projected strict validation passed. Only causal_graphs
    changes in this owner; all 3217 other complete native concepts remain equal. No
    maintained event, history or record has been written.
  accessed_at: '2026-12-13T02:29:21.695226Z'
  support: supports
  snapshot_sha256: 82b81dbf16de64a18b1d485344648458f0d95aad9db50e32b59c738d968d8219
assessments:
- assessment_id: A1
  area: identity
  topic: Valley identity and permafrost sampling
  outcome: supported
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The dry-valley definition and valley superclass are retained. University
    Valley is described as lacking aquatic habitats, despite having a small glacier
    at its head and subsurface ice. Its permafrost core supplies the assayed material;
    the graph does not make soil, ice or a geographic name interchangeable with the
    valley feature.
- assessment_id: A2
  area: graph
  topic: Controlled temperature and measured endpoint
  outcome: supported
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E3
  - E4
  summary: Incubation temperature is an experimental factor; cumulative labelled-acetate
    mineralization is a measured environmental parameter. A context edge and an increases
    edge retain the exact sampled depth and temperature comparison. No unmeasured
    liquid-water mediator, taxon, gene or protein is inserted.
- assessment_id: A3
  area: evidence
  topic: Replication and environmental transfer
  outcome: concern
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E3
  - E4
  summary: Triplicate aliquots from one selected depth do not provide independent
    valley replication. Fixed-temperature parallel bottles are not a within-bottle
    warming intervention. Neither a cross-temperature P value nor a digitized effect
    size is claimed. Added acetate, long incubation and other nonresponsive samples
    preclude universal or field-flux interpretation.
- assessment_id: A4
  area: consistency
  topic: Source status and association provenance
  outcome: supported
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Five TAXON units, source scores, ranks and candidate pools remain PREGO
    association metadata. The graph does not assign these isolates activity in the
    experiment. There is no source-concept decision or basis to promote SEEDED. No
    host, anatomy or MIxS role is introduced.
- assessment_id: A5
  area: completeness
  topic: Graph enrichment and unverified external taxonomy
  outcome: concern
  target_ids:
  - ENVO:00000128
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: One bounded experimental enrichment is supported, but not comprehensive
    habitat mechanisms. Fresh external taxonomy and original isolation-source verification
    remain unavailable after browser-verification responses; native IDs and names
    are preserved without claiming a successful external audit. Maintained application
    and an applied review remain necessary.
findings:
- finding_id: F1
  issue_key: envo-00000128-supported-permafrost-temperature-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported sampled-permafrost temperature response is not represented
  description: The maintained record is graphless. A private three-node, two-edge
    overlay represents a controlled laboratory response for one sampled core depth.
    This goal-specific enrichment stays open until maintained application and acceptance.
  target_ids:
  - ENVO:00000128
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Proposed native causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: One scoped graph proposal. Unavailable external taxonomy verification
    is not evidence that any source taxon is wrong and does not justify an invented
    repair.
actions:
- action_id: R1
  description: Apply the bounded permafrost incubation-temperature graph after preceding
    curation is accepted and reviewed.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00000128
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/dry_valley.yaml
    role: Proposed native causal overlay
  generator: Native causal-overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck accepted execution-base record, source rows and overlay absence.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session-history record
    with actual agent identity and checks.
  - Inspect the native canary and complete generated diff; pass causal/strict checks,
    reproduction, rendering and full QC.
  - Preserve SEEDED status, TAXON count units, PREGO associations and the valley versus
    sampled-compartment distinction.
  - Retain fixed-temperature, sampled-depth, substrate and replication limits; save
    an evidence-backed applied follow-up.
limitations:
- Same-agent assessment of one selected primary experiment, not independent peer review
  or comprehensive dry-valley mechanisms.
- Primary main text and captions were read; original PDF pages 7-8 were visually inspected.
  Table 1 cells, supplementary data and all other PDF pages were not fully audited.
  No plot digitization, raw-data reanalysis, cross-temperature P value or measured
  detection threshold is claimed.
- One responsive core depth is selected. Four of seven sampled soils showed no detectable
  acetate mineralization even at +5 C. Laboratory replication is not independent field
  replication. This radiolabel assay does not estimate native soil-organic-matter
  turnover or field carbon release.
- The initial introduced-Planococcus experiment was excluded because it is not activation
  of the native community and has sample, inoculum-unit and label inconsistencies.
  Cryptoendolith comparisons are different materials.
- Existing taxon metadata match committed inputs. The five-page external web response
  was truncated; subsequent NCBI requests for two IDs returned browser-verification
  pages. No successful current external taxonomy or isolation-source verification
  is claimed.
- The fulltext XML matches an existing catalog object. Generic get failures do not
  establish remote absence. The current documented PMC public Cloud Service provided
  the original PDF and article metadata; provider MD5, identity and license were checked.
  Both new imports returned exit2 and remain durably local with Drive publication
  pending. No successful shared publication or retry is claimed.
- Ontology identity and parent labels were checked against the committed slice, not
  a fresh ontology release. Exact physical input locators are retained.
- This private review awaits native persistence. No maintained overlay, actual curation
  event/history, generated change, commit or full acceptance is claimed.
links:
- https://doi.org/10.1038/ismej.2015.239
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4918446/
- https://pmc.ncbi.nlm.nih.gov/tools/pmcaws/
```
