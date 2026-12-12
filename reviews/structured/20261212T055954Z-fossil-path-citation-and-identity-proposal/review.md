# GOLD Fossil path: heterogeneous material and citation-withdrawal proposal

- Review: 20261212T055954Z-fossil-path-citation-and-identity-proposal
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T05:39:00Z
- Finished UTC: 2026-12-12T05:59:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Public GOLD descriptions positively establish that the source group includes ancient animal and human remains, burial soil and a forest-soil study. A uniform buried-paleosol interpretation is unsupported. A private two-note correction withdraws unrelated medical citations while leaving the consequential identity repair and graph gap open.

## Scope And Provenance

Whole current owner, exact native input rows, the selected six study descriptions and two complete-path organism material descriptions from the public daily export, and the complete private citation-withdrawal projection.

Selection: One currently graphless soil-cohort owner selected for evidence curation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 69588b4c70e4057a9840cc457cb20dd74a5bdc48.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.9d9489c271 | data/habitats/terrestrial/fossil__9829884f.yaml | generated | paleosol |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current schema validation | passed | True | habitatmech:GOLD.9d9489c271 | Actual terminal exit 0. Structural validity does not validate the retained habitat identity. |
| Current strict validation | passed | True | habitatmech:GOLD.9d9489c271 | Actual terminal exit 0. Structural validity does not validate the retained habitat identity. |
| Private projection strict validation | passed | True | habitatmech:GOLD.9d9489c271 | Actual terminal exit 0. Structural validity does not validate the retained habitat identity. |
| Captured-source and complete-concept isolation | passed | True | habitatmech:GOLD.9d9489c271 | Two private note rows change; all 3217 other complete concepts are unchanged. Maintained inputs and generated records remain untouched. |
| Selected public source metadata inspection | passed | True | habitatmech:GOLD.9d9489c271 | The complete selected source metadata was read. This establishes source heterogeneity, not a retrospective sample-level reconstruction or a single replacement identity. |
| Full repository quality gate | skipped | True | habitatmech:GOLD.9d9489c271 | The frozen-baseline QC session remains active at preparation time; no terminal success is claimed. |

## Scientific And Domain Assessments

### Exact citation identity

evidence: concern. Targets: habitatmech:GOLD.9d9489c271.

The PMID and DOI cite different medical papers; neither supports paleosol identity.

### GOLD path semantics

identity: concern. Targets: habitatmech:GOLD.9d9489c271.

The current source interpretation is no longer merely an access-limited question: selected public descriptions show heterogeneous material. No single replacement habitat identity is justified by these observations, and the existing label, definition and soil parent are not scientifically endorsed.

### Relevant primary evidence with conditional applicability

graph: unknown. Targets: habitatmech:GOLD.9d9489c271.

The previously inspected Brady Soil experiment remains a valid conditional lead. The heterogeneous GOLD group does not establish its owner applicability; no graph is selected or counted prepared.

### Counts, labels and prior-review continuity

provenance: supported. Targets: habitatmech:GOLD.9d9489c271.

The two ORGANISM assertions, 117 BioSamples, six studies and 114-sample triad population are distinct source units/scopes and remain separate. The generic Fossil label stays verbatim in source provenance and is not promoted to an exact synonym. The new daily export and older frozen summaries are separately identified; matching counts do not prove identical members.

## Findings

### F1: Both paleosol identity citations resolve to unrelated medical papers

major / open / confirmed; issue key: paleosol-unrelated-identity-citations.

Both exact identifiers resolve to unrelated medical papers. The complete private two-note proposal withdraws that support, preserving immutable history and clearly marking the legacy identity unresolved. The finding stays open until actual application and checks.

### F2: The heterogeneous Fossil source group does not support a uniform paleosol identity

major / open / confirmed; issue key: paleosol-fossil-source-equivalence-unresolved.

The six frozen study IDs now have positive public source descriptions: ancient mammoth and Neanderthal material, human remains, mixed human bone and burial soil, and forest soil. These are not evidence for a uniform buried-soil habitat. The two current organism collection sites are fossil lateritic soil and coprolite. A mineral-replaced fossil-material interpretation is also not established. Reconcile the native source grouping and owner identity before attaching a graph.

## Recommended Actions And Acceptance Checks

### A1

Integrate the reviewed withdrawal of unrelated medical citation support with the subsequent native identity correction.

- Do not apply the two-note proposal as a final standalone identity repair: the native writer still emits CONFIRM_UNGROUNDED and DEFINED prefixes. Integrate the verified citation withdrawal into the supported identity transition.
- Splice only reviewed physical identifier rows; preserve all other pending table changes and original source annotations.
- Append actual session histories for all changed inputs, force and inspect the complete canary, regenerate and pass applicable native gates.
- Keep the identity limitation explicit and F2 open; do not present a note-only correction as a repaired definition or causal graph.

### A2

Resolve the heterogeneous source grouping through a separately reviewed native identity correction.

- Inspect the positive material and organism descriptions and reconcile them with the original node/path and assertion units.
- Choose supported native identities or a split without grounding all ancient remains to mineral-replaced fossil material or all archaeological soils to paleosol.
- Preserve identifier lineage, original observations and immutable history through the native transition machinery.
- Assign a graph only when its studied substrate matches the resolved owner; perform canaries, reproduction, evidence and applicable full quality gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/decisions.tsv; GOLD.9d9489c271 row; matching term_requests row and whole generated record | supports | Both native rows cite PMID 28539913 and DOI 10.3389/fmicb.2017.00856 for the paleosol interpretation. These identifiers are repeated in derived curation history and term-request output. The owner has one GOLD path, two ORGANISM assertions and two upstream node IDs; no graph is present. |
| E2 | https://pubmed.ncbi.nlm.nih.gov/28539913/; Previously acquired Valency exact-PMID response, paleosol_pmid member, reread without a new paid request | supports | PMID 28539913 is Nardone et al. (2017), Herpes Simplex Virus Type 2 Myelitis: Case Report and Review of the Literature, DOI 10.3389/fneur.2017.00199. It is not paleosol evidence. |
| E3 | https://doi.org/10.3389/fmicb.2017.00856; Publisher title/abstract and exact PMID 28559883 metadata | supports | The cited DOI is Krzysciak et al. (2017), Relationship between Pyruvate Kinase Activity and Cariogenic Biofilm Formation in Streptococcus mutans Biotypes in Caries Patients. It concerns dental plaque, and does not support the paleosol definition or source equivalence. |
| E4 | data/raw/gold_path_triads.tsv; Fossil path, broad/local/medium rows; gold_path_biosamples and gold_studies rows | supports | Separate source inventories contain 117 BioSamples and six study IDs. The triad summary covers 114 samples/five studies, with top local term archeological site (0.98 share) and medium ENVO:00002164, labeled fossil upstream but fossil material in the vendored ontology. This is insufficient to establish that every path member is buried soil; it also does not by itself establish an alternative identity. |
| E5 | https://doi.org/10.1016/j.soilbio.2024.109549; OSTI original 68-page manuscript, Methods 2.1-2.5, Results 3.1, Figure 2 and Table 1 | supports | McMurtry et al. (2024) studied the buried Brady Soil in Nebraska. Synthetic exudate addition increased measured total CO2 release relative to water controls, particularly on days 1/3. This is a credible paleosol experiment but it does not verify the identity of GOLD path 4417/4418 or its underlying samples. No graph is assigned while that identity remains unresolved. This earlier original-paper assessment remains conditional; the paper was not reread in this follow-up. |
| E6 | reviews/structured; curation/causal_graphs; Ignored- and hidden-inclusive exact identifier, label and slug searches at 69588b4 | supports | Neither current surface contains a matching owner overlay or saved structured review. The earlier paleosol assessment remains an unsaved private draft; this new proposal supersedes it without changing any saved observation. |
| E7 | https://gold.jgi.doe.gov/download?mode=site_excel; Public 2026-12-11 GOLD Excel export; the six frozen study IDs in the Study worksheet and two exact-path Organism rows | supports | The six study IDs in the frozen native path inventory resolve in the public export to ancient mammoth bone, Neanderthal/animal DNA, human bone and burial soil, Bronze Age human remains, and a forest-soil study. A complete scan of the current Organism worksheet (533619 data rows) selects two exact-path rows: Go0107286, Caballeronia glathei LMG 14190, collection site fossil lateritic soil; and Go0566611, Holosporaceae bacterium Namur, collection site coprolite. These positive descriptions establish heterogeneous material and do not warrant a uniform paleosol or mineral-replaced fossil-material identity. The original whole workbook is private; selected metadata omits contacts and coordinates. The full BioSample/project crosswalk remains pending and is not used for this bounded finding. |
| E8 | .temp/soil-causal-20261210/paleosol-citation-withdrawal-proof.json; Two exact native before/after notes and full generated projection | supports | The proposal removes the false active citation support and explicitly marks the retained identity as unresolved. Only this owner’s derived curation_history changes. All 3217 other complete concepts, unrelated TSV bytes, existing overlays and native source observations remain unchanged. |
| E9 | .temp/soil-causal-20261210/paleosol-gold-selected-ingest-terminal.json; Actual selected-metadata ingest-artifact terminal receipt and log | context_only | The registration attempt exited1 with a generic operation-refused-or-failed message. No local library object or remote publication was verified; validated workspace evidence remains usable for curation. |

## Limits And Additional Notes

- Private, unsaved self-review at commit69588b4. No maintained input, graph, native event or session history has changed. The separate full-QC run remains active.
- The private projection retains generated CONFIRM_UNGROUNDED and DEFINED prefixes, so citation withdrawal must be integrated with the eventual native identity correction rather than treated as a final standalone repair.
- This proposal removes two false active citation claims only. It deliberately does not count the retained legacy label, definition, soil parent or REVIEWED status as scientifically validated.
- The whole current record, selected exact native rows, complete selected public metadata and complete private projection were read. The earlier McMurtry experiment audit is carried forward with its original limitations; no fresh full-paper reading is claimed.
- The full current BioSample/project crosswalk completed after the bounded assessment; it remains incompletely reviewed and is not used here. The bounded identity conclusion uses only the six exact frozen study IDs and two current organism rows. The public workbook is a later snapshot than the committed inventories. Sample-count agreement cannot establish row identity; current classifications and linked projects are not silently substituted into the frozen data.
- Ancient DNA or metagenomic sequence detection is not proof of microbial viability, activity, sample age of the organism, absence of contamination, or a causal habitat response.
- The original workbook and selected metadata remain in durable workspace storage. The selected evidence omits contact values and precise coordinates. Its actual literature ingest-artifact attempt exited1 with a generic failure; no library import or shared availability is confirmed. This is not evidence of a copyright restriction or catalog absence.
- No uniform fossil-material replacement is inferred: the vendored ENVO definition requires mineral replacement, which the selected descriptions do not establish for every ancient bone or soil sample.
- The existing issue2461 remains linked. Its earlier access-gap account is historical; this new assessment supplies the successful public-source follow-up. No issue is closed and no saved review is overwritten.
- User-directed local-only articles remain local. CBORG metadata was reused from cached responses; no new paid provider request was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T055954Z-fossil-path-citation-and-identity-proposal
kind: record
repository: CultureBotAI/HabitatMech
title: 'GOLD Fossil path: heterogeneous material and citation-withdrawal proposal'
started_at: '2026-12-12T05:39:00Z'
finished_at: '2026-12-12T05:59:54Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent native-source and original-evidence assessment; not
    independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Public GOLD descriptions positively establish that the source group includes
  ancient animal and human remains, burial soil and a forest-soil study. A uniform
  buried-paleosol interpretation is unsupported. A private two-note correction withdraws
  unrelated medical citations while leaving the consequential identity repair and
  graph gap open.
source:
  git_revision: 69588b4c70e4057a9840cc457cb20dd74a5bdc48
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 50d6250ef8e966e980e8972d3a22f6331096af35175382c4af3b464b16bf438e
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: d19126ab2d828417838c5ef4176dc2f06e1376d1e09548dfae2e31359c009d05
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 489ee8459dbfadbe13c4c964a4a5e5b939e68c28a7552575d4ac74df334ef42a
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/fossil__9829884f.yaml
    sha256: 098febfbf2f50842ddade9fe90142579e2563573b22d73d835c02e615bb2d55a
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
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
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
- target_id: habitatmech:GOLD.9d9489c271
  path: data/habitats/terrestrial/fossil__9829884f.yaml
  label: paleosol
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
    path: curation/input_retirements.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Native identity, hierarchy or source context
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/fossil__9829884f.yaml
    role: Proposed owner-specific causal overlay
scope:
  description: Whole current owner, exact native input rows, the selected six study
    descriptions and two complete-path organism material descriptions from the public
    daily export, and the complete private citation-withdrawal projection.
  selection: One currently graphless soil-cohort owner selected for evidence curation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.9d9489c271
  exclusions:
  - target: Historical sample-level reconstruction and an applied habitat identity
      transition
    reason: The new daily export cannot establish every row of the older frozen snapshot.
      No replacement identity or split is implemented by this bounded note correction.
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/decisions.tsv
  locator: GOLD.9d9489c271 row; matching term_requests row and whole generated record
  summary: Both native rows cite PMID 28539913 and DOI 10.3389/fmicb.2017.00856 for
    the paleosol interpretation. These identifiers are repeated in derived curation
    history and term-request output. The owner has one GOLD path, two ORGANISM assertions
    and two upstream node IDs; no graph is present.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 221dac7291e7474e55b2fc3a5973627e9d8c2aec73ef8ea5c3a3fe40efa2758f
- evidence_id: E2
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/28539913/
  locator: Previously acquired Valency exact-PMID response, paleosol_pmid member,
    reread without a new paid request
  summary: 'PMID 28539913 is Nardone et al. (2017), Herpes Simplex Virus Type 2 Myelitis:
    Case Report and Review of the Literature, DOI 10.3389/fneur.2017.00199. It is
    not paleosol evidence.'
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 8f9c298ec91fda79bd8f14dbaba8f8aee23546339df779e3e03727bfde83a1a5
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.3389/fmicb.2017.00856
  locator: Publisher title/abstract and exact PMID 28559883 metadata
  summary: The cited DOI is Krzysciak et al. (2017), Relationship between Pyruvate
    Kinase Activity and Cariogenic Biofilm Formation in Streptococcus mutans Biotypes
    in Caries Patients. It concerns dental plaque, and does not support the paleosol
    definition or source equivalence.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 2b3ffd6d45be4a9a5a4e0a2fcba623ff08b0dd6237550ad6cf7dff510bd844ba
- evidence_id: E4
  kind: record_content
  reference: data/raw/gold_path_triads.tsv
  locator: Fossil path, broad/local/medium rows; gold_path_biosamples and gold_studies
    rows
  summary: Separate source inventories contain 117 BioSamples and six study IDs. The
    triad summary covers 114 samples/five studies, with top local term archeological
    site (0.98 share) and medium ENVO:00002164, labeled fossil upstream but fossil
    material in the vendored ontology. This is insufficient to establish that every
    path member is buried soil; it also does not by itself establish an alternative
    identity.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 221dac7291e7474e55b2fc3a5973627e9d8c2aec73ef8ea5c3a3fe40efa2758f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/j.soilbio.2024.109549
  locator: OSTI original 68-page manuscript, Methods 2.1-2.5, Results 3.1, Figure
    2 and Table 1
  summary: McMurtry et al. (2024) studied the buried Brady Soil in Nebraska. Synthetic
    exudate addition increased measured total CO2 release relative to water controls,
    particularly on days 1/3. This is a credible paleosol experiment but it does not
    verify the identity of GOLD path 4417/4418 or its underlying samples. No graph
    is assigned while that identity remains unresolved. This earlier original-paper
    assessment remains conditional; the paper was not reread in this follow-up.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 0546384d62d12c8bc4c8586853edd84dd49bdb148a0ebdd58da708da7ae550cf
- evidence_id: E6
  kind: validation
  reference: reviews/structured; curation/causal_graphs
  locator: Ignored- and hidden-inclusive exact identifier, label and slug searches
    at 69588b4
  summary: Neither current surface contains a matching owner overlay or saved structured
    review. The earlier paleosol assessment remains an unsaved private draft; this
    new proposal supersedes it without changing any saved observation.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: 221dac7291e7474e55b2fc3a5973627e9d8c2aec73ef8ea5c3a3fe40efa2758f
- evidence_id: E7
  kind: database
  reference: https://gold.jgi.doe.gov/download?mode=site_excel
  locator: Public 2026-12-11 GOLD Excel export; the six frozen study IDs in the Study
    worksheet and two exact-path Organism rows
  summary: 'The six study IDs in the frozen native path inventory resolve in the public
    export to ancient mammoth bone, Neanderthal/animal DNA, human bone and burial
    soil, Bronze Age human remains, and a forest-soil study. A complete scan of the
    current Organism worksheet (533619 data rows) selects two exact-path rows: Go0107286,
    Caballeronia glathei LMG 14190, collection site fossil lateritic soil; and Go0566611,
    Holosporaceae bacterium Namur, collection site coprolite. These positive descriptions
    establish heterogeneous material and do not warrant a uniform paleosol or mineral-replaced
    fossil-material identity. The original whole workbook is private; selected metadata
    omits contacts and coordinates. The full BioSample/project crosswalk remains pending
    and is not used for this bounded finding.'
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: b79da259e201019b76a6845a57038ed7084579b705162eb24f61542ccb637674
- evidence_id: E8
  kind: validation
  reference: .temp/soil-causal-20261210/paleosol-citation-withdrawal-proof.json
  locator: Two exact native before/after notes and full generated projection
  summary: The proposal removes the false active citation support and explicitly marks
    the retained identity as unresolved. Only this owner’s derived curation_history
    changes. All 3217 other complete concepts, unrelated TSV bytes, existing overlays
    and native source observations remain unchanged.
  accessed_at: '2026-12-12T05:58:09Z'
  support: supports
  snapshot_sha256: b63c6039c4fea58e1e7c76642ff29bcf409f641579c10b6cd62aced34bb4edc1
- evidence_id: E9
  kind: validation
  reference: .temp/soil-causal-20261210/paleosol-gold-selected-ingest-terminal.json
  locator: Actual selected-metadata ingest-artifact terminal receipt and log
  summary: The registration attempt exited1 with a generic operation-refused-or-failed
    message. No local library object or remote publication was verified; validated
    workspace evidence remains usable for curation.
  accessed_at: '2026-12-12T05:58:46Z'
  support: context_only
  snapshot_sha256: 50765d410ad472a736b5fcb653fa8f0a157eec653ed30491b7baf6cbcb8fe325
findings:
- finding_id: F1
  issue_key: paleosol-unrelated-identity-citations
  category: evidence
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: Both paleosol identity citations resolve to unrelated medical papers
  description: Both exact identifiers resolve to unrelated medical papers. The complete
    private two-note proposal withdraws that support, preserving immutable history
    and clearly marking the legacy identity unresolved. The finding stays open until
    actual application and checks.
  target_ids:
  - habitatmech:GOLD.9d9489c271
  field_paths:
  - definition
  - curation_history
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity decision or definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity decision or definition
  evidence_ids:
  - E1
  - E2
  - E3
  rule_id: docs/CURATION.md; .claude/skills/curate-yaml-record/SKILL.md
  normalization_reason: False citation support for a maintained scientific identity,
    beyond a formatting or broken-link defect.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2461
- finding_id: F2
  issue_key: paleosol-fossil-source-equivalence-unresolved
  category: identity
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The heterogeneous Fossil source group does not support a uniform paleosol
    identity
  description: 'The six frozen study IDs now have positive public source descriptions:
    ancient mammoth and Neanderthal material, human remains, mixed human bone and
    burial soil, and forest soil. These are not evidence for a uniform buried-soil
    habitat. The two current organism collection sites are fossil lateritic soil and
    coprolite. A mineral-replaced fossil-material interpretation is also not established.
    Reconcile the native source grouping and owner identity before attaching a graph.'
  target_ids:
  - habitatmech:GOLD.9d9489c271
  field_paths:
  - label
  - definition
  - source_attestations
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity decision or definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity decision or definition
  evidence_ids:
  - E1
  - E4
  - E5
  - E7
  - E8
  rule_id: docs/CURATION.md; docs/HARMONIZATION.md
  normalization_reason: Positive source descriptions now establish the unsupported
    uniform interpretation. The exact supported replacement or split remains unresolved,
    so this is not marked repaired.
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2461
checks:
- check_id: C1
  name: Current schema validation
  command: just validate data/habitats/terrestrial/fossil__9829884f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: Actual terminal exit 0. Structural validity does not validate the retained
    habitat identity.
- check_id: C2
  name: Current strict validation
  command: just validate-strict data/habitats/terrestrial/fossil__9829884f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: Actual terminal exit 0. Structural validity does not validate the retained
    habitat identity.
- check_id: C3
  name: Private projection strict validation
  command: just validate-strict .temp/soil-causal-20261210/paleosol-citation-withdrawal-proof/fossil__9829884f.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: Actual terminal exit 0. Structural validity does not validate the retained
    habitat identity.
- check_id: C4
  name: Captured-source and complete-concept isolation
  command: uv run python .temp/soil-causal-20261210/prove_paleosol_citation_withdrawal.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: Two private note rows change; all 3217 other complete concepts are unchanged.
    Maintained inputs and generated records remain untouched.
- check_id: C5
  name: Selected public source metadata inspection
  command: Validated original workbook and complete selected six-study/two-organism
    identity metadata inspection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: The complete selected source metadata was read. This establishes source
    heterogeneity, not a retrospective sample-level reconstruction or a single replacement
    identity.
- check_id: C6
  name: Full repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.9d9489c271
  summary: The frozen-baseline QC session remains active at preparation time; no terminal
    success is claimed.
assessments:
- assessment_id: A1
  area: evidence
  topic: Exact citation identity
  outcome: concern
  target_ids:
  - habitatmech:GOLD.9d9489c271
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The PMID and DOI cite different medical papers; neither supports paleosol
    identity.
- assessment_id: A2
  area: identity
  topic: GOLD path semantics
  outcome: concern
  target_ids:
  - habitatmech:GOLD.9d9489c271
  evidence_ids:
  - E1
  - E4
  - E7
  - E8
  summary: 'The current source interpretation is no longer merely an access-limited
    question: selected public descriptions show heterogeneous material. No single
    replacement habitat identity is justified by these observations, and the existing
    label, definition and soil parent are not scientifically endorsed.'
- assessment_id: A3
  area: graph
  topic: Relevant primary evidence with conditional applicability
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.9d9489c271
  evidence_ids:
  - E4
  - E5
  - E7
  summary: The previously inspected Brady Soil experiment remains a valid conditional
    lead. The heterogeneous GOLD group does not establish its owner applicability;
    no graph is selected or counted prepared.
- assessment_id: A4
  area: provenance
  topic: Counts, labels and prior-review continuity
  outcome: supported
  target_ids:
  - habitatmech:GOLD.9d9489c271
  evidence_ids:
  - E1
  - E4
  - E6
  summary: The two ORGANISM assertions, 117 BioSamples, six studies and 114-sample
    triad population are distinct source units/scopes and remain separate. The generic
    Fossil label stays verbatim in source provenance and is not promoted to an exact
    synonym. The new daily export and older frozen summaries are separately identified;
    matching counts do not prove identical members.
actions:
- action_id: A1
  description: Integrate the reviewed withdrawal of unrelated medical citation support
    with the subsequent native identity correction.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.9d9489c271
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity decision or definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity decision or definition
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - 'Do not apply the two-note proposal as a final standalone identity repair: the
    native writer still emits CONFIRM_UNGROUNDED and DEFINED prefixes. Integrate the
    verified citation withdrawal into the supported identity transition.'
  - Splice only reviewed physical identifier rows; preserve all other pending table
    changes and original source annotations.
  - Append actual session histories for all changed inputs, force and inspect the
    complete canary, regenerate and pass applicable native gates.
  - Keep the identity limitation explicit and F2 open; do not present a note-only
    correction as a repaired definition or causal graph.
- action_id: A2
  description: Resolve the heterogeneous source grouping through a separately reviewed
    native identity correction.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.9d9489c271
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Authoritative identity decision or definition
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Authoritative identity decision or definition
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Inspect the positive material and organism descriptions and reconcile them with
    the original node/path and assertion units.
  - Choose supported native identities or a split without grounding all ancient remains
    to mineral-replaced fossil material or all archaeological soils to paleosol.
  - Preserve identifier lineage, original observations and immutable history through
    the native transition machinery.
  - Assign a graph only when its studied substrate matches the resolved owner; perform
    canaries, reproduction, evidence and applicable full quality gates.
limitations:
- Private, unsaved self-review at commit69588b4. No maintained input, graph, native
  event or session history has changed. The separate full-QC run remains active.
- The private projection retains generated CONFIRM_UNGROUNDED and DEFINED prefixes,
  so citation withdrawal must be integrated with the eventual native identity correction
  rather than treated as a final standalone repair.
- This proposal removes two false active citation claims only. It deliberately does
  not count the retained legacy label, definition, soil parent or REVIEWED status
  as scientifically validated.
- The whole current record, selected exact native rows, complete selected public metadata
  and complete private projection were read. The earlier McMurtry experiment audit
  is carried forward with its original limitations; no fresh full-paper reading is
  claimed.
- The full current BioSample/project crosswalk completed after the bounded assessment;
  it remains incompletely reviewed and is not used here. The bounded identity conclusion
  uses only the six exact frozen study IDs and two current organism rows. The public
  workbook is a later snapshot than the committed inventories. Sample-count agreement
  cannot establish row identity; current classifications and linked projects are not
  silently substituted into the frozen data.
- Ancient DNA or metagenomic sequence detection is not proof of microbial viability,
  activity, sample age of the organism, absence of contamination, or a causal habitat
  response.
- The original workbook and selected metadata remain in durable workspace storage.
  The selected evidence omits contact values and precise coordinates. Its actual literature
  ingest-artifact attempt exited1 with a generic failure; no library import or shared
  availability is confirmed. This is not evidence of a copyright restriction or catalog
  absence.
- 'No uniform fossil-material replacement is inferred: the vendored ENVO definition
  requires mineral replacement, which the selected descriptions do not establish for
  every ancient bone or soil sample.'
- The existing issue2461 remains linked. Its earlier access-gap account is historical;
  this new assessment supplies the successful public-source follow-up. No issue is
  closed and no saved review is overwritten.
- User-directed local-only articles remain local. CBORG metadata was reused from cached
  responses; no new paid provider request was made.
links:
- https://pubmed.ncbi.nlm.nih.gov/28539913/
- https://doi.org/10.3389/fmicb.2017.00856
- https://doi.org/10.1016/j.soilbio.2024.109549
- https://github.com/CultureBotAI/HabitatMech/issues/2461
- https://gold.jgi.doe.gov/download?mode=site_excel
- https://gold.jgi.doe.gov/usagepolicy
```
