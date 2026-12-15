# Water-jet erosion thresholds in Biezelingse Ham estuarine mud

- Review: 20261215T140215Z-biezelingse-estuarine-mud-erosion
- Repository: CultureBotAI/HabitatMech
- Started UTC: 2026-12-15T13:59:01.676115Z
- Finished UTC: 2026-12-15T14:02:15.403092Z
- Reviewer: codex-gpt-6 (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The field meter detected resuspension onset at both muddy stations. The critical jet speeds were lower in June than in May 1998 at both locations.

## Scope And Provenance

Surface erosion onset under a field-applied perpendicular water jet at two muddy stations in Biezelingse Ham.

Selection: Graphless ENVO material with a primary test on natural estuarine mud.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c384dd71b7917fc104fb73438564508349d91169.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| ENVO:00002160 | data/habitats/other/estuarine_mud.yaml | generated | estuarine mud |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Original generated habitat | passed | True | ENVO:00002160 | Closed-schema validation passed. |
| Original strict record | passed | True | ENVO:00002160 | Strict validation passed. |
| Proposed field graph | passed | True | ENVO:00002160 | The native overlay validator accepted the graph. |
| Native prospective corpus and strict target | passed | True | ENVO:00002160 | The proposal changed only the estuarine mud concept among 3,218 native concepts and the prospective record passed strict validation. |

## Scientific And Domain Assessments

### Mud on the Westerschelde estuarine flat

identity: supported. Targets: ENVO:00002160.

The muddy surface sediments at stations 1 and 2 match the ENVO material; station 3 on the same flat was sandier and is outside the graph.

### Measured threshold for the onset of erosion

evidence: supported. Targets: ENVO:00002160.

The manipulated variable is the velocity of the meter jet. The two stations reached incipient resuspension at different instrument thresholds in successive months.

### Controls and seasonal covariation

graph: concern. Targets: ENVO:00002160.

Repeated measurements of sediment characteristics and monthly visits contribute no independent seasonal or biofilm treatment controls. The graph records the intervention on the mud surface and describes the sampling month only as context.

## Findings

### F1: The Westerschelde field measurements provide an erosion example for this graphless mud

minor / open / confirmed; issue key: estuarine-mud-biezelingse-water-jet-erosion.

A controlled water jet directly resuspended natural estuarine mud at an individually measured threshold. The two muddy stations can be represented as a site-specific physical example.

## Recommended Actions And Acceptance Checks

### A1

Add the in situ cohesive-strength measurements at the two muddy Westerschelde stations.

- Read the jet-velocity axis and filled-square series in Figure 6A–B and verify the instrument endpoint in section 2.7.
- Force the native canary and verify all existing habitat fields and history independently of this graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| E1 | data/habitats/other/estuarine_mud.yaml; Complete reviewed source artifact, both parents, PREGO attestation and seed event | supports | The ENVO-grounded habitat is mud in an estuary. The owner has one PREGO taxon assertion and no graph at this revision. |
| E2 | data/raw/ontology_terms.tsv; ENVO:00002160 term row | supports | The authoritative term has the label estuarine mud and defines the material by its location within an estuary. |
| E3 | https://doi.org/10.1016/S0278-4343(00)00017-0; De Brouwer et al. (2000), sections 2.1 and 2.7; author thesis chapter 6, printed pages 75–77 | supports | Stations 1 and 2 in the Biezelingse Ham intertidal flat had muddy sediments with about 90% finer than 63 µm. Sedimentology measurements are reported as n=3. The field instrument registered the onset of erosion under a perpendicular water jet of varying velocity. |
| E4 | https://doi.org/10.1016/S0278-4343(00)00017-0; Section 3.3, Figure 6A–B, journal page 1169; author chapter Figure 6.6A–B, printed page 84, filled squares on the left axis | supports | At muddy station 1 the plotted critical jet velocities were about 5.8 m/s in May and 1.7 m/s in June. Corresponding values at station 2 were about 6.4 and 3.3 m/s. Open circles show bed level on a separate axis. |
| E5 | https://doi.org/10.1016/S0278-4343(00)00017-0; Sections 3.1, 3.3 and Discussion; chapter 6 sedimentology | supports | The 1998 sampling followed naturally changing sediment conditions from March to September. Diatom mats and substrate characteristics varied over that period. The combined stability measurements did not show a significant correlation with the tested biological or sedimentological variables. |

## Limits And Additional Notes

- The stated velocities were estimated from plotted points on an instrument-specific axis. They do not measure the natural estuarine current or a bed shear stress.
- The stations were selected along one transect; monthly samples describe naturally varying conditions. The study did not independently manipulate biofilms, wind or season. The triplicate sediment measurements are not independently assigned field sites.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T140215Z-biezelingse-estuarine-mud-erosion
kind: record
repository: CultureBotAI/HabitatMech
title: Water-jet erosion thresholds in Biezelingse Ham estuarine mud
started_at: '2026-12-15T13:59:01.676115Z'
finished_at: '2026-12-15T14:02:15.403092Z'
reviewer:
  identity: codex-gpt-6
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the target and related native inputs, read
    the sedimentology methods and field results in the journal article, and visually
    read the corresponding original study plot in the author thesis chapter.
skill: .claude/skills/curate-causal-graphs/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
source:
  git_revision: c384dd71b7917fc104fb73438564508349d91169
  state: git_commit
  inputs:
  - path: curation/causal_graphs/intertidal_sediment.yaml
    sha256: 006999ced0a72bfb9b0a45359738594f8750046efa229702e85cc3b100364f86
    role: context
  - path: curation/causal_graphs/mud.yaml
    sha256: afdf5d6106c370dd7577526b525b262643d962700ddd7a8f92c891c0a9dc9f3b
    role: context
  - path: curation/causal_graphs/tidal_mudflat.yaml
    sha256: 823e66ef6471b930b964aca7e5884de4b0816db10eaa999fd64497a489f08f4e
    role: context
  - path: data/habitats/other/estuarine_mud.yaml
    sha256: 9d793461fbc7b67b5a43a53735eeffd0fc7110c132fd5dd25f246c0713cabc8c
    role: target
  - path: data/habitats/other/mudflat.yaml
    sha256: 784dd76a90c9bb2b72999ea2bd2ce7a53e548863897ec5d67993f0f6bb6013a4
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
  - path: docs/EVIDENCE_ASSESSMENT.md
    sha256: 8a71142172815c118fe6f81819edc6bf5b374f407f4ab20bd5262b9df047e06b
    role: context
  - path: reviews/causal_graphs/20261210-soil-priority/inventory.tsv
    sha256: b8ddcca4f7695e351c63add94de5bc97996aba3827841e0f3cad3d4f96103c1d
    role: context
targets:
- target_id: ENVO:00002160
  path: data/habitats/other/estuarine_mud.yaml
  kind: generated
  label: estuarine mud
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/estuarine_mud.yaml
    role: Native estuarine mud graph overlay
scope:
  description: Surface erosion onset under a field-applied perpendicular water jet
    at two muddy stations in Biezelingse Ham.
  selection: Graphless ENVO material with a primary test on natural estuarine mud.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - ENVO:00002160
summary: The field meter detected resuspension onset at both muddy stations. The critical
  jet speeds were lower in June than in May 1998 at both locations.
checks:
- check_id: C1
  name: Original generated habitat
  command: just validate data/habitats/other/estuarine_mud.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002160
  summary: Closed-schema validation passed.
- check_id: C2
  name: Original strict record
  command: just validate-strict data/habitats/other/estuarine_mud.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002160
  summary: Strict validation passed.
- check_id: C3
  name: Proposed field graph
  command: just validate-causal .temp/biezelingse-mud/candidate.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002160
  summary: The native overlay validator accepted the graph.
- check_id: C4
  name: Native prospective corpus and strict target
  command: just validate-strict .temp/biezelingse-mud/estuarine_mud.yaml
  required: true
  status: passed
  exit_code: 0
  target_ids:
  - ENVO:00002160
  summary: The proposal changed only the estuarine mud concept among 3,218 native
    concepts and the prospective record passed strict validation.
evidence:
- evidence_id: E1
  kind: record_content
  reference: data/habitats/other/estuarine_mud.yaml
  locator: Complete reviewed source artifact, both parents, PREGO attestation and
    seed event
  summary: The ENVO-grounded habitat is mud in an estuary. The owner has one PREGO
    taxon assertion and no graph at this revision.
  support: supports
  accessed_at: '2026-12-15T14:02:15.306342Z'
  snapshot_sha256: 9d793461fbc7b67b5a43a53735eeffd0fc7110c132fd5dd25f246c0713cabc8c
- evidence_id: E2
  kind: database
  reference: data/raw/ontology_terms.tsv
  locator: ENVO:00002160 term row
  summary: The authoritative term has the label estuarine mud and defines the material
    by its location within an estuary.
  support: supports
  accessed_at: '2026-12-15T14:02:15.306342Z'
  snapshot_sha256: 7508afaa249de34fd877f6d168391cfce36030f067f169752562db987fb5d348
- evidence_id: E3
  kind: primary_source
  reference: https://doi.org/10.1016/S0278-4343(00)00017-0
  locator: De Brouwer et al. (2000), sections 2.1 and 2.7; author thesis chapter 6,
    printed pages 75–77
  summary: Stations 1 and 2 in the Biezelingse Ham intertidal flat had muddy sediments
    with about 90% finer than 63 µm. Sedimentology measurements are reported as n=3.
    The field instrument registered the onset of erosion under a perpendicular water
    jet of varying velocity.
  support: supports
  accessed_at: '2026-12-15T14:02:15.306342Z'
  snapshot_sha256: 985e9690038e41f82f5e8ccdb7df49ed1df28a922f0ec97b260c50ce18233c92
- evidence_id: E4
  kind: primary_source
  reference: https://doi.org/10.1016/S0278-4343(00)00017-0
  locator: Section 3.3, Figure 6A–B, journal page 1169; author chapter Figure 6.6A–B,
    printed page 84, filled squares on the left axis
  summary: At muddy station 1 the plotted critical jet velocities were about 5.8 m/s
    in May and 1.7 m/s in June. Corresponding values at station 2 were about 6.4 and
    3.3 m/s. Open circles show bed level on a separate axis.
  support: supports
  accessed_at: '2026-12-15T14:02:15.306342Z'
  snapshot_sha256: 985e9690038e41f82f5e8ccdb7df49ed1df28a922f0ec97b260c50ce18233c92
- evidence_id: E5
  kind: primary_source
  reference: https://doi.org/10.1016/S0278-4343(00)00017-0
  locator: Sections 3.1, 3.3 and Discussion; chapter 6 sedimentology
  summary: The 1998 sampling followed naturally changing sediment conditions from
    March to September. Diatom mats and substrate characteristics varied over that
    period. The combined stability measurements did not show a significant correlation
    with the tested biological or sedimentological variables.
  support: supports
  accessed_at: '2026-12-15T14:02:15.306342Z'
  snapshot_sha256: 985e9690038e41f82f5e8ccdb7df49ed1df28a922f0ec97b260c50ce18233c92
assessments:
- assessment_id: A1
  area: identity
  topic: Mud on the Westerschelde estuarine flat
  outcome: supported
  target_ids:
  - ENVO:00002160
  evidence_ids:
  - E1
  - E2
  - E3
  summary: The muddy surface sediments at stations 1 and 2 match the ENVO material;
    station 3 on the same flat was sandier and is outside the graph.
- assessment_id: A2
  area: evidence
  topic: Measured threshold for the onset of erosion
  outcome: supported
  target_ids:
  - ENVO:00002160
  evidence_ids:
  - E3
  - E4
  summary: The manipulated variable is the velocity of the meter jet. The two stations
    reached incipient resuspension at different instrument thresholds in successive
    months.
- assessment_id: A3
  area: graph
  topic: Controls and seasonal covariation
  outcome: concern
  target_ids:
  - ENVO:00002160
  evidence_ids:
  - E3
  - E4
  - E5
  summary: Repeated measurements of sediment characteristics and monthly visits contribute
    no independent seasonal or biofilm treatment controls. The graph records the intervention
    on the mud surface and describes the sampling month only as context.
findings:
- finding_id: F1
  issue_key: estuarine-mud-biezelingse-water-jet-erosion
  category: graph
  severity: minor
  status: open
  certainty: confirmed
  title: The Westerschelde field measurements provide an erosion example for this
    graphless mud
  description: A controlled water jet directly resuspended natural estuarine mud at
    an individually measured threshold. The two muddy stations can be represented
    as a site-specific physical example.
  target_ids:
  - ENVO:00002160
  field_paths:
  - causal_graphs
  evidence_ids:
  - E1
  - E2
  - E3
  - E4
  - E5
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/estuarine_mud.yaml
    role: Native estuarine mud graph overlay
actions:
- action_id: A1
  description: Add the in situ cohesive-strength measurements at the two muddy Westerschelde
    stations.
  finding_ids:
  - F1
  target_ids:
  - ENVO:00002160
  owner_paths:
  - repository: CultureBotAI/HabitatMech
    path: curation/causal_graphs/estuarine_mud.yaml
    role: Native estuarine mud graph overlay
  generator: src/habitatmech/seed.py
  acceptance_checks:
  - Read the jet-velocity axis and filled-square series in Figure 6A–B and verify
    the instrument endpoint in section 2.7.
  - Force the native canary and verify all existing habitat fields and history independently
    of this graph.
limitations:
- The stated velocities were estimated from plotted points on an instrument-specific
  axis. They do not measure the natural estuarine current or a bed shear stress.
- The stations were selected along one transect; monthly samples describe naturally
  varying conditions. The study did not independently manipulate biofilms, wind or
  season. The triplicate sediment measurements are not independently assigned field
  sites.
```
