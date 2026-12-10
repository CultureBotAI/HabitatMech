# proglacial forefield soil: scoped causal-graph assessment

- Review: 20261210T111202Z-forefield_soil-causal-pending-checks
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-10T08:28:22Z
- Finished UTC: 2026-12-10T11:12:02Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: partial
- Verdict: blocked
- Scientific review: true

## Summary

Three experimentally supported causal edges are attached to the exact soil record. Incorrect inherited definition citations were corrected. Scientific evidence is supported within the stated scope, but final QC and provenance-tag publication are not complete.

## Scope And Provenance

Entire generated record read; scientific verdict covers causal graphs, their exact habitat attachment, corrected citation provenance and affected hierarchy. It is not a new exhaustive ontology search or a certification of every synonym.

Selection: Exact ID and locked record path, selected from the frozen 3209-record inventory because the soil record had no maintained causal graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aa9860269d03002cdd69d243ab48c9f72c3ff11e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| habitatmech:GOLD.c5545d6102 | data/habitats/terrestrial/forefield_soil.yaml | generated | proglacial forefield soil |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Overlay LinkML validation | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| All overlays | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Target closed-schema validation | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Corpus reproduction | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Session history | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Offline quality gates | failed | True | habitatmech:GOLD.c5545d6102 | The initial just qc run was deliberately interrupted while verifying historical review provenance after 871 tests passed and 24 skipped in 8854.58 seconds. This is a non-passing partial run, superseded by the expanded batch; no full-QC pass is claimed. |
| Branch whitespace | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Ontology ID-label correspondence | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Generated site | passed | True | habitatmech:GOLD.c5545d6102 | Observed successful check; full-corpus deterministic checks do not establish scientific support for other records. |
| Fresh full QC after expanded batch | unavailable | True | habitatmech:GOLD.c5545d6102 | A new complete quality-gate run is required after all prepared changes are applied and generated; the earlier interrupted run cannot satisfy it. |

## Scientific And Domain Assessments

### Exact habitat owner and source scope

identity: supported. Targets: habitatmech:GOLD.c5545d6102.

The graph is attached to the exact source-defined soil habitat; no host, taxon or similarly named sibling was substituted. All source attestations and native review status are preserved.

### Intervention-supported causal edges

graph: supported. Targets: habitatmech:GOLD.c5545d6102.

Combined C/N addition stimulated early-stage mineral-soil respiration; glucose alone and combined C/N addition stimulated late-stage mineral-soil respiration. Neither early nutrient-alone effects nor increased biomass are asserted.

### Corrected definition evidence and generated ownership

provenance: supported. Targets: habitatmech:GOLD.c5545d6102.

The unrelated inherited citations were replaced in both maintained tables. The seeder projects the corrected references and append-only session history records the changes. Generated YAML was not hand-edited.

### Scientific limits of this assessment

scope: supported. Targets: habitatmech:GOLD.c5545d6102.

The mechanism is a condition-scoped soil experiment, not a universal ecological pathway or a species-specific protein mechanism. Broader corpus graph support and other habitat records remain unassessed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/raw/gold_ecosystem_paths.tsv; gold.ecosystem:6300 | supports | Inspected exact GOLD source path, minted identifier, definition/decision rows and PATHS.tsv assignment. Source occurrence is distinct from mechanism evidence. |
| E2 | https://doi.org/10.3402/polar.v26i1.6201; Methods pp. 23-25; Results pp. 25-27; Fig. 2a-b | supports | Inspected full-text experimental interventions, controls and measured responses. Every graph edge is restricted to those conditions. |
| E3 | curation/causal_graphs/forefield_soil.yaml; causal_graphs[0], all nodes and all three edges | supports | Re-read the complete overlay and regenerated record. Edge direction, experimental factor, response, reference, source type and scope agree with the inspected primary study. |
| E4 | data/raw/ontology_terms.tsv; ENVO:00001998 soil; proglacial_area.yaml definition and source path | supports | The forefield soil identity is narrower than soil and compatible with the maintained proglacial-soil parent; the graph is specifically an example from a Svalbard forefield. |

## Limits And Additional Notes

- Laboratory perturbations establish responses under the specified conditions; effects are not asserted for every soil in the class.
- No organism-specific genes or proteins were resolved by these community-level experiments.
- Shared literature CLI ingestion is locally durable, but Drive publication returned exit 2 and remains pending.
- Self-review; no claim of independent reviewer approval.
- Final scientific completion remains pending a fresh full QC run; the interrupted run returned exit 2.
- Publishing required persistent review-base tags is awaiting explicit user approval after automatic approval review rejected that operation. Local scientific curation remains authorized.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T111202Z-forefield_soil-causal-pending-checks
kind: record
repository: CultureBotAI/HabitatMech
title: 'proglacial forefield soil: scoped causal-graph assessment'
started_at: '2026-12-10T08:28:22Z'
finished_at: '2026-12-10T11:12:02Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate claim-by-claim pass by the agent that authored this
    batch; not independent human or second-agent approval.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: partial
verdict: blocked
scientific_review: true
summary: Three experimentally supported causal edges are attached to the exact soil
  record. Incorrect inherited definition citations were corrected. Scientific evidence
  is supported within the stated scope, but final QC and provenance-tag publication
  are not complete.
source:
  git_revision: aa9860269d03002cdd69d243ab48c9f72c3ff11e
  state: git_commit
  inputs:
  - path: .claude/skills/curate-causal-graphs/SKILL.md
    sha256: 412a42f00a527d4bcec3abfbe7846cb78e1d319f4d4d68f762c5a647515d37ad
    role: context
  - path: curation/causal_graphs/forefield_soil.yaml
    sha256: e84e2a8b038904dd9970cb219b34c38c034e7a869297d23677c016b5e278ca4d
    role: context
  - path: curation/decisions.tsv
    sha256: 4033f14336f3e2be053e0a553bc89331db0a525a9cd2ece6679dbbe2cd00206a
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 577bb9b617a1a7f33b006384182a6ba6d17b92823d81a0a4144cc647366dc7f1
    role: context
  - path: curation/term_requests.tsv
    sha256: 06899933f50e4e11961f2932e3f176b11511c40a3dc984879a7ed48838fc6ebc
    role: context
  - path: data/habitats/terrestrial/forefield_soil.yaml
    sha256: 4493b9bfcdc246d962c9911a196f3c5a5c0a5fad4770f436372297108a6a35c0
    role: target
  - path: data/habitats/terrestrial/proglacial_area.yaml
    sha256: 4447e0dda2eced7df90aa9b2fd38cc6e39a7d2a8f2c225abccddaebe1d045fee
    role: context
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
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
  - path: docs/RESEARCH.md
    sha256: 82c5471890d310bf8fd33141d5596f847bfc1eb6091c2db6f485388435e067af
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
targets:
- target_id: habitatmech:GOLD.c5545d6102
  path: data/habitats/terrestrial/forefield_soil.yaml
  label: proglacial forefield soil
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/forefield_soil.yaml
    role: mechanism overlay
  - repository: CultureBotAI/HabitatMech
    path: curation/decisions.tsv
    role: identity and evidence notes
  - repository: CultureBotAI/HabitatMech
    path: curation/term_requests.tsv
    role: definition and definition evidence
  - repository: CultureBotAI/HabitatMech
    path: curation/gold_parent_exclusions.tsv
    role: source-context parent exclusions
  - repository: CultureBotAI/HabitatMech
    path: data/raw/gold_ecosystem_paths.tsv
    role: GOLD source path
scope:
  description: Entire generated record read; scientific verdict covers causal graphs,
    their exact habitat attachment, corrected citation provenance and affected hierarchy.
    It is not a new exhaustive ontology search or a certification of every synonym.
  selection: Exact ID and locked record path, selected from the frozen 3209-record
    inventory because the soil record had no maintained causal graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - habitatmech:GOLD.c5545d6102
  exclusions:
  - target: Other 3208 records
    reason: Not scientifically assessed by this per-record observation.
checks:
- check_id: C1
  name: Overlay LinkML validation
  status: passed
  required: true
  command: just validate-causal curation/causal_graphs/forefield_soil.yaml
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C2
  name: All overlays
  status: passed
  required: true
  command: just validate-causal-all
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C3
  name: Target closed-schema validation
  status: passed
  required: true
  command: just validate-strict data/habitats/terrestrial/acid_sulfate_soil.yaml data/habitats/terrestrial/forefield_soil.yaml
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C4
  name: Corpus reproduction
  status: passed
  required: true
  command: just verify-corpus
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C5
  name: Session history
  status: passed
  required: true
  command: just validate-history
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C6
  name: Offline quality gates
  status: failed
  required: true
  command: just qc
  exit_code: 2
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: The initial just qc run was deliberately interrupted while verifying historical
    review provenance after 871 tests passed and 24 skipped in 8854.58 seconds. This
    is a non-passing partial run, superseded by the expanded batch; no full-QC pass
    is claimed.
- check_id: C7
  name: Branch whitespace
  status: passed
  required: true
  command: git diff 39384059ac5cb99733be91b58f54c837d5dc6c85..HEAD --check
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C8
  name: Ontology ID-label correspondence
  status: passed
  required: true
  command: just validate-products
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C9
  name: Generated site
  status: passed
  required: true
  command: just render
  exit_code: 0
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: Observed successful check; full-corpus deterministic checks do not establish
    scientific support for other records.
- check_id: C10
  name: Fresh full QC after expanded batch
  status: unavailable
  required: true
  command: just qc
  target_ids:
  - habitatmech:GOLD.c5545d6102
  summary: A new complete quality-gate run is required after all prepared changes
    are applied and generated; the earlier interrupted run cannot satisfy it.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/raw/gold_ecosystem_paths.tsv
  locator: gold.ecosystem:6300
  accessed_at: '2026-12-10T11:12:02Z'
  support: supports
  summary: Inspected exact GOLD source path, minted identifier, definition/decision
    rows and PATHS.tsv assignment. Source occurrence is distinct from mechanism evidence.
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.3402/polar.v26i1.6201
  locator: Methods pp. 23-25; Results pp. 25-27; Fig. 2a-b
  accessed_at: '2026-12-10T11:12:02Z'
  support: supports
  summary: Inspected full-text experimental interventions, controls and measured responses.
    Every graph edge is restricted to those conditions.
- evidence_id: E3
  kind: record_content
  reference: curation/causal_graphs/forefield_soil.yaml
  locator: causal_graphs[0], all nodes and all three edges
  accessed_at: '2026-12-10T11:12:02Z'
  support: supports
  summary: Re-read the complete overlay and regenerated record. Edge direction, experimental
    factor, response, reference, source type and scope agree with the inspected primary
    study.
- evidence_id: E4
  kind: authority
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00001998 soil; proglacial_area.yaml definition and source path
  accessed_at: '2026-12-10T11:12:02Z'
  support: supports
  summary: The forefield soil identity is narrower than soil and compatible with the
    maintained proglacial-soil parent; the graph is specifically an example from a
    Svalbard forefield.
assessments:
- assessment_id: A1
  area: identity
  topic: Exact habitat owner and source scope
  outcome: supported
  summary: The graph is attached to the exact source-defined soil habitat; no host,
    taxon or similarly named sibling was substituted. All source attestations and
    native review status are preserved.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E1
  - E4
- assessment_id: A2
  area: graph
  topic: Intervention-supported causal edges
  outcome: supported
  summary: Combined C/N addition stimulated early-stage mineral-soil respiration;
    glucose alone and combined C/N addition stimulated late-stage mineral-soil respiration.
    Neither early nutrient-alone effects nor increased biomass are asserted.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E2
  - E3
- assessment_id: A3
  area: provenance
  topic: Corrected definition evidence and generated ownership
  outcome: supported
  summary: The unrelated inherited citations were replaced in both maintained tables.
    The seeder projects the corrected references and append-only session history records
    the changes. Generated YAML was not hand-edited.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E1
  - E2
  - E3
- assessment_id: A4
  area: scope
  topic: Scientific limits of this assessment
  outcome: supported
  summary: The mechanism is a condition-scoped soil experiment, not a universal ecological
    pathway or a species-specific protein mechanism. Broader corpus graph support
    and other habitat records remain unassessed.
  target_ids:
  - habitatmech:GOLD.c5545d6102
  evidence_ids:
  - E2
  - E3
findings: []
actions: []
limitations:
- Laboratory perturbations establish responses under the specified conditions; effects
  are not asserted for every soil in the class.
- No organism-specific genes or proteins were resolved by these community-level experiments.
- Shared literature CLI ingestion is locally durable, but Drive publication returned
  exit 2 and remains pending.
- Self-review; no claim of independent reviewer approval.
- Final scientific completion remains pending a fresh full QC run; the interrupted
  run returned exit 2.
- Publishing required persistent review-base tags is awaiting explicit user approval
  after automatic approval review rejected that operation. Local scientific curation
  remains authorized.
```
