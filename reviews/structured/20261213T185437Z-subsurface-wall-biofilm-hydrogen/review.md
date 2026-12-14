# Cave wall biofilm: a scoped hydrogen-addition response

- Review: 20261213T185437Z-subsurface-wall-biofilm-hydrogen
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T18:48:35Z
- Finished UTC: 2026-12-13T18:54:37.932251Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The maintained definition identifies a biofilm on a cave wall and already retains the broader biofilm parent. A private graph adds the experimentally supported increase in mean radiocarbon incorporation under elevated hydrogen for Harman 1 wall biofilm. Application remains pending.

## Scope And Provenance

One existing GOLD wall-biofilm record and one laboratory response.

Selection: habitatmech:GOLD.ddacae4eef from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ddacae4eef | data/habitats/terrestrial/wall_biofilm.yaml | generated | cave wall biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.ddacae4eef | Actual native check of current or private proposed data; log SHA256 ed7b97df6d78a72d62202e816c1ff1f93319163cf867a751403d363796cd8f91. |
| overlay | passed | True | habitatmech:GOLD.ddacae4eef | Actual native check of current or private proposed data; log SHA256 1fe93745550a6f6881e54f81802c6010bd71fc71e3bb391ec33df3f9026475bd. |
| projection-strict | passed | True | habitatmech:GOLD.ddacae4eef | Actual native check of current or private proposed data; log SHA256 a85a5ede4795e911d4998ee4c86a5421d02011ff586f89da75a3ffd66a0424c9. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.ddacae4eef | Only causal_graphs changes for this owner. All 3217 other complete concepts are unchanged. |
| Maintained acceptance | unavailable | True | habitatmech:GOLD.ddacae4eef | Pending actual application, graph event, native history, forced canary, corpus regeneration, rendering, reproduction and fresh full QC. |
| Applied ontology labels | unavailable | True | habitatmech:GOLD.ddacae4eef | The frozen biofilm parent label was read; a fresh applied product check remains required. |

## Scientific And Domain Assessments

### Wall-biofilm concept and broader parent

identity: supported. Targets: habitatmech:GOLD.ddacae4eef.

The definition identifies a microbial biofilm on a cave surface, not the supporting rock or entire cave. Retain the independent ENVO:00002034 parent and existing source identity. Sibling harmonization is outside this partial graph assessment.

### Scoped experimental treatment response

graph: supported. Targets: habitatmech:GOLD.ddacae4eef.

Elevated hydrogen increased mean reported tracer incorporation in pooled Harman 1 wall biofilm. The graph separates context from response and asserts no paired samples, taxon-specific mediator or ambient net carbon fixation.

### Existing inputs and scientific status

provenance: supported. Targets: habitatmech:GOLD.ddacae4eef.

The existing ITEM decision produces UNGROUNDED/REVIEWED. No new status is assigned. Preserve the two ORGANISM assertions separately from the eight BioSamples/four study summaries; inherit no characteristic taxa or parameter bands.

### Supported graph remains unapplied

completeness: concern. Targets: habitatmech:GOLD.ddacae4eef.

The validated graph is private. Its missing maintained representation remains an open minor finding until actual application and fresh acceptance.

## Findings

### F1: Supported wall-biofilm assay is not maintained

minor / open / confirmed; issue key: subsurface-cave-wall-biofilm-hydrogen-graph-missing.

The record has no graph; the scoped hydrogen-response proposal is private and has not been applied.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped wall-biofilm graph after the preceding cohort is accepted.

- After terminal fixed53 QC audit, correction and acceptance, refresh the exact source capture and preserve approved review provenance; save the partial native review through the governed helper.
- Apply only the reviewed overlay, with one actual graph event and one native CREATE history recording evidence, local source status and actual checks.
- Validate overlays, preview seeding, force and inspect the canary, regenerate the full corpus and rendered products, and inspect the complete diff.
- Pass strict validation, reproduction, evidence and ontology-label checks, and fresh full QC. Save an applied follow-up before resolving F1.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/wall_biofilm.yaml; Whole current record | supports | Cave wall biofilm, source node5970, two ORGANISM assertions, UNGROUNDED/REVIEWED, biofilm parent only and no graph. Existing definition and history were read in full. |
| E2 | .temp/soil-causal-20261210/subsurface-wall-biofilm-private/exact-context.json; Decision1245; definition140; source-label exclusion58; PATHS2940; source path813; lookup679; triads827-829; four study rows | supports | The ITEM decision and native definition use biofilm as genus with parent_mode REPLACE. Two organism assertions differ from eight BioSamples across four study summaries. Context/medium triads do not establish an exact identity. Hidden/ignored-inclusive search of the four named native review/history/graph/research trees found no exact owner, slug or path matches. |
| E3 | https://www.nature.com/articles/s41467-025-65209-w; Sampling, Figure5d caption and Results, complete 14CO2 assay Methods; original pages8,9,12,16 | supports | Harman 1 wall-derived biofilm was tested at 20 C for96 h in dark ambient and dark100 ppmv hydrogen conditions. Samples were pooled and measured in technical triplicates. Acid treatment removed unfixed tracer before scintillation measurement. |
| E4 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-65209-w/MediaObjects/41467_2025_65209_MOESM9_ESM.xlsx; Supplementary Data7, sheet a, exact H1/Cave/Biofilm rows18-20, F/G columns | supports | The mean of the three reported H2 measurements exceeds the Dark mean. The selected rows are biofilm, not the neighboring sediment samples. Technical indices are not treated as paired observations. |
| E5 | .temp/soil-causal-20261210/cave-biofilm-bay2025-treatment-means.json; Exact decimal means from original-derived cells | supports | The treatment means are a directional descriptive comparison only. No paired test, biological-replicate significance, ambient flux or gross fixation estimate is inferred. |
| E6 | .temp/soil-causal-20261210/subsurface-wall-biofilm-projection-proof-v2.json; Complete isolated projection and checks | supports | One new graph has three nodes, one context link and one treatment-response edge. No input-table row or other record changes. Application is not yet performed. |
| E7 | .temp/soil-causal-20261210/subsurface-wall-biofilm-proposal-reading.json; Complete final v2 current/overlay/projection/diff and logs | supports | Whole-output reading confirms the definition, parent, counts, source labels and native status remain unchanged. |
| E8 | .temp/soil-causal-20261210/cave-biofilm-bay2025-source-reading-v2.json; Shared Bay2025 assay and rights assessment; its source-parent discussion concerns the separate sibling owner | supports | Reuse the validated local original, selected figures and Data7a. Only the assay evidence applies to this graph. The sibling-specific hierarchy correction is not applied here. The CC-BY-NC-ND original remains local and is not reported shared. |

## Limits And Additional Notes

- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- The Australian assay is a habitat example. It does not establish a response or molecular mediator for particular GOLD specimens.
- Technical triplicates of pooled material do not establish pairing or independent biological replication. Raw killed-control counts and exact blank subtraction were not inspected.
- Tracer incorporation under elevated hydrogen is not an ambient net or gross carbon-fixation rate. Other supplementary sheets, raw sequencing and source-data archives were not independently assessed.
- The frequency qualifier in the retained definition was not newly quantified. Existing Jones2010 and Jones2023 citations do not supply the selected experimental edge; Jones2023 native HTML was rejected as an interstitial.
- The two maintained wall-biofilm source concepts may merit harmonization. This review establishes neither their equivalence nor a reason to split them.
- The optional current GOLD export selection is still being read separately. Frozen native inputs support this graph-scope assessment; no refreshed inventory counts are adopted.
- Licensed originals and all three user-designated local-only papers remain local. No shared publication or canonical review save is claimed.
- Actual graph history, maintained generation and acceptance remain pending. No full-goal completion is asserted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T185437Z-subsurface-wall-biofilm-hydrogen
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cave wall biofilm: a scoped hydrogen-addition response'
started_at: '2026-12-13T18:48:35Z'
finished_at: '2026-12-13T18:54:37.932251Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate reading of the entire current and projected record,
    exact native rows, primary assay evidence and corrected treatment-mean calculations;
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
source:
  git_revision: b3f864663fa642b5674254f975d347067f26fc9b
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
    sha256: c04635c398dc69d22df53cae08dd7fa65a5cce3af731e903e1da41662d65ce8f
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e6ad7ece34950c5a3a60aa520e96ba82333f5d3261b37d0825dc925efc20ebe8
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 4eb60adfe7c6585d3110711d1282d7186a25a5fb7a53fafc7425488a0c5f71e3
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: e3a04764e2e480102ba0071d5b7b97a35953c5deeb4b1b6e910c6fc835be3257
    role: context
  - path: curation/term_requests.tsv
    sha256: 85f19cbe8b601e97e82b2494a717e041199067fcb93c7a4b693456ce2e1553c5
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/biofilm__cc6fe05a.yaml
    sha256: 79267bbdfe7511475a0bc65a4293e15ba10019c24cf637ff267041a7d4640ff2
    role: context
  - path: data/habitats/terrestrial/biofilm__a2e7867f.yaml
    sha256: e3fccdfdba54b62f6bc866cf2f6c7a89e711f32eedcda83d1faa564403f2c4a2
    role: context
  - path: data/habitats/terrestrial/cave_wall.yaml
    sha256: 95c9508c63304e508c15501c6a6a26de4ef33be698b35a119961470bb911a89d
    role: context
  - path: data/habitats/terrestrial/wall_biofilm.yaml
    sha256: f25250fc1bf40f72f12159915d05196ec34c929d1b3ad26bab934f0782745d42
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
  - path: data/raw/gold_studies.tsv
    sha256: fa7aaa46f288d10c453bb723e6cf486cde646a003559414b5523cc3883a84c8c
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.ddacae4eef
  path: data/habitats/terrestrial/wall_biofilm.yaml
  label: cave wall biofilm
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
    path: curation/causal_graphs/wall_biofilm.yaml
    role: Maintained target input
summary: The maintained definition identifies a biofilm on a cave wall and already
  retains the broader biofilm parent. A private graph adds the experimentally supported
  increase in mean radiocarbon incorporation under elevated hydrogen for Harman 1
  wall biofilm. Application remains pending.
scope:
  description: One existing GOLD wall-biofilm record and one laboratory response.
  selection: habitatmech:GOLD.ddacae4eef from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ddacae4eef
  exclusions:
  - target: Sibling identity harmonization
    reason: The separately maintained GOLD.82116f395f record was read. Neither equivalence
      nor a necessary distinction is inferred from the different GOLD paths.
  - target: Full definition-frequency and source-specimen audit
    reason: The graph does not establish how often cave biofilms use a trophic pathway
      or identify a particular GOLD isolate as its mediator. The selected experiment
      is an Australian habitat example.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/wall_biofilm.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: Actual native check of current or private proposed data; log SHA256 ed7b97df6d78a72d62202e816c1ff1f93319163cf867a751403d363796cd8f91.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/subsurface-wall-biofilm-private/wall_biofilm-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: Actual native check of current or private proposed data; log SHA256 1fe93745550a6f6881e54f81802c6010bd71fc71e3bb391ec33df3f9026475bd.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/subsurface-wall-biofilm-private/projection-wall_biofilm-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: Actual native check of current or private proposed data; log SHA256 a85a5ede4795e911d4998ee4c86a5421d02011ff586f89da75a3ffd66a0424c9.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/refine_cave_biofilm_treatment_means.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: Only causal_graphs changes for this owner. All 3217 other complete concepts
    are unchanged.
- check_id: C5
  name: Maintained acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: Pending actual application, graph event, native history, forced canary,
    corpus regeneration, rendering, reproduction and fresh full QC.
- check_id: C6
  name: Applied ontology labels
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  summary: The frozen biofilm parent label was read; a fresh applied product check
    remains required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/wall_biofilm.yaml
  locator: Whole current record
  summary: Cave wall biofilm, source node5970, two ORGANISM assertions, UNGROUNDED/REVIEWED,
    biofilm parent only and no graph. Existing definition and history were read in
    full.
  snapshot_sha256: f25250fc1bf40f72f12159915d05196ec34c929d1b3ad26bab934f0782745d42
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/subsurface-wall-biofilm-private/exact-context.json
  locator: Decision1245; definition140; source-label exclusion58; PATHS2940; source
    path813; lookup679; triads827-829; four study rows
  summary: The ITEM decision and native definition use biofilm as genus with parent_mode
    REPLACE. Two organism assertions differ from eight BioSamples across four study
    summaries. Context/medium triads do not establish an exact identity. Hidden/ignored-inclusive
    search of the four named native review/history/graph/research trees found no exact
    owner, slug or path matches.
  snapshot_sha256: b72425a3d2959dda82ef5c385a2873064278ce778e37428f1cc6d86ac3101f1a
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-025-65209-w
  locator: Sampling, Figure5d caption and Results, complete 14CO2 assay Methods; original
    pages8,9,12,16
  summary: Harman 1 wall-derived biofilm was tested at 20 C for96 h in dark ambient
    and dark100 ppmv hydrogen conditions. Samples were pooled and measured in technical
    triplicates. Acid treatment removed unfixed tracer before scintillation measurement.
  snapshot_sha256: cda22c39ebb9baf6f60e28604ff150b7a0cc839e37cbe6135ed5f429e33fce6f
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-65209-w/MediaObjects/41467_2025_65209_MOESM9_ESM.xlsx
  locator: Supplementary Data7, sheet a, exact H1/Cave/Biofilm rows18-20, F/G columns
  summary: The mean of the three reported H2 measurements exceeds the Dark mean. The
    selected rows are biofilm, not the neighboring sediment samples. Technical indices
    are not treated as paired observations.
  snapshot_sha256: 25d6084b7996360d9d94d0a70a52de4edfb40a87b6c09b357492cb78df677b89
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E5
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-bay2025-treatment-means.json
  locator: Exact decimal means from original-derived cells
  summary: The treatment means are a directional descriptive comparison only. No paired
    test, biological-replicate significance, ambient flux or gross fixation estimate
    is inferred.
  snapshot_sha256: dbc813c3e181899b0d6d42f2bca34435cd0b2b36f3c9d978e2108e82a0c1a22d
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/subsurface-wall-biofilm-projection-proof-v2.json
  locator: Complete isolated projection and checks
  summary: One new graph has three nodes, one context link and one treatment-response
    edge. No input-table row or other record changes. Application is not yet performed.
  snapshot_sha256: 041d333703b3604c11548c26ae37e4ae108c09c8e46521de2d55e8ee17b869e6
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/subsurface-wall-biofilm-proposal-reading.json
  locator: Complete final v2 current/overlay/projection/diff and logs
  summary: Whole-output reading confirms the definition, parent, counts, source labels
    and native status remain unchanged.
  snapshot_sha256: 2777397d8ba62e5cfabfc4b5d8f1a2eab2a4a6445d206787d2c37c256e1155a1
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
- evidence_id: E8
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-bay2025-source-reading-v2.json
  locator: Shared Bay2025 assay and rights assessment; its source-parent discussion
    concerns the separate sibling owner
  summary: Reuse the validated local original, selected figures and Data7a. Only the
    assay evidence applies to this graph. The sibling-specific hierarchy correction
    is not applied here. The CC-BY-NC-ND original remains local and is not reported
    shared.
  snapshot_sha256: 1e6cf9809262689f54ef4aa0d023974e6fbae41134409fcb2dc5140a5150889c
  accessed_at: '2026-12-13T18:54:37.932251Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Wall-biofilm concept and broader parent
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  evidence_ids:
  - E1
  - E2
  summary: The definition identifies a microbial biofilm on a cave surface, not the
    supporting rock or entire cave. Retain the independent ENVO:00002034 parent and
    existing source identity. Sibling harmonization is outside this partial graph
    assessment.
- assessment_id: A2
  area: graph
  topic: Scoped experimental treatment response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  evidence_ids:
  - E3
  - E4
  - E5
  - E6
  summary: Elevated hydrogen increased mean reported tracer incorporation in pooled
    Harman 1 wall biofilm. The graph separates context from response and asserts no
    paired samples, taxon-specific mediator or ambient net carbon fixation.
- assessment_id: A3
  area: provenance
  topic: Existing inputs and scientific status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  evidence_ids:
  - E1
  - E2
  - E6
  - E7
  - E8
  summary: The existing ITEM decision produces UNGROUNDED/REVIEWED. No new status
    is assigned. Preserve the two ORGANISM assertions separately from the eight BioSamples/four
    study summaries; inherit no characteristic taxa or parameter bands.
- assessment_id: A4
  area: completeness
  topic: Supported graph remains unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  evidence_ids:
  - E6
  - E7
  summary: The validated graph is private. Its missing maintained representation remains
    an open minor finding until actual application and fresh acceptance.
findings:
- finding_id: F1
  issue_key: subsurface-cave-wall-biofilm-hydrogen-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported wall-biofilm assay is not maintained
  description: The record has no graph; the scoped hydrogen-response proposal is private
    and has not been applied.
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wall_biofilm.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: This is an optional graph-completeness gap, not a confirmed
    identity or parent error.
actions:
- action_id: R1
  description: Apply the scoped wall-biofilm graph after the preceding cohort is accepted.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.ddacae4eef
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/wall_biofilm.yaml
    role: Maintained target input
  generator: Native overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - After terminal fixed53 QC audit, correction and acceptance, refresh the exact
    source capture and preserve approved review provenance; save the partial native
    review through the governed helper.
  - Apply only the reviewed overlay, with one actual graph event and one native CREATE
    history recording evidence, local source status and actual checks.
  - Validate overlays, preview seeding, force and inspect the canary, regenerate the
    full corpus and rendered products, and inspect the complete diff.
  - Pass strict validation, reproduction, evidence and ontology-label checks, and
    fresh full QC. Save an applied follow-up before resolving F1.
limitations:
- Same-agent partial review, not independent peer review or exhaustive mechanism coverage.
- The Australian assay is a habitat example. It does not establish a response or molecular
  mediator for particular GOLD specimens.
- Technical triplicates of pooled material do not establish pairing or independent
  biological replication. Raw killed-control counts and exact blank subtraction were
  not inspected.
- Tracer incorporation under elevated hydrogen is not an ambient net or gross carbon-fixation
  rate. Other supplementary sheets, raw sequencing and source-data archives were not
  independently assessed.
- The frequency qualifier in the retained definition was not newly quantified. Existing
  Jones2010 and Jones2023 citations do not supply the selected experimental edge;
  Jones2023 native HTML was rejected as an interstitial.
- The two maintained wall-biofilm source concepts may merit harmonization. This review
  establishes neither their equivalence nor a reason to split them.
- The optional current GOLD export selection is still being read separately. Frozen
  native inputs support this graph-scope assessment; no refreshed inventory counts
  are adopted.
- Licensed originals and all three user-designated local-only papers remain local.
  No shared publication or canonical review save is claimed.
- Actual graph history, maintained generation and acceptance remain pending. No full-goal
  completion is asserted.
links:
- .temp/soil-causal-20261210/subsurface-wall-biofilm-projection-proof-v2.json
- .temp/soil-causal-20261210/subsurface-wall-biofilm-proposal-reading.json
- https://www.nature.com/articles/s41467-025-65209-w
```
