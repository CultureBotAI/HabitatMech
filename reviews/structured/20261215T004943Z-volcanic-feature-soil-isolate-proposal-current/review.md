# Volcanic feature: hierarchy, synonym and soil-isolate assay proposal

- Review: 20261215T004943Z-volcanic-feature-soil-isolate-proposal-current
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T00:49:33Z
- Finished UTC: 2026-12-15T00:49:43Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two scoped input corrections and one laboratory assay graph are supported in a validated private projection. The graph reuses the caldera experiment with explicit Solfatara soil-isolate scope. All three changes remain unapplied.

## Scope And Provenance

Whole record, exact contributing GOLD/ontology rows, original ontology stanzas, selected primary assay and complete private projection.

Selection: ENVO:00000094 from the remaining terrestrial graphless inventory; outside both the frozen 68-owner batch and the prepared next17 application.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6d47fa30ca8e3b4e8e4b3333991cbc85555a4d43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000094 | data/habitats/terrestrial/volcanic_feature.yaml | generated | volcanic feature |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-schema | passed | True | ENVO:00000094 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete output was read. |
| current-strict | passed | True | ENVO:00000094 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete output was read. |
| overlay-validation | passed | True | ENVO:00000094 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete output was read. |
| projection-strict | passed | True | ENVO:00000094 | Retained prior check on the hash-verified proposal or unchanged inspected target: Actual command exited zero; complete output was read. |
| Applied curation acceptance | unavailable | True | ENVO:00000094 | Actual inputs/events/history, forced canary, corpus/site regeneration, ontology correspondence and full applied QC remain pending. The preceding 17-owner batch has passed full QC at c7b8acbd1c338f5733c0cacd8623af065018be46; this proposal has not been applied. |
| Current input and proposal correspondence | passed | True | ENVO:00000094 | Actual completed input comparison passed. The entire intervening table diff was read and its disjoint owner scope reassessed. All target and proposal bytes match the prior inspected observations. |

## Scientific And Domain Assessments

### Landform identity and strict parents

identity: concern. Targets: ENVO:00000094.

The canonical landform identity is retained. Terrestrial-biome context is not a strict genus; its scoped exclusion leaves surface landform. Distinct MIxS roles do not justify re-grounding this owner to forest biome or volcanic soil.

### Experimental scope and causal contrast

graph: supported. Targets: ENVO:00000094.

The laboratory oxygen contrast supports increased hydrogen-supported respiration in the specified whole-cell preparation. The provenance edge supplies habitat context only. No field flux, universal threshold, direct hydrogen-uptake rate, formal significance or specific protein causation is inferred. Reuse under caldera and volcanic feature is one experiment.

### Typed synonym correspondence

grounding: concern. Targets: ENVO:00000094.

Restore RELATED scope only for the imported ENVO volcanic landform annotation. The inherited bare GOLD label remains scoped by its full path; no global extractor repair is claimed.

### Source counts, lifecycle and exact projection

provenance: supported. Targets: ENVO:00000094.

The candidate preserves identity, category, status, GOLD source path/count/unit, three-node provenance and seed history. The two extra projected history entries are derived from proposed rows, not actual curation events. All other complete concepts remain unchanged.

### Current source and retained evidence scope

provenance: supported. Targets: ENVO:00000094.

Current committed input bytes and original proposal proof hashes are verified. The inspected intervening table rows do not alter this owner or its proposed mechanism. Earlier source-reading limits remain in force; application remains pending.

## Findings

### F1: GOLD context incorrectly adds a biome parent

major / open / confirmed; issue key: volcanic-feature-gold-biome-context-parent.

The current parent list makes this volcanic landform a subtype of terrestrial biome. Exclude only the exact GOLD.7db97c2b91 contribution; preserve the independent surface-landform parent.

### F2: Ontology related synonym is emitted as exact

minor / open / confirmed; issue key: volcanic-feature-volcanic-landform-synonym-scope.

The original ENVO stanza types volcanic landform as RELATED. Apply the guarded record/source/text/old-value correction without changing the GOLD source label or identity.

### F3: Supported culture assay remains unapplied

minor / open / confirmed; issue key: volcanic-feature-scoped-oxygen-assay-graph-not-applied.

The inspected private candidate provides a bounded laboratory example for this owner. Actual event, session history, regeneration and applied scientific assessment remain outstanding.

## Recommended Actions And Acceptance Checks

### A1

Reconcile current findings and apply the three scoped changes through their maintained owners after the previously frozen batches.

- Recheck exact inputs, canonical finding heads and the two proposed table rows.
- Append an actual graph event and three native session-history entries; inspect a forced canary.
- Regenerate and inspect the complete corpus/site delta and pass required native gates.
- Save a linked applied scientific review preserving these issue keys and assay limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/volcanic_feature.yaml; Complete record | supports | EXACT/SEEDED terrestrial volcanic-feature record with one GOLD attestation, 64 ORGANISM assertions across three nodes, two parents, two synonyms and one seed event; no graph. |
| E2 | .temp/soil-causal-20261210/volcanic-feature-d44/context.json; PATHS row 474; GOLD paths row 268; biosamples row 504; triads rows 1220-1222; ontology terms rows 6682/7024/9369; superclass row 4726 | supports | The path mint is GOLD.7db97c2b91. The direct ontology parent is surface landform; the terrestrial-biome contribution comes from GOLD context. The separate bulk summary contains 22 biosamples and two studies. Forest biome, volcanic feature and volcanic soil are the modal broad/local/medium terms, with two distinct terms per slot. These roles are not interchangeable and their counts are not added to the 64 ORGANISM assertions. |
| E3 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained original release 2026-10-23; complete ENVO:00000094/00000096/00000446/01001884 stanzas | supports | The original volcanic-feature stanza types volcanic landform as RELATED and places the feature under surface landform. The caldera stanza records formation by a volcanic eruption. The current-release biome definition differs from the frozen inventory, but both distinguish a biome from a landform. No raw ontology refresh is proposed. |
| E4 | DOI:10.3389/fmicb.2019.02352; Mohammadi et al. (2019), Methods page 3; Results page 4; Table 1 footnote g, page 5 | supports | Solfatara soil was the origin of cultured strain 4AC. Methane-grown, oxygen-limited continuous-culture cells without pre-aeration showed higher hydrogen-supported oxygen consumption below 40 micromolar O2 than at 100 micromolar O2. Duplicate assay measurements differed by at most ten percent. This is the same experiment already represented under caldera, not independent replication. |
| E5 | .temp/soil-causal-20261210/caldera-mohammadi2019-source-reading.json; Pinned original PDF/XML/text and prior reading scope | supports | Original source hashes and prior reading receipts were verified. The original article Methods and relevant Results were freshly re-read; previous complete assay/Table 1 reading and page-5 reinspection are reused. The experiment measured oxygen consumption of whole cells with hydrogen, not a direct field hydrogen flux. |
| E6 | .temp/soil-causal-20261210/volcanic-feature-d44/terminal.json; Private native projection and four actual checks | supports | Current schema/strict checks, overlay validation and projected-record strict validation passed. Only this complete concept changes among 3,218; 3,217 remain identical. The complete projected record and logs were read. No maintained input or actual history was changed. |
| E7 | .temp/soil-causal-20261210/volcanic-feature-d44/volcanic_feature.yaml; Complete three-node, two-edge candidate | supports | One context edge identifies isolate provenance and one response edge represents the specific oxygen manipulation. BIOLOGICAL_PROCESS describes cultured-cell respiration; no gene or protein is assigned a causal role. |
| E8 | reviews/structured/20261014T053401Z-volcanic/review.yaml; Target, scope, identity assessment and finding F1 | supports | The exact-owner search included ignored and hidden files. Its historical review and mapping-history hits concern the separate marine mint GOLD.72de01aaaa and use ENVO:00000094 only as context. Their marine source-endpoint issue is not a predecessor finding on this terrestrial owner and is not resolved by this proposal. |
| X1 | .temp/soil-causal-20261210/next13-input-refresh-6d47.json; Current committed input comparison and retained prior reading hashes | supports | The complete intervening table diff changes uranium-soil definition/support, chimney category context, and speleothem/mud-volcano parent contributions. These are disjoint from all thirteen selected owners and their contributing source mints. The eight draft targets, overlays, inventories, ontology slices, schema and generator inputs retain the inspected bytes. No scientific proposal change is needed; the new captures may use the current committed tables with this explicit reassessment. Original literature-access times, experimental scope and proposal proof hashes are retained; no source was newly acquired or shared. |
| X2 | reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml; Accepted preceding batch and full-QC evidence | supports | The preceding 17-owner batch is accepted on c7b8acbd1c338f5733c0cacd8623af065018be46 and its saved scientific follow-up is committed. This is prerequisite context, not acceptance of this unapplied proposal. |

## Limits And Additional Notes

- Unapplied proposal. Actual curation and applied acceptance remain pending.
- Same-agent assessment; no independent scientific review or whole-goal completion.
- One assay is reused from the caldera record. Habitat-owner coverage is not independent experimental replication.
- Only the selected assay and bounded ontology/source context were assessed; individual GOLD source membership was not reconstructed.
- No new source acquisition or sharing occurred. Existing article imports have publication pending; no retry was made.
- The marine Volcanic record and its mapping-endpoint issue remain separate. The general flat-synonym extraction issue is not resolved.
- This is a current-source reassessment using the retained, hash-verified complete proposal readings. It is not a fresh independent literature review, new experiment or applied curation acceptance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T004943Z-volcanic-feature-soil-isolate-proposal-current
kind: record
repository: CultureBotAI/HabitatMech
title: 'Volcanic feature: hierarchy, synonym and soil-isolate assay proposal'
started_at: '2026-12-15T00:49:33Z'
finished_at: '2026-12-15T00:49:43Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent evidence assessment and private projection review;
    no independent approval.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
scientific_review: true
verdict: needs_curation
source:
  git_revision: 6d47fa30ca8e3b4e8e4b3333991cbc85555a4d43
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
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 652e005a2d81498cb6e6336e2c1b03a02b39612a85ed59953ac77c074175714d
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: 7edc0b23cba2eab14ade3eb6857eab392d0635fda8b1be529783038cdc8334bd
    role: context
  - path: curation/term_requests.tsv
    sha256: d398473e677796dfce8e3f5cd1aa286ee87da1390dd85e32accaeac39b440aec
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/terrestrial/volcanic_feature.yaml
    sha256: d22ba2320db2202ca5898efc7cf59cdf8eb677f756d2ed8a557902986f100040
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
  - path: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
    sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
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
- target_id: ENVO:00000094
  path: data/habitats/terrestrial/volcanic_feature.yaml
  label: volcanic feature
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_feature.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact typed ontology synonym correction
summary: Two scoped input corrections and one laboratory assay graph are supported
  in a validated private projection. The graph reuses the caldera experiment with
  explicit Solfatara soil-isolate scope. All three changes remain unapplied.
scope:
  description: Whole record, exact contributing GOLD/ontology rows, original ontology
    stanzas, selected primary assay and complete private projection.
  selection: ENVO:00000094 from the remaining terrestrial graphless inventory; outside
    both the frozen 68-owner batch and the prepared next17 application.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000094
  exclusions:
  - target: Universal volcanic-feature mechanism or field gas flux
    reason: The selected intervention used a cultured Solfatara soil isolate.
  - target: Original membership of the 64 organism assertions or 22 bulk biosamples
    reason: Frozen source counts and triad summaries are preserved; individual sample
      membership was not reconstructed.
checks:
- check_id: C1
  name: current-schema
  command: just validate data/habitats/terrestrial/volcanic_feature.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E6
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete output was read.'
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/volcanic_feature.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E6
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete output was read.'
- check_id: C3
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/volcanic-feature-d44/volcanic_feature.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E6
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete output was read.'
- check_id: C4
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/volcanic-feature-d44/projection-volcanic-feature.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E6
  summary: 'Retained prior check on the hash-verified proposal or unchanged inspected
    target: Actual command exited zero; complete output was read.'
- check_id: C5
  name: Applied curation acceptance
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000094
  summary: Actual inputs/events/history, forced canary, corpus/site regeneration,
    ontology correspondence and full applied QC remain pending. The preceding 17-owner
    batch has passed full QC at c7b8acbd1c338f5733c0cacd8623af065018be46; this proposal
    has not been applied.
- check_id: C99
  name: Current input and proposal correspondence
  command: uv run python .temp/soil-causal-20261210/refresh_next13_review_inputs_6d47.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - X1
  summary: Actual completed input comparison passed. The entire intervening table
    diff was read and its disjoint owner scope reassessed. All target and proposal
    bytes match the prior inspected observations.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/volcanic_feature.yaml
  locator: Complete record
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: EXACT/SEEDED terrestrial volcanic-feature record with one GOLD attestation,
    64 ORGANISM assertions across three nodes, two parents, two synonyms and one seed
    event; no graph.
  snapshot_sha256: d22ba2320db2202ca5898efc7cf59cdf8eb677f756d2ed8a557902986f100040
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/volcanic-feature-d44/context.json
  locator: PATHS row 474; GOLD paths row 268; biosamples row 504; triads rows 1220-1222;
    ontology terms rows 6682/7024/9369; superclass row 4726
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: The path mint is GOLD.7db97c2b91. The direct ontology parent is surface
    landform; the terrestrial-biome contribution comes from GOLD context. The separate
    bulk summary contains 22 biosamples and two studies. Forest biome, volcanic feature
    and volcanic soil are the modal broad/local/medium terms, with two distinct terms
    per slot. These roles are not interchangeable and their counts are not added to
    the 64 ORGANISM assertions.
  snapshot_sha256: 1d3967950d49405e5db4aec694af2763c872a676835bc53b1f8542be5fda9219
- evidence_id: E3
  kind: authority
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained original release 2026-10-23; complete ENVO:00000094/00000096/00000446/01001884
    stanzas
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: The original volcanic-feature stanza types volcanic landform as RELATED
    and places the feature under surface landform. The caldera stanza records formation
    by a volcanic eruption. The current-release biome definition differs from the
    frozen inventory, but both distinguish a biome from a landform. No raw ontology
    refresh is proposed.
  snapshot_sha256: 80915496ea91342f4d5a163653e9b51980047653d41ef685e1b4a2a5b10a16d1
- evidence_id: E4
  kind: primary_source
  reference: DOI:10.3389/fmicb.2019.02352
  locator: Mohammadi et al. (2019), Methods page 3; Results page 4; Table 1 footnote
    g, page 5
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: Solfatara soil was the origin of cultured strain 4AC. Methane-grown, oxygen-limited
    continuous-culture cells without pre-aeration showed higher hydrogen-supported
    oxygen consumption below 40 micromolar O2 than at 100 micromolar O2. Duplicate
    assay measurements differed by at most ten percent. This is the same experiment
    already represented under caldera, not independent replication.
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/caldera-mohammadi2019-source-reading.json
  locator: Pinned original PDF/XML/text and prior reading scope
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: Original source hashes and prior reading receipts were verified. The original
    article Methods and relevant Results were freshly re-read; previous complete assay/Table
    1 reading and page-5 reinspection are reused. The experiment measured oxygen consumption
    of whole cells with hydrogen, not a direct field hydrogen flux.
  snapshot_sha256: d7ebaead5919792db9101e5801abb0a19249c51bacd3142e040143e61a803005
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/volcanic-feature-d44/terminal.json
  locator: Private native projection and four actual checks
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: Current schema/strict checks, overlay validation and projected-record strict
    validation passed. Only this complete concept changes among 3,218; 3,217 remain
    identical. The complete projected record and logs were read. No maintained input
    or actual history was changed.
  snapshot_sha256: 06bfb18f04b5bc5140fb47585d23e387a07baf01852674c5cc29b270e145751e
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/volcanic-feature-d44/volcanic_feature.yaml
  locator: Complete three-node, two-edge candidate
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: One context edge identifies isolate provenance and one response edge represents
    the specific oxygen manipulation. BIOLOGICAL_PROCESS describes cultured-cell respiration;
    no gene or protein is assigned a causal role.
  snapshot_sha256: 7182e1a24cd26117f4eeadf2aecbb9eda2616eb2a06d77d1f77fb4222f5136c0
- evidence_id: E8
  kind: record_content
  reference: reviews/structured/20261014T053401Z-volcanic/review.yaml
  locator: Target, scope, identity assessment and finding F1
  accessed_at: '2026-12-14T06:07:13Z'
  support: supports
  summary: The exact-owner search included ignored and hidden files. Its historical
    review and mapping-history hits concern the separate marine mint GOLD.72de01aaaa
    and use ENVO:00000094 only as context. Their marine source-endpoint issue is not
    a predecessor finding on this terrestrial owner and is not resolved by this proposal.
- evidence_id: X1
  kind: validation
  reference: .temp/soil-causal-20261210/next13-input-refresh-6d47.json
  locator: Current committed input comparison and retained prior reading hashes
  summary: The complete intervening table diff changes uranium-soil definition/support,
    chimney category context, and speleothem/mud-volcano parent contributions. These
    are disjoint from all thirteen selected owners and their contributing source mints.
    The eight draft targets, overlays, inventories, ontology slices, schema and generator
    inputs retain the inspected bytes. No scientific proposal change is needed; the
    new captures may use the current committed tables with this explicit reassessment.
    Original literature-access times, experimental scope and proposal proof hashes
    are retained; no source was newly acquired or shared.
  accessed_at: '2026-12-15T00:49:33Z'
  support: supports
  snapshot_sha256: 5a32a7079fbf91f4e10dcdbb1b7a7461c7cb348603f93dc9d830e11490e25ba1
- evidence_id: X2
  kind: prior_review
  reference: reviews/structured/20261215T003933Z-seventeen-habitats-applied-followup/review.yaml
  locator: Accepted preceding batch and full-QC evidence
  summary: The preceding 17-owner batch is accepted on c7b8acbd1c338f5733c0cacd8623af065018be46
    and its saved scientific follow-up is committed. This is prerequisite context,
    not acceptance of this unapplied proposal.
  accessed_at: '2026-12-15T00:49:33Z'
  support: supports
  snapshot_sha256: 0eac95050bded2913a21e6e83aed89e93f135685f81b179acac7c134c2647081
findings:
- finding_id: F1
  issue_key: volcanic-feature-gold-biome-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: GOLD context incorrectly adds a biome parent
  description: The current parent list makes this volcanic landform a subtype of terrestrial
    biome. Exclude only the exact GOLD.7db97c2b91 contribution; preserve the independent
    surface-landform parent.
  target_ids:
  - ENVO:00000094
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_feature.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact typed ontology synonym correction
  normalization_reason: Scoped scientific hierarchy or annotation error, or supported
    optional enrichment; native validation alone does not determine scientific acceptance.
- finding_id: F2
  issue_key: volcanic-feature-volcanic-landform-synonym-scope
  category: grounding
  severity: minor
  status: open
  certainty: confirmed
  title: Ontology related synonym is emitted as exact
  description: The original ENVO stanza types volcanic landform as RELATED. Apply
    the guarded record/source/text/old-value correction without changing the GOLD
    source label or identity.
  target_ids:
  - ENVO:00000094
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E3
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_feature.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact typed ontology synonym correction
  normalization_reason: Scoped scientific hierarchy or annotation error, or supported
    optional enrichment; native validation alone does not determine scientific acceptance.
- finding_id: F3
  issue_key: volcanic-feature-scoped-oxygen-assay-graph-not-applied
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported culture assay remains unapplied
  description: The inspected private candidate provides a bounded laboratory example
    for this owner. Actual event, session history, regeneration and applied scientific
    assessment remain outstanding.
  target_ids:
  - ENVO:00000094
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
    path: curation/causal_graphs/volcanic_feature.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact typed ontology synonym correction
  normalization_reason: Scoped scientific hierarchy or annotation error, or supported
    optional enrichment; native validation alone does not determine scientific acceptance.
assessments:
- assessment_id: A1
  area: identity
  topic: Landform identity and strict parents
  outcome: concern
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The canonical landform identity is retained. Terrestrial-biome context
    is not a strict genus; its scoped exclusion leaves surface landform. Distinct
    MIxS roles do not justify re-grounding this owner to forest biome or volcanic
    soil.
- assessment_id: A2
  area: graph
  topic: Experimental scope and causal contrast
  outcome: supported
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E4
  - E5
  - E7
  summary: The laboratory oxygen contrast supports increased hydrogen-supported respiration
    in the specified whole-cell preparation. The provenance edge supplies habitat
    context only. No field flux, universal threshold, direct hydrogen-uptake rate,
    formal significance or specific protein causation is inferred. Reuse under caldera
    and volcanic feature is one experiment.
- assessment_id: A3
  area: grounding
  topic: Typed synonym correspondence
  outcome: concern
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E1
  - E3
  summary: Restore RELATED scope only for the imported ENVO volcanic landform annotation.
    The inherited bare GOLD label remains scoped by its full path; no global extractor
    repair is claimed.
- assessment_id: A4
  area: provenance
  topic: Source counts, lifecycle and exact projection
  outcome: supported
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - E1
  - E2
  - E6
  - E8
  summary: The candidate preserves identity, category, status, GOLD source path/count/unit,
    three-node provenance and seed history. The two extra projected history entries
    are derived from proposed rows, not actual curation events. All other complete
    concepts remain unchanged.
- assessment_id: A99
  area: provenance
  topic: Current source and retained evidence scope
  outcome: supported
  target_ids:
  - ENVO:00000094
  evidence_ids:
  - X1
  - X2
  summary: Current committed input bytes and original proposal proof hashes are verified.
    The inspected intervening table rows do not alter this owner or its proposed mechanism.
    Earlier source-reading limits remain in force; application remains pending.
actions:
- action_id: A1
  description: Reconcile current findings and apply the three scoped changes through
    their maintained owners after the previously frozen batches.
  finding_ids:
  - F1
  - F2
  - F3
  target_ids:
  - ENVO:00000094
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/volcanic_feature.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact source-context parent exclusion
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact typed ontology synonym correction
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Recheck exact inputs, canonical finding heads and the two proposed table rows.
  - Append an actual graph event and three native session-history entries; inspect
    a forced canary.
  - Regenerate and inspect the complete corpus/site delta and pass required native
    gates.
  - Save a linked applied scientific review preserving these issue keys and assay
    limitations.
limitations:
- Unapplied proposal. Actual curation and applied acceptance remain pending.
- Same-agent assessment; no independent scientific review or whole-goal completion.
- One assay is reused from the caldera record. Habitat-owner coverage is not independent
  experimental replication.
- Only the selected assay and bounded ontology/source context were assessed; individual
  GOLD source membership was not reconstructed.
- No new source acquisition or sharing occurred. Existing article imports have publication
  pending; no retry was made.
- The marine Volcanic record and its mapping-endpoint issue remain separate. The general
  flat-synonym extraction issue is not resolved.
- This is a current-source reassessment using the retained, hash-verified complete
  proposal readings. It is not a fresh independent literature review, new experiment
  or applied curation acceptance.
links:
- https://doi.org/10.3389/fmicb.2019.02352
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6813726/
```
