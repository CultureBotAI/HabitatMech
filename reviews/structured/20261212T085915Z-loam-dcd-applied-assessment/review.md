# Loam: applied DCD experiment assessment

- Review: 20261212T085915Z-loam-dcd-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T08:56:51.265258Z
- Finished UTC: 2026-12-12T08:59:15.654915Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The applied graph is supported within its stated Hangzhou bottle-incubation scope. Its habitat attachment and four measured response edges preserve the source conditions without asserting protein activity or field effects. No new curation finding was identified in this bounded assessment. Repository-wide QC is still active, so final acceptance and saved-review completion remain pending.

## Scope And Provenance

Whole current record and overlay, six nodes, five edges, all contributing source concepts, native identity/parents, source units, displayed associations and append-only history; primary main Methods, Table 1, DNA-SIP Results and original Figures 5-6.

Selection: One exact owner among the 13 earlier additions awaiting a final native assessment in the frozen soil-screen coverage ledger.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002258 | data/habitats/terrestrial/loam.yaml | generated | loam |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | ENVO:00002258 | Observed terminal exit 0; .temp/soil-causal-20261210/early-loam-strict.log; SHA256 a4ec4ab161709abf5a28a8e2e50ca06610bf24d95c6963f02894666f727381cd |
| overlay | passed | True | ENVO:00002258 | Observed terminal exit 0; .temp/soil-causal-20261210/early-loam-overlay.log; SHA256 63ca61ad1b4890adbb876d412df760186d9c23f95fa72366838a3d3fda95540f |
| Native provenance capture and committed-byte check | passed | True | ENVO:00002258 | Native inspect completed at the declared base. All captured bytes match both the working tree and the commit. The v2 capture includes the relevant history and, for loam, both PREGO inputs. |
| Complete graph projection and native taxon-row comparison | passed | True | ENVO:00002258 | The complete generated graph equals its maintained overlay. All 25 loam associations match the exact frozen PREGO IDs, labels, ranks and scores, with candidate pool 1204. Orchard soil has no characteristic-taxon projection. |
| Complete repository quality gate | skipped | True | ENVO:00002258 | Existing session 32292 remains active at this frozen base. No terminal success, final corpus acceptance or completion credit is claimed. |

## Scientific And Domain Assessments

### Native material identity, hierarchy and source units

identity: supported. Targets: ENVO:00002258.

The native loam definition, exact identity and soil parent agree with the GOLD Loam path and PREGO ENVO identifier. Both source concepts have ITEM decisions. GOLD contributes 14 ORGANISM assertions across two nodes; PREGO contributes 1204 TAXON assertions and score 4 from annotated genomes/isolates. The different units are not summed. The later nine-BioSample inventory and eight-sample triad remain distinct from the frozen organism count.

### Explicit habitat-to-study attachment

graph: supported. Targets: ENVO:00002258.

Table 1 gives 43.4% sand, 41.2% silt and 15.4% clay for Hangzhou soil. The graph explicitly identifies its loam attachment as curator inference against the native definition, not an author-provided texture classification. The experimental factor is DCD, not texture; no comparison among textures is asserted.

### Four parallel intervention responses

graph: supported. Targets: ENVO:00002258.

The imposed DCD contrast supports lower nitrate accumulation, higher ammonium accumulation, lower thaumarchaeal amoA gene-copy abundance and reduced heavy-DNA signal under the stated conditions. Ammonium accumulation is not treated as an isolated increase in gross mineralization; qPCR is not transcript or enzyme activity. The density-gradient response is relative incorporation evidence. No causal chain is inferred among these four endpoints.

### Shared experiment and bounded biological interpretation

provenance: supported. Targets: ENVO:00002258.

The same Hangzhou study is attached to related habitat owners. Those attachments are not independent experiments. No accession-specific protein claim, characteristic-taxon activity assignment, field leaching, crop-yield response or universal archaeal dominance is present. Environmental amoA measurements do not identify a covered strain for an iModulonDB cross-check.

### Current scientific scope and remaining acceptance work

completeness: supported. Targets: ENVO:00002258.

The maintained graph and whole generated projection contain the intended bounded example, and focused strict/overlay checks pass. This supports the scientific content within its declared scope; it does not complete the running repository gate or the broader corpus goal.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/loam.yaml; Whole record, complete graph, all history entries and maintained overlay | supports | One graph contains six nodes and five edges: one explicit habitat-to-study context link and four parallel experimental responses. The complete generated graph equals the overlay. |
| E2 | data/raw/ontology_terms.tsv; Exact owner and parent rows; ontology_subclass_edges.tsv; exact GOLD, decision, annotation and PATHS rows; loam PREGO rows | supports | The native loam definition, exact identity and soil parent agree with the GOLD Loam path and PREGO ENVO identifier. Both source concepts have ITEM decisions. GOLD contributes 14 ORGANISM assertions across two nodes; PREGO contributes 1204 TAXON assertions and score 4 from annotated genomes/isolates. The different units are not summed. The later nine-BioSample inventory and eight-sample triad remain distinct from the frozen organism count. |
| E3 | https://doi.org/10.1038/ismej.2011.168; Zhang et al. 2012, PMID:22134644, PMCID:PMC3329103; complete main Methods, Table 1 and DNA-SIP Results | supports | The reused original HTML was parsed directly and inspected. HZ soil was a nine-core, 0-20 cm composite from a tea orchard, pH 4.20. Bottle incubations used 10 g fresh sieved soil, 50 mg DCD/kg or no DCD, 5% labeled or unlabeled CO2, 28 C and darkness. Air and CO2 were refreshed every two days. Triplicate destructive sampling supports the stated laboratory treatment contrast. |
| E4 | https://doi.org/10.1038/ismej.2011.168; Original Figure 5, panels a-d, visually inspected; matching Results and legend | supports | The matched DCD treatments show less nitrate accumulation, greater ammonium accumulation and lower thaumarchaeal amoA copy abundance. Bacterial amoA declines across treatments, so a DCD-specific bacterial response is not assigned. Error bars and significance letters concern the reported triplicate observations. |
| E5 | https://doi.org/10.1038/ismej.2011.168; Original Figure 6, all AOA and AOB panels, visually inspected; matching Results and legend | supports | The labeled thaumarchaeal signal shifts toward heavier DNA fractions. DCD diminishes that signal at day 15 and it is nearly absent at day 30. The ordinate is the fraction of gene copies across the density gradient, not an absolute protein abundance or catalytic rate. |
| E6 | curation/causal_graphs/loam.yaml; Complete current graph projection and exact PREGO display comparison | supports | Both native overlays match their generated projections. Each of the 25 displayed loam associations matches the frozen source; these associations are not the measured active organisms in the DCD experiment. |
| E7 | reviews/causal_graphs/20261210-soil-priority/progress.yaml; Exact target entry and hidden/ignored-inclusive current graph-review coverage audit | supports | The earlier applied graph was left awaiting final checks. The coverage audit scanned 2565 native bundles, including ignored and hidden files, and found no exact-target saved native review for either of these two owners. This private assessment does not yet change that persistence status. |

## Limits And Additional Notes

- Full QC session 32292 has no observed terminal success. This draft is private, partial and not a saved native bundle or completion credit.
- One composite soil sample and laboratory bottle replicates do not establish among-site generality or field efficacy.
- The study does not isolate the molecular binding target of DCD; pool, DNA-copy and tracer responses remain separate measurements.
- Loam attachment is an explicit inference from measured particle fractions; tea-orchard terminology follows the primary authors.
- The same primary experiment supports several habitat attachments. Their graph counts must not be read as independent replication.
- The full original main Methods and relevant Results were read; original Figures 5-6 were visually checked. No new raw-data analysis or additional supplementary-file assessment was performed.
- Existing original HTML and figure artifacts have durable local literature receipts with pending publication. No new upload, redistribution or shared-availability claim is made.
- Fresh web access to the PubMed page returned only a disclosure footer and the DOI open failed. Publication identity and evidence were checked in the existing original article bytes instead.
- Native ontology labels/parents and PREGO projections were inspected against the committed source snapshot. No new taxonomy release or external taxon label recuration was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T085915Z-loam-dcd-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Loam: applied DCD experiment assessment'
started_at: '2026-12-12T08:56:51.265258Z'
finished_at: '2026-12-12T08:59:15.654915Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment of an earlier applied graph,
    complete current record and inspected primary evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The applied graph is supported within its stated Hangzhou bottle-incubation
  scope. Its habitat attachment and four measured response edges preserve the source
  conditions without asserting protein activity or field effects. No new curation
  finding was identified in this bounded assessment. Repository-wide QC is still active,
  so final acceptance and saved-review completion remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/loam.yaml
    sha256: 3693d6a16369a3eaced761668a250bcca362cdc5834b26670c9191e5c984c348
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
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/loam.yaml
    sha256: 995eb1e4a3bc069f4f42970ef6c11aa309e8fa721e14e59685b2e72eb1008f5d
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
  - path: data/raw/prego_habitat_taxa.tsv
    sha256: 26c121b5ec8ac25a637b33f988d15a4db5165cc6fd17c14a2b69003b614d8ce6
    role: context
  - path: data/raw/prego_habitats.tsv
    sha256: 07dd724817bec360d8971509c68ec14c39925fc5eb9db32f99fcfaa2c052dd06
    role: context
  - path: docs/CURATION.md
    sha256: 6d5da64a7098a4a6af3ee0177e9f89e28a394eb05d538b77a5a85dcced2a0ad5
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: history/other/loam/2026-12-10T111503Z-codex-gpt-6-2aac6a.yaml
    sha256: 515153872d2cfc1c287085d6c57f959e6b7c6ca03d9314858c80b83ed7a5f866
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00002258
  path: data/habitats/terrestrial/loam.yaml
  label: loam
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/loam.yaml
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests_excluded.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
scope:
  description: Whole current record and overlay, six nodes, five edges, all contributing
    source concepts, native identity/parents, source units, displayed associations
    and append-only history; primary main Methods, Table 1, DNA-SIP Results and original
    Figures 5-6.
  selection: One exact owner among the 13 earlier additions awaiting a final native
    assessment in the frozen soil-screen coverage ledger.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002258
  exclusions:
  - target: New field effectiveness claims, molecular targets, contemporary taxonomy
      revalidation and unrelated habitat owners
    reason: These are not claims of the selected graph; source associations are checked
      against the frozen native inventory, not independently reclassified.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/loam.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-loam-strict.log;
    SHA256 a4ec4ab161709abf5a28a8e2e50ca06610bf24d95c6963f02894666f727381cd
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/loam.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-loam-overlay.log;
    SHA256 63ca61ad1b4890adbb876d412df760186d9c23f95fa72366838a3d3fda95540f
- check_id: C3
  name: Native provenance capture and committed-byte check
  command: uv run python .temp/soil-causal-20261210/capture_early_orchard_loam_reviews.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: Native inspect completed at the declared base. All captured bytes match
    both the working tree and the commit. The v2 capture includes the relevant history
    and, for loam, both PREGO inputs.
- check_id: C4
  name: Complete graph projection and native taxon-row comparison
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00002258
  summary: The complete generated graph equals its maintained overlay. All 25 loam
    associations match the exact frozen PREGO IDs, labels, ranks and scores, with
    candidate pool 1204. Orchard soil has no characteristic-taxon projection.
- check_id: C5
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - ENVO:00002258
  summary: Existing session 32292 remains active at this frozen base. No terminal
    success, final corpus acceptance or completion credit is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/loam.yaml
  locator: Whole record, complete graph, all history entries and maintained overlay
  summary: 'One graph contains six nodes and five edges: one explicit habitat-to-study
    context link and four parallel experimental responses. The complete generated
    graph equals the overlay.'
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: 995eb1e4a3bc069f4f42970ef6c11aa309e8fa721e14e59685b2e72eb1008f5d
- evidence_id: E2
  kind: record_content
  reference: data/raw/ontology_terms.tsv
  locator: Exact owner and parent rows; ontology_subclass_edges.tsv; exact GOLD, decision,
    annotation and PATHS rows; loam PREGO rows
  summary: The native loam definition, exact identity and soil parent agree with the
    GOLD Loam path and PREGO ENVO identifier. Both source concepts have ITEM decisions.
    GOLD contributes 14 ORGANISM assertions across two nodes; PREGO contributes 1204
    TAXON assertions and score 4 from annotated genomes/isolates. The different units
    are not summed. The later nine-BioSample inventory and eight-sample triad remain
    distinct from the frozen organism count.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: 904a09006aa658708ba310efe0568efe0f50c848c02d67da53eb2d9d6c362ec7
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Zhang et al. 2012, PMID:22134644, PMCID:PMC3329103; complete main Methods,
    Table 1 and DNA-SIP Results
  summary: The reused original HTML was parsed directly and inspected. HZ soil was
    a nine-core, 0-20 cm composite from a tea orchard, pH 4.20. Bottle incubations
    used 10 g fresh sieved soil, 50 mg DCD/kg or no DCD, 5% labeled or unlabeled CO2,
    28 C and darkness. Air and CO2 were refreshed every two days. Triplicate destructive
    sampling supports the stated laboratory treatment contrast.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: 82b8ddede26491e409e68106d2eef4e80ffd80de153d389ae861dbf4debd6fa6
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Original Figure 5, panels a-d, visually inspected; matching Results and
    legend
  summary: The matched DCD treatments show less nitrate accumulation, greater ammonium
    accumulation and lower thaumarchaeal amoA copy abundance. Bacterial amoA declines
    across treatments, so a DCD-specific bacterial response is not assigned. Error
    bars and significance letters concern the reported triplicate observations.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: d6a48de2c3e9ede76088f8b0add08baa3e4922727568d65ff9adf9e4ad0e6daa
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.168
  locator: Original Figure 6, all AOA and AOB panels, visually inspected; matching
    Results and legend
  summary: The labeled thaumarchaeal signal shifts toward heavier DNA fractions. DCD
    diminishes that signal at day 15 and it is nearly absent at day 30. The ordinate
    is the fraction of gene copies across the density gradient, not an absolute protein
    abundance or catalytic rate.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: 02435a2db2b0dcd9724e0e96beb6256a24c49c7cb82ec667f8a9b7f77b1439b4
- evidence_id: E6
  kind: validation
  reference: curation/causal_graphs/loam.yaml
  locator: Complete current graph projection and exact PREGO display comparison
  summary: Both native overlays match their generated projections. Each of the 25
    displayed loam associations matches the frozen source; these associations are
    not the measured active organisms in the DCD experiment.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: d19cd15c400332d32d56ac3eca67faa28d05c6e4a562feb153c7487ee9a1977d
- evidence_id: E7
  kind: record_content
  reference: reviews/causal_graphs/20261210-soil-priority/progress.yaml
  locator: Exact target entry and hidden/ignored-inclusive current graph-review coverage
    audit
  summary: The earlier applied graph was left awaiting final checks. The coverage
    audit scanned 2565 native bundles, including ignored and hidden files, and found
    no exact-target saved native review for either of these two owners. This private
    assessment does not yet change that persistence status.
  accessed_at: '2026-12-12T08:59:15.654915Z'
  support: supports
  snapshot_sha256: ca3a3a531355b2b1c2c4a8e7020a3c6fb3bebba769c69a729b72c0ac9685abdc
assessments:
- assessment_id: A1
  area: identity
  topic: Native material identity, hierarchy and source units
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E2
  summary: The native loam definition, exact identity and soil parent agree with the
    GOLD Loam path and PREGO ENVO identifier. Both source concepts have ITEM decisions.
    GOLD contributes 14 ORGANISM assertions across two nodes; PREGO contributes 1204
    TAXON assertions and score 4 from annotated genomes/isolates. The different units
    are not summed. The later nine-BioSample inventory and eight-sample triad remain
    distinct from the frozen organism count.
- assessment_id: A2
  area: graph
  topic: Explicit habitat-to-study attachment
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E3
  summary: Table 1 gives 43.4% sand, 41.2% silt and 15.4% clay for Hangzhou soil.
    The graph explicitly identifies its loam attachment as curator inference against
    the native definition, not an author-provided texture classification. The experimental
    factor is DCD, not texture; no comparison among textures is asserted.
- assessment_id: A3
  area: graph
  topic: Four parallel intervention responses
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E3
  - E4
  - E5
  summary: The imposed DCD contrast supports lower nitrate accumulation, higher ammonium
    accumulation, lower thaumarchaeal amoA gene-copy abundance and reduced heavy-DNA
    signal under the stated conditions. Ammonium accumulation is not treated as an
    isolated increase in gross mineralization; qPCR is not transcript or enzyme activity.
    The density-gradient response is relative incorporation evidence. No causal chain
    is inferred among these four endpoints.
- assessment_id: A4
  area: provenance
  topic: Shared experiment and bounded biological interpretation
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The same Hangzhou study is attached to related habitat owners. Those attachments
    are not independent experiments. No accession-specific protein claim, characteristic-taxon
    activity assignment, field leaching, crop-yield response or universal archaeal
    dominance is present. Environmental amoA measurements do not identify a covered
    strain for an iModulonDB cross-check.
- assessment_id: A5
  area: completeness
  topic: Current scientific scope and remaining acceptance work
  outcome: supported
  target_ids:
  - ENVO:00002258
  evidence_ids:
  - E1
  - E6
  - E7
  summary: The maintained graph and whole generated projection contain the intended
    bounded example, and focused strict/overlay checks pass. This supports the scientific
    content within its declared scope; it does not complete the running repository
    gate or the broader corpus goal.
findings: []
actions: []
limitations:
- Full QC session 32292 has no observed terminal success. This draft is private, partial
  and not a saved native bundle or completion credit.
- One composite soil sample and laboratory bottle replicates do not establish among-site
  generality or field efficacy.
- The study does not isolate the molecular binding target of DCD; pool, DNA-copy and
  tracer responses remain separate measurements.
- Loam attachment is an explicit inference from measured particle fractions; tea-orchard
  terminology follows the primary authors.
- The same primary experiment supports several habitat attachments. Their graph counts
  must not be read as independent replication.
- The full original main Methods and relevant Results were read; original Figures
  5-6 were visually checked. No new raw-data analysis or additional supplementary-file
  assessment was performed.
- Existing original HTML and figure artifacts have durable local literature receipts
  with pending publication. No new upload, redistribution or shared-availability claim
  is made.
- Fresh web access to the PubMed page returned only a disclosure footer and the DOI
  open failed. Publication identity and evidence were checked in the existing original
  article bytes instead.
- Native ontology labels/parents and PREGO projections were inspected against the
  committed source snapshot. No new taxonomy release or external taxon label recuration
  was performed.
links:
- https://doi.org/10.1038/ismej.2011.168
related_reviews: []
```
