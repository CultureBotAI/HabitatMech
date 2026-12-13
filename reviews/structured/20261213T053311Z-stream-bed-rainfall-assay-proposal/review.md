# Stream bed: scoped rainfall assay and synonym precision

- Review: 20261213T053311Z-stream-bed-rainfall-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T05:20:36.780267Z
- Finished UTC: 2026-12-13T05:33:11.336956Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A bounded experimental example and one source-backed synonym correction are privately projected. The complete native record and source associations are assessed separately from the assay claim. Maintained application and full acceptance remain pending.

## Scope And Provenance

Whole stream bed record, native source rows, selected experimental comparison, ontology synonym scope and complete projection.

Selection: Graphless channel-bottom owner with a primary study of sampled sediment and an independently identified synonym-scope mismatch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cd8cad43b0d172280366445443c49695899b9e1e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000383 | data/habitats/terrestrial/stream_bed.yaml | generated | stream bed |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native overlay or strict record check 1 | passed | True | ENVO:00000383 | Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-stream_bed-overlay.log SHA256 1831c6558bc6ac4a17a87345c2b8de69ecb302f87d7273f96cdefc0d20ef9926. This focused batch check is not maintained acceptance. |
| Native overlay or strict record check 2 | passed | True | ENVO:00000383 | Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-current-strict.log SHA256 881620627af759910114f9aff77e5cbbba11fab7602aae1f2b74dc845ba8540a. This focused batch check is not maintained acceptance. |
| Native overlay or strict record check 3 | passed | True | ENVO:00000383 | Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-projection-strict.log SHA256 940e49cde22564d220aaafb481e0b222d4467f383d27f04fcc5b99bf6ab34bdf. This focused batch check is not maintained acceptance. |
| Maintained full acceptance | unavailable | True | ENVO:00000383 | This private proposal is absent from prior committed QC. Actual application requires its own complete acceptance. |

## Scientific And Domain Assessments

### Habitat and sampled compartment

identity: supported. Targets: ENVO:00000383.

The selected channel-bottom identity is retained. The source identifies a riverbed example; river bed is explicitly a native subclass of stream bed. The graph links the habitat to sampled material used in repacked microcosms rather than treating laboratory layers as undisturbed field horizons.

### Experimental treatment and operational rate

graph: supported. Targets: ENVO:00000383.

Four nodes distinguish habitat, sampled material, the full rainfall treatment and an ENVIRONMENTAL_PARAMETER for the assay-estimated rate. The field-context edge and experimental response edges retain their different evidence roles. No species, gene, community-composition mediator or N2O production pathway is inserted.

### Assay interpretation and source discrepancies

evidence: concern. Targets: ENVO:00000383.

The graph follows the original figure, Results and detailed Discussion. Opening Discussion wording reverses sediment layers. Figure asterisks compare with initial conditions, so no rainfall-pairwise P-value is inferred. The inhibitor-based endpoint assumes the paired assay isolates ammonia oxidation; neither a field rate nor an isolated pure-water effect is asserted.

### Typed synonym restoration

consistency: concern. Targets: ENVO:00000383.

The current ENVO synonym 'stream channel' is incorrectly exact. The private projection restores RELATED_SYNONYM through the native correction table while retaining all source lexical variants and raw inputs.

### Counts, taxa and source status

consistency: supported. Targets: ENVO:00000383.

The 3-TAXON unit, separately recorded direct assertions, scores, ranks, candidate-pool size and SEEDED status are preserved. Counts are not summed and imported associations do not establish experimental actors. Taxon-label completeness and current taxonomy were not comprehensively verified.

### Unapplied enrichment

completeness: concern. Targets: ENVO:00000383.

The native record lacks the supported local example. Projection checks do not establish whole-goal scientific completeness or accept maintained curation.

### Dry-bed synonym collision

consistency: concern. Targets: ENVO:00000383.

The ENVO dry-stream-bed synonym should be narrow. Its additional PREGO annotation makes the current native correction guard reject a source-specific edit. The projection preserves that unresolved collision.

### Submerged-parent temporal scope

grounding: concern. Targets: ENVO:00000383.

The source includes dry stream bed as a narrower concept while the parent definition requires being below water. This creates a provisional temporal-scope concern. The sampled material was initially submerged; the local graph does not settle general class subsumption.

## Findings

### F1: Supported rainfall-assay example is missing

minor / open / confirmed; issue key: envo-00000383-rainfall-assay-example-missing.

The validated private graph remains unapplied.

### F2: Imported exact synonym overstates equivalence

major / open / confirmed; issue key: envo-00000383-stream-channel-synonym-scope.

'stream channel' has RELATED_SYNONYM in the inspected original ENVO release.

### F3: Dry-stream-bed synonym remains incorrectly exact

major / open / confirmed; issue key: envo-00000383-dry-stream-bed-source-collision.

A native probe rejects the correction because multiple source annotations share the spelling; no guard was bypassed.

### F4: Submerged-parent applicability to dry beds needs adjudication

major / open / provisional; issue key: envo-00000383-submerged-parent-temporal-scope.

A strict broader-parent reading may conflict with the documented dry-bed subtype. No unsupported parent replacement is proposed.

## Recommended Actions And Acceptance Checks

### R1

Apply the bounded graph and exact annotation correction after canonical review persistence and preceding acceptance.

- Recheck actual target, overlay absence, exact annotation precondition and source hashes.
- Append one actual graph event and two native session histories for graph and annotation changes.
- Inspect forced canary and full generated diff; pass strict/schema/evidence/ontology/reproduction/rendering checks and full QC.
- Preserve assay scope and imported association roles; save an applied scientific follow-up.

### R2

Resolve the source-qualified dry-bed synonym correction through a separately reviewed native input or tooling change.

- Preserve both ENVO and PREGO source annotations.
- Prove the corrected source-specific scope and unchanged unrelated annotations with the native generator.

### R3

Adjudicate the temporal meaning of the submerged-parent relation against authoritative ontology semantics.

- Establish whether the parent is strictly broader for intermittently dry channel beds.
- If correction is supported, use authoritative inputs, native generation and ontology correspondence checks; retain this finding until evidence resolves it.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/stream_bed.yaml; Whole current native record | supports | EXACT/SEEDED, source-attributed channel-bottom definition, ontology parent, 3 TAXON assertions and 3 ranked associations; no causal graph. |
| E2 | .temp/soil-causal-20261210/stream-bed-current-native-context.json; Every captured native source row and exact-owner search | supports | Identity and provenance reproduce the selected inputs. Ignored and hidden review-named YAML and maintained overlays were searched for the exact owner. No prior target review or overlay was found in that scope. |
| E3 | https://doi.org/10.3389/fmicb.2018.02794; Sediment Collection and Microcosm Set Up; Sediment Sampling and Analysis; AO Rates; Table 1; original Figure 3B; detailed Discussion | supports | The manipulated rainfall comparison and assay endpoint were read and the original figure visually checked. The representation is confined to the selected deep-layer, six-week contrast. |
| E4 | .temp/soil-causal-20261210/arce2018-bed-source-screening.json; Recorded source interpretation and limitations | supports | Retains preparation, replication, assay method, layer-wording discrepancy and inference limits. The later source-verification receipt records durable local import with publication pending. |
| E5 | https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo; Retained ENVO release 2026-10-23; complete stanzas for ENVO:00000383, ENVO:00000384 and ENVO:00000501 | supports | The original typed synonym scopes and hierarchy were inspected. This retained source has a verified shared-library object; no raw inventory refresh is proposed. |
| E6 | .temp/soil-causal-20261210/bed-arce2018-projection-proof.json; Private overlay and annotation composition, exact whole-document comparison and strict validation | supports | Two owners change only in graphs, synonyms and generated annotation history; 3216 complete unrelated concepts remain equal. No maintained graph event or native session history has been written. |
| E7 | data/habitats/terrestrial/submerged_bed.yaml; Whole parent record and corresponding original ENVO stanza | supports | The parent definition requires a ground surface below water; temporal applicability to dry channel beds needs separate adjudication. |

## Limits And Additional Notes

- Same-agent scientific review of a bounded local experiment; no independent review or exhaustive mechanism survey.
- Whole current record, all captured native rows, complete candidate/projection and generated delta were read. Original Figure 3 and the article license were visually inspected.
- Primary body through Conclusions was read; supplements, raw experimental data, sequencing records and the full bibliography were not independently reanalysed.
- Microcosm replicates are not independent rivers. Depth refers to a repacked layer, and the rainfall solution is a complete experimental treatment.
- The source does not establish taxon-specific mediation, isolated N2O pathways, or uniform responses across durations and layers.
- The original CC BY PDF is durably imported and hash-verified locally. Actual ingestion exited 2; publication is pending and was not retried.
- Current taxonomy, original PREGO samples and all upstream hierarchy semantics are outside this completed evidence check. Unresolved findings remain explicit.
- Canonical persistence, actual graph events, native session histories, maintained generation, commit and full QC remain pending.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T053311Z-stream-bed-rainfall-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Stream bed: scoped rainfall assay and synonym precision'
started_at: '2026-12-13T05:20:36.780267Z'
finished_at: '2026-12-13T05:33:11.336956Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent separate whole-record assessment, primary Methods/Results
    reading, original Figure 3 inspection and complete native-projection review; no
    independent peer review.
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
  - path: data/habitats/terrestrial/stream_bed.yaml
    sha256: a167468c969dbde6a2ee706bc2d2cb3323b4b4af08f9a31f1e908ac59636eb61
    role: target
  - path: data/habitats/terrestrial/submerged_bed.yaml
    sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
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
- target_id: ENVO:00000383
  path: data/habitats/terrestrial/stream_bed.yaml
  label: stream bed
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_bed.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
summary: A bounded experimental example and one source-backed synonym correction are
  privately projected. The complete native record and source associations are assessed
  separately from the assay claim. Maintained application and full acceptance remain
  pending.
scope:
  description: Whole stream bed record, native source rows, selected experimental
    comparison, ontology synonym scope and complete projection.
  selection: Graphless channel-bottom owner with a primary study of sampled sediment
    and an independently identified synonym-scope mismatch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000383
  exclusions:
  - target: All river systems, comprehensive taxonomy and molecular mechanisms
    reason: One local assay does not demonstrate universal ecosystem responses or
      assign activity to a specific taxon or gene.
checks:
- check_id: C1
  name: Native overlay or strict record check 1
  command: just validate-causal .temp/soil-causal-20261210/bed-arce2018-candidates/stream_bed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000383
  summary: Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-stream_bed-overlay.log
    SHA256 1831c6558bc6ac4a17a87345c2b8de69ecb302f87d7273f96cdefc0d20ef9926. This
    focused batch check is not maintained acceptance.
- check_id: C2
  name: Native overlay or strict record check 2
  command: just validate-strict data/habitats/terrestrial/river_bed.yaml data/habitats/terrestrial/stream_bed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000383
  summary: Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-current-strict.log
    SHA256 881620627af759910114f9aff77e5cbbba11fab7602aae1f2b74dc845ba8540a. This
    focused batch check is not maintained acceptance.
- check_id: C3
  name: Native overlay or strict record check 3
  command: just validate-strict .temp/soil-causal-20261210/bed-arce2018-projections/river_bed.yaml
    .temp/soil-causal-20261210/bed-arce2018-projections/stream_bed.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000383
  summary: Actual exit zero. Log .temp/soil-causal-20261210/bed-arce2018-projection-strict.log
    SHA256 940e49cde22564d220aaafb481e0b222d4467f383d27f04fcc5b99bf6ab34bdf. This
    focused batch check is not maintained acceptance.
- check_id: C4
  name: Maintained full acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000383
  summary: This private proposal is absent from prior committed QC. Actual application
    requires its own complete acceptance.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/stream_bed.yaml
  locator: Whole current native record
  summary: EXACT/SEEDED, source-attributed channel-bottom definition, ontology parent,
    3 TAXON assertions and 3 ranked associations; no causal graph.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: a167468c969dbde6a2ee706bc2d2cb3323b4b4af08f9a31f1e908ac59636eb61
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/stream-bed-current-native-context.json
  locator: Every captured native source row and exact-owner search
  summary: Identity and provenance reproduce the selected inputs. Ignored and hidden
    review-named YAML and maintained overlays were searched for the exact owner. No
    prior target review or overlay was found in that scope.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: d81bd1f2732f6feffcbbb5a9fe0759f874c53133bfdcb62affdd0e433d80aafc
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2018.02794
  locator: Sediment Collection and Microcosm Set Up; Sediment Sampling and Analysis;
    AO Rates; Table 1; original Figure 3B; detailed Discussion
  summary: The manipulated rainfall comparison and assay endpoint were read and the
    original figure visually checked. The representation is confined to the selected
    deep-layer, six-week contrast.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: 8e5f8fa90e8d2a699a3bb2de0bf173af5ab6a6212c29cad869dd8c52fcf79c77
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/arce2018-bed-source-screening.json
  locator: Recorded source interpretation and limitations
  summary: Retains preparation, replication, assay method, layer-wording discrepancy
    and inference limits. The later source-verification receipt records durable local
    import with publication pending.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: be3082b91721c8324fe7767849d269349d20ce158964ae8d705b5cec9dcbc9fe
- evidence_id: E5
  kind: primary_source
  reference: https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
  locator: Retained ENVO release 2026-10-23; complete stanzas for ENVO:00000383, ENVO:00000384
    and ENVO:00000501
  summary: The original typed synonym scopes and hierarchy were inspected. This retained
    source has a verified shared-library object; no raw inventory refresh is proposed.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: 3b10403c67f51eac849623bc96de757744a3bf29815b3341d0cd1a0f547f4932
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/bed-arce2018-projection-proof.json
  locator: Private overlay and annotation composition, exact whole-document comparison
    and strict validation
  summary: Two owners change only in graphs, synonyms and generated annotation history;
    3216 complete unrelated concepts remain equal. No maintained graph event or native
    session history has been written.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: c025adfa2ee67bf8b0e257d643dc8860f1849cc02abcdfb5a88c0452967f477a
- evidence_id: E7
  kind: record_content
  reference: data/habitats/terrestrial/submerged_bed.yaml
  locator: Whole parent record and corresponding original ENVO stanza
  summary: The parent definition requires a ground surface below water; temporal applicability
    to dry channel beds needs separate adjudication.
  accessed_at: '2026-12-13T05:33:11.336956Z'
  support: supports
  snapshot_sha256: 78803fd8b872012911d215c5c6d8f27db45da95e039cc67477b671d6d67dd93d
assessments:
- assessment_id: A1
  area: identity
  topic: Habitat and sampled compartment
  outcome: supported
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E2
  - E3
  - E5
  summary: The selected channel-bottom identity is retained. The source identifies
    a riverbed example; river bed is explicitly a native subclass of stream bed. The
    graph links the habitat to sampled material used in repacked microcosms rather
    than treating laboratory layers as undisturbed field horizons.
- assessment_id: A2
  area: graph
  topic: Experimental treatment and operational rate
  outcome: supported
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E3
  - E4
  - E6
  summary: Four nodes distinguish habitat, sampled material, the full rainfall treatment
    and an ENVIRONMENTAL_PARAMETER for the assay-estimated rate. The field-context
    edge and experimental response edges retain their different evidence roles. No
    species, gene, community-composition mediator or N2O production pathway is inserted.
- assessment_id: A3
  area: evidence
  topic: Assay interpretation and source discrepancies
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E3
  - E4
  summary: The graph follows the original figure, Results and detailed Discussion.
    Opening Discussion wording reverses sediment layers. Figure asterisks compare
    with initial conditions, so no rainfall-pairwise P-value is inferred. The inhibitor-based
    endpoint assumes the paired assay isolates ammonia oxidation; neither a field
    rate nor an isolated pure-water effect is asserted.
- assessment_id: A4
  area: consistency
  topic: Typed synonym restoration
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The current ENVO synonym 'stream channel' is incorrectly exact. The private
    projection restores RELATED_SYNONYM through the native correction table while
    retaining all source lexical variants and raw inputs.
- assessment_id: A5
  area: consistency
  topic: Counts, taxa and source status
  outcome: supported
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The 3-TAXON unit, separately recorded direct assertions, scores, ranks,
    candidate-pool size and SEEDED status are preserved. Counts are not summed and
    imported associations do not establish experimental actors. Taxon-label completeness
    and current taxonomy were not comprehensively verified.
- assessment_id: A6
  area: completeness
  topic: Unapplied enrichment
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The native record lacks the supported local example. Projection checks
    do not establish whole-goal scientific completeness or accept maintained curation.
- assessment_id: A7
  area: consistency
  topic: Dry-bed synonym collision
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The ENVO dry-stream-bed synonym should be narrow. Its additional PREGO
    annotation makes the current native correction guard reject a source-specific
    edit. The projection preserves that unresolved collision.
- assessment_id: A8
  area: grounding
  topic: Submerged-parent temporal scope
  outcome: concern
  target_ids:
  - ENVO:00000383
  evidence_ids:
  - E1
  - E5
  - E7
  summary: The source includes dry stream bed as a narrower concept while the parent
    definition requires being below water. This creates a provisional temporal-scope
    concern. The sampled material was initially submerged; the local graph does not
    settle general class subsumption.
findings:
- finding_id: F1
  issue_key: envo-00000383-rainfall-assay-example-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported rainfall-assay example is missing
  description: The validated private graph remains unapplied.
  target_ids:
  - ENVO:00000383
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_bed.yaml
    role: Conditional future owner-specific causal overlay
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
- finding_id: F2
  issue_key: envo-00000383-stream-channel-synonym-scope
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Imported exact synonym overstates equivalence
  description: '''stream channel'' has RELATED_SYNONYM in the inspected original ENVO
    release.'
  target_ids:
  - ENVO:00000383
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
- finding_id: F3
  issue_key: envo-00000383-dry-stream-bed-source-collision
  category: consistency
  severity: major
  status: open
  certainty: confirmed
  title: Dry-stream-bed synonym remains incorrectly exact
  description: A native probe rejects the correction because multiple source annotations
    share the spelling; no guard was bypassed.
  target_ids:
  - ENVO:00000383
  field_paths:
  - synonyms
  evidence_ids:
  - E1
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
- finding_id: F4
  issue_key: envo-00000383-submerged-parent-temporal-scope
  category: grounding
  severity: major
  status: open
  certainty: provisional
  title: Submerged-parent applicability to dry beds needs adjudication
  description: A strict broader-parent reading may conflict with the documented dry-bed
    subtype. No unsupported parent replacement is proposed.
  target_ids:
  - ENVO:00000383
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E5
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Retained upstream ENVO hierarchy; an upstream/source correction requires
      a separate reviewed change
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Severity follows the native review rubric; a private projection
    does not resolve a maintained finding.
actions:
- action_id: R1
  description: Apply the bounded graph and exact annotation correction after canonical
    review persistence and preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000383
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/stream_bed.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  generator: Native annotation corrections, causal overlay, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck actual target, overlay absence, exact annotation precondition and source
    hashes.
  - Append one actual graph event and two native session histories for graph and annotation
    changes.
  - Inspect forced canary and full generated diff; pass strict/schema/evidence/ontology/reproduction/rendering
    checks and full QC.
  - Preserve assay scope and imported association roles; save an applied scientific
    follow-up.
- action_id: R2
  description: Resolve the source-qualified dry-bed synonym correction through a separately
    reviewed native input or tooling change.
  finding_ids:
  - F3
  target_ids:
  - ENVO:00000383
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact source-scoped synonym annotation corrections
  generator: Native record annotation correction route
  acceptance_checks:
  - Preserve both ENVO and PREGO source annotations.
  - Prove the corrected source-specific scope and unchanged unrelated annotations
    with the native generator.
- action_id: R3
  description: Adjudicate the temporal meaning of the submerged-parent relation against
    authoritative ontology semantics.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00000383
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Retained upstream ENVO hierarchy; an upstream/source correction requires
      a separate reviewed change
  generator: Reviewed upstream ontology/source refresh or supported curation route
  acceptance_checks:
  - Establish whether the parent is strictly broader for intermittently dry channel
    beds.
  - If correction is supported, use authoritative inputs, native generation and ontology
    correspondence checks; retain this finding until evidence resolves it.
limitations:
- Same-agent scientific review of a bounded local experiment; no independent review
  or exhaustive mechanism survey.
- Whole current record, all captured native rows, complete candidate/projection and
  generated delta were read. Original Figure 3 and the article license were visually
  inspected.
- Primary body through Conclusions was read; supplements, raw experimental data, sequencing
  records and the full bibliography were not independently reanalysed.
- Microcosm replicates are not independent rivers. Depth refers to a repacked layer,
  and the rainfall solution is a complete experimental treatment.
- The source does not establish taxon-specific mediation, isolated N2O pathways, or
  uniform responses across durations and layers.
- The original CC BY PDF is durably imported and hash-verified locally. Actual ingestion
  exited 2; publication is pending and was not retried.
- Current taxonomy, original PREGO samples and all upstream hierarchy semantics are
  outside this completed evidence check. Unresolved findings remain explicit.
- Canonical persistence, actual graph events, native session histories, maintained
  generation, commit and full QC remain pending.
links:
- https://doi.org/10.3389/fmicb.2018.02794
- https://raw.githubusercontent.com/EnvironmentOntology/envo/master/envo.obo
```
