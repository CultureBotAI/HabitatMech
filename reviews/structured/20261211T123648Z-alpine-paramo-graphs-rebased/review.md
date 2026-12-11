# Alpine and paramo soils: bounded experimental graph additions

- Review: 20261211T123648Z-alpine-paramo-graphs-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:36:48Z
- Finished UTC: 2026-12-11T12:36:48Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Both complete Alpine source paths now resolve to ENVO:00005741 alpine soil with soil as its broader parent. The source-qualified paramo soil remains native, under alpine soil. Bare Alpine is related and the displaced ecosystem label Paramo is absent as an exact alias. Preserve these current decisions and their attribution. The two inspected experimental examples still need graph additions.

## Scope And Provenance

Whole current records and source identities, plus the previously inspected experimental evidence for two missing graphs.

Selection: The two current owners replacing the earlier unsaved draft targets after upstream reconciliation.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005741 | data/habitats/terrestrial/alpine_soil.yaml | generated | alpine soil |
| habitatmech:GOLD.f792fe3780 | data/habitats/terrestrial/paramo_soil.yaml | generated | paramo soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | ENVO:00005741, habitatmech:GOLD.f792fe3780 | Observed terminal exit 0. Both current targets change only in causal_graphs; every other current field remains exact. |
| Committed baseline full quality gate | unavailable | True | ENVO:00005741, habitatmech:GOLD.f792fe3780 | The command is running at the captured commit; no terminal result has yet been observed. Fresh applied gates remain required. |

## Scientific And Domain Assessments

### Current habitat identities and broader parents

identity: supported. Targets: ENVO:00005741, habitatmech:GOLD.f792fe3780.

Both complete Alpine source paths now resolve to ENVO:00005741 alpine soil with soil as its broader parent. The source-qualified paramo soil remains native, under alpine soil. Bare Alpine is related and the displaced ecosystem label Paramo is absent as an exact alias. Preserve these current decisions and their attribution.

### Scoped warming intervention and subsequent assays

graph: supported. Targets: ENVO:00005741.

The five-node/four-edge candidate includes experimental context plus three measured warming responses. qPCR measures ribosomal DNA copies; BDEA is an inhibitor-sensitive assay subtraction. Total potential N2O production was not significantly increased. No moisture-mediated causal sequence, fungal dominance, exact taxon or protein mechanism is inferred.

### Raw counts and environmental triad roles

evidence: supported. Targets: ENVO:00005741.

The shallow vocabulary path retains one ORGANISM count and two node IDs; zero counts for its sibling remain omitted. Normalized BioSample and study/triad summaries are distinct evidence units with unresolved original-node partitions. Broad biome, local condition and soil medium remain different roles.

### Scoped Paramo chamber-treatment effects

graph: supported. Targets: habitatmech:GOLD.f792fe3780.

The five-node/four-edge Sumapaz graph separates lower bay-leaf litter decay from higher total soil carbon and nitrogen percentages. Litterbags rest on the soil surface but contain a distinct material. Two soil cores are subsamples within each randomized plot. No mediation, pure-temperature dose, microbial taxon or enzyme-specific process is claimed.

### Direct microbial mechanisms remain an extension gap

completeness: unknown. Targets: habitatmech:GOLD.f792fe3780.

The selected graph is supported at the field-treatment level. Genomic potential does not fill biochemical mechanism gaps. The respiration manuscript needs its missing figures/supplements and protocol assessment before extension; no universal habitat mechanism or exhaustive literature coverage is claimed.

## Findings

### F4: Inspected experimental examples are absent from the current owners

minor / open / confirmed; issue key: alpine-paramo-current-owner-experimental-graph-gap.

The inspected alpine warming assays and paramo chamber-treatment responses remain absent from the two current material records. Add each bounded example without treating DNA abundance, inhibitor-sensitive potential assays or field-treatment responses as a biochemical causal pathway.

## Recommended Actions And Acceptance Checks

### A1

Add the two inspected experiments to their current separate owners.

- Preserve all current non-graph fields, including original source observations and upstream attribution.
- Record two actual ADD_CAUSAL_GRAPH events and two append-only session histories; inspect both full forced canaries.
- Retain intervention, endpoint and statistical limitations separately for each experiment.
- Complete the required applied schema, causal, ontology, evidence, history, reproduction, site and full quality gates; save a linked applied assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/rebased-alpine-arable-reviews/alpine-paramo-current-records.json; Complete current records and exact source observations at 92e797e11ffd4aac725da40c64c41eaaa2f72c43 | supports | Both complete Alpine source paths now resolve to ENVO:00005741 alpine soil with soil as its broader parent. The source-qualified paramo soil remains native, under alpine soil. Bare Alpine is related and the displaced ecosystem label Paramo is absent as an exact alias. Preserve these current decisions and their attribution. All are ITEM-reviewed, without causal graphs, taxa or environmental-parameter lists. Original source observations: {"ENVO:00005741": [{"source": "GOLD", "source_id": "gold.ecosystem:5439", "source_label": "Alpine", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Unclassified &gt; Alpine", "mapping_predicate": "skos:exactMatch"}, {"source": "GOLD", "source_id": "gold.ecosystem:8083", "source_label": "Alpine", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Alpine", "mapping_predicate": "skos:exactMatch", "assertion_count": 1, "assertion_unit": "ORGANISM", "notes": "2 GOLD ecosystem node ids share this path; first shown. See data/raw/gold_ecosystem_paths.tsv."}], "habitatmech:GOLD.f792fe3780": [{"source": "GOLD", "source_id": "gold.ecosystem:8530", "source_label": "Paramo", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Alpine &gt; Paramo"}]}. |
| E2 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005741; Current OLS alpine-soil and alpine-condition responses; exact vendored ontology rows and parents | supports | ENVO:00005741 is alpine soil, a soil which is part of an alpine environment. ENVO:01000340 is alpine, an altitudinal condition. Both are active in the inspected OLS responses. The soil term is already a usable identity in the native ontology slice. |
| E3 | https://github.com/CultureBotAI/HabitatMech/issues/1313; Whole issue 1313 and all comments, including the subsequent correction referencing closed issue 1316 | supports | The earlier issue assessment required separately justified ITEM groundings for the two source paths. The normalized 61-BioSample row retains only a first path ID, so it does not partition samples between the original vocabulary nodes. In that earlier assessment, Paramo was a dependency lead rather than an individually assessed identity. This is a historical issue observation; current source identity is assessed directly from the committed records. |
| E4 | https://doi.org/10.5194/bg-15-4447-2018; Zhong et al. 2018; complete publisher extraction and original PDF pages 3-8, including Methods, Table 1 and Figures 1-5 | supports | Sixteen randomized plots with four replicates per warming-by-management combination provide a bounded alpine-meadow example. Long-term infrared warming lowered gravimetric soil water content, increased bacterial ribosomal-gene abundance and increased an operational streptomycin-sensitive N2O-production potential. These are separate endpoints rather than a demonstrated mediating sequence. |
| E5 | https://bg.copernicus.org/articles/15/4447/2018/; Original Figures 2-5, Table 1 and corresponding Methods/Results | supports | The bacterial qPCR targets ribosomal DNA despite the functional-gene heading. Grazing direction and an abundance range conflict with Figure 3; Figure 2 and Figure 4 captions misassign panel letters. Use the consistent warming results, axis labels and assay definitions; withhold grazing, nutrient-concentration, universal fungal-dominance and total-N2O-increase claims. |
| E6 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Complete thirty-record native projection after upstream identity reconciliation | supports | Terminal exit 0 observed. These two owners receive only causal_graphs; their complete current non-graph fields remain exact. No identity, definition, synonym or parent rows are changed for these targets. The batch proof preserves all affected source observations apart from four separately reviewed mapping annotations on other targets; unrelated complete records remain unchanged. |
| E7 | https://doi.org/10.1093/ismeco/ycag294; Betancurt-Anzola et al. 2026; full main text through declarations, original JATS Sampling site and license | supports | Soil and peat sampling in a tropical alpine wetland supports the soil identity. Genomic-potential and ecosite associations do not establish measured activity or causal metabolic edges. The study does not imply all paramo soil is peat or wetland soil. |
| E8 | https://doi.org/10.3389/fevo.2021.615006; Lasso et al. 2021; full publisher main text; original PDF pages 9, 10 and 16 including Table 1 and Figures 3 and 8 | supports | Ten paired randomized blocks at Sumapaz support a chamber-treatment example. Bay-leaf litter decay was lower and total soil carbon and nitrogen percentages were higher. The graph does not infer pure warming, nutrient availability, mineralization rates, organic-carbon storage or increased soil respiration. |
| E9 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001360; Whole current OLS ecosystem response; exact paramo-soil query; ignored-inclusive vendored ontology search | supports | The active ENVO Paramo class is an ecosystem. No exact paramo-soil class was located in the inspected native slice or the bounded current exact-label query. The native soil definition uses the verified alpine-soil genus. |
| E11 | https://zenodo.org/records/18035537; Curiel Yuste et al. 2017 author manuscript; whole 11-page extracted text including Table 1 and captions; publisher identity cross-check | supports | Incubated paramo soil provides a direct respiration lead. The repository manuscript lacks the actual figures and supplements, and drying follows elapsed time. No new moisture, temperature-sensitivity or alternative-electron-acceptor edge is selected without resolving those evidence gaps. |

## Limits And Additional Notes

- Reassessed current owners at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier private identity proposals are superseded by compatible applied upstream curation. No maintained mutation, actual event, history or completion credit is claimed.
- Zhong 2018: complete publisher extraction and original PDF pages 3-8 inspected. Contradictory grazing prose, abundance range and panel captions prevent broader claims. Four field plots per treatment remain the replicates; the N2O endpoint is a standardized inhibitor-sensitive assay.
- Betancurt-Anzola 2026: main text and captions inspected, with original JATS Sampling site and licensing checked. Figures were not visually inspected and supplements were not read. No causal graph is taken from this observational genomic-potential study.
- Lasso 2021: full main text read and original PDF pages 9, 10 and 16 visually inspected. Other pages were not visually inspected; supplementary files and bibliography were not read as a whole. Raw data were not reanalyzed.
- Lasso Table 1 boldfaces P&lt;0.1. Root-productivity trends are excluded. The Espeletia Sumapaz ANOVA and unpaired effect-size confidence interval differ; this candidate excludes that endpoint. Selected bay-leaf, total-carbon and total-nitrogen endpoints agree across the inspected table and figures.
- Lasso chamber treatment changes several environmental factors; continuous environmental monitoring came from one Matarredonda block. Neither that temperature dose nor soil CO2 flux is promoted to a universal or microbe-specific causal claim.
- The two newer CC BY originals (Betancurt-Anzola JATS and Lasso PDF) were durably imported through literature; both ingestion commands returned exit 2 and Drive publication is pending. Earlier Zhong import is also pending. No shared status is claimed. OLS response originals remain private and unregistered.
- Curiel Yuste 2017 is an author manuscript labeled preprint by Zenodo, not the typeset publisher article. Whole extracted text is inspected, but actual figures and supplements are missing from that file. No additional edge is selected from it. Corrected ingest using the canonical Zenodo landing URL returned exit 2: the original manuscript is now durable in the local literature store, with Drive publication pending. No shared status is claimed.
- Ignored-inclusive bounded searches covered the named curation, ontology, native/legacy review, history and research surfaces. The current exact-label ontology query is not an exhaustive search of all possible ontology synonyms.
- The Curiel Yuste publisher follow-up returned no verified full text. The native Elsevier adapter found neither a nonempty API key nor institutional token in the process or its selected configuration, so no authenticated publisher request was sent. Missing manuscript figures remain an extension gap.
- Primary scientific observations retain their original acquisition times, hashes and access limits. Existing upstream publication notes were not freshly re-reviewed. The two target projections require two actual graph additions and two session histories; fresh applied validation remains required. The committed baseline quality gate is still running.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 stay local under user instructions. No redistribution or branch publication is implied by this assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123648Z-alpine-paramo-graphs-rebased
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Alpine and paramo soils: bounded experimental graph additions'
started_at: '2026-12-11T12:36:48Z'
finished_at: '2026-12-11T12:36:48Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent scientific assessment of source roles and
    all candidate edges, not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Both complete Alpine source paths now resolve to ENVO:00005741 alpine soil
  with soil as its broader parent. The source-qualified paramo soil remains native,
  under alpine soil. Bare Alpine is related and the displaced ecosystem label Paramo
  is absent as an exact alias. Preserve these current decisions and their attribution.
  The two inspected experimental examples still need graph additions.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/decisions.tsv
    sha256: 828138c3d627b931ef581088db6db3e6e20b276b16d5a0322d0934e5d3c0c0a3
    role: context
  - path: curation/definition_source_label_exclusions.tsv
    sha256: e8dcb6ae6dc8d15caea12720e3a7a79a878a50d055c347bca35b0db9ec343477
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 1e55d6529bb6951b2699bdc42baee7d3297be9111f784b4e880932454e8933fd
    role: context
  - path: curation/input_retirements.tsv
    sha256: 5d258068827cd9856ff45e5fefa37bfbe3e1d8eb2ccbd450de909ee0f5737f2f
    role: context
  - path: curation/record_annotation_corrections.tsv
    sha256: c0ee4c0d6f8fe9f4451be8bf287bb817127d3b63711e326085fc3083106822e7
    role: context
  - path: curation/term_requests.tsv
    sha256: 7e2c54a51a2c71575caa63a835bc0729153f968ceb8e471082d1cb923b99281d
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/terrestrial/alpine_soil.yaml
    sha256: 5da1cb834dc68ec4bb52f408d540e2f047c588fd2b121af7ab40e2c57e66f013
    role: target
  - path: data/habitats/terrestrial/paramo_soil.yaml
    sha256: 2a2a688381078faae35f10cb518e40e4932c6db3d156280e23df9aee8248fac6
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
- target_id: ENVO:00005741
  path: data/habitats/terrestrial/alpine_soil.yaml
  label: alpine soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Proposed scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current reviewed identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing native material definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Existing source synonym scope
- target_id: habitatmech:GOLD.f792fe3780
  path: data/habitats/terrestrial/paramo_soil.yaml
  label: paramo soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Proposed scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current reviewed identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Existing native material definitions
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Existing source synonym scope
scope:
  description: Whole current records and source identities, plus the previously inspected
    experimental evidence for two missing graphs.
  selection: The two current owners replacing the earlier unsaved draft targets after
    upstream reconciliation.
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  exclusions:
  - target: Retired former owners and other corpus records
    reason: Their upstream identity transitions are already committed. This review
      assesses the current surviving owners and does not claim a fresh scientific
      review of all upstream publications.
checks:
- check_id: C1
  name: Joint native projection and closed-schema writing
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  summary: Observed terminal exit 0. Both current targets change only in causal_graphs;
    every other current field remains exact.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  summary: The command is running at the captured commit; no terminal result has yet
    been observed. Fresh applied gates remain required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-alpine-arable-reviews/alpine-paramo-current-records.json
  locator: Complete current records and exact source observations at 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  summary: 'Both complete Alpine source paths now resolve to ENVO:00005741 alpine
    soil with soil as its broader parent. The source-qualified paramo soil remains
    native, under alpine soil. Bare Alpine is related and the displaced ecosystem
    label Paramo is absent as an exact alias. Preserve these current decisions and
    their attribution. All are ITEM-reviewed, without causal graphs, taxa or environmental-parameter
    lists. Original source observations: {"ENVO:00005741": [{"source": "GOLD", "source_id":
    "gold.ecosystem:5439", "source_label": "Alpine", "source_path": "Environmental
    > Terrestrial > Soil > Unclassified > Alpine", "mapping_predicate": "skos:exactMatch"},
    {"source": "GOLD", "source_id": "gold.ecosystem:8083", "source_label": "Alpine",
    "source_path": "Environmental > Terrestrial > Soil > Alpine", "mapping_predicate":
    "skos:exactMatch", "assertion_count": 1, "assertion_unit": "ORGANISM", "notes":
    "2 GOLD ecosystem node ids share this path; first shown. See data/raw/gold_ecosystem_paths.tsv."}],
    "habitatmech:GOLD.f792fe3780": [{"source": "GOLD", "source_id": "gold.ecosystem:8530",
    "source_label": "Paramo", "source_path": "Environmental > Terrestrial > Soil >
    Alpine > Paramo"}]}.'
  accessed_at: '2026-12-11T12:36:48Z'
  support: supports
  snapshot_sha256: 856be86ec71bd275c605ec56741731dbd7f0640e44283f324177fb777192a618
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005741
  locator: Current OLS alpine-soil and alpine-condition responses; exact vendored
    ontology rows and parents
  summary: ENVO:00005741 is alpine soil, a soil which is part of an alpine environment.
    ENVO:01000340 is alpine, an altitudinal condition. Both are active in the inspected
    OLS responses. The soil term is already a usable identity in the native ontology
    slice.
  accessed_at: '2026-12-11T05:37:50Z'
  support: supports
  snapshot_sha256: faf01645fcd8012319c92d1cb5bf59a02acb11e98875dfd80685bb522d55ee2e
- evidence_id: E3
  kind: prior_review
  reference: https://github.com/CultureBotAI/HabitatMech/issues/1313
  locator: Whole issue 1313 and all comments, including the subsequent correction
    referencing closed issue 1316
  summary: The earlier issue assessment required separately justified ITEM groundings
    for the two source paths. The normalized 61-BioSample row retains only a first
    path ID, so it does not partition samples between the original vocabulary nodes.
    In that earlier assessment, Paramo was a dependency lead rather than an individually
    assessed identity. This is a historical issue observation; current source identity
    is assessed directly from the committed records.
  accessed_at: '2026-12-11T05:37:50Z'
  support: supports
  snapshot_sha256: d63b80c6d4d37fa26ca0fea036844a0dde6692a6aef77b7d362c64715da18b79
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/bg-15-4447-2018
  locator: Zhong et al. 2018; complete publisher extraction and original PDF pages
    3-8, including Methods, Table 1 and Figures 1-5
  summary: Sixteen randomized plots with four replicates per warming-by-management
    combination provide a bounded alpine-meadow example. Long-term infrared warming
    lowered gravimetric soil water content, increased bacterial ribosomal-gene abundance
    and increased an operational streptomycin-sensitive N2O-production potential.
    These are separate endpoints rather than a demonstrated mediating sequence.
  accessed_at: '2026-12-11T05:37:50Z'
  support: supports
  snapshot_sha256: f724b3e299824a228ef13ce2be5f2b6abb12cc5942bd3f74bde15f15585b07a7
- evidence_id: E5
  kind: primary_source
  reference: https://bg.copernicus.org/articles/15/4447/2018/
  locator: Original Figures 2-5, Table 1 and corresponding Methods/Results
  summary: The bacterial qPCR targets ribosomal DNA despite the functional-gene heading.
    Grazing direction and an abundance range conflict with Figure 3; Figure 2 and
    Figure 4 captions misassign panel letters. Use the consistent warming results,
    axis labels and assay definitions; withhold grazing, nutrient-concentration, universal
    fungal-dominance and total-N2O-increase claims.
  accessed_at: '2026-12-11T05:37:50Z'
  support: supports
  snapshot_sha256: f724b3e299824a228ef13ce2be5f2b6abb12cc5942bd3f74bde15f15585b07a7
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Complete thirty-record native projection after upstream identity reconciliation
  summary: Terminal exit 0 observed. These two owners receive only causal_graphs;
    their complete current non-graph fields remain exact. No identity, definition,
    synonym or parent rows are changed for these targets. The batch proof preserves
    all affected source observations apart from four separately reviewed mapping annotations
    on other targets; unrelated complete records remain unchanged.
  accessed_at: '2026-12-11T12:36:48Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
- evidence_id: E7
  kind: primary_source
  reference: https://doi.org/10.1093/ismeco/ycag294
  locator: Betancurt-Anzola et al. 2026; full main text through declarations, original
    JATS Sampling site and license
  summary: Soil and peat sampling in a tropical alpine wetland supports the soil identity.
    Genomic-potential and ecosite associations do not establish measured activity
    or causal metabolic edges. The study does not imply all paramo soil is peat or
    wetland soil.
  accessed_at: '2026-12-11T05:56:07Z'
  support: supports
  snapshot_sha256: 278dd001848214c2ee7ed2ee7503b90e60b9cf73f2041ac34b18548e3c534c67
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.3389/fevo.2021.615006
  locator: Lasso et al. 2021; full publisher main text; original PDF pages 9, 10 and
    16 including Table 1 and Figures 3 and 8
  summary: Ten paired randomized blocks at Sumapaz support a chamber-treatment example.
    Bay-leaf litter decay was lower and total soil carbon and nitrogen percentages
    were higher. The graph does not infer pure warming, nutrient availability, mineralization
    rates, organic-carbon storage or increased soil respiration.
  accessed_at: '2026-12-11T05:56:07Z'
  support: supports
  snapshot_sha256: 139c0f3d11f43edc2749a191f7f8fcd567569e0ead859cef7eb47d18b6f4871e
- evidence_id: E9
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001360
  locator: Whole current OLS ecosystem response; exact paramo-soil query; ignored-inclusive
    vendored ontology search
  summary: The active ENVO Paramo class is an ecosystem. No exact paramo-soil class
    was located in the inspected native slice or the bounded current exact-label query.
    The native soil definition uses the verified alpine-soil genus.
  accessed_at: '2026-12-11T05:56:07Z'
  support: supports
  snapshot_sha256: 56617af4ff00e56ad6391c7f9a35946d381806baff74757d8bf8291b88425524
- evidence_id: E11
  kind: primary_source
  reference: https://zenodo.org/records/18035537
  locator: Curiel Yuste et al. 2017 author manuscript; whole 11-page extracted text
    including Table 1 and captions; publisher identity cross-check
  summary: Incubated paramo soil provides a direct respiration lead. The repository
    manuscript lacks the actual figures and supplements, and drying follows elapsed
    time. No new moisture, temperature-sensitivity or alternative-electron-acceptor
    edge is selected without resolving those evidence gaps.
  accessed_at: '2026-12-11T05:56:07Z'
  support: supports
  snapshot_sha256: 0aa1717da73f91b5421370b7e00da7f58b08c3c9006f20d0f28282bccf680c6c
assessments:
- assessment_id: A1
  area: identity
  topic: Current habitat identities and broader parents
  outcome: supported
  target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E1
  - E2
  - E6
  summary: Both complete Alpine source paths now resolve to ENVO:00005741 alpine soil
    with soil as its broader parent. The source-qualified paramo soil remains native,
    under alpine soil. Bare Alpine is related and the displaced ecosystem label Paramo
    is absent as an exact alias. Preserve these current decisions and their attribution.
- assessment_id: A4
  area: graph
  topic: Scoped warming intervention and subsequent assays
  outcome: supported
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E4
  - E5
  summary: The five-node/four-edge candidate includes experimental context plus three
    measured warming responses. qPCR measures ribosomal DNA copies; BDEA is an inhibitor-sensitive
    assay subtraction. Total potential N2O production was not significantly increased.
    No moisture-mediated causal sequence, fungal dominance, exact taxon or protein
    mechanism is inferred.
- assessment_id: A5
  area: evidence
  topic: Raw counts and environmental triad roles
  outcome: supported
  target_ids:
  - ENVO:00005741
  evidence_ids:
  - E1
  - E3
  - E6
  summary: The shallow vocabulary path retains one ORGANISM count and two node IDs;
    zero counts for its sibling remain omitted. Normalized BioSample and study/triad
    summaries are distinct evidence units with unresolved original-node partitions.
    Broad biome, local condition and soil medium remain different roles.
- assessment_id: A6
  area: graph
  topic: Scoped Paramo chamber-treatment effects
  outcome: supported
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E8
  summary: The five-node/four-edge Sumapaz graph separates lower bay-leaf litter decay
    from higher total soil carbon and nitrogen percentages. Litterbags rest on the
    soil surface but contain a distinct material. Two soil cores are subsamples within
    each randomized plot. No mediation, pure-temperature dose, microbial taxon or
    enzyme-specific process is claimed.
- assessment_id: A7
  area: completeness
  topic: Direct microbial mechanisms remain an extension gap
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.f792fe3780
  evidence_ids:
  - E7
  - E8
  - E11
  summary: The selected graph is supported at the field-treatment level. Genomic potential
    does not fill biochemical mechanism gaps. The respiration manuscript needs its
    missing figures/supplements and protocol assessment before extension; no universal
    habitat mechanism or exhaustive literature coverage is claimed.
findings:
- finding_id: F4
  issue_key: alpine-paramo-current-owner-experimental-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Inspected experimental examples are absent from the current owners
  description: The inspected alpine warming assays and paramo chamber-treatment responses
    remain absent from the two current material records. Add each bounded example
    without treating DNA abundance, inhibitor-sensitive potential assays or field-treatment
    responses as a biochemical causal pathway.
  target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  - E8
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: These are bounded enrichment gaps under the active goal. Compatible
    upstream identity curation is retained; the obsolete unsaved identity findings
    are not current defects.
actions:
- action_id: A1
  description: Add the two inspected experiments to their current separate owners.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00005741
  - habitatmech:GOLD.f792fe3780
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/alpine_soil.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paramo_soil.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Preserve all current non-graph fields, including original source observations
    and upstream attribution.
  - Record two actual ADD_CAUSAL_GRAPH events and two append-only session histories;
    inspect both full forced canaries.
  - Retain intervention, endpoint and statistical limitations separately for each
    experiment.
  - Complete the required applied schema, causal, ontology, evidence, history, reproduction,
    site and full quality gates; save a linked applied assessment.
limitations:
- Reassessed current owners at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier private
  identity proposals are superseded by compatible applied upstream curation. No maintained
  mutation, actual event, history or completion credit is claimed.
- 'Zhong 2018: complete publisher extraction and original PDF pages 3-8 inspected.
  Contradictory grazing prose, abundance range and panel captions prevent broader
  claims. Four field plots per treatment remain the replicates; the N2O endpoint is
  a standardized inhibitor-sensitive assay.'
- 'Betancurt-Anzola 2026: main text and captions inspected, with original JATS Sampling
  site and licensing checked. Figures were not visually inspected and supplements
  were not read. No causal graph is taken from this observational genomic-potential
  study.'
- 'Lasso 2021: full main text read and original PDF pages 9, 10 and 16 visually inspected.
  Other pages were not visually inspected; supplementary files and bibliography were
  not read as a whole. Raw data were not reanalyzed.'
- Lasso Table 1 boldfaces P<0.1. Root-productivity trends are excluded. The Espeletia
  Sumapaz ANOVA and unpaired effect-size confidence interval differ; this candidate
  excludes that endpoint. Selected bay-leaf, total-carbon and total-nitrogen endpoints
  agree across the inspected table and figures.
- Lasso chamber treatment changes several environmental factors; continuous environmental
  monitoring came from one Matarredonda block. Neither that temperature dose nor soil
  CO2 flux is promoted to a universal or microbe-specific causal claim.
- The two newer CC BY originals (Betancurt-Anzola JATS and Lasso PDF) were durably
  imported through literature; both ingestion commands returned exit 2 and Drive publication
  is pending. Earlier Zhong import is also pending. No shared status is claimed. OLS
  response originals remain private and unregistered.
- 'Curiel Yuste 2017 is an author manuscript labeled preprint by Zenodo, not the typeset
  publisher article. Whole extracted text is inspected, but actual figures and supplements
  are missing from that file. No additional edge is selected from it. Corrected ingest
  using the canonical Zenodo landing URL returned exit 2: the original manuscript
  is now durable in the local literature store, with Drive publication pending. No
  shared status is claimed.'
- Ignored-inclusive bounded searches covered the named curation, ontology, native/legacy
  review, history and research surfaces. The current exact-label ontology query is
  not an exhaustive search of all possible ontology synonyms.
- The Curiel Yuste publisher follow-up returned no verified full text. The native
  Elsevier adapter found neither a nonempty API key nor institutional token in the
  process or its selected configuration, so no authenticated publisher request was
  sent. Missing manuscript figures remain an extension gap.
- Primary scientific observations retain their original acquisition times, hashes
  and access limits. Existing upstream publication notes were not freshly re-reviewed.
  The two target projections require two actual graph additions and two session histories;
  fresh applied validation remains required. The committed baseline quality gate is
  still running.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 stay local under user instructions.
  No redistribution or branch publication is implied by this assessment.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/1313
- https://github.com/CultureBotAI/HabitatMech/pull/2421
- https://doi.org/10.5194/bg-15-4447-2018
- https://doi.org/10.1093/ismeco/ycag294
- https://doi.org/10.3389/fevo.2021.615006
- https://zenodo.org/records/18035537
```
