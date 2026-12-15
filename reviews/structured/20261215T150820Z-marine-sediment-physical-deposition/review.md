# Field evidence for particle deposition and organic matter burial in marine sediment

- Review: 20261215T150820Z-marine-sediment-physical-deposition
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T15:05:06.087334Z
- Finished UTC: 2026-12-15T15:08:20.238577Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two existing physical edges can be strengthened with separate measurements. Station M traps and photographs document particle deposition in the northeast Pacific. A southern Japan Trench core contains measured organic carbon in a redeposited event bed.

## Scope And Provenance

The first two edges of the existing sulfur-cycle graph and their original review citation.

Selection: Measured particle arrival and burial at two named marine field sites.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:03000033 | data/habitats/aquatic/marine_sediment.yaml | generated | marine sediment |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Baseline record | passed | True | ENVO:03000033 | The committed habitat passed native validation. |
| Proposed overlay | passed | True | ENVO:03000033 | The evidence changes passed native overlay validation. |
| Strict projected record | passed | True | ENVO:03000033 | The projected record had zero strict errors. |
| Native projection | passed | True | ENVO:03000033 | One of 3,218 records changed. All paths, graph IDs, nodes, edges and twelve unrelated edge evidence lists were preserved. |

## Scientific And Domain Assessments

### Material and site coverage

identity: supported. Targets: ENVO:03000033.

The two field studies concern material deposited on the marine seafloor. The examples reflect conditions at two different sites.

### Observations and interpretations

graph: supported. Targets: ENVO:03000033.

Photographs quantify bottom coverage while sediment traps sample sinking particles. The Japan Trench core yields measured solid-phase organic carbon. The inferred earthquake linkage and regional export estimates are distinct from the core measurement.

### Earlier review and evidence scope

provenance: supported. Targets: ENVO:03000033.

D’Hondt et al. supplies review-level support to both edges. The previous sulfur-graph and node-type corrections retain their accepted scope.

## Findings

### F1: The particle arrival and organic matter burial edges lack direct field evidence in the overlay

minor / open / confirmed; issue key: envo-03000033-field-evidence-particle-deposition.

The review citation supports both physical relations. Separate primary studies measured particle arrival on the seafloor and organic carbon in a buried event bed, and the overlay omits their evidence and study types.

## Recommended Actions And Acceptance Checks

### ACT1

Add the two primary observations to their matching physical edges and classify the existing review citation on both.

- Compare the 98% cover with Figure 3E at Station M and the southern-core TOC with Kioka et al., Methods p. 7.
- Check original evidence text and every other edge against the committed overlay. Inspect the forced native canary and its new event.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | curation/causal_graphs/marine_sediment.yaml; First two physical edges in marine_sediment_sulfate_sulfur_cycling | supports | The graph has fourteen nodes and fourteen edges. Particle arrival and organic matter burial each cite D’Hondt et al. without a structured study type or support rating. |
| E2 | https://doi.org/10.4319/lo.2014.59.3.0745; Smith et al. (2014), Methods, Figures 2 and 3D–E, Results pp. 750–751 | supports | The Station M monitoring programme sampled sinking salp fecal pellets in sediment traps. A time-lapse camera recorded salp detritus on the bottom at about 4,000 m. Maximum daily coverage reached 98% of the photographed seabed in late June to early July 2012. |
| E3 | https://doi.org/10.1038/s41598-019-38834-x; Kioka et al. (2019), Figure 3 and Organic Carbon Export to the Hadal Trench, p. 5, Methods p. 7 | supports | Elemental analysis of solid sediment in the event bed of the southern Japan Trench yielded 2.16 (+0.26/−0.63) wt% total organic carbon in core GeoB21804. The authors dated and correlated the redeposited bed with the 2011 earthquake sequence. |
| E4 | https://doi.org/10.1038/s41467-019-11450-z; D’Hondt et al. (2019), introduction, Box 1 and organic carbon burial discussion and Table 1 | supports | This review describes deposition of organic matter and mineral particles on the seafloor and synthesizes earlier estimates of organic carbon buried in marine sediment. |
| E5 | reviews/structured/20261012T063627Z-marine_sediment-followup/review.yaml; F1–F4, accepted parent and sulfur graph corrections and remaining taxonomy work | context_only | The predecessor resolved the parent, sulfur graph scope and node type findings. Its taxonomy-alias finding remains open. This review concerns direct physical evidence on two existing edges. |
| E6 | data/habitats/aquatic/marine_sediment.yaml; Definition, source attestations and conditional scope | supports | The ENVO definition describes settling through marine water. The record carries 1,035 GOLD organism assertions and 837 Madin taxon assertions. The two published field studies apply to the physical edges independently of those counts. |

## Limits And Additional Notes

- The Station M camera quantifies the portion of seabed in view. Seafloor percent cover does not measure a burial flux.
- The carbon measurement applies to the cored event deposit. Regional carbon mass, permanent sequestration and the event trigger are inferred at different levels.
- The sites and observations are independent. Neither study tests the downstream sulfur transformations in this graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T150820Z-marine-sediment-physical-deposition
kind: record
repository: CultureBotAI/HabitatMech
title: Field evidence for particle deposition and organic matter burial in marine
  sediment
started_at: '2026-12-15T15:05:06.087334Z'
finished_at: '2026-12-15T15:08:20.238577Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the two primary papers, original figures,
    existing review source and committed overlay. A second curator independently checked
    the Japan Trench core and measured quantity.
skill: .claude/skills/curate-causal-graphs/SKILL.md
scientific_review: true
completion: completed
verdict: needs_curation
summary: Two existing physical edges can be strengthened with separate measurements.
  Station M traps and photographs document particle deposition in the northeast Pacific.
  A southern Japan Trench core contains measured organic carbon in a redeposited event
  bed.
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/marine_sediment.yaml
    sha256: c2a0cf5b1324fa2d134a2f8ef99eecf94fccbfcda92323846d1a726b6c1edd54
    role: context
  - path: curation/decisions.tsv
    sha256: 7bc02751837e8ec394e582e4d57b084151c6043ff50154b0ef30bfa2b8560fb0
    role: context
  - path: curation/gold_parent_exclusions.tsv
    sha256: 026ca075db811b3172b4209f1ac6050f250a839727689368dbc9dbc0269961ff
    role: context
  - path: data/habitats/PATHS.tsv
    sha256: 91e177d2eb85c3b4adb1d17d2bf9480619813f47f30d19c961de1e92542092d7
    role: context
  - path: data/habitats/aquatic/marine_sediment.yaml
    sha256: 80a58bb4f16c18124ba7fe9bc9a812050f1b4c224af195b7c137012adde69e8c
    role: target
  - path: data/raw/gold_ecosystem_paths.tsv
    sha256: 5e4ede39caec9598dc6e1b8f34a292cc758c9837a963d825af1f58d295163b5d
    role: context
  - path: reviews/structured/20261012T063627Z-marine_sediment-followup/review.yaml
    sha256: 8f93d5536d41e8a58e81329c3dcc70f15776595d972d2a17413e78ab0c5999c0
    role: context
  - path: src/habitatmech/schema/habitatmech.yaml
    sha256: 2ff26d07ea5a311fbe3b517c63b33e09443cb8d19947ff9e3b7627d453de1a60
    role: context
targets:
- target_id: ENVO:03000033
  label: marine sediment
  path: data/habitats/aquatic/marine_sediment.yaml
  kind: generated
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_sediment.yaml
    role: Authoritative causal graph overlay
scope:
  description: The first two edges of the existing sulfur-cycle graph and their original
    review citation.
  selection: Measured particle arrival and burial at two named marine field sites.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:03000033
evidence:
- evidence_id: E1
  kind: record_content
  reference: curation/causal_graphs/marine_sediment.yaml
  locator: First two physical edges in marine_sediment_sulfate_sulfur_cycling
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: supports
  summary: The graph has fourteen nodes and fourteen edges. Particle arrival and organic
    matter burial each cite D’Hondt et al. without a structured study type or support
    rating.
  snapshot_sha256: c2a0cf5b1324fa2d134a2f8ef99eecf94fccbfcda92323846d1a726b6c1edd54
- evidence_id: E2
  kind: primary_source
  reference: https://doi.org/10.4319/lo.2014.59.3.0745
  locator: Smith et al. (2014), Methods, Figures 2 and 3D–E, Results pp. 750–751
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: supports
  summary: The Station M monitoring programme sampled sinking salp fecal pellets in
    sediment traps. A time-lapse camera recorded salp detritus on the bottom at about
    4,000 m. Maximum daily coverage reached 98% of the photographed seabed in late
    June to early July 2012.
  snapshot_sha256: 269a284f4b346aa4577a5a623244f2ecd2d859950506bae65ee300685e23f1b7
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1038/s41598-019-38834-x
  locator: Kioka et al. (2019), Figure 3 and Organic Carbon Export to the Hadal Trench,
    p. 5, Methods p. 7
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: supports
  summary: Elemental analysis of solid sediment in the event bed of the southern Japan
    Trench yielded 2.16 (+0.26/−0.63) wt% total organic carbon in core GeoB21804.
    The authors dated and correlated the redeposited bed with the 2011 earthquake
    sequence.
  snapshot_sha256: 8ecdc7dc7ec3dfa702c2eaa0ff06c3e24305034adcd8aba3af3ed28755017480
- evidence_id: E4
  kind: authority
  reference: https://doi.org/10.1038/s41467-019-11450-z
  locator: D’Hondt et al. (2019), introduction, Box 1 and organic carbon burial discussion
    and Table 1
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: supports
  summary: This review describes deposition of organic matter and mineral particles
    on the seafloor and synthesizes earlier estimates of organic carbon buried in
    marine sediment.
  snapshot_sha256: 73ce9c726a74ca84f32c5828b422b46e44a4e7522d9ad3ebb5e9da8b8e770ca1
- evidence_id: E5
  kind: prior_review
  reference: reviews/structured/20261012T063627Z-marine_sediment-followup/review.yaml
  locator: F1–F4, accepted parent and sulfur graph corrections and remaining taxonomy
    work
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: context_only
  summary: The predecessor resolved the parent, sulfur graph scope and node type findings.
    Its taxonomy-alias finding remains open. This review concerns direct physical
    evidence on two existing edges.
  snapshot_sha256: 8f93d5536d41e8a58e81329c3dcc70f15776595d972d2a17413e78ab0c5999c0
- evidence_id: E6
  kind: record_content
  reference: data/habitats/aquatic/marine_sediment.yaml
  locator: Definition, source attestations and conditional scope
  accessed_at: '2026-12-15T15:08:20.238577Z'
  support: supports
  summary: The ENVO definition describes settling through marine water. The record
    carries 1,035 GOLD organism assertions and 837 Madin taxon assertions. The two
    published field studies apply to the physical edges independently of those counts.
  snapshot_sha256: 80a58bb4f16c18124ba7fe9bc9a812050f1b4c224af195b7c137012adde69e8c
checks:
- check_id: C1
  name: Baseline record
  command: just validate data/habitats/aquatic/marine_sediment.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000033
  summary: The committed habitat passed native validation.
- check_id: C2
  name: Proposed overlay
  command: just validate-causal .temp/marine/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000033
  summary: The evidence changes passed native overlay validation.
- check_id: C3
  name: Strict projected record
  command: just validate-strict .temp/marine/projected.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000033
  summary: The projected record had zero strict errors.
- check_id: C4
  name: Native projection
  command: python .temp/marine/project.py
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:03000033
  summary: One of 3,218 records changed. All paths, graph IDs, nodes, edges and twelve
    unrelated edge evidence lists were preserved.
assessments:
- assessment_id: A1
  area: identity
  topic: Material and site coverage
  outcome: supported
  target_ids:
  - ENVO:03000033
  evidence_ids:
  - E1
  - E2
  - E3
  - E6
  summary: The two field studies concern material deposited on the marine seafloor.
    The examples reflect conditions at two different sites.
- assessment_id: A2
  area: graph
  topic: Observations and interpretations
  outcome: supported
  target_ids:
  - ENVO:03000033
  evidence_ids:
  - E2
  - E3
  - E4
  summary: Photographs quantify bottom coverage while sediment traps sample sinking
    particles. The Japan Trench core yields measured solid-phase organic carbon. The
    inferred earthquake linkage and regional export estimates are distinct from the
    core measurement.
- assessment_id: A3
  area: provenance
  topic: Earlier review and evidence scope
  outcome: supported
  target_ids:
  - ENVO:03000033
  evidence_ids:
  - E1
  - E4
  - E5
  summary: D’Hondt et al. supplies review-level support to both edges. The previous
    sulfur-graph and node-type corrections retain their accepted scope.
findings:
- finding_id: F1
  issue_key: envo-03000033-field-evidence-particle-deposition
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The particle arrival and organic matter burial edges lack direct field evidence
    in the overlay
  description: The review citation supports both physical relations. Separate primary
    studies measured particle arrival on the seafloor and organic carbon in a buried
    event bed, and the overlay omits their evidence and study types.
  target_ids:
  - ENVO:03000033
  field_paths:
  - causal_graphs
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_sediment.yaml
    role: Authoritative causal graph overlay
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
actions:
- action_id: ACT1
  description: Add the two primary observations to their matching physical edges and
    classify the existing review citation on both.
  finding_ids:
  - F1
  target_ids:
  - ENVO:03000033
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/marine_sediment.yaml
    role: Authoritative causal graph overlay
  acceptance_checks:
  - Compare the 98% cover with Figure 3E at Station M and the southern-core TOC with
    Kioka et al., Methods p. 7.
  - Check original evidence text and every other edge against the committed overlay.
    Inspect the forced native canary and its new event.
limitations:
- The Station M camera quantifies the portion of seabed in view. Seafloor percent
  cover does not measure a burial flux.
- The carbon measurement applies to the cored event deposit. Regional carbon mass,
  permanent sequestration and the event trigger are inferred at different levels.
- The sites and observations are independent. Neither study tests the downstream sulfur
  transformations in this graph.
```
