# Wetland peat soil: applied incubation graph assessment

- Review: 20261212T092826Z-peat-applied-assessment
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T09:25:41.733497Z
- Finished UTC: 2026-12-12T09:28:26.414289Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current incubation graph is supported within its stated material, treatment and measured-endpoint scope. Native parent and source-count semantics are preserved. No new curation finding was identified; full QC and native review persistence remain pending.

## Scope And Provenance

Whole current four-node/three-edge graph and native record context; Treat complete main Methods/Results, Tables 1-3, selected Discussion and visual PDF Figures 1-2; Arnold publisher abstract/site-description extraction for existing definition citation.

Selection: Exact early soil-graph owner lacking a saved exact-target native assessment in the hidden/ignored-inclusive coverage audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.bcbbbfaedc | data/habitats/terrestrial/peat.yaml | generated | peat |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | habitatmech:GOLD.bcbbbfaedc | Observed terminal exit 0; .temp/soil-causal-20261210/early-peat-strict.log; SHA256 2cc5f8e8b5d93253c86910eab409566f7bf0cf5e2e4af935fe1d370b589d3984 |
| overlay | passed | True | habitatmech:GOLD.bcbbbfaedc | Observed terminal exit 0; .temp/soil-causal-20261210/early-peat-overlay.log; SHA256 6a5778e0a4a818e8c5718ede57a713d556367ad94c450eef54568bf81f6f5840 |
| Native source and complete graph projection | passed | True | habitatmech:GOLD.bcbbbfaedc | Captured source inputs match current and committed bytes. Generated graph equals the maintained overlay; no characteristic-taxon or environmental-parameter projection is present. |
| Complete repository quality gate | skipped | True | habitatmech:GOLD.bcbbbfaedc | Session 32292 remains active at the frozen source commit. No full-QC success or final acceptance is claimed. |

## Scientific And Domain Assessments

### Wetland material identity and source units

identity: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

The full GOLD Wetlands &gt; Peat path denotes wetland peat soil. Node 7675 has frozen zero counts, correctly omitted; the later 1,097 BioSamples and 1,099 triad-slot samples from nine studies belong to distinct inventories and are not organism counts. The ITEM decision and REPLACE definition retain peat soil ENVO:00005774. A guarded parent exclusion separately removes wetland area as a location rather than a superclass. The bare Peat source leaf is suppressed as an exact synonym and retained verbatim in the attestation.

### Three experimentally supported gas-production responses

graph: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

The graph retains aerobic temperature increase as a CO2 response and the 20 C wet anaerobic contrast as two parallel endpoints. The Results give an exponential aerobic temperature relationship and no active-layer/permafrost slope difference (P=0.42); anaerobic CO2 is about half the aerobic value and net CH4 more than doubles. No below-freezing anaerobic response is generalized from the 20 C comparison.

### Measurement and design limits

evidence: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

Core pieces preserve depth-specific material rather than being universally homogenized. Field cores, technical portions and repeated flux measurements have different units; mixed models address repeated measurements. CO2 values at or below blanks were approximated as zero, affecting about 11% of measurements; net methane can include consumption. The laboratory experiment does not measure a whole-wetland greenhouse-gas budget.

### Coupled moisture and oxygen, separate substrate correlations

scope: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

The wet anaerobic contrast changes both water status and gas atmosphere. Substrate-composition associations and the nonsignificant reciprocal inoculum comparison do not identify a molecular mediator, so no such edges are asserted. The thermal treatment includes thawing all samples before equilibration; responses are not emissions from undisturbed permanently frozen ground.

### Bounded supported example and pending acceptance

completeness: supported. Targets: habitatmech:GOLD.bcbbbfaedc.

All three current edges and native identity surfaces were assessed. No new curation finding was identified. Focused checks passed; final full-QC acceptance and native persistence remain pending.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/peat.yaml; Whole current record, maintained overlay and append-only history | supports | The current record, every node and edge, and all displayed owner history were inspected. No exact protein-instance or characteristic-taxon activity attribution occurs. |
| E2 | curation/decisions.tsv; Exact native identity, definition, source-parent/source-label exclusions, PATHS, GOLD inventory and ontology-parent rows | supports | The full GOLD Wetlands &gt; Peat path denotes wetland peat soil. Node 7675 has frozen zero counts, correctly omitted; the later 1,097 BioSamples and 1,099 triad-slot samples from nine studies belong to distinct inventories and are not organism counts. The ITEM decision and REPLACE definition retain peat soil ENVO:00005774. A guarded parent exclusion separately removes wetland area as a location rather than a superclass. The bare Peat source leaf is suppressed as an exact synonym and retained verbatim in the attestation. |
| E3 | https://doi.org/10.1111/gcb.12572; Treat et al. 2014; original licensed PDF, complete main Methods/Results, Tables 1-3 and selected Discussion | supports | Peat cores from four boreal and two tundra Alaskan sites were divided by active-layer/permafrost depth. A modified blocked factorial design compared four aerobic temperatures and two anaerobic temperatures. All material was thawed at 4 C for 48 h and equilibrated for 24 h before thirty-day measurements. CO2 and net CH4 were measured separately and integrated between sampling times. |
| E4 | https://doi.org/10.1111/gcb.12572; Original PDF p. 2679, Figures 1-2 and adjacent Results visually inspected | supports | Figure 1a shows increasing aerobic cumulative CO2 across -5, -0.5, 4 and 20 C. Figure 2 supports lower CO2 and higher net CH4 under wetter anaerobic treatment at 20 C. CO2 and CH4 use different mass scales. These endpoint changes do not imply higher total carbon loss or net climatic forcing. |
| E5 | https://journals.asm.org/doi/full/10.1128/spectrum.02714-23; Arnold et al. 2023, PMID:37728556; publisher search extraction, abstract and site-description Methods | supports | Publisher text identifies an ombrotrophic peat bog at Orient, Maine, classified as a seasonally saturated freshwater forest/shrub wetland. This corroborates the existing definition citation only; no causal graph edge is attributed to this observational study. NCBI follow-up retrieval returned a challenge page, so no complete new full-text inspection is claimed. |

## Limits And Additional Notes

- Session 32292 remains active. This partial private assessment is not a saved native bundle, final acceptance or goal-completion credit.
- This is a thirty-day laboratory example from selected Alaskan peat depths. Coupled moisture and oxygen treatments, pre-incubation thawing and short-duration net methane limit field extrapolation.
- Treat Figures 1-2 were visually read. Supplements, raw data and the remaining figures were not independently reanalyzed; the separate inoculum comparison was checked in text only.
- Arnold was checked only through publisher metadata, abstract and site-description extraction. No full article download or full mechanistic review of that definition source is claimed.
- Original experimental PDFs were reused from durable local caches with pending-publication receipts. Rendered figure pages are local derivatives of those PDFs; no new upload or blanket shared-library availability is claimed.
- No fresh exhaustive ontology search, current taxonomy reclassification, exact protein-instance lookup or iModulonDB coverage claim is made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T092826Z-peat-applied-assessment
kind: record
repository: CultureBotAI/HabitatMech
title: 'Wetland peat soil: applied incubation graph assessment'
started_at: '2026-12-12T09:25:41.733497Z'
finished_at: '2026-12-12T09:28:26.414289Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent scientific assessment of earlier applied graphs and
    current native evidence; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The current incubation graph is supported within its stated material, treatment
  and measured-endpoint scope. Native parent and source-count semantics are preserved.
  No new curation finding was identified; full QC and native review persistence remain
  pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/peat.yaml
    sha256: 7b7d71e537c578939650664f643320fcaaaaba242ec3a89964a3a3879eda9a31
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
  - path: data/habitats/terrestrial/peat.yaml
    sha256: 5a1822b04731bbe430622e3a013e78a9a4c987483d715d5973b34bb2c9b4d3fa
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
  - path: history/other/peat/2026-12-10T111447Z-codex-gpt-6-6ee2ce.yaml
    sha256: 6f63dd58fdb18da0568ebd4f5fe24d7f069331ebf24faa29bb0296bc298c10ab
    role: context
  - path: history/other/peat/2026-12-10T111532Z-codex-gpt-6-094e3c.yaml
    sha256: e8763b324e1b454462d35818d6503bb44a8823a878c2ef1db5eeb531c074e7a1
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.bcbbbfaedc
  path: data/habitats/terrestrial/peat.yaml
  label: peat
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/peat.yaml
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
  description: Whole current four-node/three-edge graph and native record context;
    Treat complete main Methods/Results, Tables 1-3, selected Discussion and visual
    PDF Figures 1-2; Arnold publisher abstract/site-description extraction for existing
    definition citation.
  selection: Exact early soil-graph owner lacking a saved exact-target native assessment
    in the hidden/ignored-inclusive coverage audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  exclusions:
  - target: Other habitat owners, new ontology releases and unmeasured molecular mediators
    reason: The assessment concerns this exact owner and its current experimental
      example.
checks:
- check_id: C1
  name: strict
  command: just validate-strict data/habitats/terrestrial/peat.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-peat-strict.log;
    SHA256 2cc5f8e8b5d93253c86910eab409566f7bf0cf5e2e4af935fe1d370b589d3984
- check_id: C2
  name: overlay
  command: just validate-causal curation/causal_graphs/peat.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: Observed terminal exit 0; .temp/soil-causal-20261210/early-peat-overlay.log;
    SHA256 6a5778e0a4a818e8c5718ede57a713d556367ad94c450eef54568bf81f6f5840
- check_id: C3
  name: Native source and complete graph projection
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: Captured source inputs match current and committed bytes. Generated graph
    equals the maintained overlay; no characteristic-taxon or environmental-parameter
    projection is present.
- check_id: C4
  name: Complete repository quality gate
  command: just qc
  status: skipped
  required: true
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  summary: Session 32292 remains active at the frozen source commit. No full-QC success
    or final acceptance is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/peat.yaml
  locator: Whole current record, maintained overlay and append-only history
  summary: The current record, every node and edge, and all displayed owner history
    were inspected. No exact protein-instance or characteristic-taxon activity attribution
    occurs.
  accessed_at: '2026-12-12T09:28:26.414289Z'
  support: supports
  snapshot_sha256: 5a1822b04731bbe430622e3a013e78a9a4c987483d715d5973b34bb2c9b4d3fa
- evidence_id: E2
  kind: record_content
  reference: curation/decisions.tsv
  locator: Exact native identity, definition, source-parent/source-label exclusions,
    PATHS, GOLD inventory and ontology-parent rows
  summary: The full GOLD Wetlands > Peat path denotes wetland peat soil. Node 7675
    has frozen zero counts, correctly omitted; the later 1,097 BioSamples and 1,099
    triad-slot samples from nine studies belong to distinct inventories and are not
    organism counts. The ITEM decision and REPLACE definition retain peat soil ENVO:00005774.
    A guarded parent exclusion separately removes wetland area as a location rather
    than a superclass. The bare Peat source leaf is suppressed as an exact synonym
    and retained verbatim in the attestation.
  accessed_at: '2026-12-12T09:28:26.414289Z'
  support: supports
  snapshot_sha256: 66248292503b347ac80d2c7741c07f9079fb4eb76fe0058581981ae05c6055eb
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12572
  locator: Treat et al. 2014; original licensed PDF, complete main Methods/Results,
    Tables 1-3 and selected Discussion
  summary: Peat cores from four boreal and two tundra Alaskan sites were divided by
    active-layer/permafrost depth. A modified blocked factorial design compared four
    aerobic temperatures and two anaerobic temperatures. All material was thawed at
    4 C for 48 h and equilibrated for 24 h before thirty-day measurements. CO2 and
    net CH4 were measured separately and integrated between sampling times.
  accessed_at: '2026-12-12T09:28:26.414289Z'
  support: supports
  snapshot_sha256: aae23a39d0ec734797182c131f1104b6d71aacbc5d359c1de9f83b6880a25b9a
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1111/gcb.12572
  locator: Original PDF p. 2679, Figures 1-2 and adjacent Results visually inspected
  summary: Figure 1a shows increasing aerobic cumulative CO2 across -5, -0.5, 4 and
    20 C. Figure 2 supports lower CO2 and higher net CH4 under wetter anaerobic treatment
    at 20 C. CO2 and CH4 use different mass scales. These endpoint changes do not
    imply higher total carbon loss or net climatic forcing.
  accessed_at: '2026-12-12T09:28:26.414289Z'
  support: supports
  snapshot_sha256: 0ebe647c715515cecd9636568ecfe880f903800f70fab7c844d8a7aa65bbec4f
- evidence_id: E5
  kind: primary_source
  reference: https://journals.asm.org/doi/full/10.1128/spectrum.02714-23
  locator: Arnold et al. 2023, PMID:37728556; publisher search extraction, abstract
    and site-description Methods
  summary: Publisher text identifies an ombrotrophic peat bog at Orient, Maine, classified
    as a seasonally saturated freshwater forest/shrub wetland. This corroborates the
    existing definition citation only; no causal graph edge is attributed to this
    observational study. NCBI follow-up retrieval returned a challenge page, so no
    complete new full-text inspection is claimed.
  accessed_at: '2026-12-12T09:28:26.414289Z'
  support: supports
assessments:
- assessment_id: A1
  area: identity
  topic: Wetland material identity and source units
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The full GOLD Wetlands > Peat path denotes wetland peat soil. Node 7675
    has frozen zero counts, correctly omitted; the later 1,097 BioSamples and 1,099
    triad-slot samples from nine studies belong to distinct inventories and are not
    organism counts. The ITEM decision and REPLACE definition retain peat soil ENVO:00005774.
    A guarded parent exclusion separately removes wetland area as a location rather
    than a superclass. The bare Peat source leaf is suppressed as an exact synonym
    and retained verbatim in the attestation.
- assessment_id: A2
  area: graph
  topic: Three experimentally supported gas-production responses
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The graph retains aerobic temperature increase as a CO2 response and the
    20 C wet anaerobic contrast as two parallel endpoints. The Results give an exponential
    aerobic temperature relationship and no active-layer/permafrost slope difference
    (P=0.42); anaerobic CO2 is about half the aerobic value and net CH4 more than
    doubles. No below-freezing anaerobic response is generalized from the 20 C comparison.
- assessment_id: A3
  area: evidence
  topic: Measurement and design limits
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E3
  - E4
  summary: Core pieces preserve depth-specific material rather than being universally
    homogenized. Field cores, technical portions and repeated flux measurements have
    different units; mixed models address repeated measurements. CO2 values at or
    below blanks were approximated as zero, affecting about 11% of measurements; net
    methane can include consumption. The laboratory experiment does not measure a
    whole-wetland greenhouse-gas budget.
- assessment_id: A4
  area: scope
  topic: Coupled moisture and oxygen, separate substrate correlations
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E3
  summary: The wet anaerobic contrast changes both water status and gas atmosphere.
    Substrate-composition associations and the nonsignificant reciprocal inoculum
    comparison do not identify a molecular mediator, so no such edges are asserted.
    The thermal treatment includes thawing all samples before equilibration; responses
    are not emissions from undisturbed permanently frozen ground.
- assessment_id: A5
  area: completeness
  topic: Bounded supported example and pending acceptance
  outcome: supported
  target_ids:
  - habitatmech:GOLD.bcbbbfaedc
  evidence_ids:
  - E1
  - E2
  - E3
  summary: All three current edges and native identity surfaces were assessed. No
    new curation finding was identified. Focused checks passed; final full-QC acceptance
    and native persistence remain pending.
findings: []
actions: []
limitations:
- Session 32292 remains active. This partial private assessment is not a saved native
  bundle, final acceptance or goal-completion credit.
- This is a thirty-day laboratory example from selected Alaskan peat depths. Coupled
  moisture and oxygen treatments, pre-incubation thawing and short-duration net methane
  limit field extrapolation.
- Treat Figures 1-2 were visually read. Supplements, raw data and the remaining figures
  were not independently reanalyzed; the separate inoculum comparison was checked
  in text only.
- Arnold was checked only through publisher metadata, abstract and site-description
  extraction. No full article download or full mechanistic review of that definition
  source is claimed.
- Original experimental PDFs were reused from durable local caches with pending-publication
  receipts. Rendered figure pages are local derivatives of those PDFs; no new upload
  or blanket shared-library availability is claimed.
- No fresh exhaustive ontology search, current taxonomy reclassification, exact protein-instance
  lookup or iModulonDB coverage claim is made.
links:
- https://doi.org/10.1111/gcb.12572
- https://journals.asm.org/doi/full/10.1128/spectrum.02714-23
related_reviews: []
```
