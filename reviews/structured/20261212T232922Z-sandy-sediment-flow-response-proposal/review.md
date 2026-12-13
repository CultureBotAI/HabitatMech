# Sandy sediment: porewater-flow and bulk oxygen-consumption proposal

- Review: 20261212T232922Z-sandy-sediment-flow-response-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T23:26:12.930544Z
- Finished UTC: 2026-12-12T23:29:22.311695Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A flow manipulation in reactors containing North Sea sandy sediment supports a bounded increase in bulk oxygen consumption. The private three-node, two-edge overlay passes native projection and focused validation. It remains unapplied, preserves the experimental unit and depleted-point exclusions, and does not identify the limiting solute or responsible organism.

## Scope And Provenance

Whole current sandy-sediment record, exact native source rows, complete private overlay and native projection; primary-source assessment restricted to the flow-dependent oxygen-consumption experiment of Ahmerkamp et al. 2020.

Selection: One ungraphed soil-adjacent sediment owner from the frozen corpus inventory, selected after direct material and intervention evidence was obtained.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dc13ac850509bfb6ff0809621c8e9381bded7871.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:01000118 | data/habitats/terrestrial/sandy_sediment.yaml | generated | sandy sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Native candidate or strict record validation 1 | passed | True | ENVO:01000118 | Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-overlay-validation.log SHA256 4d08f954b25bc0d556edd2941604e995409a6f814ad4a3a97a6cebc9f09c7996. This is focused validation, not full acceptance. |
| Native candidate or strict record validation 2 | passed | True | ENVO:01000118 | Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-current-validation.log SHA256 a3e7dc80019f9dcad9f788ee8a60746538baff157d8d554726cc6a76ea600eee. This is focused validation, not full acceptance. |
| Native candidate or strict record validation 3 | passed | True | ENVO:01000118 | Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-projection-validation.log SHA256 a6e70ba568b28da1fc477cae27f24d93a1382088a76370f2cf5cc79993234d67. This is focused validation, not full acceptance. |
| Frozen full corpus quality gate | unavailable | True | ENVO:01000118 | Session 18510 remains pending at clean dc13. No terminal success or acceptance of the proposed overlay is claimed. |

## Scientific And Domain Assessments

### Generic sediment owner and laboratory material

identity: supported. Targets: ENVO:01000118.

A marine silicate-sand example fits the generic sandy-sediment material owner. The TERRESTRIAL category is retained as an existing classification and is not treated as an exclusion of marine sand. The provenance edge does not turn a repacked reactor into an intact field core.

### Intervention, direction and endpoint

graph: supported. Targets: ENVO:01000118.

Higher imposed porewater velocity is an EXPERIMENTAL_FACTOR; porewater oxygen is a CHEMICAL endpoint. The directed response denotes increased bulk oxygen-consumption rate. No taxon, protein, mediator or isolated biological oxygen sink is asserted.

### Experimental units and exclusions

evidence: supported. Targets: ENVO:01000118.

There is one reactor per sediment fraction, with repeated flow settings. The graph does not imply five independent reactors per treatment, formal between-treatment significance or independent field-site replication. Depleted or dispersion-affected open points are excluded from the response as in Figure 4a.

### Native provenance and statuses

consistency: supported. Targets: ENVO:01000118.

The current EXACT grounding, SEEDED mapping status, parent, synonym, 300 TAXON count, scores and taxon associations remain unchanged. Source co-occurrence is not mechanism evidence. No status promotion follows from review validation.

### Unapplied enrichment and unresolved biology

completeness: unknown. Targets: ENVO:01000118.

The bounded laboratory response is supported, while the responsible organisms, limiting substrate and field generality remain unresolved. Native application, one graph event, one append-only history and required generated-product checks remain pending.

## Findings

### F1: The supported reactor flow response is not represented

minor / open / confirmed; issue key: sandy-sediment-flow-oxygen-response-unrepresented.

The maintained record has no causal overlay for the inspected flow intervention. The private proposal preserves material provenance, the experimental unit and the measured oxygen endpoint. This is a bounded enrichment opportunity under the active goal, not a schema violation or evidence of complete sediment biology.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed native overlay after the frozen acceptance sequence and a current-base recheck.

- Recheck the candidate, source and execution-base hashes without enlarging existing application plans.
- Append one actual ADD_CAUSAL_GRAPH event and one native session history with the primary evidence and experimental limitations.
- Validate the overlay, inspect the native canary and complete generated diff, then run strict validation, corpus reproduction, rendering and full QC.
- Preserve source associations, identity, mapping status, and the unresolved oxygen-sink and transport-mechanism scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/sandy_sediment.yaml; Whole current record and complete generated projection | supports | The owner is ENVO:01000118 sandy sediment, EXACT and SEEDED, with sediment ENVO:00002007 as parent. The sole PREGO attestation has 300 TAXON assertions and 25 displayed associations. Only causal_graphs changes in the private projection. |
| E2 | .temp/soil-causal-20261210/sandy-sediment-current-native-context.json; PATHS logical row 770; ontology row 7618 and parent edge 5768; PREGO habitat row 120 and taxon rows 7654-7678; physical recursive owner search | supports | The exact native rows support generic sandy-sediment identity. Searches including ignored and hidden files found no exact-owner maintained causal overlay or prior target review in the stated trees. The 24 unlabeled taxon rows remain source associations; their identities and residency were not independently adjudicated. |
| E3 | https://doi.org/10.1038/s41598-020-60557-7; Original PDF Methods Study site and Experimental setup, page 2; Results Sediment properties and Table 1, page 5 | supports | Approximately 30 Van Veen grabs supplied upper-2-cm subtidal German Bight sediment. Homogenized material was divided into four sieved fractions plus the original mixed sediment, each placed in one reactor. Reported median grain sizes span 277-882 micrometers. Grab counts are not reactor replication, and medians are not substituted for ontology mean diameter. |
| E4 | https://doi.org/10.1038/s41598-020-60557-7; Methods Flow characteristics, pages 2-3; Oxygen respiration, denitrification and combined nitrate-nitrite production, page 4 | supports | Five reactors were supplied with air-saturated seawater in the dark at 19 C. Eleven flow settings over 21 days spanned approximately 1-30 cm/hour, in random order with some repeated settings. Stable inlet-outlet oxygen differences and retention times supported bulk consumption-rate estimates. This is a within-reactor intervention. |
| E5 | https://doi.org/10.1038/s41598-020-60557-7; Original Figure 4a and caption and Results Oxygen respiration, page 8; Discussion pages 9-10 | supports | Retained measurements show increasing oxygen consumption with imposed porewater velocity within each fraction. Figure 4 excludes open symbols affected by depletion or dispersion; the operational exclusion agrees with Methods. Conflicting above-unity wording in the Discussion is not used as a threshold. The limiting solute and microscale mediator remain unresolved. |
| E6 | .temp/soil-causal-20261210/sandy-sediment-flow-projection-proof.json; Native projection and three focused checks; wrapper session 87651 observed exit 0 | supports | Only the selected owner gains one graph with three nodes and two edges; all 3217 other complete concepts remain unchanged. Overlay validation and strict validation of current and projected records return zero. No actual event, maintained application or history has been written. |

## Limits And Additional Notes

- This is a same-agent review of one primary experiment. It is not independent review or a complete mechanistic survey of sandy sediments.
- Selected original Methods, Results and Discussion were read; Table 1 and Figure 4 on pages 5 and 8 and the CC BY 4.0 notice on page 12 were visually inspected. Supplementary and raw data were not independently reanalyzed.
- The DOI, PMID 32107429 and PMCID PMC7046789 were checked against primary publication metadata. Original PDF acquisition was validated. Registration session 16777 is pending; this review does not claim shared-library publication.
- The 24 unlabeled PREGO taxa and the labeled Thiocystis violacea association were read as imported associations, not independently verified organisms or demonstrated residents. No graph actor is inferred from them.
- No sterile-control allocation, cell-specific normalization, digitized slope, formal treatment significance, independent site replication, or causal link to denitrification is asserted.
- The source conflicts in its Discussion wording about the Damkohler threshold. The graph retains the Methods and Figure 4 operational exclusions and does not encode that conflicting sentence.
- Full QC is pending. No maintained application, actual event, native history, review save, commit or merge occurred during this preparation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T232922Z-sandy-sediment-flow-response-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Sandy sediment: porewater-flow and bulk oxygen-consumption proposal'
started_at: '2026-12-12T23:26:12.930544Z'
finished_at: '2026-12-12T23:29:22.311695Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent primary-source inspection and private-candidate review;
    no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: dc13ac850509bfb6ff0809621c8e9381bded7871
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
  - path: data/habitats/terrestrial/sandy_sediment.yaml
    sha256: fe8171485e4a6ded75a98e092d3f0caf94c4cfda6b7fbd0d54bfa580e0f792ab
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
- target_id: ENVO:01000118
  path: data/habitats/terrestrial/sandy_sediment.yaml
  label: sandy sediment
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_sediment.yaml
    role: Conditional future owner-specific causal overlay
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native record generator
summary: A flow manipulation in reactors containing North Sea sandy sediment supports
  a bounded increase in bulk oxygen consumption. The private three-node, two-edge
  overlay passes native projection and focused validation. It remains unapplied, preserves
  the experimental unit and depleted-point exclusions, and does not identify the limiting
  solute or responsible organism.
scope:
  description: Whole current sandy-sediment record, exact native source rows, complete
    private overlay and native projection; primary-source assessment restricted to
    the flow-dependent oxygen-consumption experiment of Ahmerkamp et al. 2020.
  selection: One ungraphed soil-adjacent sediment owner from the frozen corpus inventory,
    selected after direct material and intervention evidence was obtained.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:01000118
  exclusions:
  - target: Other sediment owners, grain-property correlations and PREGO taxa
    reason: The graph is confined to the exact generic sandy-sediment owner and one
      experiment. No sibling record, causal grain-property effect or characteristic-taxon
      interpretation is adjudicated.
checks:
- check_id: C1
  name: Native candidate or strict record validation 1
  command: just validate-causal .temp/soil-causal-20261210/sandy-sediment-flow-candidate/sandy_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000118
  summary: Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-overlay-validation.log
    SHA256 4d08f954b25bc0d556edd2941604e995409a6f814ad4a3a97a6cebc9f09c7996. This
    is focused validation, not full acceptance.
- check_id: C2
  name: Native candidate or strict record validation 2
  command: just validate-strict data/habitats/terrestrial/sandy_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000118
  summary: Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-current-validation.log
    SHA256 a3e7dc80019f9dcad9f788ee8a60746538baff157d8d554726cc6a76ea600eee. This
    is focused validation, not full acceptance.
- check_id: C3
  name: Native candidate or strict record validation 3
  command: just validate-strict .temp/soil-causal-20261210/sandy-sediment-flow-projection/sandy_sediment.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:01000118
  summary: Observed exit zero; log .temp/soil-causal-20261210/sandy-sediment-flow-projection-validation.log
    SHA256 a6e70ba568b28da1fc477cae27f24d93a1382088a76370f2cf5cc79993234d67. This
    is focused validation, not full acceptance.
- check_id: C4
  name: Frozen full corpus quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:01000118
  summary: Session 18510 remains pending at clean dc13. No terminal success or acceptance
    of the proposed overlay is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/sandy_sediment.yaml
  locator: Whole current record and complete generated projection
  summary: The owner is ENVO:01000118 sandy sediment, EXACT and SEEDED, with sediment
    ENVO:00002007 as parent. The sole PREGO attestation has 300 TAXON assertions and
    25 displayed associations. Only causal_graphs changes in the private projection.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: fe8171485e4a6ded75a98e092d3f0caf94c4cfda6b7fbd0d54bfa580e0f792ab
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/sandy-sediment-current-native-context.json
  locator: PATHS logical row 770; ontology row 7618 and parent edge 5768; PREGO habitat
    row 120 and taxon rows 7654-7678; physical recursive owner search
  summary: The exact native rows support generic sandy-sediment identity. Searches
    including ignored and hidden files found no exact-owner maintained causal overlay
    or prior target review in the stated trees. The 24 unlabeled taxon rows remain
    source associations; their identities and residency were not independently adjudicated.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: 4b1c041ccd3604de07ca6f8a98e721cdd5b7b66681ea3760e3174f0df3ae6b69
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60557-7
  locator: Original PDF Methods Study site and Experimental setup, page 2; Results
    Sediment properties and Table 1, page 5
  summary: Approximately 30 Van Veen grabs supplied upper-2-cm subtidal German Bight
    sediment. Homogenized material was divided into four sieved fractions plus the
    original mixed sediment, each placed in one reactor. Reported median grain sizes
    span 277-882 micrometers. Grab counts are not reactor replication, and medians
    are not substituted for ontology mean diameter.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: b3eb43b628137d315f9790872b67b70dcf497a67e87f1ddc7299b3c30cfb96b9
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60557-7
  locator: Methods Flow characteristics, pages 2-3; Oxygen respiration, denitrification
    and combined nitrate-nitrite production, page 4
  summary: Five reactors were supplied with air-saturated seawater in the dark at
    19 C. Eleven flow settings over 21 days spanned approximately 1-30 cm/hour, in
    random order with some repeated settings. Stable inlet-outlet oxygen differences
    and retention times supported bulk consumption-rate estimates. This is a within-reactor
    intervention.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: b3eb43b628137d315f9790872b67b70dcf497a67e87f1ddc7299b3c30cfb96b9
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-020-60557-7
  locator: Original Figure 4a and caption and Results Oxygen respiration, page 8;
    Discussion pages 9-10
  summary: Retained measurements show increasing oxygen consumption with imposed porewater
    velocity within each fraction. Figure 4 excludes open symbols affected by depletion
    or dispersion; the operational exclusion agrees with Methods. Conflicting above-unity
    wording in the Discussion is not used as a threshold. The limiting solute and
    microscale mediator remain unresolved.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: b3eb43b628137d315f9790872b67b70dcf497a67e87f1ddc7299b3c30cfb96b9
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/sandy-sediment-flow-projection-proof.json
  locator: Native projection and three focused checks; wrapper session 87651 observed
    exit 0
  summary: Only the selected owner gains one graph with three nodes and two edges;
    all 3217 other complete concepts remain unchanged. Overlay validation and strict
    validation of current and projected records return zero. No actual event, maintained
    application or history has been written.
  accessed_at: '2026-12-12T23:29:22.311695Z'
  support: supports
  snapshot_sha256: 1aff0eb7bd2fcdeb85bfa3918f737fcab4eda00161921c0e9313a54db3858463
assessments:
- assessment_id: A1
  area: identity
  topic: Generic sediment owner and laboratory material
  outcome: supported
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E1
  - E2
  - E3
  summary: A marine silicate-sand example fits the generic sandy-sediment material
    owner. The TERRESTRIAL category is retained as an existing classification and
    is not treated as an exclusion of marine sand. The provenance edge does not turn
    a repacked reactor into an intact field core.
- assessment_id: A2
  area: graph
  topic: Intervention, direction and endpoint
  outcome: supported
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Higher imposed porewater velocity is an EXPERIMENTAL_FACTOR; porewater
    oxygen is a CHEMICAL endpoint. The directed response denotes increased bulk oxygen-consumption
    rate. No taxon, protein, mediator or isolated biological oxygen sink is asserted.
- assessment_id: A3
  area: evidence
  topic: Experimental units and exclusions
  outcome: supported
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E3
  - E4
  - E5
  summary: There is one reactor per sediment fraction, with repeated flow settings.
    The graph does not imply five independent reactors per treatment, formal between-treatment
    significance or independent field-site replication. Depleted or dispersion-affected
    open points are excluded from the response as in Figure 4a.
- assessment_id: A4
  area: consistency
  topic: Native provenance and statuses
  outcome: supported
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The current EXACT grounding, SEEDED mapping status, parent, synonym, 300
    TAXON count, scores and taxon associations remain unchanged. Source co-occurrence
    is not mechanism evidence. No status promotion follows from review validation.
- assessment_id: A5
  area: completeness
  topic: Unapplied enrichment and unresolved biology
  outcome: unknown
  target_ids:
  - ENVO:01000118
  evidence_ids:
  - E2
  - E5
  - E6
  summary: The bounded laboratory response is supported, while the responsible organisms,
    limiting substrate and field generality remain unresolved. Native application,
    one graph event, one append-only history and required generated-product checks
    remain pending.
findings:
- finding_id: F1
  issue_key: sandy-sediment-flow-oxygen-response-unrepresented
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: The supported reactor flow response is not represented
  description: The maintained record has no causal overlay for the inspected flow
    intervention. The private proposal preserves material provenance, the experimental
    unit and the measured oxygen endpoint. This is a bounded enrichment opportunity
    under the active goal, not a schema violation or evidence of complete sediment
    biology.
  target_ids:
  - ENVO:01000118
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_sediment.yaml
    role: Proposed native causal overlay for sandy sediment
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific, non-blocking supported enrichment; no unsupported
    existing causal edge is alleged.
actions:
- action_id: R1
  description: Apply the reviewed native overlay after the frozen acceptance sequence
    and a current-base recheck.
  finding_ids:
  - F1
  target_ids:
  - ENVO:01000118
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/sandy_sediment.yaml
    role: Proposed native causal overlay for sandy sediment
  generator: Native causal overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - Recheck the candidate, source and execution-base hashes without enlarging existing
    application plans.
  - Append one actual ADD_CAUSAL_GRAPH event and one native session history with the
    primary evidence and experimental limitations.
  - Validate the overlay, inspect the native canary and complete generated diff, then
    run strict validation, corpus reproduction, rendering and full QC.
  - Preserve source associations, identity, mapping status, and the unresolved oxygen-sink
    and transport-mechanism scope.
limitations:
- This is a same-agent review of one primary experiment. It is not independent review
  or a complete mechanistic survey of sandy sediments.
- Selected original Methods, Results and Discussion were read; Table 1 and Figure
  4 on pages 5 and 8 and the CC BY 4.0 notice on page 12 were visually inspected.
  Supplementary and raw data were not independently reanalyzed.
- The DOI, PMID 32107429 and PMCID PMC7046789 were checked against primary publication
  metadata. Original PDF acquisition was validated. Registration session 16777 is
  pending; this review does not claim shared-library publication.
- The 24 unlabeled PREGO taxa and the labeled Thiocystis violacea association were
  read as imported associations, not independently verified organisms or demonstrated
  residents. No graph actor is inferred from them.
- No sterile-control allocation, cell-specific normalization, digitized slope, formal
  treatment significance, independent site replication, or causal link to denitrification
  is asserted.
- The source conflicts in its Discussion wording about the Damkohler threshold. The
  graph retains the Methods and Figure 4 operational exclusions and does not encode
  that conflicting sentence.
- Full QC is pending. No maintained application, actual event, native history, review
  save, commit or merge occurred during this preparation.
```
