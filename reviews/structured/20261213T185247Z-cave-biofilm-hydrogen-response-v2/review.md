# Cave-surface biofilm: hierarchy and hydrogen-addition response

- Review: 20261213T185247Z-cave-biofilm-hydrogen-response-v2
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-13T18:23:54Z
- Finished UTC: 2026-12-13T18:52:47.116786Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The GOLD source denotes biofilm on cave surfaces. Its cave-wall superclass is a context error. A private projection removes that one contribution and adds a scoped hydrogen-stimulated radiocarbon-incorporation graph supported by Harman 1 biofilm experiments. Maintained application remains pending.

## Scope And Provenance

One exact GOLD cave-wall biofilm owner, its parent contribution, and one scoped experiment.

Selection: habitatmech:GOLD.82116f395f from the expanded terrestrial graphless ledger.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b3f864663fa642b5674254f975d347067f26fc9b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.82116f395f | data/habitats/terrestrial/biofilm__a2e7867f.yaml | generated | Biofilm |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| current-strict | passed | True | habitatmech:GOLD.82116f395f | Actual native validation of the current record or private proposal; log SHA256 f45e4cdf05fb103f202f526c82dfc222d3537df46d688945dc02e95a541e470d. |
| overlay | passed | True | habitatmech:GOLD.82116f395f | Actual native validation of the current record or private proposal; log SHA256 caca04e4472c76df7b405a6c6a364b25dfa4c1a4715f717943a5f5a5e0022236. |
| projection-strict | passed | True | habitatmech:GOLD.82116f395f | Actual native validation of the current record or private proposal; log SHA256 26bc7e2936a6b57edb2870f0f516e19fb3330251bce7929fed94647ec194bbcd. |
| Complete-corpus private isolation | passed | True | habitatmech:GOLD.82116f395f | Only target graph, source-parent history and parent list change; all 3217 other complete concepts are unchanged. Treatment-mean wording removes the prior implication of paired technical aliquots. Both refined overlays were projected separately; all unrelated concepts remain unchanged. |
| Maintained generation and acceptance | unavailable | True | habitatmech:GOLD.82116f395f | The running check concerns the preceding fixed commit. This proposal requires actual overlay/event/history application, forced canary, full corpus generation, rendered products and fresh QC. |
| Applied ontology-label correspondence | unavailable | True | habitatmech:GOLD.82116f395f | Frozen labels and definitions were inspected; fresh product checks remain required after application. |

## Scientific And Domain Assessments

### Cave-surface biofilm source concept

identity: supported. Targets: habitatmech:GOLD.82116f395f.

The exact source path and selected specimens denote a microbial biofilm, distinct from its solid substrate and encompassing cave. Keep the source identity; sibling equivalence remains unassessed.

### GOLD location contribution incorrectly used as is-a

grounding: concern. Targets: habitatmech:GOLD.82116f395f.

ENVO:00002034 biofilm is broader. ENVO:00002144 cave wall is the supporting surface, not a broader class of biofilm. A single source-parent exclusion corrects this without a definition or grounding change.

### Hydrogen-addition response and assay scope

graph: supported. Targets: habitatmech:GOLD.82116f395f.

The private graph separates a habitat-context edge from the measured H2 treatment response. Technical triplicates from pooled material support a direction, without paired-sample inference, a biological-replicate significance claim or exclusive molecular mediator.

### Endpoint and transfer boundaries

evidence: supported. Targets: habitatmech:GOLD.82116f395f.

Tracer incorporation under elevated hydrogen is the selected response. Ambient net fixation, field growth, exact taxon/protein mediation and methane-to-matrix or iodine-protection chains are not established by this graph.

### Frozen counts, optional fields and status

provenance: supported. Targets: habitatmech:GOLD.82116f395f.

Keep the two ORGANISM assertions distinct from two BioSamples and study/triad summaries. No parent taxa, model strains or site-specific parameter bands are inherited. The projection remains NARROW/SEEDED; a graph and exclusion do not invent an ITEM review decision.

### Supported corrections remain unapplied

completeness: concern. Targets: habitatmech:GOLD.82116f395f.

One major hierarchy finding and one minor graph gap remain open until maintained application and fresh acceptance. No whole-corpus or exhaustive habitat mechanism completion is asserted.

## Findings

### F1: Cave wall is incorrectly a broader habitat

major / open / confirmed; issue key: cave-wall-biofilm-context-parent.

The maintained record treats its solid cave-wall substrate as a superclass. Correct only the exact GOLD source-path contribution.

### F2: Supported biofilm assay is not maintained

minor / open / confirmed; issue key: cave-wall-biofilm-hydrogen-graph-missing.

The controlled hydrogen response exists only in a private overlay.

## Recommended Actions And Acceptance Checks

### R1

Apply the scoped graph and exact source-parent correction after the preceding batch is accepted.

- After terminal fixed53 QC audit and repair, refresh exact source/review heads and retain approved review provenance; save the partial native review through the governed helper.
- Append only the inspected GOLD parent-exclusion row and new overlay; retain path, count units, generic biofilm parent and derived status.
- Append one actual graph event and two native history records for the overlay and parent-exclusion input. Record actual source access and local-only originals.
- Validate all overlays and strict record; run seed preview and forced canary, read it, then full generation and rendering. Inspect complete generated diff and unrelated-record preservation.
- Pass reproduction, evidence, ontology-label and fresh full QC gates. Save an applied follow-up at the reviewed commit before resolving F1/F2.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/biofilm__a2e7867f.yaml; Whole maintained record | supports | GOLD path 4643; two ORGANISM assertions, NARROW/SEEDED, two parents, no graph or definition. No parameter or characteristic-taxon assertions exist in this exact record. |
| E2 | .temp/soil-causal-20261210/cave-biofilm-private/exact-context.json; PATHS2248; path812; BioSample lookup894; triads809-811; frozen study1996; ontology rows7178/7234 | supports | The generic biofilm term is broader; cave wall denotes the solid supporting surface. Frozen source counts and MIxS roles remain separate. No matching decision, term-request or parent-exclusion row was found in the complete captured tables. |
| E3 | https://gold.jgi.doe.gov/download?mode=site_excel; Exact path 4643: Gb0186022, Gb0187789; Go0551753, Go0676222 and their linked projects/studies | supports | Read the complete selected daily-export derivative. BioSamples describe submerged cave-wall biofilm and ceiling snottites at Sulzbrunn; organism entries are separately counted. The daily export is identity evidence, not an inventory count refresh. |
| E4 | https://www.nature.com/articles/ismej2017146; Main Methods, Figure 1 and Table2; Discussion/Conclusions; complete supplementary Methods | supports | Source-linked cave biofilms occur on submerged walls, upper walls and ceiling. Reported methane uptake potential and proposed matrix/iodine mechanisms are not converted into treatment-response edges. |
| E5 | https://www.nature.com/articles/s41467-025-65209-w; Main Methods: sampling, ex situ assays and 14CO2 fixation; Figure 5d; PDF pages8,9,12,16 | supports | Harman 1 brown biofilm was collected from cave walls. Dark 100 ppmv H2 assays were compared with dark ambient-headspace assays after 96 h at 20 C. Original figure/methods/license pages were inspected. |
| E6 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-65209-w/MediaObjects/41467_2025_65209_MOESM9_ESM.xlsx; Supplementary Data 7, sheet a: whole populated sheet; selected rows 18-20, F/G columns | supports | The H1/Cave/Biofilm rows have higher mean tracer incorporation under H2 than Dark. Technical indices do not establish paired samples. This distinguishes the biofilm from sediment rows. No significance or biological replication is invented. |
| E7 | .temp/soil-causal-20261210/cave-biofilm-bay2025-source-reading-v2.json; Original source hashes, endpoint scope, rights and exclusions | supports | The endpoint is reported acid-resistant 14C incorporation. Native carbon dilution precludes interpreting it as ambient net fixation. Raw killed-control counts are not in Data 7a. Australian responses are not assigned to German specimens or exact GOLD isolates. |
| E8 | .temp/soil-causal-20261210/cave-biofilm-bay2025-projection-proof-v2.json; Native checks, exact append-only parent row and complete-corpus comparison | supports | One new private graph, one parent-exclusion row and unchanged unrelated corpus. No maintained application, actual graph event, history record or canonical scientific save occurred. |
| E9 | .temp/soil-causal-20261210/cave-biofilm-proposal-reading-v2.json; Whole current/projected record, overlay, diff and three check logs | supports | Read the full proposed result separately. The only removed parent is the location contribution; independent ENVO:00002034 remains. Graph context is distinct from its one causal response. |
| E10 | .temp/soil-causal-20261210/cave-biofilm-access-progress-20261213T1839.json; Source transport receipts and bounded searches | supports | Jones2023 native response was an HTML interstitial and rejected. Pfendler2017 HAL deposit provides metadata but explicitly no deposited file. Neither supports a selected edge. Selected Bay2025 and Karwautz originals stay local; no sharing is claimed. |

## Limits And Additional Notes

- Same-agent partial assessment, not independent peer review or exhaustive cave mechanism coverage.
- The sibling cave wall biofilm source concept has not been fully harmonized. No equivalence, split, merge or new definition is inferred from similar labels.
- Harman 1 Australian biofilm is a scoped habitat example, not a response measured in the German Sulzbrunn specimens or either GOLD isolate.
- The selected response uses technical replicates of pooled material at elevated hydrogen. Raw killed-control counts, gross fixation and ambient net flux are not supplied by the inspected sheet.
- Main source claims and original Figure 5 were inspected. Other Bay2025 supplementary sheets/figures, peer review, source archive and raw sequences were not independently assessed.
- Karwautz2018 main and complete supplementary Methods were read; methane incubation comparators were not described there. Matrix electron-sink, iodine protection and genomic metabolism hypotheses are not selected as causal edges.
- Pfendler2017 full text remains unavailable after library/native access and HAL metadata inspection; no UV-C efficacy edge is inferred from its abstract. Invalid Jones2023 HTML was rejected.
- Current originals are kept private. Acquisition is not shared publication. The three user-designated local-only sources remain local.
- Full acceptance and canonical persistence await the frozen preceding cohort QC and correction. The proposal preserves current NARROW/SEEDED derivation and is not a scientific-status promotion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T185247Z-cave-biofilm-hydrogen-response-v2
kind: record
repository: CultureBotAI/HabitatMech
title: 'Cave-surface biofilm: hierarchy and hydrogen-addition response'
started_at: '2026-12-13T18:23:54Z'
finished_at: '2026-12-13T18:52:47.116786Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate reading of whole current/projected record, exact source
    rows, primary publications, selected original PDF pages and disaggregated workbook
    cells; no independent peer review.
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
    role: target
  - path: data/habitats/terrestrial/cave_wall.yaml
    sha256: 95c9508c63304e508c15501c6a6a26de4ef33be698b35a119961470bb911a89d
    role: context
  - path: data/habitats/terrestrial/wall_biofilm.yaml
    sha256: f25250fc1bf40f72f12159915d05196ec34c929d1b3ad26bab934f0782745d42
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
- target_id: habitatmech:GOLD.82116f395f
  path: data/habitats/terrestrial/biofilm__a2e7867f.yaml
  label: Biofilm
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
    path: curation/causal_graphs/biofilm__a2e7867f.yaml
    role: Maintained target input
summary: The GOLD source denotes biofilm on cave surfaces. Its cave-wall superclass
  is a context error. A private projection removes that one contribution and adds
  a scoped hydrogen-stimulated radiocarbon-incorporation graph supported by Harman
  1 biofilm experiments. Maintained application remains pending.
scope:
  description: One exact GOLD cave-wall biofilm owner, its parent contribution, and
    one scoped experiment.
  selection: habitatmech:GOLD.82116f395f from the expanded terrestrial graphless ledger.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.82116f395f
  exclusions:
  - target: Sibling GOLD.ddacae4eef identity merge
    reason: The sibling record was read as context, but full source-specimen equivalence
      has not been established. No merge or artificial distinction is asserted.
  - target: Global cave mechanisms or exact Sulzbrunn assay response
    reason: The selected controlled treatment used Australian Harman 1 wall biofilm;
      German source-linked specimens were not assayed in it.
checks:
- check_id: C1
  name: current-strict
  command: just validate-strict data/habitats/terrestrial/biofilm__a2e7867f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: Actual native validation of the current record or private proposal; log
    SHA256 f45e4cdf05fb103f202f526c82dfc222d3537df46d688945dc02e95a541e470d.
- check_id: C2
  name: overlay
  command: just validate-causal .temp/soil-causal-20261210/cave-biofilm-private/biofilm__a2e7867f-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: Actual native validation of the current record or private proposal; log
    SHA256 caca04e4472c76df7b405a6c6a364b25dfa4c1a4715f717943a5f5a5e0022236.
- check_id: C3
  name: projection-strict
  command: just validate-strict .temp/soil-causal-20261210/cave-biofilm-private/projection-biofilm__a2e7867f-v2.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: Actual native validation of the current record or private proposal; log
    SHA256 26bc7e2936a6b57edb2870f0f516e19fb3330251bce7929fed94647ec194bbcd.
- check_id: C4
  name: Complete-corpus private isolation
  command: uv run python .temp/soil-causal-20261210/refine_cave_biofilm_treatment_means.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: Only target graph, source-parent history and parent list change; all 3217
    other complete concepts are unchanged. Treatment-mean wording removes the prior
    implication of paired technical aliquots. Both refined overlays were projected
    separately; all unrelated concepts remain unchanged.
- check_id: C5
  name: Maintained generation and acceptance
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: The running check concerns the preceding fixed commit. This proposal requires
    actual overlay/event/history application, forced canary, full corpus generation,
    rendered products and fresh QC.
- check_id: C6
  name: Applied ontology-label correspondence
  command: just validate-products
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.82116f395f
  summary: Frozen labels and definitions were inspected; fresh product checks remain
    required after application.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/biofilm__a2e7867f.yaml
  locator: Whole maintained record
  summary: GOLD path 4643; two ORGANISM assertions, NARROW/SEEDED, two parents, no
    graph or definition. No parameter or characteristic-taxon assertions exist in
    this exact record.
  snapshot_sha256: e3fccdfdba54b62f6bc866cf2f6c7a89e711f32eedcda83d1faa564403f2c4a2
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-private/exact-context.json
  locator: PATHS2248; path812; BioSample lookup894; triads809-811; frozen study1996;
    ontology rows7178/7234
  summary: The generic biofilm term is broader; cave wall denotes the solid supporting
    surface. Frozen source counts and MIxS roles remain separate. No matching decision,
    term-request or parent-exclusion row was found in the complete captured tables.
  snapshot_sha256: 8652ab7e342d99a33901fa63d3647e605fad2bd8250b837309bc1a1d07087808
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E3
  kind: primary_source
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: 'Exact path 4643: Gb0186022, Gb0187789; Go0551753, Go0676222 and their
    linked projects/studies'
  summary: Read the complete selected daily-export derivative. BioSamples describe
    submerged cave-wall biofilm and ceiling snottites at Sulzbrunn; organism entries
    are separately counted. The daily export is identity evidence, not an inventory
    count refresh.
  snapshot_sha256: 2aad593f3d47687db839940e1449f6faa3f15cd5b3df18bda84a7b6a2621ca64
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://www.nature.com/articles/ismej2017146
  locator: Main Methods, Figure 1 and Table2; Discussion/Conclusions; complete supplementary
    Methods
  summary: Source-linked cave biofilms occur on submerged walls, upper walls and ceiling.
    Reported methane uptake potential and proposed matrix/iodine mechanisms are not
    converted into treatment-response edges.
  snapshot_sha256: cebbb132366218b4e245db7fecf80110983556fe534b33e52ec8ac97966b196c
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E5
  kind: primary_source
  reference: https://www.nature.com/articles/s41467-025-65209-w
  locator: 'Main Methods: sampling, ex situ assays and 14CO2 fixation; Figure 5d;
    PDF pages8,9,12,16'
  summary: Harman 1 brown biofilm was collected from cave walls. Dark 100 ppmv H2
    assays were compared with dark ambient-headspace assays after 96 h at 20 C. Original
    figure/methods/license pages were inspected.
  snapshot_sha256: cda22c39ebb9baf6f60e28604ff150b7a0cc839e37cbe6135ed5f429e33fce6f
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E6
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-65209-w/MediaObjects/41467_2025_65209_MOESM9_ESM.xlsx
  locator: 'Supplementary Data 7, sheet a: whole populated sheet; selected rows 18-20,
    F/G columns'
  summary: The H1/Cave/Biofilm rows have higher mean tracer incorporation under H2
    than Dark. Technical indices do not establish paired samples. This distinguishes
    the biofilm from sediment rows. No significance or biological replication is invented.
  snapshot_sha256: 25d6084b7996360d9d94d0a70a52de4edfb40a87b6c09b357492cb78df677b89
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E7
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-bay2025-source-reading-v2.json
  locator: Original source hashes, endpoint scope, rights and exclusions
  summary: The endpoint is reported acid-resistant 14C incorporation. Native carbon
    dilution precludes interpreting it as ambient net fixation. Raw killed-control
    counts are not in Data 7a. Australian responses are not assigned to German specimens
    or exact GOLD isolates.
  snapshot_sha256: 1e6cf9809262689f54ef4aa0d023974e6fbae41134409fcb2dc5140a5150889c
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/cave-biofilm-bay2025-projection-proof-v2.json
  locator: Native checks, exact append-only parent row and complete-corpus comparison
  summary: One new private graph, one parent-exclusion row and unchanged unrelated
    corpus. No maintained application, actual graph event, history record or canonical
    scientific save occurred.
  snapshot_sha256: b11355630e5641b41bb7f2c2a05c6f6ccfad22b4b15d266ea96f6a3504483fd4
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E9
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-proposal-reading-v2.json
  locator: Whole current/projected record, overlay, diff and three check logs
  summary: Read the full proposed result separately. The only removed parent is the
    location contribution; independent ENVO:00002034 remains. Graph context is distinct
    from its one causal response.
  snapshot_sha256: 5a147be475c8e398dd1747be35cf9ce16bc870c22b0f91c7f4fd11bbe1ccf61b
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
- evidence_id: E10
  kind: record_content
  reference: .temp/soil-causal-20261210/cave-biofilm-access-progress-20261213T1839.json
  locator: Source transport receipts and bounded searches
  summary: Jones2023 native response was an HTML interstitial and rejected. Pfendler2017
    HAL deposit provides metadata but explicitly no deposited file. Neither supports
    a selected edge. Selected Bay2025 and Karwautz originals stay local; no sharing
    is claimed.
  snapshot_sha256: 93b417de7f27324afe0c81627aa6fa2c8333d19953278db9e32535928e4d6ee2
  accessed_at: '2026-12-13T18:52:47.116786Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Cave-surface biofilm source concept
  outcome: supported
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  summary: The exact source path and selected specimens denote a microbial biofilm,
    distinct from its solid substrate and encompassing cave. Keep the source identity;
    sibling equivalence remains unassessed.
- assessment_id: A2
  area: grounding
  topic: GOLD location contribution incorrectly used as is-a
  outcome: concern
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E1
  - E2
  - E4
  - E8
  summary: ENVO:00002034 biofilm is broader. ENVO:00002144 cave wall is the supporting
    surface, not a broader class of biofilm. A single source-parent exclusion corrects
    this without a definition or grounding change.
- assessment_id: A3
  area: graph
  topic: Hydrogen-addition response and assay scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E5
  - E6
  - E7
  - E8
  - E9
  summary: The private graph separates a habitat-context edge from the measured H2
    treatment response. Technical triplicates from pooled material support a direction,
    without paired-sample inference, a biological-replicate significance claim or
    exclusive molecular mediator.
- assessment_id: A4
  area: evidence
  topic: Endpoint and transfer boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E4
  - E5
  - E6
  - E7
  summary: Tracer incorporation under elevated hydrogen is the selected response.
    Ambient net fixation, field growth, exact taxon/protein mediation and methane-to-matrix
    or iodine-protection chains are not established by this graph.
- assessment_id: A5
  area: provenance
  topic: Frozen counts, optional fields and status
  outcome: supported
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E1
  - E2
  - E3
  - E8
  - E9
  summary: Keep the two ORGANISM assertions distinct from two BioSamples and study/triad
    summaries. No parent taxa, model strains or site-specific parameter bands are
    inherited. The projection remains NARROW/SEEDED; a graph and exclusion do not
    invent an ITEM review decision.
- assessment_id: A6
  area: completeness
  topic: Supported corrections remain unapplied
  outcome: concern
  target_ids:
  - habitatmech:GOLD.82116f395f
  evidence_ids:
  - E8
  - E9
  - E10
  summary: One major hierarchy finding and one minor graph gap remain open until maintained
    application and fresh acceptance. No whole-corpus or exhaustive habitat mechanism
    completion is asserted.
findings:
- finding_id: F1
  issue_key: cave-wall-biofilm-context-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Cave wall is incorrectly a broader habitat
  description: The maintained record treats its solid cave-wall substrate as a superclass.
    Correct only the exact GOLD source-path contribution.
  target_ids:
  - habitatmech:GOLD.82116f395f
  field_paths:
  - parent_habitats
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Wrong is-a is major; the scoped optional graph gap is minor.
    Private validation does not resolve maintained findings.
- finding_id: F2
  issue_key: cave-wall-biofilm-hydrogen-graph-missing
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Supported biofilm assay is not maintained
  description: The controlled hydrogen response exists only in a private overlay.
  target_ids:
  - habitatmech:GOLD.82116f395f
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E5
  - E6
  - E7
  - E8
  - E9
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__a2e7867f.yaml
    role: Maintained target input
  rule_id: docs/CURATION.md
  normalization_reason: Wrong is-a is major; the scoped optional graph gap is minor.
    Private validation does not resolve maintained findings.
actions:
- action_id: R1
  description: Apply the scoped graph and exact source-parent correction after the
    preceding batch is accepted.
  finding_ids:
  - F1
  - F2
  target_ids:
  - habitatmech:GOLD.82116f395f
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained target input
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/biofilm__a2e7867f.yaml
    role: Maintained target input
  generator: Native GOLD exclusion loader, overlay loader, seeder and write_validated_habitat
  acceptance_checks:
  - After terminal fixed53 QC audit and repair, refresh exact source/review heads
    and retain approved review provenance; save the partial native review through
    the governed helper.
  - Append only the inspected GOLD parent-exclusion row and new overlay; retain path,
    count units, generic biofilm parent and derived status.
  - Append one actual graph event and two native history records for the overlay and
    parent-exclusion input. Record actual source access and local-only originals.
  - Validate all overlays and strict record; run seed preview and forced canary, read
    it, then full generation and rendering. Inspect complete generated diff and unrelated-record
    preservation.
  - Pass reproduction, evidence, ontology-label and fresh full QC gates. Save an applied
    follow-up at the reviewed commit before resolving F1/F2.
limitations:
- Same-agent partial assessment, not independent peer review or exhaustive cave mechanism
  coverage.
- The sibling cave wall biofilm source concept has not been fully harmonized. No equivalence,
  split, merge or new definition is inferred from similar labels.
- Harman 1 Australian biofilm is a scoped habitat example, not a response measured
  in the German Sulzbrunn specimens or either GOLD isolate.
- The selected response uses technical replicates of pooled material at elevated hydrogen.
  Raw killed-control counts, gross fixation and ambient net flux are not supplied
  by the inspected sheet.
- Main source claims and original Figure 5 were inspected. Other Bay2025 supplementary
  sheets/figures, peer review, source archive and raw sequences were not independently
  assessed.
- Karwautz2018 main and complete supplementary Methods were read; methane incubation
  comparators were not described there. Matrix electron-sink, iodine protection and
  genomic metabolism hypotheses are not selected as causal edges.
- Pfendler2017 full text remains unavailable after library/native access and HAL metadata
  inspection; no UV-C efficacy edge is inferred from its abstract. Invalid Jones2023
  HTML was rejected.
- Current originals are kept private. Acquisition is not shared publication. The three
  user-designated local-only sources remain local.
- Full acceptance and canonical persistence await the frozen preceding cohort QC and
  correction. The proposal preserves current NARROW/SEEDED derivation and is not a
  scientific-status promotion.
links:
- .temp/soil-causal-20261210/cave-biofilm-bay2025-projection-proof-v2.json
- .temp/soil-causal-20261210/cave-biofilm-proposal-reading-v2.json
- https://www.nature.com/articles/s41467-025-65209-w
- https://www.nature.com/articles/ismej2017146
```
