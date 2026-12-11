# Rhizosphere soil: material identity and root-detritus diversity experiment — reconciled identities

- Review: 20261211T123955Z-rhizosphere-soil-graph-rebased
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-11T12:39:55Z
- Finished UTC: 2026-12-11T12:39:55Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The current native rhizosphere-soil definition separates soil material from the rhizosphere environmental system. Soil is the sole broader parent; the source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch annotation. The 614 ORGANISM source assertions and existing taxon associations are retained. Add the inspected Nuccio root-detritus diversity response to the existing rhizosphere-soil owner; preserve every current non-graph field.

## Scope And Provenance

Current complete records with every upstream identity delta inspected and previously reviewed graph science retained.

Selection: Explicit current owners in the proven thirty-record graph batch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92e797e11ffd4aac725da40c64c41eaaa2f72c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.067f7f5e2a | data/habitats/host_associated/soil__1a78b418.yaml | generated | rhizosphere soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Complete joint native projection | passed | True | habitatmech:GOLD.067f7f5e2a | Observed terminal exit 0; these current owners change only in causal_graphs, with all non-graph fields preserved. |
| Committed baseline full quality gate | unavailable | True | habitatmech:GOLD.067f7f5e2a | Still running at the captured commit. Fresh applied candidate gates remain required. |

## Scientific And Domain Assessments

### Root-influenced soil material

identity: supported. Targets: habitatmech:GOLD.067f7f5e2a.

The current native rhizosphere-soil definition separates soil material from the rhizosphere environmental system. Soil is the sole broader parent; the source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch annotation. The 614 ORGANISM source assertions and existing taxon associations are retained.

### Strict material genus and unqualified alias

grounding: supported. Targets: habitatmech:GOLD.067f7f5e2a.

The current native rhizosphere-soil definition separates soil material from the rhizosphere environmental system. Soil is the sole broader parent; the source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch annotation. The 614 ORGANISM source assertions and existing taxon associations are retained.

### Original units and source populations

evidence: supported. Targets: habitatmech:GOLD.067f7f5e2a.

Preserve the original 614 ORGANISM count and raw source label/path. The normalized BioSample and triad populations are contextual evidence; do not sum or substitute them. No taxon or environmental parameter is added.

### Detritus amendment and community diversity

graph: supported. Targets: habitatmech:GOLD.067f7f5e2a.

The selected day-22 within-rhizosphere contrast is supported by the original figure and experimental design. It uses three nodes and two edges, one of them contextual. The COMMUNITY node denotes the sampled assemblage; the edge states the measured Shannon-diversity response.

### Experimental scope and unresolved mechanisms

completeness: unknown. Targets: habitatmech:GOLD.067f7f5e2a.

One soil source and plant model do not establish field generality. Random allocation is not stated. Carbon, nutrient and inoculum components are not isolated, and functional-diversity, decomposition, molecular mediation and specific-taxon mechanisms remain unasserted.

## Findings

### F2: The material has no graph despite an inspected intervention example

major / open / confirmed; issue key: rhizosphere-soil-supported-causal-graph-gap.

Under the active causal-curation goal, add the bounded root-detritus amendment contrast. The baseline has no causal graph. Represent the measured diversity response as an attribute change of the sampled COMMUNITY, using a specific edge predicate; do not type a diversity index as a physicochemical parameter or promote transcript counts to decomposition rates.

## Recommended Actions And Acceptance Checks

### A1

Add the inspected Nuccio root-detritus diversity response to the existing rhizosphere-soil owner; preserve every current non-graph field.

- Apply only the pinned candidate overlays; preserve every current non-graph field and complete source observations.
- Record 1 actual graph event and 1 append-only session history; preserve stable identifiers and earlier events.
- Inspect all complete forced canaries and retain every primary-source intervention, endpoint, statistical and access limitation.
- Run required applied schema, causal, ontology, evidence, history, reproduction, site and full quality gates, inspect the entire diff and save linked applied findings. Do not claim global resolution of the endpoint-contract issue.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | .temp/soil-causal-20261210/rebased-changed-target-reviews/rhizosphere-soil-current-records-and-delta.json; Complete current records and every change since the prior scientific reading | supports | The current native rhizosphere-soil definition separates soil material from the rhizosphere environmental system. Soil is the sole broader parent; the source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch annotation. The 614 ORGANISM source assertions and existing taxon associations are retained. Every changed non-graph field and current history contribution was inspected; previous graphs, taxa and parameters are unchanged. Original source observations at this commit: {"habitatmech:GOLD.067f7f5e2a": [{"source": "GOLD", "source_id": "gold.ecosystem:5302", "source_label": "Soil", "source_path": "Host-associated &gt; Plants &gt; Roots &gt; Rhizosphere &gt; Soil", "assertion_count": 614, "assertion_unit": "ORGANISM"}]}. |
| E2 | https://www.ebi.ac.uk/ols4/api/search?q=rhizosphere&amp;ontology=envo&amp;rows=100; Whole current two-result ENVO search and exact vendored identity/subclass rows | supports | The bounded query returns rhizosphere ENVO:00005801 and rhizosphere environment ENVO:01000999. Their inspected native hierarchy is ecosystem/environmental-system rather than a separate soil material. Soil ENVO:00001998 is the supported genus. No exact material class was established by this search; this is not an exhaustive global absence claim. |
| E3 | https://doi.org/10.1073/pnas.1414592112; Edwards et al. 2015, PMID:25605935, publisher main Methods and compartment definitions; inspected main text through acknowledgments | supports | The operational rice rhizosphere sample is root-adhering soil, distinct from root surface and root interior. This supports a soil-material definition without importing rice, a fixed sampling thickness or a microbial mechanism into the generic definition. |
| E4 | https://doi.org/10.1038/s41396-019-0582-x; Nuccio et al. 2020, PMID:31953507; original main PDF Methods and Results, original Figure 2a and 2b; pages 2, 3 and 7 visually inspected | supports | Aged root detritus was mixed into the root-accessible soil layer of Avena fatua microcosms. At the final day-22 root-age timepoint, amended rhizosphere soil has higher taxonomic Shannon diversity than unamended rhizosphere soil: Figure 2a groups a versus b by Tukey HSD. Three biological replicates per treatment/timepoint; error bars one SE. Both rhizosphere groups are a in Figure 2b, so the same contrast does not establish higher functional diversity. |
| E5 | https://doi.org/10.1038/s41396-019-0582-x; Original supplementary DOCX: whole paragraph text and captions; Figure S1 raster assets and caption | supports | The sidecar design tracks marked root segments and destructively samples separate replicates at 3, 6, 12 and 22 days. Soil is excised around the roots and separated for analysis. The selected timepoint tracks root age, not an assumed duration since amendment. The inspected Methods do not state randomized allocation. Other supplement images and XLSX tables were not inspected. |
| E6 | .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json; Rebased graph-only component and complete thirty-record native projection | supports | Terminal exit 0 observed. For these current owners the proposed change affects only causal_graphs. All present source observations, definitions, parents, statuses, taxa, parameters and prior events remain exact. This scope needs 1 actual graph event and 1 session history. Earlier proposed identity rows and guards are obsolete after upstream reconciliation. |

## Limits And Additional Notes

- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed non-graph field was inspected; prior graph, taxon and parameter bytes and all captured raw input files remain unchanged. Original primary-source observations retain their actual acquisition times and hashes; upstream publication notes were not freshly re-reviewed.
- The original Nuccio main text through disclosures/acknowledgments was read, but its bibliography was not wholly reviewed. Main PDF pages 2, 3 and 7 were visually inspected. Whole supplementary paragraph text and captions were read; Figure S1 raster assets were viewed, with labels supplied by the caption. Other supplementary images, EMF graphics and separate XLSX files were not inspected.
- Native full-text acquisition returned an abstract/login HTML page from a PDF URL. It was rejected as full text and used only for verified attachment links. The separate author-hosted original PDF and publisher supplementary DOCX supplied the selected evidence.
- Automatic approval review rejected the Nuccio PDF upload because foreign copyright may apply. The user explicitly chose to keep that PDF local. It remains private and unregistered; no retry. The supplement is also private/unregistered, with no upload attempted. OLS search ingest returned exit 2, durable locally with Drive publication pending. No shared-source claim is made.
- Edwards was inspected via publisher web text without a valid original full-text download or supplementary file. Its role is boundary evidence, not a new causal edge. Nuccio provides a second direct soil-compartment example.
- The exact curation tables were searched wholly, and hidden-and-ignored-inclusive identifier/label searches covered the named curation, review, history and research surfaces. A direct hidden-and-ignored-inclusive search of maintained causal overlays found no child identifier or rhizosphere_soil label. Search scope is bounded.
- No exact protein, gene product, metabolic pathway or strain mechanism is added, so no structured gene-expression adapter result is used as causal evidence. Aggregated transcript bins in the source do not establish exact-strain activity.
- The two distinct experimental harvest groups have three biological replicates each. No unreported exact effect size, pairwise P value, field randomization or universal biodiversity benefit is claimed.
- This is same-agent review. The separate environmental rhizosphere audit is not superseded, and existing material identifiers remain distinct.
- The current projection is private and the committed baseline full gate is running. No maintained graph application, actual event, session history, terminal full pass or completion credit is claimed. Compatible upstream identity work is preserved, not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags do not authorize restricted-source redistribution or branch publication.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T123955Z-rhizosphere-soil-graph-rebased
kind: record
repository: CultureBotAI/HabitatMech
title: 'Rhizosphere soil: material identity and root-detritus diversity experiment
  — reconciled identities'
started_at: '2026-12-11T12:39:55Z'
finished_at: '2026-12-11T12:39:55Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent whole-record, native-input and original-source assessment;
    separate inspection of the experimental contrast and private proof, not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The current native rhizosphere-soil definition separates soil material from
  the rhizosphere environmental system. Soil is the sole broader parent; the source
  is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch annotation.
  The 614 ORGANISM source assertions and existing taxon associations are retained.
  Add the inspected Nuccio root-detritus diversity response to the existing rhizosphere-soil
  owner; preserve every current non-graph field.
source:
  git_revision: 92e797e11ffd4aac725da40c64c41eaaa2f72c43
  state: git_commit
  inputs:
  - path: curation/causal_graphs/rhizosphere.yaml
    sha256: 3109e36ec800dc05475eb2be73d674d70c07a536791656aec069a7b7f1c1440a
    role: context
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
  - path: curation/term_requests_excluded.tsv
    sha256: 36bc332b2b699c23df6de1006c591a822f8571d130173e84454a35dafd18fde0
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfe73ae6a3106990f00cddb0bf7852e737cf3ad28650d48817fab66104efc75
    role: context
  - path: data/habitats/host_associated/rhizosphere.yaml
    sha256: 10b4da5661405a38337e33e815d1ed38cd541d4aaf242eda6eba696337ace601
    role: context
  - path: data/habitats/host_associated/soil__1a78b418.yaml
    sha256: 28be72620b932f1c9c1d127506909694a6ba9874cd9d67ab75af9e1e1e7efa0d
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.067f7f5e2a
  path: data/habitats/host_associated/soil__1a78b418.yaml
  label: rhizosphere soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Experimental graph addition or scoped correction
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Current upstream source identity
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Current native material definition
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Existing guarded context exclusions
scope:
  description: Current complete records with every upstream identity delta inspected
    and previously reviewed graph science retained.
  selection: Explicit current owners in the proven thirty-record graph batch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.067f7f5e2a
  exclusions:
  - target: Unrelated upstream records and publication notes
    reason: Their complete scientific content was not freshly reviewed. The current
      graph intervention preserves compatible upstream curation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: .temp/soil-causal-20261210/rebased-changed-target-reviews/rhizosphere-soil-current-records-and-delta.json
  locator: Complete current records and every change since the prior scientific reading
  summary: 'The current native rhizosphere-soil definition separates soil material
    from the rhizosphere environmental system. Soil is the sole broader parent; the
    source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch
    annotation. The 614 ORGANISM source assertions and existing taxon associations
    are retained. Every changed non-graph field and current history contribution was
    inspected; previous graphs, taxa and parameters are unchanged. Original source
    observations at this commit: {"habitatmech:GOLD.067f7f5e2a": [{"source": "GOLD",
    "source_id": "gold.ecosystem:5302", "source_label": "Soil", "source_path": "Host-associated
    > Plants > Roots > Rhizosphere > Soil", "assertion_count": 614, "assertion_unit":
    "ORGANISM"}]}.'
  accessed_at: '2026-12-11T12:39:55Z'
  support: supports
  snapshot_sha256: ba96feb7833e76ceb3a28bd0591083ec6d3401a533020a5496465a32f8c4190d
- evidence_id: E2
  kind: authority
  reference: https://www.ebi.ac.uk/ols4/api/search?q=rhizosphere&ontology=envo&rows=100
  locator: Whole current two-result ENVO search and exact vendored identity/subclass
    rows
  summary: The bounded query returns rhizosphere ENVO:00005801 and rhizosphere environment
    ENVO:01000999. Their inspected native hierarchy is ecosystem/environmental-system
    rather than a separate soil material. Soil ENVO:00001998 is the supported genus.
    No exact material class was established by this search; this is not an exhaustive
    global absence claim.
  accessed_at: '2026-12-11T07:24:38Z'
  support: supports
  snapshot_sha256: 1bce21533bff81f58f851cf9e02d126028e9bb624b45474b343b2ece74108ce0
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1414592112
  locator: Edwards et al. 2015, PMID:25605935, publisher main Methods and compartment
    definitions; inspected main text through acknowledgments
  summary: The operational rice rhizosphere sample is root-adhering soil, distinct
    from root surface and root interior. This supports a soil-material definition
    without importing rice, a fixed sampling thickness or a microbial mechanism into
    the generic definition.
  accessed_at: '2026-12-11T07:24:38Z'
  support: supports
  snapshot_sha256: 6f51d5e92f5b0d1ac68bc43b8486fa47baf803acbd0be302b5de2c7e86ef4d56
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: Nuccio et al. 2020, PMID:31953507; original main PDF Methods and Results,
    original Figure 2a and 2b; pages 2, 3 and 7 visually inspected
  summary: 'Aged root detritus was mixed into the root-accessible soil layer of Avena
    fatua microcosms. At the final day-22 root-age timepoint, amended rhizosphere
    soil has higher taxonomic Shannon diversity than unamended rhizosphere soil: Figure
    2a groups a versus b by Tukey HSD. Three biological replicates per treatment/timepoint;
    error bars one SE. Both rhizosphere groups are a in Figure 2b, so the same contrast
    does not establish higher functional diversity.'
  accessed_at: '2026-12-11T07:24:38Z'
  support: supports
  snapshot_sha256: 8316bde2ce9eafd97f971c846d430f155b6e59394477803769fe49fe2a1b820f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-019-0582-x
  locator: 'Original supplementary DOCX: whole paragraph text and captions; Figure
    S1 raster assets and caption'
  summary: The sidecar design tracks marked root segments and destructively samples
    separate replicates at 3, 6, 12 and 22 days. Soil is excised around the roots
    and separated for analysis. The selected timepoint tracks root age, not an assumed
    duration since amendment. The inspected Methods do not state randomized allocation.
    Other supplement images and XLSX tables were not inspected.
  accessed_at: '2026-12-11T07:24:38Z'
  support: supports
  snapshot_sha256: 36463c09d55f7a3898c7e9f910e73a904d0811222d14b77487def35a5d4b1158
- evidence_id: E6
  kind: validation
  reference: .temp/soil-causal-20261210/next-soil-graph-batch-proof-v2.json
  locator: Rebased graph-only component and complete thirty-record native projection
  summary: Terminal exit 0 observed. For these current owners the proposed change
    affects only causal_graphs. All present source observations, definitions, parents,
    statuses, taxa, parameters and prior events remain exact. This scope needs 1 actual
    graph event and 1 session history. Earlier proposed identity rows and guards are
    obsolete after upstream reconciliation.
  accessed_at: '2026-12-11T12:39:55Z'
  support: supports
  snapshot_sha256: 4caa2f1c47e02320de086424d79165bc4eda72acc8b71aa9079267131452c844
findings:
- finding_id: F2
  issue_key: rhizosphere-soil-supported-causal-graph-gap
  category: completeness
  severity: major
  native_severity: major
  status: open
  certainty: confirmed
  title: The material has no graph despite an inspected intervention example
  description: Under the active causal-curation goal, add the bounded root-detritus
    amendment contrast. The baseline has no causal graph. Represent the measured diversity
    response as an attribute change of the sampled COMMUNITY, using a specific edge
    predicate; do not type a diversity index as a physicochemical parameter or promote
    transcript counts to decomposition rates.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: New experiment overlay at the retained slug
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  rule_id: '.claude/skills/curate-causal-graphs/SKILL.md: active corpus goal and edge-level
    support'
  normalization_reason: This is a scientific completeness gap relative to the authorized
    causal-curation goal, not a claim that the schema requires graphs for every ordinary
    record.
assessments:
- assessment_id: A1
  area: identity
  topic: Root-influenced soil material
  outcome: supported
  summary: The current native rhizosphere-soil definition separates soil material
    from the rhizosphere environmental system. Soil is the sole broader parent; the
    source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch
    annotation. The 614 ORGANISM source assertions and existing taxon associations
    are retained.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E6
- assessment_id: A2
  area: grounding
  topic: Strict material genus and unqualified alias
  outcome: supported
  summary: The current native rhizosphere-soil definition separates soil material
    from the rhizosphere environmental system. Soil is the sole broader parent; the
    source is UNGROUNDED and ITEM-reviewed without the former implicit narrowMatch
    annotation. The 614 ORGANISM source assertions and existing taxon associations
    are retained.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E6
- assessment_id: A3
  area: evidence
  topic: Original units and source populations
  outcome: supported
  summary: Preserve the original 614 ORGANISM count and raw source label/path. The
    normalized BioSample and triad populations are contextual evidence; do not sum
    or substitute them. No taxon or environmental parameter is added.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E1
  - E6
- assessment_id: A4
  area: graph
  topic: Detritus amendment and community diversity
  outcome: supported
  summary: The selected day-22 within-rhizosphere contrast is supported by the original
    figure and experimental design. It uses three nodes and two edges, one of them
    contextual. The COMMUNITY node denotes the sampled assemblage; the edge states
    the measured Shannon-diversity response.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E4
  - E5
  - E6
- assessment_id: A5
  area: completeness
  topic: Experimental scope and unresolved mechanisms
  outcome: unknown
  summary: One soil source and plant model do not establish field generality. Random
    allocation is not stated. Carbon, nutrient and inoculum components are not isolated,
    and functional-diversity, decomposition, molecular mediation and specific-taxon
    mechanisms remain unasserted.
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  evidence_ids:
  - E4
  - E5
checks:
- check_id: C1
  name: Complete joint native projection
  command: uv run python .temp/soil-causal-20261210/prove_next_soil_graph_batch_v2.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: Observed terminal exit 0; these current owners change only in causal_graphs,
    with all non-graph fields preserved.
- check_id: C2
  name: Committed baseline full quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  summary: Still running at the captured commit. Fresh applied candidate gates remain
    required.
actions:
- action_id: A1
  description: Add the inspected Nuccio root-detritus diversity response to the existing
    rhizosphere-soil owner; preserve every current non-graph field.
  finding_ids:
  - F2
  target_ids:
  - habitatmech:GOLD.067f7f5e2a
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/soil__1a78b418.yaml
    role: Scoped experimental graph
  generator: src/habitatmech/seed.py; scripts/render_pages.py
  acceptance_checks:
  - Apply only the pinned candidate overlays; preserve every current non-graph field
    and complete source observations.
  - Record 1 actual graph event and 1 append-only session history; preserve stable
    identifiers and earlier events.
  - Inspect all complete forced canaries and retain every primary-source intervention,
    endpoint, statistical and access limitation.
  - Run required applied schema, causal, ontology, evidence, history, reproduction,
    site and full quality gates, inspect the entire diff and save linked applied findings.
    Do not claim global resolution of the endpoint-contract issue.
limitations:
- Current-record reassessment at 92e797e11ffd4aac725da40c64c41eaaa2f72c43. Every changed
  non-graph field was inspected; prior graph, taxon and parameter bytes and all captured
  raw input files remain unchanged. Original primary-source observations retain their
  actual acquisition times and hashes; upstream publication notes were not freshly
  re-reviewed.
- The original Nuccio main text through disclosures/acknowledgments was read, but
  its bibliography was not wholly reviewed. Main PDF pages 2, 3 and 7 were visually
  inspected. Whole supplementary paragraph text and captions were read; Figure S1
  raster assets were viewed, with labels supplied by the caption. Other supplementary
  images, EMF graphics and separate XLSX files were not inspected.
- Native full-text acquisition returned an abstract/login HTML page from a PDF URL.
  It was rejected as full text and used only for verified attachment links. The separate
  author-hosted original PDF and publisher supplementary DOCX supplied the selected
  evidence.
- Automatic approval review rejected the Nuccio PDF upload because foreign copyright
  may apply. The user explicitly chose to keep that PDF local. It remains private
  and unregistered; no retry. The supplement is also private/unregistered, with no
  upload attempted. OLS search ingest returned exit 2, durable locally with Drive
  publication pending. No shared-source claim is made.
- Edwards was inspected via publisher web text without a valid original full-text
  download or supplementary file. Its role is boundary evidence, not a new causal
  edge. Nuccio provides a second direct soil-compartment example.
- The exact curation tables were searched wholly, and hidden-and-ignored-inclusive
  identifier/label searches covered the named curation, review, history and research
  surfaces. A direct hidden-and-ignored-inclusive search of maintained causal overlays
  found no child identifier or rhizosphere_soil label. Search scope is bounded.
- No exact protein, gene product, metabolic pathway or strain mechanism is added,
  so no structured gene-expression adapter result is used as causal evidence. Aggregated
  transcript bins in the source do not establish exact-strain activity.
- The two distinct experimental harvest groups have three biological replicates each.
  No unreported exact effect size, pairwise P value, field randomization or universal
  biodiversity benefit is claimed.
- This is same-agent review. The separate environmental rhizosphere audit is not superseded,
  and existing material identifiers remain distinct.
- The current projection is private and the committed baseline full gate is running.
  No maintained graph application, actual event, session history, terminal full pass
  or completion credit is claimed. Compatible upstream identity work is preserved,
  not repeated.
- Eichorst and Kuske 2012, Romani 2006 and Nuccio 2020 remain local. Provenance tags
  do not authorize restricted-source redistribution or branch publication.
links:
- https://doi.org/10.1073/pnas.1414592112
- https://doi.org/10.1038/s41396-019-0582-x
```
