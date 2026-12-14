# Grassland soil: applied drought-evidence and native-source follow-up

- Review: 20261212T112413Z-grassland-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:22:53.929714Z
- Finished UTC: 2026-12-12T11:24:13.797068Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All four current edges match a constructed grassland mesocosm drought experiment. Two earlier scope and endpoint findings are resolved for the local graph. The changed source merge, synonym and mapping status follow exact maintained rows; final current gates and review persistence remain pending.

## Scope And Provenance

Whole current record, all four graph edges, exact maintained source rows and the earlier two scientific findings.

Selection: Earlier graph-bearing soil owner with a changed graph and source integration since its prior audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005750 | data/habitats/terrestrial/grassland_soil.yaml | generated | grassland soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | ENVO:00005750 | Observed terminal session 61519 exit 0; log SHA256 7878ae8eb8059f741dc3dd83d2e08eb04da5f26a1d8d9bca464e05f9a3e04f8c. |
| Current overlay | passed | True | ENVO:00005750 | Observed terminal session 75409 exit 0; log SHA256 919aaa024dc34b9a2eea42ca0aadf72e02d57bdd40db0c37517178d5a85116b7. |
| Native current and historical comparison | passed | True | ENVO:00005750 | Observed terminal session 12195 exit 0; log SHA256 515fed812370e942267ddfd72f2abb370703d0dd573c0c3d4ab72d15a7ea80ed. |
| Complete current quality gate | unavailable | True | ENVO:00005750 | Session 32292 remains live at the frozen base; no full-QC pass or final review publication is claimed. |

## Scientific And Domain Assessments

### Grassland soil and source hierarchy

identity: supported. Targets: ENVO:00005750.

The ontology definition denotes soil in a grassland and soil is strictly broader. Both incoming GOLD paths explicitly place Grasslands beneath Soil. Normalized triads distinguish grassland biome as broad context, grassland area as local context and grassland soil as medium; aggregate percentages do not identify individual source nodes.

### Status, attestations and annotations

provenance: supported. Targets: ENVO:00005750.

All five contributing concepts have ITEM decisions, supporting native REVIEWED status. Keep separate GOLD organism counts, Madin 35-taxon and PREGO 222-taxon pools and the two projected sets of 25 taxa. PREGO score 4 and environmental-samples channel are source evidence, not causal effect sizes. Eleven qualitative parameter bands are source summaries, not experimental measurements or universal numeric bounds.

### Drought intervention and measured compartments

graph: supported. Targets: ENVO:00005750.

The represented material is constructed, planted mesocosm soil from sieved meadow subsoil. Aqueous K2SO4 extractable carbon and fumigation-extractable MBC tracer are explicit operational measurements. Parallel treatment effects do not establish root-exudation rate, a specific taxon response, nitrogen transformation or carbon consumption after rewetting.

### Tracer interpretation and experimental replication

graph: supported. Targets: ENVO:00005750.

Drought changed canopy assimilation and belowground conditions together. Reduced MBC tracer is not lower total MBC or an isolated microbial physiological response. Six paired mesocosms are not independent meadow sites; pairing was visually matched. Recovery used a separate cohort and a shorter pulse, so absolute tracer values are not compared between campaigns.

### Final current gates and remaining scope

completeness: unknown. Targets: ENVO:00005750.

Both scoped graph findings are resolved in current local bytes, while complete gates and native review persistence remain pending. Existing taxon-identifier concerns are outside these two resolutions; no issue closure or whole-goal completion is asserted.

## Findings

### F1: Wheat-field and surface-litter experiments are mislabeled as grassland bulk-soil evidence

major / resolved / confirmed; issue key: grassland-soil-causal-source-scope.

The current graph uses only the explicitly scoped Karlowsky grassland mesocosm study. Wheat-field amplicon observations and surface-litter enzyme assays are absent from its active evidence and are preserved only in explanatory history.

Disposition: The current graph uses only the explicitly scoped Karlowsky grassland mesocosm study. Wheat-field amplicon observations and surface-litter enzyme assays are absent from its active evidence and are preserved only in explanatory history. This disposition concerns the inspected local graph only; final gates and external issue disposition remain pending.

### F2: Community profiles and unresolved carbon fate are encoded as demonstrated causal functions

major / resolved / confirmed; issue key: grassland-soil-causal-endpoint-inference.

The current graph confines its causal edges to three measured drought responses and keeps them parallel. It does not assert nitrogen transformation, exudate-driven taxon selection, total microbial biomass loss or consumption of accumulated carbon after rewetting.

Disposition: The current graph confines its causal edges to three measured drought responses and keeps them parallel. It does not assert nitrogen transformation, exudate-driven taxon selection, total microbial biomass loss or consumption of accumulated carbon after rewetting. This disposition concerns the inspected local graph only; final gates and external issue disposition remain pending.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/grassland_soil.yaml; Whole current record, all graph elements and complete history | supports | The graph retains one context edge and three parallel drought-response edges. Seventeen older edges and twelve older nodes are retired with their exact IDs in history. |
| E2 | https://doi.org/10.3389/fpls.2018.01593; Karlowsky 2018; selected site, mesocosm, drought, labeling, sampling, EOC/MBC and analysis Methods; peak-drought Results; original PDF Table 3 and Figure 2 visually reread | supports | Six paired control/drought mesocosms received a 75-minute canopy pulse after four weeks of drought. Extractable carbon increased from 34 to 102 micrograms C per gram dry soil, while total MBC showed no significant change. Figure 2 supports increased EOC tracer and decreased MBC tracer incorporation across the selected time series. |
| E3 | .temp/soil-causal-20261210/grassland-current-native-rows-98f7b6.json; Exact five source-concept decisions; raw GOLD, PREGO, Madin, parameter, ontology and annotation rows | supports | The two GOLD paths explicitly denote soil and retain separate 49 and 36 ORGANISM counts. Later normalized biosample and MIxS aggregates cannot apportion observations to individual GOLD nodes. All five contributing concepts have ITEM decisions; the broader ecosystem word Grasslands is RELATED_SYNONYM. |
| E4 | .temp/soil-causal-20261210/grassland-current-bridge-98f7b6.json; Native 3218-record construction and selected validated projection | supports | The entire current target matches the native projection byte-for-byte. Only graph, history, source attestations, synonym and mapping status differ from the historical record. Definition, soil parent, all parameter bands and all projected taxa remain unchanged. |
| E5 | reviews/structured/20261210T102156Z-grassland-soil-causal-audit/review.yaml; Whole predecessor, findings F1 and F2 and original source-assessment limits | supports | The prior audit identifies wheat-field and surface-litter compartment transfers plus inferred nitrogen and post-rewetting carbon-fate mechanisms. Those sources and claims no longer occur in the active graph; the earlier source analysis is reused, not represented as a new source inspection. |

## Limits And Additional Notes

- Full current QC is still running. This native-valid private draft is unsaved and assigns no completed-enrichment credit.
- Same-agent follow-up. Selected primary Methods and Results and the original Table 3/Figure 2 pages were reread; original measurements were not reanalyzed.
- The selected carbon experiment represents one meadow-derived constructed system. Visual matching of pairs and concurrent plant responses limit generalization and mediator attribution.
- Five source concepts and their native status are checked locally; no new exhaustive ontology, synonym-boundary or NCBI taxon revalidation is claimed. The earlier separate taxon-identifier issue remains outside this graph disposition.
- The 3943 later biosamples and 1319 complete-triad samples are distinct normalized aggregates. Their 68% medium match cannot be apportioned among GOLD nodes 4209, 5869 and 6301.
- The taxon lists are source associations, not experimentally established participants. The current graph has no protein-instance claim; no exhaustive protein-database absence is inferred.
- Earlier full-text access limits for Jia and Millard/Singh remain explicit. Their omission from this selected experiment does not establish their claims are false.
- Prior Karlowsky, Wang and Alster registrations had durable local import with publication pending. No new download, registration retry or shared-copy claim occurred.
- Historical unavailable checks remain historical. No external issue mutation, tag publication or maintained-file edit occurred in this follow-up.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T112413Z-grassland-current-applied-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Grassland soil: applied drought-evidence and native-source follow-up'
started_at: '2026-12-12T11:22:53.929714Z'
finished_at: '2026-12-12T11:24:13.797068Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent source-by-source follow-up of the earlier audit and
    implemented graph correction; not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: All four current edges match a constructed grassland mesocosm drought experiment.
  Two earlier scope and endpoint findings are resolved for the local graph. The changed
  source merge, synonym and mapping status follow exact maintained rows; final current
  gates and review persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: 4544b5d2c11fbbb3a46cd8a65f7e664363df78c1000c590aab533219f9eec59b
    role: context
  - path: curation/causal_graphs/grassland_soil.yaml
    sha256: 6436b982c6dd32930117c5f6412a367be429c87f33f9217e8826c1d260dc3304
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
  - path: data/habitats/terrestrial/grassland_soil.yaml
    sha256: 1594df62b9ef53897a67759d3910305b57c39165733cbf6551859f1337a0458f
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: reviews/structured/20261210T102156Z-grassland-soil-causal-audit/review.yaml
    sha256: b127d038a63a21c1dea140fb247e5df7d4b636545c6f64c52eacd6e7f098e2c9
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00005750
  path: data/habitats/terrestrial/grassland_soil.yaml
  label: grassland soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/definition_source_label_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/record_annotation_corrections.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/environment_parameters.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_biosamples.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_path_triads.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/madin_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_subclass_edges.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/ontology_terms.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitat_taxa.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/raw/prego_habitats.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/schema/habitatmech.yaml
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Maintained native identity, source or graph input
scope:
  description: Whole current record, all four graph edges, exact maintained source
    rows and the earlier two scientific findings.
  selection: Earlier graph-bearing soil owner with a changed graph and source integration
    since its prior audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005750
  exclusions:
  - target: Other habitat owners, exhaustive taxon validity, new protein enrichment
      and original raw-data reanalysis
    reason: This applied follow-up preserves existing taxon-source associations and
      does not establish causal taxon participation or resolve the separate historical
      taxon-identifier issue.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: Observed terminal session 61519 exit 0; log SHA256 7878ae8eb8059f741dc3dd83d2e08eb04da5f26a1d8d9bca464e05f9a3e04f8c.
- check_id: C2
  name: Current overlay
  command: just validate-causal curation/causal_graphs/grassland_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: Observed terminal session 75409 exit 0; log SHA256 919aaa024dc34b9a2eea42ca0aadf72e02d57bdd40db0c37517178d5a85116b7.
- check_id: C3
  name: Native current and historical comparison
  command: uv run python .temp/soil-causal-20261210/bridge_grassland_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005750
  summary: Observed terminal session 12195 exit 0; log SHA256 515fed812370e942267ddfd72f2abb370703d0dd573c0c3d4ab72d15a7ea80ed.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005750
  summary: Session 32292 remains live at the frozen base; no full-QC pass or final
    review publication is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/grassland_soil.yaml
  locator: Whole current record, all graph elements and complete history
  summary: The graph retains one context edge and three parallel drought-response
    edges. Seventeen older edges and twelve older nodes are retired with their exact
    IDs in history.
  accessed_at: '2026-12-12T11:24:13.797068Z'
  support: supports
  snapshot_sha256: 1594df62b9ef53897a67759d3910305b57c39165733cbf6551859f1337a0458f
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3389/fpls.2018.01593
  locator: Karlowsky 2018; selected site, mesocosm, drought, labeling, sampling, EOC/MBC
    and analysis Methods; peak-drought Results; original PDF Table 3 and Figure 2
    visually reread
  summary: Six paired control/drought mesocosms received a 75-minute canopy pulse
    after four weeks of drought. Extractable carbon increased from 34 to 102 micrograms
    C per gram dry soil, while total MBC showed no significant change. Figure 2 supports
    increased EOC tracer and decreased MBC tracer incorporation across the selected
    time series.
  accessed_at: '2026-12-12T11:24:13.797068Z'
  support: supports
  snapshot_sha256: 75db62bab7b9078c5440f5c41586ec527740f18127cdbc35b4dc98cb3a4d4b25
- evidence_id: E3
  kind: record_content
  reference: .temp/soil-causal-20261210/grassland-current-native-rows-98f7b6.json
  locator: Exact five source-concept decisions; raw GOLD, PREGO, Madin, parameter,
    ontology and annotation rows
  summary: The two GOLD paths explicitly denote soil and retain separate 49 and 36
    ORGANISM counts. Later normalized biosample and MIxS aggregates cannot apportion
    observations to individual GOLD nodes. All five contributing concepts have ITEM
    decisions; the broader ecosystem word Grasslands is RELATED_SYNONYM.
  accessed_at: '2026-12-12T11:24:13.797068Z'
  support: supports
  snapshot_sha256: 4cf1bccfc12b5981d6b344e97c837bf36e92a1b6884321258e38a879dac3d868
- evidence_id: E4
  kind: validation
  reference: .temp/soil-causal-20261210/grassland-current-bridge-98f7b6.json
  locator: Native 3218-record construction and selected validated projection
  summary: The entire current target matches the native projection byte-for-byte.
    Only graph, history, source attestations, synonym and mapping status differ from
    the historical record. Definition, soil parent, all parameter bands and all projected
    taxa remain unchanged.
  accessed_at: '2026-12-12T11:24:13.797068Z'
  support: supports
  snapshot_sha256: 6f0a2258c5ad43f976d0afca2f5cc1c8693448bfab6bd51b6eadbddd334e5cfc
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261210T102156Z-grassland-soil-causal-audit/review.yaml
  locator: Whole predecessor, findings F1 and F2 and original source-assessment limits
  summary: The prior audit identifies wheat-field and surface-litter compartment transfers
    plus inferred nitrogen and post-rewetting carbon-fate mechanisms. Those sources
    and claims no longer occur in the active graph; the earlier source analysis is
    reused, not represented as a new source inspection.
  accessed_at: '2026-12-12T11:24:13.797068Z'
  support: supports
  snapshot_sha256: b127d038a63a21c1dea140fb247e5df7d4b636545c6f64c52eacd6e7f098e2c9
assessments:
- assessment_id: A1
  area: identity
  topic: Grassland soil and source hierarchy
  outcome: supported
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E3
  - E4
  summary: The ontology definition denotes soil in a grassland and soil is strictly
    broader. Both incoming GOLD paths explicitly place Grasslands beneath Soil. Normalized
    triads distinguish grassland biome as broad context, grassland area as local context
    and grassland soil as medium; aggregate percentages do not identify individual
    source nodes.
- assessment_id: A2
  area: provenance
  topic: Status, attestations and annotations
  outcome: supported
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E3
  - E4
  summary: All five contributing concepts have ITEM decisions, supporting native REVIEWED
    status. Keep separate GOLD organism counts, Madin 35-taxon and PREGO 222-taxon
    pools and the two projected sets of 25 taxa. PREGO score 4 and environmental-samples
    channel are source evidence, not causal effect sizes. Eleven qualitative parameter
    bands are source summaries, not experimental measurements or universal numeric
    bounds.
- assessment_id: A3
  area: graph
  topic: Drought intervention and measured compartments
  outcome: supported
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  - E5
  summary: The represented material is constructed, planted mesocosm soil from sieved
    meadow subsoil. Aqueous K2SO4 extractable carbon and fumigation-extractable MBC
    tracer are explicit operational measurements. Parallel treatment effects do not
    establish root-exudation rate, a specific taxon response, nitrogen transformation
    or carbon consumption after rewetting.
- assessment_id: A4
  area: graph
  topic: Tracer interpretation and experimental replication
  outcome: supported
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E1
  - E2
  summary: Drought changed canopy assimilation and belowground conditions together.
    Reduced MBC tracer is not lower total MBC or an isolated microbial physiological
    response. Six paired mesocosms are not independent meadow sites; pairing was visually
    matched. Recovery used a separate cohort and a shorter pulse, so absolute tracer
    values are not compared between campaigns.
- assessment_id: A5
  area: completeness
  topic: Final current gates and remaining scope
  outcome: unknown
  target_ids:
  - ENVO:00005750
  evidence_ids:
  - E4
  - E5
  summary: Both scoped graph findings are resolved in current local bytes, while complete
    gates and native review persistence remain pending. Existing taxon-identifier
    concerns are outside these two resolutions; no issue closure or whole-goal completion
    is asserted.
findings:
- finding_id: F1
  issue_key: grassland-soil-causal-source-scope
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Wheat-field and surface-litter experiments are mislabeled as grassland bulk-soil
    evidence
  description: The current graph uses only the explicitly scoped Karlowsky grassland
    mesocosm study. Wheat-field amplicon observations and surface-litter enzyme assays
    are absent from its active evidence and are preserved only in explanatory history.
  target_ids:
  - ENVO:00005750
  field_paths:
  - causal_graphs[0].nodes
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2381
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T102156Z-grassland-soil-causal-audit
    finding_id: F1
  disposition_reason: The current graph uses only the explicitly scoped Karlowsky
    grassland mesocosm study. Wheat-field amplicon observations and surface-litter
    enzyme assays are absent from its active evidence and are preserved only in explanatory
    history. This disposition concerns the inspected local graph only; final gates
    and external issue disposition remain pending.
- finding_id: F2
  issue_key: grassland-soil-causal-endpoint-inference
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Community profiles and unresolved carbon fate are encoded as demonstrated
    causal functions
  description: The current graph confines its causal edges to three measured drought
    responses and keeps them parallel. It does not assert nitrogen transformation,
    exudate-driven taxon selection, total microbial biomass loss or consumption of
    accumulated carbon after rewetting.
  target_ids:
  - ENVO:00005750
  field_paths:
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/grassland_soil.yaml
    role: authoritative causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2381
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T102156Z-grassland-soil-causal-audit
    finding_id: F2
  disposition_reason: The current graph confines its causal edges to three measured
    drought responses and keeps them parallel. It does not assert nitrogen transformation,
    exudate-driven taxon selection, total microbial biomass loss or consumption of
    accumulated carbon after rewetting. This disposition concerns the inspected local
    graph only; final gates and external issue disposition remain pending.
actions: []
limitations:
- Full current QC is still running. This native-valid private draft is unsaved and
  assigns no completed-enrichment credit.
- Same-agent follow-up. Selected primary Methods and Results and the original Table
  3/Figure 2 pages were reread; original measurements were not reanalyzed.
- The selected carbon experiment represents one meadow-derived constructed system.
  Visual matching of pairs and concurrent plant responses limit generalization and
  mediator attribution.
- Five source concepts and their native status are checked locally; no new exhaustive
  ontology, synonym-boundary or NCBI taxon revalidation is claimed. The earlier separate
  taxon-identifier issue remains outside this graph disposition.
- The 3943 later biosamples and 1319 complete-triad samples are distinct normalized
  aggregates. Their 68% medium match cannot be apportioned among GOLD nodes 4209,
  5869 and 6301.
- The taxon lists are source associations, not experimentally established participants.
  The current graph has no protein-instance claim; no exhaustive protein-database
  absence is inferred.
- Earlier full-text access limits for Jia and Millard/Singh remain explicit. Their
  omission from this selected experiment does not establish their claims are false.
- Prior Karlowsky, Wang and Alster registrations had durable local import with publication
  pending. No new download, registration retry or shared-copy claim occurred.
- Historical unavailable checks remain historical. No external issue mutation, tag
  publication or maintained-file edit occurred in this follow-up.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T102156Z-grassland-soil-causal-audit
  relationship: Current applied follow-up of both exact earlier graph findings; earlier
    evidence and check limitations remain retained.
```
