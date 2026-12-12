# Mud: a scoped sodium-sulfate tracer-response example

- Review: 20261212T000511Z-mud-material-sulfate-tracer-response
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T23:40:13Z
- Finished UTC: 2026-12-12T00:05:11Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The historical mud material identity and PREGO source handling are retained. A private graph represents the measured tracer carbon dioxide response to sodium-sulfate addition in AQG/DSZ mud-fluid microcosms. Every non-graph target field remains unchanged; application is pending.

## Scope And Provenance

Historical whole target at b72eb9bb96f015426d9653a915ed411143dc3621, all 25 displayed source associations, exact identity/parent rows, selected primary Methods/Results/Figure 6 and complete private projection.

Selection: One remaining graphless material owner from the frozen soil-source routes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b72eb9bb96f015426d9653a915ed411143dc3621.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000001 | data/habitats/other/mud.yaml | generated | mud |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Candidate closed-schema validation | passed | True | ENVO:01000001 | Actual terminal exit 0; candidate and log hashes verified. |
| Strict validation of maintained target | passed | True | ENVO:01000001 | Actual terminal exit 0; log hash e60c6dd3034817b549ade7b009ab326c1f1960c494c05fe1009fe2310bef6348 |
| Strict validation of private projection | passed | True | ENVO:01000001 | Actual terminal exit 0; log hash e60c6dd3034817b549ade7b009ab326c1f1960c494c05fe1009fe2310bef6348 |
| Complete private concept conservation | passed | True | ENVO:01000001 | Only mud causal_graphs changes; 3217 other complete concepts unchanged. Actual session 12416 exited0. |
| Applied repository gates | skipped | True | ENVO:01000001 | Mud remains a private proposal. Existing checks on the separate 82-record application cannot certify its application. |

## Scientific And Domain Assessments

### Material and source scope

identity: supported. Targets: ENVO:01000001.

Retain the canonical mud material and environmental-material parent. Collection in a mud volcano does not change habitat identity to a landform. Source counts and rankings remain occurrence metadata.

### Treatment-to-tracer response

graph: supported. Targets: ENVO:01000001.

Three nodes and two cited edges retain the sampled fluid-mud model and the increased mean day 24 tracer endpoint. The total sodium-sulfate treatment contrast is supported; co-occurrence networks do not prove causal microbial partnerships.

### Native isolation and historical baseline

provenance: supported. Targets: ENVO:01000001.

Schema, strict and private isolation checks pass. Historical source hashes are preserved; current uncommitted batch context is identified separately. No mapping-status promotion or actual graph event is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

### A1

Reconcile the committed application baseline and apply the reviewed mud overlay.

- Preserve the material identity, 126 TAXON count and all 25 source occurrence entries; retain SEEDED status unless a separate item-level decision is made.
- Append actual curation/history events; inspect a forced native canary and complete overlay, strict, evidence, reproduction, ontology, generated-product and full QC gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/mud.yaml; Entire target at b72eb9bb96f015426d9653a915ed411143dc3621; exact native source rows | supports | Mud is liquid or semi-liquid water with soil, silt or clay particles, under environmental material. The sole PREGO attestation retains 126 TAXON assertions, score 4 and its two named channels. All 25 displayed taxa are environmental-sample associations, not causal actors. |
| E2 | https://doi.org/10.1111/1462-2920.14128; Original PDF Methods page 12 (journal 2381), microcosm Results page 5, Figure 6 page 7 (journal 2376); Figure 6 visually inspected | supports | AQG and DSZ fluid-mud microcosms supplied with labelled methane show higher final mean labelled carbon dioxide after sodium-sulfate addition than their no-added-electron-acceptor controls. The Methods and figure support a bounded laboratory treatment contrast, without a sodium-matched control or identified molecular mediator. |
| E3 | src/habitatmech/seed.py; Complete private projection with the 82-record batch inputs present but uncommitted; hash-pinned isolation proof | supports | Only mud causal_graphs changes; 3217 other complete concepts remain unchanged. The entire target projection was read. The proof explicitly records its uncommitted context and is not a committed-source attestation. |
| E4 | scripts/record_review.py; Native pre-assessment inspection; 14 exact historical target/context inputs | supports | The target and contributing input bytes are captured at b72eb9bb96f015426d9653a915ed411143dc3621. This review assesses that historical target, whose generated bytes remain identical during the separate 82-record application. |

## Limits And Additional Notes

- This explicitly historical review assesses b72eb9bb96f015426d9653a915ed411143dc3621 and a private graph proposal. It does not claim that the four subsequently changed context tables retain their old full-file hashes.
- The private projection uses the 82-record batch uncommitted inputs; its proof preserves their hashes and establishes that mud changes only by the candidate graph. Reconcile that context before application.
- No maintained mud mutation, actual curation/history event, prepared-owner ledger credit or whole-goal completion is claimed.
- Selected original sections and figure were inspected, not a full article/supplementary-data or raw-data statistical reanalysis. Same-agent assessment is not independent peer review.
- The graph records higher plotted means without digitizing an effect size or deriving significance from error bars. Randomization and blinded measurement are not established by the inspected Methods.
- No sodium-matched or killed-microbe control is established. The treatment contrast is not proof of an isolated sulfate effect or a specific biological mediator.
- One narrow laboratory preparation cannot establish a universal field response, annual methane flux or direct transfer to another mud subtype.
- All 25 displayed taxa remain PREGO environmental-sample associations. The missing label for NCBITaxon:2778071 is preserved without taxonomic reinterpretation; all 126 original memberships were not reconstructed.
- The original PDF bears a Creative Commons Attribution notice with no verified version. Literature ingestion exited1; the validated private original remains usable, but neither durable library registration nor Drive publication is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T000511Z-mud-material-sulfate-tracer-response
kind: record
repository: CultureBotAI/HabitatMech
title: 'Mud: a scoped sodium-sulfate tracer-response example'
started_at: '2026-12-11T23:40:13Z'
finished_at: '2026-12-12T00:05:11Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent complete target/source-row and private-projection
    assessment against selected primary sections and original Figure 6; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The historical mud material identity and PREGO source handling are retained.
  A private graph represents the measured tracer carbon dioxide response to sodium-sulfate
  addition in AQG/DSZ mud-fluid microcosms. Every non-graph target field remains unchanged;
  application is pending.
source:
  git_revision: b72eb9bb96f015426d9653a915ed411143dc3621
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 27ceb623659c465cf5d03d2340d91ef04ce212bde559e8d885716fec652fa93b
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: b520f36558a8f6de1e589d29b682b701cf1cf3e9a4af36eef59685d5e1ba113e
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: fa95313c8cfb01f7d6e8f527b16105585723ee261820d0a956024633472df8b4
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 97ad861617bf3f1f0da3caf08b5ac0229990535c8119f08adf90eda23123b87d
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/other/mud.yaml
    sha256: d29b1626eb84265db3abf61ecde787ae91cdc3c8257996ba4ecddc1959596f61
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:01000001
  path: data/habitats/other/mud.yaml
  label: mud
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Native authoritative input or generator context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Potential causal overlay; no maintained file created
scope:
  description: Historical whole target at b72eb9bb96f015426d9653a915ed411143dc3621,
    all 25 displayed source associations, exact identity/parent rows, selected primary
    Methods/Results/Figure 6 and complete private projection.
  selection: One remaining graphless material owner from the frozen soil-source routes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000001
  exclusions:
  - target: Universal mud responses, specific microbial partners, genes, proteins
      and network causality
    reason: These claims are not established by the selected treatment contrast.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/mud.yaml
  locator: Entire target at b72eb9bb96f015426d9653a915ed411143dc3621; exact native
    source rows
  summary: Mud is liquid or semi-liquid water with soil, silt or clay particles, under
    environmental material. The sole PREGO attestation retains 126 TAXON assertions,
    score 4 and its two named channels. All 25 displayed taxa are environmental-sample
    associations, not causal actors.
  accessed_at: '2026-12-12T00:05:11Z'
  support: supports
  snapshot_sha256: 83bf250049ab577d4b63e085ad74b07b68292f473a6c615d1b0e29d4e4b26bac
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1111/1462-2920.14128
  locator: Original PDF Methods page 12 (journal 2381), microcosm Results page 5,
    Figure 6 page 7 (journal 2376); Figure 6 visually inspected
  summary: AQG and DSZ fluid-mud microcosms supplied with labelled methane show higher
    final mean labelled carbon dioxide after sodium-sulfate addition than their no-added-electron-acceptor
    controls. The Methods and figure support a bounded laboratory treatment contrast,
    without a sodium-matched control or identified molecular mediator.
  accessed_at: '2026-12-12T00:05:11Z'
  support: supports
  snapshot_sha256: 25ac7c712e660343bbcbb3843e08167634313941c95900595596f92221b623cc
- evidence_id: E3
  kind: validation
  reference: src/habitatmech/seed.py
  locator: Complete private projection with the 82-record batch inputs present but
    uncommitted; hash-pinned isolation proof
  summary: Only mud causal_graphs changes; 3217 other complete concepts remain unchanged.
    The entire target projection was read. The proof explicitly records its uncommitted
    context and is not a committed-source attestation.
  accessed_at: '2026-12-12T00:05:11Z'
  support: supports
  snapshot_sha256: 68b88d989ca59198e7d20b7a6c692c4f09091f918ace0ac518e4d3d8936305fd
- evidence_id: E4
  kind: validation
  reference: scripts/record_review.py
  locator: Native pre-assessment inspection; 14 exact historical target/context inputs
  summary: The target and contributing input bytes are captured at b72eb9bb96f015426d9653a915ed411143dc3621.
    This review assesses that historical target, whose generated bytes remain identical
    during the separate 82-record application.
  accessed_at: '2026-12-12T00:05:11Z'
  support: supports
  snapshot_sha256: 1f4bfed8be484ba1df0a48c790ec44f47eba25f363dee5bbec48dee1ca348955
checks:
- check_id: C1
  name: Candidate closed-schema validation
  command: just validate-causal .temp/soil-causal-20261210/mud-material-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: Actual terminal exit 0; candidate and log hashes verified.
- check_id: C2
  name: Strict validation of maintained target
  command: just validate-strict data/habitats/other/mud.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: Actual terminal exit 0; log hash e60c6dd3034817b549ade7b009ab326c1f1960c494c05fe1009fe2310bef6348
- check_id: C3
  name: Strict validation of private projection
  command: just validate-strict .temp/soil-causal-20261210/mud-material-proof/mud.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: Actual terminal exit 0; log hash e60c6dd3034817b549ade7b009ab326c1f1960c494c05fe1009fe2310bef6348
- check_id: C4
  name: Complete private concept conservation
  command: uv run python .temp/soil-causal-20261210/prove_mud_material_candidate.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000001
  summary: Only mud causal_graphs changes; 3217 other complete concepts unchanged.
    Actual session 12416 exited0.
- check_id: C5
  name: Applied repository gates
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:01000001
  summary: Mud remains a private proposal. Existing checks on the separate 82-record
    application cannot certify its application.
findings: []
assessments:
- assessment_id: A1
  area: identity
  topic: Material and source scope
  outcome: supported
  target_ids:
  - ENVO:01000001
  evidence_ids:
  - E1
  - E4
  summary: Retain the canonical mud material and environmental-material parent. Collection
    in a mud volcano does not change habitat identity to a landform. Source counts
    and rankings remain occurrence metadata.
- assessment_id: A2
  area: graph
  topic: Treatment-to-tracer response
  outcome: supported
  target_ids:
  - ENVO:01000001
  evidence_ids:
  - E2
  summary: Three nodes and two cited edges retain the sampled fluid-mud model and
    the increased mean day 24 tracer endpoint. The total sodium-sulfate treatment
    contrast is supported; co-occurrence networks do not prove causal microbial partnerships.
- assessment_id: A3
  area: provenance
  topic: Native isolation and historical baseline
  outcome: supported
  target_ids:
  - ENVO:01000001
  evidence_ids:
  - E3
  - E4
  summary: Schema, strict and private isolation checks pass. Historical source hashes
    are preserved; current uncommitted batch context is identified separately. No
    mapping-status promotion or actual graph event is claimed.
actions:
- action_id: A1
  description: Reconcile the committed application baseline and apply the reviewed
    mud overlay.
  finding_ids: []
  target_ids:
  - ENVO:01000001
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mud.yaml
    role: Proposed native graph overlay
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve the material identity, 126 TAXON count and all 25 source occurrence entries;
    retain SEEDED status unless a separate item-level decision is made.
  - Append actual curation/history events; inspect a forced native canary and complete
    overlay, strict, evidence, reproduction, ontology, generated-product and full
    QC gates.
limitations:
- This explicitly historical review assesses b72eb9bb96f015426d9653a915ed411143dc3621
  and a private graph proposal. It does not claim that the four subsequently changed
  context tables retain their old full-file hashes.
- The private projection uses the 82-record batch uncommitted inputs; its proof preserves
  their hashes and establishes that mud changes only by the candidate graph. Reconcile
  that context before application.
- No maintained mud mutation, actual curation/history event, prepared-owner ledger
  credit or whole-goal completion is claimed.
- Selected original sections and figure were inspected, not a full article/supplementary-data
  or raw-data statistical reanalysis. Same-agent assessment is not independent peer
  review.
- The graph records higher plotted means without digitizing an effect size or deriving
  significance from error bars. Randomization and blinded measurement are not established
  by the inspected Methods.
- No sodium-matched or killed-microbe control is established. The treatment contrast
  is not proof of an isolated sulfate effect or a specific biological mediator.
- One narrow laboratory preparation cannot establish a universal field response, annual
  methane flux or direct transfer to another mud subtype.
- All 25 displayed taxa remain PREGO environmental-sample associations. The missing
  label for NCBITaxon:2778071 is preserved without taxonomic reinterpretation; all
  126 original memberships were not reconstructed.
- The original PDF bears a Creative Commons Attribution notice with no verified version.
  Literature ingestion exited1; the validated private original remains usable, but
  neither durable library registration nor Drive publication is claimed.
links:
- https://doi.org/10.1111/1462-2920.14128
related_reviews: []
```
