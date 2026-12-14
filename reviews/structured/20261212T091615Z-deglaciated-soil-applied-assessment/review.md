# Deglaciated soil: applied graph assessment

- Review: 20261212T091615Z-deglaciated-soil-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:11:10.597656Z
- Finished UTC: 2026-12-12T09:16:15.440857Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two carbon-source edges are supported by the inspected original Methods and Results within the site-A slurry-incubation scope. The corrected soil definition and guarded removal of the glacier context parent agree with the material identity. Figure 4 was read as a legend and discussed in the Results, but a fresh visual inspection could not be completed. Full QC and final persistence remain pending.

## Scope And Provenance

Whole current record and overlay, three nodes and two isotope-tracing edges; exact native source/definition/parent rows and all four history records; original article identity, Introduction, relevant Results/Discussion and complete main Methods. Figure 4 legend read; image retrieval unsuccessful.

Selection: Exact early soil-graph owner without a saved native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.8fb6349ffa | data/habitats/terrestrial/deglaciated_soil.yaml | generated | deglaciated soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.8fb6349ffa | Observed terminal exit 0; .temp/soil-causal-20261210/early-deglaciated-strict.log; SHA256 fd687b453d6bbd81e7ed3c13c4a4a0d9718bdde1d71195a4f2e14973cdb9b36b |
| overlay | passed | True | habitatmech:GOLD.8fb6349ffa | Observed terminal exit 0; .temp/soil-causal-20261210/early-deglaciated-overlay.log; SHA256 2f62bdf8f96b6e236a982373e4bef8a38b835e775b47ed7c40927c8585fc2ce7 |
| Native capture, committed bytes and complete graph projection | passed | True | habitatmech:GOLD.8fb6349ffa | All captured native inputs match the current files and declared commit. The complete generated graph equals its overlay. The original article hashes match existing literature ingestion receipts. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.8fb6349ffa | Session 32292 is still active at the frozen base. No final acceptance or completion credit is claimed. |
| Fresh visual inspection of original Figure 4 | skipped | False | habitatmech:GOLD.8fb6349ffa | The original Results and figure legend were read; public image retrieval returned HTTP 403. No visual inspection or raw-data reanalysis is claimed. |

## Scientific And Domain Assessments

### Native definition, strictly broader soil parent and source scope

identity: supported. Targets: habitatmech:GOLD.8fb6349ffa.

The single GOLD path identifies deglaciated soil, node 8390. Its frozen zero counts are correctly omitted, and no later exact-path BioSample or triad row was found in the inspected complete tables. The ITEM decision, authored soil genus and scoped glacier-retreat synonym agree. The excluded Glacier contribution is setting context rather than a superclass of soil; the independent soil genus is preserved. This does not repeat an exhaustive ontology search.

### Two isotope-traced carbon flows

graph: supported. Targets: habitatmech:GOLD.8fb6349ffa.

The fungal and bacterial DNA endpoints are supported by labeled versus unlabeled amino-acid incubations and density-gradient/qPCR measurements. The graph asserts entry of amino-acid-derived carbon into DNA, not direct uptake of intact molecules, transporter identity or an isolated enzyme reaction. Secondary microbial processing is explicitly allowed.

### Replication and inference limits

evidence: supported. Targets: habitatmech:GOLD.8fb6349ffa.

Low biomass limited site-A fractionation and taxon-specific analyses to a single replicate. Technical replication at site C cannot be transferred to site A. The graph appropriately avoids a clay-caused reduction, general fungal dominance, field carbon-storage rate or taxon-specific storage mechanism. The Figure 4 legend and Results support qualitative labeling; its image remains uninspected in this assessment.

### Supported bounded example and pending gates

completeness: supported. Targets: habitatmech:GOLD.8fb6349ffa.

The graph and native context are scientifically supported at the stated scope, and focused schema/overlay checks pass. A fresh original-image check, full QC and final native persistence remain outstanding; this assessment supplies no completion credit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/deglaciated_soil.yaml; Whole current record, complete overlay and append-only history | supports | The entire generated record and maintained graph were read, including native identity, parents, synonyms, source attestations and curation events. |
| E2 | curation/decisions.tsv; Exact target/source and parent rows, native ontology rows, source counts and paths | supports | Exact rows were read from authoritative curation and frozen inventories. Source counts retain their native units; later BioSample and triad aggregates are not substituted for the original organism counts. |
| E3 | https://doi.org/10.1073/pnas.2402689121; Trejos-Espeleta et al. 2024, PMID:38954550, PMC11252988; original JATS metadata, Introduction, main Methods and relevant Results | supports | Site A is recently exposed surface rock flour/pioneer soil in the Midtre Lovenbreen forefield. Two grams wet material received a seventeen-amino-acid mixture at 80 micrograms/g and was incubated as an aerobic slurry at 4 C in darkness. Seven-day fungal 18S and bacterial 16S DNA labeling was reported with and without the added clays. The authors explicitly treat the substrate-amended activity as potential, not an in situ rate. |
| E4 | https://europepmc.org/articles/PMC11252988/bin/pnas.2402689121fig04.jpg; Figure retrieval and catalog checks, 2026-12-12 | context_only | The publication catalog returned the existing XML. A separate figure-artifact catalog query returned an empty object, while get failed with exit 1. The public figure request returned HTTP 403; no image was promoted or ingested. This provides access-status context, not scientific evidence. |

## Limits And Additional Notes

- Full QC session 32292 remains active. This private partial assessment is not a saved native bundle, final acceptance or completion credit.
- Figure 4 was not visually inspected in this assessment. The quantitative interpretation relies on the inspected original Results and Methods; the graph retains only qualitative carbon-source edges.
- Site-A DNA yield and replication are limited. The tracer does not isolate direct uptake or prove a replicated clay-treatment effect.
- No supplementary-file or raw-sequence reanalysis was performed. Original main Methods were read directly from the validated JATS.
- The original XML has a durable local pending-publication receipt. No new source was acquired, uploaded or reported shared.
- The curated definition is assessed against the present source and evidence; no fresh exhaustive ontology search is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T091615Z-deglaciated-soil-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Deglaciated soil: applied graph assessment'
started_at: '2026-12-12T09:11:10.597656Z'
finished_at: '2026-12-12T09:16:15.440857Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent assessment of earlier applied content against current
    native inputs and inspected primary evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The two carbon-source edges are supported by the inspected original Methods
  and Results within the site-A slurry-incubation scope. The corrected soil definition
  and guarded removal of the glacier context parent agree with the material identity.
  Figure 4 was read as a legend and discussed in the Results, but a fresh visual inspection
  could not be completed. Full QC and final persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/deglaciated_soil.yaml
    sha256: 9d7d1c4ec351563d90faae626f36e7446c59390ab8b6c53a68237db7a578cf95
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
  - path: data/habitats/terrestrial/deglaciated_soil.yaml
    sha256: ef258fe97e1581a0b0a88ab06be633b7fe76eff3cd246ce4269ba008f3bb4ae0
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
  - path: data/raw/madin_habitat_taxa.tsv
    sha256: d30854cfcffca0405914d04071ac47053938d354d5df250125843131b7c91fd7
    role: context
  - path: data/raw/madin_habitats.tsv
    sha256: 2ae1756f40242600365c49bfbdada4bce5fc8b86630426bb34892f055e5a5c93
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
  - path: history/other/deglaciated_soil/2026-12-10T111444Z-codex-gpt-6-b879c3.yaml
    sha256: f9b93830d0c3ccdff30ae1b3273709171ffd5effe0bfce172e94584a3c2fd6f2
    role: context
  - path: history/other/deglaciated_soil/2026-12-10T111525Z-codex-gpt-6-11fd3d.yaml
    sha256: 10923b00e2abb2f235a1e2ae674786ce7d8c6678b1c9fd68e7a4e3adee09e02b
    role: context
  - path: history/other/deglaciated_soil/2026-12-10T111531Z-codex-gpt-6-ca319d.yaml
    sha256: 3b27ff67150c9d996114d35473a0aca1a02d70c04827b4faafdb7edf8005c2df
    role: context
  - path: history/other/deglaciated_soil/2026-12-10T121732Z-codex-gpt-6-c55326.yaml
    sha256: 72f78235e3421fa852cdd3d7fe47114e730a0694074370c48e56b0ba597158ac
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.8fb6349ffa
  path: data/habitats/terrestrial/deglaciated_soil.yaml
  label: deglaciated soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/deglaciated_soil.yaml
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
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Exact native graph, identity, hierarchy or source provenance input
scope:
  description: Whole current record and overlay, three nodes and two isotope-tracing
    edges; exact native source/definition/parent rows and all four history records;
    original article identity, Introduction, relevant Results/Discussion and complete
    main Methods. Figure 4 legend read; image retrieval unsuccessful.
  selection: Exact early soil-graph owner without a saved native assessment in the
    hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.8fb6349ffa
  exclusions:
  - target: Other habitat owners, field-effect extrapolation and fresh ontology/taxonomy
      releases
    reason: The assessment concerns the exact current owner and declared experiment/model
      scope.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/deglaciated_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-deglaciated-strict.log;
    SHA256 fd687b453d6bbd81e7ed3c13c4a4a0d9718bdde1d71195a4f2e14973cdb9b36b
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/deglaciated_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-deglaciated-overlay.log;
    SHA256 2f62bdf8f96b6e236a982373e4bef8a38b835e775b47ed7c40927c8585fc2ce7
- check_id: C3
  name: Native capture, committed bytes and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: All captured native inputs match the current files and declared commit.
    The complete generated graph equals its overlay. The original article hashes match
    existing literature ingestion receipts.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: Session 32292 is still active at the frozen base. No final acceptance or
    completion credit is claimed.
- check_id: C5
  name: Fresh visual inspection of original Figure 4
  status: skipped
  required: false
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  summary: The original Results and figure legend were read; public image retrieval
    returned HTTP 403. No visual inspection or raw-data reanalysis is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/deglaciated_soil.yaml
  locator: Whole current record, complete overlay and append-only history
  summary: The entire generated record and maintained graph were read, including native
    identity, parents, synonyms, source attestations and curation events.
  accessed_at: '2026-12-12T09:16:15.440857Z'
  support: supports
  snapshot_sha256: ef258fe97e1581a0b0a88ab06be633b7fe76eff3cd246ce4269ba008f3bb4ae0
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact target/source and parent rows, native ontology rows, source counts
    and paths
  summary: Exact rows were read from authoritative curation and frozen inventories.
    Source counts retain their native units; later BioSample and triad aggregates
    are not substituted for the original organism counts.
  accessed_at: '2026-12-12T09:16:15.440857Z'
  support: supports
  snapshot_sha256: b18f4533e68217da51856c1957e95b81d1be40522da2bee766d500d8cf798a84
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2402689121
  locator: Trejos-Espeleta et al. 2024, PMID:38954550, PMC11252988; original JATS
    metadata, Introduction, main Methods and relevant Results
  summary: Site A is recently exposed surface rock flour/pioneer soil in the Midtre
    Lovenbreen forefield. Two grams wet material received a seventeen-amino-acid mixture
    at 80 micrograms/g and was incubated as an aerobic slurry at 4 C in darkness.
    Seven-day fungal 18S and bacterial 16S DNA labeling was reported with and without
    the added clays. The authors explicitly treat the substrate-amended activity as
    potential, not an in situ rate.
  accessed_at: '2026-12-12T09:16:15.440857Z'
  support: supports
  snapshot_sha256: 1c6b816e52cb88873097f91b13d2ba1c94518e8385eeed36f7c8f706c88009a9
- evidence_id: E4
  kind: validation
  reference: https://europepmc.org/articles/PMC11252988/bin/pnas.2402689121fig04.jpg
  locator: Figure retrieval and catalog checks, 2026-12-12
  summary: The publication catalog returned the existing XML. A separate figure-artifact
    catalog query returned an empty object, while get failed with exit 1. The public
    figure request returned HTTP 403; no image was promoted or ingested. This provides
    access-status context, not scientific evidence.
  accessed_at: '2026-12-12T09:16:15.440857Z'
  support: context_only
  snapshot_sha256: 6f2f28cf1b578503a91ddd24c1eace5273d90a9093b0fd106dc1547c804cf18a
assessments:
- assessment_id: A1
  area: identity
  topic: Native definition, strictly broader soil parent and source scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The single GOLD path identifies deglaciated soil, node 8390. Its frozen
    zero counts are correctly omitted, and no later exact-path BioSample or triad
    row was found in the inspected complete tables. The ITEM decision, authored soil
    genus and scoped glacier-retreat synonym agree. The excluded Glacier contribution
    is setting context rather than a superclass of soil; the independent soil genus
    is preserved. This does not repeat an exhaustive ontology search.
- assessment_id: A2
  area: graph
  topic: Two isotope-traced carbon flows
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  evidence_ids:
  - E1
  - E3
  summary: The fungal and bacterial DNA endpoints are supported by labeled versus
    unlabeled amino-acid incubations and density-gradient/qPCR measurements. The graph
    asserts entry of amino-acid-derived carbon into DNA, not direct uptake of intact
    molecules, transporter identity or an isolated enzyme reaction. Secondary microbial
    processing is explicitly allowed.
- assessment_id: A3
  area: evidence
  topic: Replication and inference limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  evidence_ids:
  - E1
  - E3
  summary: Low biomass limited site-A fractionation and taxon-specific analyses to
    a single replicate. Technical replication at site C cannot be transferred to site
    A. The graph appropriately avoids a clay-caused reduction, general fungal dominance,
    field carbon-storage rate or taxon-specific storage mechanism. The Figure 4 legend
    and Results support qualitative labeling; its image remains uninspected in this
    assessment.
- assessment_id: A4
  area: completeness
  topic: Supported bounded example and pending gates
  outcome: supported
  target_ids:
  - habitatmech:GOLD.8fb6349ffa
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The graph and native context are scientifically supported at the stated
    scope, and focused schema/overlay checks pass. A fresh original-image check, full
    QC and final native persistence remain outstanding; this assessment supplies no
    completion credit.
findings: []
actions: []
limitations:
- Full QC session 32292 remains active. This private partial assessment is not a saved
  native bundle, final acceptance or completion credit.
- Figure 4 was not visually inspected in this assessment. The quantitative interpretation
  relies on the inspected original Results and Methods; the graph retains only qualitative
  carbon-source edges.
- Site-A DNA yield and replication are limited. The tracer does not isolate direct
  uptake or prove a replicated clay-treatment effect.
- No supplementary-file or raw-sequence reanalysis was performed. Original main Methods
  were read directly from the validated JATS.
- The original XML has a durable local pending-publication receipt. No new source
  was acquired, uploaded or reported shared.
- The curated definition is assessed against the present source and evidence; no fresh
  exhaustive ontology search is claimed.
links:
- https://doi.org/10.1073/pnas.2402689121
related_reviews: []
```
