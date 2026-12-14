# Forested peat soil: current material identity and scoped methane tracer response

- Review: 20261212T113842Z-forest-peat-current-applied-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:37:42.024478Z
- Finished UTC: 2026-12-12T11:38:42.954799Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current native definition retains forest-soil and peat-soil material parents and resolves the earlier containing-area defect. Four current graph edges retain the source-specific isotope intervention and measured endpoint. Full current gates and final review persistence remain pending.

## Scope And Provenance

Whole current record, sole contributing source, both native parent routes, complete graph and exact earlier parent finding.

Selection: Earlier graph-bearing soil owner with an applied graph and reconciled native definition since its saved audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35031d7053 | data/habitats/terrestrial/forest.yaml | generated | forested peat soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record | passed | True | habitatmech:GOLD.35031d7053 | Observed terminal session 96109 exit 0; log SHA256 c10a73419f96eb1a5ca0f62d1049ebe9c0c1a1fd6b24c3068e1a98ddc8ab51fd. |
| Current overlay | passed | True | habitatmech:GOLD.35031d7053 | Observed terminal session 8562 exit 0; log SHA256 98ae820583f331546d4ce1c377449c912923d5751c19e839944d5a5b7258ae1a. |
| Native current and historical comparison | passed | True | habitatmech:GOLD.35031d7053 | Observed terminal session 72871 exit 0; log SHA256 7e86ee9c71919af7e3facbcbba651e0f818b4dd55b974569f087143902391beb. |
| Complete current quality gate | unavailable | True | habitatmech:GOLD.35031d7053 | Session 32292 remains live at the frozen base. No full-QC pass or final review publication is claimed. |

## Scientific And Domain Assessments

### Defined material and strictly broader parents

identity: supported. Targets: habitatmech:GOLD.35031d7053.

The exact source path denotes peat soil in a forest. Forest soil and peat soil are broader materials; a forested area is context. The current native definition and the directly studied spruce-swamp peat support this scoped material identity. The minted owner is retained without claiming an exact ontology equivalent.

### Source assertions, synonym and native lifecycle

provenance: supported. Targets: habitatmech:GOLD.35031d7053.

The sole source concept has an ITEM decision, supporting REVIEWED status. Three frozen ORGANISM assertions remain separate from study or biosample counts. Native definition input and a guarded displaced-label exclusion replace the bare Forest label without treating it as an exact material synonym. UNGROUNDED and the omitted narrow-match predicate follow the current maintained decision; they were not hand-assigned to generated YAML.

### Amendment-specific tracer response

graph: supported. Targets: habitatmech:GOLD.35031d7053.

Two context edges and two treatment-response edges distinguish complete formulations from their nominal electron acceptors. Ammonium, citrate and sodium co-additions remain unresolved. Methane-derived CO2 detection is an isotope endpoint and does not identify reduction coupling, a taxon, an enzyme or a field-flux effect.

### Replication, comparators and varying trajectories

quantity: supported. Targets: habitatmech:GOLD.35031d7053.

Three source cores along one transect are not independent forest sites. Triplicate gas injections are technical replicates. The autoclaved control lacked tracer; viable no-tracer controls supplied background correction. Individual trajectories, including a near-background sulfate bottle, are retained. Falling later isotope percentages are not cumulative oxidation rates.

### Scoped local resolution and remaining checks

completeness: unknown. Targets: habitatmech:GOLD.35031d7053.

The exact earlier parent defect is resolved in local current bytes and the scoped graph is supported. Current full gates and native persistence remain pending; no external issue closure, species attribution or exhaustive graph completeness is claimed.

## Findings

### F1: Forest peat soil inherits a containing forested area as its broader kind

major / resolved / confirmed; issue key: forest-peat-material-area-parent.

The current record has forest soil and peat soil as its broader materials and no forested-area parent. A later native definition and reconciled CONFIRM_UNGROUNDED decision preserve the minted identity, source path and three ORGANISM assertions. The grounding lifecycle now follows those inputs, so this resolution does not claim every earlier proposed acceptance detail remained unchanged.

Disposition: The current record has forest soil and peat soil as its broader materials and no forested-area parent. A later native definition and reconciled CONFIRM_UNGROUNDED decision preserve the minted identity, source path and three ORGANISM assertions. The grounding lifecycle now follows those inputs, so this resolution does not claim every earlier proposed acceptance detail remained unchanged. This is a local scientific disposition; complete quality gates and external issue disposition remain pending.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest.yaml; Whole current record, all four graph edges and complete history | supports | The minted TERRESTRIAL owner is UNGROUNDED/REVIEWED with a native forested-peat definition, exact forest-peat-soil synonym, two material parents and three GOLD ORGANISM assertions. The graph contains four nodes and four edges; there are no parameter, taxon or protein-instance claims. |
| E2 | https://doi.org/10.1093/femsec/fiae153; Nweze 2024 original JATS; selected site and peat sampling, anoxic incubation, isotope analysis, Table 1 and relevant Results reread | supports | Three cores from one Czech spruce swamp forest supplied lower-layer peat. Triplicate 5-g microcosms received complete ferric ammonium citrate, sodium sulfate or no amendment, with 13CH4, and were incubated for 50 days. Tracer enrichment supports methane-derived CO2; no matched co-solute controls or sterile tracer controls isolate all alternative mechanisms. |
| E3 | https://doi.org/10.1093/femsec/fiae153; Original Figure 2A and its caption, visually reread | supports | Amended swamp bottles show heterogeneous headspace isotope trajectories; one sulfate bottle remains near background and one ferric-ammonium-citrate bottle rises later. The tracer-only swamp control stays near background. No uniform response, unreported treatment P value or quantitative gross oxidation rate is inferred. |
| E4 | .temp/soil-causal-20261210/forest-peat-current-native-rows-98f7b6.json; decisions.tsv row 1574; term_requests.tsv row 696; displaced-label exclusion row 385; PATHS row 1675; exact GOLD node 5817 and ontology parent rows | supports | The reviewed CONFIRM_UNGROUNDED decision adds forest soil as a parent, and the definition adds peat soil. The ambiguous Forest source label remains verbatim in its attestation while being excluded as an automatic exact synonym. No exact-path supplemental biosample or triad row occurs in the inspected complete tables. |
| E5 | .temp/soil-causal-20261210/forest-peat-current-bridge-98f7b6.json; Native 3218-record construction and whole current versus historical comparison | supports | The selected projection is byte-identical to the current record. The native definition changes label and grounding lifecycle and removes the old narrow-match predicate; the source path, three ORGANISM assertions, identifier, slug and REVIEWED status remain intact. |
| E6 | reviews/structured/20261210T150147Z-forest-peat-parent-and-causal-audit/review.yaml; Whole predecessor, exact F1 and prior selected-source assessment | supports | The old finding identifies a containing forested area used as a material superclass. Current forest-soil and peat-soil parents resolve that relation. Later native-definition reconciliation supersedes the earlier proposed NARROW lifecycle without invalidating the material distinction. |

## Limits And Additional Notes

- Partial same-agent review. Full current QC remains running; the private native-valid draft is unsaved and gives no completed-enrichment credit.
- Selected primary Methods, Results, Table 1 and original Figure 2 were reread. The prior full-paper assessment is reused and raw experimental measurements were not independently reanalyzed.
- The selected study represents one forested peat site with three cores; it does not establish universal responses across forest peatlands.
- The separate fen arm differs in chemistry, amendment concentration and added water. It is not pooled into this owner or used to increase replication.
- No quantitative treatment-effect test for the heterogeneous swamp isotope response is supplied here. Amplicon community changes do not assign causal activity to an organism or protein.
- The native definition is supported here by exact source context, ontology parent definitions and the inspected Nweze forest-peat experiment. The separate older definition-history citation PMID:37148190 was not reacquired or newly reassessed in this follow-up.
- Prior Saari 2004 full-text access limits remain; it is not used for these graph claims. No new author request, provider call or source upload occurred.
- The selected Nweze original remains a verified retained source with its earlier local registration receipt pending Drive publication; no new shared-copy claim or retry is made.
- Current context and source tables were read for this exact owner; there is no exhaustive new ontology or protein-database absence claim.
- Historical unavailable checks stay historical. No maintained-file edit, branch push, tag publication, issue mutation or change to the exact eighteen-owner application occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T113842Z-forest-peat-current-applied-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forested peat soil: current material identity and scoped methane tracer response'
started_at: '2026-12-12T11:37:42.024478Z'
finished_at: '2026-12-12T11:38:42.954799Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up of the earlier audit and implemented graph,
    with current native source reconciliation; no independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The current native definition retains forest-soil and peat-soil material
  parents and resolves the earlier containing-area defect. Four current graph edges
  retain the source-specific isotope intervention and measured endpoint. Full current
  gates and final review persistence remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/forest.yaml
    sha256: 88b9e93f8e8a938f98285d75b3e89be51df7edd3ac077bda849a31dbd0607203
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
  - path: data/habitats/terrestrial/forest.yaml
    sha256: 39fd617d9867a80c4d19bdd6a4ce90fb16198950a4f33859051d579d2b760264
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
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
  - path: reviews/structured/20261210T150147Z-forest-peat-parent-and-causal-audit/review.yaml
    sha256: 695e9d1036c84aed0757f103e2dc1c19d0fb6d1e69f2d5021306bb49345567fc
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: habitatmech:GOLD.35031d7053
  path: data/habitats/terrestrial/forest.yaml
  label: forested peat soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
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
    path: data/raw/isolation_source_groundings.tsv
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
  description: Whole current record, sole contributing source, both native parent
    routes, complete graph and exact earlier parent finding.
  selection: Earlier graph-bearing soil owner with an applied graph and reconciled
    native definition since its saved audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35031d7053
  exclusions:
  - target: Separate fen experiment, organism or protein attribution, and original
      raw-data reanalysis
    reason: Different amendment concentrations and water additions distinguish the
      fen arm. Amplicon associations do not identify the actors responsible for isotope
      conversion.
checks:
- check_id: C1
  name: Current strict record
  command: just validate-strict data/habitats/terrestrial/forest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: Observed terminal session 96109 exit 0; log SHA256 c10a73419f96eb1a5ca0f62d1049ebe9c0c1a1fd6b24c3068e1a98ddc8ab51fd.
- check_id: C2
  name: Current overlay
  command: just validate-causal curation/causal_graphs/forest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: Observed terminal session 8562 exit 0; log SHA256 98ae820583f331546d4ce1c377449c912923d5751c19e839944d5a5b7258ae1a.
- check_id: C3
  name: Native current and historical comparison
  command: uv run python .temp/soil-causal-20261210/bridge_forest_peat_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: Observed terminal session 72871 exit 0; log SHA256 7e86ee9c71919af7e3facbcbba651e0f818b4dd55b974569f087143902391beb.
- check_id: C4
  name: Complete current quality gate
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: Session 32292 remains live at the frozen base. No full-QC pass or final
    review publication is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest.yaml
  locator: Whole current record, all four graph edges and complete history
  summary: The minted TERRESTRIAL owner is UNGROUNDED/REVIEWED with a native forested-peat
    definition, exact forest-peat-soil synonym, two material parents and three GOLD
    ORGANISM assertions. The graph contains four nodes and four edges; there are no
    parameter, taxon or protein-instance claims.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: 39fd617d9867a80c4d19bdd6a4ce90fb16198950a4f33859051d579d2b760264
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Nweze 2024 original JATS; selected site and peat sampling, anoxic incubation,
    isotope analysis, Table 1 and relevant Results reread
  summary: Three cores from one Czech spruce swamp forest supplied lower-layer peat.
    Triplicate 5-g microcosms received complete ferric ammonium citrate, sodium sulfate
    or no amendment, with 13CH4, and were incubated for 50 days. Tracer enrichment
    supports methane-derived CO2; no matched co-solute controls or sterile tracer
    controls isolate all alternative mechanisms.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Original Figure 2A and its caption, visually reread
  summary: Amended swamp bottles show heterogeneous headspace isotope trajectories;
    one sulfate bottle remains near background and one ferric-ammonium-citrate bottle
    rises later. The tracer-only swamp control stays near background. No uniform response,
    unreported treatment P value or quantitative gross oxidation rate is inferred.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: 6e33b485e394c1cea01e9618c9d60668991bbeaed4b5441d9ff2e0f1b63be21f
- evidence_id: E4
  kind: record_content
  reference: .temp/soil-causal-20261210/forest-peat-current-native-rows-98f7b6.json
  locator: decisions.tsv row 1574; term_requests.tsv row 696; displaced-label exclusion
    row 385; PATHS row 1675; exact GOLD node 5817 and ontology parent rows
  summary: The reviewed CONFIRM_UNGROUNDED decision adds forest soil as a parent,
    and the definition adds peat soil. The ambiguous Forest source label remains verbatim
    in its attestation while being excluded as an automatic exact synonym. No exact-path
    supplemental biosample or triad row occurs in the inspected complete tables.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: 2e39ab989562371e5bb97c0bbd6708f14ef8858684b5941ec474b6a827a56695
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/forest-peat-current-bridge-98f7b6.json
  locator: Native 3218-record construction and whole current versus historical comparison
  summary: The selected projection is byte-identical to the current record. The native
    definition changes label and grounding lifecycle and removes the old narrow-match
    predicate; the source path, three ORGANISM assertions, identifier, slug and REVIEWED
    status remain intact.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: 05023df703155eaa5ee2d231d6454e9b1374f063586f9df5302e44d4a82bcda2
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T150147Z-forest-peat-parent-and-causal-audit/review.yaml
  locator: Whole predecessor, exact F1 and prior selected-source assessment
  summary: The old finding identifies a containing forested area used as a material
    superclass. Current forest-soil and peat-soil parents resolve that relation. Later
    native-definition reconciliation supersedes the earlier proposed NARROW lifecycle
    without invalidating the material distinction.
  accessed_at: '2026-12-12T11:38:42.954799Z'
  support: supports
  snapshot_sha256: 695e9d1036c84aed0757f103e2dc1c19d0fb6d1e69f2d5021306bb49345567fc
assessments:
- assessment_id: A1
  area: identity
  topic: Defined material and strictly broader parents
  outcome: supported
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E4
  - E5
  - E6
  summary: The exact source path denotes peat soil in a forest. Forest soil and peat
    soil are broader materials; a forested area is context. The current native definition
    and the directly studied spruce-swamp peat support this scoped material identity.
    The minted owner is retained without claiming an exact ontology equivalent.
- assessment_id: A2
  area: provenance
  topic: Source assertions, synonym and native lifecycle
  outcome: supported
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E4
  - E5
  summary: The sole source concept has an ITEM decision, supporting REVIEWED status.
    Three frozen ORGANISM assertions remain separate from study or biosample counts.
    Native definition input and a guarded displaced-label exclusion replace the bare
    Forest label without treating it as an exact material synonym. UNGROUNDED and
    the omitted narrow-match predicate follow the current maintained decision; they
    were not hand-assigned to generated YAML.
- assessment_id: A3
  area: graph
  topic: Amendment-specific tracer response
  outcome: supported
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Two context edges and two treatment-response edges distinguish complete
    formulations from their nominal electron acceptors. Ammonium, citrate and sodium
    co-additions remain unresolved. Methane-derived CO2 detection is an isotope endpoint
    and does not identify reduction coupling, a taxon, an enzyme or a field-flux effect.
- assessment_id: A4
  area: quantity
  topic: Replication, comparators and varying trajectories
  outcome: supported
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E3
  summary: Three source cores along one transect are not independent forest sites.
    Triplicate gas injections are technical replicates. The autoclaved control lacked
    tracer; viable no-tracer controls supplied background correction. Individual trajectories,
    including a near-background sulfate bottle, are retained. Falling later isotope
    percentages are not cumulative oxidation rates.
- assessment_id: A5
  area: completeness
  topic: Scoped local resolution and remaining checks
  outcome: unknown
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E5
  - E6
  summary: The exact earlier parent defect is resolved in local current bytes and
    the scoped graph is supported. Current full gates and native persistence remain
    pending; no external issue closure, species attribution or exhaustive graph completeness
    is claimed.
findings:
- finding_id: F1
  issue_key: forest-peat-material-area-parent
  category: grounding
  severity: major
  status: resolved
  certainty: confirmed
  title: Forest peat soil inherits a containing forested area as its broader kind
  description: The current record has forest soil and peat soil as its broader materials
    and no forested-area parent. A later native definition and reconciled CONFIRM_UNGROUNDED
    decision preserve the minted identity, source path and three ORGANISM assertions.
    The grounding lifecycle now follows those inputs, so this resolution does not
    claim every earlier proposed acceptance detail remained unchanged.
  target_ids:
  - habitatmech:GOLD.35031d7053
  field_paths:
  - parent_habitats
  - curation_history
  evidence_ids:
  - E1
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept broader-parent decision
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source-parent harmonization
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2398
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T150147Z-forest-peat-parent-and-causal-audit
    finding_id: F1
  disposition_reason: The current record has forest soil and peat soil as its broader
    materials and no forested-area parent. A later native definition and reconciled
    CONFIRM_UNGROUNDED decision preserve the minted identity, source path and three
    ORGANISM assertions. The grounding lifecycle now follows those inputs, so this
    resolution does not claim every earlier proposed acceptance detail remained unchanged.
    This is a local scientific disposition; complete quality gates and external issue
    disposition remain pending.
actions: []
limitations:
- Partial same-agent review. Full current QC remains running; the private native-valid
  draft is unsaved and gives no completed-enrichment credit.
- Selected primary Methods, Results, Table 1 and original Figure 2 were reread. The
  prior full-paper assessment is reused and raw experimental measurements were not
  independently reanalyzed.
- The selected study represents one forested peat site with three cores; it does not
  establish universal responses across forest peatlands.
- The separate fen arm differs in chemistry, amendment concentration and added water.
  It is not pooled into this owner or used to increase replication.
- No quantitative treatment-effect test for the heterogeneous swamp isotope response
  is supplied here. Amplicon community changes do not assign causal activity to an
  organism or protein.
- The native definition is supported here by exact source context, ontology parent
  definitions and the inspected Nweze forest-peat experiment. The separate older definition-history
  citation PMID:37148190 was not reacquired or newly reassessed in this follow-up.
- Prior Saari 2004 full-text access limits remain; it is not used for these graph
  claims. No new author request, provider call or source upload occurred.
- The selected Nweze original remains a verified retained source with its earlier
  local registration receipt pending Drive publication; no new shared-copy claim or
  retry is made.
- Current context and source tables were read for this exact owner; there is no exhaustive
  new ontology or protein-database absence claim.
- Historical unavailable checks stay historical. No maintained-file edit, branch push,
  tag publication, issue mutation or change to the exact eighteen-owner application
  occurred.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T150147Z-forest-peat-parent-and-causal-audit
  relationship: Current applied follow-up of the exact material-versus-area finding
    and prospective graph assessment; original access limits retained.
```
