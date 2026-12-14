# Forest soil organic horizon: applied experimental graph assessment

- Review: 20261212T092251Z-forest-soil--58a3c03e-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:19:14.136957Z
- Finished UTC: 2026-12-12T09:22:51.489450Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current experimental graph is supported within its stated habitat, treatment and measurement scope. Native identity, source units and broader-parent semantics are retained. No new curation finding was identified in this bounded assessment. Full QC and final native persistence remain pending.

## Scope And Provenance

Whole current record, seven nodes and six edges, all native identity/parent/source-label/count/history surfaces; complete Sterkenburg main Methods/Results/Discussion, Tables 1-4 and original Figures 3-4; selected Baldrian definition-context Methods/Results from a cached primary-text extraction.

Selection: Exact early soil-graph owner lacking a saved exact-target native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.037e9fd186 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml | generated | forest soil organic horizon |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.037e9fd186 | Observed terminal exit 0; .temp/soil-causal-20261210/early-forest_soil__58a3c03e-strict.log; SHA256 529bf12ac74d5530bcea3995114ce596a52114c9e624e1e872d1a9c08e6bebdd |
| overlay | passed | True | habitatmech:GOLD.037e9fd186 | Observed terminal exit 0; .temp/soil-causal-20261210/early-forest_soil__58a3c03e-overlay.log; SHA256 defaee2188ce8a4f6d33d8c3eaa200450f63d257a843236b22c33da3ad69d440 |
| Native source capture and complete graph projection | passed | True | habitatmech:GOLD.037e9fd186 | Captured inputs match current and committed bytes. The complete generated graph equals its overlay; no characteristic-taxon or parameter projection is present. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.037e9fd186 | Existing session 32292 remains active at the frozen base; no terminal success, final native persistence or completion credit is claimed. |

## Scientific And Domain Assessments

### Exact organic-horizon owner and provenance

identity: supported. Targets: habitatmech:GOLD.037e9fd186.

The full GOLD Organic layer &gt; Forest soil path supports a forest organic horizon, not generic forest soil. Node 5587 has frozen zero counts, correctly omitted from the record. No exact-path BioSample or triad row occurs in the inspected complete native tables. The ITEM decision and authored definition retain the organic-horizon genus ENVO:03600018. The displaced Forest soil leaf is suppressed as an exact synonym, while its source attestation remains verbatim.

### Six-edge field intervention and measured responses

graph: supported. Targets: habitatmech:GOLD.037e9fd186.

The study attachment and five parallel responses are supported: increased needle-litter mass loss and delta15N, reduced four-year mor potential Mn-peroxidase activity and ergosterol, and reduced ectomycorrhizal ITS2 read fraction. The latter falls from about 17% to 3% in the Results and Table 3, and remains a compositional marker. No causal chain between the response endpoints is asserted.

### Treatment scope, timing and replication

evidence: supported. Targets: habitatmech:GOLD.037e9fd186.

Trenching changes tree-root inputs and associated fungi together. Eight plots are within one forest, not eight independent forests; random allocation is not stated. Understory roots and fungi remain. Litter harvests occur after four/sixteen months of bag incubation, whereas mor assays occur four years after trenching. Plot, horizon, technical assay and harvest units remain distinct.

### Interpretation boundaries

scope: supported. Targets: habitatmech:GOLD.037e9fd186.

The graph appropriately omits measured nitrogen competition, universal guild mediation, isolated fungal-protein activity and net mor-carbon storage. The paper reports no significant net carbon-stock change and explicitly leaves overall mor decomposition and subsequent N release/C solubilization unresolved. This owner shares an experiment with other forest graph attachments; those are not independent replications.

### Supported current example and pending acceptance

completeness: supported. Targets: habitatmech:GOLD.037e9fd186.

Focused native checks and the scientific comparison support the current bounded graph. Issue #2392 remains open on the separate generic forest-soil owner; this assessment does not close it. Full QC and final native review persistence remain pending.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest_soil__58a3c03e.yaml; Whole current record, maintained overlay and all displayed history | supports | The complete graph and native context were inspected. Every edge has a cited scoped study; there are no accession-specific protein instances or characteristic-taxon activity assignments. |
| E2 | curation/decisions.tsv; Exact owner and definition rows, source-label exclusions, PATHS, GOLD inventories and native ontology parent definitions | supports | The full GOLD Organic layer &gt; Forest soil path supports a forest organic horizon, not generic forest soil. Node 5587 has frozen zero counts, correctly omitted from the record. No exact-path BioSample or triad row occurs in the inspected complete native tables. The ITEM decision and authored definition retain the organic-horizon genus ENVO:03600018. The displaced Forest soil leaf is suppressed as an exact synonym, while its source attestation remains verbatim. |
| E3 | https://doi.org/10.1038/s41396-018-0181-2; Sterkenburg et al. 2018, PMID:29880913; complete main Methods/Results/Discussion and Tables 1-4 | supports | The original PMC HTML metadata, treatment and assay passages and complete tables were checked. Eight treated and eight control plots occupied one mixed-conifer forest hectare. Tree roots were severed and barriers inserted to 0.7 m. Four soil cores per plot were pooled within horizons. Litter bags and organic-layer assays measured separate endpoints; the analysis accounts for within-plot depth dependence. |
| E4 | https://doi.org/10.1038/s41396-018-0181-2; Original Figure 3, all panels visually inspected, with legend and Tables 1/3 | supports | Four-year mor material has lower potential manganese-peroxidase activity and lower ergosterol; the one-year ergosterol response is not significant. Potential activity uses a manganese-dependent extract assay with an EDTA comparison. The assay is distinct from field carbon flux, and the biomarker is distinct from an absolute guild count. |
| E5 | https://doi.org/10.1038/s41396-018-0181-2; Original Figure 4, both panels visually inspected, with litter Methods and Table 4 | supports | Introduced pine-needle litter shows greater mass loss and more positive delta15N under trenching. The reported 11% mass-loss increase and 1.2 per mille isotopic shift summarize the treatment comparison across harvests. Table 4 gives treatment P=0.007 and P&lt;0.0001, with no significant interaction. Replication is eight except sixteen-month controls, which have six. |
| E6 | https://doi.org/10.1038/ismej.2011.95; Baldrian et al. 2012, PMID:21776033; cached primary-text provider response, PMC3260513 result; study-site Methods and horizon-description Results | supports | The preserved provider extraction explicitly separates spruce-forest litter and organic humic horizons, sampled at four locations. This supports the definition context. The separate nominal HTML download is a CAPTCHA page and was rejected as article evidence; only the valid primary-text extraction is used here. No Baldrian enzyme-activity causal edge is inferred. |

## Limits And Additional Notes

- Session 32292 remains active. This private partial assessment is not a saved native bundle, final acceptance or goal-completion credit.
- The study is one forest intervention with incompletely stated allocation and several coupled effects; it does not isolate a molecular or fungal-competition mediator.
- Original Figures 3-4 were visually inspected. Figure 2 was checked through its legend, Results and Table 3, not a fresh image inspection. Supplements and raw sequences were not independently reanalyzed.
- Baldrian definition evidence was inspected as cached primary-text extraction; the nominal original HTML file is a CAPTCHA response, not a usable full article. The record makes no causal claim from that extraction.
- The original Sterkenburg HTML, figures and Baldrian provider response have durable local pending-publication receipts. No new upload or shared-availability claim is made.
- The current generic forest-soil issue #2392 was read for scope. It concerns a different owner and does not establish a finding or resolution for this organic-horizon owner.
- No fresh exhaustive ontology search, exact protein-instance assertion, current taxonomy reclassification or iModulonDB coverage claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T092251Z-forest-soil--58a3c03e-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forest soil organic horizon: applied experimental graph assessment'
started_at: '2026-12-12T09:19:14.136957Z'
finished_at: '2026-12-12T09:22:51.489450Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment of earlier applied content,
    complete current native context and inspected primary evidence; not independent
    peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The current experimental graph is supported within its stated habitat, treatment
  and measurement scope. Native identity, source units and broader-parent semantics
  are retained. No new curation finding was identified in this bounded assessment.
  Full QC and final native persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/forest_soil__58a3c03e.yaml
    sha256: 8bbf9216c8ac5bcc5003ff344b6e6ca3c84182f5a1fb75d10ed2256c66fe3c76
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
  - path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
    sha256: 5ac0b209856ee24376d92ee9bd6e7255163f2febb91cd9ecdd5bfa8603e78865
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
  - path: history/other/forest_soil__58a3c03e/2026-12-10T154625Z-codex-gpt-6-def039.yaml
    sha256: a9cd9410137f70921f26a701641addec4e47263e4185ba6ffe7a010f47fd22b6
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.037e9fd186
  path: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  label: forest soil organic horizon
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest_soil__58a3c03e.yaml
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
  description: Whole current record, seven nodes and six edges, all native identity/parent/source-label/count/history
    surfaces; complete Sterkenburg main Methods/Results/Discussion, Tables 1-4 and
    original Figures 3-4; selected Baldrian definition-context Methods/Results from
    a cached primary-text extraction.
  selection: Exact early soil-graph owner lacking a saved exact-target native assessment
    in the hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.037e9fd186
  exclusions:
  - target: Other habitat owners, fresh ontology releases and general field-effect
      extrapolation
    reason: The assessment concerns the exact owner and the measured scope of its
      current graph.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-forest_soil__58a3c03e-strict.log;
    SHA256 529bf12ac74d5530bcea3995114ce596a52114c9e624e1e872d1a9c08e6bebdd
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/forest_soil__58a3c03e.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-forest_soil__58a3c03e-overlay.log;
    SHA256 defaee2188ce8a4f6d33d8c3eaa200450f63d257a843236b22c33da3ad69d440
- check_id: C3
  name: Native source capture and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: Captured inputs match current and committed bytes. The complete generated
    graph equals its overlay; no characteristic-taxon or parameter projection is present.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.037e9fd186
  summary: Existing session 32292 remains active at the frozen base; no terminal success,
    final native persistence or completion credit is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest_soil__58a3c03e.yaml
  locator: Whole current record, maintained overlay and all displayed history
  summary: The complete graph and native context were inspected. Every edge has a
    cited scoped study; there are no accession-specific protein instances or characteristic-taxon
    activity assignments.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: 5ac0b209856ee24376d92ee9bd6e7255163f2febb91cd9ecdd5bfa8603e78865
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact owner and definition rows, source-label exclusions, PATHS, GOLD inventories
    and native ontology parent definitions
  summary: The full GOLD Organic layer > Forest soil path supports a forest organic
    horizon, not generic forest soil. Node 5587 has frozen zero counts, correctly
    omitted from the record. No exact-path BioSample or triad row occurs in the inspected
    complete native tables. The ITEM decision and authored definition retain the organic-horizon
    genus ENVO:03600018. The displaced Forest soil leaf is suppressed as an exact
    synonym, while its source attestation remains verbatim.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: 51b54ca15698c80ec041fb90fc88bd32eef34587e8faa91396463477c9dc8613
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0181-2
  locator: Sterkenburg et al. 2018, PMID:29880913; complete main Methods/Results/Discussion
    and Tables 1-4
  summary: The original PMC HTML metadata, treatment and assay passages and complete
    tables were checked. Eight treated and eight control plots occupied one mixed-conifer
    forest hectare. Tree roots were severed and barriers inserted to 0.7 m. Four soil
    cores per plot were pooled within horizons. Litter bags and organic-layer assays
    measured separate endpoints; the analysis accounts for within-plot depth dependence.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: 5e363442e65c88bc07ae827601b0cf0de631a00f9a5714147b17f4e25984c2c0
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0181-2
  locator: Original Figure 3, all panels visually inspected, with legend and Tables
    1/3
  summary: Four-year mor material has lower potential manganese-peroxidase activity
    and lower ergosterol; the one-year ergosterol response is not significant. Potential
    activity uses a manganese-dependent extract assay with an EDTA comparison. The
    assay is distinct from field carbon flux, and the biomarker is distinct from an
    absolute guild count.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: 34c5b0f1d31c910a5629890ef372c9e292f80cc82482c20b6e5709244bc5973e
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1038/s41396-018-0181-2
  locator: Original Figure 4, both panels visually inspected, with litter Methods
    and Table 4
  summary: Introduced pine-needle litter shows greater mass loss and more positive
    delta15N under trenching. The reported 11% mass-loss increase and 1.2 per mille
    isotopic shift summarize the treatment comparison across harvests. Table 4 gives
    treatment P=0.007 and P<0.0001, with no significant interaction. Replication is
    eight except sixteen-month controls, which have six.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: 63c78d40bc303025cb2ed1671769b5f71178d3701b2cf33f8cdd7365a950ce06
- evidence_id: E6
  kind: primary_source
  reference: https://doi.org/10.1038/ismej.2011.95
  locator: Baldrian et al. 2012, PMID:21776033; cached primary-text provider response,
    PMC3260513 result; study-site Methods and horizon-description Results
  summary: The preserved provider extraction explicitly separates spruce-forest litter
    and organic humic horizons, sampled at four locations. This supports the definition
    context. The separate nominal HTML download is a CAPTCHA page and was rejected
    as article evidence; only the valid primary-text extraction is used here. No Baldrian
    enzyme-activity causal edge is inferred.
  accessed_at: '2026-12-12T09:22:51.489450Z'
  support: supports
  snapshot_sha256: b6fccaee0b2d8b5458096ef556af07341b4fc4fde60e4da6420304065c2ecbd4
assessments:
- assessment_id: A1
  area: identity
  topic: Exact organic-horizon owner and provenance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E2
  - E6
  summary: The full GOLD Organic layer > Forest soil path supports a forest organic
    horizon, not generic forest soil. Node 5587 has frozen zero counts, correctly
    omitted from the record. No exact-path BioSample or triad row occurs in the inspected
    complete native tables. The ITEM decision and authored definition retain the organic-horizon
    genus ENVO:03600018. The displaced Forest soil leaf is suppressed as an exact
    synonym, while its source attestation remains verbatim.
- assessment_id: A2
  area: graph
  topic: Six-edge field intervention and measured responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  summary: 'The study attachment and five parallel responses are supported: increased
    needle-litter mass loss and delta15N, reduced four-year mor potential Mn-peroxidase
    activity and ergosterol, and reduced ectomycorrhizal ITS2 read fraction. The latter
    falls from about 17% to 3% in the Results and Table 3, and remains a compositional
    marker. No causal chain between the response endpoints is asserted.'
- assessment_id: A3
  area: evidence
  topic: Treatment scope, timing and replication
  outcome: supported
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Trenching changes tree-root inputs and associated fungi together. Eight
    plots are within one forest, not eight independent forests; random allocation
    is not stated. Understory roots and fungi remain. Litter harvests occur after
    four/sixteen months of bag incubation, whereas mor assays occur four years after
    trenching. Plot, horizon, technical assay and harvest units remain distinct.
- assessment_id: A4
  area: scope
  topic: Interpretation boundaries
  outcome: supported
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E3
  summary: The graph appropriately omits measured nitrogen competition, universal
    guild mediation, isolated fungal-protein activity and net mor-carbon storage.
    The paper reports no significant net carbon-stock change and explicitly leaves
    overall mor decomposition and subsequent N release/C solubilization unresolved.
    This owner shares an experiment with other forest graph attachments; those are
    not independent replications.
- assessment_id: A5
  area: completeness
  topic: Supported current example and pending acceptance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.037e9fd186
  evidence_ids:
  - E1
  - E2
  - E3
  summary: 'Focused native checks and the scientific comparison support the current
    bounded graph. Issue #2392 remains open on the separate generic forest-soil owner;
    this assessment does not close it. Full QC and final native review persistence
    remain pending.'
findings: []
actions: []
limitations:
- Session 32292 remains active. This private partial assessment is not a saved native
  bundle, final acceptance or goal-completion credit.
- The study is one forest intervention with incompletely stated allocation and several
  coupled effects; it does not isolate a molecular or fungal-competition mediator.
- Original Figures 3-4 were visually inspected. Figure 2 was checked through its legend,
  Results and Table 3, not a fresh image inspection. Supplements and raw sequences
  were not independently reanalyzed.
- Baldrian definition evidence was inspected as cached primary-text extraction; the
  nominal original HTML file is a CAPTCHA response, not a usable full article. The
  record makes no causal claim from that extraction.
- The original Sterkenburg HTML, figures and Baldrian provider response have durable
  local pending-publication receipts. No new upload or shared-availability claim is
  made.
- 'The current generic forest-soil issue #2392 was read for scope. It concerns a different
  owner and does not establish a finding or resolution for this organic-horizon owner.'
- No fresh exhaustive ontology search, exact protein-instance assertion, current taxonomy
  reclassification or iModulonDB coverage claim is made.
links:
- https://doi.org/10.1038/ismej.2011.95
- https://doi.org/10.1038/s41396-018-0181-2
related_reviews: []
```
