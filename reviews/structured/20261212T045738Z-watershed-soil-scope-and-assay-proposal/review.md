# Watershed soil: supported catchment scope and bounded denitrification-assay proposal

- Review: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T04:41:00Z
- Finished UTC: 2026-12-12T04:57:38Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Propose correcting three authoritative rows to restore the source-supported catchment-soil meaning and adding one bounded Roley experiment graph. Complete native projection comparison preserves all 3,217 other concepts. The change is unapplied, and overlap with the separate drainage-basin soil owner remains unresolved.

## Scope And Provenance

One complete current owner and its full proposed native projection; three exact input-row edits and one causal overlay, with the neighboring catchment-soil record read only as boundary context.

Selection: One graphless owner in the frozen soil-related inventory.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.2b005cd432 | data/habitats/terrestrial/watershed_soil.yaml | generated | drainage divide soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current schema validation | passed | True | habitatmech:GOLD.2b005cd432 | Actual terminal exit 0. Structural validity does not establish habitat identity. |
| Current strict validation | passed | True | habitatmech:GOLD.2b005cd432 | Actual terminal exit 0. Structural validity does not establish habitat identity. |
| Captured source verification | passed | True | habitatmech:GOLD.2b005cd432 | Twenty captured inputs, exact selected rows and the resolved generated owner match commit 69588b4. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.2b005cd432 | The separate baseline run has no terminal result at assessment time. |
| Proposed schema validation | passed | True | habitatmech:GOLD.2b005cd432 | Actual exit 0 for the private candidate or native generated projection. |
| Proposed strict validation | passed | True | habitatmech:GOLD.2b005cd432 | Actual exit 0 for the private candidate or native generated projection. |
| Pinned private evidence-reference check | passed | True | habitatmech:GOLD.2b005cd432 | Two NO_QUOTE items, no errors. Primary-source inspection establishes scientific support; this check does not. |
| Complete native concept comparison | passed | True | habitatmech:GOLD.2b005cd432 | The native proof exited 0: exactly one owner changes among 3,218; all other 3,217 complete concepts remain unchanged. Three TSV rows change; all other table bytes remain identical. The validated writer generated the private projection. |

## Scientific And Domain Assessments

### Exact source identity

provenance: supported. Targets: habitatmech:GOLD.2b005cd432.

The GOLD source path and Gs0149986 are traceable to the inspected public dataset. The focal record is soil material, not the drainage-basin landform.

### Unsupported divide-only restriction

identity: concern. Targets: habitatmech:GOLD.2b005cd432.

The current definition takes a contextual ontology annotation as proof of habitat identity. The exact study and current metadata do not establish the narrower drainage-divide restriction.

### Boundary with drainage-basin soil

scope: unknown. Targets: habitatmech:GOLD.2b005cd432.

The proposed catchment definition overlaps the existing drainage-basin soil meaning. Both source-concept identifiers are retained transparently, without asserting distinct ecological types. A native equivalence reconciliation remains outside this bounded correction.

### Causal evidence depends on resolved habitat scope

graph: supported. Targets: habitatmech:GOLD.2b005cd432.

After the proposed scope correction, the original Shatto Ditch soil experiment supplies a legitimate catchment-soil instance. One treatment-context edge and one increased-denitrification edge preserve material, replication, assay and causal limitations. This is not an experiment on the East River GOLD samples.

### Authoritative input correction and whole-corpus isolation

ownership: supported. Targets: habitatmech:GOLD.2b005cd432.

The private proposal uses decisions, definitions and source-label exclusions plus the native causal overlay. The generated record was produced through write_validated_habitat; no maintained file was hand-edited.

## Findings

### F1: The exact study does not support the drainage-divide restriction

major / open / confirmed; issue key: gold-2b005cd432-unsupported-divide-restriction.

The retained definition and notes promote the older local ENVO annotation into a divide-only habitat identity. The inspected exact study describes a catchment-scale survey, and the current sample metadata do not identify a divide sampling position. This confirms an evidentiary overreach; it does not establish that every individual sample is off a divide. The reviewed private proposal replaces that restriction with a catchment-soil definition, but the finding remains open until the correction is applied and checked.

### F2: Causal graph selection awaits supported owner scope

minor / open / confirmed; issue key: gold-2b005cd432-owner-scope-and-causal-evidence-gap.

The current owner still lacks a graph. The private proposal now supplies a bounded experimental graph after correcting the habitat scope; application, actual history and complete applied gates remain pending.

### F3: The supported catchment meaning overlaps another retained source owner

minor / open / confirmed; issue key: gold-2b005cd432-catchment-soil-native-equivalence-gap.

The supported watershed-soil meaning overlaps habitatmech:GOLD.f3498a50c0 drainage-basin soil. The proposal explicitly preserves both source identifiers for provenance and does not claim they denote distinct habitat types. Native equivalence reconciliation remains unresolved; no fabricated narrower definition or unreviewed merge is used.

## Recommended Actions And Acceptance Checks

### A1

Apply the reviewed three-row catchment-soil correction after the baseline gate and saved proposal review.

- Splice only the reviewed owner rows into the current decisions, definitions and label-exclusion tables; preserve unrelated pending edits and blank-line structure.
- Keep original GOLD annotations, stable source identifier, source attestation and soil parent.
- Retain the explicit semantic-overlap limitation instead of asserting a divide-only distinction.
- Append three actual session histories, force and inspect the full canary, and pass applicable corpus and site gates.

### A2

Apply the reviewed Roley assay graph together with the supported scope correction.

- Preserve the reviewed three nodes and two evidence-backed edges with their narrow assay interpretation.
- Append the actual native graph event and one session history; do not claim East River experimental provenance.
- Regenerate and inspect the full owner and all affected products, then run applicable validation and full QC.

### A3

Resolve the overlapping watershed-soil and drainage-basin-soil source identities through a separately reviewed native equivalence path.

- Review both exact source concepts and retain their original attestations, identifiers and lineage until a supported transition is available.
- Do not ground soil material to the drainage-basin or divide landform and do not invent a narrower meaning to avoid duplication.
- Use the native validated transition, retirement and redirect machinery if an equivalence change is implemented; preserve review provenance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/watershed_soil.yaml; Whole owner; exact decisions, definition, label-exclusion, PATHS and GOLD source rows | context_only | The current definition restricts the material to drainage divides. The native study table resolves the exact Watershed path to Gs0149986. The older frozen source tables retain 250 BioSamples and 246 complete triads, with local ENVO:00000292. |
| E2 | https://doi.org/10.15485/2587101; ESS-DIVE revision ess-dive-67162e9ab90f7e7-20260309T160128985; complete description, spatial coverage, methods and exact study identifier | partial | The dataset explicitly identifies Gs0149986 and a 250-metagenome subset of a multi-location topsoil survey across the East River headwater catchment. It does not establish a divide-only sampling domain. |
| E3 | https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-31a143f591bfa66-20250607T012148872; Original 250-row sample CSV; complete identity/context/depth field distributions; first five exact identity and location rows | partial | All 250 distinct samples have mountain context, bulk-soil medium, Watershed ecosystem subtype and 0-0.05 m depth. Profile-position, slope and vegetation fields are empty throughout. The source does not independently establish drainage-divide provenance. |
| E4 | https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-bbe49e8deeff9fe-20250814T170109940; Original data dictionary entries for environmental context, medium, profile position, depth and source material identifier | context_only | The dictionary treats local context as vicinity and profile position as hillslope position. It does not define the Watershed subtype as a drainage divide. |
| E5 | https://doi.org/10.1111/2041-210X.13463; Original publisher HTML sections 2.1, 2.2.2, 2.2.3 and 3.2 | context_only | The campaign sampled across four watersheds and varied vegetation and elevation settings. The selection methods do not state a divide-only rule. The study-wide count differs from the dataset description and is not treated as an exact match of every sample. |
| E6 | data/raw/ontology_terms.tsv; Exact ENVO:00001998, 00000292, 00000291, 00000081 and 00005802 rows | context_only | The frozen ENVO:00000292 definition denotes a divide although its label is watershed. This establishes the term meaning, not whether the study samples occupy that landform. |
| E7 | data/habitats/terrestrial/drainage_basin_soil.yaml; Whole neighboring record and maintained overlay, read only as boundary context | context_only | A distinct minted owner already denotes catchment soil and has a scoped experiment. The generated neighbor is not independent evidence for the focal owner. The Roley original was separately re-inspected before preparing the catchment-soil graph. |
| E8 | https://github.com/CultureBotAI/HabitatMech/issues/2427; Complete closed issue body | context_only | The earlier finding used the local ENVO annotation to separate the two source paths. The newly inspected exact study evidence requires reassessing that narrowing; the old issue is not rewritten. |
| E9 | https://doi.org/10.1029/2012JG001950; Original Methods 2.1-2.2 and 2.4, Table 1, Results 3.2 paragraph 39 and Figure 4a; figure visually re-inspected | supports | In one agricultural catchment, surface-water addition increased acetylene-block denitrification in constructed floodplain-soil assays relative to Dry at both base-flow dates. Five site composites, each pooling 15 cores, supplied treatments. Stream water bundles factors; no nitrate-only mediator or field flux is inferred. This is a different study from East River and is already represented in neighboring graphs, not independent replication. |
| E10 | .temp/soil-causal-20261210/watershed-scope-roley-proof-v3.json; Three exact before/after rows and complete generated owner; whole-concept comparison | supports | The proposal changes label, definition, generated input history and adds one graph. Identifier, path, soil parent, source attestations, category and native statuses remain unchanged. All other complete concepts and unrelated table bytes are preserved. |
| E11 | https://doi.org/10.15485/2587101; Three actual literature import terminal receipts and verified objects | context_only | The selected metadata, sample CSV and dictionary were durably imported with exit 2. All Drive publication attempts remain pending; the raw contact-bearing metadata and Roley PDF remain private. |

## Limits And Additional Notes

- Assessment is historical to commit 69588b4. Full QC is still active, so this private review is unsaved and completion is partial.
- All twenty input hashes and exact selected rows are captured. The entire focal record and neighboring record/overlay were read; the neighbor was not re-reviewed for scientific sign-off.
- Searches for the focal identifier, exact label and slug in curation/causal_graphs and reviews/structured included hidden and ignored files and found no matching overlay or saved review.
- The original per-BioSample GOLD export was unavailable in the explicitly searched local raw-data and session scopes, including ignored files. No global absence or exact sample-by-sample crosswalk is asserted.
- The public sample table is a newer source version. Its 250 samples and the older 246 complete triads must not be silently treated as equivalent observation sets.
- Selected source metadata, all-row field distributions, relevant dictionary entries and five exact sample rows were read. No exhaustive chemistry-data, genome, terrain-map or Chadwick figure/supplement audit is claimed; the separately specified Roley original figure was visually inspected.
- Current bulk-soil and mountain annotations are contextual evidence, not a proposed ontology identity grounding. Some individual samples could lie on a divide.
- No paid CBORG calls were made; the prior allocation is exhausted. User-directed local-only papers remain local.
- The three selected CC BY 4.0 dataset artifacts are durably local; Drive publication remains pending. Roley (2012) stays local under explicit user direction.
- The whole corrected projection and all three exact input changes were read. The private proof wrote no actual graph event or maintained session history; four actual histories are required on application.
- The first two private TSV splice attempts failed isolation assertions before any maintained mutation; the accepted v3 proof matches the physical identifier row, preserves short-row width and proves all unrelated bytes unchanged.
- The current findings F1 and F2 remain open because this is a reviewed proposal, not an applied correction. F3 remains open even if the bounded proposal is applied.
- Issue #2488 is open with its exact body verified. This chosen proposal supersedes the earlier unsaved scope-only draft; no saved observation was overwritten and no prior-finding disposition is claimed.
- The Roley assay is the same experiment used by existing catchment, floodplain and riparian graphs. Reuse represents another retained source-concept owner, not independent confirmation or evidence for every catchment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T045738Z-watershed-soil-scope-and-assay-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'Watershed soil: supported catchment scope and bounded denitrification-assay
  proposal'
started_at: '2026-12-12T04:41:00Z'
finished_at: '2026-12-12T04:57:38Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent review of the whole owner, exact native
    source rows and original dataset evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Propose correcting three authoritative rows to restore the source-supported
  catchment-soil meaning and adding one bounded Roley experiment graph. Complete native
  projection comparison preserves all 3,217 other concepts. The change is unapplied,
  and overlap with the separate drainage-basin soil owner remains unresolved.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/causal_graphs/drainage_basin_soil.yaml
    sha256: ec1b62d38a8e2422a7f6de3b0a87c6f87949c90a86857abcbbe71f49c521686c
    role: context
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/drainage_basin_soil.yaml
    sha256: 2ecb0899a5b807d322e7abd3d6070725eefbf123d0fb197f3d42a7474e33d798
    role: context
  - path: data/habitats/terrestrial/watershed_soil.yaml
    sha256: 4a9acc015be256cd9b57a72754d215929397999829856bad37da8de2cc9b3f15
    role: target
  - path: data/raw/GOLD_MANIFEST.yaml
    sha256: 99ec487ae02d512cfb75440685f927abe907effe52cb755feb095631e8841489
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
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
- target_id: habitatmech:GOLD.2b005cd432
  path: data/habitats/terrestrial/watershed_soil.yaml
  label: drainage divide soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_studies.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: One complete current owner and its full proposed native projection;
    three exact input-row edits and one causal overlay, with the neighboring catchment-soil
    record read only as boundary context.
  selection: One graphless owner in the frozen soil-related inventory.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.2b005cd432
  exclusions:
  - target: Other catchment, floodplain and mountain soil owners
    reason: No correction or scientific sign-off for neighboring records is made in
      this review.
checks:
- check_id: C1
  name: Current schema validation
  command: just validate data/habitats/terrestrial/watershed_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Actual terminal exit 0. Structural validity does not establish habitat
    identity.
- check_id: C2
  name: Current strict validation
  command: just validate-strict data/habitats/terrestrial/watershed_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Actual terminal exit 0. Structural validity does not establish habitat
    identity.
- check_id: C3
  name: Captured source verification
  command: Native inspect and assert_current_source against committed input bytes
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Twenty captured inputs, exact selected rows and the resolved generated
    owner match commit 69588b4.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: The separate baseline run has no terminal result at assessment time.
- check_id: C5
  name: Proposed schema validation
  command: just validate-causal .temp/soil-causal-20261210/watershed-soil-roley2012-candidate.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Actual exit 0 for the private candidate or native generated projection.
- check_id: C6
  name: Proposed strict validation
  command: just validate-strict .temp/soil-causal-20261210/watershed-scope-roley-proof-v3/watershed_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Actual exit 0 for the private candidate or native generated projection.
- check_id: C7
  name: Pinned private evidence-reference check
  command: Pinned kg-microbe-evidence validator against the private projection, without
    exception waivers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: Two NO_QUOTE items, no errors. Primary-source inspection establishes scientific
    support; this check does not.
- check_id: C8
  name: Complete native concept comparison
  command: uv run python .temp/soil-causal-20261210/prove_watershed_scope_and_roley_graph_v3.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.2b005cd432
  summary: 'The native proof exited 0: exactly one owner changes among 3,218; all
    other 3,217 complete concepts remain unchanged. Three TSV rows change; all other
    table bytes remain identical. The validated writer generated the private projection.'
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/watershed_soil.yaml
  locator: Whole owner; exact decisions, definition, label-exclusion, PATHS and GOLD
    source rows
  summary: The current definition restricts the material to drainage divides. The
    native study table resolves the exact Watershed path to Gs0149986. The older frozen
    source tables retain 250 BioSamples and 246 complete triads, with local ENVO:00000292.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
  snapshot_sha256: a97c04688ac0ba1be19b481e65eb7aa81c1a60999c6192126531e716f6c6fc21
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.15485/2587101
  locator: ESS-DIVE revision ess-dive-67162e9ab90f7e7-20260309T160128985; complete
    description, spatial coverage, methods and exact study identifier
  summary: The dataset explicitly identifies Gs0149986 and a 250-metagenome subset
    of a multi-location topsoil survey across the East River headwater catchment.
    It does not establish a divide-only sampling domain.
  accessed_at: '2026-12-12T04:51:18Z'
  support: partial
  snapshot_sha256: b7428ac5bcc84ba6e17ffdce518a43a9cb9df95c64cac3a4709505fd5d09c00e
- evidence_id: E3
  kind: primary_source
  reference: https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-31a143f591bfa66-20250607T012148872
  locator: Original 250-row sample CSV; complete identity/context/depth field distributions;
    first five exact identity and location rows
  summary: All 250 distinct samples have mountain context, bulk-soil medium, Watershed
    ecosystem subtype and 0-0.05 m depth. Profile-position, slope and vegetation fields
    are empty throughout. The source does not independently establish drainage-divide
    provenance.
  accessed_at: '2026-12-12T04:51:18Z'
  support: partial
  snapshot_sha256: 0014ff4c2e5e531423259a9addff02814793f63a35f54ef9dc724565df93dbf8
- evidence_id: E4
  kind: primary_source
  reference: https://data.ess-dive.lbl.gov/catalog/d1/mn/v2/object/ess-dive-bbe49e8deeff9fe-20250814T170109940
  locator: Original data dictionary entries for environmental context, medium, profile
    position, depth and source material identifier
  summary: The dictionary treats local context as vicinity and profile position as
    hillslope position. It does not define the Watershed subtype as a drainage divide.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
  snapshot_sha256: a8ee4e288ecffae623d2c347142693d888b872df19bbaabc6cf9098bf2a477e5
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/2041-210X.13463
  locator: Original publisher HTML sections 2.1, 2.2.2, 2.2.3 and 3.2
  summary: The campaign sampled across four watersheds and varied vegetation and elevation
    settings. The selection methods do not state a divide-only rule. The study-wide
    count differs from the dataset description and is not treated as an exact match
    of every sample.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
- evidence_id: E6
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: Exact ENVO:00001998, 00000292, 00000291, 00000081 and 00005802 rows
  summary: The frozen ENVO:00000292 definition denotes a divide although its label
    is watershed. This establishes the term meaning, not whether the study samples
    occupy that landform.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
- evidence_id: E7
  kind: record_content
  reference: data/habitats/terrestrial/drainage_basin_soil.yaml
  locator: Whole neighboring record and maintained overlay, read only as boundary
    context
  summary: A distinct minted owner already denotes catchment soil and has a scoped
    experiment. The generated neighbor is not independent evidence for the focal owner.
    The Roley original was separately re-inspected before preparing the catchment-soil
    graph.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
- evidence_id: E8
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/2427
  locator: Complete closed issue body
  summary: The earlier finding used the local ENVO annotation to separate the two
    source paths. The newly inspected exact study evidence requires reassessing that
    narrowing; the old issue is not rewritten.
  accessed_at: '2026-12-12T04:51:18Z'
  support: context_only
- evidence_id: E9
  kind: primary_source
  reference: https://doi.org/10.1029/2012JG001950
  locator: Original Methods 2.1-2.2 and 2.4, Table 1, Results 3.2 paragraph 39 and
    Figure 4a; figure visually re-inspected
  summary: In one agricultural catchment, surface-water addition increased acetylene-block
    denitrification in constructed floodplain-soil assays relative to Dry at both
    base-flow dates. Five site composites, each pooling 15 cores, supplied treatments.
    Stream water bundles factors; no nitrate-only mediator or field flux is inferred.
    This is a different study from East River and is already represented in neighboring
    graphs, not independent replication.
  accessed_at: '2026-12-12T04:57:04Z'
  support: supports
  snapshot_sha256: 4ad47b2a8dc7fb33f10d0b8e190be95db1888410f2a6fbeaa8c1412caf57dc0d
- evidence_id: E10
  kind: validation
  reference: .temp/soil-causal-20261210/watershed-scope-roley-proof-v3.json
  locator: Three exact before/after rows and complete generated owner; whole-concept
    comparison
  summary: The proposal changes label, definition, generated input history and adds
    one graph. Identifier, path, soil parent, source attestations, category and native
    statuses remain unchanged. All other complete concepts and unrelated table bytes
    are preserved.
  accessed_at: '2026-12-12T04:57:04Z'
  support: supports
  snapshot_sha256: 1620aa1f734d92e6b30d50ff6f37ff216b586077303c78cf679b642f16e42e79
- evidence_id: E11
  kind: validation
  reference: https://doi.org/10.15485/2587101
  locator: Three actual literature import terminal receipts and verified objects
  summary: The selected metadata, sample CSV and dictionary were durably imported
    with exit 2. All Drive publication attempts remain pending; the raw contact-bearing
    metadata and Roley PDF remain private.
  accessed_at: '2026-12-12T04:57:04Z'
  support: context_only
  snapshot_sha256: c3a8c20fa87ee518e1111b64c4535abd8bba5e1141b81ba3603877a0771bba03
assessments:
- assessment_id: A1
  area: provenance
  topic: Exact source identity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The GOLD source path and Gs0149986 are traceable to the inspected public
    dataset. The focal record is soil material, not the drainage-basin landform.
- assessment_id: A2
  area: identity
  topic: Unsupported divide-only restriction
  outcome: concern
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E8
  summary: The current definition takes a contextual ontology annotation as proof
    of habitat identity. The exact study and current metadata do not establish the
    narrower drainage-divide restriction.
- assessment_id: A3
  area: scope
  topic: Boundary with drainage-basin soil
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E2
  - E7
  - E8
  summary: The proposed catchment definition overlaps the existing drainage-basin
    soil meaning. Both source-concept identifiers are retained transparently, without
    asserting distinct ecological types. A native equivalence reconciliation remains
    outside this bounded correction.
- assessment_id: A4
  area: graph
  topic: Causal evidence depends on resolved habitat scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E2
  - E3
  - E5
  - E9
  - E10
  summary: After the proposed scope correction, the original Shatto Ditch soil experiment
    supplies a legitimate catchment-soil instance. One treatment-context edge and
    one increased-denitrification edge preserve material, replication, assay and causal
    limitations. This is not an experiment on the East River GOLD samples.
- assessment_id: A5
  area: ownership
  topic: Authoritative input correction and whole-corpus isolation
  outcome: supported
  target_ids:
  - habitatmech:GOLD.2b005cd432
  evidence_ids:
  - E1
  - E10
  summary: The private proposal uses decisions, definitions and source-label exclusions
    plus the native causal overlay. The generated record was produced through write_validated_habitat;
    no maintained file was hand-edited.
findings:
- finding_id: F1
  issue_key: gold-2b005cd432-unsupported-divide-restriction
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: The exact study does not support the drainage-divide restriction
  description: The retained definition and notes promote the older local ENVO annotation
    into a divide-only habitat identity. The inspected exact study describes a catchment-scale
    survey, and the current sample metadata do not identify a divide sampling position.
    This confirms an evidentiary overreach; it does not establish that every individual
    sample is off a divide. The reviewed private proposal replaces that restriction
    with a catchment-soil definition, but the finding remains open until the correction
    is applied and checked.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - label
  - definition
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  - E6
  - E8
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  rule_id: AGENTS.md#Semantic invariants
  normalization_reason: Materially unsupported identity restriction; major rather
    than a proven wholesale wrong-sample assignment.
- finding_id: F2
  issue_key: gold-2b005cd432-owner-scope-and-causal-evidence-gap
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Causal graph selection awaits supported owner scope
  description: The current owner still lacks a graph. The private proposal now supplies
    a bounded experimental graph after correcting the habitat scope; application,
    actual history and complete applied gates remain pending.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E9
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Future causal overlay after owner scope is resolved
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: Goal-specific enrichment gap with a prerequisite identity
    correction.
- finding_id: F3
  issue_key: gold-2b005cd432-catchment-soil-native-equivalence-gap
  category: consistency
  severity: minor
  status: open
  certainty: confirmed
  title: The supported catchment meaning overlaps another retained source owner
  description: The supported watershed-soil meaning overlaps habitatmech:GOLD.f3498a50c0
    drainage-basin soil. The proposal explicitly preserves both source identifiers
    for provenance and does not claim they denote distinct habitat types. Native equivalence
    reconciliation remains unresolved; no fabricated narrower definition or unreviewed
    merge is used.
  target_ids:
  - habitatmech:GOLD.2b005cd432
  field_paths:
  - identifier
  - definition
  evidence_ids:
  - E2
  - E5
  - E7
  - E10
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  rule_id: docs/HARMONIZATION.md#Identity and merging
  normalization_reason: Explicit semantic duplication remaining after the bounded
    correction; no incorrect taxonomic or landform grounding is introduced.
actions:
- action_id: A1
  description: Apply the reviewed three-row catchment-soil correction after the baseline
    gate and saved proposal review.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  acceptance_checks:
  - Splice only the reviewed owner rows into the current decisions, definitions and
    label-exclusion tables; preserve unrelated pending edits and blank-line structure.
  - Keep original GOLD annotations, stable source identifier, source attestation and
    soil parent.
  - Retain the explicit semantic-overlap limitation instead of asserting a divide-only
    distinction.
  - Append three actual session histories, force and inspect the full canary, and
    pass applicable corpus and site gates.
- action_id: A2
  description: Apply the reviewed Roley assay graph together with the supported scope
    correction.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/watershed_soil.yaml
    role: Future causal overlay after owner scope is resolved
  depends_on:
  - A1
  acceptance_checks:
  - Preserve the reviewed three nodes and two evidence-backed edges with their narrow
    assay interpretation.
  - Append the actual native graph event and one session history; do not claim East
    River experimental provenance.
  - Regenerate and inspect the full owner and all affected products, then run applicable
    validation and full QC.
- action_id: A3
  description: Resolve the overlapping watershed-soil and drainage-basin-soil source
    identities through a separately reviewed native equivalence path.
  finding_ids:
  - F3
  target_ids:
  - habitatmech:GOLD.2b005cd432
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact source-concept row requiring a supported scope correction
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact source-concept row requiring a supported scope correction
  acceptance_checks:
  - Review both exact source concepts and retain their original attestations, identifiers
    and lineage until a supported transition is available.
  - Do not ground soil material to the drainage-basin or divide landform and do not
    invent a narrower meaning to avoid duplication.
  - Use the native validated transition, retirement and redirect machinery if an equivalence
    change is implemented; preserve review provenance.
limitations:
- Assessment is historical to commit 69588b4. Full QC is still active, so this private
  review is unsaved and completion is partial.
- All twenty input hashes and exact selected rows are captured. The entire focal record
  and neighboring record/overlay were read; the neighbor was not re-reviewed for scientific
  sign-off.
- Searches for the focal identifier, exact label and slug in curation/causal_graphs
  and reviews/structured included hidden and ignored files and found no matching overlay
  or saved review.
- The original per-BioSample GOLD export was unavailable in the explicitly searched
  local raw-data and session scopes, including ignored files. No global absence or
  exact sample-by-sample crosswalk is asserted.
- The public sample table is a newer source version. Its 250 samples and the older
  246 complete triads must not be silently treated as equivalent observation sets.
- Selected source metadata, all-row field distributions, relevant dictionary entries
  and five exact sample rows were read. No exhaustive chemistry-data, genome, terrain-map
  or Chadwick figure/supplement audit is claimed; the separately specified Roley original
  figure was visually inspected.
- Current bulk-soil and mountain annotations are contextual evidence, not a proposed
  ontology identity grounding. Some individual samples could lie on a divide.
- No paid CBORG calls were made; the prior allocation is exhausted. User-directed
  local-only papers remain local.
- The three selected CC BY 4.0 dataset artifacts are durably local; Drive publication
  remains pending. Roley (2012) stays local under explicit user direction.
- The whole corrected projection and all three exact input changes were read. The
  private proof wrote no actual graph event or maintained session history; four actual
  histories are required on application.
- The first two private TSV splice attempts failed isolation assertions before any
  maintained mutation; the accepted v3 proof matches the physical identifier row,
  preserves short-row width and proves all unrelated bytes unchanged.
- The current findings F1 and F2 remain open because this is a reviewed proposal,
  not an applied correction. F3 remains open even if the bounded proposal is applied.
- 'Issue #2488 is open with its exact body verified. This chosen proposal supersedes
  the earlier unsaved scope-only draft; no saved observation was overwritten and no
  prior-finding disposition is claimed.'
- The Roley assay is the same experiment used by existing catchment, floodplain and
  riparian graphs. Reuse represents another retained source-concept owner, not independent
  confirmation or evidence for every catchment.
links:
- https://doi.org/10.15485/2587101
- https://doi.org/10.1111/2041-210X.13463
- https://github.com/CultureBotAI/HabitatMech/issues/2488
- https://github.com/CultureBotAI/HabitatMech/issues/2427
- https://doi.org/10.1029/2012JG001950
```
