# Temperate forest mineral soil: applied experimental graph assessment

- Review: 20261212T092259Z-mineral-soil--5474c25b-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:19:17.584384Z
- Finished UTC: 2026-12-12T09:22:59.891888Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current experimental graph is supported within its stated habitat, treatment and measurement scope. Native identity, source units and broader-parent semantics are retained. No new curation finding was identified in this bounded assessment. Full QC and final native persistence remain pending.

## Scope And Provenance

Whole current record, four nodes and three edges, native identity/parent/source-label/count/history surfaces; Zosso original publisher XML main Methods/Results and original PDF pages 482-483; Uroz definition-context sampling Methods and Table 1.

Selection: Exact early soil-graph owner lacking a saved exact-target native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.ff82e6ad1b | data/habitats/terrestrial/mineral_soil__5474c25b.yaml | generated | temperate forest mineral soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.ff82e6ad1b | Observed terminal exit 0; .temp/soil-causal-20261210/early-mineral_soil__5474c25b-strict.log; SHA256 faca41b1fad7703d9309e20a07052b83019c7a5eb9a80513d26c3bf26adc082d |
| overlay | passed | True | habitatmech:GOLD.ff82e6ad1b | Observed terminal exit 0; .temp/soil-causal-20261210/early-mineral_soil__5474c25b-overlay.log; SHA256 0520f532dfae911c0473d3cf29e733ae931de8714c60c01739e192b61ea7e6ea |
| Native source capture and complete graph projection | passed | True | habitatmech:GOLD.ff82e6ad1b | Captured inputs match current and committed bytes. The complete generated graph equals its overlay; no characteristic-taxon or parameter projection is present. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.ff82e6ad1b | Existing session 32292 remains active at the frozen base; no terminal success, final native persistence or completion credit is claimed. |

## Scientific And Domain Assessments

### Temperate forest mineral material and native source units

identity: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

The full GOLD Temperate forest &gt; Mineral soil path supports the minted material owner. Node 6013 contributes nine ORGANISM assertions. Later inventory coverage is 354 BioSamples and 273 complete triads, not replacement organism counts. The ITEM decision and REPLACE-mode definition retain soil as a broader material genus. The unqualified Mineral soil leaf remains only in its verbatim source attestation, not as an exact synonym of the narrower owner.

### Three depth-qualified treatment responses

graph: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

The supported endpoints are lower 30-90 cm PLFA concentration (P&lt;0.01, F=9.69), lower 50-90 cm core-lipid brGDGT concentration (P&lt;0.01, F=12.13), and a lower anteiso/iso PLFA ratio in the profile model (P=0.01, F=7.44). The brGDGT whole-profile comparison is not significant (P=0.28). These are distinct measured endpoints, not evidence that one caused another.

### Design and statistical scope

evidence: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

Three paired blocks and one sampling date support a limited field-treatment contrast. Models include block, treatment, depth and their interaction. Section 2.3 states that some depth subsets were selected after significant interactions or visual plot inspection; the subset results should therefore retain exploratory, conditional interpretation rather than being presented as prespecified tests. No independent reanalysis or multiplicity adjustment is claimed.

### Proxy measurements and coupled field effects

scope: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

The treatment includes accompanying drying and carbon changes. PLFAs are not cell counts, brGDGT abundance does not uniquely identify necromass turnover, and anteiso/iso changes do not isolate membrane adaptation from community composition. The nonsignificant fumigation biomass-carbon response is retained. Separate carbon-stock/respiration analyses are not converted into downstream edges.

### Supported current example and remaining acceptance

completeness: supported. Targets: habitatmech:GOLD.ff82e6ad1b.

The whole current graph and native context agree with the cited bounded example, and focused strict/overlay checks pass. No new curation finding was identified. Full QC and final native review persistence remain pending.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/mineral_soil__5474c25b.yaml; Whole current record, maintained overlay and all displayed history | supports | The complete graph and native context were inspected. Every edge has a cited scoped study; there are no accession-specific protein instances or characteristic-taxon activity assignments. |
| E2 | curation/decisions.tsv; Exact owner and definition rows, source-label exclusions, PATHS, GOLD inventories and native ontology parent definitions | supports | The full GOLD Temperate forest &gt; Mineral soil path supports the minted material owner. Node 6013 contributes nine ORGANISM assertions. Later inventory coverage is 354 BioSamples and 273 complete triads, not replacement organism counts. The ITEM decision and REPLACE-mode definition retain soil as a broader material genus. The unqualified Mineral soil leaf remains only in its verbatim source attestation, not as an exact synonym of the narrower owner. |
| E3 | https://doi.org/10.5194/soil-7-477-2021; Zosso et al. 2021; original publisher XML, complete sections 2 and 3 | supports | Three paired blocks at Blodgett compare warmed and control plots after 4.5 years. The organic horizon was removed and mineral soil sampled to 90 cm in ten-centimetre intervals. The treatment maintained about +4 C at 20-100 cm and +2.6 C above 20 cm. PLFA and core-lipid brGDGT concentrations and anteiso/iso composition are measured proxies; microbial biomass carbon has no significant treatment response. |
| E4 | https://doi.org/10.5194/soil-7-477-2021; Original publisher PDF pages 482-483, Figures 1-4 visually inspected; sections 3.3-3.4 and adjacent Discussion | supports | Figure 1 distinguishes the depth patterns in biomass carbon, PLFAs and brGDGTs. Figure 3 shows lower anteiso/iso ratio in the profile analysis. The Results support 28% lower PLFAs over 30-90 cm, reduced brGDGTs over 50-90 cm, and a profile-level ratio response. No per-depth significance is inferred from error bars, and the whole-profile brGDGT result is not significant. |
| E5 | https://doi.org/10.1371/journal.pone.0055929; Uroz et al. 2013, PMID:23418476; original HTML metadata, site/sampling Methods and complete Table 1 | supports | Breuil-Chenue spruce-plantation cores were separated into organic 0-10 cm and mineral 10-20 cm samples after excluding litter. The mineral horizon contains 26.4 g carbon/kg, supporting mineral-dominated rather than wholly inorganic soil. This site supplies definition context; it is not the Blodgett warming experiment. |

## Limits And Additional Notes

- Session 32292 remains active. This private partial assessment is not a saved native bundle, final acceptance or goal-completion credit.
- This is one sampling date after 4.5 years in three plot pairs at one site. It does not establish general climate feedback or among-site invariance.
- Depth subsets were selected after interaction testing or visual inspection. The reported subset statistics retain that exploratory selection limitation.
- Complete main Methods and Results were read from original publisher XML, and original PDF pages 482-483 were visually inspected. No raw-data reanalysis or complete supplementary-file audit was performed.
- Uroz provides separate definition context, not experimental evidence for the Blodgett warming response. Its article has a verified shared receipt; Zosso XML and PDF last returned durable local pending-publication receipts. These are historical receipts, not a new cloud-availability check.
- No fresh exhaustive ontology search, exact protein-instance assertion, current taxonomy reclassification or iModulonDB coverage claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T092259Z-mineral-soil--5474c25b-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Temperate forest mineral soil: applied experimental graph assessment'
started_at: '2026-12-12T09:19:17.584384Z'
finished_at: '2026-12-12T09:22:59.891888Z'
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
  - path: curation/causal_graphs/mineral_soil__5474c25b.yaml
    sha256: 5922af23373f8511336f00f1c8ce98e71e89e00599c30cdd55487050a814fbc4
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
  - path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
    sha256: b7624013f63261b25c542b354dde652c6f7724d45fa758d86456dcdbf59e2dda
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
  - path: history/other/mineral_soil__5474c25b/2026-12-10T111453Z-codex-gpt-6-e742da.yaml
    sha256: 5cd0127a30c00346c7df9a61a38622347f594e3b3700704d598291b73b10dca6
    role: context
  - path: history/other/mineral_soil__5474c25b/2026-12-10T111521Z-codex-gpt-6-5c9c6e.yaml
    sha256: 969cc074fc3964c2a3f09f703315777459d6b728e58bb5e211ae4dcf90a9beb0
    role: context
  - path: history/other/mineral_soil__5474c25b/2026-12-10T121738Z-codex-gpt-6-e3947f.yaml
    sha256: d9ee968c24ecdc684345af1f9b346362f6d22e282e9498765063496c12160ef5
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.ff82e6ad1b
  path: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  label: temperate forest mineral soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/mineral_soil__5474c25b.yaml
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
  description: Whole current record, four nodes and three edges, native identity/parent/source-label/count/history
    surfaces; Zosso original publisher XML main Methods/Results and original PDF pages
    482-483; Uroz definition-context sampling Methods and Table 1.
  selection: Exact early soil-graph owner lacking a saved exact-target native assessment
    in the hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  exclusions:
  - target: Other habitat owners, fresh ontology releases and general field-effect
      extrapolation
    reason: The assessment concerns the exact owner and the measured scope of its
      current graph.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-mineral_soil__5474c25b-strict.log;
    SHA256 faca41b1fad7703d9309e20a07052b83019c7a5eb9a80513d26c3bf26adc082d
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/mineral_soil__5474c25b.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-mineral_soil__5474c25b-overlay.log;
    SHA256 0520f532dfae911c0473d3cf29e733ae931de8714c60c01739e192b61ea7e6ea
- check_id: C3
  name: Native source capture and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: Captured inputs match current and committed bytes. The complete generated
    graph equals its overlay; no characteristic-taxon or parameter projection is present.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  summary: Existing session 32292 remains active at the frozen base; no terminal success,
    final native persistence or completion credit is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/mineral_soil__5474c25b.yaml
  locator: Whole current record, maintained overlay and all displayed history
  summary: The complete graph and native context were inspected. Every edge has a
    cited scoped study; there are no accession-specific protein instances or characteristic-taxon
    activity assignments.
  accessed_at: '2026-12-12T09:22:59.891888Z'
  support: supports
  snapshot_sha256: b7624013f63261b25c542b354dde652c6f7724d45fa758d86456dcdbf59e2dda
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact owner and definition rows, source-label exclusions, PATHS, GOLD inventories
    and native ontology parent definitions
  summary: The full GOLD Temperate forest > Mineral soil path supports the minted
    material owner. Node 6013 contributes nine ORGANISM assertions. Later inventory
    coverage is 354 BioSamples and 273 complete triads, not replacement organism counts.
    The ITEM decision and REPLACE-mode definition retain soil as a broader material
    genus. The unqualified Mineral soil leaf remains only in its verbatim source attestation,
    not as an exact synonym of the narrower owner.
  accessed_at: '2026-12-12T09:22:59.891888Z'
  support: supports
  snapshot_sha256: 51b54ca15698c80ec041fb90fc88bd32eef34587e8faa91396463477c9dc8613
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-477-2021
  locator: Zosso et al. 2021; original publisher XML, complete sections 2 and 3
  summary: Three paired blocks at Blodgett compare warmed and control plots after
    4.5 years. The organic horizon was removed and mineral soil sampled to 90 cm in
    ten-centimetre intervals. The treatment maintained about +4 C at 20-100 cm and
    +2.6 C above 20 cm. PLFA and core-lipid brGDGT concentrations and anteiso/iso
    composition are measured proxies; microbial biomass carbon has no significant
    treatment response.
  accessed_at: '2026-12-12T09:22:59.891888Z'
  support: supports
  snapshot_sha256: f5c338abb5ee086088adca1b57cfe9880f4aac80b38bbe8b24a9568bc38bfc4d
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.5194/soil-7-477-2021
  locator: Original publisher PDF pages 482-483, Figures 1-4 visually inspected; sections
    3.3-3.4 and adjacent Discussion
  summary: Figure 1 distinguishes the depth patterns in biomass carbon, PLFAs and
    brGDGTs. Figure 3 shows lower anteiso/iso ratio in the profile analysis. The Results
    support 28% lower PLFAs over 30-90 cm, reduced brGDGTs over 50-90 cm, and a profile-level
    ratio response. No per-depth significance is inferred from error bars, and the
    whole-profile brGDGT result is not significant.
  accessed_at: '2026-12-12T09:22:59.891888Z'
  support: supports
  snapshot_sha256: ad940f8a73da7e32ff60c77b46bb54eda5b2b1122e3eef6c607818580a2e4b0f
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pone.0055929
  locator: Uroz et al. 2013, PMID:23418476; original HTML metadata, site/sampling
    Methods and complete Table 1
  summary: Breuil-Chenue spruce-plantation cores were separated into organic 0-10
    cm and mineral 10-20 cm samples after excluding litter. The mineral horizon contains
    26.4 g carbon/kg, supporting mineral-dominated rather than wholly inorganic soil.
    This site supplies definition context; it is not the Blodgett warming experiment.
  accessed_at: '2026-12-12T09:22:59.891888Z'
  support: supports
  snapshot_sha256: c3e451ea89c1676d759b3c55b6121aa20119b7b79459749041959bdbca6595f8
assessments:
- assessment_id: A1
  area: identity
  topic: Temperate forest mineral material and native source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The full GOLD Temperate forest > Mineral soil path supports the minted
    material owner. Node 6013 contributes nine ORGANISM assertions. Later inventory
    coverage is 354 BioSamples and 273 complete triads, not replacement organism counts.
    The ITEM decision and REPLACE-mode definition retain soil as a broader material
    genus. The unqualified Mineral soil leaf remains only in its verbatim source attestation,
    not as an exact synonym of the narrower owner.
- assessment_id: A2
  area: graph
  topic: Three depth-qualified treatment responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The supported endpoints are lower 30-90 cm PLFA concentration (P<0.01,
    F=9.69), lower 50-90 cm core-lipid brGDGT concentration (P<0.01, F=12.13), and
    a lower anteiso/iso PLFA ratio in the profile model (P=0.01, F=7.44). The brGDGT
    whole-profile comparison is not significant (P=0.28). These are distinct measured
    endpoints, not evidence that one caused another.
- assessment_id: A3
  area: evidence
  topic: Design and statistical scope
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E3
  - E4
  summary: Three paired blocks and one sampling date support a limited field-treatment
    contrast. Models include block, treatment, depth and their interaction. Section
    2.3 states that some depth subsets were selected after significant interactions
    or visual plot inspection; the subset results should therefore retain exploratory,
    conditional interpretation rather than being presented as prespecified tests.
    No independent reanalysis or multiplicity adjustment is claimed.
- assessment_id: A4
  area: scope
  topic: Proxy measurements and coupled field effects
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The treatment includes accompanying drying and carbon changes. PLFAs are
    not cell counts, brGDGT abundance does not uniquely identify necromass turnover,
    and anteiso/iso changes do not isolate membrane adaptation from community composition.
    The nonsignificant fumigation biomass-carbon response is retained. Separate carbon-stock/respiration
    analyses are not converted into downstream edges.
- assessment_id: A5
  area: completeness
  topic: Supported current example and remaining acceptance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.ff82e6ad1b
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The whole current graph and native context agree with the cited bounded
    example, and focused strict/overlay checks pass. No new curation finding was identified.
    Full QC and final native review persistence remain pending.
findings: []
actions: []
limitations:
- Session 32292 remains active. This private partial assessment is not a saved native
  bundle, final acceptance or goal-completion credit.
- This is one sampling date after 4.5 years in three plot pairs at one site. It does
  not establish general climate feedback or among-site invariance.
- Depth subsets were selected after interaction testing or visual inspection. The
  reported subset statistics retain that exploratory selection limitation.
- Complete main Methods and Results were read from original publisher XML, and original
  PDF pages 482-483 were visually inspected. No raw-data reanalysis or complete supplementary-file
  audit was performed.
- Uroz provides separate definition context, not experimental evidence for the Blodgett
  warming response. Its article has a verified shared receipt; Zosso XML and PDF last
  returned durable local pending-publication receipts. These are historical receipts,
  not a new cloud-availability check.
- No fresh exhaustive ontology search, exact protein-instance assertion, current taxonomy
  reclassification or iModulonDB coverage claim is made.
links:
- https://doi.org/10.1371/journal.pone.0055929
- https://doi.org/10.5194/soil-7-477-2021
related_reviews: []
```
