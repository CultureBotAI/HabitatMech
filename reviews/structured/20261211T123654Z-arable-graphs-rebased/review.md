# Arable soil and arable land: scoped assay and tillage graph additions

- Review: 20261211T123654Z-arable-graphs-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:36:54Z
- Finished UTC: 2026-12-11T12:36:54Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The source soil now resolves exactly to ENVO:00005742 and the crop-producing land to ENVO:01001177. Soil and land keep their respective strictly broader parents. Arable is a related soil synonym and Agricultural land is a broad land synonym. Retain the existing source-specific decisions and guarded material-parent exclusion. The two inspected experimental examples still need graph additions.

## Scope And Provenance

Whole current records and source identities, plus the previously inspected experimental evidence for two missing graphs.

Selection: The two current owners replacing the earlier unsaved draft targets after upstream reconciliation.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005742 | data/habitats/terrestrial/arable_soil.yaml | generated | arable soil |
| ENVO:01001177 | data/habitats/terrestrial/arable_land.yaml | generated | arable land |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Joint native projection and closed-schema writing | passed | True | ENVO:00005742, ENVO:01001177 | Observed terminal exit 0. Both current targets change only in causal_graphs; every other current field remains exact. |
| Committed baseline full quality gate | unavailable | True | ENVO:00005742, ENVO:01001177 | The command is running at the captured commit; no terminal result has yet been observed. Fresh applied gates remain required. |

## Scientific And Domain Assessments

### Current habitat identities and broader parents

identity: supported. Targets: ENVO:00005742, ENVO:01001177.

The source soil now resolves exactly to ENVO:00005742 and the crop-producing land to ENVO:01001177. Soil and land keep their respective strictly broader parents. Arable is a related soil synonym and Agricultural land is a broad land synonym. Retain the existing source-specific decisions and guarded material-parent exclusion.

### Counts, source paths and triad roles

evidence: supported. Targets: ENVO:00005742, ENVO:01001177.

Preserve one ORGANISM assertion for the land source and omitted zero counts for the shallow soil source. Fully parsed named tables contained no exact BioSample or triad contribution for these paths. No unsupported taxon or environmental parameter is introduced.

### Arable-soil acetylene incubation

graph: supported. Targets: ENVO:00005742.

Four nodes and three edges capture experimental context plus lower nitrate-N and higher ammonium-N pools at day 28. The comparison is within amended triplicate incubations. It does not quantify a gross nitrogen rate, in situ flux or causal taxonomic dominance.

### Arable-land tillage intervention

graph: supported. Targets: ENVO:01001177.

Three nodes and two edges retain the land setting and the lower surface-soil potential nitrite-oxidation endpoint. Paired halves of four original no-till plots define treatment replication. Ten pooled cores are subsamples. Correlations with nitrite-oxidizer markers or mineralization are not causal mediation evidence.

### Evidence-backed examples with bounded coverage

completeness: unknown. Targets: ENVO:00005742, ENVO:01001177.

The selected experiments support local examples, not exhaustive habitat mechanisms or universal directions. The Rousk pH-gradient lead remains partly inspected and is excluded from the graphs. No exact protein identity is warranted.

## Findings

### F4: Inspected experimental examples are absent from the current owners

minor / open / confirmed; issue key: arable-current-owner-experimental-graph-gap.

The inspected acetylene incubation and introduced-tillage response remain absent from the respective current owners. Add the soil nitrogen-pool contrast and land-treatment potential-oxidation endpoint with their experimental scopes distinct; neither establishes field nitrogen flux or taxon-mediated causation.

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
| E1 | .temp/soil-causal-20261210/rebased-alpine-arable-reviews/arable-current-records.json; Complete current records and exact source observations at 92e797e11ffd4aac725da40c64c41eaaa2f72c43 | supports | The source soil now resolves exactly to ENVO:00005742 and the crop-producing land to ENVO:01001177. Soil and land keep their respective strictly broader parents. Arable is a related soil synonym and Agricultural land is a broad land synonym. Retain the existing source-specific decisions and guarded material-parent exclusion. All are ITEM-reviewed, without causal graphs, taxa or environmental-parameter lists. Original source observations: {"ENVO:00005742": [{"source": "GOLD", "source_id": "gold.ecosystem:5767", "source_label": "Arable", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Arable", "mapping_predicate": "skos:exactMatch"}], "ENVO:01001177": [{"source": "GOLD", "source_id": "gold.ecosystem:5768", "source_label": "Agricultural land", "source_path": "Environmental &gt; Terrestrial &gt; Soil &gt; Arable &gt; Agricultural land", "mapping_predicate": "skos:exactMatch", "assertion_count": 1, "assertion_unit": "ORGANISM"}]}. |
| E2 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005742; Whole current OLS response and vendored arable-soil, arability-quality and soil-parent rows | supports | The active arable-soil class denotes soil capable of supporting crops. The former condition target is not the material identity. The native soil class and its soil parent can be used directly. |
| E3 | https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001177; Whole current OLS arable-land response; exact native arable-land and ENVO:01001785 land rows and subclass edge | supports | The active arable-land class denotes land managed to grow crops and has land as its superclass. The full Agricultural land leaf under Arable matches this class; bare Agricultural land remains broader than the resolved identity. |
| E4 | https://doi.org/10.1038/ismej.2011.5; Xia et al. 2011; complete PMC main text through Discussion and acknowledgments; original publisher Figure 1; supplementary Site description | supports | Triplicate amended soil incubations support lower day-28 nitrate-N and higher ammonium-N with acetylene. The material came from a wheat plot in a long-standing wheat-maize rotation. Extractable pools are measured endpoints, without inferring gross process rates, field fluxes, taxon dominance or a protein-specific mechanism. |
| E5 | https://doi.org/10.1111/j.1462-2920.2009.02070.x; Attard et al. 2010; main text through acknowledgments; original PDF pages 3 and 8, including Figure 1, field design and assay units | supports | Introducing tillage into half of each of four historical no-till plots lowered surface-soil potential nitrite oxidation relative to the continued-no-till halves at the four subsequent sampling dates. The measured response is an ex situ assay; microbial abundances and community composition supply correlations rather than proven mediators. |
| E6 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Complete thirty-record native projection after upstream identity reconciliation | supports | Terminal exit 0 observed. These two owners receive only causal_graphs; their complete current non-graph fields remain exact. No identity, definition, synonym or parent rows are changed for these targets. The batch proof preserves all affected source observations apart from four separately reviewed mapping annotations on other targets; unrelated complete records remain unchanged. |
| E8 | https://doi.org/10.1038/ismej.2010.58; Rousk et al. 2010; repository copy cover, title, abstract, objectives and sampling/qPCR methods | supports | The pH-gradient lead uses spatial samples in a long-term liming experiment. The inspected portion does not establish a newly replicated pH intervention for a causal edge. The remainder of the paper and its figures have not been assessed, and no graph is selected from this lead. |

## Limits And Additional Notes

- Reassessed current owners at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Earlier private identity proposals are superseded by compatible applied upstream curation. No maintained mutation, actual event, history or completion credit is claimed.
- Xia: complete PMC main text through Discussion and acknowledgments inspected; bibliography not wholly inspected. Original publisher Figure 1 visually inspected. Only supplementary Site description and the start of DNA methods were read; the remaining 19-page supplement was not assessed.
- Xia raw complete-article download returned a CAPTCHA and was rejected. A publisher URL ending in .pdf returned an HTML abstract page, not a PDF or full article. Original figure and supplementary PDF were validated separately. Saved web observations are derived tool evidence, not original full-text bytes.
- Attard: main text through acknowledgments inspected; original PDF pages 3 and 8 visually inspected. Other figures, the full bibliography and supplements were not assessed. The PDF confirms micrograms in the assay dose; text extraction incorrectly renders the Greek unit prefix.
- Attard selected inference is the introduced-tillage versus continued-no-till contrast in the upper 5 cm. The deeper layer, cessation trajectory, taxonomic mediation and in situ nitrogen budget are outside the candidate.
- The licensed Attard original and copyright-restricted Xia and Rousk materials remain private and unregistered; no shared status is claimed. Literature catalog checks and get attempts did not yield verified copies. OLS response originals remain private. The user-directed local-only Eichorst/Kuske and Romani sources also remain local.
- Rousk is only partially inspected and no graph edge is selected from it. A historical lime gradient and spatial association are not promoted to a newly randomized pH intervention.
- Bounded absence searches included hidden and ignored files in the named curation, reviews, history and research surfaces; exact source-table checks parsed the complete named tables. No exhaustive absence of other literature or ecological mechanisms is claimed.
- Separate same-agent scientific assessment, not independent peer review. Provenance tags are authorized for this goal; that approval does not imply branch publication, merge or restricted-source redistribution.
- Primary scientific observations retain their original acquisition times, hashes and access limits. Existing upstream publication notes were not freshly re-reviewed. The two target projections require two actual graph additions and two session histories; fresh applied validation remains required. The committed baseline quality gate is still running.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 stay local under user instructions. No redistribution or branch publication is implied by this assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123654Z-arable-graphs-rebased
kind: batch
repository: CultureBotAI/HabitatMech
title: 'Arable soil and arable land: scoped assay and tillage graph additions'
started_at: '2026-12-11T12:36:54Z'
finished_at: '2026-12-11T12:36:54Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate same-agent assessment of all selected source concepts
    and candidate edges, not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The source soil now resolves exactly to ENVO:00005742 and the crop-producing
  land to ENVO:01001177. Soil and land keep their respective strictly broader parents.
  Arable is a related soil synonym and Agricultural land is a broad land synonym.
  Retain the existing source-specific decisions and guarded material-parent exclusion.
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
  - path: data/habitats/terrestrial/arable_land.yaml
    sha256: 1c601ca8cda671036a89263b88fbc7e8a9e245c7a165fa27f10a9897520c78d5
    role: target
  - path: data/habitats/terrestrial/arable_soil.yaml
    sha256: d5fbc3dcbdde06d238c9a8ac7b35508400fe20b09b810a85b936b417580c0ab3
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
- target_id: ENVO:00005742
  path: data/habitats/terrestrial/arable_soil.yaml
  label: arable soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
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
- target_id: ENVO:01001177
  path: data/habitats/terrestrial/arable_land.yaml
  label: arable land
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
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
  - ENVO:00005742
  - ENVO:01001177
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
  - ENVO:00005742
  - ENVO:01001177
  summary: Observed terminal exit 0. Both current targets change only in causal_graphs;
    every other current field remains exact.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  summary: The command is running at the captured commit; no terminal result has yet
    been observed. Fresh applied gates remain required.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-alpine-arable-reviews/arable-current-records.json
  locator: Complete current records and exact source observations at 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  summary: 'The source soil now resolves exactly to ENVO:00005742 and the crop-producing
    land to ENVO:01001177. Soil and land keep their respective strictly broader parents.
    Arable is a related soil synonym and Agricultural land is a broad land synonym.
    Retain the existing source-specific decisions and guarded material-parent exclusion.
    All are ITEM-reviewed, without causal graphs, taxa or environmental-parameter
    lists. Original source observations: {"ENVO:00005742": [{"source": "GOLD", "source_id":
    "gold.ecosystem:5767", "source_label": "Arable", "source_path": "Environmental
    > Terrestrial > Soil > Arable", "mapping_predicate": "skos:exactMatch"}], "ENVO:01001177":
    [{"source": "GOLD", "source_id": "gold.ecosystem:5768", "source_label": "Agricultural
    land", "source_path": "Environmental > Terrestrial > Soil > Arable > Agricultural
    land", "mapping_predicate": "skos:exactMatch", "assertion_count": 1, "assertion_unit":
    "ORGANISM"}]}.'
  accessed_at: '2026-12-11T12:36:54Z'
  support: supports
  snapshot_sha256: 44c2212378c0f1d14091f02178a046abe90591346fb2372e9ad1c6d9ea54467a
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A00005742
  locator: Whole current OLS response and vendored arable-soil, arability-quality
    and soil-parent rows
  summary: The active arable-soil class denotes soil capable of supporting crops.
    The former condition target is not the material identity. The native soil class
    and its soil parent can be used directly.
  accessed_at: '2026-12-11T06:16:29Z'
  support: supports
  snapshot_sha256: 3a7e1b144fe763e9768f3bff7a02d6006c88685bb0df7841846eabd64ef06533
- evidence_id: E3
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/envo/terms?obo_id=ENVO%3A01001177
  locator: Whole current OLS arable-land response; exact native arable-land and ENVO:01001785
    land rows and subclass edge
  summary: The active arable-land class denotes land managed to grow crops and has
    land as its superclass. The full Agricultural land leaf under Arable matches this
    class; bare Agricultural land remains broader than the resolved identity.
  accessed_at: '2026-12-11T06:16:29Z'
  support: supports
  snapshot_sha256: 83301cac3aa69fc4c8061ec0011f6e6a4f8e6306e258f521c2d3b34036eebe57
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.5
  locator: Xia et al. 2011; complete PMC main text through Discussion and acknowledgments;
    original publisher Figure 1; supplementary Site description
  summary: Triplicate amended soil incubations support lower day-28 nitrate-N and
    higher ammonium-N with acetylene. The material came from a wheat plot in a long-standing
    wheat-maize rotation. Extractable pools are measured endpoints, without inferring
    gross process rates, field fluxes, taxon dominance or a protein-specific mechanism.
  accessed_at: '2026-12-11T06:16:29Z'
  support: supports
  snapshot_sha256: 37c37e6eddfdb1492c0d0aa482eaeb48235597313c7ac4757d7551b93ee5dae3
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1111/j.1462-2920.2009.02070.x
  locator: Attard et al. 2010; main text through acknowledgments; original PDF pages
    3 and 8, including Figure 1, field design and assay units
  summary: Introducing tillage into half of each of four historical no-till plots
    lowered surface-soil potential nitrite oxidation relative to the continued-no-till
    halves at the four subsequent sampling dates. The measured response is an ex situ
    assay; microbial abundances and community composition supply correlations rather
    than proven mediators.
  accessed_at: '2026-12-11T06:16:29Z'
  support: supports
  snapshot_sha256: f1daed7316722032f46b1d37ef44004d5d2f9e830e1192a2d838d923fb727326
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Complete thirty-record native projection after upstream identity reconciliation
  summary: Terminal exit 0 observed. These two owners receive only causal_graphs;
    their complete current non-graph fields remain exact. No identity, definition,
    synonym or parent rows are changed for these targets. The batch proof preserves
    all affected source observations apart from four separately reviewed mapping annotations
    on other targets; unrelated complete records remain unchanged.
  accessed_at: '2026-12-11T12:36:54Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
- evidence_id: E8
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2010.58
  locator: Rousk et al. 2010; repository copy cover, title, abstract, objectives and
    sampling/qPCR methods
  summary: The pH-gradient lead uses spatial samples in a long-term liming experiment.
    The inspected portion does not establish a newly replicated pH intervention for
    a causal edge. The remainder of the paper and its figures have not been assessed,
    and no graph is selected from this lead.
  accessed_at: '2026-12-11T06:16:29Z'
  support: supports
  snapshot_sha256: d11ccd0fe5335b48e41d0bd9ccf162bde32b5e0c62484df7d5d0e1428847b609
findings:
- finding_id: F4
  issue_key: arable-current-owner-experimental-graph-gap
  category: completeness
  severity: minor
  native_severity: minor
  status: open
  certainty: confirmed
  title: Inspected experimental examples are absent from the current owners
  description: The inspected acetylene incubation and introduced-tillage response
    remain absent from the respective current owners. Add the soil nitrogen-pool contrast
    and land-treatment potential-oxidation endpoint with their experimental scopes
    distinct; neither establishes field nitrogen flux or taxon-mediated causation.
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
    role: Scoped experimental graph
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  rule_id: .claude/skills/curate-causal-graphs/SKILL.md
  normalization_reason: These are bounded enrichment gaps under the active goal. Compatible
    upstream identity curation is retained; the obsolete unsaved identity findings
    are not current defects.
assessments:
- assessment_id: A1
  area: identity
  topic: Current habitat identities and broader parents
  outcome: supported
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The source soil now resolves exactly to ENVO:00005742 and the crop-producing
    land to ENVO:01001177. Soil and land keep their respective strictly broader parents.
    Arable is a related soil synonym and Agricultural land is a broad land synonym.
    Retain the existing source-specific decisions and guarded material-parent exclusion.
- assessment_id: A4
  area: evidence
  topic: Counts, source paths and triad roles
  outcome: supported
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  evidence_ids:
  - E1
  - E6
  summary: Preserve one ORGANISM assertion for the land source and omitted zero counts
    for the shallow soil source. Fully parsed named tables contained no exact BioSample
    or triad contribution for these paths. No unsupported taxon or environmental parameter
    is introduced.
- assessment_id: A5
  area: graph
  topic: Arable-soil acetylene incubation
  outcome: supported
  target_ids:
  - ENVO:00005742
  evidence_ids:
  - E4
  summary: Four nodes and three edges capture experimental context plus lower nitrate-N
    and higher ammonium-N pools at day 28. The comparison is within amended triplicate
    incubations. It does not quantify a gross nitrogen rate, in situ flux or causal
    taxonomic dominance.
- assessment_id: A6
  area: graph
  topic: Arable-land tillage intervention
  outcome: supported
  target_ids:
  - ENVO:01001177
  evidence_ids:
  - E5
  summary: Three nodes and two edges retain the land setting and the lower surface-soil
    potential nitrite-oxidation endpoint. Paired halves of four original no-till plots
    define treatment replication. Ten pooled cores are subsamples. Correlations with
    nitrite-oxidizer markers or mineralization are not causal mediation evidence.
- assessment_id: A7
  area: completeness
  topic: Evidence-backed examples with bounded coverage
  outcome: unknown
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  evidence_ids:
  - E4
  - E5
  - E8
  summary: The selected experiments support local examples, not exhaustive habitat
    mechanisms or universal directions. The Rousk pH-gradient lead remains partly
    inspected and is excluded from the graphs. No exact protein identity is warranted.
actions:
- action_id: A1
  description: Add the two inspected experiments to their current separate owners.
  finding_ids:
  - F4
  target_ids:
  - ENVO:00005742
  - ENVO:01001177
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_soil.yaml
    role: Scoped experimental graph
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/arable_land.yaml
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
- 'Xia: complete PMC main text through Discussion and acknowledgments inspected; bibliography
  not wholly inspected. Original publisher Figure 1 visually inspected. Only supplementary
  Site description and the start of DNA methods were read; the remaining 19-page supplement
  was not assessed.'
- Xia raw complete-article download returned a CAPTCHA and was rejected. A publisher
  URL ending in .pdf returned an HTML abstract page, not a PDF or full article. Original
  figure and supplementary PDF were validated separately. Saved web observations are
  derived tool evidence, not original full-text bytes.
- 'Attard: main text through acknowledgments inspected; original PDF pages 3 and 8
  visually inspected. Other figures, the full bibliography and supplements were not
  assessed. The PDF confirms micrograms in the assay dose; text extraction incorrectly
  renders the Greek unit prefix.'
- Attard selected inference is the introduced-tillage versus continued-no-till contrast
  in the upper 5 cm. The deeper layer, cessation trajectory, taxonomic mediation and
  in situ nitrogen budget are outside the candidate.
- The licensed Attard original and copyright-restricted Xia and Rousk materials remain
  private and unregistered; no shared status is claimed. Literature catalog checks
  and get attempts did not yield verified copies. OLS response originals remain private.
  The user-directed local-only Eichorst/Kuske and Romani sources also remain local.
- Rousk is only partially inspected and no graph edge is selected from it. A historical
  lime gradient and spatial association are not promoted to a newly randomized pH
  intervention.
- Bounded absence searches included hidden and ignored files in the named curation,
  reviews, history and research surfaces; exact source-table checks parsed the complete
  named tables. No exhaustive absence of other literature or ecological mechanisms
  is claimed.
- Separate same-agent scientific assessment, not independent peer review. Provenance
  tags are authorized for this goal; that approval does not imply branch publication,
  merge or restricted-source redistribution.
- Primary scientific observations retain their original acquisition times, hashes
  and access limits. Existing upstream publication notes were not freshly re-reviewed.
  The two target projections require two actual graph additions and two session histories;
  fresh applied validation remains required. The committed baseline quality gate is
  still running.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 stay local under user instructions.
  No redistribution or branch publication is implied by this assessment.
links:
- https://doi.org/10.1038/ismej.2011.5
- https://doi.org/10.1111/j.1462-2920.2009.02070.x
- https://github.com/CultureBotAI/HabitatMech/pull/2421
- https://github.com/CultureBotAI/HabitatMech/issues/2429
- https://github.com/CultureBotAI/HabitatMech/issues/2423
```
