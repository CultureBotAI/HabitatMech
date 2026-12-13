# Alkaline flat: bounded residue response and typed synonym scopes

- Review: 20261213T060718Z-alkaline-flat-residue-co2-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T05:58:05.053959Z
- Finished UTC: 2026-12-13T06:07:18.753188Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A scoped soil-incubation graph and the chott synonym correction are privately projected. Three further ENVO scope corrections are confirmed but blocked by overlapping PREGO contributions in the native annotation guard. Maintained application and full acceptance remain pending.

## Scope And Provenance

Whole alkaline-flat record, its native source rows and ontology scope, selected primary incubation experiment, and full private projection.

Selection: Graphless terrestrial soil-adjacent owner in the expanded routing inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd8cad43b0d172280366445443c49695899b9e1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000196 | data/habitats/terrestrial/alkaline_flat.yaml | generated | alkaline flat |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native focused validation overlay | passed | True | ENVO:00000196 | Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-overlay.log SHA256 12760e639931f92160840e32ca14f1ce206658549dd2b05e94870b88f8e4bacb. |
| Native focused validation current-strict | passed | True | ENVO:00000196 | Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-current-strict.log SHA256 0b2cb5ce57d2dc2503ae2bd151cd8e50a90b419a441ca7655e80621aea21d692. |
| Native focused validation projection-strict | passed | True | ENVO:00000196 | Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-projection-strict.log SHA256 94a5e1df64314c569d25e51434c4f11dd149519c33bafd66bc1b96477b869cfc. |
| Maintained full acceptance | unavailable | True | ENVO:00000196 | The prior committed QC does not include this proposal. Native application, regeneration, product review and full QC remain required. |

## Scientific And Domain Assessments

### Ontology identity and sampled example

identity: supported. Targets: ENVO:00000196.

Retain the ontology identifier, definition and dry-lake-bed parent. The drained alkaline Texcoco setting and fine texture support a local example by inference; saline soil in general is not equated with this landform.

### Measured intervention response

evidence: supported. Targets: ENVO:00000196.

The selected treatment and control differ within one sampled soil. The graph records cumulative CO2 after residue addition; it does not assign all carbon to the residue or establish a particular microbial mechanism.

### Edge scope and endpoint type

graph: supported. Targets: ENVO:00000196.

Four nodes separate habitat, sampled soil, experimental addition and the emitted chemical. Each edge has a primary citation and locator. Predictions from PICRUSt and FAPROTAX and between-location salinity associations are not causal mediators.

### Chott synonym scope

consistency: concern. Targets: ENVO:00000196.

EXACT overstates the original ENVO RELATED assertion. The guarded correction changes this alias alone and adds its native derived history.

### Three additional aliases and native source collision

consistency: concern. Targets: ENVO:00000196.

Kavir, playa and salina also have incorrect ENVO exact scopes. Each already has a separate PREGO related contribution; the current guard rejects the correction atomically. Their findings remain open without changing the guard or erasing source attribution.

### Imported assertions and optional fields

consistency: supported. Targets: ENVO:00000196.

Preserve the one TAXON assertion, score, evidence channel, native rank and isolate label. These imported associations are not organism-level evidence for the new graph. Empty optional parameter fields do not imply biological absence; exact experimental values stay in the scoped graph.

### Maintained scientific coverage

completeness: concern. Targets: ENVO:00000196.

The graph is an unapplied local example. Neither graph preparation nor the private validation establishes exhaustive mechanisms, original PREGO trace recovery or whole-goal completion.

## Findings

### F1: Supported local response graph is missing

minor / open / confirmed; issue key: envo-00000196-residue-co2-example-missing.

A scoped laboratory example is privately validated but absent from the maintained record.

### F2: Chott is incorrectly typed as exact

major / open / confirmed; issue key: envo-00000196-chott-synonym-scope.

Apply the guarded RELATED correction with its native history.

### F3: Three ENVO synonym scopes remain incorrect

major / open / confirmed; issue key: envo-00000196-overlapping-source-synonym-scopes.

Kavir, playa and salina require a source-preserving resolution. Current native guards reject their overlapping PREGO contributions; do not bypass the guard.

## Recommended Actions And Acceptance Checks

### R1

Persist this assessed proposal, then apply its graph and one supported annotation row after preceding acceptance.

- Recheck current owner, source originals, relevant input hashes, overlay absence and exact row preconditions.
- Append only the reviewed chott row to the actual current table; preserve the three unresolved source collisions.
- Append one actual graph event and two native session histories for graph and annotation.
- Read forced canary and full generated diff; pass schema, evidence, ontology, reproduction, rendering and full QC checks.
- Save an applied scientific follow-up with actual results and retained limits.

### R2

Resolve the three source-overlap synonym corrections through a separately reviewed native representation change.

- Retain the original ENVO and PREGO contributions and document how equivalent related-scope entries preserve source provenance.
- Do not weaken the current stale-input guard merely to accept these rows.
- Demonstrate unchanged rejection for stale or mismatched annotations and no unintended corpus changes.
- Regenerate and review the exact owner before claiming the three findings resolved.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/alkaline_flat.yaml; Whole native record | supports | Exact ontology identity with one PREGO TAXON assertion and one imported isolate association; no causal graph. |
| E2 | .temp/soil-causal-20261210/alkaline-flat-current-native-context.json; All seven captured native rows and exact-owner search | supports | Read PATHS, ontology term and three subclass rows, PREGO inventory and ranked taxon row. Hidden and ignored private review inputs were included in the absence search. |
| E3 | https://doi.org/10.3390/microorganisms9061297; Introduction, Methods 2.2-2.3, Table 1, Results 3.1 and supplementary captions | supports | Original publisher PDF identity, license and table inspected; full HTML body read. Supports the sampled setting and within-soil experimental comparison. |
| E4 | https://www.mdpi.com/article/10.3390/microorganisms9061297/s1; Original ZIP: Figures S1 and S2 | supports | Original figures viewed; field-composite replication and selected high-EC circle contrast checked. Other supplement members were not scientifically assessed. |
| E5 | .temp/soil-causal-20261210/perez2021-validated-originals-and-assessment.json; Scope, original-file hashes and inference limits | supports | Retains the measured-response scope, caption discrepancy, unresolved carbon partitioning and distinction from predicted functions. |
| E6 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained release 2026-10-23, alkaline flat and dry lake bed stanzas | supports | All four aliases are RELATED in the original ontology; the broader dry-lake-bed relation is consistent with the habitat identity. |
| E7 | .temp/soil-causal-20261210/alkaline-flat-perez2021-projection-proof.json; Whole-corpus private projection and exact input guard | supports | One complete concept changes; 3217 unrelated concepts remain equal. Three colliding alias probes are rejected without mutation. |
| E8 | .temp/soil-causal-20261210/perez2021-pdf-ingest-terminal.json; Actual literature ingestion and local-object verification | supports | Selected CC BY original durably imported. Actual exit 2; Drive publication pending and not retried. |
| E9 | .temp/soil-causal-20261210/perez2021-supplement-ingest-terminal.json; Actual literature ingestion and local-object verification | supports | Selected CC BY original durably imported. Actual exit 2; Drive publication pending and not retried. |

## Limits And Additional Notes

- Same-agent assessment; no independent review or exhaustive survey of alkaline-flat mechanisms.
- Whole record, all seven captured rows, original ontology stanzas, candidate, projection and generated diff were read.
- Primary HTML body read through Conclusions, with selected original PDF sections and Figures S1/S2 checked. Other supplement contents and raw sequence/experimental data were not reanalysed.
- Habitat membership is a reasoned local example from the reported setting. The historical PREGO isolate association was not independently traced to its original evidence.
- The study lacks isotope partitioning and sterile-soil controls for this response; no exclusive biological source, residue-carbon fraction or particular organism is inferred.
- The figure caption repeats the high EC value for the grey triangle and circle. Only the high-EC circle comparison is used; no triangle-specific or exact numeric effect is claimed.
- Kavir, playa and salina remain unresolved because the annotation guard preserves their overlapping source contributions.
- Catalog lookup returned no entry, retrieval returned generic failures and status was healthy. This is not proof that no shared copy exists.
- Selected originals were imported; actual access state is recorded in the two ingestion receipts. No pending publication was retried.
- Canonical persistence, actual graph event/history, maintained regeneration and full acceptance remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T060718Z-alkaline-flat-residue-co2-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Alkaline flat: bounded residue response and typed synonym scopes'
started_at: '2026-12-13T05:58:05.053959Z'
finished_at: '2026-12-13T06:07:18.753188Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate whole-record assessment, primary reading,
    original table and supplementary figure inspection, and native projection review.
    No independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: cd8cad43b0d172280366445443c49695899b9e1e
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
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 6e55edc3cfcbd321d985c4bc00ed3bb6e711a7486da94f4466e4b156f69401d7
    role: context
  - path: curation/input_retirements.tsv
    sha256: ad990496226e0636a9899c48944d9fbeaec41a3550d18f17ff5b259286839628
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
  - path: data/habitats/terrestrial/alkaline_flat.yaml
    sha256: c68b2d976fbf25f5d9cfd917bf19cbe68d7fe73a151ade0d70d49d3ccd1c96b0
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000196
  path: data/habitats/terrestrial/alkaline_flat.yaml
  label: alkaline flat
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_flat.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
summary: A scoped soil-incubation graph and the chott synonym correction are privately
  projected. Three further ENVO scope corrections are confirmed but blocked by overlapping
  PREGO contributions in the native annotation guard. Maintained application and full
  acceptance remain pending.
scope:
  description: Whole alkaline-flat record, its native source rows and ontology scope,
    selected primary incubation experiment, and full private projection.
  selection: Graphless terrestrial soil-adjacent owner in the expanded routing inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000196
  exclusions:
  - target: Sabkha, generic dry lake bed, saline soil and other owners
    reason: Distinct records; no cross-owner graph or scientific coverage is claimed.
checks:
- check_id: C1
  name: Native focused validation overlay
  command: just validate-causal .temp/soil-causal-20261210/alkaline-flat-perez2021-private/alkaline_flat.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000196
  summary: Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-overlay.log
    SHA256 12760e639931f92160840e32ca14f1ce206658549dd2b05e94870b88f8e4bacb.
- check_id: C2
  name: Native focused validation current-strict
  command: just validate-strict data/habitats/terrestrial/alkaline_flat.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000196
  summary: Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-current-strict.log
    SHA256 0b2cb5ce57d2dc2503ae2bd151cd8e50a90b419a441ca7655e80621aea21d692.
- check_id: C3
  name: Native focused validation projection-strict
  command: just validate-strict .temp/soil-causal-20261210/alkaline-flat-perez2021-private/projection-alkaline_flat.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000196
  summary: Actual exit zero. Log .temp/soil-causal-20261210/alkaline-flat-perez2021-projection-strict.log
    SHA256 94a5e1df64314c569d25e51434c4f11dd149519c33bafd66bc1b96477b869cfc.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000196
  summary: The prior committed QC does not include this proposal. Native application,
    regeneration, product review and full QC remain required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/alkaline_flat.yaml
  locator: Whole native record
  summary: Exact ontology identity with one PREGO TAXON assertion and one imported
    isolate association; no causal graph.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: c68b2d976fbf25f5d9cfd917bf19cbe68d7fe73a151ade0d70d49d3ccd1c96b0
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/alkaline-flat-current-native-context.json
  locator: All seven captured native rows and exact-owner search
  summary: Read PATHS, ontology term and three subclass rows, PREGO inventory and
    ranked taxon row. Hidden and ignored private review inputs were included in the
    absence search.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 0e66d42bab067876cd8c5f500f050f92a30f97ac8022156d4acdee546566c532
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3390/microorganisms9061297
  locator: Introduction, Methods 2.2-2.3, Table 1, Results 3.1 and supplementary captions
  summary: Original publisher PDF identity, license and table inspected; full HTML
    body read. Supports the sampled setting and within-soil experimental comparison.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 93bcdccbb3ead550791be26a9c3f5844637fb2173b08a29afbea180c1aff93e2
- evidence_id: E4
  kind: primary_source
  reference: https://www.mdpi.com/article/10.3390/microorganisms9061297/s1
  locator: 'Original ZIP: Figures S1 and S2'
  summary: Original figures viewed; field-composite replication and selected high-EC
    circle contrast checked. Other supplement members were not scientifically assessed.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 068b166416eb62a496bb40875ddeb0101f8232aef5461804185cbd6ef8deb6bf
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/perez2021-validated-originals-and-assessment.json
  locator: Scope, original-file hashes and inference limits
  summary: Retains the measured-response scope, caption discrepancy, unresolved carbon
    partitioning and distinction from predicted functions.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 9186f35ffc865f14930aa4f8b6f9acc7a0ef002e27c823c8a28795bb7d519af9
- evidence_id: E6
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained release 2026-10-23, alkaline flat and dry lake bed stanzas
  summary: All four aliases are RELATED in the original ontology; the broader dry-lake-bed
    relation is consistent with the habitat identity.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/alkaline-flat-perez2021-projection-proof.json
  locator: Whole-corpus private projection and exact input guard
  summary: One complete concept changes; 3217 unrelated concepts remain equal. Three
    colliding alias probes are rejected without mutation.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 31582f26aa0105c9656f05993b6d34cad9c8c07fd3bbe0a73fa8e3e7b3990efd
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/perez2021-pdf-ingest-terminal.json
  locator: Actual literature ingestion and local-object verification
  summary: Selected CC BY original durably imported. Actual exit 2; Drive publication
    pending and not retried.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: 6d73006af8b6a76f8d75f92a42c13d12c8f4c6efd28c42c72f3630521bf4413f
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/perez2021-supplement-ingest-terminal.json
  locator: Actual literature ingestion and local-object verification
  summary: Selected CC BY original durably imported. Actual exit 2; Drive publication
    pending and not retried.
  accessed_at: '2026-12-13T06:07:18.753188Z'
  support: supports
  snapshot_sha256: ff2977e42ac0458c9f0e50e387c7faffa4acc930ca54e6eeaaaef2d084932262
assessments:
- assessment_id: A1
  area: identity
  topic: Ontology identity and sampled example
  outcome: supported
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: Retain the ontology identifier, definition and dry-lake-bed parent. The
    drained alkaline Texcoco setting and fine texture support a local example by inference;
    saline soil in general is not equated with this landform.
- assessment_id: A2
  area: evidence
  topic: Measured intervention response
  outcome: supported
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The selected treatment and control differ within one sampled soil. The
    graph records cumulative CO2 after residue addition; it does not assign all carbon
    to the residue or establish a particular microbial mechanism.
- assessment_id: A3
  area: graph
  topic: Edge scope and endpoint type
  outcome: supported
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E3
  - E4
  - E5
  - E7
  summary: Four nodes separate habitat, sampled soil, experimental addition and the
    emitted chemical. Each edge has a primary citation and locator. Predictions from
    PICRUSt and FAPROTAX and between-location salinity associations are not causal
    mediators.
- assessment_id: A4
  area: consistency
  topic: Chott synonym scope
  outcome: concern
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E6
  - E7
  summary: EXACT overstates the original ENVO RELATED assertion. The guarded correction
    changes this alias alone and adds its native derived history.
- assessment_id: A5
  area: consistency
  topic: Three additional aliases and native source collision
  outcome: concern
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  summary: Kavir, playa and salina also have incorrect ENVO exact scopes. Each already
    has a separate PREGO related contribution; the current guard rejects the correction
    atomically. Their findings remain open without changing the guard or erasing source
    attribution.
- assessment_id: A6
  area: consistency
  topic: Imported assertions and optional fields
  outcome: supported
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E2
  - E7
  summary: Preserve the one TAXON assertion, score, evidence channel, native rank
    and isolate label. These imported associations are not organism-level evidence
    for the new graph. Empty optional parameter fields do not imply biological absence;
    exact experimental values stay in the scoped graph.
- assessment_id: A7
  area: completeness
  topic: Maintained scientific coverage
  outcome: concern
  target_ids:
  - ENVO:00000196
  evidence_ids:
  - E1
  - E3
  - E7
  summary: The graph is an unapplied local example. Neither graph preparation nor
    the private validation establishes exhaustive mechanisms, original PREGO trace
    recovery or whole-goal completion.
findings:
- finding_id: F1
  issue_key: envo-00000196-residue-co2-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported local response graph is missing
  description: A scoped laboratory example is privately validated but absent from
    the maintained record.
  target_ids:
  - ENVO:00000196
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_flat.yaml
    role: Conditional future owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
- finding_id: F2
  issue_key: envo-00000196-chott-synonym-scope
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Chott is incorrectly typed as exact
  description: Apply the guarded RELATED correction with its native history.
  target_ids:
  - ENVO:00000196
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
- finding_id: F3
  issue_key: envo-00000196-overlapping-source-synonym-scopes
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Three ENVO synonym scopes remain incorrect
  description: Kavir, playa and salina require a source-preserving resolution. Current
    native guards reject their overlapping PREGO contributions; do not bypass the
    guard.
  target_ids:
  - ENVO:00000196
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Native severity rubric; private projection does not resolve
    a maintained finding.
actions:
- action_id: R1
  description: Persist this assessed proposal, then apply its graph and one supported
    annotation row after preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000196
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alkaline_flat.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  generator: Native overlay and annotation loaders, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck current owner, source originals, relevant input hashes, overlay absence
    and exact row preconditions.
  - Append only the reviewed chott row to the actual current table; preserve the three
    unresolved source collisions.
  - Append one actual graph event and two native session histories for graph and annotation.
  - Read forced canary and full generated diff; pass schema, evidence, ontology, reproduction,
    rendering and full QC checks.
  - Save an applied scientific follow-up with actual results and retained limits.
- action_id: R2
  description: Resolve the three source-overlap synonym corrections through a separately
    reviewed native representation change.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000196
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Guarded per-record synonym corrections
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  generator: Native source-aware synonym representation and annotation guard
  acceptance_checks:
  - Retain the original ENVO and PREGO contributions and document how equivalent related-scope
    entries preserve source provenance.
  - Do not weaken the current stale-input guard merely to accept these rows.
  - Demonstrate unchanged rejection for stale or mismatched annotations and no unintended
    corpus changes.
  - Regenerate and review the exact owner before claiming the three findings resolved.
limitations:
- Same-agent assessment; no independent review or exhaustive survey of alkaline-flat
  mechanisms.
- Whole record, all seven captured rows, original ontology stanzas, candidate, projection
  and generated diff were read.
- Primary HTML body read through Conclusions, with selected original PDF sections
  and Figures S1/S2 checked. Other supplement contents and raw sequence/experimental
  data were not reanalysed.
- Habitat membership is a reasoned local example from the reported setting. The historical
  PREGO isolate association was not independently traced to its original evidence.
- The study lacks isotope partitioning and sterile-soil controls for this response;
  no exclusive biological source, residue-carbon fraction or particular organism is
  inferred.
- The figure caption repeats the high EC value for the grey triangle and circle. Only
  the high-EC circle comparison is used; no triangle-specific or exact numeric effect
  is claimed.
- Kavir, playa and salina remain unresolved because the annotation guard preserves
  their overlapping source contributions.
- Catalog lookup returned no entry, retrieval returned generic failures and status
  was healthy. This is not proof that no shared copy exists.
- Selected originals were imported; actual access state is recorded in the two ingestion
  receipts. No pending publication was retried.
- Canonical persistence, actual graph event/history, maintained regeneration and full
  acceptance remain pending.
links:
- https://doi.org/10.3390/microorganisms9061297
- https://www.mdpi.com/article/10.3390/microorganisms9061297/s1
```
