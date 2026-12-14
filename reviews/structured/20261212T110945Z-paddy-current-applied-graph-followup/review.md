# Paddy field soil: applied greenhouse graph and preserved source scope

- Review: 20261212T110945Z-paddy-current-applied-graph-followup
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-12T11:08:44.485611Z
- Finished UTC: 2026-12-12T11:09:45.825245Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The current three-edge graph supports bounded greenhouse genotype effects and explicitly distinguishes the context edge. The earlier causal-scope finding is resolved for the inspected owner. Full current quality and publication gates remain pending.

## Scope And Provenance

Whole current paddy-field-soil record, all three graph edges, exact maintained source rows and historical change.

Selection: One earlier graph-bearing soil owner requiring an applied comparison after its saved audit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98f7b6e9ef94b249119e32f07fb7c887ded243b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00005740 | data/habitats/terrestrial/paddy_field_soil.yaml | generated | paddy field soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current strict record validation | passed | True | ENVO:00005740 | Observed terminal session 58179 exit 0; log SHA256 5f2f9b9c0bf496c15847ed6c0379717480498478ce7bcfdc4ae52f8e31219966. |
| Current overlay validation | passed | True | ENVO:00005740 | Observed terminal session 17985 exit 0; log SHA256 7aa0a9f1019b592cf13d8603d32dcf8529c0d5318b8f304656003ff2aa750e4a. |
| Current native and historical fidelity | passed | True | ENVO:00005740 | Observed terminal session 41471 exit 0; log SHA256 3371faa1cdcf84e5fa70ced558f968436505446538bc27705c9fc22703f6264a. |
| Complete current quality and product gates | unavailable | True | ENVO:00005740 | Session 32292 is still running at the frozen revision. Its unfinished result and older failures are not treated as passes. |

## Scientific And Domain Assessments

### Material identity and hierarchy

identity: supported. Targets: ENVO:00005740.

Paddy soil is the sampled material. Its local paddy-field and broad terrestrial-biome triad contexts do not replace that identity. Soil, agricultural soil and field soil are broader material classes.

### Separate source units, parameters and taxa

provenance: supported. Targets: ENVO:00005740.

The frozen organism count is not combined with the later 785-biosample aggregate or the 749-sample triad summary. PREGO scores, ranks, unlabeled taxa and 30-member candidate pool are retained without turning associations into mechanism evidence. No measured-parameter annotation is added.

### Every applied edge and study scope

graph: supported. Targets: ENVO:00005740.

Both genotype-to-emission edges match the plotted greenhouse comparisons. The habitat-to-process edge is labeled as observational context. Compound exudates, transcript ratios, modeled hydrogen flux and a universal oxidation fraction are excluded as causal mediators.

### Explicit stable-ID retirement

provenance: supported. Targets: ENVO:00005740.

The retained graph and habitat identities are unchanged. Unsupported edges and their corresponding nodes were explicitly retired in history; new IDs represent the new experimental comparisons.

### Final gates and assessment persistence

completeness: unknown. Targets: ENVO:00005740.

The scoped scientific correction is supported. The running whole-repository gate and final native saving/publication steps remain outstanding.

## Findings

### F1: Earlier causal-scope overclaim removed from the active graph

major / resolved / confirmed; issue key: paddy-field-soil-causal-scope.

The current graph replaces the unsupported microbial chain with the directly measured greenhouse genotype contrasts and an explicitly contextual attachment.

Disposition: The entire affected owner and all current edges were reread. Exact native and historical comparisons verify the replacement and explicit ID retirements. Resolution is limited to the scientific-scope defect in these local bytes; full QC and external issue closure are not claimed.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/paddy_field_soil.yaml; Whole current record and maintained overlay | supports | Four nodes and three edges retain the graph and habitat IDs. One edge is explicitly contextual; two report genotype contrasts. The obsolete nodes and edges are named in append-only curation history. |
| E2 | Maintained source and ontology rows; Exact owner, two source concepts, source path and parents | supports | Both source concepts have ITEM reviews. The record preserves 133 GOLD organism assertions and the separate 30-taxon PREGO pool, with its available 25 ranked annotations. Three broader soil parents match their native contributions. |
| E3 | https://doi.org/10.1038/s41467-026-68640-9; Results on greenhouse emissions; Methods, soil collection and methane measurement | supports | Randomized greenhouse tubs contained submerged Capay-series rice soil. Repeated sampling used different plants, and cumulative flux was integrated by tub. The reported PSY1 and PSY2 decreases are experimental net-emission contrasts, not measurements of isolated microbial mediation. |
| E4 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-68640-9/MediaObjects/41467_2026_68640_MOESM1_ESM.pdf; Supplementary Figure 3b, original PDF page 4, rendered page visually reread | supports | The plot distinguishes Kitaake, PSY1-17 and PSY2-34 cumulative-flux groups. Its caption specifies ANOVA followed by Tukey comparisons. No exact values were digitized or raw statistical analysis reconstructed. |
| E5 | .temp/soil-causal-20261210/paddy-current-bridge-98f7b6.json; Native complete-corpus construction and historical target comparison | supports | The current target is byte-identical to a validated native projection from the 3218-owner corpus. Only graph and append-only history fields differ from the exact historical target bytes. |
| E6 | reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml; F1, paddy-field-soil-causal-scope | supports | The predecessor identifies the unsupported association-to-causality chain, study conflation and transferred oxidation percentage. These claims are absent from the current active graph. |

## Limits And Additional Notes

- The complete baseline quality gate is still running. This private draft is not saved and carries no completed-enrichment or publication credit.
- Primary-source acquisition and identity verification from the earlier audit are reused. Selected experimental methods, results and rendered Supplementary Figure 3 were reread; no new full-paper review or raw-data analysis is claimed.
- The earlier abstract-only assessment of the 2024 community survey is retained without asserting that its full text contains no experiments.
- Source taxon rows are checked against their committed projection; original upstream observation chains and current taxonomic authority were not independently reacquired.
- The graph describes net methane emissions and does not establish an isolated microbial mediator, field efficacy or field yield.
- The primary article and supplement remain durable local library imports with publication pending according to the retained receipts; no new upload or shared-copy claim is made.
- No external issue status is changed by this assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T110945Z-paddy-current-applied-graph-followup
kind: record
repository: CultureBotAI/HabitatMech
title: 'Paddy field soil: applied greenhouse graph and preserved source scope'
started_at: '2026-12-12T11:08:44.485611Z'
finished_at: '2026-12-12T11:09:45.825245Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same-agent follow-up of the earlier audit and implemented correction;
    not independent peer review.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The current three-edge graph supports bounded greenhouse genotype effects
  and explicitly distinguishes the context edge. The earlier causal-scope finding
  is resolved for the inspected owner. Full current quality and publication gates
  remain pending.
source:
  git_revision: 98f7b6e9ef94b249119e32f07fb7c887ded243b6
  state: git_commit
  inputs:
  - path: curation/causal_graphs/paddy_field_soil.yaml
    sha256: 50da8e70ecb80fc340c17f2e321133447e46dbc6db9265861750a5d69960103f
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
  - path: curation/term_requests.tsv
    sha256: 5776b89138e7934a1068753d142e4efbf3eb421e6faae39e8d3de1bd7f1e02b9
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 4e607e355778e240706ae02973fdfb3c937803cccb18e86a9e0150f50f5b3760
    role: context
  - path: data/habitats/terrestrial/paddy_field_soil.yaml
    sha256: fbfa4a09d7f9874c23babebb53025366eb48f19eb8850912b6b069b72ecf70af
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
  - path: docs/HARMONIZATION.md
    sha256: ee39d3cd29115ee14f5e7386169c76c47d471ebdc2502c008c49d30fb44918f1
    role: context
  - path: docs/record-review-profile.md
    sha256: 105b3c8e10f43ce689b05d3089d3a8be1d713a98dd6806e11be37ebd85b10590
    role: context
  - path: reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml
    sha256: 1340b58c41d8e5ae1d9484df7c8cef6881f97b88fa915c001282eebc1085bc89
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: f2142f294e29217b37e73640781ea75ce99ff392e3ae18a8459997a04eebdf3e
    role: context
targets:
- target_id: ENVO:00005740
  path: data/habitats/terrestrial/paddy_field_soil.yaml
  label: paddy field soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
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
    path: curation/term_requests.tsv
    role: Maintained native identity, source or graph input
  - repository: CultureBotAI/HabitatMech
    path: data/habitats/PATHS.tsv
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
  description: Whole current paddy-field-soil record, all three graph edges, exact
    maintained source rows and historical change.
  selection: One earlier graph-bearing soil owner requiring an applied comparison
    after its saved audit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - ENVO:00005740
  exclusions:
  - target: Other corpus records, all possible paddy mechanisms and independent reanalysis
      of raw experimental measurements
    reason: This is a bounded review of the applied correction and its source scope.
checks:
- check_id: C1
  name: Current strict record validation
  command: just validate-strict data/habitats/terrestrial/paddy_field_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: Observed terminal session 58179 exit 0; log SHA256 5f2f9b9c0bf496c15847ed6c0379717480498478ce7bcfdc4ae52f8e31219966.
- check_id: C2
  name: Current overlay validation
  command: just validate-causal curation/causal_graphs/paddy_field_soil.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: Observed terminal session 17985 exit 0; log SHA256 7aa0a9f1019b592cf13d8603d32dcf8529c0d5318b8f304656003ff2aa750e4a.
- check_id: C3
  name: Current native and historical fidelity
  command: uv run python .temp/soil-causal-20261210/bridge_paddy_current_98.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - ENVO:00005740
  summary: Observed terminal session 41471 exit 0; log SHA256 3371faa1cdcf84e5fa70ced558f968436505446538bc27705c9fc22703f6264a.
- check_id: C4
  name: Complete current quality and product gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - ENVO:00005740
  summary: Session 32292 is still running at the frozen revision. Its unfinished result
    and older failures are not treated as passes.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/paddy_field_soil.yaml
  locator: Whole current record and maintained overlay
  summary: Four nodes and three edges retain the graph and habitat IDs. One edge is
    explicitly contextual; two report genotype contrasts. The obsolete nodes and edges
    are named in append-only curation history.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: fbfa4a09d7f9874c23babebb53025366eb48f19eb8850912b6b069b72ecf70af
- evidence_id: E2
  kind: record_content
  reference: Maintained source and ontology rows
  locator: Exact owner, two source concepts, source path and parents
  summary: Both source concepts have ITEM reviews. The record preserves 133 GOLD organism
    assertions and the separate 30-taxon PREGO pool, with its available 25 ranked
    annotations. Three broader soil parents match their native contributions.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: 29747108bbabe1f1f00e7defe38c6b499ca389b678bf91b94fd0e18dba795bdc
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-026-68640-9
  locator: Results on greenhouse emissions; Methods, soil collection and methane measurement
  summary: Randomized greenhouse tubs contained submerged Capay-series rice soil.
    Repeated sampling used different plants, and cumulative flux was integrated by
    tub. The reported PSY1 and PSY2 decreases are experimental net-emission contrasts,
    not measurements of isolated microbial mediation.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: ca1222186cb9dbc6ab76a035190fc1e01ca82fee0c7d730d21f4f2f381d040d0
- evidence_id: E4
  kind: primary_source
  reference: https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-68640-9/MediaObjects/41467_2026_68640_MOESM1_ESM.pdf
  locator: Supplementary Figure 3b, original PDF page 4, rendered page visually reread
  summary: The plot distinguishes Kitaake, PSY1-17 and PSY2-34 cumulative-flux groups.
    Its caption specifies ANOVA followed by Tukey comparisons. No exact values were
    digitized or raw statistical analysis reconstructed.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: 00036a088788b182315e9810e0598850d34f633cf0887e057eadc97fc06bdd33
- evidence_id: E5
  kind: validation
  reference: .temp/soil-causal-20261210/paddy-current-bridge-98f7b6.json
  locator: Native complete-corpus construction and historical target comparison
  summary: The current target is byte-identical to a validated native projection from
    the 3218-owner corpus. Only graph and append-only history fields differ from the
    exact historical target bytes.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: ea8f6e7db17bb5c1545cba54c8696f9d44b930c31033d4b8349a295d5cf9af54
- evidence_id: E6
  kind: prior_review
  reference: reviews/structured/20261210T090235Z-paddy-field-soil-causal-audit/review.yaml
  locator: F1, paddy-field-soil-causal-scope
  summary: The predecessor identifies the unsupported association-to-causality chain,
    study conflation and transferred oxidation percentage. These claims are absent
    from the current active graph.
  accessed_at: '2026-12-12T11:09:45.825245Z'
  support: supports
  snapshot_sha256: 1340b58c41d8e5ae1d9484df7c8cef6881f97b88fa915c001282eebc1085bc89
assessments:
- assessment_id: A1
  area: identity
  topic: Material identity and hierarchy
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  - E5
  summary: Paddy soil is the sampled material. Its local paddy-field and broad terrestrial-biome
    triad contexts do not replace that identity. Soil, agricultural soil and field
    soil are broader material classes.
- assessment_id: A2
  area: provenance
  topic: Separate source units, parameters and taxa
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E2
  summary: The frozen organism count is not combined with the later 785-biosample
    aggregate or the 749-sample triad summary. PREGO scores, ranks, unlabeled taxa
    and 30-member candidate pool are retained without turning associations into mechanism
    evidence. No measured-parameter annotation is added.
- assessment_id: A3
  area: graph
  topic: Every applied edge and study scope
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E3
  - E4
  summary: Both genotype-to-emission edges match the plotted greenhouse comparisons.
    The habitat-to-process edge is labeled as observational context. Compound exudates,
    transcript ratios, modeled hydrogen flux and a universal oxidation fraction are
    excluded as causal mediators.
- assessment_id: A4
  area: provenance
  topic: Explicit stable-ID retirement
  outcome: supported
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E1
  - E5
  - E6
  summary: The retained graph and habitat identities are unchanged. Unsupported edges
    and their corresponding nodes were explicitly retired in history; new IDs represent
    the new experimental comparisons.
- assessment_id: A5
  area: completeness
  topic: Final gates and assessment persistence
  outcome: unknown
  target_ids:
  - ENVO:00005740
  evidence_ids:
  - E5
  summary: The scoped scientific correction is supported. The running whole-repository
    gate and final native saving/publication steps remain outstanding.
findings:
- finding_id: F1
  issue_key: paddy-field-soil-causal-scope
  category: graph
  severity: major
  status: resolved
  certainty: confirmed
  title: Earlier causal-scope overclaim removed from the active graph
  description: The current graph replaces the unsupported microbial chain with the
    directly measured greenhouse genotype contrasts and an explicitly contextual attachment.
  target_ids:
  - ENVO:00005740
  field_paths:
  - causal_graphs[0].description
  - causal_graphs[0].nodes
  - causal_graphs[0].edges
  evidence_ids:
  - E1
  - E3
  - E4
  - E5
  - E6
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/paddy_field_soil.yaml
    role: causal mechanism overlay
  external_issues:
  - https://github.com/CultureBotAI/HabitatMech/issues/2377
  previous_occurrences:
  - repository: CultureBotAI/HabitatMech
    review_id: 20261210T090235Z-paddy-field-soil-causal-audit
    finding_id: F1
  disposition_reason: The entire affected owner and all current edges were reread.
    Exact native and historical comparisons verify the replacement and explicit ID
    retirements. Resolution is limited to the scientific-scope defect in these local
    bytes; full QC and external issue closure are not claimed.
actions: []
limitations:
- The complete baseline quality gate is still running. This private draft is not saved
  and carries no completed-enrichment or publication credit.
- Primary-source acquisition and identity verification from the earlier audit are
  reused. Selected experimental methods, results and rendered Supplementary Figure
  3 were reread; no new full-paper review or raw-data analysis is claimed.
- The earlier abstract-only assessment of the 2024 community survey is retained without
  asserting that its full text contains no experiments.
- Source taxon rows are checked against their committed projection; original upstream
  observation chains and current taxonomic authority were not independently reacquired.
- The graph describes net methane emissions and does not establish an isolated microbial
  mediator, field efficacy or field yield.
- The primary article and supplement remain durable local library imports with publication
  pending according to the retained receipts; no new upload or shared-copy claim is
  made.
- No external issue status is changed by this assessment.
related_reviews:
- repository: CultureBotAI/HabitatMech
  review_id: 20261210T090235Z-paddy-field-soil-causal-audit
  relationship: Reassesses the exact current owner and resolves the scoped graph finding
    while retaining unavailable full-gate status.
```
