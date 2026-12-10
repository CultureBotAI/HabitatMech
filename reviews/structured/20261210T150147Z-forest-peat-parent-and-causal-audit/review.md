# Forest peat soil: material parent and bounded methane tracer response

- Review: 20261210T150147Z-forest-peat-parent-and-causal-audit
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T14:50:59Z
- Finished UTC: 2026-12-10T15:01:47Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A confirmed material-versus-area parent error requires a single decision correction. Primary isotope experiments support a bounded new graph; no maintained science change or final approval is claimed.

## Scope And Provenance

Whole generated record, sole source concept, relevant maintained rows and native parent routes assessed; original experimental methods, results and Figure 2 inspected.

Selection: Soil-priority review of the forest leaf under the GOLD peat-soil branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75cc9eeba893ea0d365548fff90c1d3e9d372555.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.35031d7053 | data/habitats/terrestrial/forest.yaml | generated | Forest in the GOLD peat-soil context |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Current target closed-schema validation | passed | True | habitatmech:GOLD.35031d7053 | One record scanned with zero errors; structural success does not establish a valid parent relation. |
| Native decision variant | passed | True | habitatmech:GOLD.35031d7053 | Native builds validate both decision sets and confirm exactly one concept changes while assertions and identity remain intact. |
| Final offline quality gates | unavailable | True | habitatmech:GOLD.35031d7053 | The earlier full QC remains active on committed inputs; no terminal pass or completed retained-base publication is claimed. |

## Scientific And Domain Assessments

### Source-qualified forest peat material

identity: supported. Targets: habitatmech:GOLD.35031d7053.

The path supports a distinct microbial soil habitat while preserving its minted source identity and assertion units.

### Parent relation

grounding: concern. Targets: habitatmech:GOLD.35031d7053.

The current containing-area parent violates the strictly-broader relation; the native forest-soil alternative is verified.

### Anoxic tracer response

graph: supported. Targets: habitatmech:GOLD.35031d7053.

Complete chemical amendments support heterogeneous methane-derived CO2 signals under laboratory conditions. Electron-acceptor coupling, taxon-specific activity and field-flux effects remain unresolved.

## Findings

### F1: Forest peat soil inherits a containing forested area as its broader kind

major / open / confirmed; issue key: forest-peat-material-area-parent.

Replace the exact REVIEW decision with GROUND_AS_PARENT targeting forest soil ENVO:00002261. Keep the minted identity, source path and independent peat-soil parent; do not exact-merge the qualified soil or exclude its valid GOLD parent.

## Recommended Actions And Acceptance Checks

### R1

Correct the exact maintained decision, add the scoped experimental graph, append native history and regenerate the target.

- Preserve identity, slug, status, valid peat parent and all three ORGANISM assertions.
- Keep complete amendment formulations, isotope endpoint, replicate heterogeneity and microbial attribution limits explicit.
- Append native history; force and inspect canary; verify complete generated diff and corpus reproduction.
- Pass structural, evidence, ontology, site/map and required full quality gates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/terrestrial/forest.yaml; Whole generated record and exact decision row | supports | The sole-source minted TERRESTRIAL record is NARROW/REVIEWED with forested-area and peat-soil parents, three ORGANISM assertions and no definition, parameters, taxa, graph or exact protein examples. The August 14 REVIEW notes endorse the forested-area match. |
| E2 | data/raw/gold_ecosystem_paths.tsv; Exact Environmental &gt; Terrestrial &gt; Soil &gt; Peat &gt; Forest path, node 5817 | supports | The source path identifies forest peat material; the native path parent resolves to ENVO:00005774. The current forested-area parent instead follows ambiguous bare-label grounding. Exact-path searches in supplemental BioSample and triad tables returned no rows. |
| E3 | data/raw/ontology_terms.tsv; ENVO:00000111, ENVO:00002261 and ENVO:00005774 definitions and subclass rows | supports | Forested area is an area with dense trees, forest soil is soil found in a forested area, and peat soil is histosol formed from decomposing vegetation or organic matter. The material is a narrower forest soil and peat soil, not a kind of the containing forested area. |
| E4 | https://doi.org/10.1093/femsec/fiae153; Original JATS Methods, Table 1, Results, Discussion and conclusions | supports | Nweze et al. sampled a Czech spruce swamp forest. Their 10–30-cm peat microcosms received complete ferric ammonium citrate or sodium sulfate formulations plus 13CH4 under nitrogen-flushed conditions. Headspace 13CO2 provides a scoped tracer endpoint; the design does not isolate co-solutes, electron reduction, an exact taxon or an enzyme. |
| E5 | https://doi.org/10.1093/femsec/fiae153; Original Figure 2A, visually inspected | supports | Amended swamp peat shows heterogeneous isotope enrichment compared with tracer-only swamp microcosms. One sulfate-treated replicate remains near background. Individual trajectories and atom-percent signals must not become an invented significant uniform effect or a gross oxidation rate. |
| E6 | src/habitatmech/seed.py; Native build_corpus comparison using a private one-row decision variant | supports | Both complete decision sets validate. Exactly this concept changes among 3,210, replacing ENVO:00000111 with ENVO:00002261 while preserving ENVO:00005774, the three ORGANISM assertions, NARROW grounding and one reviewed source. No maintained record is written. |

## Limits And Additional Notes

- Partial self-review with maintained science unchanged.
- The older Saari et al. 2004 methane paper was verified at metadata/abstract level but full text was not acquired through the inspected routes; it is not used for graph claims and no author request was sent.
- The selected 2024 original Methods, Results and Discussion and Figure 2 were inspected; supplementary taxonomy files were not inspected and do not support exact functional assignments here.
- The autoclaved control lacked 13CH4 and is not a matched sterile-tracer control.
- The original JATS is registered locally in the configured literature library; Drive publication remains pending.
- Final quality checks and retained-review-base publication remain unfinished.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T150147Z-forest-peat-parent-and-causal-audit
kind: record
repository: CultureBotAI/HabitatMech
title: 'Forest peat soil: material parent and bounded methane tracer response'
started_at: '2026-12-10T14:50:59Z'
finished_at: '2026-12-10T15:01:47Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate scientific assessment by the curation agent; no independent
    endorsement.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A confirmed material-versus-area parent error requires a single decision
  correction. Primary isotope experiments support a bounded new graph; no maintained
  science change or final approval is claimed.
source:
  git_revision: 75cc9eeba893ea0d365548fff90c1d3e9d372555
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/decisions.tsv
    sha256: d63a8439c9997c2d8352c1e663d4a05191d404d0dfeff5119aa580e0364c9dd3
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 76f26607ce13afa5f71e0c4f9ca6db7fe6a89a251754fdf660ec4081d99a4f87
    role: context
  - path: curation/term_requests.tsv
    sha256: 4625b92e89c041c0f467e328567f7bcc53f4637b5938ee796abcec362da01cae
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 2dfb3c620aaffeed399401da4f1827267c147907627bac3cb133e262b217a7c3
    role: context
  - path: data/habitats/terrestrial/forest.yaml
    sha256: 6807b2af47e5b5b5fec2b99d3d20c1fb9aaa23848f1142946a6e9572d90eca86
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
  - path: data/raw/isolation_source_groundings.tsv
    sha256: ab6a997359aab961c40928f9b13e06adb6dc43124fa3de821819570dd87f43b8
    role: context
  - path: data/raw/ontology_subclass_edges.tsv
    sha256: b06a709f4e47abf0417e5a8907b671dc057dd4b5ca10518d3f60c043911d65a3
    role: context
  - path: data/raw/ontology_terms.tsv
    sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
    role: context
  - path: docs/CURATION.md
    sha256: 11d29407fdcfe4e1858cb87216f142cba48cc03f3341df11b9410fbe2e0b49f9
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
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
  - path: src/habitatmech/seed.py
    sha256: 35ab365591562452b7ce268a3cc8e9b3b0b4461362f2f872c674838dcdb6f021
    role: context
targets:
- target_id: habitatmech:GOLD.35031d7053
  path: data/habitats/terrestrial/forest.yaml
  label: Forest in the GOLD peat-soil context
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept broader-parent decision
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Planned mechanism overlay, absent from the ignored-inclusive current search
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source-parent harmonization
scope:
  description: Whole generated record, sole source concept, relevant maintained rows
    and native parent routes assessed; original experimental methods, results and
    Figure 2 inspected.
  selection: Soil-priority review of the forest leaf under the GOLD peat-soil branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.35031d7053
  exclusions:
  - target: The separate fen experimental arm
    reason: Different habitat, chemistry and amendment dose; it is not pooled into
      the forest-peat example.
  - target: Exact microbial taxa and proteins
    reason: 16S associations do not establish the organisms or enzymes responsible
      for the tracer response.
checks:
- check_id: C1
  name: Current target closed-schema validation
  command: just validate-strict data/habitats/terrestrial/forest.yaml
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: One record scanned with zero errors; structural success does not establish
    a valid parent relation.
- check_id: C2
  name: Native decision variant
  command: .venv/bin/python .temp/soil-causal-20261210/prove_forest_peat_decision.py
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: Native builds validate both decision sets and confirm exactly one concept
    changes while assertions and identity remain intact.
- check_id: C3
  name: Final offline quality gates
  command: just qc
  status: unavailable
  required: true
  target_ids:
  - habitatmech:GOLD.35031d7053
  summary: The earlier full QC remains active on committed inputs; no terminal pass
    or completed retained-base publication is claimed.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/terrestrial/forest.yaml
  locator: Whole generated record and exact decision row
  summary: The sole-source minted TERRESTRIAL record is NARROW/REVIEWED with forested-area
    and peat-soil parents, three ORGANISM assertions and no definition, parameters,
    taxa, graph or exact protein examples. The August 14 REVIEW notes endorse the
    forested-area match.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
- evidence_id: E2
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: Exact Environmental > Terrestrial > Soil > Peat > Forest path, node 5817
  summary: The source path identifies forest peat material; the native path parent
    resolves to ENVO:00005774. The current forested-area parent instead follows ambiguous
    bare-label grounding. Exact-path searches in supplemental BioSample and triad
    tables returned no rows.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
- evidence_id: E3
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00000111, ENVO:00002261 and ENVO:00005774 definitions and subclass
    rows
  summary: Forested area is an area with dense trees, forest soil is soil found in
    a forested area, and peat soil is histosol formed from decomposing vegetation
    or organic matter. The material is a narrower forest soil and peat soil, not a
    kind of the containing forested area.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Original JATS Methods, Table 1, Results, Discussion and conclusions
  summary: Nweze et al. sampled a Czech spruce swamp forest. Their 10–30-cm peat microcosms
    received complete ferric ammonium citrate or sodium sulfate formulations plus
    13CH4 under nitrogen-flushed conditions. Headspace 13CO2 provides a scoped tracer
    endpoint; the design does not isolate co-solutes, electron reduction, an exact
    taxon or an enzyme.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
  snapshot_sha256: dc70f746a3735992f4e2568e0efdf79e1d6d118a847e24ae6513f26fa790022a
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1093/femsec/fiae153
  locator: Original Figure 2A, visually inspected
  summary: Amended swamp peat shows heterogeneous isotope enrichment compared with
    tracer-only swamp microcosms. One sulfate-treated replicate remains near background.
    Individual trajectories and atom-percent signals must not become an invented significant
    uniform effect or a gross oxidation rate.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
  snapshot_sha256: 6e33b485e394c1cea01e9618c9d60668991bbeaed4b5441d9ff2e0f1b63be21f
- evidence_id: E6
  kind: record_content
  reference: src/habitatmech/seed.py
  locator: Native build_corpus comparison using a private one-row decision variant
  summary: Both complete decision sets validate. Exactly this concept changes among
    3,210, replacing ENVO:00000111 with ENVO:00002261 while preserving ENVO:00005774,
    the three ORGANISM assertions, NARROW grounding and one reviewed source. No maintained
    record is written.
  accessed_at: '2026-12-10T15:01:47Z'
  support: supports
  snapshot_sha256: b27a0e8d58571d796ba919ad42fbe697f1409719c5d1a38208e5981e19e073db
assessments:
- assessment_id: A1
  area: identity
  topic: Source-qualified forest peat material
  outcome: supported
  summary: The path supports a distinct microbial soil habitat while preserving its
    minted source identity and assertion units.
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A2
  area: grounding
  topic: Parent relation
  outcome: concern
  summary: The current containing-area parent violates the strictly-broader relation;
    the native forest-soil alternative is verified.
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
- assessment_id: A3
  area: graph
  topic: Anoxic tracer response
  outcome: supported
  summary: Complete chemical amendments support heterogeneous methane-derived CO2
    signals under laboratory conditions. Electron-acceptor coupling, taxon-specific
    activity and field-flux effects remain unresolved.
  target_ids:
  - habitatmech:GOLD.35031d7053
  evidence_ids:
  - E4
  - E5
findings:
- finding_id: F1
  issue_key: forest-peat-material-area-parent
  category: grounding
  severity: major
  status: open
  certainty: confirmed
  title: Forest peat soil inherits a containing forested area as its broader kind
  description: Replace the exact REVIEW decision with GROUND_AS_PARENT targeting forest
    soil ENVO:00002261. Keep the minted identity, source path and independent peat-soil
    parent; do not exact-merge the qualified soil or exclude its valid GOLD parent.
  target_ids:
  - habitatmech:GOLD.35031d7053
  field_paths:
  - parent_habitats
  - curation_history
  evidence_ids:
  - E1
  - E2
  - E3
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
actions:
- action_id: R1
  description: Correct the exact maintained decision, add the scoped experimental
    graph, append native history and regenerate the target.
  finding_ids:
  - F1
  target_ids:
  - habitatmech:GOLD.35031d7053
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: Exact source-concept broader-parent decision
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forest.yaml
    role: Planned mechanism overlay, absent from the ignored-inclusive current search
  - repository: CultureBotAI/HabitatMech
    path: src/habitatmech/seed.py
    role: Native generator and source-parent harmonization
  generator: src/habitatmech/seed.py via write_validated_habitat; native site builders
  acceptance_checks:
  - Preserve identity, slug, status, valid peat parent and all three ORGANISM assertions.
  - Keep complete amendment formulations, isotope endpoint, replicate heterogeneity
    and microbial attribution limits explicit.
  - Append native history; force and inspect canary; verify complete generated diff
    and corpus reproduction.
  - Pass structural, evidence, ontology, site/map and required full quality gates.
limitations:
- Partial self-review with maintained science unchanged.
- The older Saari et al. 2004 methane paper was verified at metadata/abstract level
  but full text was not acquired through the inspected routes; it is not used for
  graph claims and no author request was sent.
- The selected 2024 original Methods, Results and Discussion and Figure 2 were inspected;
  supplementary taxonomy files were not inspected and do not support exact functional
  assignments here.
- The autoclaved control lacked 13CH4 and is not a matched sterile-tracer control.
- The original JATS is registered locally in the configured literature library; Drive
  publication remains pending.
- Final quality checks and retained-review-base publication remain unfinished.
links:
- https://github.com/CultureBotAI/HabitatMech/issues/2398
- https://doi.org/10.1093/femsec/fiae153
```
