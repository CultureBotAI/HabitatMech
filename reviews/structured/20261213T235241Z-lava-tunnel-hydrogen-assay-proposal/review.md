# Lava tunnel: a scoped sediment hydrogen response and hierarchy correction

- Review: 20261213T235241Z-lava-tunnel-hydrogen-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T23:51:09.839638Z
- Finished UTC: 2026-12-13T23:52:41.834028Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The broad ENVO lava-tunnel class supports an explicitly scoped Tunnel Cave sediment assay. Hydrogen addition increased mean reported radiocarbon incorporation relative to the dark comparator. A private proposal adds this response and removes one narrower GOLD context-parent contribution while retaining volcanic cave. No maintained change or full acceptance has occurred.

## Scope And Provenance

One ENVO lava-tunnel owner, its single GOLD source, hierarchy and one laboratory response.

Selection: ENVO:00000110 from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4d595cc345b60c83bbb6362ab221bf91c5264a14.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00000110 | data/habitats/terrestrial/lava_tunnel.yaml | generated | lava tunnel |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| overlay-validation | passed | True | ENVO:00000110 | Focused native check passed; log SHA256 f396c6decc0c0f8b39822c0f28de89dca4b08d9743a03058e4b15a685d4e0ede. |
| current-strict | passed | True | ENVO:00000110 | Focused native check passed; log SHA256 a8efa08686eb547dd1fbda93ba9ab120de67e290a2fbbe9587b89aefef66d1d6. |
| projection-strict | passed | True | ENVO:00000110 | Focused native check passed; log SHA256 adb5ef6f3365120b5baf2645117632738db15c7d980479547427e411057f46ae. |
| Complete-concept isolation | passed | True | ENVO:00000110 | One owner changes causal_graphs, parent_habitats and derived history only; 3217 other complete concepts are unchanged. |
| Applied quality gate | unavailable | True | ENVO:00000110 | Unapplied proposal; acceptance requires a fresh applied check. The preceding corrected commit has its own quality gate still running. |
| Applied ontology correspondence | unavailable | True | ENVO:00000110 | Unapplied proposal; acceptance requires a fresh applied check. The preceding corrected commit has its own quality gate still running. |

## Scientific And Domain Assessments

### Lava-drained tunnel and experimental site correspondence

identity: supported. Targets: ENVO:00000110.

The ENVO definition and the paper's explicit lava-tube identification support a scoped Tunnel Cave example. The experiment is not assigned to an exact GOLD specimen.

### Narrow source context versus ontology superclass

grounding: concern. Targets: ENVO:00000110.

Exclude the one guarded deep-subsurface Cave contribution and preserve volcanic cave. The historical CLOSE source mapping is retained, not promoted to exact.

### Attestation counts, synonyms and native status

provenance: supported. Targets: ENVO:00000110.

Preserve the omission of a positive assertion count, the source-related synonym, the independent exact synonym and the existing derived lifecycle. Technical measurements do not become native occurrence counts.

### Hydrogen response of pooled cave sediment

graph: supported. Targets: ENVO:00000110.

The controlled laboratory comparison supports the direction of the reported tracer-incorporation response. Its scope does not extend to ambient net/gross fixation, site-level significance or an exclusive biochemical route.

## Findings

### F1: A narrow source context is inherited by the broad ontology class

major / open / confirmed; issue key: lava-tunnel-deep-cave-context-parent.

Remove only the guarded GOLD parent contribution; retain the ontology-supported volcanic-cave superclass and existing source resolution.

### F2: A supported sediment experiment is absent

minor / open / confirmed; issue key: lava-tunnel-causal-graph-gap.

Add the scoped hydrogen-response graph with pooled-sample, technical-replicate, tracer-endpoint and field-extrapolation limits.

## Recommended Actions And Acceptance Checks

### R1

Apply the reviewed lava-tunnel graph and guarded source-parent correction after preceding acceptance.

- Wait for preceding fixed53 acceptance; refresh source hashes and finding heads.
- Apply only the reviewed overlay and one exact GOLD parent-exclusion row; preserve identity, definition, volcanic-cave parent, CLOSE mapping, synonyms, attestation and native lifecycle.
- Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE and hierarchy EDIT.
- Force and read the complete canary, regenerate and inspect all corpus/site products, and pass strict validation, reproduction, ontology correspondence and fresh full QC.
- Save an applied scientific follow-up before resolving F1/F2; retain all technical-replicate, endpoint, source-membership and local-only source limitations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/lava_tunnel.yaml; Whole maintained record | supports | CLOSE/REVIEWED ENVO lava tunnel, one GOLD attestation with no positive count, one related source synonym and one exact ontology synonym, two current parents and no graph. |
| E2 | .temp/soil-causal-20261210/lava-tunnel-private/exact-context.json; Decision 1795; GOLD path 1590; PATHS 483; ontology terms 6697/6905 and subclass edge 4742 | supports | The source path is narrower than the independently defined ENVO class. The ontology directly supports volcanic cave. Captured native tables contain no selected BioSample, triad, study, parameter or taxon row. The bounded native-tree search included hidden/ignored files and found no exact target overlay or review. |
| E3 | data/habitats/terrestrial/cave__4b02055a.yaml; Whole current contextual parent | supports | The minted Cave parent is scoped by the terrestrial Deep subsurface source path and has NARROW grounding. Its occurrence above one source label does not establish global subclass membership for the broader ENVO lava-tunnel class. |
| E4 | https://www.nature.com/articles/s41467-025-65209-w; Introduction; Methods: Site description and sampling, 14CO2 fixation assay; Figure 5d/caption | supports | The paper identifies two basalt lava tubes, including Tunnel Cave. The tracer assay contrasts dark 100 ppmv H2 with the dark comparator for 96 h at 20 C, using pooled cave material and technical triplicates. Acidification and scintillation counting define the measured endpoint. |
| E5 | https://doi.org/10.1038/s41467-025-65209-w; Supplementary Data 7, worksheet a, rows 24-26 and headers 1-2 | supports | The selected Cave/Basalt/TC measurements have a higher mean reported value under H2 than Dark. The separate H1 biofilm rows and aggregate basalt panel are not counted as independent TC replication. |
| E6 | .temp/soil-causal-20261210/lava-tunnel-bay2025-source-reading.json; New owner-specific assessment and exact treatment means | supports | The response is reported acid-resistant radiocarbon incorporation, with source-reported normalization. Raw killed-control counts and exact subtraction are not independently verified. No ambient carbon flux, field growth, exclusive autotrophy or taxon-specific mechanism is inferred. |
| E7 | .temp/soil-causal-20261210/lava-tunnel-bay2025-projection-proof.json; Private overlay, one exact parent-exclusion row and complete projection | supports | One graph, three nodes, one context edge and one measured response; all focused validations pass and all other complete concepts are unchanged. No actual event/history, canonical save or maintained application. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- One pooled Tunnel Cave sample, technical triplicates; no independent site-level effect estimate or significance claim.
- No exact GOLD specimen or current mapping endpoint re-evaluation. The source path and existing CLOSE/REVIEWED derivation are retained.
- No inference from the separate H1 biofilm response or the aggregated basalt panel as additional independent replication.
- Heat-killed controls are described but their raw counts and exact subtraction are not verified in worksheet a.
- No ambient carbon flux, continuous field growth, exclusive autotrophic pathway, taxon, gene or protein edge.
- Only selected original sections and figure pixels were assessed; the complete references, other worksheets and raw sequencing data were not audited.
- The original article, HTML and workbook remain private under the previously inspected CC-BY-NC-ND4.0 notice; no ingestion or sharing during reuse.
- One unselected malformed raw BioSample row was recorded during context extraction; no selected row is malformed and no unrelated inventory fix is included.
- CBORG provider budgets were exhausted earlier; no paid retry, credential/configuration change or outbound message.
- No maintained application, actual event/history, canonical review save or applied full acceptance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T235241Z-lava-tunnel-hydrogen-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Lava tunnel: a scoped sediment hydrogen response and hierarchy correction'
started_at: '2026-12-13T23:51:09.839638Z'
finished_at: '2026-12-13T23:52:41.834028Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent reading of complete current and projected
    records, exact source rows, original assay Methods and Figure 5, and the selected
    original workbook cells. No independent peer review.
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
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/external_xrefs.tsv
    sha256: f289c938b0c70d6f2bfb231bf137edf1c862bbda9143d9b6eae9e3fdd587703c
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
  - path: data/habitats/terrestrial/cave__4b02055a.yaml
    sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
    role: context
  - path: data/habitats/terrestrial/lava_tunnel.yaml
    sha256: 4e4cd4c5e2fd2e1a920bf8b758090031bc36f0174bbc23fcbc80ce02753d0e59
    role: target
  - path: data/raw/environment_parameters.tsv
    sha256: a75d0f565d8ee2498188ff98b17d0ab325ae4f782601bf4414eff6e86c13e0f9
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: data/raw/gold_path_biosamples.tsv
    sha256: 97cd7c8d0e731d07a85db6986dbcf9e49096a3c7988bd90a855599f492fe619e
    role: context
  - path: data/raw/gold_path_triads.tsv
    sha256: b1717bd8fc4fdcd6a1a132f4eb32df3638b01ddf7d78f9a5797f110ee2b1e8d6
    role: context
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: src/habitatmech/curate/causal_graphs.py
    sha256: 7e2848e31997195539d5a8b292144e58b85425fc39504c8564ff5912f38ae384
    role: context
  - path: src/habitatmech/curate/gold_parent_exclusions.py
    sha256: 044d8277509a9b1f6e4f2d7ea1fb82319b41e09ffef7788738a0f4ed0d0b63af
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00000110
  path: data/habitats/terrestrial/lava_tunnel.yaml
  label: lava tunnel
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lava_tunnel.yaml
    role: Maintained target input
summary: The broad ENVO lava-tunnel class supports an explicitly scoped Tunnel Cave
  sediment assay. Hydrogen addition increased mean reported radiocarbon incorporation
  relative to the dark comparator. A private proposal adds this response and removes
  one narrower GOLD context-parent contribution while retaining volcanic cave. No
  maintained change or full acceptance has occurred.
scope:
  description: One ENVO lava-tunnel owner, its single GOLD source, hierarchy and one
    laboratory response.
  selection: ENVO:00000110 from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00000110
  exclusions:
  - target: Harman 1 wall biofilm, limestone caves and the exact Frasassi deep-cave
      samples
    reason: Separate experimental materials and source concepts; no sample equivalence
      or graph propagation.
  - target: Lava-tunnel-wide carbon budgets and microbial pathway inventory
    reason: The selected pooled sample and technical triplicates do not establish
      independent cave replication, continuous field growth or an exclusive pathway.
checks:
- check_id: C1
  name: overlay-validation
  command: just validate-causal .temp/soil-causal-20261210/lava-tunnel-private/lava_tunnel.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000110
  summary: Focused native check passed; log SHA256 f396c6decc0c0f8b39822c0f28de89dca4b08d9743a03058e4b15a685d4e0ede.
- check_id: C2
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/lava_tunnel.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000110
  summary: Focused native check passed; log SHA256 a8efa08686eb547dd1fbda93ba9ab120de67e290a2fbbe9587b89aefef66d1d6.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/lava-tunnel-private/projection-lava_tunnel.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000110
  summary: Focused native check passed; log SHA256 adb5ef6f3365120b5baf2645117632738db15c7d980479547427e411057f46ae.
- check_id: C4
  name: Complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/project_lava_tunnel_bay2025.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00000110
  summary: One owner changes causal_graphs, parent_habitats and derived history only;
    3217 other complete concepts are unchanged.
- check_id: C5
  name: Applied quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000110
  summary: Unapplied proposal; acceptance requires a fresh applied check. The preceding
    corrected commit has its own quality gate still running.
- check_id: C6
  name: Applied ontology correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - ENVO:00000110
  summary: Unapplied proposal; acceptance requires a fresh applied check. The preceding
    corrected commit has its own quality gate still running.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/lava_tunnel.yaml
  locator: Whole maintained record
  summary: CLOSE/REVIEWED ENVO lava tunnel, one GOLD attestation with no positive
    count, one related source synonym and one exact ontology synonym, two current
    parents and no graph.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: 4e4cd4c5e2fd2e1a920bf8b758090031bc36f0174bbc23fcbc80ce02753d0e59
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/lava-tunnel-private/exact-context.json
  locator: Decision 1795; GOLD path 1590; PATHS 483; ontology terms 6697/6905 and
    subclass edge 4742
  summary: The source path is narrower than the independently defined ENVO class.
    The ontology directly supports volcanic cave. Captured native tables contain no
    selected BioSample, triad, study, parameter or taxon row. The bounded native-tree
    search included hidden/ignored files and found no exact target overlay or review.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: 637d64a5b0e0b82532c01887391359ac61381af2718c9767d623a7bcd7b3f42c
- evidence_id: E3
  kind: record_content
  reference: data/habitats/terrestrial/cave__4b02055a.yaml
  locator: Whole current contextual parent
  summary: The minted Cave parent is scoped by the terrestrial Deep subsurface source
    path and has NARROW grounding. Its occurrence above one source label does not
    establish global subclass membership for the broader ENVO lava-tunnel class.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: 44552bd4e5fdfac0c67a4b90183032f8866406c0e26401b1f56986e57ce66ac0
- evidence_id: E4
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-025-65209-w
  locator: 'Introduction; Methods: Site description and sampling, 14CO2 fixation assay;
    Figure 5d/caption'
  summary: The paper identifies two basalt lava tubes, including Tunnel Cave. The
    tracer assay contrasts dark 100 ppmv H2 with the dark comparator for 96 h at 20
    C, using pooled cave material and technical triplicates. Acidification and scintillation
    counting define the measured endpoint.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: cda22c39ebb9baf6f60e28604ff150b7a0cc839e37cbe6135ed5f429e33fce6f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-025-65209-w
  locator: Supplementary Data 7, worksheet a, rows 24-26 and headers 1-2
  summary: The selected Cave/Basalt/TC measurements have a higher mean reported value
    under H2 than Dark. The separate H1 biofilm rows and aggregate basalt panel are
    not counted as independent TC replication.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: 25d6084b7996360d9d94d0a70a52de4edfb40a87b6c09b357492cb78df677b89
- evidence_id: E6
  kind: record_content
  reference: .temp/soil-causal-20261210/lava-tunnel-bay2025-source-reading.json
  locator: New owner-specific assessment and exact treatment means
  summary: The response is reported acid-resistant radiocarbon incorporation, with
    source-reported normalization. Raw killed-control counts and exact subtraction
    are not independently verified. No ambient carbon flux, field growth, exclusive
    autotrophy or taxon-specific mechanism is inferred.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: d942761f801259fe05da67259dfbbb6c34cec151be3f866646075c2faadfae23
- evidence_id: E7
  kind: validation
  reference: .temp/soil-causal-20261210/lava-tunnel-bay2025-projection-proof.json
  locator: Private overlay, one exact parent-exclusion row and complete projection
  summary: One graph, three nodes, one context edge and one measured response; all
    focused validations pass and all other complete concepts are unchanged. No actual
    event/history, canonical save or maintained application.
  accessed_at: '2026-12-13T23:52:41.834028Z'
  support: supports
  snapshot_sha256: 6ea49b09aa836d1cb029ddf0b9045f9c6018d8d76e8fc9a985c2e0d00c10b34c
assessments:
- assessment_id: A1
  area: identity
  topic: Lava-drained tunnel and experimental site correspondence
  outcome: supported
  target_ids:
  - ENVO:00000110
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  summary: The ENVO definition and the paper's explicit lava-tube identification support
    a scoped Tunnel Cave example. The experiment is not assigned to an exact GOLD
    specimen.
- assessment_id: A2
  area: grounding
  topic: Narrow source context versus ontology superclass
  outcome: concern
  target_ids:
  - ENVO:00000110
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  summary: Exclude the one guarded deep-subsurface Cave contribution and preserve
    volcanic cave. The historical CLOSE source mapping is retained, not promoted to
    exact.
- assessment_id: A3
  area: provenance
  topic: Attestation counts, synonyms and native status
  outcome: supported
  target_ids:
  - ENVO:00000110
  evidence_ids:
  - E1
  - E2
  summary: Preserve the omission of a positive assertion count, the source-related
    synonym, the independent exact synonym and the existing derived lifecycle. Technical
    measurements do not become native occurrence counts.
- assessment_id: A4
  area: graph
  topic: Hydrogen response of pooled cave sediment
  outcome: supported
  target_ids:
  - ENVO:00000110
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: The controlled laboratory comparison supports the direction of the reported
    tracer-incorporation response. Its scope does not extend to ambient net/gross
    fixation, site-level significance or an exclusive biochemical route.
findings:
- finding_id: F1
  issue_key: lava-tunnel-deep-cave-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: A narrow source context is inherited by the broad ontology class
  description: Remove only the guarded GOLD parent contribution; retain the ontology-supported
    volcanic-cave superclass and existing source resolution.
  target_ids:
  - ENVO:00000110
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E7
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Unsupported subclass transfer is major; the optional mechanism-example
    gap is minor. Neither finding closes before accepted application.
- finding_id: F2
  issue_key: lava-tunnel-causal-graph-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: A supported sediment experiment is absent
  description: Add the scoped hydrogen-response graph with pooled-sample, technical-replicate,
    tracer-endpoint and field-extrapolation limits.
  target_ids:
  - ENVO:00000110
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
    path: curation/causal_graphs/lava_tunnel.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Unsupported subclass transfer is major; the optional mechanism-example
    gap is minor. Neither finding closes before accepted application.
actions:
- action_id: R1
  description: Apply the reviewed lava-tunnel graph and guarded source-parent correction
    after preceding acceptance.
  finding_ids:
  - F1
  - F2
  target_ids:
  - ENVO:00000110
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/lava_tunnel.yaml
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  generator: Native causal overlay, GOLD parent exclusions and validated seeder
  acceptance_checks:
  - Wait for preceding fixed53 acceptance; refresh source hashes and finding heads.
  - Apply only the reviewed overlay and one exact GOLD parent-exclusion row; preserve
    identity, definition, volcanic-cave parent, CLOSE mapping, synonyms, attestation
    and native lifecycle.
  - 'Append one actual ADD_CAUSAL_GRAPH event and two native histories: overlay CREATE
    and hierarchy EDIT.'
  - Force and read the complete canary, regenerate and inspect all corpus/site products,
    and pass strict validation, reproduction, ontology correspondence and fresh full
    QC.
  - Save an applied scientific follow-up before resolving F1/F2; retain all technical-replicate,
    endpoint, source-membership and local-only source limitations.
limitations:
- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- One pooled Tunnel Cave sample, technical triplicates; no independent site-level
  effect estimate or significance claim.
- No exact GOLD specimen or current mapping endpoint re-evaluation. The source path
  and existing CLOSE/REVIEWED derivation are retained.
- No inference from the separate H1 biofilm response or the aggregated basalt panel
  as additional independent replication.
- Heat-killed controls are described but their raw counts and exact subtraction are
  not verified in worksheet a.
- No ambient carbon flux, continuous field growth, exclusive autotrophic pathway,
  taxon, gene or protein edge.
- Only selected original sections and figure pixels were assessed; the complete references,
  other worksheets and raw sequencing data were not audited.
- The original article, HTML and workbook remain private under the previously inspected
  CC-BY-NC-ND4.0 notice; no ingestion or sharing during reuse.
- One unselected malformed raw BioSample row was recorded during context extraction;
  no selected row is malformed and no unrelated inventory fix is included.
- CBORG provider budgets were exhausted earlier; no paid retry, credential/configuration
  change or outbound message.
- No maintained application, actual event/history, canonical review save or applied
  full acceptance.
links:
- .temp/soil-causal-20261210/lava-tunnel-bay2025-projection-proof.json
- .temp/soil-causal-20261210/lava-tunnel-bay2025-projection-reading.json
- .temp/soil-causal-20261210/lava-tunnel-bay2025-source-reading.json
```
